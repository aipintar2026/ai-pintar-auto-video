import tempfile
from pathlib import Path
import main

main.validate_topics()
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "captions.srt"
    main.create_subtitles(main.TOPICS[0], 7.0, out)
    content = out.read_text(encoding="utf-8")
    assert "-->" in content and "JAGA DATA PRIBADI" in content
    assert content.strip().endswith("")
print("SMOKE TEST PASS: topic validation and subtitle generation")
