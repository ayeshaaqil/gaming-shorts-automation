# End-to-end pipeline architecture

## Target flow (12-hour schedule)
1. Trend research: Google Trends RSS + optional YouTube Data API; normalize and de-duplicate topics.
2. Candidate discovery: search only source providers whose terms explicitly permit commercial reuse, modification and redistribution.
3. Rights evidence: capture the source URL, exact license/permission URL, attribution, scope, audio rights, verification date and reviewer. Fail closed on missing/unclear evidence.
4. Media ingest: download to cloud object storage only after rights approval; checksum and retain provenance.
5. Highlight detection: score candidate moments (kills, wins, reactions, funny moments) using an approved analysis service or self-hosted cloud runner; do not assume free GPU availability.
6. Editing: render 9:16, 15–30 sec, dynamic captions, English natural-sounding voiceover and a unique thumbnail.
7. Quality gate: validate duration, dimensions, audio, caption timing, duplicate fingerprint, safe margins and rights metadata.
8. Metadata: generate title, description, attribution and hashtags.
9. Private test: upload privately/unlisted to validate platform integration.
10. Publish: only after credentials, account eligibility, platform policy checks and explicit enablement. YouTube, Instagram and Facebook each need separate official OAuth/API access.
11. Monitoring: retries with bounded backoff, dead-letter state and Monday.com notifications.

## Implemented in this repository
- Rights registry validator and tests.
- Google Trends RSS gaming-keyword filter.
- Optional YouTube Data API popular-gaming category collector (requires YOUTUBE_DATA_API_KEY).
- Research-only orchestration guard; publishing is disabled.
- Scheduled health workflow.

## Not yet operational
Social platform trend APIs, source licensing verification, cloud storage, video downloading, AI highlight extraction, editing/rendering, TTS, captions, thumbnail generation, platform upload adapters, and retry queue. These require provider selection, terms review, credentials and/or compute. This document is an implementation boundary, not a claim that these stages are already running.
