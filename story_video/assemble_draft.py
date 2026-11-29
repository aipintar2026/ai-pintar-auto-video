#!/usr/bin/env python3
"""Validate a story-video JSON manifest and assemble a vertical draft with FFmpeg.

This scaffold expects local image assets and a local narration audio file.
It intentionally does not generate assets or publish automatically.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

def run(cmd):
    subprocess.run(cmd, check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", help="Story JSON manifest")
    ap.add_argument("--output", default="output/ai_pintar_draft.mp4")
    ap.add_argument("--size", default="1080x1920")
    args = ap.parse_args()

    manifest_path = Path(args.manifest).resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    base = manifest_path.parent
    scenes = data.get("scenes", [])
    audio = Path(data.get("audio", ""))
    audio = audio if audio.is_absolute() else base / audio
    if not scenes or not audio.exists():
        sys.exit("Manifest must contain scenes and an existing audio file.")
    for s in scenes:
        image = Path(s.get("image", ""))
        image = image if image.is_absolute() else base / image
        if not image.exists():
            sys.exit(f"Missing scene image: {image}")
        if float(s.get("duration", 0)) <= 0:
            sys.exit(f"Scene {s.get('id')} duration must be > 0")

    width, height = map(int, args.size.split("x"))
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    work = output.parent / "scene_clips"
    work.mkdir(exist_ok=True)
    clips = []

    for idx, scene in enumerate(scenes, 1):
        image = Path(scene["image"])
        image = image if image.is_absolute() else base / image
        clip = work / f"scene_{idx:02d}.mp4"
        duration = float(scene["duration"])
        run([
            "ffmpeg", "-y", "-loop", "1", "-i", str(image),
            "-t", str(duration), "-vf",
            f"scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},setsar=1,fps=30",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an",
            str(clip)
        ])
        clips.append(clip)

    concat_file = work / "concat.txt"
    concat_file.write_text("\n".join(f"file '{c.as_posix()}'" for c in clips)+"\n", encoding="utf-8")
    silent = work / "joined.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
         "-c", "copy", str(silent)])
    run(["ffmpeg", "-y", "-i", str(silent), "-i", str(audio),
         "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(output)])
    print(f"DRAFT_RENDER_OK: {output}")

if __name__ == "__main__":
    main()
