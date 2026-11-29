#!/usr/bin/env python3
"""Isolated CLI adapter to invoke SadTalker and copy the resulting MP4."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path
import time

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", required=True, help="SadTalker checkout directory")
    p.add_argument("--image", required=True, help="Portrait image path")
    p.add_argument("--audio", required=True, help="Input audio path")
    p.add_argument("--output", required=True, help="Final MP4 path")
    p.add_argument("--still", action="store_true", default=True)
    p.add_argument("--preprocess", choices=["crop", "resize", "full"], default="crop")
    args = p.parse_args()

    repo = Path(args.repo).resolve()
    image = Path(args.image).resolve()
    audio = Path(args.audio).resolve()
    output = Path(args.output).resolve()
    inference = repo / "inference.py"

    for f in (inference, image, audio):
        if not f.exists():
            sys.exit(f"Missing required file: {f}")
    output.parent.mkdir(parents=True, exist_ok=True)

    results = repo / "results"
    before = set(results.glob("*")) if results.exists() else set()
    command = [sys.executable, str(inference), "--driven_audio", str(audio),
               "--source_image", str(image), "--result_dir", str(results),
               "--preprocess", args.preprocess, "--still"]
    print("Launching SadTalker CLI...")
    subprocess.run(command, cwd=repo, check=True)

    videos = sorted(results.rglob("*.mp4"), key=lambda f: f.stat().st_mtime, reverse=True)
    candidates = [v for v in videos if v.parent not in before]
    if not candidates:
        candidates = videos
    if not candidates:
        sys.exit("SadTalker completed but no MP4 was found in results.")
    shutil.copy2(candidates[0], output)
    if output.stat().st_size == 0:
        sys.exit("Output MP4 is empty.")
    print(f"RENDER_OK: {output} ({output.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
