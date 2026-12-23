import unittest

from compare_manifests import compare, load_manifest


def manifest(version, evidence, components):
    return {"schema_version": 1, "firmware_version": version,
            "evidence_class": evidence, "components": components}


class ManifestTests(unittest.TestCase):
    def test_reports_added_removed_changed_and_unchanged(self):
        old = manifest("DEMO-A", "synthetic", [
            {"name": "browser", "version": "1", "sha256": None},
            {"name": "system-ui", "version": "2", "sha256": None},
            {"name": "network", "version": "3", "sha256": None},
        ])
        new = manifest("DEMO-B", "synthetic", [
            {"name": "browser", "version": "2", "sha256": None},
            {"name": "system-ui", "version": "2", "sha256": None},
            {"name": "new-module", "version": "1", "sha256": None},
        ])
        report = compare(old, new)
        self.assertEqual(report["summary"], {
            "added": 1, "removed": 1, "changed": 1, "unchanged": 1
        })
        self.assertEqual(report["changed_components"][0]["name"], "browser")
        self.assertEqual(report["added_components"], ["new-module"])
        self.assertEqual(report["removed_components"], ["network"])

    def test_duplicate_names_rejected(self):
        data = manifest("DEMO", "synthetic", [
            {"name": "x"}, {"name": "x"}
        ])
        with self.assertRaisesRegex(ValueError, "duplicate component"):
            validate_direct(data)

    def test_invalid_evidence_rejected(self):
        data = manifest("DEMO", "guess", [])
        with self.assertRaisesRegex(ValueError, "evidence_class"):
            validate_direct(data)

    def test_invalid_hash_rejected(self):
        data = manifest("DEMO", "synthetic", [
            {"name": "x", "sha256": "not-a-hash"}
        ])
        with self.assertRaisesRegex(ValueError, "64 lowercase hex"):
            validate_direct(data)


def validate_direct(data):
    import json
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "manifest.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return load_manifest(path)


if __name__ == "__main__":
    unittest.main()
