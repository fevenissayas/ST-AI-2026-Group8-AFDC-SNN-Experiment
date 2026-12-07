"""Event readers, fixed-grid encoders, and the validation split from Section 3."""

from __future__ import annotations

import io
import json
import tarfile
from pathlib import Path

import numpy as np

NMNIST_BIN_US = 30_000
NMNIST_BINS = 10
NMNIST_POOL = 2
NMNIST_SIZE = 34

DVS_BIN_US = 100_000  # tonic stores milliseconds; this value is overridden if timestamps are in ms
DVS_BINS = 10
# Same factor of two used for N-MNIST. A factor of eight fills the 16 by 16
# frame (most pixels on in every bin), and the eleven gesture classes then
# sit near chance for a nearest-centroid readout.
DVS_POOL = 2
DVS_SIZE = 128
SPLIT_SEED = 2026
VAL_FRACTION = 0.10


def read_nmnist_bin(path: Path):
    raw = np.fromfile(path, dtype=np.uint8)
    usable = raw.size - (raw.size % 5)
    raw = raw[:usable].reshape(-1, 5)
    x = raw[:, 0].astype(np.int16)
    y = raw[:, 1].astype(np.int16)
    p = (raw[:, 2] >> 7).astype(np.int16)
    t = (
        (raw[:, 2].astype(np.uint32) & np.uint32(127)) << np.uint32(16)
        | (raw[:, 3].astype(np.uint32) << np.uint32(8))
        | raw[:, 4].astype(np.uint32)
    )
    return x, y, p, t.astype(np.int64)


def encode_events(x, y, p, t, height, width, pool, n_bins, bin_us):
    """Binary occupancy on a pooled grid. Time is measured from the first event.

    Returns the flat frame (n_bins, height/pool * width/pool * 2) and a pair
    (events_in_window, events_with_valid_coordinates).
    """
    out_h = height // pool
    out_w = width // pool
    din = out_h * out_w * 2
    frame = np.zeros((n_bins, din), dtype=np.uint8)
    n = len(t)
    if n == 0:
        return frame, 0, 0
    valid = (x >= 0) & (x < width) & (y >= 0) & (y < height) & (p >= 0) & (p <= 1)
    n_valid = int(valid.sum())
    if n_valid == 0:
        return frame, 0, 0
    t0 = int(t[valid].min())
    bin_id = (t.astype(np.int64) - t0) // int(bin_us)
    keep = valid & (bin_id >= 0) & (bin_id < n_bins)
    xs = (x[keep] // pool).astype(np.int64)
    ys = (y[keep] // pool).astype(np.int64)
    ps = p[keep].astype(np.int64)
    bs = bin_id[keep].astype(np.int64)
    flat = bs * din + (ys * out_w + xs) * 2 + ps
    frame.reshape(-1)[flat] = 1
    return frame, int(keep.sum()), n_valid


def stratified_split(labels, fraction, seed):
    rng = np.random.default_rng(seed)
    train_parts = []
    val_parts = []
    for label in np.unique(labels):
        idx = np.flatnonzero(labels == label)
        rng.shuffle(idx)
        n_val = int(round(len(idx) * fraction))
        n_val = min(max(n_val, 1), len(idx) - 1)
        val_parts.append(idx[:n_val])
        train_parts.append(idx[n_val:])
    train_idx = np.sort(np.concatenate(train_parts))
    val_idx = np.sort(np.concatenate(val_parts))
    return train_idx, val_idx


def bin_occupancy(path: Path):
    """Mean fraction of on pixels in each time bin. Reads a uint8 frame memmap."""
    frames = np.load(path, mmap_mode="r")
    # Average over samples and pixels, one number per time bin.
    return [float(frames[:, t].mean()) for t in range(frames.shape[1])]


def _write_memmap(path, frames_iter, n, n_bins, din):
    mmap = np.lib.format.open_memmap(path, mode="w+", dtype=np.uint8, shape=(n, n_bins, din))
    kept = 0
    valid = 0
    for i, (frame, n_kept, n_valid) in enumerate(frames_iter):
        mmap[i] = frame
        kept += n_kept
        valid += n_valid
    mmap.flush()
    return int(kept), int(valid)


def prepare_nmnist(root: Path, processed: Path):
    train_dir = root / "Train"
    test_dir = root / "Test"
    train_files = sorted(train_dir.glob("*/*.bin"))
    test_files = sorted(test_dir.glob("*/*.bin"))
    if len(train_files) != 60000 or len(test_files) != 10000:
        raise RuntimeError(f"Unexpected N-MNIST counts: {len(train_files)} train, {len(test_files)} test")
    din = (NMNIST_SIZE // NMNIST_POOL) ** 2 * 2

    def frames(files):
        for path in files:
            x, y, p, t = read_nmnist_bin(path)
            yield encode_events(x, y, p, t, NMNIST_SIZE, NMNIST_SIZE, NMNIST_POOL, NMNIST_BINS, NMNIST_BIN_US)

    processed.mkdir(parents=True, exist_ok=True)
    train_kept, train_valid = _write_memmap(processed / "nmnist_train_frames.npy", frames(train_files), 60000, NMNIST_BINS, din)
    test_kept, test_valid = _write_memmap(processed / "nmnist_test_frames.npy", frames(test_files), 10000, NMNIST_BINS, din)
    train_labels = np.array([int(path.parent.name) for path in train_files], dtype=np.int64)
    test_labels = np.array([int(path.parent.name) for path in test_files], dtype=np.int64)
    np.save(processed / "nmnist_train_labels.npy", train_labels)
    np.save(processed / "nmnist_test_labels.npy", test_labels)
    train_idx, val_idx = stratified_split(train_labels, VAL_FRACTION, SPLIT_SEED)
    np.save(processed / "nmnist_train_idx.npy", train_idx)
    np.save(processed / "nmnist_val_idx.npy", val_idx)
    meta = {
        "dataset": "N-MNIST",
        "sensor": [NMNIST_SIZE, NMNIST_SIZE, 2],
        "pool": NMNIST_POOL,
        "grid": [NMNIST_SIZE // NMNIST_POOL, NMNIST_SIZE // NMNIST_POOL],
        "n_bins": NMNIST_BINS,
        "bin_us": NMNIST_BIN_US,
        "window_us": NMNIST_BINS * NMNIST_BIN_US,
        "din": din,
        "n_train_files": 60000,
        "n_test_files": 10000,
        "n_fit": int(len(train_idx)),
        "n_val": int(len(val_idx)),
        "events_in_window_train": train_kept,
        "events_valid_xy_train": train_valid,
        "events_in_window_test": test_kept,
        "events_valid_xy_test": test_valid,
        "window_fraction_train": train_kept / train_valid if train_valid else None,
        "window_fraction_test": test_kept / test_valid if test_valid else None,
        "split_seed": SPLIT_SEED,
        "val_fraction": VAL_FRACTION,
        "classes": 10,
        "bin_occupancy_train": bin_occupancy(processed / "nmnist_train_frames.npy"),
        "bin_occupancy_test": bin_occupancy(processed / "nmnist_test_frames.npy"),
    }
    if meta["window_fraction_train"] is None or meta["window_fraction_train"] < 0.95:
        raise RuntimeError(
            "N-MNIST training events are not covered by the 300 ms window. "
            f"Fraction in window: {meta['window_fraction_train']}"
        )
    (processed / "nmnist_meta.json").write_text(json.dumps(meta, indent=2))
    return meta


def parse_dvs_array(obj):
    if isinstance(obj, np.ndarray) and obj.dtype.names:
        x = np.asarray(obj["x"], dtype=np.int16)
        y = np.asarray(obj["y"], dtype=np.int16)
        p = np.asarray(obj["p"])
        p = (p > 0).astype(np.int16) if np.any(p < 0) else p.astype(np.int16)
        t = np.asarray(obj["t"]).astype(np.int64)
        return x, y, p, t
    arr = np.asarray(obj)
    if arr.ndim == 2 and arr.shape[1] >= 4:
        return arr[:, 0].astype(np.int16), arr[:, 1].astype(np.int16), arr[:, 2].astype(np.int16), arr[:, 3].astype(np.int64)
    raise RuntimeError(f"Unrecognized DVS event array shape={getattr(arr, 'shape', None)} dtype={getattr(arr, 'dtype', None)}")


def load_dvs_events(path: Path):
    return parse_dvs_array(np.load(path, allow_pickle=True))


def iter_dvs_tar(tar_path: Path):
    """Yield (name, label, events) for each recording without unpacking the archive."""
    with tarfile.open(tar_path, "r:gz") as archive:
        for member in archive:
            if not member.isfile() or not member.name.endswith(".npy"):
                continue
            extracted = archive.extractfile(member)
            if extracted is None:
                continue
            events = parse_dvs_array(np.load(io.BytesIO(extracted.read()), allow_pickle=True))
            yield member.name, int(Path(member.name).stem), events


def prepare_dvs(root: Path, processed: Path):
    """root contains ibmGestureTrain and ibmGestureTest."""
    splits = {"train": root / "ibmGestureTrain", "test": root / "ibmGestureTest"}
    files = {}
    for name, folder in splits.items():
        found = sorted(folder.glob("*/*.npy"))
        if not found:
            found = sorted(folder.glob("**/*.npy"))
        files[name] = found
    n_train, n_test = len(files["train"]), len(files["test"])
    if (n_train, n_test) not in {(1077, 264), (1176, 288)}:
        raise RuntimeError(f"Unexpected DVS128 counts: {n_train} train, {n_test} test")
    din = (DVS_SIZE // DVS_POOL) ** 2 * 2

    def labels_of(paths):
        out = []
        for path in paths:
            out.append(int(path.stem))
        return np.array(out, dtype=np.int64)

    sample_t = load_dvs_events(files["train"][0])[3]
    # Values above one million are microseconds. The tonic release uses milliseconds.
    time_unit = "us" if int(sample_t.max()) > 1_000_000 else "ms"
    # Ten bins. The width is chosen from the training files only, starting at
    # one second and widening while the training window keeps less than 70%.
    unit_per_second = 1_000_000 if time_unit == "us" else 1_000
    chosen_seconds = None
    for seconds in (1, 2, 3, 6):
        bin_width = seconds * unit_per_second // DVS_BINS
        kept = 0
        valid = 0
        for path in files["train"]:
            x, y, p, t = load_dvs_events(path)
            _, n_kept, n_valid = encode_events(x, y, p, t, DVS_SIZE, DVS_SIZE, DVS_POOL, DVS_BINS, bin_width)
            kept += n_kept
            valid += n_valid
        fraction = kept / valid if valid else 0.0
        chosen_seconds = seconds
        if fraction >= 0.70:
            break

    def frames(paths):
        for path in paths:
            x, y, p, t = load_dvs_events(path)
            yield encode_events(x, y, p, t, DVS_SIZE, DVS_SIZE, DVS_POOL, DVS_BINS, bin_width)

    processed.mkdir(parents=True, exist_ok=True)
    train_kept, train_valid = _write_memmap(
        processed / "dvs_train_frames.npy", frames(files["train"]), n_train, DVS_BINS, din
    )
    test_kept, test_valid = _write_memmap(
        processed / "dvs_test_frames.npy", frames(files["test"]), n_test, DVS_BINS, din
    )
    train_labels = labels_of(files["train"])
    test_labels = labels_of(files["test"])
    if train_labels.min() < 0 or train_labels.max() > 10:
        raise RuntimeError(f"DVS labels outside 0..10: {train_labels.min()}..{train_labels.max()}")
    np.save(processed / "dvs_train_labels.npy", train_labels)
    np.save(processed / "dvs_test_labels.npy", test_labels)
    train_idx, val_idx = stratified_split(train_labels, VAL_FRACTION, SPLIT_SEED)
    np.save(processed / "dvs_train_idx.npy", train_idx)
    np.save(processed / "dvs_val_idx.npy", val_idx)
    meta = {
        "dataset": "DVS128 Gesture",
        "sensor": [DVS_SIZE, DVS_SIZE, 2],
        "pool": DVS_POOL,
        "grid": [DVS_SIZE // DVS_POOL, DVS_SIZE // DVS_POOL],
        "n_bins": DVS_BINS,
        "time_unit_detected": time_unit,
        "window_seconds": chosen_seconds,
        "bin_width_in_file_units": bin_width,
        "bin_us": bin_width if time_unit == "us" else bin_width * 1000,
        "window_us": DVS_BINS * (bin_width if time_unit == "us" else bin_width * 1000),
        "din": din,
        "n_train_files": n_train,
        "n_test_files": n_test,
        "n_fit": int(len(train_idx)),
        "n_val": int(len(val_idx)),
        "events_in_window_train": train_kept,
        "events_valid_xy_train": train_valid,
        "events_in_window_test": test_kept,
        "events_valid_xy_test": test_valid,
        "window_fraction_train": train_kept / train_valid if train_valid else None,
        "window_fraction_test": test_kept / test_valid if test_valid else None,
        "split_seed": SPLIT_SEED,
        "val_fraction": VAL_FRACTION,
        "classes": int(max(train_labels.max(), test_labels.max()) + 1),
        "source": "tonic preprocessed IBM DVS Gesture, recordings already cut into one gesture each",
        "bin_occupancy_train": bin_occupancy(processed / "dvs_train_frames.npy"),
        "bin_occupancy_test": bin_occupancy(processed / "dvs_test_frames.npy"),
    }
    if meta["window_fraction_train"] is None or meta["window_fraction_train"] < 0.70:
        raise RuntimeError(
            "DVS128 training events are still outside the widest six-second window. "
            f"Fraction in window: {meta['window_fraction_train']}"
        )
    (processed / "dvs_meta.json").write_text(json.dumps(meta, indent=2))
    return meta


def _scan_dvs_tar(tar_path: Path):
    """One pass: count recordings and coverage at each candidate window."""
    stats = {seconds: [0, 0] for seconds in (1, 2, 3, 6)}
    n_files = 0
    time_unit = None
    unit = None
    for _, _, (x, y, p, t) in iter_dvs_tar(tar_path):
        if time_unit is None:
            time_unit = "us" if int(t.max()) > 1_000_000 else "ms"
            unit = 1_000_000 if time_unit == "us" else 1_000
        n_files += 1
        for seconds in stats:
            width = seconds * unit // DVS_BINS
            _, n_kept, n_valid = encode_events(x, y, p, t, DVS_SIZE, DVS_SIZE, DVS_POOL, DVS_BINS, width)
            stats[seconds][0] += n_kept
            stats[seconds][1] += n_valid
    if time_unit is None:
        raise RuntimeError(f"No recordings in {tar_path}")
    return n_files, time_unit, unit, stats


def prepare_dvs_archives(train_tar: Path, test_tar: Path, processed: Path):
    """Encode DVS128 from the compressed archives. The unpacked recordings do not fit on disk."""
    din = (DVS_SIZE // DVS_POOL) ** 2 * 2
    n_train, time_unit, unit, stats = _scan_dvs_tar(train_tar)
    n_test, _, _, _ = _scan_dvs_tar(test_tar)
    if (n_train, n_test) not in {(1077, 264), (1176, 288)}:
        raise RuntimeError(f"Unexpected DVS128 counts: {n_train} train, {n_test} test")
    chosen_seconds = 6
    bin_width = 6 * unit // DVS_BINS
    for seconds in (1, 2, 3, 6):
        kept, valid = stats[seconds]
        fraction = kept / valid if valid else 0.0
        chosen_seconds = seconds
        bin_width = seconds * unit // DVS_BINS
        if fraction >= 0.70:
            break

    def frames(tar_path: Path):
        labels = []
        for _, label, (x, y, p, t) in iter_dvs_tar(tar_path):
            labels.append(label)
            yield encode_events(x, y, p, t, DVS_SIZE, DVS_SIZE, DVS_POOL, DVS_BINS, bin_width)
        frames.labels = labels

    processed.mkdir(parents=True, exist_ok=True)
    train_kept, train_valid = _write_memmap(
        processed / "dvs_train_frames.npy", frames(train_tar), n_train, DVS_BINS, din
    )
    train_labels = np.array(frames.labels, dtype=np.int64)
    test_kept, test_valid = _write_memmap(
        processed / "dvs_test_frames.npy", frames(test_tar), n_test, DVS_BINS, din
    )
    test_labels = np.array(frames.labels, dtype=np.int64)
    if train_labels.min() < 0 or train_labels.max() > 10:
        raise RuntimeError(f"DVS labels outside 0..10: {train_labels.min()}..{train_labels.max()}")
    np.save(processed / "dvs_train_labels.npy", train_labels)
    np.save(processed / "dvs_test_labels.npy", test_labels)
    train_idx, val_idx = stratified_split(train_labels, VAL_FRACTION, SPLIT_SEED)
    np.save(processed / "dvs_train_idx.npy", train_idx)
    np.save(processed / "dvs_val_idx.npy", val_idx)
    meta = {
        "dataset": "DVS128 Gesture",
        "sensor": [DVS_SIZE, DVS_SIZE, 2],
        "pool": DVS_POOL,
        "grid": [DVS_SIZE // DVS_POOL, DVS_SIZE // DVS_POOL],
        "n_bins": DVS_BINS,
        "time_unit_detected": time_unit,
        "window_seconds": chosen_seconds,
        "bin_width_in_file_units": bin_width,
        "bin_us": bin_width if time_unit == "us" else bin_width * 1000,
        "window_us": DVS_BINS * (bin_width if time_unit == "us" else bin_width * 1000),
        "din": din,
        "n_train_files": n_train,
        "n_test_files": n_test,
        "n_fit": int(len(train_idx)),
        "n_val": int(len(val_idx)),
        "events_in_window_train": train_kept,
        "events_valid_xy_train": train_valid,
        "events_in_window_test": test_kept,
        "events_valid_xy_test": test_valid,
        "window_fraction_train": train_kept / train_valid if train_valid else None,
        "window_fraction_test": test_kept / test_valid if test_valid else None,
        "split_seed": SPLIT_SEED,
        "val_fraction": VAL_FRACTION,
        "classes": int(max(train_labels.max(), test_labels.max()) + 1),
        "source": "tonic preprocessed IBM DVS Gesture, read from the compressed archives",
        "bin_occupancy_train": bin_occupancy(processed / "dvs_train_frames.npy"),
        "bin_occupancy_test": bin_occupancy(processed / "dvs_test_frames.npy"),
    }
    if meta["window_fraction_train"] is None or meta["window_fraction_train"] < 0.70:
        raise RuntimeError(
            "DVS128 training events are still outside the widest six-second window. "
            f"Fraction in window: {meta['window_fraction_train']}"
        )
    (processed / "dvs_meta.json").write_text(json.dumps(meta, indent=2))
    return meta
