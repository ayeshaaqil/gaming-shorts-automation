import json, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import pipeline

class PipelineSafetyTests(unittest.TestCase):
    def test_config_defaults_publishing_off(self):
        cfg = pipeline.load_config()
        self.assertFalse(cfg["publishing"]["enabled"])
        self.assertTrue(cfg["operations"]["cloud_only_media_storage"])
        self.assertFalse(cfg["operations"]["local_media_storage"])

if __name__ == "__main__":
    unittest.main()
