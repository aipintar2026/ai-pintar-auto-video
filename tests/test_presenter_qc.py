import tempfile
import unittest
import json
from pathlib import Path
from unittest.mock import patch
from subprocess import CompletedProcess

from engine.qc import validate_presenter_video

class PresenterQCTests(unittest.TestCase):
    def test_accepts_raw_presenter_nonfinal_resolution(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"presenter.mp4"; p.write_bytes(b"x"*120_000)
            data={"format":{"duration":"36"},"streams":[{"codec_type":"video","width":720,"height":1280,"codec_name":"h264"}]}
            fake=CompletedProcess(args=[],returncode=0,stdout=json.dumps(data),stderr="")
            with patch("engine.qc.subprocess.run",return_value=fake):
                result=validate_presenter_video(p)
            self.assertEqual(result["resolution"],"720x1280")
            self.assertEqual(result["duration"],36)

    def test_rejects_missing_video_stream(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"presenter.mp4"; p.write_bytes(b"x"*120_000)
            data={"format":{"duration":"36"},"streams":[]}
            fake=CompletedProcess(args=[],returncode=0,stdout=json.dumps(data),stderr="")
            with patch("engine.qc.subprocess.run",return_value=fake):
                with self.assertRaisesRegex(RuntimeError,"stream video"):
                    validate_presenter_video(p)

if __name__ == "__main__": unittest.main()
