import json
import tempfile
import unittest
from pathlib import Path
from secure_installer_flow import build_secure_plan

SCENARIO = {key: "trusted" for key in ("bootrom_model", "package1_model", "handoff_model")}
PACKAGE = {"name": "synthetic Android", "version": "test-1", "artifact": "placeholder"}
IDENTITY = {"display_label": "SWITCH-ZERO Test Panel",
            "package_id": "org.switchzero.synthetic.systempanel",
            "signer_id": "TEST-ONLY-TRUSTED-SIGNER",
            "origin": "verified_system_partition"}

class SecureInstallerFlowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        payload = self.root / "payload.txt"
        payload.write_text("synthetic fixture only", encoding="utf-8")
        import hashlib
        digest = hashlib.sha256(payload.read_bytes()).hexdigest()
        self.manifest = self.root / "manifest.json"
        self.manifest.write_text(json.dumps({
            "name": "fixture", "version": "test-1",
            "artifact_path": "payload.txt", "sha256": digest
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_all_synthetic_checks_pass_dry_run_only(self):
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest)
        self.assertEqual(result["status"], "dry_run_ready")
        self.assertIn("No install", result["action"])

    def test_fake_system_label_blocks(self):
        fake = dict(IDENTITY, display_label="System Settings",
                    package_id="com.fake.settings", signer_id="FAKE", origin="user_data")
        result = build_secure_plan(SCENARIO, PACKAGE, fake, self.manifest)
        self.assertEqual(result["status"], "blocked")

    def test_rejected_boot_stage_blocks(self):
        scenario = dict(SCENARIO, package1_model="rejected")
        result = build_secure_plan(scenario, PACKAGE, IDENTITY, self.manifest)
        self.assertEqual(result["status"], "blocked")

    def test_artifact_hash_mismatch_blocks(self):
        data = json.loads(self.manifest.read_text(encoding="utf-8"))
        data["sha256"] = "0" * 64
        self.manifest.write_text(json.dumps(data), encoding="utf-8")
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest)
        self.assertEqual(result["status"], "blocked")

    def test_parallel_load_model_is_attached_but_never_authorizes_install(self):
        load = {
            "paths": [{"name": "A", "synthetic_load": 80},
                      {"name": "B", "synthetic_load": 80},
                      {"name": "C", "synthetic_load": 80}],
            "overload_threshold": 100,
            "post_recovery_security": "trusted",
        }
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest, load)
        self.assertEqual(result["parallel_load_result"]["load_status"], "simulated_overload")
        self.assertEqual(result["parallel_load_result"]["final_status"], "recovered_and_revalidated")
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["parallel_load_result"]["android_installer"], "blocked")

    def test_unknown_recovery_state_blocks_combined_flow(self):
        load = {"paths": [{"name": "A", "synthetic_load": 20}],
                "post_recovery_security": "unknown"}
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest, load)
        self.assertEqual(result["parallel_load_result"]["final_status"], "security_recheck_blocked")
        self.assertEqual(result["status"], "blocked")


    def test_alternate_routes_are_compared_in_combined_output(self):
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest,
                                   alternate_route={"package_format": "zip"})
        comparison = result["alternate_route_comparison"]
        self.assertEqual(comparison["status"], "comparison_complete")
        self.assertIn("direct_file", comparison["routes"])
        self.assertIn("managed_installer", comparison["routes"])
        self.assertEqual(result["status"], "dry_run_ready")

    def test_alternate_routes_cannot_override_failed_boot_gate(self):
        scenario = dict(SCENARIO, bootrom_model="rejected")
        result = build_secure_plan(scenario, PACKAGE, IDENTITY, self.manifest,
                                   alternate_route={"package_format": "zip"})
        self.assertEqual(result["alternate_route_comparison"]["status"], "blocked")
        self.assertEqual(result["status"], "blocked")

    def test_alternate_routes_reject_unsupported_format(self):
        result = build_secure_plan(SCENARIO, PACKAGE, IDENTITY, self.manifest,
                                   alternate_route={"package_format": "apk"})
        self.assertEqual(result["alternate_route_comparison"]["status"], "blocked")
        self.assertEqual(result["status"], "blocked")

if __name__ == "__main__":
    unittest.main()
