"""Read-only credential checks for connected social accounts.

Never prints tokens or secrets. This script does not create posts or upload media.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
import urllib.error


GRAPH = "https://graph.facebook.com/v27.0"
GOOGLE_TOKEN = "https://oauth2.googleapis.com/token"
YOUTUBE_API = "https://www.googleapis.com/youtube/v3"


def request_json(url: str, data: dict | None = None, headers: dict | None = None) -> dict:
    encoded = None if data is None else urllib.parse.urlencode(data).encode("utf-8")
    req = urllib.request.Request(url, data=encoded, headers=headers or {})
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))


def check_youtube() -> bool:
    required = ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN")
    if not all(os.getenv(k) for k in required):
        print("YouTube: SKIPPED — one or more OAuth secrets are missing.")
        return False
    stage = "Google refresh-token exchange"
    try:
        token = request_json(GOOGLE_TOKEN, {
            "client_id": os.environ["YOUTUBE_CLIENT_ID"],
            "client_secret": os.environ["YOUTUBE_CLIENT_SECRET"],
            "refresh_token": os.environ["YOUTUBE_REFRESH_TOKEN"],
            "grant_type": "refresh_token",
        })
        access_token = token.get("access_token")
        if not access_token:
            print("YouTube: FAIL — Google did not return an access token.")
            return False
        stage = "YouTube channel lookup"
        result = request_json(
            f"{YOUTUBE_API}/channels?part=id,snippet&mine=true",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        channels = result.get("items", [])
        if not channels:
            print("YouTube: FAIL — OAuth worked, but no channel was returned.")
            return False
        print("YouTube: PASS — refresh token accepted; channel access confirmed.")
        return True
    except urllib.error.HTTPError as exc:
        try:
            payload = json.loads(exc.read().decode("utf-8"))
            detail = payload.get("error_description") or payload.get("error", {}).get("message") or payload.get("error")
        except Exception:
            detail = "No safe error detail returned."
        print(f"YouTube: FAIL — {stage} returned HTTP {exc.code}: {str(detail)[:220]}")
        return False
    except Exception as exc:
        print(f"YouTube: FAIL — {stage}: {type(exc).__name__}: {str(exc)[:180]}")
        return False


def check_meta() -> bool:
    required = ("META_APP_ID", "META_APP_SECRET", "FACEBOOK_PAGE_ACCESS_TOKEN", "INSTAGRAM_ACCOUNT_ID")
    if not all(os.getenv(k) for k in required):
        print("Meta: SKIPPED — one or more required secrets are missing.")
        return False
    app_token = os.environ["META_APP_ID"] + "|" + os.environ["META_APP_SECRET"]
    page_token = os.environ["FACEBOOK_PAGE_ACCESS_TOKEN"]
    try:
        debug = request_json(
            f"{GRAPH}/debug_token?" + urllib.parse.urlencode({
                "input_token": page_token,
                "access_token": app_token,
            })
        ).get("data", {})
        if debug.get("is_valid") is not True:
            print("Meta: FAIL — Page token is invalid or expired.")
            return False
        scopes = set(debug.get("scopes", []))
        needed = {"pages_show_list", "pages_read_engagement", "pages_manage_posts",
                  "instagram_basic", "instagram_content_publish"}
        missing = sorted(needed - scopes)
        if missing:
            print("Meta: FAIL — token is valid but missing permissions: " + ", ".join(missing))
            return False
        page = request_json(f"{GRAPH}/me?" + urllib.parse.urlencode({
            "fields": "id,name", "access_token": page_token
        }))
        ig_id = os.environ["INSTAGRAM_ACCOUNT_ID"]
        ig = request_json(f"{GRAPH}/{urllib.parse.quote(ig_id, safe='')}?" + urllib.parse.urlencode({
            "fields": "id,username", "access_token": page_token
        }))
        if str(ig.get("id")) != ig_id:
            print("Meta: FAIL — Instagram account ID did not match.")
            return False
        print(f"Facebook Page: PASS — connected Page {page.get('name', '(name unavailable)')}.")
        print(f"Instagram: PASS — connected professional account @{ig.get('username', '(username unavailable)')}.")
        return True
    except Exception as exc:
        print(f"Meta: FAIL — {type(exc).__name__}: {str(exc)[:240]}")
        return False


def main() -> int:
    print("Read-only platform credential verification (no publishing).")
    yt = check_youtube()
    meta = check_meta()
    passed = int(yt) + int(meta)
    print(f"Platform checks passed: {passed}/2")
    # Missing/invalid credentials are reported clearly; do not ever publish from this job.
    return 0 if passed == 2 else 1


if __name__ == "__main__":
    raise SystemExit(main())
