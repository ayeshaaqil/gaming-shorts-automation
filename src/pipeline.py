"""Safe orchestration entry point. Defaults to research-only; publishing is fail-closed."""
import json, os
from pathlib import Path
from rights_gate import main as rights_gate_main

ROOT = Path(__file__).resolve().parents[1]

def load_config():
    return json.loads((ROOT / "config/project.json").read_text(encoding="utf-8"))

def main():
    config = load_config()
    if rights_gate_main() != 0:
        print("STOP: rights registry failed.")
        return 2
    publishing = config.get("publishing", {})
    env_enabled = os.getenv("PUBLISHING_ENABLED", "false").lower() == "true"
    configured_enabled = publishing.get("enabled") is True
    if env_enabled or configured_enabled:
        print("STOP: public publishing adapter is not implemented and cannot be enabled in this build.")
        return 3
    print("SAFE MODE: research/validation only. No media downloaded, no clips rendered, no platform uploads.")
    print("Next stages require verified rights evidence, approved source adapters, platform OAuth and private test.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
