import sys
repo, tag = sys.argv[1:3]; sys.path.insert(0, repo)
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import world_q as Q
from engine.season.queries.person_q import containing_rung_of
SeasonDriver._questions_at_barrier=lambda self:{p.id:[] for p in self.w.persons.values()}
for sd in (0,1,2):
    w=build_realm(sd)
    for r in w.rungs.values():
        if r.kind in ("settlement","province","territory","community","hearth") and r.stores: r.stores["grain"]=0
    d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs())
    f=lambda p,v,s,b:[]
    f.answer=ch.answer
    out=[]
    for n in (1,2,3):
        if n>1:
            for r in w.rungs.values():
                if r.kind in ("settlement","province","territory","community","hearth") and r.stores: r.stores["grain"]=0
        d.season(f,question=None,contest_max_depth=w.fixtures.get("contest_max_depth")); w.discard_caches() if hasattr(w,"discard_caches") else None
        cr=[p for p in w.persons.values() if p.is_cohort]; H=[p for p in cr if p.id in w._subsistence_shortfall]; F=[p for p in cr if p.id not in w._subsistence_shortfall]
        out.append(dict(season=n,hungry=len(H),may_petition=sum(containing_rung_of(p) in Q.complaints_held(w,p) for p in H),may_riot=sum(Q.riot_place(w,p) is not None for p in H),fed_short=sum(Q.short_here(w,p) is not None for p in F)))
    print(tag,"world",sd,out,flush=True)
