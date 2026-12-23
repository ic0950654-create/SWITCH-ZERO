import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from package_inspector import inspect_manifest

class PackageInspectorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.payload = self.root / "payload.img"
        self.payload.write_bytes(b"synthetic android image fixture")
        self.manifest = self.root / "manifest.json"
        self.data = {
            "name": "Synthetic Android fixture",
            "version": "test-1",
            "artifact_path": "payload.img",
            "sha256": hashlib.sha256(self.payload.read_bytes()).hexdigest()
        }
        self.write_manifest()

    def tearDown(self):
        self.temp.cleanup()

    def write_manifest(self):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")

    def test_valid_hash_is_verified(self):
        self.assertEqual(inspect_manifest(self.manifest)["status"], "verified")

    def test_changed_file_is_blocked(self):
        self.payload.write_bytes(b"changed")
        self.assertEqual(inspect_manifest(self.manifest)["reason"], "sha256_mismatch")

    def test_missing_artifact_is_blocked(self):
        self.payload.unlink()
        self.assertEqual(inspect_manifest(self.manifest)["reason"], "artifact_not_found")

    def test_parent_traversal_is_blocked(self):
        self.data["artifact_path"] = "../outside.img"
        self.write_manifest()
        self.assertEqual(inspect_manifest(self.manifest)["reason"], "unsafe_artifact_path")

    def test_missing_hash_is_blocked(self):
        del self.data["sha256"]
        self.write_manifest()
        self.assertEqual(inspect_manifest(self.manifest)["reason"], "missing_metadata")

    def test_unsupported_extension_is_blocked(self):
        self.data["artifact_path"] = "payload.exe"
        self.write_manifest()
        self.assertEqual(inspect_manifest(self.manifest)["reason"], "unsupported_file_type")

if __name__ == "__main__":
    unittest.main()
