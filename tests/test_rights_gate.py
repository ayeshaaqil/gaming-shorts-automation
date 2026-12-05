import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RightsGateTests(unittest.TestCase):
    def test_empty_registry_is_safe_and_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "src" / "rights_gate.py")],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 source record(s)", result.stdout)

    def test_non_commercial_license_is_blocked(self):
        registry = ROOT / "config" / "source_registry.json"
        original = registry.read_text(encoding="utf-8")
        sample = {"sources": [{
            "name": "test", "source_url": "https://example.com/video",
            "rights_evidence_url": "https://example.com/license",
            "license_id": "CC-BY-NC-4.0", "commercial_use": True,
            "derivatives_allowed": True, "human_verified": True,
            "embedded_audio_cleared": True
        }]}
        try:
            registry.write_text(json.dumps(sample), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "src" / "rights_gate.py")],
                cwd=ROOT, capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("not accepted", result.stdout)
        finally:
            registry.write_text(original, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
