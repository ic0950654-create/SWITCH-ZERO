import unittest
from package_route_model import evaluate


BASE = {
    "delivery_route": "managed_installer",
    "package_format": "zip",
    "boot_gate_status": "trusted",
    "artifact_integrity_status": "verified",
}


class PackageRouteModelTests(unittest.TestCase):
    def test_managed_route_passes_host_only_dry_run(self):
        self.assertEqual(evaluate(BASE)["status"], "dry_run_ready")

    def test_direct_route_is_also_supported(self):
        data = dict(BASE, delivery_route="direct_file")
        self.assertEqual(evaluate(data)["status"], "dry_run_ready")

    def test_alternate_route_does_not_bypass_boot_gate(self):
        data = dict(BASE, boot_gate_status="unknown")
        self.assertEqual(evaluate(data)["reason"], "boot_gate_not_trusted")

    def test_rejected_boot_gate_is_blocked(self):
        data = dict(BASE, boot_gate_status="rejected")
        self.assertEqual(evaluate(data)["status"], "blocked")

    def test_unverified_artifact_is_blocked(self):
        data = dict(BASE, artifact_integrity_status="unknown")
        self.assertEqual(evaluate(data)["reason"], "artifact_not_verified")

    def test_bad_hash_state_is_blocked(self):
        data = dict(BASE, artifact_integrity_status="mismatch")
        self.assertEqual(evaluate(data)["status"], "blocked")

    def test_unsupported_format_is_blocked(self):
        data = dict(BASE, package_format="apk")
        self.assertEqual(evaluate(data)["reason"], "unsupported_package_format")

    def test_unknown_route_is_blocked(self):
        data = dict(BASE, delivery_route="hidden_system_route")
        self.assertEqual(evaluate(data)["reason"], "unsupported_delivery_route")


if __name__ == "__main__":
    unittest.main()
