#!/usr/bin/env python3
"""sys-puek13 — the typed redrive verb: `wf.py redrive <run_id> [node_id]`.

Field shape (2026-11-04): a blocked-lane redrive was hand-compounded — the
invocation was the wrong CLI shape, the cleanup `rm` hit the WRONG node-record
tree, the compound command tripped the nohup guard so the cleanup never even
ran, and the replayed WORKFLOW_FAILED ping then cost four owner reconciliation
turns. Resume is a daily operation; it must be ONE argv command.

The contract (three laws, pinned here):

  L1 SCOPE: redrive clears ONLY that run's COMMITTED failed node records —
     every failed node, or exactly the named one. A done record is a
     committed fact, not cleanup bait: targeting one refuses. A run with no
     committed failure refuses (idempotence: a second redrive is a refusal,
     never a silent no-op that hides a typo'd run id).

  L2 ONE COMMAND: the verb runs as a single argv call with its own exit code
     — no shell, no compound, so the nohup guard cannot intercept it.

  L3 PING SUPPRESSION: the CURRENT run.failed wake instance (exactly the
     discriminant notify() would replay) is ACKED into wake.jsonl as a
     delivered row, so the replayed failure ping for redriven nodes writes
     nothing (the dedupe law reused, not a new flag). Remaining failures
     that fail again after the resume mint a fresh instance and ping
     honestly.

Run (suite-style, fresh private root per invocation):
  env HERMES_HOME=$(mktemp -d) WF_RUNS_ROOT=$(mktemp -d) \
     python3 tests/test_redrive_verb_puek.py
"""
import json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILD = Path(os.environ.get("WF_TEST_BUILD") or HERE.parent)   # dir with wf.py/__init__.py
os.environ["WF_TEST_BUILD"] = str(BUILD)
HOME = HERE / "home-puek-redrive"
shutil.rmtree(HOME, ignore_errors=True); HOME.mkdir()
os.environ["HERMES_HOME"] = str(HOME)
os.environ["WF_RUNS_ROOT"] = str(HOME / "workflows")     # #71 law: env pin, not home alone
sys.path.insert(0, str(BUILD))
import wf  # noqa: E402

ok = True
def check(label, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + label + ("" if cond or not detail else f"  {detail}"))
    ok = ok and bool(cond)

RUNS = Path(os.environ["WF_RUNS_ROOT"]); RUNS.mkdir(parents=True, exist_ok=True)

GRAPH = {"name": "puek", "nodes": [
    {"id": "a", "type": "agent", "goal": "LIST: a"},
    {"id": "b", "type": "agent", "goal": "LIST: b", "after": ["a"]},
    {"id": "c", "type": "agent", "goal": "LIST: c", "after": ["a"]},
]}
BYID = {n["id"]: n for n in GRAPH["nodes"]}

def mkrun(name, commits):
    r = RUNS / name
    shutil.rmtree(r, ignore_errors=True)
    (r / "nodes").mkdir(parents=True)
    (r / "graph.json").write_text(json.dumps(GRAPH))
    (r / "run.json").write_text(json.dumps({"owner": {"session_id": "sess-puek"}}))
    for nid, rec in commits.items():
        wf.save_node(r, BYID[nid], BYID, dict(rec))
    return r

def redrive(*args):
    return subprocess.run([sys.executable, str(BUILD / "wf.py"), "redrive", *args],
                          capture_output=True, text=True, env=os.environ, timeout=30)

FAILED = {"status": "failed", "error": "boom", "ms": 0}
DONE = {"status": "done", "output": {"ok": True}, "ms": 0}

# ---- L2 first: the CLI shape itself ------------------------------------------
p = redrive()
check("U1 bare `redrive` answers the usage line with exit 2",
      p.returncode == 2 and "usage:" in p.stdout and "redrive <run_id>" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive("--help")
check("U2 `redrive --help` answers the same usage (rc 2, no run lookup)",
      p.returncode == 2 and "usage:" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive("does-not-exist-puek")
check("U1 unknown run refuses (rc 1, REFUSED, no graph touched)",
      p.returncode == 1 and "REFUSED" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")

# ---- L1 + L3: targeted redrive of ONE failed node ----------------------------
r1 = mkrun("run-targeted", {"a": DONE, "b": FAILED, "c": FAILED})
disc = wf._wake_identity(r1, "run.failed", None, graph=GRAPH)   # the instance a resume replays
exp_tid = wf._wake_tid(r1.name, "run.failed", disc)
p = redrive(r1.name, "b")
check("R1 targeted redrive exits 0 and names what it cleared",
      p.returncode == 0 and "REDRIVEN" in p.stdout and "b" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")
check("R2 clears exactly the targeted node record",
      not (r1 / "nodes" / "b.json").exists()
      and (r1 / "nodes" / "a.json").exists() and (r1 / "nodes" / "c.json").exists())
rows = [json.loads(l) for l in (r1 / "wake.jsonl").read_text().splitlines()]
ack = [x for x in rows if x.get("ack") == "redrive"]
check("R3 the current run.failed instance is acked as delivered (ping suppressed)",
      len(ack) == 1 and ack[0].get("id") == exp_tid and ack[0].get("delivered") is True,
      f"rows={rows} exp_tid={exp_tid}")
ev = [json.loads(l) for l in (r1 / "events.jsonl").read_text().splitlines()]
check("R4 run.redrive is in the ledger",
      any(e.get("event") == "run.redrive" and e.get("nodes") == ["b"] for e in ev))
# The suppression law IS notify's dedupe: a replayed notify for the acked
# instance writes no row for it (the committed-failure observer may legitimately
# land other rows, and the residual {c} failure is a FRESH instance).
wf.notify(r1, "run.failed", graph=GRAPH)
rows2 = [json.loads(l) for l in (r1 / "wake.jsonl").read_text().splitlines()]
check("R5 replayed run.failed ping over the acked instance writes nothing",
      sum(1 for x in rows2 if x.get("id") == exp_tid) == 1,   # only the ack row
      f"rows={[(x.get('event'), x.get('id'), x.get('delivered')) for x in rows2]}")
check("R5b the residual failure re-pings as a FRESH instance (honest, not suppressed)",
      any(x.get("event") == "run.failed" and x.get("id") != exp_tid for x in rows2))

# ---- L1 refusals --------------------------------------------------------------
p = redrive(r1.name, "a")
check("F1 targeting a committed DONE record refuses — no committed failure",
      p.returncode == 1 and "REFUSED" in p.stdout and (r1 / "nodes" / "a.json").exists(),
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive(r1.name, "nope")
check("F2 unknown node id refuses and touches nothing",
      p.returncode == 1 and "REFUSED" in p.stdout and (r1 / "nodes" / "c.json").exists(),
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive(r1.name)
check("F3 whole-run redrive sweeps the REMAINING failure (c) — done a stands",
      p.returncode == 0 and not (r1 / "nodes" / "c.json").exists()
      and (r1 / "nodes" / "a.json").exists(),
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive(r1.name)
check("F4 a second redrive on the cleared run refuses (idempotence is loud)",
      p.returncode == 1 and "REFUSED" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")
p = redrive(r1.name, "b")
check("F5 redriving an already-cleared node refuses rather than silently passing",
      p.returncode == 1 and "REFUSED" in p.stdout,
      f"rc={p.returncode} out={p.stdout!r}")

# ---- L1 scope: exactly THAT run's records -------------------------------------
r2 = mkrun("run-sibling", {"a": DONE, "b": FAILED, "c": FAILED})
r3 = mkrun("run-untouched", {"a": DONE, "b": FAILED, "c": FAILED})
p = redrive(r2.name)
check("S1 whole-run redrive clears both committed failures",
      p.returncode == 0 and not (r2 / "nodes" / "b.json").exists()
      and not (r2 / "nodes" / "c.json").exists() and (r2 / "nodes" / "a.json").exists(),
      f"rc={p.returncode} out={p.stdout!r}")
check("S2 the sibling run's records are untouched",
      (r3 / "nodes" / "b.json").exists() and (r3 / "nodes" / "c.json").exists())

# ---- L3 honest re-ping: the IDENTICAL re-failure after redrive ----------------
# (review_join R5 gap: R5/R5b notify with b already cleared, so the failed set
# is {c} and can never equal the acked {b,c} discriminant. The case that must
# ping is the deterministic re-failure of the SAME set after `wf.py run`.)
r4 = mkrun("run-refail", {"a": DONE, "b": FAILED, "c": FAILED})
ack_tid = wf._wake_tid(r4.name, "run.failed",
                       wf._wake_identity(r4, "run.failed", None, graph=GRAPH))
p = redrive(r4.name)
check("R6 whole-run redrive of the re-fail fixture clears both committed failures",
      p.returncode == 0 and not (r4 / "nodes" / "b.json").exists()
      and not (r4 / "nodes" / "c.json").exists(),
      f"rc={p.returncode} out={p.stdout!r}")
for nid in ("b", "c"):                        # the deterministic re-failure
    wf.save_node(r4, BYID[nid], BYID, dict(FAILED))
wf.notify(r4, "run.failed", graph=GRAPH)
rows4 = [json.loads(l) for l in (r4 / "wake.jsonl").read_text().splitlines()]
check("R7 identical re-failure after redrive mints a FRESH run.failed row (owner is woken)",
      any(x.get("event") == "run.failed" and x.get("id") != ack_tid
          and x.get("ack") != "redrive" for x in rows4),
      f"rows={[(x.get('event'), x.get('id'), x.get('ack')) for x in rows4]} ack_tid={ack_tid}")

shutil.rmtree(HOME, ignore_errors=True)
print(("" if ok else "FAILURES PRESENT ") + "DONE")
sys.exit(0 if ok else 1)
