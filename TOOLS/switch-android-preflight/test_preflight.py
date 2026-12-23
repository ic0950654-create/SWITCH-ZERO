import json
import shutil
import tempfile
import unittest
from pathlib import Path

from preflight import REQUIRED_FOLDERS, inspect_bundle


class PreflightTests(unittest.TestCase):
    def make_bundle(self, root: Path) -> None:
        manifest = {
            "project": "SWITCH-ZERO",
            "package_type": "sd_card_storage_bundle",
            "execution_status": "NOT_EXECUTABLE_ON_STOCK_SWITCH",
            "target_device": {
                "model": "Nintendo Switch V2 / Mariko",
                "modchip": False,
                "stock_state": True,
            },
            "folders": [f"{name}/" for name in REQUIRED_FOLDERS],
        }
        (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        for name in REQUIRED_FOLDERS:
            folder = root / name
            folder.mkdir()
            (folder / "placeholder.txt").write_text("test-only", encoding="utf-8")

    def test_valid_bundle_is_manual_review_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_bundle(root)
            result = inspect_bundle(root)
            self.assertEqual(result["status"], "ready_for_manual_review")
            self.assertFalse(result["console_access"])
            self.assertFalse(result["installation_performed"])
            self.assertEqual(result["execution"], "none")
            self.assertGreaterEqual(result["files_checked"], 5)

    def test_missing_required_folder_blocks(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_bundle(root)
            shutil.rmtree(root / "HOST_TOOLS")
            result = inspect_bundle(root)
            self.assertEqual(result["status"], "blocked")
            self.assertTrue(any("HOST_TOOLS" in item for item in result["errors"]))

    def test_invalid_json_blocks(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "manifest.json").write_text("{broken", encoding="utf-8")
            result = inspect_bundle(root)
            self.assertEqual(result["status"], "blocked")

    def test_wrong_project_blocks(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_bundle(root)
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
            manifest["project"] = "OTHER"
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            result = inspect_bundle(root)
            self.assertEqual(result["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
