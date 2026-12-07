"""Three-layer leaky integrate-and-fire network and surrogate-gradient trainer.

The recurrence matches Section 3: integrate, test against the firing threshold,
then soft-reset by subtracting the threshold. Each spiking layer shares one
scalar firing threshold theta_l and one scalar membrane retention beta_l.
Weight training updates only synaptic weights and biases; the direct-backprop
calibration baseline updates only theta and beta with weights frozen.
"""

from __future__ import annotations

import numpy as np

SURROGATE_GAMMA = 4.0
SMOOTH_K = 5.0


def hard_spike(u, theta, gamma=SURROGATE_GAMMA):
    s = (u >= theta).astype(np.float32)
    phi = 1.0 / (1.0 + gamma * np.abs(u - theta)) ** 2
    return s, phi.astype(np.float32)


def smooth_spike(u, theta, k=SMOOTH_K):
    x = np.clip(k * (u - theta), -40.0, 40.0)
    s = 1.0 / (1.0 + np.exp(-x))
    phi = (s * (1.0 - s) * k).astype(np.float32)
    return s.astype(np.float32), phi


def nll_from_counts(counts, labels):
    shifted = counts - counts.max(axis=1, keepdims=True)
    exp = np.exp(shifted)
    probs = exp / exp.sum(axis=1, keepdims=True)
    picked = probs[np.arange(labels.shape[0]), labels]
    loss = float(-np.log(np.clip(picked, 1e-12, None)).mean())
    grad = probs.astype(np.float32)
    grad[np.arange(labels.shape[0]), labels] -= 1.0
    grad /= labels.shape[0]
    return loss, grad


def forward_layer(current, beta, theta, spike_fn):
    batch, steps, width = current.shape
    prev_mem = np.empty((batch, steps, width), dtype=np.float32)
    spikes = np.empty((batch, steps, width), dtype=np.float32)
    phi = np.empty((batch, steps, width), dtype=np.float32)
    previous = np.zeros((batch, width), dtype=np.float32)
    for t in range(steps):
        prev_mem[:, t] = previous
        u = beta * previous + current[:, t]
        s, ph = spike_fn(u, theta)
        previous = u - s * theta
        spikes[:, t] = s
        phi[:, t] = ph
    return prev_mem, spikes, phi


def backward_layer(downstream_ds, phi, spikes, beta, theta, prev_mem=None):
    """Return dL/dI (and optionally dL/dbeta, dL/dtheta) for one LIF layer."""
    batch, steps, width = spikes.shape
    d_current = np.empty((batch, steps, width), dtype=np.float32)
    future = np.zeros((batch, width), dtype=np.float32)
    grad_beta = 0.0
    grad_theta = 0.0
    for t in range(steps - 1, -1, -1):
        g = future
        d_s = downstream_ds[:, t] - g * theta
        d_u = g + d_s * phi[:, t]
        d_current[:, t] = d_u
        if prev_mem is not None:
            grad_beta += float((d_u * prev_mem[:, t]).sum())
            grad_theta += float((-d_s * phi[:, t] - g * spikes[:, t]).sum())
        future = d_u * beta
    if prev_mem is not None:
        return d_current, np.float32(grad_beta), np.float32(grad_theta)
    return d_current


def init_weights(din, hidden1, hidden2, classes, rng, beta=0.8, theta=1.0, in_scale=1.0):
    w1 = (rng.normal(0.0, np.sqrt(2.0 / din), size=(din, hidden1)) * in_scale).astype(np.float32)
    b1 = np.zeros(hidden1, dtype=np.float32)
    w2 = rng.normal(0.0, np.sqrt(2.0 / hidden1), size=(hidden1, hidden2)).astype(np.float32)
    b2 = np.zeros(hidden2, dtype=np.float32)
    w3 = rng.normal(0.0, np.sqrt(2.0 / hidden2), size=(hidden2, classes)).astype(np.float32)
    b3 = np.zeros(classes, dtype=np.float32)
    betas = np.full(3, beta, dtype=np.float32)
    thetas = np.full(3, theta, dtype=np.float32)
    return (w1, b1, w2, b2, w3, b3, betas, thetas)


def forward_network(frames, weights, spike_fn):
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    c1 = frames @ w1 + b1
    pm1, s1, p1 = forward_layer(c1, float(betas[0]), float(thetas[0]), spike_fn)
    c2 = s1 @ w2 + b2
    pm2, s2, p2 = forward_layer(c2, float(betas[1]), float(thetas[1]), spike_fn)
    c3 = s2 @ w3 + b3
    pm3, s3, p3 = forward_layer(c3, float(betas[2]), float(thetas[2]), spike_fn)
    return (pm1, s1, p1), (pm2, s2, p2), (pm3, s3, p3)


def loss_and_grads(frames, labels, weights, spike_fn=hard_spike):
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    (_, s1, p1), (_, s2, p2), (_, s3, p3) = forward_network(frames, weights, spike_fn)
    counts = s3.sum(axis=1)
    loss, d_counts = nll_from_counts(counts, labels)
    steps = frames.shape[1]
    d_s3 = np.repeat(d_counts[:, None, :], steps, axis=1).astype(np.float32)
    d_i3 = backward_layer(d_s3, p3, s3, float(betas[2]), float(thetas[2]))
    d_s2 = d_i3 @ w3.T
    d_i2 = backward_layer(d_s2, p2, s2, float(betas[1]), float(thetas[1]))
    d_s1 = d_i2 @ w2.T
    d_i1 = backward_layer(d_s1, p1, s1, float(betas[0]), float(thetas[0]))
    grad_w1 = np.einsum("bti,bth->ih", frames, d_i1, optimize=True)
    grad_b1 = d_i1.sum(axis=(0, 1))
    grad_w2 = np.einsum("bti,bth->ih", s1, d_i2, optimize=True)
    grad_b2 = d_i2.sum(axis=(0, 1))
    grad_w3 = np.einsum("bti,bth->ih", s2, d_i3, optimize=True)
    grad_b3 = d_i3.sum(axis=(0, 1))
    return loss, (grad_w1, grad_b1, grad_w2, grad_b2, grad_w3, grad_b3), counts


def neuron_param_grads(frames, labels, weights, spike_penalty=0.0, spike_fn=hard_spike):
    """Exact surrogate gradients of NLL + spike_penalty * (mean spikes/sample) w.r.t. (betas, thetas)."""
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    (pm1, s1, p1), (pm2, s2, p2), (pm3, s3, p3) = forward_network(frames, weights, spike_fn)
    counts = s3.sum(axis=1)
    nll, d_counts = nll_from_counts(counts, labels)
    batch, steps = frames.shape[0], frames.shape[1]
    sp_term = np.float32(spike_penalty / batch)
    total_loss = float(nll + spike_penalty * (s1.sum() + s2.sum() + s3.sum()) / batch)

    d_s3 = np.repeat(d_counts[:, None, :], steps, axis=1).astype(np.float32) + sp_term
    d_i3, gb3, gt3 = backward_layer(d_s3, p3, s3, float(betas[2]), float(thetas[2]), prev_mem=pm3)
    d_s2 = d_i3 @ w3.T + sp_term
    d_i2, gb2, gt2 = backward_layer(d_s2, p2, s2, float(betas[1]), float(thetas[1]), prev_mem=pm2)
    d_s1 = d_i2 @ w2.T + sp_term
    _, gb1, gt1 = backward_layer(d_s1, p1, s1, float(betas[0]), float(thetas[0]), prev_mem=pm1)

    return total_loss, np.array([gb1, gb2, gb3], dtype=np.float32), np.array([gt1, gt2, gt3], dtype=np.float32)


def run_from_current(current1, w2, b2, w3, b3, betas, thetas, active_in):
    """Hard-spike 3-layer LIF recurrence from precomputed first-layer current."""
    batch, steps, h1 = current1.shape
    h2 = w2.shape[1]
    classes = w3.shape[1]
    u1 = np.zeros((batch, h1), dtype=np.float32)
    u2 = np.zeros((batch, h2), dtype=np.float32)
    u3 = np.zeros((batch, classes), dtype=np.float32)
    b1p, b2p, b3p = np.float32(betas[0]), np.float32(betas[1]), np.float32(betas[2])
    t1p, t2p, t3p = np.float32(thetas[0]), np.float32(thetas[1]), np.float32(thetas[2])
    sp1 = 0
    sp2 = 0
    out_counts = np.zeros((batch, classes), dtype=np.int64)
    for t in range(steps):
        u1 = b1p * u1 + current1[:, t]
        s1 = u1 >= t1p
        u1 = u1 - s1.astype(np.float32) * t1p
        sp1 += int(s1.sum())

        u2 = b2p * u2 + s1.astype(np.float32) @ w2 + b2
        s2 = u2 >= t2p
        u2 = u2 - s2.astype(np.float32) * t2p
        sp2 += int(s2.sum())

        u3 = b3p * u3 + s2.astype(np.float32) @ w3 + b3
        s3 = u3 >= t3p
        u3 = u3 - s3.astype(np.float32) * t3p
        out_counts += s3.astype(np.int64)

    sp3 = int(out_counts.sum())
    pred = out_counts.argmax(axis=1)
    internal_sop = int(sp1 * h2 + sp2 * classes)
    total_sop = int(active_in.sum() * h1 + internal_sop)
    spikes = int(sp1 + sp2 + sp3)
    return spikes, pred, total_sop, internal_sop, (sp1, sp2, sp3), out_counts


def predict_chunk(frames, weights):
    """Hard-spike evaluation. frames is float32 (B, T, Din)."""
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    current1 = frames @ w1 + b1
    active_in = np.count_nonzero(frames > 0.0, axis=2).sum(axis=1).astype(np.int64)
    return run_from_current(current1, w2, b2, w3, b3, betas, thetas, active_in)


def adam_train(
    frames,
    labels,
    weights,
    steps,
    lr,
    rng,
    batch_size=128,
    spike_fn=hard_spike,
    index=None,
    weight_decay=0.0,
):
    """Train weights only (AdamW). Beta and theta stay fixed at checkpoint values.

    `index` selects the training rows. Frames outside that index are not read,
    so a validation split stored in the same array cannot leak into the update.
    """
    w1, b1, w2, b2, w3, b3, betas, thetas = weights
    arrays = [w1.copy(), b1.copy(), w2.copy(), b2.copy(), w3.copy(), b3.copy()]
    decay_mask = (True, False, True, False, True, False)
    moment = [np.zeros_like(arr) for arr in arrays]
    velocity = [np.zeros_like(arr) for arr in arrays]
    b1_state = 0.9
    b2_state = 0.999
    eps = 1e-8
    if index is None:
        index = np.arange(len(labels))
    n = len(index)
    order = np.arange(n)
    history = []
    step = 0
    for _epoch in range(steps):
        rng.shuffle(order)
        total = 0.0
        seen = 0
        for start in range(0, n, batch_size):
            step += 1
            chosen = index[order[start : start + batch_size]]
            xb = np.asarray(frames[chosen], dtype=np.float32)
            yb = labels[chosen]
            cur_w = (arrays[0], arrays[1], arrays[2], arrays[3], arrays[4], arrays[5], betas, thetas)
            loss, grads, _ = loss_and_grads(xb, yb, cur_w, spike_fn)
            total += loss * len(chosen)
            seen += len(chosen)
            for i, grad in enumerate(grads):
                moment[i] = b1_state * moment[i] + (1.0 - b1_state) * grad
                velocity[i] = b2_state * velocity[i] + (1.0 - b2_state) * (grad * grad)
                mhat = moment[i] / (1.0 - b1_state**step)
                vhat = velocity[i] / (1.0 - b2_state**step)
                arrays[i] -= lr * mhat / (np.sqrt(vhat) + eps)
                if weight_decay > 0.0 and decay_mask[i]:
                    arrays[i] -= lr * weight_decay * arrays[i]
        history.append(total / seen)
    return (arrays[0], arrays[1], arrays[2], arrays[3], arrays[4], arrays[5], betas, thetas), history


def direct_bp_calibrate(
    frames,
    labels,
    weights,
    index,
    spike_penalty,
    rng,
    epochs=4,
    lr=0.03,
    batch_size=256,
    theta_bounds=(0.15, 1.85),
    beta_bounds=(0.44, 0.99),
):
    """Topic 09 baseline: frozen-weight surrogate-gradient calibration of (theta, beta) with penalty lambda * S."""
    w1, b1, w2, b2, w3, b3, betas0, thetas0 = weights
    betas = betas0.astype(np.float32).copy()
    thetas = thetas0.astype(np.float32).copy()
    mb = np.zeros_like(betas)
    vb = np.zeros_like(betas)
    mt = np.zeros_like(thetas)
    vt = np.zeros_like(thetas)
    n = len(index)
    order = np.arange(n)
    step = 0
    for _ in range(epochs):
        rng.shuffle(order)
        for start in range(0, n, batch_size):
            step += 1
            chosen = index[order[start : start + batch_size]]
            xb = np.asarray(frames[chosen], dtype=np.float32)
            yb = labels[chosen]
            cur_w = (w1, b1, w2, b2, w3, b3, betas, thetas)
            _, gb, gt = neuron_param_grads(xb, yb, cur_w, spike_penalty=spike_penalty, spike_fn=hard_spike)
            mb = 0.9 * mb + 0.1 * gb
            vb = 0.999 * vb + 0.001 * (gb * gb)
            mt = 0.9 * mt + 0.1 * gt
            vt = 0.999 * vt + 0.001 * (gt * gt)
            betas -= lr * (mb / (1.0 - 0.9**step)) / (np.sqrt(vb / (1.0 - 0.999**step)) + 1e-8)
            thetas -= lr * (mt / (1.0 - 0.9**step)) / (np.sqrt(vt / (1.0 - 0.999**step)) + 1e-8)
            betas = np.clip(betas, beta_bounds[0], beta_bounds[1]).astype(np.float32)
            thetas = np.clip(thetas, theta_bounds[0], theta_bounds[1]).astype(np.float32)
    return thetas.astype(np.float64), betas.astype(np.float64)
