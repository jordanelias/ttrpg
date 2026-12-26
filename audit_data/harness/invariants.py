"""invariants.py -- impossible states looked for in every run's season digests. PYTHONHASHSEED=0 python harness/invariants.py"""
import os, sys, collections, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R
import analyze as A


def scan():
    out = []
    for name, ds in sorted(A.runs().items()):
        found = collections.Counter(); ex = collections.defaultdict(list)
        dead = {}
        names = {}
        for dg in ds:
            names.update(dg.get("names", {}))
        N = R.R(ds[-1] if "names" in ds[-1] else ds[0], names)
        for dg in ds[1:]:
            st = dg["state"]
            for key in ("negative_stores", "twice_held", "two_places", "ghost_edges"):
                for x in st[key]:
                    found[key] += 1
                    if len(ex[key]) < 3:
                        ex[key].append(f"s{dg['season']}: {N.N.val(x)}")
            # the dead acting: an act made in a season after the one its doer left the world, or a day after his death in that season
            died_day = {}
            for e in dg["events"]:
                if e["kind"] == "person.died":
                    for c in e["changes"]:
                        died_day.setdefault(c[0], e["day"])
            for aid, a in dg["acts"].items():
                if a.get("earlier") or (a.get("day") == 0 and not a.get("form")):
                    continue
                p = a["actor"]
                if p in dead:
                    found["acted in a later season than their death"] += 1
                    ex["acted in a later season than their death"].append(f"s{dg['season']}: {N.n(p)} {a['verb']}")
                elif p in died_day and a["day"] > died_day[p]:
                    found["acted on a day after their death"] += 1
                    ex["acted on a day after their death"].append(f"s{dg['season']}: {N.n(p)} {a['verb']} day {a['day']}, died day {died_day[p]}")
            for p in st["gone"]:
                dead[p] = dg["season"]
            for o, h in st["offices"].items():
                if h is not None and h not in st["persons"]:
                    found["office held by someone not in the world"] += 1
            for rid, v in st["land"].items():
                if v["own_holder"] and v["own_holder"] not in st["persons"]:
                    found["land held by someone not in the world"] += 1
                    if len(ex["land held by someone not in the world"]) < 3:
                        ex["land held by someone not in the world"].append(f"s{dg['season']}: {N.n(rid)} by {N.n(v['own_holder'])}")
        if len(ds) > 2:
            always = [o for o, h in ds[1]["state"]["offices"].items() if h is None and all(d["state"]["offices"].get(o) is None for d in ds[1:])]
            if always:
                found["offices empty in every season"] = len(always)
                ex["offices empty in every season"] = [", ".join(N.n(o) for o in always)]
        out.append((name, len(ds) - 1, dict(found), {k: v[:3] for k, v in ex.items()}))
    return out


if __name__ == "__main__":
    for name, n, f, ex in scan():
        print(name, n, "seasons:", f or "nothing found")
        for k, v in ex.items():
            print("     ", k, v)
