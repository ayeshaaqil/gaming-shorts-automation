"""Fail-closed validator for gameplay source rights evidence.

This does not determine whether a license is genuine. A human must verify
the linked license/permission evidence before adding a source.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "config" / "source_registry.json"
ALLOWED_LICENSES = {"CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "CUSTOM_PERMISSION"}
BLOCKED_LICENSES = {"CC-BY-NC-4.0", "CC-BY-ND-4.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-ND-4.0"}
URL_RE = re.compile(r"^https://", re.I)


def main() -> int:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    sources = data.get("sources", [])
    errors = []
    seen = set()
    for i, source in enumerate(sources, start=1):
        label = source.get("name", f"source #{i}")
        source_url = source.get("source_url", "")
        evidence_url = source.get("rights_evidence_url", "")
        license_id = source.get("license_id", "")
        if not URL_RE.match(source_url):
            errors.append(f"{label}: source_url must be HTTPS")
        if not URL_RE.match(evidence_url):
            errors.append(f"{label}: rights_evidence_url must be HTTPS")
        if license_id in BLOCKED_LICENSES:
            errors.append(f"{label}: non-commercial/no-derivatives license is not accepted")
        elif license_id not in ALLOWED_LICENSES:
            errors.append(f"{label}: license_id is missing or not allow-listed")
        if license_id == "CUSTOM_PERMISSION" and not source.get("permission_scope"):
            errors.append(f"{label}: custom permission requires permission_scope")
        if source.get("commercial_use") is not True:
            errors.append(f"{label}: commercial_use must be explicitly true")
        if source.get("derivatives_allowed") is not True:
            errors.append(f"{label}: derivatives_allowed must be explicitly true")
        if source.get("human_verified") is not True:
            errors.append(f"{label}: human_verified must be explicitly true")
        if source.get("embedded_audio_cleared") is not True:
            errors.append(f"{label}: embedded_audio_cleared must be explicitly true")
        key = source_url.strip().lower()
        if key in seen:
            errors.append(f"{label}: duplicate source_url")
        seen.add(key)

    print(f"Rights gate: {len(sources)} source record(s) checked")
    if errors:
        print("BLOCKED — fix the following:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS — registry records meet required fields.")
    print("Reminder: this validates declarations, not the authenticity or legal sufficiency of evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
