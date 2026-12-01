#!/usr/bin/env python3
"""sys-wi6asn D1: the runner-owned resume brief — the budget cue's successor half.

The pre-cap cue names ONE fixed artifact, <run>/work/<node>[.<i>]/resume_brief.md.
This test proves the handoff half: a fake cap_exhausted child writes the brief,
dies at the typed cap, and the bounded re-drive of the same (node,index) (a) gets
the predecessor's brief baked into its spawn prompt (logs/<node>.a1.prompt.md),
(b) the bake is an event fact (resume_brief.baked in events.jsonl), and (c) a
brief over the clip is size-capped. The second case — the brief was never
written — must show NO bake, NO event, and a re-drive that answers without the
marker (no-brief spawns stay byte-identical, the golden-solo law).

Engine-driven with the fake hermes (FAKE_MODE=cap_then_brief), mirroring
tests/test_budget_cue_bbfy.py's harness shape.
"""
import importlib.util
import json, os, shutil, subprocess, sys
from pathlib import Path

BUILD = Path(os.environ.get("WF_TEST_BUILD") or Path(__file__).parent)
if os.environ.get("WF_TEST_BUILD") and not (BUILD / "fake").exists():
    raise SystemExit("WF_TEST_BUILD names a tests/ dir (this test reads fixtures under it); got " + str(BUILD))

ROOT = BUILD.parent
sys.path.insert(0, str(ROOT))
HOME = BUILD / "home_wi6asn"
os.environ["HERMES_HOME"] = str(HOME)
os.environ["WF_RUNS_ROOT"] = str(Path(os.environ["HERMES_HOME"]) / "workflows")
RUNS = HOME / "workflows"
env = dict(os.environ, HERMES_HOME=str(HOME), WF_RUNS_ROOT=str(RUNS))
FAKE = str(BUILD / "fake")

fails = 0
def check(label, cond, detail=""):
    global fails
    print(("PASS " if cond else "FAIL ") + label + (f"  [{detail}]" if detail and not cond else ""))
    fails += 0 if cond else 1

def mk(run_id, nodes):
    r = RUNS / run_id
    if r.exists(): shutil.rmtree(r)
    (r / "nodes").mkdir(parents=True)
    (r / "gates").mkdir()
    (r / "graph.json").write_text(json.dumps({"name": run_id, "nodes": nodes}))
    cfg = {"hermes_bin": FAKE, "concurrency": 4, "node_timeout": 60}
    (r / "run.json").write_text(json.dumps(cfg))
    return r

def wf(run_id, extra_env=None):
    e = dict(env)
    for k in ("FAKE_MODE", "FAKE_ATTEMPT_DIR", "FAKE_NO_BRIEF", "FAKE_BRIEF_PAD", "FAKE_LOG"):
        e.pop(k, None)
    e.update(extra_env or {})
    p = subprocess.run([sys.executable, str(ROOT / "wf.py"), "run", run_id],
                       env=e, capture_output=True, text=True, timeout=180)
    return p.stdout.strip()

def events(r):
    p = r / "events.jsonl"
    if not p.exists():
        return []
    out = []
    for l in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(l))
        except Exception:
            pass
    return out

def brief_evs(r):
    return [e for e in events(r) if e.get("event") == "resume_brief.baked"]

shutil.rmtree(HOME, ignore_errors=True)
HOME.mkdir(); RUNS.mkdir()
for _lf in ("fake_wi6_1.log", "fake_wi6_2.log", "fake_wi6_3.log"):
    (BUILD / _lf).write_text("")

NODE = {"id": "a", "type": "agent", "goal": "wi6asn resume-brief lane", "max_turns": 60}
HDR = "## Resume brief from the prior generation"

# ---- (1) brief exists: the re-drive's context carries it + the event is logged ----
r = mk("wi6-bake", [NODE])
wf("wi6-bake", {"FAKE_MODE": "cap_then_brief", "FAKE_LOG": str(BUILD / "fake_wi6_1.log"),
                "FAKE_ATTEMPT_DIR": str(HOME / "att_1")})
rec = json.loads((r / "nodes" / "a.json").read_text())
check("(1) the capped lane was re-driven and finished on the brief",
      rec.get("status") == "done" and (rec.get("output") or {}).get("result") == "resumed-from-brief",
      json.dumps(rec)[:240])
check("(1) exactly two spawns (cap death + bounded re-drive)",
      len((BUILD / "fake_wi6_1.log").read_text().splitlines()) == 2,
      (BUILD / "fake_wi6_1.log").read_text())
p0 = (r / "logs" / "a.a0.prompt.md").read_text(encoding="utf-8")
p1 = (r / "logs" / "a.a1.prompt.md").read_text(encoding="utf-8")
check("(1) the FIRST spawn's prompt carries no brief block (nothing existed to bake)",
      HDR not in p0)
check("(1) the re-drive's prompt carries the predecessor brief",
      HDR in p1 and "RESUME-BRIEF-BODY" in p1, p1[:200])
evs = brief_evs(r)
check("(1) resume_brief.baked is an event fact naming the node",
      len(evs) == 1 and evs[0].get("node") == "a", json.dumps(evs)[:300])

# ---- (2) no brief: byte-identical behaviour, no bake, no event ----
r = mk("wi6-nobrief", [NODE])
wf("wi6-nobrief", {"FAKE_MODE": "cap_then_brief", "FAKE_NO_BRIEF": "1",
                   "FAKE_LOG": str(BUILD / "fake_wi6_2.log"),
                   "FAKE_ATTEMPT_DIR": str(HOME / "att_2")})
rec = json.loads((r / "nodes" / "a.json").read_text())
check("(2) the re-drive still happens WITHOUT any brief",
      rec.get("status") == "done" and (rec.get("output") or {}).get("result") == "respawn-without-brief",
      json.dumps(rec)[:240])
check("(2) NO resume_brief.baked event", brief_evs(r) == [], json.dumps(brief_evs(r))[:200])
p1 = (r / "logs" / "a.a1.prompt.md").read_text(encoding="utf-8")
check("(2) the re-drive's prompt carries no brief block", HDR not in p1 and "RESUME-BRIEF-BODY" not in p1)

# ---- (3) the bake is size-capped ----
r = mk("wi6-clip", [NODE])
wf("wi6-clip", {"FAKE_MODE": "cap_then_brief", "FAKE_BRIEF_PAD": "10000",
                "FAKE_LOG": str(BUILD / "fake_wi6_3.log"),
                "FAKE_ATTEMPT_DIR": str(HOME / "att_3")})
p1 = (r / "logs" / "a.a1.prompt.md").read_text(encoding="utf-8")
check("(3) the oversized brief is clipped in the baked prompt",
      "X" * 3000 in p1 and "X" * 4000 not in p1)
evs = brief_evs(r)
check("(3) the event reports the full size and the clipped bake",
      len(evs) == 1 and evs[0].get("bytes", 0) > 10000 and 0 < evs[0].get("baked_bytes", 0) <= 4000,
      json.dumps(evs)[:300])

print(("PASS" if fails == 0 else "FAIL") + f" test_resume_brief_wi6asn ({fails} failing checks)")
sys.exit(0 if fails == 0 else 1)
