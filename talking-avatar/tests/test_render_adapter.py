"""Unit/integration smoke test for the SadTalker adapter using a fake inference script."""
import tempfile
import subprocess
import sys
from pathlib import Path

ADAPTER = Path(__file__).resolve().parents[1] / "render_sadtalker.py"

def test_adapter_copies_generated_mp4():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        repo = root / "fake_sadtalker"
        repo.mkdir()
        (repo / "results").mkdir()
        (repo / "inference.py").write_text(
            "from pathlib import Path\n"
            "import argparse\n"
            "p=argparse.ArgumentParser()\n"
            "p.add_argument('--driven_audio'); p.add_argument('--source_image'); "
            "p.add_argument('--result_dir'); p.add_argument('--preprocess'); p.add_argument('--still',action='store_true')\n"
            "a=p.parse_args()\n"
            "out=Path(a.result_dir); out.mkdir(parents=True,exist_ok=True)\n"
            "(out/'smoke.mp4').write_bytes(b'fake-mp4-test-data')\n",
            encoding="utf-8",
        )
        image, audio = root/"portrait.png", root/"audio.wav"
        image.write_bytes(b"fake-image")
        audio.write_bytes(b"fake-audio")
        target = root/"output.mp4"
        proc = subprocess.run(
            [sys.executable, str(ADAPTER), "--repo", str(repo),
             "--image", str(image), "--audio", str(audio), "--output", str(target)],
            capture_output=True, text=True,
        )
        assert proc.returncode == 0, proc.stderr + proc.stdout
        assert target.exists()
        assert target.read_bytes() == b"fake-mp4-test-data"
        assert "RENDER_OK" in proc.stdout
