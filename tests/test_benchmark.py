"""Checks that the search, 3-layer LIF gradients, direct-BP neuron gradients, and signed-rank test match Section 3."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from afdc import (  # noqa: E402
    AFDCConfig,
    crossover,
    decode,
    dominates,
    floor_correct_count,
    mutate,
    repair,
    run_afdc,
    run_constrained_ga,
    run_constrained_pso,
    run_local_gaussian,
    run_random_search,
    scale_factor,
)
from data import encode_events, stratified_split  # noqa: E402
from lif import (  # noqa: E402
    adam_train,
    forward_network,
    hard_spike,
    init_weights,
    loss_and_grads,
    neuron_param_grads,
    nll_from_counts,
    predict_chunk,
    smooth_spike,
)
from statsutil import exact_wilcoxon_p_no_ties, holm, wilcoxon_signed_rank  # noqa: E402


class WalkthroughTest(unittest.TestCase):
    def test_scale_and_mutation_match_section_3(self):
        factor = scale_factor(6, 30, 0.90, 0.40)
        self.assertAlmostEqual(factor, 0.80)
        z2 = np.array([0.80, 0.30])
        z1 = np.array([0.50, 0.50])
        z3 = np.array([0.90, 0.20])
        z4 = np.array([0.20, 0.90])
        mutant = mutate(z2, z1, z3, z4, factor)
        np.testing.assert_allclose(mutant, [1.12, -0.10])
        child = crossover(z2, mutant, np.array([0.97]), forced=0, cr=0.90, paired=True)
        np.testing.assert_allclose(child, mutant)
        repaired = repair(child, z1, 0.50)
        np.testing.assert_allclose(repaired, [0.75, 0.25])

    def test_decode_matches_section_3(self):
        cfg = AFDCConfig()
        theta, beta = decode(np.array([0.75, 0.25]), np.array([1.0]), np.array([0.80]), cfg)
        self.assertAlmostEqual(theta[0], 1.425)
        self.assertAlmostEqual(beta[0], 0.620)
        theta_c, beta_c = decode(np.array([0.50, 0.50]), np.array([1.0]), np.array([0.80]), cfg)
        self.assertAlmostEqual(theta_c[0], 1.0)
        self.assertAlmostEqual(beta_c[0], 0.80)
        parent_t, parent_b = decode(np.array([0.80, 0.30]), np.array([1.0]), np.array([0.80]), cfg)
        self.assertAlmostEqual(parent_t[0], 1.510)
        self.assertAlmostEqual(parent_b[0], 0.656)
        corner_t, corner_b = decode(np.array([1.0, 0.0]), np.array([1.0]), np.array([0.80]), cfg)
        self.assertAlmostEqual(corner_t[0], 1.850)
        self.assertAlmostEqual(corner_b[0], 0.440)

    def test_floor_rejection_and_acceptance(self):
        n = 1000
        correct_ckpt = 900
        floor = floor_correct_count(correct_ckpt, n, 0.01)
        self.assertEqual(floor, 890)
        self.assertFalse(dominates(190, 860, 480, 900, floor))
        self.assertTrue(dominates(310, 900, 480, 900, floor))
        self.assertTrue(dominates(310, 900, 400, 900, floor))
        self.assertFalse(dominates(10, 800, 400, 900, floor))
        self.assertTrue(dominates(300, 895, 400, 900, floor))
        self.assertFalse(dominates(450, 899, 400, 900, floor))

    def test_floor_count_on_the_experiment_size(self):
        self.assertEqual(floor_correct_count(5400, 6000, 0.01), 5340)
        self.assertGreaterEqual(5400, floor_correct_count(5400, 6000, 0.01))


class SearchInvariantTest(unittest.TestCase):
    def test_budget_and_feasibility(self):
        cfg = AFDCConfig(n_agents=6, n_generations=3, sigma=0.15)
        calls = {"n": 0}

        def evaluate(z):
            calls["n"] += 1
            correct = 90 if z[0] <= 0.8 else 70
            spikes = int(round(1000 + 800 * z[0]))
            return spikes, correct, 0

        evaluate.n_examples = 100
        evaluate.dim = 2
        result = run_afdc(
            evaluate,
            theta0=np.array([1.0]),
            beta0=np.array([0.8]),
            rng=np.random.default_rng(0),
            cfg=cfg,
        )
        self.assertEqual(result.n_evals, 6 * 4)
        self.assertEqual(calls["n"], 24)
        self.assertEqual(len(result.curve_spikes), 24)
        floor = floor_correct_count(90, 100, cfg.delta)
        self.assertGreaterEqual(result.correct, floor)
        self.assertEqual(result.spikes, result.curve_spikes[-1])

    def test_clip_only_ablation_stays_inside_the_box(self):
        cfg = AFDCConfig(n_agents=5, n_generations=2)

        def evaluate(z):
            self.assertTrue(np.all(z >= -1e-12) and np.all(z <= 1 + 1e-12))
            return int(1000 * z.sum()), 50, 0

        evaluate.n_examples = 50
        evaluate.dim = 6
        run_afdc(
            evaluate,
            theta0=np.ones(3),
            beta0=np.full(3, 0.8),
            rng=np.random.default_rng(1),
            cfg=cfg,
            anchor_repair=False,
        )


class GradientTest(unittest.TestCase):
    def test_smooth_bptt_matches_finite_differences(self):
        rng = np.random.default_rng(2)
        frames = rng.random((4, 3, 3)).astype(np.float32)
        labels = np.array([0, 1, 0, 1])
        weights = init_weights(3, 3, 2, 2, rng, beta=0.7, theta=0.4)
        loss, grads, _ = loss_and_grads(frames, labels, weights, smooth_spike)
        self.assertTrue(np.isfinite(loss))
        eps = 1e-3
        w1 = weights[0]
        numeric = np.zeros_like(w1)
        for index in np.ndindex(w1.shape):
            up = w1.copy()
            down = w1.copy()
            up[index] += eps
            down[index] -= eps
            up_w = (up, *weights[1:])
            down_w = (down, *weights[1:])
            loss_up, _, _ = loss_and_grads(frames, labels, up_w, smooth_spike)
            loss_down, _, _ = loss_and_grads(frames, labels, down_w, smooth_spike)
            numeric[index] = (loss_up - loss_down) / (2 * eps)
        np.testing.assert_allclose(grads[0], numeric, rtol=1e-3, atol=1e-4)

    def test_neuron_param_grads_match_finite_differences(self):
        rng = np.random.default_rng(7)
        frames = rng.random((4, 3, 3)).astype(np.float32)
        labels = np.array([0, 1, 0, 1])
        weights = init_weights(3, 3, 2, 2, rng, beta=0.75, theta=0.5)
        lam = 0.05
        loss, gb, gt = neuron_param_grads(frames, labels, weights, spike_penalty=lam, spike_fn=smooth_spike)
        self.assertTrue(np.isfinite(loss))
        eps = 1e-3
        for ell in range(3):
            b_up = weights[6].copy()
            b_dn = weights[6].copy()
            b_up[ell] += eps
            b_dn[ell] -= eps
            lu, _, _ = neuron_param_grads(frames, labels, (*weights[:6], b_up, weights[7]), lam, smooth_spike)
            ld, _, _ = neuron_param_grads(frames, labels, (*weights[:6], b_dn, weights[7]), lam, smooth_spike)
            self.assertAlmostEqual(float(gb[ell]), (lu - ld) / (2 * eps), places=3)

            t_up = weights[7].copy()
            t_dn = weights[7].copy()
            t_up[ell] += eps
            t_dn[ell] -= eps
            lu, _, _ = neuron_param_grads(frames, labels, (*weights[:7], t_up), lam, smooth_spike)
            ld, _, _ = neuron_param_grads(frames, labels, (*weights[:7], t_dn), lam, smooth_spike)
            self.assertAlmostEqual(float(gt[ell]), (lu - ld) / (2 * eps), places=3)

    def test_hard_network_learns_a_separable_pattern(self):
        rng = np.random.default_rng(3)
        n, steps, din = 64, 4, 2
        frames = np.zeros((n, steps, din), dtype=np.float32)
        labels = np.zeros(n, dtype=np.int64)
        labels[n // 2 :] = 1
        frames[: n // 2, :, 0] = 1.0
        frames[n // 2 :, :, 1] = 1.0
        weights = init_weights(din, 6, 4, 2, rng)
        trained, history = adam_train(frames, labels, weights, steps=15, lr=0.05, rng=rng, batch_size=32)
        self.assertLess(history[-1], history[0])
        _, pred, _, _, _, _ = predict_chunk(frames, trained)
        accuracy = (pred == labels).mean()
        self.assertGreater(accuracy, 0.9)

    def test_nll_gradient_is_softmax_minus_label(self):
        counts = np.array([[2.0, 0.0], [0.0, 3.0]])
        labels = np.array([0, 1])
        _, grad = nll_from_counts(counts, labels)
        self.assertEqual(grad.shape, (2, 2))
        self.assertAlmostEqual(grad.sum(), 0.0, places=5)


class StatsTest(unittest.TestCase):
    def test_exact_signed_rank_for_three_differences(self):
        p = exact_wilcoxon_p_no_ties(np.array([1.0, 2.0, 3.0]))
        self.assertAlmostEqual(p, 0.25)

    def test_normal_approximation_detects_a_complete_shift(self):
        x = np.arange(1, 21, dtype=np.float64)
        y = np.zeros(20)
        _, p, n = wilcoxon_signed_rank(x, y)
        self.assertEqual(n, 20)
        self.assertLess(p, 0.001)

    def test_identical_samples_have_p_one(self):
        _, p, n = wilcoxon_signed_rank([1.0, 2.0, 3.0], [1.0, 2.0, 3.0])
        self.assertEqual(n, 0)
        self.assertEqual(p, 1.0)

    def test_holm_orders_three_p_values(self):
        adjusted = holm([0.01, 0.04, 0.03])
        np.testing.assert_allclose(adjusted, [0.03, 0.06, 0.06])


class AccountingTest(unittest.TestCase):
    def test_default_budget_is_620_and_starts_at_the_checkpoint(self):
        cfg = AFDCConfig()
        self.assertEqual(cfg.n_agents * (cfg.n_generations + 1), 620)
        calls = {"n": 0}

        def evaluate(z):
            calls["n"] += 1
            self.assertTrue(np.all(z >= -1e-12) and np.all(z <= 1 + 1e-12))
            spikes = int(round(5000 + 1000 * z.sum()))
            return spikes, 95, int(z.sum() * 10)

        evaluate.n_examples = 100
        evaluate.dim = 6
        theta0 = np.ones(3)
        beta0 = np.full(3, 0.8)
        afdc = run_afdc(evaluate, theta0, beta0, np.random.default_rng(4), cfg)
        pso = run_constrained_pso(evaluate, np.random.default_rng(4), cfg)
        ga = run_constrained_ga(evaluate, np.random.default_rng(4), cfg)
        theta_only = run_afdc(evaluate, theta0, beta0, np.random.default_rng(4), cfg, tune_beta=False)
        beta_only = run_afdc(evaluate, theta0, beta0, np.random.default_rng(4), cfg, tune_theta=False)
        random_result = run_random_search(evaluate, np.random.default_rng(4), cfg)
        local = run_local_gaussian(evaluate, np.random.default_rng(4), cfg)
        self.assertEqual(calls["n"], 620 * 7)
        np.testing.assert_allclose(theta_only.z[1::2], 0.5)
        np.testing.assert_allclose(beta_only.z[0::2], 0.5)
        for result in (afdc, pso, ga, theta_only, beta_only, random_result, local):
            self.assertEqual(result.n_evals, 620)
            self.assertEqual(len(result.curve_spikes), 620)
            self.assertEqual(result.curve_spikes[0], 5000 + 1000 * 3)  # six coordinates at 1/2
            self.assertEqual(result.spikes, result.curve_spikes[-1])
            self.assertGreaterEqual(result.correct, floor_correct_count(95, 100, cfg.delta))

    def test_training_forward_and_evaluation_count_the_same_spikes(self):
        rng = np.random.default_rng(5)
        frames = rng.integers(0, 2, size=(7, 5, 6)).astype(np.float32)
        weights = init_weights(6, 5, 4, 3, rng, beta=0.8, theta=1.0)
        (_, s1, _), (_, s2, _), (_, s3, _) = forward_network(frames, weights, hard_spike)
        spikes, pred, sop, int_sop, lsp, counts = predict_chunk(frames, weights)
        self.assertEqual(spikes, int(s1.sum() + s2.sum() + s3.sum()))
        self.assertEqual(lsp, (int(s1.sum()), int(s2.sum()), int(s3.sum())))
        np.testing.assert_array_equal(pred, counts.argmax(axis=1))
        np.testing.assert_array_equal(counts, s3.sum(axis=1).astype(np.int64))
        active = np.count_nonzero(frames > 0.0, axis=(1, 2))
        expected_int = int(s1.sum() * weights[2].shape[1] + s2.sum() * weights[4].shape[1])
        expected_sop = int(active.sum() * weights[0].shape[1] + expected_int)
        self.assertEqual(int_sop, expected_int)
        self.assertEqual(sop, expected_sop)

    def test_encoder_keeps_only_the_declared_window(self):
        x = np.array([0, 1, 33], dtype=np.int16)
        y = np.array([0, 0, 33], dtype=np.int16)
        p = np.array([0, 1, 0], dtype=np.int16)
        t = np.array([0, 100, 300_000], dtype=np.int64)
        frame, kept, valid = encode_events(x, y, p, t, 34, 34, 2, 10, 30_000)
        self.assertEqual(valid, 3)
        self.assertEqual(kept, 2)
        self.assertEqual(frame.shape, (10, 17 * 17 * 2))
        self.assertEqual(int(frame[0, 0]), 1)
        self.assertEqual(int(frame[0, 1]), 1)
        self.assertEqual(int(frame.sum()), 2)

    def test_split_is_stratified_and_disjoint(self):
        labels = np.repeat(np.arange(10), 100)
        train_idx, val_idx = stratified_split(labels, 0.10, 2026)
        self.assertEqual(len(set(train_idx).intersection(val_idx)), 0)
        self.assertEqual(len(train_idx) + len(val_idx), len(labels))
        for label in range(10):
            self.assertEqual(int(np.sum(labels[val_idx] == label)), 10)

    def test_training_does_not_read_the_held_out_rows(self):
        frames = np.zeros((6, 2, 2), dtype=np.float32)
        frames[:, :, 0] = 1.0
        labels = np.array([0, 0, 0, 1, 1, 1])
        seen = []

        class Recorder:
            def __getitem__(self, idx):
                seen.extend(np.asarray(idx).tolist())
                return frames[idx]

        weights = init_weights(2, 4, 3, 2, np.random.default_rng(0))
        index = np.array([0, 1, 2])
        adam_train(Recorder(), labels, weights, steps=1, lr=0.01, rng=np.random.default_rng(0), batch_size=2, index=index)
        self.assertTrue(set(seen).issubset({0, 1, 2}))
        self.assertGreater(len(seen), 0)


if __name__ == "__main__":
    unittest.main()
