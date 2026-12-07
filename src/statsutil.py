"""Signed-rank test and Holm adjustment.

SciPy on this machine is binary-incompatible with the installed NumPy, so the
Wilcoxon signed-rank test is implemented here. The p-value is the two-sided
normal approximation with a continuity correction and the usual tie correction.
"""

from __future__ import annotations

import math

import numpy as np


def _norm_sf(z: float) -> float:
    """Survival function 1 - Phi(z) for z >= 0, via math.erfc."""
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def wilcoxon_signed_rank(x, y):
    """Two-sided Wilcoxon signed-rank test of paired samples.

    Returns (statistic, p_value, n_nonzero). The statistic is the smaller of
    the positive and negative rank sums. Zero differences are dropped.
    """
    diff = np.asarray(x, dtype=np.float64) - np.asarray(y, dtype=np.float64)
    diff = diff[diff != 0.0]
    n = int(diff.shape[0])
    if n == 0:
        return 0.0, 1.0, 0
    order = np.argsort(np.abs(diff), kind="mergesort")
    ranks = np.empty(n, dtype=np.float64)
    abs_sorted = np.abs(diff)[order]
    start = 0
    while start < n:
        end = start + 1
        while end < n and abs_sorted[end] == abs_sorted[start]:
            end += 1
        # ranks are 1-based; ties share the average rank
        average = 0.5 * ((start + 1) + end)
        ranks[order[start:end]] = average
        start = end
    positive = ranks[diff > 0].sum()
    negative = ranks[diff < 0].sum()
    statistic = float(min(positive, negative))
    mean = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0
    # tie correction
    _, counts = np.unique(np.abs(diff), return_counts=True)
    tie = np.sum(counts**3 - counts) / 48.0
    var -= float(tie)
    if var <= 0.0:
        return statistic, 1.0, n
    center = positive
    correction = 0.5 if center > mean else -0.5 if center < mean else 0.0
    z = (center - mean - correction) / math.sqrt(var)
    p = min(1.0, 2.0 * _norm_sf(abs(z)))
    return statistic, p, n


def exact_wilcoxon_p_no_ties(diff) -> float:
    """Exact two-sided p-value when every absolute difference is unique and nonzero."""
    diff = np.asarray(diff, dtype=np.float64)
    if np.any(diff == 0) or len(np.unique(np.abs(diff))) != len(diff):
        raise ValueError("exact routine is for nonzero untied differences")
    n = len(diff)
    ranks = np.argsort(np.argsort(np.abs(diff))) + 1
    observed_positive = float(ranks[diff > 0].sum())
    observed = min(observed_positive, float(ranks.sum() - observed_positive))
    total = 0
    extreme = 0
    for mask in range(1 << n):
        total += 1
        positive = 0.0
        for i in range(n):
            if mask & (1 << i):
                positive += ranks[i]
        stat = min(positive, float(ranks.sum()) - positive)
        if stat <= observed + 1e-9:
            extreme += 1
    return extreme / total


def holm(p_values):
    """Holm adjusted p-values, same order as the input."""
    p = np.asarray(p_values, dtype=np.float64)
    m = len(p)
    order = np.argsort(p)
    adjusted = np.empty(m, dtype=np.float64)
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (m - rank) * p[idx])
        adjusted[idx] = min(1.0, running)
    # enforce monotonicity in the sorted order
    for rank in range(1, m):
        idx = order[rank]
        prev = order[rank - 1]
        adjusted[idx] = max(adjusted[idx], adjusted[prev])
    return adjusted
