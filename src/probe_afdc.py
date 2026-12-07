"""AFDC with probe seeding and one midpoint retry.

The checkpoint, the axis probes, the three refinements, the population fill,
the ordinary trials, and the midpoint retries share one evaluation budget.
A coordinate vector that has already been measured does not spend a call.
"""

from __future__ import annotations

import numpy as np

from afdc import AFDCConfig, _better, crossover, floor_correct_count, mutate, repair, scale_factor

PROBE_STEP = 0.125


class _Budget:
    def __init__(self, evaluate, limit: int, cfg: AFDCConfig):
        self.evaluate = evaluate
        self.limit = limit
        self.cfg = cfg
        self.cache = {}
        self.network_evals = 0
        self.cache_hits = 0
        self.curve_s = []
        self.curve_c = []
        self.best_s = None
        self.best_c = None
        self.best_z = None
        self.floor = None
        self.base_s = None
        self.base_c = None

    def token(self, z):
        return tuple(np.round(np.asarray(z, dtype=np.float64), 10))

    def measure(self, z):
        z = np.asarray(z, dtype=np.float64).copy()
        token = self.token(z)
        if token in self.cache:
            self.cache_hits += 1
            spikes, correct, sop, _ = self.cache[token]
            return spikes, correct, sop
        if self.network_evals >= self.limit:
            return None
        spikes, correct, sop = self.evaluate(z)
        spikes, correct, sop = int(spikes), int(correct), int(sop)
        self.network_evals += 1
        if self.floor is None:
            self.base_s, self.base_c = spikes, correct
            self.floor = floor_correct_count(correct, int(self.evaluate.n_examples), self.cfg.delta)
        if self.best_s is None or _better(spikes, correct, self.best_s, self.best_c, self.floor):
            self.best_s, self.best_c = spikes, correct
            self.best_z = z.copy()
        self.curve_s.append(self.best_s)
        self.curve_c.append(self.best_c)
        self.cache[token] = (spikes, correct, sop, z.copy())
        return spikes, correct, sop


def _clip(value: float) -> float:
    return float(np.clip(value, 0.0, 1.0))


def run_probe_midpoint(evaluate, rng: np.random.Generator, cfg: AFDCConfig | None = None) -> dict:
    """Seed AFDC from axis probes, then retry a floor miss at the midpoint.

    evaluate(z) returns integer spikes, correct count, and synaptic operations.
    evaluate.dim is the coordinate count and evaluate.n_examples is the
    validation-set size. The returned record uses exactly
    n_agents * (n_generations + 1) network calls.
    """
    cfg = cfg or AFDCConfig()
    limit = cfg.n_agents * (cfg.n_generations + 1)
    budget = _Budget(evaluate, limit, cfg)
    dim = int(evaluate.dim)
    layers = dim // 2
    n = cfg.n_agents
    checkpoint = np.full(dim, 0.5, dtype=np.float64)
    budget.measure(checkpoint)
    probe_rows = []
    for layer in range(layers):
        for coord, sign in ((2 * layer, 1.0), (2 * layer + 1, -1.0)):
            z = checkpoint.copy()
            z[coord] = _clip(0.5 + sign * PROBE_STEP)
            spikes, correct, _ = budget.measure(z)
            probe_rows.append(
                {
                    "reduction": budget.base_s - spikes,
                    "feasible": correct >= budget.floor,
                    "coord": coord,
                    "sign": sign,
                }
            )
    for probe in sorted(probe_rows, key=lambda item: item["reduction"], reverse=True)[:3]:
        step = 0.25 if probe["feasible"] else PROBE_STEP / 2.0
        z = checkpoint.copy()
        z[probe["coord"]] = _clip(0.5 + probe["sign"] * step)
        budget.measure(z)
    probe_evals = budget.network_evals

    population = np.empty((n, dim), dtype=np.float64)
    spikes = np.empty(n, dtype=np.int64)
    correct = np.empty(n, dtype=np.int64)
    sop = np.empty(n, dtype=np.int64)
    population[0] = checkpoint
    spikes[0], correct[0], sop[0], _ = budget.cache[budget.token(checkpoint)]
    filled = 1
    seen = {budget.token(checkpoint)}
    improving = []
    for token, (s_i, c_i, e_i, z_i) in budget.cache.items():
        if token in seen:
            continue
        if c_i >= budget.floor and s_i < budget.base_s:
            seen.add(token)
            improving.append((s_i, -c_i, len(improving), z_i, e_i))
    seeded = 0
    for s_i, neg_c, _order, z_i, e_i in sorted(improving, key=lambda item: (item[0], item[1], item[2])):
        if filled >= n:
            break
        population[filled] = z_i
        spikes[filled], correct[filled], sop[filled] = s_i, -neg_c, e_i
        filled += 1
        seeded += 1
    while filled < n:
        draw = np.clip(0.5 + rng.normal(0.0, cfg.sigma, size=dim), 0.0, 1.0)
        scored = budget.measure(draw)
        if scored is None:
            break
        population[filled] = draw
        spikes[filled], correct[filled], sop[filled] = scored
        filled += 1
    if filled != n:
        raise RuntimeError(f"Population stopped at {filled} members before the budget was filled")
    best = 0
    for i in range(1, n):
        if _better(spikes[i], correct[i], spikes[best], correct[best], budget.floor):
            best = i

    retries = 0
    generations_completed = 0
    for t in range(1, cfg.n_generations + 1):
        if budget.network_evals >= limit:
            break
        factor = scale_factor(t, cfg.n_generations, cfg.f_max, cfg.f_min)
        anchor = population[best].copy()
        accepted = [None] * n
        complete = True
        for i in range(n):
            if budget.network_evals >= limit:
                complete = False
                break
            donors = rng.choice(n - 1, size=2, replace=False)
            pool = [j for j in range(n) if j != i]
            r1, r2 = int(pool[int(donors[0])]), int(pool[int(donors[1])])
            mutant = mutate(population[i], anchor, population[r1], population[r2], factor)
            uniforms = rng.random(dim // 2)
            forced = int(rng.integers(0, dim // 2))
            child = crossover(population[i], mutant, uniforms, forced, cfg.cr, True)
            repaired = repair(child, anchor, cfg.alpha)
            scored = budget.measure(repaired)
            accepted_z, accepted_s, accepted_c, accepted_e = repaired, scored[0], scored[1], scored[2]
            parent_ok = int(correct[i]) >= budget.floor
            overshot = accepted_c < budget.floor and accepted_s < int(spikes[i])
            if parent_ok and overshot and budget.network_evals < limit:
                retry = np.clip(population[i] + 0.5 * (repaired - population[i]), 0.0, 1.0)
                scored = budget.measure(retry)
                retries += 1
                accepted_z, accepted_s, accepted_c, accepted_e = retry, scored[0], scored[1], scored[2]
            accepted[i] = (accepted_z, accepted_s, accepted_c, accepted_e)
        updated = 0
        for i, item in enumerate(accepted):
            if item is None:
                break
            updated += 1
            trial_z, trial_s, trial_c, trial_e = item
            if _better(trial_s, trial_c, spikes[i], correct[i], budget.floor):
                population[i] = trial_z
                spikes[i], correct[i], sop[i] = trial_s, trial_c, trial_e
        best = 0
        for i in range(1, n):
            if _better(spikes[i], correct[i], spikes[best], correct[best], budget.floor):
                best = i
        if complete and updated == n:
            generations_completed += 1
        else:
            break
    if budget.network_evals != limit or len(budget.curve_s) != limit:
        raise RuntimeError(
            f"Expected {limit} network evaluations, recorded {budget.network_evals} "
            f"and a curve of {len(budget.curve_s)}"
        )
    if budget.best_c < budget.floor:
        raise RuntimeError("The selected setting misses the validation floor.")
    if budget.curve_s[-1] != budget.best_s or budget.curve_c[-1] != budget.best_c:
        raise RuntimeError("The saved curve does not end at the selected setting.")
    return {
        "z": budget.best_z,
        "spikes": int(budget.best_s),
        "correct": int(budget.best_c),
        "curve_spikes": budget.curve_s,
        "curve_correct": budget.curve_c,
        "n_evals": budget.network_evals,
        "cache_hits": budget.cache_hits,
        "probe_evals": probe_evals,
        "seeded_feasible_settings": seeded,
        "retries": retries,
        "generations_completed": generations_completed,
        "floor": int(budget.floor),
    }
