import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"testbed/words"))
from study import classify,stimulus,write_wav

class AudioReference(unittest.TestCase):
    def test_speech_and_marker_only_control(self):
        label="1_jackson_5"
        voice,base,_=stimulus(label)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"capture.wav"
            write_wav(p,base+voice)
            self.assertEqual(classify(p,label)["reference"],"complete")
            write_wav(p,base)
            self.assertEqual(classify(p,label)["reference"],"incomplete")
            write_wav(p,base*0)
            self.assertEqual(classify(p,label)["reference"],"indeterminate")

