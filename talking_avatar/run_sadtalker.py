#!/usr/bin/env python3
"""Strict CLI adapter for real SadTalker inference."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine-dir", required=True, type=Path)
    p.add_argument("--image", required=True, type=Path)
    p.add_argument("--audio", required=True, type=Path)
    p.add_argument("--output-dir", required=True, type=Path)
    p.add_argument("--still", action="store_true", help="Use SadTalker still mode")
    p.add_argument("--enhancer", action="store_true", help="Enable face enhancement (requires installed enhancer)")
    args = p.parse_args()

    engine = args.engine_dir.resolve()
    inference = engine / "inference.py"
    image = args.image.resolve()
    audio = args.audio.resolve()
    outdir = args.output_dir.resolve()
    for label, path in (("engine inference.py", inference), ("portrait", image), ("audio", audio)):
        if not path.is_file():
            p.error(f"{label} missing: {path}")
    outdir.mkdir(parents=True, exist_ok=True)

    interpreter = os.environ.get("SADTALKER_PYTHON", sys.executable)
    cmd = [interpreter, str(inference), "--driven_audio", str(audio),
           "--source_image", str(image), "--result_dir", str(outdir),
           "--preprocess", "full", "--size", "256"]
    if args.still:
        cmd.append("--still")
    if args.enhancer:
        cmd.extend(["--enhancer", "gfpgan"])

    print("Running SadTalker inference process...")
    print("Interpreter:", interpreter)
    result = subprocess.run(cmd, cwd=str(engine), check=False)
    if result.returncode:
        raise SystemExit(f"SadTalker exited with code {result.returncode}")

    videos = [x for x in outdir.rglob("*.mp4") if x.is_file() and x.stat().st_size > 100_000]
    if not videos:
        raise SystemExit("Inference returned success but no valid MP4 (>100 KB) was found.")
    videos.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    print(f"PASS: real inference output verified: {videos[0]} ({videos[0].stat().st_size} bytes)")

if __name__ == "__main__":
    main()
