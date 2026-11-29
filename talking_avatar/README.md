# AI PINTAR Talking Avatar (SadTalker adapter)

This adapter runs a **real local SadTalker inference process** when the engine and model weights are installed. It does not claim a GPU/cloud deployment.

## Requirements
- Python 3.10+
- SadTalker checkout (upstream project) and its model weights installed
- FFmpeg available on PATH
- A portrait image and generated narration audio

## Run
```bash
python talking_avatar/run_sadtalker.py --engine-dir /path/to/SadTalker --image presenter.png --audio narration.wav --output-dir output/avatar
```

Set `SADTALKER_PYTHON` to the engine's Python interpreter if its dependencies use a separate environment. Default is the current Python interpreter. The runner invokes SadTalker's `inference.py`, checks exit status, and verifies that a non-empty MP4 was produced. It fails closed; it does not fabricate a success artifact.

The engine is not bundled here. Download SadTalker from its upstream repository, install it and its model weights according to upstream instructions, and review the upstream license before commercial use. GPU availability is not guaranteed; inference can be slow or fail on CPU/unsupported environments.
