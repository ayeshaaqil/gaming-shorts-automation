"""Render a prepared, rights-cleared gameplay segment into a vertical short.

This module deliberately does not download media, discover highlights, or publish.
It only processes a source file already staged on the ephemeral cloud runner after
the rights gate has passed. Requires ffmpeg and the edge-tts Python package.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
from pathlib import Path

try:
    import edge_tts
except ImportError:  # Keep importing/test discovery possible without optional TTS.
    edge_tts = None

VOICE_DEFAULT = "en-US-AriaNeural"


def validate_request(source: Path, start: float, duration: float, narration: str) -> None:
    if not source.is_file():
        raise ValueError("Source video file does not exist.")
    if start < 0:
        raise ValueError("Start time cannot be negative.")
    if not 15 <= duration <= 30:
        raise ValueError("Clip duration must be between 15 and 30 seconds.")
    if not narration.strip():
        raise ValueError("English narration text is required.")


def write_srt(text: str, duration: float, path: Path) -> None:
    """Write a simple readable narration caption; detailed word timing is a later stage."""
    clean = re.sub(r"\\s+", " ", text).strip()
    end_ms = int(duration * 1000)
    def stamp(ms: int) -> str:
        hours, rem = divmod(ms, 3_600_000)
        minutes, rem = divmod(rem, 60_000)
        seconds, millis = divmod(rem, 1000)
        return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"
    path.write_text(
        "1\\n" + stamp(0) + " --> " + stamp(end_ms) + "\\n" + clean + "\\n",
        encoding="utf-8",
    )


async def synthesize_voice(text: str, output: Path, voice: str) -> None:
    if edge_tts is None:
        raise RuntimeError("edge-tts is not installed. Install requirements-render.txt.")
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(str(output))


def run_ffmpeg(args: list[str]) -> None:
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def render(source: Path, start: float, duration: float, narration: str,
           output_dir: Path, title: str, description: str, hashtags: list[str],
           voice: str = VOICE_DEFAULT) -> dict:
    validate_request(source, start, duration, narration)
    output_dir.mkdir(parents=True, exist_ok=True)
    voice_file = output_dir / "voiceover.mp3"
    video_file = output_dir / "short_9x16.mp4"
    captions_file = output_dir / "captions.srt"
    thumbnail_file = output_dir / "thumbnail.jpg"

    asyncio.run(synthesize_voice(narration, voice_file, voice))
    write_srt(narration, duration, captions_file)
    # Center-crop to vertical and burn readable captions into the video.
    video_filter = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,setsar=1,"
        f"subtitles={captions_file}:force_style='FontName=DejaVu Sans,FontSize=20,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,"
        "Outline=3,Alignment=2,MarginV=180'"
    )
    run_ffmpeg([
        "-ss", str(start), "-i", str(source), "-i", str(voice_file),
        "-t", str(duration), "-map", "0:v:0", "-map", "1:a:0",
        "-vf", video_filter, "-r", "30", "-c:v", "libx264",
        "-preset", "veryfast", "-crf", "23", "-c:a", "aac",
        "-b:a", "160k", "-shortest", str(video_file),
    ])
    run_ffmpeg([
        "-ss", str(start + duration / 2), "-i", str(source),
        "-frames:v", "1", "-vf", video_filter, "-q:v", "3",
        str(thumbnail_file),
    ])
    metadata = {
        "title": title.strip(),
        "description": description.strip(),
        "hashtags": hashtags,
        "duration_seconds": duration,
        "aspect_ratio": "9:16",
        "voice": voice,
        "files": {
            "video": video_file.name,
            "voiceover": voice_file.name,
            "captions": captions_file.name,
            "thumbnail": thumbnail_file.name,
        },
        "publishing": "not_connected",
    }
    (output_dir / "metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--start", required=True, type=float)
    parser.add_argument("--duration", required=True, type=float)
    parser.add_argument("--narration", required=True)
    parser.add_argument("--title", default="Gaming highlight")
    parser.add_argument("--description", default="")
    parser.add_argument("--hashtags", default="#gaming #shorts")
    parser.add_argument("--voice", default=VOICE_DEFAULT)
    parser.add_argument("--output", type=Path, default=Path("artifacts/rendered"))
    args = parser.parse_args()
    result = render(
        args.source, args.start, args.duration, args.narration, args.output,
        args.title, args.description, args.hashtags.split(), args.voice,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
