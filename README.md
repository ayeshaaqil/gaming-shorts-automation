# Gaming Shorts Automation

Cloud-first build for a rights-safe gaming Shorts/Reels workflow.

## Target
- One channel first; worldwide audience.
- YouTube Shorts, Instagram Reels and Facebook Reels.
- 9:16, 15–30 seconds, English voiceover, dynamic captions.
- Research every 12 hours; AI should choose only viable clips.
- Unique thumbnails and AI-generated metadata.
- Monday.com dashboard and failure notifications.
- Cloud-only media; zero-cost services preferred.

## Implemented now
- Scheduled GitHub Actions workflow (every 12 hours) and manual run.
- Rights registry validator and automated tests.
- Google Trends RSS collector filtered for gaming-related topics.
- Optional YouTube Data API most-popular gaming-category collector.
- Research-only pipeline guard; it refuses publishing.
- First cloud-runner clip-renderer module: FFmpeg 9:16 output, optional English edge-tts voiceover, basic SRT captions, thumbnail frame and metadata package (not yet connected to automated source intake).
- Trend candidates saved as a 7-day GitHub Actions artifact.
- Monday.com status notification step.

## Not live yet
This repository is not yet a fully operational video factory. It does not currently discover and verify reusable gameplay rights, download footage, detect highlights, automatically write AI narration, create animated word-by-word captions, store media in durable cloud storage, or upload to social platforms. A manual-input renderer scaffold exists but is not yet wired into the scheduled pipeline. Social trend APIs and platform OAuth/upload adapters remain to be built and tested.

## Safety
- Publicly viewable gameplay is not automatically reusable.
- Require clear commercial-use, derivative-editing and redistribution permission, plus cleared embedded audio.
- Reject unclear rights and NC/ND restrictions.
- Public publishing remains OFF until rights, platform OAuth, private test upload and quality checks pass.
- Never commit API keys or OAuth tokens.

## Run
The workflow runs automatically every 12 hours. Open the Actions tab to inspect runs and download the trend-candidates artifact. Optional YouTube trend collection requires the `YOUTUBE_DATA_API_KEY` GitHub Actions secret. Google Trends RSS does not need a key.

## Free-tier reality
Free quotas and API policies can change. Cloud rendering, AI analysis, storage and platform uploads may need eligible accounts, quotas or paid services. No paid service is enabled automatically.
