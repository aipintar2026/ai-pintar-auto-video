import sys
from pathlib import Path
import tempfile

# Ensure the repository root is importable when this test is run as a script.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import main

main.validate_topics()
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "captions.srt"
    main.create_subtitles(main.TOPICS[0], 7.0, out)
    content = out.read_text(encoding="utf-8")
    assert "-->" in content and "JAGA DATA PRIBADI" in content
    assert content.strip(), "subtitle file must not be empty"
print("SMOKE TEST PASS: topic validation and subtitle generation")
