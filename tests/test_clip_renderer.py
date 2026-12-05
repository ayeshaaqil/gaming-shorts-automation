import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from clip_renderer import validate_request, write_srt


class ClipRendererTests(unittest.TestCase):
    def test_rejects_duration_outside_short_form_range(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.mp4"
            source.write_bytes(b"test")
            with self.assertRaises(ValueError):
                validate_request(source, 0, 31, "A gaming highlight")

    def test_rejects_missing_narration(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.mp4"
            source.write_bytes(b"test")
            with self.assertRaises(ValueError):
                validate_request(source, 0, 20, " ")

    def test_writes_caption_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "captions.srt"
            write_srt("Amazing final move!", 20, target)
            content = target.read_text(encoding="utf-8")
            self.assertIn("00:00:00,000 --> 00:00:20,000", content)
            self.assertIn("Amazing final move!", content)


if __name__ == "__main__":
    unittest.main()
