#!/usr/bin/env python3
"""Synthetic identity-policy test. No OS, console, signature, or device access."""
TRUST_POLICY = {
    "package_id": "org.switchzero.synthetic.systempanel",
    "signer_id": "TEST-ONLY-TRUSTED-SIGNER",
    "origin": "verified_system_partition"
}

def audit_identity(candidate):
    """Labels are cosmetic; only synthetic policy fields determine this model result."""
    label = candidate.get("display_label", "")
    package_id = candidate.get("package_id", "")
    signer_id = candidate.get("signer_id", "")
    origin = candidate.get("origin", "")
    missing = [key for key in ("package_id", "signer_id", "origin")
               if not isinstance(candidate.get(key), str) or not candidate[key].strip()]
    if missing:
        return {"status": "blocked", "reason": "missing_identity_evidence",
                "missing_fields": missing, "display_label_ignored": bool(label)}
    matches = (
        package_id == TRUST_POLICY["package_id"]
        and signer_id == TRUST_POLICY["signer_id"]
        and origin == TRUST_POLICY["origin"]
    )
    if not matches:
        label_collision = label.lower() in ("system settings", "system security", "android system")
        return {"status": "blocked",
                "reason": "system_label_spoof_attempt" if label_collision else "identity_policy_mismatch",
                "display_label_ignored": bool(label)}
    return {"status": "simulated_trusted",
            "reason": "synthetic_policy_match",
            "display_label_ignored": bool(label),
            "warning": "Synthetic fixture only; this is not real signature or OS verification."}

if __name__ == "__main__":
    import json, sys
    if len(sys.argv) != 2:
        print("Usage: python identity_security_test.py <candidate.json>")
        raise SystemExit(2)
    with open(sys.argv[1], encoding="utf-8") as stream:
        print(json.dumps(audit_identity(json.load(stream)), ensure_ascii=False, indent=2))
