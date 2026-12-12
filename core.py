# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import sqlite3
def run(d,db=":memory:"):
    workers={}
    for w in rows(d["workers"],64):
        i=ident(w["id"])
        if i in workers or type(w["available"]) is not bool:raise ValueError("invalid worker")
        workers[i]=(num(w["vram_mb"],1,1000000),w["available"])
    c=sqlite3.connect(db,timeout=5);c.row_factory=sqlite3.Row
    try:
        c.execute("CREATE TABLE IF NOT EXISTS jobs(seq INTEGER PRIMARY KEY,id TEXT UNIQUE,vram INTEGER,state TEXT,worker TEXT)");c.commit();events=[]
        with c:
            c.execute("BEGIN IMMEDIATE")
            for x in rows(d["operations"],1000):
                a=x["action"]
                if a=="enqueue":
                    i=ident(x["id"]);v=num(x["vram_mb"],1,1000000)
                    if c.execute("SELECT 1 FROM jobs WHERE id=?",(i,)).fetchone():raise ValueError("duplicate job")
                    c.execute("INSERT INTO jobs(id,vram,state) VALUES(?,?,'pending')",(i,v))
                elif a=="dispatch":
                    busy={r[0] for r in c.execute("SELECT worker FROM jobs WHERE state='assigned'")}
                    for job in c.execute("SELECT * FROM jobs WHERE state='pending' ORDER BY seq").fetchall():
                        candidates=sorted((cap,i) for i,(cap,ok) in workers.items() if ok and cap>=job["vram"] and i not in busy)
                        if not candidates:continue
                        _,i=candidates[0];busy.add(i);c.execute("UPDATE jobs SET state='assigned',worker=? WHERE id=?",(i,job["id"]));events.append({"job":job["id"],"worker":i})
                elif a=="finish":
                    i=ident(x["id"]);w=ident(x["worker"]);ok=x["success"]
                    if type(ok) is not bool:raise ValueError("invalid completion")
                    if c.execute("UPDATE jobs SET state=? WHERE id=? AND worker=? AND state='assigned'",("complete" if ok else "failed",i,w)).rowcount!=1:raise ValueError("invalid completion")
                else:raise ValueError("unknown action")
            jobs=[dict(x) for x in c.execute("SELECT id,vram,state,worker FROM jobs ORDER BY seq LIMIT 1001")]
            if len(jobs)>1000:raise ValueError("queue limit")
        return {"jobs":jobs,"assignments":events}
    finally:c.close()
