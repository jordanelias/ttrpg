import sys
repo, tag = sys.argv[1:3]; sys.path.insert(0, repo)
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Act
from engine.season.tests.test_sc_case_file import _fold,_kinds
K,C,B,V="p_npc_020","p_npc_021","p_npc_050","p_npc_052"
def seat(w,p): return [t.object for t in w.persons[p].tenures if t.kind=="hold" and t.live and t.object in w.offices]
for sd in (0,1,2):
  for op,st,ac,label in ((K,"off_king",B,"King v Baralta"),(C,"off_confessor",B,"Confessor v Baralta"),(C,"off_confessor",V,"Confessor v Vaynard")):
    out=Counter(); info=None; js=None
    for i in range(20):
        w=build_realm(sd); d=SeasonDriver(w)
        k=_kinds(_fold(w,d,Act(id=f"oc{i}",actor=op,verb="open_case",via=st,payload={"subject":ac})))
        dk=Q.docketed(w,ac)
        if info is None: info=(k,dk[0].get("arrangement") if dk else None,Q.court_of(w,ac) if dk else None,[r.subject_matter.get("unheard") for r in w.records.values() if r.kind=="case"])
        if not dk: out["no case on the docket"]+=1; continue
        done=False; tried=[(op,st)]+[(j,s) for j in Q.judging_set(w,Q.court_of(w,ac),ac) if j not in(op,ac) for s in seat(w,j)]
        # first judge who is not refused rules
        for j,s in tried:
            r=_kinds(_fold(w,d,Act(id=f"dt{i}{j}{s}",actor=j,verb="determine",via=s,payload={"subject":ac})))
            if not r or r==["determine.refused"] or any("unauthor" in x or "refused" in x for x in r): continue
            out[r[0]]+=1; done=True
            ends=[t.kind for t in w.tenures if t.subject==ac and t.live and t.kind in("detain","ban","oblige") ]; out["-> "+",".join(ends)]+=1; break
        if not done: out["refused by every judge"]+=1
    print(tag,"world",sd,label,info,dict(out),flush=True)
