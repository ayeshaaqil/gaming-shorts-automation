import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    config_path = ROOT / "config" / "project.json"
    with config_path.open("r", encoding="utf-8") as handle:
        config = json.load(handle)

    required = [
        "MONDAY_API_TOKEN",
        "YOUTUBE_CLIENT_ID",
        "YOUTUBE_CLIENT_SECRET",
        "YOUTUBE_REFRESH_TOKEN",
        "META_APP_ID",
        "META_APP_SECRET",
        "INSTAGRAM_ACCESS_TOKEN",
        "FACEBOOK_PAGE_ACCESS_TOKEN",
    ]
    configured = [name for name in required if bool(os.getenv(name))]
    missing = [name for name in required if not os.getenv(name)]
    env_publish = os.getenv("PUBLISHING_ENABLED", "false").lower() == "true"
    config_publish = bool(config.get("publishing", {}).get("enabled", False))

    print("Gaming Shorts Automation — configuration check")
    print(f"Schedule: every {config['schedule_hours']} hours")
    print(f"Platforms: {', '.join(config['platforms'])}")
    print(f"Configured integration secrets: {len(configured)}/{len(required)}")
    print(f"Missing integration secrets: {len(missing)}")
    print("Publishing environment flag:", "ON" if env_publish else "OFF")
    print("Publishing config flag:", "ON" if config_publish else "OFF")
    if missing:
        print("Missing secret names:", ", ".join(missing))
    if env_publish or config_publish:
        print("WARNING: publishing is not implemented in this scaffold; refusing to proceed.")
        return 2
    print("Safe mode: no media downloaded, generated, or published.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
