"""Accuracy-floored differential calibration, as specified in Section 3.

Population arrays are stored 0-based. The paper's agent 1 is index 0.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class AFDCConfig:
    delta: float = 0.01
    eta_theta: float = 0.85
    eta_beta: float = 0.45
    theta_lo: float = 1e-3
    beta_lo: float = 0.05
    beta_hi: float = 0.99
    n_agents: int = 20
    n_generations: int = 30
    f_max: float = 0.90
    f_min: float = 0.40
    cr: float = 0.90
    alpha: float = 0.50
    sigma: float = 0.08
    pso_w_max: float = 0.72
    pso_w_min: float = 0.40
    pso_c1: float = 1.50
    pso_c2: float = 1.50
    pso_vmax: float = 0.25
    ga_pc: float = 0.90
    ga_eta_c: float = 15.0
    ga_eta_m: float = 20.0


def scale_factor(t: int, n_generations: int, f_max: float, f_min: float) -> float:
    """Equation for F_t. t is 1-based, matching the paper."""
    return f_max - (f_max - f_min) * (t / n_generations)


def decode(z: np.ndarray, theta0: np.ndarray, beta0: np.ndarray, cfg: AFDCConfig):
    z = np.asarray(z, dtype=np.float64)
    theta0 = np.asarray(theta0, dtype=np.float64)
    beta0 = np.asarray(beta0, dtype=np.float64)
    theta = np.empty(theta0.shape[0], dtype=np.float64)
    beta = np.empty(beta0.shape[0], dtype=np.float64)
    for ell in range(theta0.shape[0]):
        theta[ell] = max(
            cfg.theta_lo,
            theta0[ell] * (1.0 + cfg.eta_theta * (2.0 * z[2 * ell] - 1.0)),
        )
        raw_beta = beta0[ell] * (1.0 + cfg.eta_beta * (2.0 * z[2 * ell + 1] - 1.0))
        beta[ell] = min(cfg.beta_hi, max(cfg.beta_lo, raw_beta))
    return theta, beta


def dominates(s_y: int, correct_y: int, s_z: int, correct_z: int, correct_floor: int) -> bool:
    """Paper comparison, with accuracy carried as an integer correct-count.

    The validation set size is the same for both agents, so the order on
    accuracy is the order on the correct-count. The floor is the smallest
    correct-count that still satisfies A >= A_ckpt - delta.
    """
    y_ok = correct_y >= correct_floor
    z_ok = correct_z >= correct_floor
    if y_ok and not z_ok:
        return True
    if y_ok and z_ok and s_y < s_z:
        return True
    if y_ok and z_ok and s_y == s_z and correct_y > correct_z:
        return True
    if (not y_ok) and (not z_ok) and correct_y > correct_z:
        return True
    return False


def mutate(z_i, z_best, z_r1, z_r2, factor: float) -> np.ndarray:
    z_i = np.asarray(z_i, dtype=np.float64)
    z_best = np.asarray(z_best, dtype=np.float64)
    z_r1 = np.asarray(z_r1, dtype=np.float64)
    z_r2 = np.asarray(z_r2, dtype=np.float64)
    return z_i + factor * (z_best - z_i) + factor * (z_r1 - z_r2)


def crossover(parent, mutant, uniforms, forced, cr: float, paired: bool) -> np.ndarray:
    parent = np.asarray(parent, dtype=np.float64)
    mutant = np.asarray(mutant, dtype=np.float64)
    child = parent.copy()
    if paired:
        n_layers = parent.shape[0] // 2
        for ell in range(n_layers):
            if uniforms[ell] <= cr or ell == forced:
                child[2 * ell : 2 * ell + 2] = mutant[2 * ell : 2 * ell + 2]
    else:
        for d in range(parent.shape[0]):
            if uniforms[d] <= cr or d == forced:
                child[d] = mutant[d]
    return child


def repair(candidate, anchor, alpha: float) -> np.ndarray:
    candidate = np.asarray(candidate, dtype=np.float64)
    anchor = np.asarray(anchor, dtype=np.float64)
    repaired = candidate.copy()
    for d in range(candidate.shape[0]):
        if candidate[d] < 0.0 or candidate[d] > 1.0:
            clipped = min(1.0, max(0.0, float(candidate[d])))
            repaired[d] = (1.0 - alpha) * clipped + alpha * anchor[d]
    return repaired


def floor_correct_count(correct_ckpt: int, n_examples: int, delta: float) -> int:
    """Smallest integer correct-count with accuracy at least A_ckpt - delta."""
    threshold = correct_ckpt - delta * n_examples
    nearest = round(threshold)
    if abs(threshold - nearest) < 1e-6:
        threshold = float(nearest)
    count = int(np.ceil(threshold - 1e-9))
    return max(0, min(n_examples, count))


class SearchResult:
    def __init__(self, z, correct, spikes, sop, curve_spikes, curve_correct, n_evals):
        self.z = z
        self.correct = int(correct)
        self.spikes = int(spikes)
        self.sop = int(sop)
        self.curve_spikes = curve_spikes
        self.curve_correct = curve_correct
        self.n_evals = int(n_evals)


def _better(s_a, c_a, s_b, c_b, floor_count) -> bool:
    return dominates(s_a, c_a, s_b, c_b, floor_count)


def run_afdc(
    evaluate,
    theta0,
    beta0,
    rng: np.random.Generator,
    cfg: AFDCConfig | None = None,
    *,
    decay: bool = True,
    anchor_repair: bool = True,
    paired_crossover: bool = True,
    tune_theta: bool = True,
    tune_beta: bool = True,
) -> SearchResult:
    """Run one AFDC search.

    evaluate(z) -> (spikes, correct, sop), all integers, on the fixed validation set.
    The first population member is the checkpoint. Evaluations number N(T+1).
    """
    if not tune_theta and not tune_beta:
        raise ValueError("At least one of tune_theta or tune_beta must be True")
    cfg = cfg or AFDCConfig()
    theta0 = np.asarray(theta0, dtype=np.float64)
    beta0 = np.asarray(beta0, dtype=np.float64)
    dim = 2 * theta0.shape[0]
    n = cfg.n_agents
    z = np.empty((n, dim), dtype=np.float64)
    z[0] = 0.5
    if n > 1:
        noise = rng.normal(0.0, cfg.sigma, size=(n - 1, dim))
        z[1:] = np.clip(0.5 + noise, 0.0, 1.0)
        if not tune_theta:
            z[1:, 0::2] = 0.5
        if not tune_beta:
            z[1:, 1::2] = 0.5

    spikes = np.empty(n, dtype=np.int64)
    correct = np.empty(n, dtype=np.int64)
    sop = np.empty(n, dtype=np.int64)
    curve_s = []
    curve_c = []
    best_s = None
    best_c = None

    def consider(s_i, c_i):
        nonlocal best_s, best_c
        if best_s is None or _better(s_i, c_i, best_s, best_c, floor_count):
            best_s = int(s_i)
            best_c = int(c_i)
        curve_s.append(best_s)
        curve_c.append(best_c)

    # Checkpoint evaluation defines the floor before any other comparison.
    spikes[0], correct[0], sop[0] = evaluate(z[0])
    n_examples = None
    # The caller does not pass n_examples. Recover the floor from delta and the
    # checkpoint accuracy by asking evaluate to return a correct count. The
    # floor count is computed once the caller supplies n_val through the
    # attribute on evaluate if present; otherwise delta is applied to the
    # ratio using n_val stored on the function.
    n_val = int(getattr(evaluate, "n_examples"))
    floor_count = floor_correct_count(int(correct[0]), n_val, cfg.delta)
    consider(spikes[0], correct[0])
    for i in range(1, n):
        spikes[i], correct[i], sop[i] = evaluate(z[i])
        consider(spikes[i], correct[i])

    best = 0
    for i in range(1, n):
        if _better(spikes[i], correct[i], spikes[best], correct[best], floor_count):
            best = i

    alpha = cfg.alpha if anchor_repair else 0.0
    for t in range(1, cfg.n_generations + 1):
        factor = scale_factor(t, cfg.n_generations, cfg.f_max, cfg.f_min if decay else cfg.f_max)
        anchor = z[best].copy()
        trials = np.empty_like(z)
        trial_s = np.empty(n, dtype=np.int64)
        trial_c = np.empty(n, dtype=np.int64)
        trial_e = np.empty(n, dtype=np.int64)
        for i in range(n):
            donors = rng.choice(n - 1, size=2, replace=False)
            # map choice from {0..n-2} excluding i into actual indices
            pool = [j for j in range(n) if j != i]
            r1, r2 = int(pool[donors[0]]), int(pool[donors[1]])
            mutant = mutate(z[i], anchor, z[r1], z[r2], factor)
            if paired_crossover:
                uniforms = rng.random(dim // 2)
                forced = int(rng.integers(0, dim // 2))
            else:
                uniforms = rng.random(dim)
                forced = int(rng.integers(0, dim))
            child = crossover(z[i], mutant, uniforms, forced, cfg.cr, paired_crossover)
            repaired = repair(child, anchor, alpha)
            if not tune_theta:
                repaired[0::2] = 0.5
            if not tune_beta:
                repaired[1::2] = 0.5
            trials[i] = repaired
            trial_s[i], trial_c[i], trial_e[i] = evaluate(repaired)
            consider(trial_s[i], trial_c[i])
        for i in range(n):
            if _better(trial_s[i], trial_c[i], spikes[i], correct[i], floor_count):
                z[i] = trials[i]
                spikes[i] = trial_s[i]
                correct[i] = trial_c[i]
                sop[i] = trial_e[i]
        best = 0
        for i in range(1, n):
            if _better(spikes[i], correct[i], spikes[best], correct[best], floor_count):
                best = i

    n_evals = n * (cfg.n_generations + 1)
    return SearchResult(z[best].copy(), correct[best], spikes[best], sop[best], curve_s, curve_c, n_evals)


def run_constrained_pso(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> SearchResult:
    """Synchronous particle swarm optimization under the Section 3 comparison rule.

    Particle 0 starts at the checkpoint with zero initial velocity. Personal and
    global bests update only via `_better`, preserving feasibility from evaluation 1
    while particle positions move by inertia and cognitive/social attraction.
    """
    cfg = cfg or AFDCConfig()
    n = cfg.n_agents
    dim = int(evaluate.dim)
    x = np.empty((n, dim), dtype=np.float64)
    v = np.zeros((n, dim), dtype=np.float64)
    x[0] = 0.5
    if n > 1:
        x[1:] = np.clip(0.5 + rng.normal(0.0, cfg.sigma, size=(n - 1, dim)), 0.0, 1.0)
        v[1:] = rng.uniform(-cfg.pso_vmax, cfg.pso_vmax, size=(n - 1, dim))

    pbest_x = x.copy()
    pbest_s = np.empty(n, dtype=np.int64)
    pbest_c = np.empty(n, dtype=np.int64)
    pbest_e = np.empty(n, dtype=np.int64)
    curve_s = []
    curve_c = []
    best_s = None
    best_c = None

    def consider(s_i, c_i):
        nonlocal best_s, best_c
        if best_s is None or _better(s_i, c_i, best_s, best_c, floor_count):
            best_s = int(s_i)
            best_c = int(c_i)
        curve_s.append(best_s)
        curve_c.append(best_c)

    pbest_s[0], pbest_c[0], pbest_e[0] = evaluate(x[0])
    n_val = int(getattr(evaluate, "n_examples"))
    floor_count = floor_correct_count(int(pbest_c[0]), n_val, cfg.delta)
    consider(pbest_s[0], pbest_c[0])
    for i in range(1, n):
        pbest_s[i], pbest_c[i], pbest_e[i] = evaluate(x[i])
        consider(pbest_s[i], pbest_c[i])

    gbest = 0
    for i in range(1, n):
        if _better(pbest_s[i], pbest_c[i], pbest_s[gbest], pbest_c[gbest], floor_count):
            gbest = i

    for t in range(1, cfg.n_generations + 1):
        w_t = cfg.pso_w_max - (cfg.pso_w_max - cfg.pso_w_min) * (t / cfg.n_generations)
        g_pos = pbest_x[gbest].copy()
        trial_x = np.empty_like(x)
        trial_s = np.empty(n, dtype=np.int64)
        trial_c = np.empty(n, dtype=np.int64)
        trial_e = np.empty(n, dtype=np.int64)
        for i in range(n):
            r1 = rng.random(dim)
            r2 = rng.random(dim)
            vel = w_t * v[i] + cfg.pso_c1 * r1 * (pbest_x[i] - x[i]) + cfg.pso_c2 * r2 * (g_pos - x[i])
            vel = np.clip(vel, -cfg.pso_vmax, cfg.pso_vmax)
            raw_x = x[i] + vel
            v[i] = np.where((raw_x < 0.0) | (raw_x > 1.0), 0.0, vel)
            x[i] = np.clip(raw_x, 0.0, 1.0)
            trial_x[i] = x[i]
            trial_s[i], trial_c[i], trial_e[i] = evaluate(x[i])
            consider(trial_s[i], trial_c[i])
        for i in range(n):
            if _better(trial_s[i], trial_c[i], pbest_s[i], pbest_c[i], floor_count):
                pbest_x[i] = trial_x[i]
                pbest_s[i] = trial_s[i]
                pbest_c[i] = trial_c[i]
                pbest_e[i] = trial_e[i]
        gbest = 0
        for i in range(1, n):
            if _better(pbest_s[i], pbest_c[i], pbest_s[gbest], pbest_c[gbest], floor_count):
                gbest = i

    n_evals = n * (cfg.n_generations + 1)
    return SearchResult(pbest_x[gbest].copy(), pbest_c[gbest], pbest_s[gbest], pbest_e[gbest], curve_s, curve_c, n_evals)


def run_random_search(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> SearchResult:
    """Uniform search in the unit box. The first draw is the checkpoint."""
    cfg = cfg or AFDCConfig()
    dim = None
    n_evals = cfg.n_agents * (cfg.n_generations + 1)
    curve_s, curve_c = [], []
    best_z = None
    best_s = best_c = best_e = None
    floor_count = None
    for k in range(n_evals):
        if k == 0:
            z = np.full(getattr(evaluate, "dim"), 0.5, dtype=np.float64)
        else:
            z = rng.random(getattr(evaluate, "dim"))
        s, c, e = evaluate(z)
        if k == 0:
            floor_count = floor_correct_count(int(c), int(evaluate.n_examples), cfg.delta)
            best_z, best_s, best_c, best_e = z.copy(), int(s), int(c), int(e)
        elif _better(s, c, best_s, best_c, floor_count):
            best_z, best_s, best_c, best_e = z.copy(), int(s), int(c), int(e)
        curve_s.append(best_s)
        curve_c.append(best_c)
    return SearchResult(best_z, best_c, best_s, best_e, curve_s, curve_c, n_evals)


def run_coordinate_search(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> SearchResult:
    """Walk one coordinate at a time, inside the same evaluation budget.

    Each step is kept only when it wins the Section 3 comparison. rng is unused;
    the walk is deterministic given the evaluator. The argument is accepted so
    callers can pass a seed the same way they do for the other searches.
    """
    del rng
    cfg = cfg or AFDCConfig()
    n_evals = cfg.n_agents * (cfg.n_generations + 1)
    dim = int(evaluate.dim)
    z = np.full(dim, 0.5, dtype=np.float64)
    s, c, e = evaluate(z)
    floor_count = floor_correct_count(int(c), int(evaluate.n_examples), cfg.delta)
    best_z, best_s, best_c, best_e = z.copy(), int(s), int(c), int(e)
    curve_s = [best_s]
    curve_c = [best_c]
    steps = (0.02, 0.05, 0.10, 0.20, 0.40)
    moves = [(d, sign, step) for d in range(dim) for sign in (1.0, -1.0) for step in steps]
    used = 1
    while used < n_evals:
        improved = False
        for d, sign, step in moves:
            if used >= n_evals:
                break
            proposal = best_z.copy()
            proposal[d] = min(1.0, max(0.0, float(best_z[d] + sign * step)))
            s, c, e = evaluate(proposal)
            used += 1
            if _better(s, c, best_s, best_c, floor_count):
                best_z, best_s, best_c, best_e = proposal.copy(), int(s), int(c), int(e)
                improved = True
            curve_s.append(best_s)
            curve_c.append(best_c)
        if not improved:
            break
    return SearchResult(best_z, best_c, best_s, best_e, curve_s, curve_c, used)


def run_local_gaussian(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> SearchResult:
    """(1+1) Gaussian search around the current best feasible agent."""
    cfg = cfg or AFDCConfig()
    n_evals = cfg.n_agents * (cfg.n_generations + 1)
    dim = int(evaluate.dim)
    z = np.full(dim, 0.5, dtype=np.float64)
    s, c, e = evaluate(z)
    floor_count = floor_correct_count(int(c), int(evaluate.n_examples), cfg.delta)
    best_z, best_s, best_c, best_e = z.copy(), int(s), int(c), int(e)
    curve_s = [best_s]
    curve_c = [best_c]
    for _ in range(1, n_evals):
        proposal = np.clip(best_z + rng.normal(0.0, cfg.sigma, size=dim), 0.0, 1.0)
        s, c, e = evaluate(proposal)
        if _better(s, c, best_s, best_c, floor_count):
            best_z, best_s, best_c, best_e = proposal.copy(), int(s), int(c), int(e)
        curve_s.append(best_s)
        curve_c.append(best_c)
    return SearchResult(best_z, best_c, best_s, best_e, curve_s, curve_c, n_evals)


def run_constrained_ga(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> SearchResult:
    """From-scratch real-coded Genetic Algorithm (SBX + polynomial mutation) under `_better`.

    Individual 0 starts at the checkpoint; remaining N-1 individuals share the
    same Gaussian neighborhood. Each generation produces N offspring via binary
    tournament selection, simulated binary crossover (SBX), and polynomial
    mutation, then keeps the top N individuals from parents U offspring.
    """
    cfg = cfg or AFDCConfig()
    n = cfg.n_agents
    dim = int(evaluate.dim)
    pop = np.empty((n, dim), dtype=np.float64)
    pop[0] = 0.5
    if n > 1:
        pop[1:] = np.clip(0.5 + rng.normal(0.0, cfg.sigma, size=(n - 1, dim)), 0.0, 1.0)

    spikes = np.empty(n, dtype=np.int64)
    correct = np.empty(n, dtype=np.int64)
    sop = np.empty(n, dtype=np.int64)
    curve_s = []
    curve_c = []
    best_s = None
    best_c = None

    def consider(s_i, c_i):
        nonlocal best_s, best_c
        if best_s is None or _better(s_i, c_i, best_s, best_c, floor_count):
            best_s = int(s_i)
            best_c = int(c_i)
        curve_s.append(best_s)
        curve_c.append(best_c)

    spikes[0], correct[0], sop[0] = evaluate(pop[0])
    floor_count = floor_correct_count(int(correct[0]), int(evaluate.n_examples), cfg.delta)
    consider(spikes[0], correct[0])
    for i in range(1, n):
        spikes[i], correct[i], sop[i] = evaluate(pop[i])
        consider(spikes[i], correct[i])

    def rank_key(s_i: int, c_i: int):
        feasible = c_i >= floor_count
        if feasible:
            return (0, int(s_i), -int(c_i))
        return (1, -int(c_i), int(s_i))

    def tournament() -> int:
        a, b = int(rng.integers(0, n)), int(rng.integers(0, n))
        return a if _better(spikes[a], correct[a], spikes[b], correct[b], floor_count) else b

    def sbx_pair(p1: np.ndarray, p2: np.ndarray):
        c1, c2 = p1.copy(), p2.copy()
        if rng.random() > cfg.ga_pc:
            return c1, c2
        for d in range(dim):
            if rng.random() <= 0.5 and abs(p1[d] - p2[d]) > 1e-12:
                u = rng.random()
                if u <= 0.5:
                    beta_q = (2.0 * u) ** (1.0 / (cfg.ga_eta_c + 1.0))
                else:
                    beta_q = (1.0 / (2.0 * (1.0 - u))) ** (1.0 / (cfg.ga_eta_c + 1.0))
                c1[d] = np.clip(0.5 * ((1.0 + beta_q) * p1[d] + (1.0 - beta_q) * p2[d]), 0.0, 1.0)
                c2[d] = np.clip(0.5 * ((1.0 - beta_q) * p1[d] + (1.0 + beta_q) * p2[d]), 0.0, 1.0)
        return c1, c2

    def poly_mutate(child: np.ndarray):
        pm = 1.0 / dim
        out = child.copy()
        for d in range(dim):
            if rng.random() < pm:
                u = rng.random()
                if u < 0.5:
                    delta_q = (2.0 * u) ** (1.0 / (cfg.ga_eta_m + 1.0)) - 1.0
                else:
                    delta_q = 1.0 - (2.0 * (1.0 - u)) ** (1.0 / (cfg.ga_eta_m + 1.0))
                out[d] = np.clip(out[d] + delta_q, 0.0, 1.0)
        return out

    for _ in range(cfg.n_generations):
        off_z = np.empty((n, dim), dtype=np.float64)
        off_s = np.empty(n, dtype=np.int64)
        off_c = np.empty(n, dtype=np.int64)
        off_e = np.empty(n, dtype=np.int64)
        idx = 0
        while idx < n:
            p1 = pop[tournament()]
            p2 = pop[tournament()]
            ch1, ch2 = sbx_pair(p1, p2)
            off_z[idx] = poly_mutate(ch1)
            idx += 1
            if idx < n:
                off_z[idx] = poly_mutate(ch2)
                idx += 1
        for i in range(n):
            off_s[i], off_c[i], off_e[i] = evaluate(off_z[i])
            consider(off_s[i], off_c[i])

        pool_z = np.vstack([pop, off_z])
        pool_s = np.concatenate([spikes, off_s])
        pool_c = np.concatenate([correct, off_c])
        pool_e = np.concatenate([sop, off_e])
        order = sorted(range(2 * n), key=lambda k: rank_key(int(pool_s[k]), int(pool_c[k])))[:n]
        pop = pool_z[order]
        spikes = pool_s[order]
        correct = pool_c[order]
        sop = pool_e[order]

    best = 0
    for i in range(1, n):
        if _better(spikes[i], correct[i], spikes[best], correct[best], floor_count):
            best = i
    n_evals = n * (cfg.n_generations + 1)
    return SearchResult(pop[best].copy(), correct[best], spikes[best], sop[best], curve_s, curve_c, n_evals)
