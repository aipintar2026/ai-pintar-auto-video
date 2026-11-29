# AI PINTAR 2.0 — SadTalker Render Adapter (prototype)

This is an isolated adapter for a real SadTalker checkout. It does **not** alter the existing production pipeline.

## Requirements
- A working OpenTalker/SadTalker checkout
- Python dependencies and model checkpoints installed in that checkout
- A local/remote GPU environment supported by SadTalker
- Input portrait and WAV/MP3 audio files

## Usage
```bash
python talking-avatar/render_sadtalker.py --repo /path/to/SadTalker --image presenter.jpg --audio speech.wav --output output/avatar.mp4
```

The adapter invokes SadTalker's `inference.py` with `--still` and `--preprocess crop`, then searches the result folder for a generated MP4 and copies it to the requested output path. It exits non-zero if inference fails or no video is found.

This prototype does not download model weights or claim a free GPU server is guaranteed. The first cloud test target is a Hugging Face ZeroGPU community Space that reports GPU allocation only during inference; community availability and limits can change.
