#!/usr/bin/env python3
"""Host-only model comparing package delivery routes; never installs or bypasses boot security."""
import json
import sys

ALLOWED_ROUTES = {"direct_file", "managed_installer"}
ALLOWED_FORMATS = {"zip", "img", "bin"}


def evaluate(data):
    route = data.get("delivery_route")
    package_format = data.get("package_format")
    boot_gate = data.get("boot_gate_status")
    artifact = data.get("artifact_integrity_status")

    if route not in ALLOWED_ROUTES:
        return {"status": "blocked", "reason": "unsupported_delivery_route"}
    if package_format not in ALLOWED_FORMATS:
        return {"status": "blocked", "reason": "unsupported_package_format"}
    if boot_gate not in {"trusted", "rejected", "unknown"}:
        return {"status": "blocked", "reason": "invalid_boot_gate_status"}
    if artifact not in {"verified", "mismatch", "unknown"}:
        return {"status": "blocked", "reason": "invalid_artifact_status"}

    checks = {
        "delivery_route": route,
        "package_format": package_format,
        "boot_gate": boot_gate,
        "artifact_integrity": artifact,
    }
    if boot_gate != "trusted":
        return {"status": "blocked", "reason": "boot_gate_not_trusted",
                "checks": checks}
    if artifact != "verified":
        return {"status": "blocked", "reason": "artifact_not_verified",
                "checks": checks}

    return {
        "status": "dry_run_ready",
        "reason": "host_only_checks_passed",
        "checks": checks,
        "note": "A different package route or format does not bypass Switch BootROM, signature checks, or hardware security. No install or device access was performed."
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python package_route_model.py <scenario.json>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as stream:
        result = evaluate(json.load(stream))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "dry_run_ready" else 1


if __name__ == "__main__":
    raise SystemExit(main())


def compare_routes(package_format, boot_gate_status, artifact_integrity_status):
    """Compare both supported delivery routes using the same upstream gates."""
    results = {}
    for route in sorted(ALLOWED_ROUTES):
        results[route] = evaluate({
            "delivery_route": route,
            "package_format": package_format,
            "boot_gate_status": boot_gate_status,
            "artifact_integrity_status": artifact_integrity_status,
        })
    ready = all(item["status"] == "dry_run_ready" for item in results.values())
    return {
        "status": "comparison_complete" if ready else "blocked",
        "routes": results,
        "note": "Comparison only. A delivery route does not bypass boot authentication or install anything.",
    }
