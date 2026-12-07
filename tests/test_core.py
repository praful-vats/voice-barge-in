import sys, tempfile, unittest
from pathlib import Path
from itertools import permutations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from voice_control.horizons import Coverage
from voice_control.effects import Journal
from voice_control.simulator import world, simulate, PROFILES, METHODS

class Core(unittest.TestCase):
    def test_ack_permutation(self):
        for order in permutations([(0,480),(960,1440),(480,960)]):
            h=Coverage(1,1440)
            h.accept(2,[(0,1440)])
            self.assertEqual(h.prefix,0)
            for rg in order:
                h.accept(1,[rg]);h.accept(1,[rg])
            self.assertEqual(h.words([400,900,1500]),2)

    def test_hole_and_partial(self):
        h=Coverage(1,1440);h.accept(1,[(0,480),(960,1440)])
        self.assertEqual(h.prefix,480)
        self.assertEqual(h.words([400,900,1300]),1)
        with self.assertRaises(ValueError):h.accept(1,[(300,1500)])
        self.assertEqual(h.prefix,480)

    def test_receiver_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            journal=Journal(tmp)
            journal.prepare('t','save',True,2)
            self.assertEqual(journal.settle('t',1),'prepared')
            self.assertEqual(journal.settle('t',2),'committed')
            with self.assertRaises(RuntimeError):journal.dispatch(crash=True)
            reopened=Journal(tmp);reopened.dispatch();reopened.dispatch()
            self.assertEqual(reopened.audit()['effects'],[('t','save')])
            self.assertEqual(reopened.audit()['history'][-1][1],'completed')
            with self.assertRaises(ValueError):reopened.prepare('t','other',True,2)

    def test_unapproved_and_cancelled(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=Journal(tmp);j.prepare('x','write',False,0)
            self.assertEqual(j.settle('x',10),'prepared')
            self.assertEqual(j.settle('x',10,True),'cancelled')
            self.assertEqual(j.settle('x',10),'cancelled')
            j.dispatch();self.assertFalse(j.audit()['effects'])

    def test_telemetry_parity(self):
        for profile in PROFILES:
            w=world(17,profile)
            for method in METHODS:
                row,events=simulate(w,method,True)
                self.assertEqual(row,simulate(w,method,False)[0])
                self.assertLessEqual(row['confirmed'],row['reference'])
                self.assertEqual([x['ms'] for x in events],sorted(x['ms'] for x in events))
                self.assertEqual((row,events), simulate(world(17,profile),method,True))

    def test_overlap_fixture(self):
        self.assertEqual(sum(max(0,min(b,200)-max(a,60)) for a,b in [(100,140),(170,220)]),70)
