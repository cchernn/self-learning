"""agent_worker.py  —  scheduler + queue + secrets + limits
  python agent_worker.py add "Give 3 risks of trading EMA crossovers on 5-min bars"
  python agent_worker.py run      # drain pending jobs, then exit (cron calls this)
  python agent_worker.py status
"""
import asyncio, os, sqlite3, sys, time
from claude_agent_sdk import (query, ClaudeAgentOptions,
                              AssistantMessage, ResultMessage, TextBlock)

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jobs.db")
MAX_ATTEMPTS = 3
JOB_TIMEOUT_S = 120     # wall-clock cap per job
STALE_AFTER_S = 600     # 'running' longer than this = crashed worker

def db():
    con = sqlite3.connect(DB, timeout=30)
    con.execute("""CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY, prompt TEXT, status TEXT DEFAULT 'pending',
        attempts INTEGER DEFAULT 0, result TEXT, cost REAL, updated REAL)""")
    return con

def preflight():
    if os.environ.get("ANTHROPIC_API_KEY"):   # would override your subscription
        sys.exit("ANTHROPIC_API_KEY is set. Unset it.")
    if not os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
        print("warn: no CLAUDE_CODE_OAUTH_TOKEN; relying on interactive `claude` login")

def claim(con):
    """Atomically take one pending job; overlapping runs can't grab the same one."""
    con.execute("UPDATE jobs SET status='pending' WHERE status='running' AND updated<?",
                (time.time() - STALE_AFTER_S,))          # recover crashed jobs
    with con:
        row = con.execute("SELECT id, prompt, attempts FROM jobs "
                          "WHERE status='pending' ORDER BY id LIMIT 1").fetchone()
        if not row:
            return None
        n = con.execute("UPDATE jobs SET status='running', attempts=attempts+1, updated=? "
                        "WHERE id=? AND status='pending'", (time.time(), row[0])).rowcount
        return row if n == 1 else None                    # lost the race

def finish(con, job_id, attempts, ok, text, cost):
    status = "done" if ok else ("failed" if attempts + 1 >= MAX_ATTEMPTS else "pending")
    with con:
        con.execute("UPDATE jobs SET status=?, result=?, cost=?, updated=? WHERE id=?",
                    (status, text[:2000], cost, time.time(), job_id))
    print(f"job {job_id}: {status} (attempt {attempts+1}) cost≈${cost or 0:.4f}")

async def run_agent(prompt):
    opts = ClaudeAgentOptions(
        model="haiku",          # cheap tier for background work
        tools=[],               # least privilege
        max_turns=3,            # stop loops
        max_budget_usd=0.05,    # per-job spend cap (estimated)
        system_prompt="Concise trading-research assistant. Under 120 words.",
    )
    text, result = [], None
    async for msg in query(prompt=prompt, options=opts):
        if isinstance(msg, AssistantMessage):
            text += [b.text for b in msg.content if isinstance(b, TextBlock)]
        elif isinstance(msg, ResultMessage):
            result = msg
    ok = result is not None and not result.is_error
    out = (result.result if result and result.result else "\n".join(text))
    return ok, out, (result.total_cost_usd if result else None)

async def run_all():
    preflight()
    con = db()
    while (job := claim(con)):
        job_id, prompt, attempts = job
        try:
            ok, text, cost = await asyncio.wait_for(run_agent(prompt), JOB_TIMEOUT_S)
        except Exception as e:   # timeout, auth, rate limit, CLI crash...
            ok, text, cost = False, f"{type(e).__name__}: {e}", None
        finish(con, job_id, attempts, ok, text, cost)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    con = db()
    if cmd == "add":
        with con:
            con.execute("INSERT INTO jobs(prompt, updated) VALUES(?,?)",
                        (sys.argv[2], time.time()))
        print("queued")
    elif cmd == "run":
        asyncio.run(run_all())
    else:
        for r in con.execute("SELECT id,status,attempts,cost,substr(result,1,60) FROM jobs"):
            print(r)