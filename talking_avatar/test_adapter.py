import tempfile
import unittest
from pathlib import Path
import subprocess
import sys

RUNNER = Path(__file__).with_name("run_sadtalker.py")

class AdapterTests(unittest.TestCase):
    def test_missing_inputs_fails(self):
        with tempfile.TemporaryDirectory() as td:
            result = subprocess.run([sys.executable, str(RUNNER), "--engine-dir", td,
                "--image", td+"/missing.png", "--audio", td+"/missing.wav",
                "--output-dir", td+"/out"], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()
