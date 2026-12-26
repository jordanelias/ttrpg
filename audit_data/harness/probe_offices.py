"""probe_offices.py -- GreatOfficesVacated: what became of the three seats. PYTHONHASHSEED=0 python harness/probe_offices.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R

ds = R.digests(os.path.join(HERE, "..", "runs", "GreatOfficesVacated"))
names, acts = {}, {}
for d in ds[1:]:
    names.update(d["names"]); acts.update(d["acts"])
r = R.R(ds[-1], names)
for k, d in enumerate(ds):
    o = d["state"]["offices"]
    fac = collections.Counter(v["faction"] for v in d["state"]["land"].values())
    print(f"s{k}: " + "; ".join(f"{r.n(x)}: {r.n(o[x]) if o.get(x) else 'nobody'}" for x in ("off_duke_varfell", "off_confessor", "off_duchess_hafenmark") if x in o),
          "| land by faction:", {(r.n(f) if f else "none"): c for f, c in fac.items()})
for d in ds[1:]:
    for e in d["events"]:
        if e["kind"] in ("person.died", "succession.claimed", "succession.refused", "succession.contested") or (e["kind"] == "war.declared"):
            print("  ", r.line(e, acts, why=False)[:260])
print(collections.Counter(e["kind"] for d in ds[1:] for e in d["events"] if e["kind"].startswith(("succession", "war.", "peace"))))
print("wars", [(r.n(a), r.n(b), live) for _p, a, b, live, _w in ds[-1]["state"]["wars"]])
