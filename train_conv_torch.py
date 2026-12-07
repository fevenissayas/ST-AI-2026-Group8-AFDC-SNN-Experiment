"""Train the convolutional LIF checkpoint. The test split is read only after selection.

The snapshot with the highest validation accuracy is the checkpoint. Spike count
breaks an exact accuracy tie. DVS uses the stored 64x64 frames. The fully
connected checkpoints are not touched.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from torch_conv import ConvLIFNet  # noqa: E402

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "models"

SPECS = {
    "dvs": {"height": 64, "width": 64, "cin": 2, "din": 8192, "channels": 64, "epochs": 60, "batch": 8, "patience": 15},
    "nmnist": {"height": 17, "width": 17, "cin": 2, "din": 578, "channels": 32, "epochs": 10, "batch": 128, "patience": 4},
}


def _frames_to_tensor(frames, idx, height, width, cin):
    raw = np.asarray(frames[idx], dtype=np.float32).reshape(len(idx), -1, height, width, cin)
    return torch.from_numpy(np.ascontiguousarray(raw)).permute(0, 1, 4, 2, 3)


@torch.no_grad()
def _score(model, frames, labels, idx, height, width, cin, batch):
    model.eval()
    correct = 0
    spikes = 0.0
    for start in range(0, len(idx), batch):
        chosen = idx[start : start + batch]
        counts, fired = model(_frames_to_tensor(frames, chosen, height, width, cin))
        pred = counts.argmax(dim=1).numpy()
        correct += int((pred == labels[chosen]).sum())
        spikes += float(fired.sum())
    return correct / len(idx), spikes / len(idx)


def _save(path, model, spec, channels, hidden, epoch, val_acc, val_spikes):
    payload = {
        "state": model.state_dict(),
        "cin": spec["cin"],
        "classes": spec["classes"],
        "height": spec["height"],
        "width": spec["width"],
        "channels": channels,
        "hidden": hidden,
        "best_epoch": epoch,
        "val_acc": val_acc,
        "val_spikes": val_spikes,
        "neuron_counts": model.neuron_counts(),
    }
    temporary = path.with_suffix(".pt.tmp")
    torch.save(payload, temporary)
    temporary.replace(path)


def _save_resume(path, model, optimizer, schedule, epoch, best, history, stale, channels, hidden):
    payload = {
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "scheduler": schedule.state_dict(),
        "epoch": epoch,
        "best": best,
        "history": history,
        "stale": stale,
        "channels": channels,
        "hidden": hidden,
    }
    temporary = path.with_suffix(".pt.tmp")
    torch.save(payload, temporary)
    temporary.replace(path)


def train_one(name, channels, epochs, batch, hidden, lr, weight_decay, patience, resume):
    spec = dict(SPECS[name])
    spec["classes"] = int(json.loads((PROCESSED / f"{name}_meta.json").read_text())["classes"])
    if channels is not None:
        spec["channels"] = channels
    labels = np.load(PROCESSED / f"{name}_train_labels.npy")
    train_idx = np.load(PROCESSED / f"{name}_train_idx.npy")
    val_idx = np.load(PROCESSED / f"{name}_val_idx.npy")
    frames = np.load(PROCESSED / f"{name}_train_frames.npy", mmap_mode="r")
    if frames.shape[-1] != spec["din"]:
        raise SystemExit(f"{name} frames have shape {frames.shape}, expected din {spec['din']}")

    OUT.mkdir(exist_ok=True)
    path = OUT / f"conv_{name}.pt"
    resume_path = OUT / f"conv_{name}_resume.pt"
    sidecar = None
    loaded = None
    if resume:
        if resume_path.exists():
            sidecar = torch.load(resume_path, map_location="cpu", weights_only=False)
            spec["channels"] = int(sidecar["channels"])
            hidden = int(sidecar["hidden"])
        elif path.exists():
            loaded = torch.load(path, map_location="cpu", weights_only=False)
            spec["channels"] = int(loaded["channels"])
            hidden = int(loaded["hidden"])
        else:
            raise SystemExit(f"no {name} checkpoint to resume")

    torch.manual_seed(2026)
    rng = np.random.default_rng(2026)
    model = ConvLIFNet(
        spec["cin"], spec["classes"], spec["height"], spec["width"], channels=spec["channels"], hidden=hidden
    )
    if sidecar is not None:
        model.load_state_dict(sidecar["model"])
    elif loaded is not None:
        model.load_state_dict(loaded["state"])
    decay, plain = [], []
    for parameter in model.parameters():
        if not parameter.requires_grad:
            continue
        (decay if parameter.ndim >= 2 else plain).append(parameter)
    optimizer = torch.optim.AdamW(
        [{"params": decay, "weight_decay": weight_decay}, {"params": plain, "weight_decay": 0.0}],
        lr=lr,
    )
    best = {"acc": -1.0, "spikes": float("inf"), "epoch": 0, "state": None}
    stale = 0
    history = []
    start_epoch = 1
    if sidecar is not None:
        start_epoch = int(sidecar["epoch"]) + 1
        best = sidecar["best"]
        history = list(sidecar["history"])
        stale = int(sidecar["stale"])
        for _ in range(start_epoch - 1):
            rng.permutation(train_idx)
    elif loaded is not None:
        start_epoch = int(loaded["best_epoch"]) + 1
        best = {
            "acc": float(loaded["val_acc"]),
            "spikes": float(loaded["val_spikes"]),
            "epoch": int(loaded["best_epoch"]),
            "state": copy.deepcopy(model.state_dict()),
        }
        for _ in range(start_epoch - 1):
            rng.permutation(train_idx)
    remaining = max(epochs - start_epoch + 1, 1)
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=remaining, eta_min=lr / 100.0)
    if sidecar is not None:
        optimizer.load_state_dict(sidecar["optimizer"])
        schedule.load_state_dict(sidecar["scheduler"])
        print(
            f"resuming {name} after epoch {start_epoch - 1}, best val {best['acc'] * 100:.2f}%",
            flush=True,
        )
    elif loaded is not None:
        print(
            f"resuming {name} from best epoch {best['epoch']} val {best['acc'] * 100:.2f}%, next epoch {start_epoch}",
            flush=True,
        )
    started = time.perf_counter()

    for epoch in range(start_epoch, epochs + 1):
        model.train()
        order = rng.permutation(train_idx)
        total = 0.0
        seen = 0
        for start in range(0, len(order), batch):
            chosen = order[start : start + batch]
            inputs = _frames_to_tensor(frames, chosen, spec["height"], spec["width"], spec["cin"])
            targets = torch.from_numpy(labels[chosen].astype(np.int64))
            optimizer.zero_grad(set_to_none=True)
            counts, _ = model(inputs)
            loss = F.cross_entropy(counts, targets)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(decay + plain, 1.0)
            optimizer.step()
            total += float(loss.detach()) * len(chosen)
            seen += len(chosen)
        schedule.step()
        history.append(total / seen)
        val_acc, val_spikes = _score(model, frames, labels, val_idx, spec["height"], spec["width"], spec["cin"], batch)
        marker = ""
        improved = val_acc > best["acc"] or (val_acc == best["acc"] and val_spikes < best["spikes"])
        if improved:
            best.update(acc=val_acc, spikes=val_spikes, epoch=epoch, state=copy.deepcopy(model.state_dict()))
            stale = 0
            marker = "  saved"
            _save(path, model, spec, spec["channels"], hidden, epoch, val_acc, val_spikes)
        else:
            stale += 1
        print(
            f"{name} epoch {epoch:02d} loss {history[-1]:.4f} val_acc {val_acc * 100:.2f}% "
            f"val_spikes {val_spikes:.1f}{marker}",
            flush=True,
        )
        _save_resume(
            resume_path, model, optimizer, schedule, epoch, best, history, stale, spec["channels"], hidden
        )
        if stale >= patience:
            print(f"{name} stopped after {patience} epochs without a validation improvement", flush=True)
            break

    model.load_state_dict(best["state"])
    fit_acc, fit_spikes = _score(model, frames, labels, train_idx, spec["height"], spec["width"], spec["cin"], batch)
    val_acc, val_spikes = _score(model, frames, labels, val_idx, spec["height"], spec["width"], spec["cin"], batch)
    test_frames = np.load(PROCESSED / f"{name}_test_frames.npy", mmap_mode="r")
    test_labels = np.load(PROCESSED / f"{name}_test_labels.npy")
    test_idx = np.arange(len(test_labels))
    test_acc, test_spikes = _score(
        model, test_frames, test_labels, test_idx, spec["height"], spec["width"], spec["cin"], batch
    )
    metrics = {
        "dataset": name,
        "best_epoch": best["epoch"],
        "channels": spec["channels"],
        "hidden": hidden,
        "height": spec["height"],
        "width": spec["width"],
        "neuron_counts": model.neuron_counts(),
        "retentions": [float(value) for value in model.retentions().detach()],
        "thresholds": [float(value) for value in model.theta],
        "fit_acc": fit_acc,
        "fit_spikes": fit_spikes,
        "val_acc": val_acc,
        "val_spikes": val_spikes,
        "test_acc": test_acc,
        "test_spikes": test_spikes,
        "train_loss": history,
        "minutes": (time.perf_counter() - started) / 60.0,
    }
    (OUT / f"conv_{name}_metrics.json").write_text(json.dumps(metrics, indent=2))
    _save(path, model, spec, spec["channels"], hidden, best["epoch"], val_acc, val_spikes)
    print(
        f"{name} best epoch {best['epoch']} fit {fit_acc * 100:.2f}% ({fit_spikes:.1f} spikes) "
        f"val {val_acc * 100:.2f}% ({val_spikes:.1f}) test {test_acc * 100:.2f}% ({test_spikes:.1f}) "
        f"in {metrics['minutes']:.1f} min -> {path}",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", choices=sorted(SPECS))
    parser.add_argument("--channels", type=int)
    parser.add_argument("--epochs", type=int)
    parser.add_argument("--batch", type=int)
    parser.add_argument("--hidden", type=int, default=256)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--weight-decay", type=float, default=1e-4)
    parser.add_argument("--patience", type=int)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    spec = SPECS[args.dataset]
    torch.set_num_threads(8)
    train_one(
        args.dataset,
        args.channels if args.channels is not None else spec["channels"],
        args.epochs if args.epochs is not None else spec["epochs"],
        args.batch if args.batch is not None else spec["batch"],
        args.hidden,
        args.lr,
        args.weight_decay,
        args.patience if args.patience is not None else spec["patience"],
        args.resume,
    )
