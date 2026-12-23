#!/usr/bin/env python3
"""Read-only host-side preflight for a Switch Android SD-card bundle.

This tool validates metadata and expected files only. It does not execute payloads,
modify partitions, communicate with a console, or bypass boot security.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

REQUIRED_FOLDERS = ("DOCUMENTS", "ANDROID_COMPANION", "HOST_TOOLS", "RESULTS")


def inspect_bundle(root: Path) -> dict[str, Any]:
    root = root.resolve()
    manifest_path = root / "manifest.json"
    errors: list[str] = []
    warnings: list[str] = []

    if not manifest_path.is_file():
        return {"status": "blocked", "errors": ["manifest.json is missing"], "warnings": []}

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "blocked", "errors": [f"manifest.json cannot be read: {exc}"], "warnings": []}

    if manifest.get("project") != "SWITCH-ZERO":
        errors.append("unexpected project name")
    if manifest.get("package_type") != "sd_card_storage_bundle":
        errors.append("package_type must be sd_card_storage_bundle")

    execution_status = manifest.get("execution_status")
    if execution_status != "NOT_EXECUTABLE_ON_STOCK_SWITCH":
        warnings.append("execution_status is not the expected stock-Switch limitation marker")

    declared = set(manifest.get("folders", []))
    for folder in REQUIRED_FOLDERS:
        if f"{folder}/" not in declared:
            errors.append(f"manifest does not declare {folder}/")
        if not (root / folder).is_dir():
            errors.append(f"required folder is missing: {folder}/")

    target = manifest.get("target_device", {})
    if target.get("model") != "Nintendo Switch V2 / Mariko":
        warnings.append("manifest target is not Nintendo Switch V2 / Mariko")
    if target.get("modchip") is not False or target.get("stock_state") is not True:
        warnings.append("manifest does not describe the expected stock/no-modchip setup")

    files_checked = 0
    for path in root.rglob("*"):
        if path.is_file():
            try:
                path.resolve().relative_to(root)
            except ValueError:
                errors.append(f"path escapes bundle root: {path}")
                continue
            # Read files in chunks to verify they are accessible without executing them.
            digest = hashlib.sha256()
            try:
                with path.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(chunk)
                files_checked += 1
            except OSError as exc:
                errors.append(f"cannot read {path.relative_to(root)}: {exc}")

    status = "blocked" if errors else "ready_for_manual_review"
    return {
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "files_checked": files_checked,
        "execution": "none",
        "console_access": False,
        "installation_performed": False,
        "sha256_read_check": "completed" if not errors else "incomplete",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sd_root", type=Path, help="path to the extracted SWITCH-ZERO bundle")
    args = parser.parse_args()
    result = inspect_bundle(args.sd_root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "ready_for_manual_review" else 2


if __name__ == "__main__":
    raise SystemExit(main())
