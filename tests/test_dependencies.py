import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from voice_control.dependencies import DependencyJournal

class ExternalEffects(unittest.TestCase):
    def test_facts_and_predecessors_survive_restart(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=DependencyJournal(tmp)
            j.prepare("lookup","read","grant");j.prepare("hold","compensatable","grant",["word:R:1:3"],["lookup"])
            self.assertEqual(j.release("lookup"),"prepared")
            j.observe("grant");self.assertEqual(j.release("lookup"),"committed")
            self.assertEqual(j.dispatch("lookup"),"completed")
            j.observe("word:R:0:3");self.assertEqual(j.release("hold"),"authorized")
            j.observe("word:R:1:3");self.assertEqual(DependencyJournal(tmp).release("hold"),"committed")
            j.dispatch("hold")
            self.assertEqual(j.compensate("hold",True),"compensation_failed")
            self.assertEqual(j.compensate("hold"),"compensated")
            self.assertEqual(j.compensate("hold"),"compensated")
    def test_unknown_irreversible_and_retryable(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=DependencyJournal(tmp);j.observe("grant")
            for kind in ["irreversible","idempotent"]:
                j.prepare(kind,kind,"grant");j.release(kind)
                with self.assertRaises(TimeoutError):j.dispatch(kind,True)
                again=DependencyJournal(tmp)
                self.assertEqual(again.dispatch(kind),"unknown" if kind=="irreversible" else "completed")
                self.assertEqual(again.reconcile(kind),"completed")
                with self.assertRaises(ValueError):j.compensate(kind)
            with j.transaction(j.receiver) as p:self.assertEqual(p.execute("SELECT COUNT(*) FROM effect").fetchone()[0],2)
    def test_cycle_and_cancel(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=DependencyJournal(tmp)
            with self.assertRaises(ValueError):j.prepare("cycle","read","grant",after=["cycle"])
            j.prepare("x","reversible","grant")
            j.release("x",True);j.observe("grant")
            self.assertEqual(j.dispatch("x"),"cancelled")

