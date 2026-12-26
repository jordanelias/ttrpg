"""probe_dead.py -- acts made by a person after the day the log records their death, and what came of them.
PYTHONHASHSEED=0 python harness/probe_dead.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R, analyze as A

for name, ds in sorted(A.runs().items()):
    names, acts = {}, {}
    for d in ds[1:]:
        names.update(d["names"]); acts.update(d["acts"])
    if len(ds) < 2:
        continue
    r = R.R(ds[-1], names)
    n_v = 0
    for d in ds[1:]:
        dd = {c[0]: (e["day"], e["kind"]) for e in d["events"] if e["kind"] == "person.died" for c in e["changes"]}
        violent = [(p, x) for p, x in dd.items() if x[0] > 1]
        for p, (day, _k) in violent:
            n_v += 1
            after = [(i, a) for i, a in d["acts"].items() if a["actor"] == p and a.get("day", 0) > day and not a.get("earlier")]
            if after:
                print(f"{name} s{d['season']}: {r.n(p)} died day {day}; {len(after)} acts recorded after: {collections.Counter(a['verb'] for _i, a in after)}; days {sorted({a['day'] for _i, a in after})[:12]}")
                for i, a in after[:4]:
                    evs = [e for e in d["events"] if e["act"] == i]
                    print("      ", a["day"], r.act(a)[:120], "->", [(e["kind"], e["day"], e["degree"]) for e in evs][:4])
    if n_v:
        print(f"{name}: deaths after day 1 (by violence): {n_v}")
