"""Prepare data, train the frozen 3-layer LIF checkpoints, and run the 30-seed searches.

The test split is read only after a search has returned. Training reads the
fit split only. Search evaluations read the validation split only.
"""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
import sys
import time
import zipfile
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
os.environ.setdefault("MKL_NUM_THREADS", "4")

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from afdc import AFDCConfig, floor_correct_count  # noqa: E402
from data import prepare_dvs_archives, prepare_nmnist  # noqa: E402
from experiment import (  # noqa: E402
    H1,
    H2,
    METHODS,
    N_RUNS,
    _load_weights,
    build_evaluator,
    load_split,
    result_to_dict,
    run_direct_bp_sweep,
    run_one,
    train_checkpoint,
)

DATA = ROOT / "data"
PROCESSED = DATA / "processed"
CHECKPOINTS = ROOT / "checkpoints"
RESULTS = ROOT / "results"

MD5 = {
    "nmnist_train.zip": "20959b8e626244a1b502305a9e6e2031",
    "nmnist_test.zip": "69ca8762b2fe404d9b9bad1103e97832",
    "dvs_train.tar.gz": "3a8f0d4120a166bac7591f77409cb105",
    "dvs_test.tar.gz": "56070e45dadaa85fff82e0fbfbc06de5",
}

GATES = {"nmnist": 0.90, "dvs": 0.65}


def md5_file(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require_md5(path: Path):
    expected = MD5[path.name]
    found = md5_file(path)
    if found != expected:
        raise RuntimeError(f"{path.name} md5 {found} does not match {expected}")


def _find_named(root: Path, name: str) -> Path:
    direct = root / name
    if direct.is_dir():
        return direct
    matches = [p for p in root.rglob(name) if p.is_dir()]
    if len(matches) != 1:
        raise RuntimeError(f"Expected one {name} directory under {root}, found {len(matches)}")
    return matches[0]


def prepare(dataset: str):
    PROCESSED.mkdir(parents=True, exist_ok=True)
    if dataset == "nmnist":
        require_md5(DATA / "nmnist_train.zip")
        require_md5(DATA / "nmnist_test.zip")
        dest = DATA / "nmnist"
        if not (dest / "Train").is_dir():
            dest.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(DATA / "nmnist_train.zip") as archive:
                archive.extractall(dest)
            with zipfile.ZipFile(DATA / "nmnist_test.zip") as archive:
                archive.extractall(dest)
        train_dir = _find_named(dest, "Train")
        test_dir = _find_named(dest, "Test")
        root = train_dir.parent
        if test_dir.parent != root:
            raise RuntimeError("N-MNIST Train and Test are not siblings")
        meta = prepare_nmnist(root, PROCESSED)
    elif dataset == "dvs":
        require_md5(DATA / "dvs_train.tar.gz")
        require_md5(DATA / "dvs_test.tar.gz")
        meta = prepare_dvs_archives(DATA / "dvs_train.tar.gz", DATA / "dvs_test.tar.gz", PROCESSED)
    else:
        raise SystemExit(f"Unknown dataset {dataset}")
    print(json.dumps(meta, indent=2))
    return meta


def train(dataset: str):
    CHECKPOINTS.mkdir(parents=True, exist_ok=True)
    out = CHECKPOINTS / f"{dataset}.npz"
    summary = train_checkpoint(PROCESSED, dataset, out)
    print(json.dumps(summary, indent=2))
    if summary["val_accuracy"] < GATES[dataset]:
        raise RuntimeError(
            f"{dataset} validation accuracy {summary['val_accuracy']:.4f} is below "
            f"the pre-set gate {GATES[dataset]}. The search was not started."
        )
    return summary


def _checkpoint_record(weights, frames, labels, val_idx, test_frames, test_labels):
    cfg = AFDCConfig()
    val_eval = build_evaluator(frames, labels, weights, val_idx, cfg=cfg)
    z0 = np.full(val_eval.dim, 0.5)
    spikes, correct, sop = val_eval(z0)
    test_eval = build_evaluator(test_frames, test_labels, weights, np.arange(len(test_labels)), cfg=cfg)
    test_spikes, test_correct, test_sop = test_eval(z0)
    floor = floor_correct_count(correct, val_eval.n_examples, cfg.delta)
    record = {
        "spikes": int(spikes),
        "correct": int(correct),
        "sop": int(sop),
        "test_spikes": int(test_spikes),
        "test_correct": int(test_correct),
        "test_sop": int(test_sop),
        "floor_correct": int(floor),
        "n_val": int(val_eval.n_examples),
        "n_test": int(test_eval.n_examples),
    }
    return val_eval, test_eval, record


def direct_bp(dataset: str):
    weights, _ = _load_weights(CHECKPOINTS / f"{dataset}.npz")
    frames, labels, train_idx, val_idx, test_frames, test_labels, _ = load_split(PROCESSED, dataset)
    val_eval, test_eval, checkpoint = _checkpoint_record(weights, frames, labels, val_idx, test_frames, test_labels)
    payload = run_direct_bp_sweep(frames, labels, train_idx, weights, val_eval, test_eval, checkpoint)
    out = RESULTS / dataset / "direct_bp" / "sweep.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2))
    tmp.replace(out)
    for row in payload["sweep"]:
        print(
            f"{dataset} direct_bp lam={row['lambda']:.4f} "
            f"val_sp={row['spikes_per_sample']:.2f} val_acc={row['accuracy']*100:.2f}% "
            f"held={row['floor_held']} test_sp={row['test_spikes_per_sample']:.2f} "
            f"test_acc={row['test_accuracy']*100:.2f}%",
            flush=True,
        )


def _worker_run_method(args):
    dataset, method, force = args
    os.environ["OMP_NUM_THREADS"] = "2"
    os.environ["OPENBLAS_NUM_THREADS"] = "2"
    weights, _ = _load_weights(CHECKPOINTS / f"{dataset}.npz")
    frames, labels, _, val_idx, test_frames, test_labels, _ = load_split(PROCESSED, dataset)
    val_eval, test_eval, checkpoint = _checkpoint_record(weights, frames, labels, val_idx, test_frames, test_labels)
    cfg = AFDCConfig()
    expected = cfg.n_agents * (cfg.n_generations + 1)
    if expected != 620:
        raise RuntimeError(f"Budget is {expected}, not 620")
    done = 0
    for seed in range(N_RUNS):
        out = RESULTS / dataset / method / f"seed{seed:02d}.json"
        if not force and out.exists():
            prior = json.loads(out.read_text())
            if (
                prior.get("n_evals") == expected
                and prior.get("floor_held") is True
                and prior.get("ckpt_spikes") == checkpoint["spikes"]
                and len(prior.get("theta", [])) == 3
            ):
                done += 1
                continue
        started = time.perf_counter()
        rng_result = run_one(method, val_eval, seed, cfg)
        elapsed = time.perf_counter() - started
        if rng_result.n_evals != expected:
            raise RuntimeError(f"{method} seed {seed} used {rng_result.n_evals} evaluations")
        if rng_result.curve_spikes[0] != checkpoint["spikes"]:
            raise RuntimeError(f"{method} seed {seed} did not start from the checkpoint")
        if rng_result.spikes != rng_result.curve_spikes[-1]:
            raise RuntimeError(f"{method} seed {seed} returned a point that is not the curve endpoint")
        payload = result_to_dict(
            rng_result, val_eval, test_eval, checkpoint["n_val"], checkpoint["n_test"], elapsed, checkpoint, cfg
        )
        payload["method"] = method
        payload["dataset"] = dataset
        payload["seed"] = seed
        payload["hidden1"] = H1
        payload["hidden2"] = H2
        out.parent.mkdir(parents=True, exist_ok=True)
        temporary = out.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(payload))
        temporary.replace(out)
        done += 1
    mean_sp = np.mean([json.loads((RESULTS / dataset / method / f"seed{s:02d}.json").read_text())["spikes_per_sample"] for s in range(N_RUNS)])
    return f"{dataset} {method}: {done}/30 seeds done (mean val spikes={mean_sp:.2f})"


def search(dataset: str, methods=None, workers: int = 4, force: bool = False):
    selected = tuple(methods) if methods else METHODS
    tasks = [(dataset, m, force) for m in selected]
    if workers <= 1 or len(tasks) == 1:
        for t in tasks:
            print(_worker_run_method(t), flush=True)
        return
    with concurrent.futures.ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for msg in pool.map(_worker_run_method, tasks):
            print(msg, flush=True)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: run_benchmark.py prepare|train|search|direct_bp|all [nmnist|dvs] [methods...]")
    command = sys.argv[1]
    rest = sys.argv[2:]
    force = "--force" in rest
    rest = [a for a in rest if a != "--force"]
    datasets = [arg for arg in rest if arg in ("nmnist", "dvs")] or ["nmnist", "dvs"]
    methods = [arg for arg in rest if arg not in ("nmnist", "dvs")]
    for m in methods:
        if m not in METHODS:
            raise SystemExit(f"Unknown method {m}")
    for dataset in datasets:
        if command in ("prepare", "all"):
            prepare(dataset)
        if command in ("train", "all"):
            train(dataset)
        if command in ("direct_bp", "all"):
            direct_bp(dataset)
        if command in ("search", "all"):
            search(dataset, methods=methods or None, workers=4, force=force)


if __name__ == "__main__":
    main()
