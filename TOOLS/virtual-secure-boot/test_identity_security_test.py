import unittest
from identity_security_test import audit_identity, TRUST_POLICY

class IdentitySecurityTests(unittest.TestCase):
    def test_cosmetic_system_label_does_not_trust_wrong_package(self):
        result = audit_identity({"display_label": "System Settings",
            "package_id": "com.fake.settings", "signer_id": "FAKE",
            "origin": "user_data"})
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["reason"], "system_label_spoof_attempt")

    def test_missing_identity_evidence_blocks(self):
        self.assertEqual(audit_identity({"display_label": "Android System"})["status"], "blocked")

    def test_wrong_signer_blocks(self):
        candidate = dict(TRUST_POLICY, signer_id="OTHER")
        self.assertEqual(audit_identity(candidate)["status"], "blocked")

    def test_wrong_origin_blocks(self):
        candidate = dict(TRUST_POLICY, origin="user_data")
        self.assertEqual(audit_identity(candidate)["status"], "blocked")

    def test_synthetic_policy_match_passes_model_only(self):
        self.assertEqual(audit_identity(TRUST_POLICY)["status"], "simulated_trusted")

if __name__ == "__main__":
    unittest.main()
