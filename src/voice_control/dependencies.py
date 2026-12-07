"""Local causal outbox with explicit observation facts and receiver-owned outcomes.

An operation's prerequisite list is immutable. Only earlier, already-declared operations
can enter it. This makes a cycle unrepresentable via the public API. All operations bind
to the local demonstration receiver; a provider is never inferred from caller data.
"""
import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path

KINDS={"read","idempotent","reversible","compensatable","irreversible"}
class DependencyJournal:
    def __init__(self,root):
        root=Path(root);root.mkdir(parents=True,exist_ok=True)
        self.sender=root/"causal.db"; self.receiver=root/"provider.db"
        with self.transaction() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS task(id TEXT PRIMARY KEY, spec TEXT, state TEXT);
                CREATE TABLE IF NOT EXISTS fact(id TEXT PRIMARY KEY);
                CREATE TABLE IF NOT EXISTS history(seq INTEGER PRIMARY KEY, task TEXT, state TEXT);
            """)
        with self.transaction(self.receiver) as db:
            db.execute("CREATE TABLE IF NOT EXISTS effect(id TEXT PRIMARY KEY, undone INTEGER DEFAULT 0)")
    @contextmanager
    def transaction(self,path=None):
        db=sqlite3.connect(path or self.sender,timeout=15)
        try:
            db.execute("BEGIN IMMEDIATE");yield db;db.commit()
        finally:db.close()
    def prepare(self,key,kind,authority,requires=(),after=()):
        if not key or kind not in KINDS or not authority:raise ValueError("Invalid operation")
        spec=json.dumps([kind,authority,sorted(set(requires)),sorted(set(after))])
        with self.transaction() as db:
            old=db.execute("SELECT spec FROM task WHERE id=?",(key,)).fetchone()
            if old:
                if old[0]!=spec:raise ValueError("Immutable operation key reused")
                return
            for parent in after:
                if not db.execute("SELECT 1 FROM task WHERE id=?",(parent,)).fetchone():raise ValueError("Unknown predecessor")
            db.execute("INSERT INTO task VALUES(?,?,'prepared')",(key,spec))
            db.execute("INSERT INTO history(task,state) VALUES(?,'prepared')",(key,))
    def observe(self,fact):
        # Caller authenticates and namespaces the factual event (e.g. response and epoch).
        with self.transaction() as db:db.execute("INSERT OR IGNORE INTO fact VALUES(?)",(fact,))
    @staticmethod
    def move(db,key,state):
        db.execute("UPDATE task SET state=? WHERE id=?",(state,key))
        db.execute("INSERT INTO history(task,state) VALUES(?,?)",(key,state))
        return state
    def release(self,key,cancel=False):
        with self.transaction() as db:
            spec,state=db.execute("SELECT spec,state FROM task WHERE id=?",(key,)).fetchone()
            kind,grant,needs,parents=json.loads(spec)
            if state not in {"prepared","authorized"}:return state
            if cancel:return self.move(db,key,"cancelled")
            facts={r[0] for r in db.execute("SELECT id FROM fact")}
            if grant not in facts:return state
            if state=="prepared":state=self.move(db,key,"authorized")
            done={r[0] for r in db.execute("SELECT id FROM task WHERE state='completed'")}
            return self.move(db,key,"committed") if set(needs)<=facts and set(parents)<=done else state
    def dispatch(self,key,lose_reply=False):
        # Claim prior to the external transaction. Unknown non-repeatable work stays unresolved.
        with self.transaction() as db:
            spec,state=db.execute("SELECT spec,state FROM task WHERE id=?",(key,)).fetchone()
            repeatable=json.loads(spec)[0] in {"read","idempotent"}
            if state=="executing" and not repeatable:return self.move(db,key,"unknown")
            if state not in {"committed","executing"}:return state
            self.move(db,key,"executing")
        with self.transaction(self.receiver) as provider:
            provider.execute("INSERT OR IGNORE INTO effect(id) VALUES(?)",(key,))
        if lose_reply:raise TimeoutError("Receiver reply lost")
        with self.transaction() as db:
            current=db.execute("SELECT state FROM task WHERE id=?",(key,)).fetchone()[0]
            if current in {"executing","unknown"}:return self.move(db,key,"completed")
            return current
    def reconcile(self,key):
        # Positive provider status settles uncertainty. Absence is insufficient to retry.
        with self.transaction(self.receiver) as p:row=p.execute("SELECT undone FROM effect WHERE id=?",(key,)).fetchone()
        with self.transaction() as db:
            state=db.execute("SELECT state FROM task WHERE id=?",(key,)).fetchone()[0]
            if state in {"unknown","executing"} and row==(0,):return self.move(db,key,"completed")
            return state
    def compensate(self,key,fault=False):
        with self.transaction() as db:
            spec,state=db.execute("SELECT spec,state FROM task WHERE id=?",(key,)).fetchone()
            if json.loads(spec)[0] not in {"reversible","compensatable"}:raise ValueError("No compensator for this operation")
            if state not in {"completed","compensating","compensation_failed"}:return state
            self.move(db,key,"compensating")
        if not fault:
            with self.transaction(self.receiver) as p:
                if not p.execute("UPDATE effect SET undone=1 WHERE id=?",(key,)).rowcount:raise ValueError("Missing original effect")
        with self.transaction() as db:
            current=db.execute("SELECT state FROM task WHERE id=?",(key,)).fetchone()[0]
            if current=="compensated":return current
            return self.move(db,key,"compensation_failed" if fault else "compensated")

