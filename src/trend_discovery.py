"""Collect public gaming trend signals; never downloads or publishes media.
Google Trends RSS is best-effort. YouTube Data API is optional and needs a key.
"""
from __future__ import annotations
import json, os, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "trend_candidates.json"
GOOGLE_RSS = "https://trends.google.com/trending/rss?geo=US"
GAMING_TERMS = re.compile(r"\b(game|gaming|gamer|play|xbox|playstation|ps5|nintendo|steam|fortnite|minecraft|roblox|valorant|gta|call of duty|league of legends|pubg|free fire|esports|twitch)\b", re.I)


def read_google_trends():
    req = urllib.request.Request(GOOGLE_RSS, headers={"User-Agent": "GamingShortsResearch/1.0"})
    with urllib.request.urlopen(req, timeout=20) as response:
        root = ET.fromstring(response.read())
    rows = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        if title and GAMING_TERMS.search(title):
            rows.append({"topic": title, "source": "google_trends_rss", "source_url": link, "collected_at": datetime.now(timezone.utc).isoformat()})
    return rows


def read_youtube_trends():
    key = os.getenv("YOUTUBE_DATA_API_KEY")
    if not key:
        return []
    params = urllib.parse.urlencode({"part":"snippet","chart":"mostPopular","regionCode":"US","videoCategoryId":"20","maxResults":"50","key":key})
    url = "https://www.googleapis.com/youtube/v3/videos?" + params
    req = urllib.request.Request(url, headers={"User-Agent":"GamingShortsResearch/1.0"})
    with urllib.request.urlopen(req, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return [{"topic": v.get("snippet",{}).get("title",""), "source":"youtube_data_api", "source_url":"https://www.youtube.com/watch?v="+v.get("id",""), "collected_at":datetime.now(timezone.utc).isoformat()} for v in payload.get("items",[]) if v.get("id")]


def main():
    rows, errors = [], []
    for label, fn in (("google_trends_rss", read_google_trends), ("youtube_data_api", read_youtube_trends)):
        try:
            rows.extend(fn())
        except Exception as exc:
            errors.append({"source":label,"error":str(exc)[:300]})
    # De-duplicate by normalized topic.
    unique = {}
    for row in rows:
        key = re.sub(r"\W+", " ", row["topic"].lower()).strip()
        if key:
            unique.setdefault(key, row)
    result = {"generated_at":datetime.now(timezone.utc).isoformat(),"candidate_count":len(unique),"candidates":list(unique.values()),"source_errors":errors,"social_trends_status":"not_connected_no_official_free_adapter"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"candidate_count":len(unique),"source_errors":errors,"output":str(OUT.relative_to(ROOT))}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
