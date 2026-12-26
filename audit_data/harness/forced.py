"""forced.py -- hand-built runs for the verbs that did not fire in the long runs. Everyone takes ONLY the listed verbs,
whenever their sheet holds one (at most one row a verb), and otherwise does nothing; optionally the King and the Duke of
Varfell are killed in season 1 so a seat is vacant.
Command (from scratchpad/sim): PYTHONHASHSEED=0 python harness/forced.py NAME SEASONS "verb,verb,..." [kill]"""
import os, sys, collections, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import simlib as S, quick, stresses, render as R

name, seasons, verbs = sys.argv[1], int(sys.argv[2]), tuple(sys.argv[3].split(","))
out = os.path.join(HERE, "..", "runs", name)
os.makedirs(out, exist_ok=True)
seen, taken = {}, {}
run = quick.quiet_run(0)
pick = quick.prefer(*verbs, n=6, taken=taken, seen=seen)
from engine.season.boot.chooser import seat_space
for pid in run.w.persons:
    run.overrides[pid] = seat_space(run.w, pick, run.verbs)
note = "everyone takes only: " + ", ".join(verbs)
if "kill" in sys.argv[4:]:
    stresses.kill_in_matter(run, [stresses.holder(run, "off_king"), stresses.holder(run, "off_duke_varfell")], 1)
    note += "; the King and the Duke of Varfell are killed in season 1"
S.save({"seed": 0, "scenario": name, "build_s": run.build_s, "state": run.snapshot(), "names": run.names.names, "setup_note": note}, f"{out}/s00.pkl")
ds = []
for k in range(1, seasons + 1):
    dg = run.season()
    S.save(dg, f"{out}/s{k:02d}.pkl")
    ds.append(dg)
    print(f"season {k}: {dg['seconds']:.0f}s acts={len(dg['acts'])}", flush=True)
oc = R.outcomes(ds)
N = S.Namer(); N.names.update(ds[-1]["names"]); r = R.R(ds[-1])
print(note)
for v in verbs:
    mine = [(a, k, o, es) for a, k, o, es in oc.values() if a["verb"] == v]
    c = collections.Counter(o for *_x, o, es in mine)
    print(f"{v}: rows seen on sheets {seen.get(v, 0)}, taken {taken.get(v, 0)}, acts {len(mine)}, outcomes {dict(c)}")
    ek = collections.Counter(e["kind"] for *_x, es in mine for e in es)
    if ek:
        print("    events:", dict(ek))
    for a, k, o, es in mine[:3]:
        for e in es[:2]:
            print("    ", r.line(e, {aid: x[0] for aid, x in oc.items()}, why=False)[:420])
print("DONE")
