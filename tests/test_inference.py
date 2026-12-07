import unittest,sys
from pathlib import Path
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from voice_control.controllers import table,Detector
from voice_control.simulator import world,simulate
class Inference(unittest.TestCase):
    def test_one_step(self):
        for delay in [0,1,3]:
            for i in range(101):
                p=i/100
                self.assertEqual(table(delay)[1][i],18*(1-p)+p*min(delay,1)<p)
    def test_prefix_causality(self):
        w=world(109,'ideal')
        a=Detector('F');b=Detector('F')
        for i,cue in enumerate(w.cues[:25]):
            self.assertEqual(a.step(cue,20,50-i),b.step(cue,20,50-i))
        b.step(True,300,12)
        self.assertNotEqual(a.score,b.score)
    def test_conservative_oracle(self):
        for i in range(40):
            w=world(i,'loss')
            row,_=simulate(w,'oracle')
            self.assertLessEqual(row['confirmed'],row['reference'])
            if not w.genuine:self.assertIsNone(row['decision'])
