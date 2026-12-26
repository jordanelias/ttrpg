"""probe_stress.py -- DuchyStarved and GrievanceFlood: the numbers stress.md quotes beside the tables. PYTHONHASHSEED=0 python harness/probe_stress.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R

def load(n, k=None):
    ds = R.digests(os.path.join(HERE, "..", "runs", n))
    return ds[: (k or len(ds) - 1) + 1]

def target_acts(ds, tid):
    c = collections.Counter(); ex = []
    for d in ds[1:]:
        for a in d["acts"].values():
            if a.get("day") == 0 and not a.get("form"):
                continue
            s = str(a.get("subject")) + str(a.get("payload", ""))
            if tid in s and a["actor"] != tid:
                c[a["verb"]] += 1
    return c

if __name__ == "__main__":
    ctl = load("seed0", 3)
    g, st = load("GrievanceFlood"), load("DuchyStarved")
    off = ctl[0]["state"]["offices"]
    duke_v = off.get("off_duke_valorsmark")
    r = R.R(ctl[-1], {k: v for d in ctl[1:] for k, v in d["names"].items()})
    print("GrievanceFlood target:", r.n(duke_v))
    for name, ds in (("flood", g), ("control", ctl)):
        print(name, "acts by others about the target:", dict(target_acts(ds, duke_v).most_common()))
        ek = collections.Counter(e["kind"] for d in ds[1:] for e in d["events"])
        print(name, {k: ek[k] for k in ("case.opened", "case.refused", "case.unauthorized", "petition.filed", "plot.laid", "plot.refused", "plot.declined", "challenge.issued", "war.declared", "commitment.ended", "tie.refused", "forgive.failed", "stance.moved", "riot.made")})
    for name, ds in (("starved", st), ("control", ctl)):
        under = None
        ek = collections.Counter(e["kind"] for d in ds[1:] for e in d["events"])
        print(name, {k: ek[k] for k in ("hunger.began", "hunger.ended", "requisition.taken", "requisition.unlicensed", "transfer.made", "record.given", "travel.moved", "migrate.refused", "riot.made", "riot.put_down", "person.died", "petition.filed")})
        print(name, "starving towns by season:", [sum(1 for v in d["state"]["hunger"].values() if v[0] == "starving") for d in ds[1:]])
    rn = R.R(st[-1], {k: v for d in st[1:] for k, v in d["names"].items()})
    for d in st[1:]:
        for e in d["events"]:
            if e["kind"] == "person.died":
                print("   died:", rn.line(e, {}, why=False)[:220])
