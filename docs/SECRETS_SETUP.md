# Secure integration setup

Add secrets only at GitHub → repository → Settings → Secrets and variables → Actions. Never put actual values in source files, issues or chat.

## Monday.com
Required:
- MONDAY_API_TOKEN — API token for the account that owns the Gaming Shorts Automation HQ board.

The workflow posts health/status updates to:
https://ayeshawebstudios-team.monday.com/boards/5032809427/pulses/2930405081

## Optional trend research
- YOUTUBE_DATA_API_KEY — optional Google Cloud API key with YouTube Data API v3 enabled. Used only to read popular videos in the gaming category for trend research. It does not authorize uploads.
- Google Trends RSS collection does not require a key.

## Platform credentials — not needed yet
Do not add YouTube, Instagram or Facebook OAuth credentials until the respective upload adapters are implemented and tested. Never enable public publishing in the current scaffold.

## Important
- Keep PUBLISHING_ENABLED false.
- A configured secret is not proof that an API permission or publishing account is eligible.
- A trend result is not permission to reuse the underlying footage.
- The current pipeline researches trends and validates configuration/rights declarations; it does not process or publish videos.
