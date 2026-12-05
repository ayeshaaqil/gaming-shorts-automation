# Build status and next gates

## Implemented
- Confirmed project settings and safe publishing defaults.
- Scheduled/manual GitHub Actions check every 12 hours.
- Monday.com status updates (requires MONDAY_API_TOKEN GitHub secret).
- Fail-closed gameplay rights registry at config/source_registry.json.
- Rights gate requires HTTPS source and evidence links, explicit commercial-use and derivative-editing permission, human verification, and cleared embedded audio.
- Rejects non-commercial and no-derivatives Creative Commons license identifiers.
- Automated tests cover empty-registry safe behavior and rejection of a non-commercial license.
- Workflow runs tests and rights gate before its status notification.

## Still not implemented
- Live trend discovery from YouTube, Google Trends and social platforms.
- Automated source discovery and independent verification of rights evidence.
- Gameplay downloading, highlight detection and clip rendering.
- English TTS, dynamic captions, thumbnails and metadata generation.
- Cloud object storage and media lifecycle.
- Platform OAuth and upload adapters for YouTube, Instagram and Facebook.
- Retry queue and full end-to-end monitoring.

## Rights rule
A trending or publicly viewable video is not automatically reusable. A source is not approved just because a URL is present. A human must verify the license/permission and every embedded asset before adding a record. The code validates declarations; it cannot prove that a rights claim is authentic.

## Before live publishing
- Verify commercial reuse and derivative-editing rights for every source asset.
- Check embedded music and third-party assets.
- Authorize each platform through official OAuth.
- Verify current API permissions and account eligibility.
- Run a private/unlisted end-to-end test.
- Confirm output quality and platform requirements.
- Only then consider enabling public publishing.

## Free-tier constraint
This scaffold does not prove that the full pipeline can run indefinitely for free. Cloud rendering, AI highlight analysis, voice generation, storage and API use may exceed free quotas or require billing. No paid service should be enabled without explicit approval.

## Notifications
Monday.com is the selected notification channel. Gmail SMTP is optional and is not required; do not enable it unless the user later chooses it.
