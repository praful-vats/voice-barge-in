"""Durable local release and independent idempotent mock receiver."""
import sqlite3
from contextlib import closing
from pathlib import Path


class Journal:
    def __init__(self, directory):
        root = Path(directory)
        root.mkdir(parents=True, exist_ok=True)
        self.path = root / "journal.db"
        self.remote = root / "receiver.db"
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS intent(id TEXT PRIMARY KEY, arg TEXT NOT NULL,
              auth INTEGER NOT NULL, need INTEGER NOT NULL, state TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS outbox(id TEXT PRIMARY KEY, arg TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS history(seq INTEGER PRIMARY KEY,id TEXT,state TEXT);
            """)
        with closing(sqlite3.connect(self.remote)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS effects(id TEXT PRIMARY KEY,arg TEXT NOT NULL)")

    def prepare(self, key, arg, authorized, required_words):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            params = (arg, int(authorized), required_words)
            old = db.execute("SELECT arg,auth,need FROM intent WHERE id=?", (key,)).fetchone()
            if old and old != params:
                raise ValueError("Idempotency key bound to different intent")
            if not old:
                db.execute("INSERT INTO intent VALUES(?,?,?,?,?)", (key,*params,"prepared"))
                db.execute("INSERT INTO history(id,state) VALUES(?,?)",(key,"prepared"))

    def settle(self, key, words, cancel=False):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            arg, auth, need, state = db.execute("SELECT arg,auth,need,state FROM intent WHERE id=?", (key,)).fetchone()
            if state != "prepared":
                return state
            if cancel:
                state = "cancelled"
            elif auth and words >= need:
                state = "committed"
                db.execute("INSERT INTO outbox VALUES(?,?)", (key,arg))
            else:
                return state
            db.execute("UPDATE intent SET state=? WHERE id=?", (state,key))
            db.execute("INSERT INTO history(id,state) VALUES(?,?)",(key,state))
            return state

    def dispatch(self, crash=False):
        with closing(sqlite3.connect(self.path)) as db:
            pending = db.execute("SELECT id,arg FROM outbox ORDER BY id").fetchall()
        for key, arg in pending:
            with closing(sqlite3.connect(self.remote)) as receiver, receiver:
                receiver.execute("INSERT OR IGNORE INTO effects VALUES(?,?)", (key,arg))
            if crash:
                raise RuntimeError("Injected lost reply after receiver COMMIT")
            with closing(sqlite3.connect(self.path)) as db, db:
                if db.execute("DELETE FROM outbox WHERE id=?", (key,)).rowcount:
                    db.execute("UPDATE intent SET state='completed' WHERE id=?", (key,))
                    db.execute("INSERT INTO history(id,state) VALUES(?,?)",(key,"completed"))

    def audit(self):
        with closing(sqlite3.connect(self.path)) as db, closing(sqlite3.connect(self.remote)) as receiver:
            return dict(history=db.execute("SELECT id,state FROM history ORDER BY seq").fetchall(),
                        effects=receiver.execute("SELECT id,arg FROM effects ORDER BY id").fetchall())
