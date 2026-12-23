#!/usr/bin/env python3
"""Host-only combined gate with optional concurrent-load recovery modeling."""
import json
import sys
from pathlib import Path
from installer_flow import build_plan
from identity_security_test import audit_identity
from package_inspector import inspect_manifest
from parallel_load_model import evaluate as evaluate_parallel_load


def build_secure_plan(scenario, package, identity, manifest_path, parallel_load=None):
    boot_package = build_plan(scenario, package)
    identity_result = audit_identity(identity)
    package_result = inspect_manifest(manifest_path)
    parallel_result = (evaluate_parallel_load(parallel_load)
                       if parallel_load is not None else None)
    checks = {
        "boot_and_metadata": boot_package["status"],
        "synthetic_identity": identity_result["status"],
        "artifact_integrity": package_result["status"],
    }
    if parallel_result is not None:
        # The load/recovery model is diagnostic only and never grants install permission.
        checks["parallel_load_diagnostic"] = "diagnostic_only_blocked"
    passed = all(value in ("dry_run_ready", "simulated_trusted", "verified")
                 for value in checks.values())
    return {
        "status": "dry_run_ready" if passed else "blocked",
        "checks": checks,
        "identity_result": identity_result,
        "package_result": package_result,
        "boot_and_metadata_result": boot_package,
        "parallel_load_result": parallel_result,
        "action": ("All host-only checks passed. No install, device access, USB, or storage writes."
                   if passed else
                   "At least one host-only check failed or a diagnostic-only load model was included. No install or device access performed."),
        "limitation": "Synthetic identity policy, virtual boot states, and load/recovery modeling do not authenticate or unlock a real Nintendo Switch."
    }


def main():
    if len(sys.argv) not in (5, 6):
        print("Usage: python secure_installer_flow.py <scenario.json> <package.json> <identity.json> <manifest.json> [parallel_load.json]")
        return 2
    paths = [Path(value) for value in sys.argv[1:]]
    scenario, package, identity = [json.loads(p.read_text(encoding="utf-8")) for p in paths[:3]]
    parallel_load = (json.loads(paths[4].read_text(encoding="utf-8"))
                     if len(paths) == 5 else None)
    result = build_secure_plan(scenario, package, identity, paths[3], parallel_load)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "dry_run_ready" else 1


if __name__ == "__main__":
    raise SystemExit(main())
