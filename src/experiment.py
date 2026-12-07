"""Train the frozen 3-layer LIF checkpoint and run the Section 3/4 searches."""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from afdc import (
    AFDCConfig,
    decode,
    floor_correct_count,
    run_afdc,
    run_constrained_ga,
    run_constrained_pso,
    run_local_gaussian,
    run_random_search,
)
from lif import adam_train, direct_bp_calibrate, init_weights, predict_chunk, run_from_current

H1 = 64
H2 = 32
TRAIN_SEED = 2026
BETA0 = 0.8
THETA0 = 1.0
N_RUNS = 30

DATASET_TRAIN_CFG = {
    "nmnist": {"epochs": 12, "lr": 2e-3, "batch": 256, "weight_decay": 1e-3, "in_scale": 1.0},
    "dvs": {"epochs": 70, "lr": 8e-4, "batch": 64, "weight_decay": 0.08, "in_scale": 0.6},
}

DIRECT_BP_LAMBDAS = (0.0005, 0.001, 0.003, 0.01, 0.03, 0.1)


def _pool_dvs_to_32(frames) -> np.ndarray:
    """Mean-pool 64x64x2 binary frames by 2x2 to 32x32x2 float32 event density."""
    n, steps, din = frames.shape
    if din != 8192:
        return np.asarray(frames, dtype=np.float32)
    arr = np.asarray(frames, dtype=np.float32).reshape(n, steps, 32, 2, 32, 2, 2)
    return np.ascontiguousarray(arr.mean(axis=(3, 5)).reshape(n, steps, 2048))


def load_split(processed: Path, name: str):
    raw_train = np.load(processed / f"{name}_train_frames.npy", mmap_mode="r")
    labels = np.load(processed / f"{name}_train_labels.npy")
    train_idx = np.load(processed / f"{name}_train_idx.npy")
    val_idx = np.load(processed / f"{name}_val_idx.npy")
    raw_test = np.load(processed / f"{name}_test_frames.npy", mmap_mode="r")
    test_labels = np.load(processed / f"{name}_test_labels.npy")
    meta = json.loads((processed / f"{name}_meta.json").read_text())
    if name == "dvs":
        frames = _pool_dvs_to_32(raw_train)
        test_frames = _pool_dvs_to_32(raw_test)
        meta = dict(meta)
        meta["din"] = 2048
        meta["grid"] = [32, 32]
        meta["pool"] = 4
    else:
        frames = raw_train
        test_frames = raw_test
    return frames, labels, train_idx, val_idx, test_frames, test_labels, meta


def evaluate_split(frames, labels, weights, idx=None, batch=512):
    if idx is None:
        idx = np.arange(len(labels))
    correct = 0
    spikes = 0
    sop = 0
    int_sop = 0
    layer_sp = [0, 0, 0]
    for start in range(0, len(idx), batch):
        chosen = idx[start : start + batch]
        xb = np.asarray(frames[chosen], dtype=np.float32)
        yb = labels[chosen]
        sp, pred, tot_op, i_op, lsp, _ = predict_chunk(xb, weights)
        correct += int((pred == yb).sum())
        spikes += int(sp)
        sop += int(tot_op)
        int_sop += int(i_op)
        for k in range(3):
            layer_sp[k] += int(lsp[k])
    return spikes, correct, sop, int_sop, tuple(layer_sp), int(len(idx))


def train_checkpoint(processed: Path, name: str, out_path: Path):
    frames, labels, train_idx, val_idx, _, _, meta = load_split(processed, name)
    din = int(meta["din"])
    classes = int(meta["classes"])
    tcfg = DATASET_TRAIN_CFG[name]
    rng = np.random.default_rng(TRAIN_SEED)
    weights = init_weights(
        din, H1, H2, classes, rng, beta=BETA0, theta=THETA0, in_scale=tcfg["in_scale"]
    )
    # Train strictly on the 90% fit split; validation split is unread during training.
    weights, history = adam_train(
        frames,
        labels,
        weights,
        steps=tcfg["epochs"],
        lr=tcfg["lr"],
        rng=rng,
        batch_size=tcfg["batch"],
        index=train_idx,
        weight_decay=tcfg["weight_decay"],
    )
    tr_s, tr_c, tr_e, tr_ie, tr_lsp, n_fit = evaluate_split(frames, labels, weights, train_idx)
    va_s, va_c, va_e, va_ie, va_lsp, n_val = evaluate_split(frames, labels, weights, val_idx)
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    np.savez(
        out_path,
        w1=w1,
        b1=b1,
        w2=w2,
        b2=b2,
        w3=w3,
        b3=b3,
        betas=betas,
        thetas=thetas,
        train_loss=np.array(history, dtype=np.float64),
        train_correct=tr_c,
        train_spikes=tr_s,
        train_sop=tr_e,
        train_internal_sop=tr_ie,
        train_layer_spikes=np.array(tr_lsp, dtype=np.int64),
        n_fit=n_fit,
        val_correct=va_c,
        val_spikes=va_s,
        val_sop=va_e,
        val_internal_sop=va_ie,
        val_layer_spikes=np.array(va_lsp, dtype=np.int64),
        n_val=n_val,
        hidden1=H1,
        hidden2=H2,
        epochs=tcfg["epochs"],
        lr=tcfg["lr"],
        batch=tcfg["batch"],
        weight_decay=tcfg["weight_decay"],
        train_seed=TRAIN_SEED,
    )
    return {
        "train_loss": history,
        "train_accuracy": tr_c / n_fit,
        "val_accuracy": va_c / n_val,
        "val_spikes_per_sample": va_s / n_val,
        "val_layer_spikes_per_sample": [v / n_val for v in va_lsp],
        "epochs": tcfg["epochs"],
    }


def _load_weights(path: Path):
    ckpt = np.load(path)
    weights = (
        ckpt["w1"],
        ckpt["b1"],
        ckpt["w2"],
        ckpt["b2"],
        ckpt["w3"],
        ckpt["b3"],
        ckpt["betas"].astype(np.float32),
        ckpt["thetas"].astype(np.float32),
    )
    return weights, ckpt


def build_evaluator(frames, labels, weights, idx, batch=1024, cfg=None):
    """Precompute the frozen first-layer current I_1 = X W_1 + b_1."""
    cfg = cfg or AFDCConfig()
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    n = len(idx)
    steps = frames.shape[1]
    h1 = w1.shape[1]
    current = np.empty((n, steps, h1), dtype=np.float32)
    active = np.empty(n, dtype=np.int64)
    ordered_labels = labels[idx]
    for start in range(0, n, batch):
        chosen = idx[start : start + batch]
        xb = np.asarray(frames[chosen], dtype=np.float32)
        current[start : start + len(chosen)] = xb @ w1 + b1
        active[start : start + len(chosen)] = np.count_nonzero(xb > 0.0, axis=(1, 2))
    theta0 = thetas.astype(np.float64)
    beta0 = betas.astype(np.float64)

    def evaluate(z):
        th, bt = decode(z, theta0, beta0, cfg)
        spikes, pred, sop, _, _, _ = run_from_current(
            current, w2, b2, w3, b3, bt.astype(np.float32), th.astype(np.float32), active
        )
        correct = int((pred == ordered_labels).sum())
        return int(spikes), correct, int(sop)

    def eval_raw(th, bt):
        spikes, pred, sop, int_sop, lsp, _ = run_from_current(
            current,
            w2,
            b2,
            w3,
            b3,
            np.asarray(bt, dtype=np.float32),
            np.asarray(th, dtype=np.float32),
            active,
        )
        correct = int((pred == ordered_labels).sum())
        return int(spikes), correct, int(sop), int(int_sop), [int(v) for v in lsp]

    def layer_stats(z):
        th, bt = decode(z, theta0, beta0, cfg)
        return eval_raw(th, bt)

    evaluate.eval_raw = eval_raw
    evaluate.layer_stats = layer_stats
    evaluate.n_examples = n
    evaluate.dim = 6
    evaluate.theta0 = theta0
    evaluate.beta0 = beta0
    evaluate.cfg = cfg
    return evaluate


def run_one(method, evaluate, seed, cfg):
    rng = np.random.default_rng(seed)
    if method == "afdc":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg)
    if method == "pso":
        return run_constrained_pso(evaluate, rng, cfg)
    if method == "ga":
        return run_constrained_ga(evaluate, rng, cfg)
    if method == "theta_only":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg, tune_beta=False)
    if method == "beta_only":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg, tune_theta=False)
    if method == "no_decay":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg, decay=False)
    if method == "no_repair":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg, anchor_repair=False)
    if method == "scalar_cross":
        return run_afdc(evaluate, evaluate.theta0, evaluate.beta0, rng, cfg, paired_crossover=False)
    if method == "random":
        return run_random_search(evaluate, rng, cfg)
    if method == "local":
        return run_local_gaussian(evaluate, rng, cfg)
    raise KeyError(method)


def run_direct_bp_sweep(frames, labels, train_idx, weights, val_eval, test_eval, checkpoint, cfg=None):
    """Run Topic 09 Direct Backprop baseline across a preset lambda grid."""
    cfg = cfg or AFDCConfig()
    th_lo = max(cfg.theta_lo, float(val_eval.theta0.min()) * (1.0 - cfg.eta_theta))
    th_hi = float(val_eval.theta0.max()) * (1.0 + cfg.eta_theta)
    bt_lo = max(cfg.beta_lo, float(val_eval.beta0.min()) * (1.0 - cfg.eta_beta))
    bt_hi = min(cfg.beta_hi, float(val_eval.beta0.max()) * (1.0 + cfg.eta_beta))
    floor = int(checkpoint["floor_correct"])
    n_val = int(checkpoint["n_val"])
    n_test = int(checkpoint["n_test"])
    epochs = 3 if len(train_idx) > 10000 else 25
    batch_size = 256 if len(train_idx) > 10000 else 64
    rows = []
    for idx_l, lam in enumerate(DIRECT_BP_LAMBDAS):
        t0 = time.perf_counter()
        th, bt = direct_bp_calibrate(
            frames,
            labels,
            weights,
            train_idx,
            spike_penalty=lam,
            rng=np.random.default_rng(TRAIN_SEED + idx_l),
            epochs=epochs,
            lr=0.03,
            batch_size=batch_size,
            theta_bounds=(th_lo, th_hi),
            beta_bounds=(bt_lo, bt_hi),
        )
        elapsed = time.perf_counter() - t0
        vs, vc, vsop, visop, vlsp = val_eval.eval_raw(th, bt)
        ts, tc, tsop, tisop, tlsp = test_eval.eval_raw(th, bt)
        rows.append(
            {
                "lambda": float(lam),
                "theta": [float(v) for v in th],
                "beta": [float(v) for v in bt],
                "spikes": vs,
                "correct": vc,
                "sop": vsop,
                "internal_sop": visop,
                "layer_spikes": vlsp,
                "spikes_per_sample": vs / n_val,
                "accuracy": vc / n_val,
                "floor_held": bool(vc >= floor),
                "test_spikes": ts,
                "test_correct": tc,
                "test_sop": tsop,
                "test_internal_sop": tisop,
                "test_layer_spikes": tlsp,
                "test_spikes_per_sample": ts / n_test,
                "test_accuracy": tc / n_test,
                "seconds": elapsed,
            }
        )
    return {
        "n_val": n_val,
        "n_test": n_test,
        "floor_correct": floor,
        "ckpt_spikes": int(checkpoint["spikes"]),
        "ckpt_correct": int(checkpoint["correct"]),
        "ckpt_test_spikes": int(checkpoint["test_spikes"]),
        "ckpt_test_correct": int(checkpoint["test_correct"]),
        "epochs": epochs,
        "sweep": rows,
    }


def result_to_dict(result, evaluate, test_eval, n_val, n_test, seconds, checkpoint, cfg=None):
    cfg = cfg or getattr(evaluate, "cfg", AFDCConfig())
    theta, beta = decode(result.z, evaluate.theta0, evaluate.beta0, cfg)
    test_spikes, test_correct, test_sop = test_eval(result.z)
    floor = int(checkpoint["floor_correct"])
    out = {
        "spikes": result.spikes,
        "correct": result.correct,
        "sop": result.sop,
        "spikes_per_sample": result.spikes / n_val,
        "accuracy": result.correct / n_val,
        "sop_per_sample": result.sop / n_val,
        "test_spikes": test_spikes,
        "test_correct": test_correct,
        "test_sop": test_sop,
        "test_spikes_per_sample": test_spikes / n_test,
        "test_accuracy": test_correct / n_test,
        "test_sop_per_sample": test_sop / n_test,
        "curve_spikes": [int(s) for s in result.curve_spikes],
        "curve_correct": [int(c) for c in result.curve_correct],
        "n_evals": result.n_evals,
        "theta": [float(v) for v in theta],
        "beta": [float(v) for v in beta],
        "seconds": seconds,
        "floor_correct": floor,
        "floor_held": bool(result.correct >= floor),
        "ckpt_spikes": int(checkpoint["spikes"]),
        "ckpt_correct": int(checkpoint["correct"]),
        "ckpt_sop": int(checkpoint["sop"]),
        "ckpt_test_spikes": int(checkpoint["test_spikes"]),
        "ckpt_test_correct": int(checkpoint["test_correct"]),
        "ckpt_test_sop": int(checkpoint["test_sop"]),
        "n_val": n_val,
        "n_test": n_test,
    }
    if hasattr(evaluate, "layer_stats") and hasattr(test_eval, "layer_stats"):
        z0 = np.full(evaluate.dim, 0.5, dtype=np.float64)
        _, _, _, i_sop, lsp = evaluate.layer_stats(result.z)
        _, _, _, ti_sop, tlsp = test_eval.layer_stats(result.z)
        _, _, _, ci_sop, clsp = evaluate.layer_stats(z0)
        _, _, _, tci_sop, tclsp = test_eval.layer_stats(z0)
        out.update(
            {
                "layer_spikes": lsp,
                "internal_sop": i_sop,
                "test_layer_spikes": tlsp,
                "test_internal_sop": ti_sop,
                "ckpt_layer_spikes": clsp,
                "ckpt_internal_sop": ci_sop,
                "ckpt_test_layer_spikes": tclsp,
                "ckpt_test_internal_sop": tci_sop,
            }
        )
    return out


METHODS = (
    "afdc",
    "pso",
    "ga",
    "random",
    "local",
    "theta_only",
    "beta_only",
    "no_decay",
    "no_repair",
    "scalar_cross",
)
