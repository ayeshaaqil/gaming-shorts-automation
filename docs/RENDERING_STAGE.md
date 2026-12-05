# Cloud rendering stage

The first rendering module is now in the repository at `src/clip_renderer.py`.

## What it can do
- Accept a source video already staged on a cloud runner.
- Enforce a 15–30 second segment.
- Generate English narration audio with the optional edge-tts package.
- Render a 1080x1920 (9:16) MP4 using FFmpeg.
- Create a basic SRT caption file and a frame thumbnail.
- Write title, description and hashtag metadata to JSON.

## What it does not do yet
- It does not find or download gameplay videos.
- It does not prove a source's license or clear embedded music.
- It does not use AI to find kills, wins, funny moments or other highlights.
- Captions currently show the narration as one timed block, not animated word-by-word captions.
- It does not store outputs in durable cloud storage or upload to YouTube/Instagram/Facebook.

## Safety and operation
The renderer accepts a local path only; in GitHub Actions this means a temporary cloud-runner file, not the user's laptop. Do not stage a source unless its commercial reuse, editing, redistribution and audio rights have been independently checked and recorded in `config/source_registry.json`. Publishing remains disabled.

## Example (after a rights-cleared source is staged)
```bash
python -m pip install -r requirements-render.txt
python src/clip_renderer.py --source /tmp/cleared-gameplay.mp4 --start 12 --duration 20 --narration "What a last-second comeback!" --title "Insane comeback" --description "A last-second gaming comeback." --hashtags "#gaming #shorts #comeback"
```

The example is not part of the scheduled workflow yet. A licensed source intake and quality-check stage must be connected before automation can call it safely.
