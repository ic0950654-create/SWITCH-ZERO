#!/usr/bin/env python3
"""Host-only Android installer planning gate; performs no installation or device I/O."""
import json
import sys
from pathlib import Path
from simulator import evaluate

REQUIRED_PACKAGE_FIELDS = ("name", "version", "artifact")

def build_plan(scenario, package):
    boot = evaluate(scenario)
    missing = [field for field in REQUIRED_PACKAGE_FIELDS
               if not isinstance(package.get(field), str) or not package[field].strip()]
    if boot["android_installer"] != "simulated_ready":
        return {"status": "blocked", "boot_model": boot,
                "missing_package_fields": missing,
                "action": "No install action; simulated boot gate did not pass."}
    if missing:
        return {"status": "blocked", "boot_model": boot,
                "missing_package_fields": missing,
                "action": "No install action; package metadata is incomplete."}
    return {"status": "dry_run_ready", "boot_model": boot,
            "package": {field: package[field] for field in REQUIRED_PACKAGE_FIELDS},
            "action": "Dry-run plan only. No files written and no console contacted."}

def main():
    if len(sys.argv) != 3:
        print("Usage: python installer_flow.py <scenario.json> <android_package.json>")
        return 2
    scenario = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    package = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    print(json.dumps(build_plan(scenario, package), ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
