# Gaming Shorts Automation

Cloud-first starter for a rights-safe gaming Shorts/Reels pipeline.

## Confirmed target
- One channel initially; worldwide audience.
- YouTube Shorts, Instagram Reels, Facebook Reels.
- 9:16 vertical clips, 15–30 seconds, English voiceover, dynamic captions.
- Trend discovery every 12 hours; AI chooses how many clips are viable.
- Unique thumbnail and AI-generated metadata per clip.
- Monday.com dashboard and status notifications; automatic retry target.
- Cloud-only media storage and free-only tools.

## Safety gates
1. Publicly viewable gameplay is not automatically reusable. Require documented permission for editing, redistribution and commercial use.
2. Reject unclear rights, NC/ND restrictions, and unlicensed embedded music/assets.
3. Publishing remains disabled until OAuth, rights checks and a successful test upload are verified.
4. Never commit API keys, OAuth tokens, app passwords, or .env files.
5. The rights registry and configuration checks are implemented. The pipeline does not yet discover, download, edit, synthesize, store, or publish videos.

## Layout
- .github/workflows/health-check.yml: scheduled 12-hour configuration check.
- config/project.json: project settings and safe publishing defaults.
- config/source_registry.json + src/rights_gate.py: fail-closed rights-evidence registry and validation.
- src/health_check.py: validates configuration without exposing secret values.
- .env.example: blank future secret names.

## Setup
Add credentials only through GitHub Settings → Secrets and variables → Actions. Never paste secrets into chat or commit them. Run the workflow manually and inspect its summary.

## Current status
Rights-gate foundation and Monday.com status notifications are implemented. Publishing is intentionally disabled. Platform credentials are not yet installed.
