import json,sqlite3
from pathlib import Path
from datetime import datetime,timezone
from .config import SQLITE_PATH
def db():
 Path(SQLITE_PATH).parent.mkdir(parents=True,exist_ok=True)
 c=sqlite3.connect(SQLITE_PATH);c.row_factory=sqlite3.Row;return c
def init():
 with db() as c:c.execute("CREATE TABLE IF NOT EXISTS cases(id INTEGER PRIMARY KEY,created_at TEXT,question TEXT,answer TEXT,analysis TEXT)")
def save(q,a,x):
 init()
 with db() as c:
  cur=c.execute("INSERT INTO cases(created_at,question,answer,analysis) VALUES(?,?,?,?)",(datetime.now(timezone.utc).isoformat(),q,a,json.dumps(x,ensure_ascii=False)))
  return cur.lastrowid
def all_cases():
 init()
 with db() as c:return [dict(r) for r in c.execute("SELECT id,created_at,question,answer FROM cases ORDER BY id DESC LIMIT 50")]
def one(i):
 init()
 with db() as c:r=c.execute("SELECT * FROM cases WHERE id=?",(i,)).fetchone()
 if not r:return None
 x=dict(r);x["analysis"]=json.loads(x.pop("analysis") or "{}");return x
