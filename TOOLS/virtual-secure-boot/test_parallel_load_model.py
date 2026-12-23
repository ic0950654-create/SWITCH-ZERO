import unittest
from parallel_load_model import evaluate


class ParallelLoadModelTests(unittest.TestCase):
    def test_all_paths_are_modeled_as_concurrent(self):
        result = evaluate({
            "paths": [
                {"name": "A", "synthetic_load": 40},
                {"name": "B", "synthetic_load": 40},
                {"name": "C", "synthetic_load": 40},
            ],
            "overload_threshold": 100,
            "post_recovery_security": "trusted",
        })
        self.assertEqual(result["concurrent_path_count"], 3)
        self.assertEqual(result["load_status"], "simulated_overload")

    def test_overload_then_trusted_recheck_still_never_authorizes_install(self):
        result = evaluate({
            "paths": [{"name": "A", "synthetic_load": 80},
                      {"name": "B", "synthetic_load": 80}],
            "overload_threshold": 100,
            "post_recovery_security": "trusted",
        })
        self.assertEqual(result["recovery_status"], "simulated_recovered")
        self.assertEqual(result["final_status"], "recovered_and_revalidated")
        self.assertEqual(result["android_installer"], "blocked")

    def test_rejected_recovery_check_fails_closed(self):
        result = evaluate({
            "paths": [{"name": "A", "synthetic_load": 10}],
            "post_recovery_security": "rejected",
        })
        self.assertEqual(result["final_status"], "security_recheck_blocked")
        self.assertEqual(result["android_installer"], "blocked")

    def test_unknown_recovery_check_fails_closed(self):
        result = evaluate({
            "paths": [{"name": "A", "synthetic_load": 10}],
        })
        self.assertEqual(result["final_status"], "security_recheck_blocked")
        self.assertEqual(result["android_installer"], "blocked")

    def test_rejects_too_many_paths(self):
        with self.assertRaises(ValueError):
            evaluate({"paths": [{"name": str(i), "synthetic_load": 1}
                                for i in range(9)]})

    def test_rejects_unbounded_synthetic_load(self):
        with self.assertRaises(ValueError):
            evaluate({"paths": [{"name": "A", "synthetic_load": 1000000}]})

    def test_no_overload_still_requires_recheck(self):
        result = evaluate({
            "paths": [{"name": "A", "synthetic_load": 5}],
            "overload_threshold": 100,
            "post_recovery_security": "trusted",
        })
        self.assertEqual(result["load_status"], "within_model_limit")
        self.assertEqual(result["final_status"], "recovered_and_revalidated")


if __name__ == "__main__":
    unittest.main()
