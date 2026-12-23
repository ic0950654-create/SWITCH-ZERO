# Firmware Metadata Comparator

A host-only Python utility that compares **declared metadata** about firmware components. It does not open firmware packages, extract protected content, communicate with a console, or alter any device.

## Input format

Each JSON manifest has:
- `schema_version`: `1`
- `firmware_version`: a descriptive label
- `evidence_class`: one of `public_source`, `target_artifact_static`, `host_experiment`, `synthetic`, `inference`
- `components`: unique component names with optional version strings and SHA-256 strings

Example:

```json
{
  "schema_version": 1,
  "firmware_version": "DEMO-A",
  "evidence_class": "synthetic",
  "components": [
    {"name": "browser-module", "version": "1", "sha256": null},
    {"name": "system-module", "version": "2", "sha256": null}
  ]
}
```

Do not label illustrative values as real Nintendo firmware observations. A manifest for HOS 23.6.0 must only contain metadata supported by authorized, provenance-documented sources.

## Run

Python 3.8+, standard library only:

```sh
python compare_manifests.py --from-manifest old.json --to-manifest new.json --json-out comparison.json --markdown-out comparison.md
```

Run tests:

```sh
python -m unittest -v
```

## Interpretation limits

The output reports component names present in only one manifest and declared version/hash changes. It does not infer security impact, exploitability, or runtime compatibility. Missing hashes mean unknown, not equal. A version label alone is not proof of artifact provenance.
