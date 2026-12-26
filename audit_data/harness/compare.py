"""compare.py -- a stress run beside the control (seed0), season by season. PYTHONHASHSEED=0 python harness/compare.py RUN [CONTROL]"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R


def rows(ds, upto):
    out = []
    for dg in ds[1:upto + 1]:
        ek = collections.Counter(e["kind"] for e in dg["events"])
        st = dg["state"]
        bands = collections.Counter(v[0] for v in st["hunger"].values())
        empty = sum(1 for h in st["offices"].values() if h is None)
        nof = sum(1 for k, v in st["land"].items() if v["kind"] in ("territory", "settlement") and not v["faction"])
        acts = [a for a in dg["acts"].values() if not (a.get("day") == 0 and not a.get("form")) and not a.get("earlier")]
        grain = sum(v["stores"].get("grain", 0) for v in st["land"].values())
        out.append(f"| {dg['season']} | {len(acts)} | {ek['person.died']} | {len(st['persons'])} | {ek['war.declared']}/{sum(1 for w in st['wars'] if w[3])} | "
                   f"{ek['field.won'] + ek['field.lost'] + ek['field.drawn']}/{ek['field.unopposed']} | {ek['march.declared']} | {empty} | {nof} | {bands['starving']}/{bands['hungry']}/{bands['fed']}/{bands['empty']} | {grain} | "
                   f"{ek['requisition.unlicensed']}/{ek['requisition.taken']} |")
    return out


def table(name, upto=None):
    ds = R.digests(os.path.join(HERE, "..", "runs", name))
    upto = upto or len(ds) - 1
    return ["| season | acts | deaths | persons | wars declared/live | fields/unopposed | marches | offices empty | towns+provinces with no faction | towns starving/hungry/fed/empty | grain on public rungs | levy refused/taken |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows(ds, min(upto, len(ds) - 1))


def diff_holdings(name, control, season):
    a, b = (R.digests(os.path.join(HERE, "..", "runs", n)) for n in (name, control))
    season = min(season, len(a) - 1, len(b) - 1)
    r = R.R(a[season], {**b[season]["names"], **a[season]["names"]})
    out = []
    for o, h in a[season]["state"]["offices"].items():
        h2 = b[season]["state"]["offices"].get(o)
        if h != h2:
            out.append(f"{r.n(o)}: {r.n(h)} (control: {r.n(h2)})")
    return season, out


if __name__ == "__main__":
    name, control = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "seed0"
    print(name); print("\n".join(table(name)))
    n = len(R.digests(os.path.join(HERE, "..", "runs", name))) - 1
    print(control, "(control)"); print("\n".join(table(control, n)))
    s, d = diff_holdings(name, control, n)
    print(f"offices differing at season {s}: {len(d)}"); print("\n".join(d[:30]))
