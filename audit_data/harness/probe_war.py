"""probe_war.py -- WarForced beside seed 0: the war numbers stress.md quotes. PYTHONHASHSEED=0 python harness/probe_war.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R

for name in ("WarForced", "seed0"):
    ds = R.digests(os.path.join(HERE, "..", "runs", name))[:4]
    names, acts = {}, {}
    for d in ds[1:]:
        names.update(d["names"]); acts.update(d["acts"])
    r = R.R(ds[-1], names)
    ek = collections.Counter(e["kind"] for d in ds[1:] for e in d["events"])
    print(name, {k: v for k, v in sorted(ek.items()) if k.split(".")[0] in ("war", "march", "field", "army", "rung", "site", "declare", "seize", "capture", "surrender", "levy", "unit", "commitment", "peace", "person", "raze", "assign", "form_unit")})
    print("  hooks:", ds[-1].get("hook_notes"))
    print("  wars:", [(r.n(a), r.n(b), live) for _p, a, b, live, _w in ds[-1]["state"]["wars"]])
    f = collections.Counter(st[1] for d in ds[1:] for k, st in [(None, None)] if False)
    fac = collections.Counter(v["faction"] for v in ds[-1]["state"]["land"].values())
    print("  land by faction:", {str(k and r.n(k)): v for k, v in fac.items()})
    n = 0
    for d in ds[1:]:
        for e in d["events"]:
            if e["kind"] in ("rung.seized", "field.won", "field.lost", "person.died") and n < 6:
                print("   ", d["season"], r.line(e, acts, why=False)[:240]); n += 1
