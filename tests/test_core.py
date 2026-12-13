import csv
import tempfile
import unittest
from pathlib import Path

from edgeflow.core import load_requests, run_policy, summarize


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.requests = load_requests("data/synthetic.csv")[:10]

    def test_budget_never_exceeded_and_fallback_recorded(self):
        rows = run_policy(self.requests, "remote", budget=0.002, cost=0.001)
        self.assertEqual(sum(r["remote_attempted"] for r in rows), 2)
        self.assertEqual(sum(r["fallback_reason"] == "budget" for r in rows), 8)
        self.assertAlmostEqual(summarize(rows, "remote")["simulated_cost_usd"], 0.002)

    def test_timeout_and_failure_fall_back(self):
        timeout = run_policy(self.requests, "remote", remote_ms=200, deadline_ms=100)
        failed = run_policy(self.requests, "remote", failure_rate=1)
        self.assertTrue(all(r["fallback_reason"] == "timeout" and r["route"] == "local" for r in timeout))
        self.assertTrue(all(r["fallback_reason"] == "remote_error" for r in failed))
        self.assertTrue(all(r["simulated_cost_usd"] > 0 for r in failed))

    def test_adaptive_avoids_predicted_timeout(self):
        rows = run_policy(self.requests, "adaptive", threshold=0, remote_ms=200, deadline_ms=100)
        self.assertTrue(any(r["fallback_reason"] == "predicted_deadline" for r in rows))
        self.assertFalse(any(r["remote_attempted"] for r in rows))

    def test_deterministic_failures(self):
        first = run_policy(self.requests, "remote", failure_rate=0.5)
        second = run_policy(self.requests, "remote", failure_rate=0.5)
        self.assertEqual(first, second)

    def test_reject_irregular_samples(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.csv"
            with path.open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["scene_id", "agent_id", "timestamp_ms", "x", "y"])
                for i, t in enumerate([0, 1, 2, 4, 5, 6, 7]):
                    w.writerow(["s", "a", t, i, 0])
            with self.assertRaisesRegex(ValueError, "Irregular"):
                load_requests(path)


if __name__ == "__main__":
    unittest.main()
