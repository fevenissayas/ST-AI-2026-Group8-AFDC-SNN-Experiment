"""Checks for probe-seeded AFDC and the saved DVS logs named in the paper."""

import json
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from afdc import AFDCConfig  # noqa: E402
from probe_afdc import run_probe_midpoint  # noqa: E402


def _toy_evaluate():
    def evaluate(z):
        z = np.asarray(z, dtype=np.float64)
        correct = 98 if np.all(z <= 0.70) else 90
        spikes = int(round(1000 - 400 * np.abs(z - 0.5).sum()))
        return spikes, correct, 0

    evaluate.n_examples = 110
    evaluate.dim = 4
    return evaluate


class ProbeSearchTest(unittest.TestCase):
    def test_small_search_spends_the_budget_and_holds_the_floor(self):
        cfg = AFDCConfig(n_agents=4, n_generations=4, sigma=0.05)
        result = run_probe_midpoint(_toy_evaluate(), np.random.default_rng(0), cfg)
        self.assertEqual(result["n_evals"], 20)
        self.assertEqual(len(result["curve_spikes"]), 20)
        self.assertEqual(result["probe_evals"], 8)
        self.assertGreaterEqual(result["correct"], result["floor"])
        self.assertEqual(result["spikes"], result["curve_spikes"][-1])
        self.assertGreaterEqual(result["retries"], 0)
        self.assertGreater(result["seeded_feasible_settings"], 0)

    def test_a_repeated_vector_does_not_spend_a_second_call(self):
        cfg = AFDCConfig(n_agents=4, n_generations=2)
        calls = {"n": 0}
        evaluate = _toy_evaluate()

        def counting(z):
            calls["n"] += 1
            return evaluate(z)

        counting.n_examples = evaluate.n_examples
        counting.dim = evaluate.dim
        result = run_probe_midpoint(counting, np.random.default_rng(1), cfg)
        self.assertEqual(result["n_evals"], calls["n"])
        self.assertEqual(result["n_evals"], 12)


class SavedDvsLogTest(unittest.TestCase):
    def test_convolutional_log_matches_the_checkpoint_in_the_paper(self):
        payload = json.loads((ROOT / "results/conv_dvs/conv_dvs_search.json").read_text())
        checkpoint = payload["checkpoint"]
        self.assertEqual(checkpoint["val_correct"], 98)
        self.assertEqual(checkpoint["val_n"], 110)
        self.assertEqual(checkpoint["test_correct"], 205)
        self.assertEqual(checkpoint["test_n"], 264)
        self.assertEqual(checkpoint["val_spikes"], 54214114)
        self.assertEqual(checkpoint["test_spikes"], 130820154)
        afdc = [row for row in payload["rows"] if row["method"] == "afdc"]
        self.assertEqual(len(afdc), 30)
        self.assertTrue(all(row["n_evals"] == 620 and row["floor_held"] for row in afdc))

    def test_probe_log_matches_the_reported_comparison(self):
        payload = json.loads((ROOT / "results/conv_dvs/combined_afdc.json").read_text())
        rows = payload["rows"]
        summary = payload["summary"]
        self.assertEqual(len(rows), 30)
        self.assertTrue(all(row["n_evals"] == 620 and row["floor_held"] for row in rows))
        self.assertEqual(summary["floor_held"], 30)
        self.assertEqual(summary["val_spikes_lower_than_logged_afdc"], 15)
        self.assertAlmostEqual(summary["val_savings_mean"], 21.66831771273928, places=6)
        self.assertAlmostEqual(summary["test_savings_mean"], 21.11009628276899, places=6)
        self.assertTrue((ROOT / "notebooks/dvs_combined_afdc.ipynb").is_file())


if __name__ == "__main__":
    unittest.main()
