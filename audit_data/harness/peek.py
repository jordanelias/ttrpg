"""peek.py -- example event lines of given kinds from the long runs. PYTHONHASHSEED=0 python harness/peek.py N kind kind ..."""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R, analyze as A
n, kinds = int(sys.argv[1]), sys.argv[2:]
got = collections.Counter()
for run, ds in A.runs(A.LONG).items():
    names = {}
    acts = {}
    for d in ds[1:]:
        names.update(d["names"]); acts.update(d["acts"])
    r = R.R(ds[-1], names)
    for dg in ds[1:]:
        for e in dg["events"]:
            if e["kind"] in kinds and got[e["kind"]] < n:
                got[e["kind"]] += 1
                print(f"[{run} s{dg['season']}]", r.line(e, acts)[:520])
