#!/usr/bin/env python3
"""Compare declared firmware-component metadata; never parses or modifies firmware."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
from typing import Any

SHA256 = re.compile(r"^[0-9a-f]{64}$")
ALLOWED_EVIDENCE = {"public_source", "target_artifact_static", "host_experiment", "synthetic", "inference"}


def load_manifest(path: str | Path) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("manifest must be a JSON object")
    if data.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    version = data.get("firmware_version")
    if not isinstance(version, str) or not version.strip():
        raise ValueError("firmware_version must be a non-empty string")
    evidence = data.get("evidence_class")
    if evidence not in ALLOWED_EVIDENCE:
        raise ValueError(f"evidence_class must be one of {sorted(ALLOWED_EVIDENCE)}")
    components = data.get("components")
    if not isinstance(components, list):
        raise ValueError("components must be an array")
    seen: set[str] = set()
    for i, item in enumerate(components):
        if not isinstance(item, dict):
            raise ValueError(f"components[{i}] must be an object")
        name = item.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"components[{i}].name must be a non-empty string")
        if name in seen:
            raise ValueError(f"duplicate component name: {name}")
        seen.add(name)
        for key in ("version", "sha256"):
            value = item.get(key)
            if value is not None and not isinstance(value, str):
                raise ValueError(f"components[{i}].{key} must be a string or null")
        digest = item.get("sha256")
        if digest is not None and not SHA256.fullmatch(digest):
            raise ValueError(f"components[{i}].sha256 must be 64 lowercase hex characters")
    return data


def compare(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    before = {x["name"]: x for x in old["components"]}
    after = {x["name"]: x for x in new["components"]}
    added = sorted(after.keys() - before.keys())
    removed = sorted(before.keys() - after.keys())
    changed = []
    unchanged = []
    for name in sorted(before.keys() & after.keys()):
        a, b = before[name], after[name]
        fields = [key for key in ("version", "sha256") if a.get(key) != b.get(key)]
        if fields:
            changed.append({
                "name": name,
                "changed_fields": fields,
                "before": {k: a.get(k) for k in fields},
                "after": {k: b.get(k) for k in fields},
            })
        else:
            unchanged.append(name)
    return {
        "schema_version": 1,
        "comparison": {
            "from": old["firmware_version"],
            "to": new["firmware_version"],
            "from_evidence": old["evidence_class"],
            "to_evidence": new["evidence_class"],
        },
        "summary": {
            "added": len(added),
            "removed": len(removed),
            "changed": len(changed),
            "unchanged": len(unchanged),
        },
        "added_components": added,
        "removed_components": removed,
        "changed_components": changed,
        "unchanged_components": unchanged,
        "interpretation": (
            "Metadata differences only. This report does not establish a vulnerability, "
            "exploitability, runtime behavior, or compatibility."
        ),
    }


def render_markdown(report: dict[str, Any]) -> str:
    c = report["comparison"]
    s = report["summary"]
    lines = [
        "# Firmware metadata comparison",
        "",
        f"- From: {c['from']} (evidence: {c['from_evidence']})",
        f"- To: {c['to']} (evidence: {c['to_evidence']})",
        f"- Added: {s['added']} | Removed: {s['removed']} | Changed: {s['changed']} | Unchanged: {s['unchanged']}",
        "",
        "## Added components",
        *([f"- {x}" for x in report["added_components"]] or ["- None"]),
        "",
        "## Removed components",
        *([f"- {x}" for x in report["removed_components"]] or ["- None"]),
        "",
        "## Changed components",
    ]
    if report["changed_components"]:
        for item in report["changed_components"]:
            lines.append(f"- {item['name']}: {', '.join(item['changed_fields'])}")
    else:
        lines.append("- None")
    lines += ["", "## Interpretation", "", report["interpretation"], ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-manifest", required=True)
    parser.add_argument("--to-manifest", required=True)
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--markdown-out", required=True)
    args = parser.parse_args()
    old = load_manifest(args.from_manifest)
    new = load_manifest(args.to_manifest)
    report = compare(old, new)
    Path(args.json_out).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    Path(args.markdown_out).write_text(render_markdown(report), encoding="utf-8")
    print(json.dumps(report["summary"], sort_keys=True))
    print("Metadata-only comparison; no firmware was parsed or changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
