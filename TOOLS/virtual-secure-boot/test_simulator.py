import unittest
from simulator import evaluate

class VirtualBootTests(unittest.TestCase):
    def test_all_synthetic_stages_pass(self):
        scenario = {stage: "trusted" for stage in
                    ("bootrom_model", "package1_model", "handoff_model")}
        self.assertEqual(evaluate(scenario)["android_installer"], "simulated_ready")

    def test_rejected_stage_blocks_installer(self):
        scenario = {"bootrom_model": "trusted", "package1_model": "rejected"}
        result = evaluate(scenario)
        self.assertEqual(result["android_installer"], "blocked")
        self.assertEqual(result["stages"][-1]["status"], "blocked")

    def test_unknown_fails_closed(self):
        result = evaluate({"bootrom_model": "trusted"})
        self.assertEqual(result["android_installer"], "blocked")
        self.assertEqual(result["stages"][-1]["status"], "unknown")

    def test_empty_scenario_fails_closed(self):
        self.assertEqual(evaluate({})["android_installer"], "blocked")

if __name__ == "__main__":
    unittest.main()
