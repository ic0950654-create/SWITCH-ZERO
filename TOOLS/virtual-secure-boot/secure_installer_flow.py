#!/usr/bin/env python3
"""Host-only combined gate: virtual boot, synthetic identity, and package integrity."""
import json
import sys
from pathlib import Path
from installer_flow import build_plan
from identity_security_test import audit_identity
from package_inspector import inspect_manifest

def build_secure_plan(scenario, package, identity, manifest_path):
    boot_package = build_plan(scenario, package)
    identity_result = audit_identity(identity)
    package_result = inspect_manifest(manifest_path)
    checks = {
        "boot_and_metadata": boot_package["status"],
        "synthetic_identity": identity_result["status"],
        "artifact_integrity": package_result["status"],
    }
    passed = all(value in ("dry_run_ready", "simulated_trusted", "verified")
                 for value in checks.values())
    return {
        "status": "dry_run_ready" if passed else "blocked",
        "checks": checks,
        "identity_result": identity_result,
        "package_result": package_result,
        "boot_and_metadata_result": boot_package,
        "action": ("All host-only checks passed. No install, device access, USB, or storage writes."
                   if passed else
                   "At least one host-only check failed. No install or device access performed."),
        "limitation": "Synthetic identity policy and virtual boot states do not authenticate or unlock a real Nintendo Switch."
    }

def main():
    if len(sys.argv) != 5:
        print("Usage: python secure_installer_flow.py <scenario.json> <package.json> <identity.json> <manifest.json>")
        return 2
    paths = [Path(value) for value in sys.argv[1:]]
    scenario, package, identity = [json.loads(p.read_text(encoding="utf-8")) for p in paths[:3]]
    result = build_secure_plan(scenario, package, identity, paths[3])
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "dry_run_ready" else 1

if __name__ == "__main__":
    raise SystemExit(main())
