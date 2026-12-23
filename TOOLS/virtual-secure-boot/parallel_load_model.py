#!/usr/bin/env python3
"""Host-only model of concurrent synthetic load paths and recovery checks.

This module does not generate CPU/memory pressure, access a console, or bypass
any security control. Each path contributes only a bounded integer in a model.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MAX_PATHS = 8
MAX_PATH_LOAD = 100
MAX_TOTAL_THRESHOLD = 500
ALLOWED_SECURITY_STATES = {"trusted", "rejected", "unknown"}


def _evaluate_path(path):
    name = str(path.get("name", "unnamed"))
    load = path.get("synthetic_load")
    if not isinstance(load, int) or isinstance(load, bool) or not 0 <= load <= MAX_PATH_LOAD:
        raise ValueError(f"Invalid synthetic_load for path {name!r}; use an integer from 0 to {MAX_PATH_LOAD}.")
    return {"path": name, "status": "simulated_active", "synthetic_load": load}


def evaluate(scenario):
    """Run bounded path bookkeeping concurrently, then always re-check security."""
    paths = scenario.get("paths", [])
    threshold = scenario.get("overload_threshold", 100)
    post_recovery = scenario.get("post_recovery_security", "unknown")

    if not isinstance(paths, list) or not 1 <= len(paths) <= MAX_PATHS:
        raise ValueError(f"Provide between 1 and {MAX_PATHS} synthetic paths.")
    if not isinstance(threshold, int) or isinstance(threshold, bool) or not 1 <= threshold <= MAX_TOTAL_THRESHOLD:
        raise ValueError(f"overload_threshold must be an integer from 1 to {MAX_TOTAL_THRESHOLD}.")
    if post_recovery not in ALLOWED_SECURITY_STATES:
        raise ValueError("post_recovery_security must be trusted, rejected, or unknown.")

    # These workers only validate and return small data records; they do not
    # create real resource pressure.
    with ThreadPoolExecutor(max_workers=min(len(paths), MAX_PATHS)) as pool:
        path_results = list(pool.map(_evaluate_path, paths))

    total = sum(item["synthetic_load"] for item in path_results)
    overloaded = total > threshold
    if overloaded:
        load_status = "simulated_overload"
        recovery_status = "simulated_recovered"
    else:
        load_status = "within_model_limit"
        recovery_status = "not_required"

    if post_recovery == "trusted":
        final_status = "recovered_and_revalidated"
        installer_status = "blocked"
        note = "Security was re-checked; this model never authorizes installation or bypass."
    else:
        final_status = "security_recheck_blocked"
        installer_status = "blocked"
        note = "Rejected or unknown post-recovery state fails closed."

    return {
        "paths": path_results,
        "concurrent_path_count": len(path_results),
        "synthetic_load_total": total,
        "overload_threshold": threshold,
        "load_status": load_status,
        "recovery_status": recovery_status,
        "post_recovery_security": post_recovery,
        "final_status": final_status,
        "android_installer": installer_status,
        "note": note,
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python parallel_load_model.py <scenario.json>")
        return 2
    try:
        scenario = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        print(json.dumps(evaluate(scenario), ensure_ascii=False, indent=2))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
