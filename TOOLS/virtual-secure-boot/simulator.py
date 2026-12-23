#!/usr/bin/env python3
"""Host-only conceptual boot-chain simulator; never communicates with a console."""
import json
import sys
from pathlib import Path

STAGES = ("bootrom_model", "package1_model", "handoff_model")

def evaluate(scenario):
    """Evaluate explicit synthetic booleans; no cryptography or device I/O."""
    results = []
    for stage in STAGES:
        state = scenario.get(stage, "unknown")
        if state == "trusted":
            results.append({"stage": stage, "status": "simulated_pass"})
        elif state == "rejected":
            results.append({"stage": stage, "status": "blocked"})
            return {"stages": results, "android_installer": "blocked",
                    "note": "Synthetic result only; no real console authentication."}
        else:
            results.append({"stage": stage, "status": "unknown"})
            return {"stages": results, "android_installer": "blocked",
                    "note": "Missing evidence; synthetic model fails closed."}
    return {"stages": results, "android_installer": "simulated_ready",
            "note": "Model-only success; does not establish a real Mariko boot path."}

def main():
    if len(sys.argv) != 2:
        print("Usage: python simulator.py <scenario.json>")
        return 2
    scenario = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(evaluate(scenario), ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
