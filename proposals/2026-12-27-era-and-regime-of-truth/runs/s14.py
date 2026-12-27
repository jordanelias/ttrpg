"""Retest the two army steps, running the day the army comes up (the first test never did). Choice of act is forced; nothing else is fed."""
from collections import Counter
from probe import *
from engine.season.loop.sides import sides_of
def one(actor, via, k, tag):
    sc = Scene(); w = sc.w
    r = sc.do(actor, "march", "terr_T1", via=via, _id=f"arr{k}_{tag}")
    p = w.persons[actor]; u = p.under_way
    if u is None:
        return ("no march under way", tuple(e[0] for e in r.get("events", [])))
    w.tick, sc.d.day = u.until
    depth = w.fixtures.get("contest_max_depth")
    out = sc.d.encounter(mint_token(w, WriteClass.ACTS), [], depth)
    return (f"came up season {u.until[0]} day {u.until[1]}", tuple(e.kind for e in out if e.kind != "claim.deposited")[:4])
for tag, actor, via in (("S14", B, "off_duchess_hafenmark"), ("S16", EHREN, "off_grand_master")):
    c = Counter(one(actor, via, k, tag) for k in range(10))
    print(tag, dict(c))
