#!/usr/bin/env python3
"""Host-only package metadata and SHA-256 checker. Never installs or extracts files."""
import hashlib
import json
import sys
from pathlib import Path

ALLOWED_SUFFIXES = {".zip", ".img", ".bin", ".tar", ".txt"}

def inspect_manifest(manifest_path):
    manifest_path = Path(manifest_path).resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    required = ("name", "version", "artifact_path", "sha256")
    missing = [key for key in required
               if not isinstance(data.get(key), str) or not data[key].strip()]
    if missing:
        return {"status": "blocked", "reason": "missing_metadata",
                "missing_fields": missing}

    relative = Path(data["artifact_path"])
    if relative.is_absolute() or ".." in relative.parts:
        return {"status": "blocked", "reason": "unsafe_artifact_path"}
    artifact = (manifest_path.parent / relative).resolve()
    try:
        artifact.relative_to(manifest_path.parent.resolve())
    except ValueError:
        return {"status": "blocked", "reason": "artifact_outside_manifest_folder"}

    if artifact.suffix.lower() not in ALLOWED_SUFFIXES:
        return {"status": "blocked", "reason": "unsupported_file_type"}
    if not artifact.is_file():
        return {"status": "blocked", "reason": "artifact_not_found"}

    digest = hashlib.sha256()
    size = 0
    with artifact.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            size += len(chunk)
            digest.update(chunk)
    actual = digest.hexdigest()
    expected = data["sha256"].lower()
    if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
        return {"status": "blocked", "reason": "invalid_expected_sha256",
                "actual_sha256": actual, "size_bytes": size}
    if actual != expected:
        return {"status": "blocked", "reason": "sha256_mismatch",
                "actual_sha256": actual, "expected_sha256": expected,
                "size_bytes": size}
    return {"status": "verified", "name": data["name"], "version": data["version"],
            "artifact": artifact.name, "sha256": actual, "size_bytes": size,
            "note": "Integrity check only; no signature trust or install is implied."}

def main():
    if len(sys.argv) != 2:
        print("Usage: python package_inspector.py <manifest.json>")
        return 2
    result = inspect_manifest(sys.argv[1])
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "verified" else 1

if __name__ == "__main__":
    raise SystemExit(main())
