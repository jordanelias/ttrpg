"""probe_late.py -- verb totals over all long runs, and the season the rare ones first appear. PYTHONHASHSEED=0 python harness/probe_late.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R, analyze as A

rs = A.runs(A.LONG)
T = A.Tally(rs)
for v in ("recruit", "form_unit", "assign_troops", "order_unit", "disband_unit", "discharge_troops", "arrest", "seize", "pardon", "surrender", "capture", "warrant", "determine", "declare", "requisition", "comply", "forgive", "petition"):
    where = []
    for n, ds in rs.items():
        for d in ds[1:]:
            if any(a["verb"] == v and not (a.get("day") == 0 and not a.get("form")) for a in d["acts"].values()):
                where.append(f"{n} s{d['season']}")
    print(v, "offered", T.offered.get(v, 0), dict(T.verb.get(v, {})), "first tried:", where[:3])
ek = collections.Counter(e["kind"] for ds in rs.values() for d in ds[1:] for e in d["events"])
print({k: ek[k] for k in ("requisition.unlicensed", "requisition.taken", "petition.filed", "docket.formed", "matter.determined", "matter.carried", "war.declared", "war.ended", "army.recruited", "succession.claimed", "compliance.given", "compliance.failed", "dispensation.ignored", "compliance.withheld", "compliance.deferred", "field.won", "field.lost", "field.unopposed", "person.died")})
