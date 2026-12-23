import unittest
from installer_flow import build_plan

SUCCESS = {stage: "trusted" for stage in
           ("bootrom_model", "package1_model", "handoff_model")}
PACKAGE = {"name": "Switchroot Android test image",
           "version": "test-only", "artifact": "android-image-placeholder"}

class InstallerFlowTests(unittest.TestCase):
    def test_valid_synthetic_gate_creates_dry_run_plan(self):
        result = build_plan(SUCCESS, PACKAGE)
        self.assertEqual(result["status"], "dry_run_ready")
        self.assertIn("No files written", result["action"])

    def test_rejected_virtual_stage_blocks(self):
        scenario = dict(SUCCESS, package1_model="rejected")
        self.assertEqual(build_plan(scenario, PACKAGE)["status"], "blocked")

    def test_unknown_virtual_stage_blocks(self):
        scenario = {"bootrom_model": "trusted"}
        self.assertEqual(build_plan(scenario, PACKAGE)["status"], "blocked")

    def test_incomplete_package_metadata_blocks(self):
        self.assertEqual(build_plan(SUCCESS, {"name": "test"})["status"], "blocked")

if __name__ == "__main__":
    unittest.main()
