"""probe_deaths.py -- who died, season by season, in the long runs. PYTHONHASHSEED=0 python harness/probe_deaths.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R, analyze as A

for name, ds in sorted(A.runs(("seed0", "seed1", "seed2", "seed2b")).items()):
    names = {}
    for d in ds[1:]:
        names.update(d["names"])
    r = R.R(ds[-1], names)
    for d in ds[1:]:
        dead = [r.n(c[0]) for e in d["events"] if e["kind"] == "person.died" for c in e["changes"]]
        if dead:
            st = d["state"]
            print(f"{name} s{d['season']}: {len(dead)} died: {', '.join(dead)}; persons now {len(st['persons'])}; towns empty {sum(1 for v in st['hunger'].values() if v[0]=='empty')}")
