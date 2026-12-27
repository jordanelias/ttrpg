from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
def run(empty):
    w=build_realm(0)
    if empty:
        for r in w.rungs.values():
            if r.stores:
                for k in list(r.stores): r.stores[k]=0
    d=SeasonDriver(w)
    d.season(lambda *a,**k:[], question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    ev=[e for e in w.log if e.kind=='hunger.began']
    causes=Counter(o.value for e in ev for o in e.observed if o.predicate=='hunger_cause')
    coh=[p for i,p in w.persons.items() if i.startswith('cohort_')]
    led=Counter(str(c.predicate).split(':')[0] for p in coh for c in p.ledger)
    hc=sum(1 for p in w.persons.values() for c in p.ledger if c.predicate=='hunger_cause')
    short=len(w._subsistence_shortfall)
    ag=sum(bool(Q.aggrieved_at(w,p)) for p in coh)
    pt=Counter()
    for p in coh:
        if p.id in w._subsistence_shortfall:
            pt['short']+=1; pt['may_complain_of_town']+= Q.short_here(w,p) is not None
    print('empty' if empty else 'control','hunger.began',len(ev),dict(causes),'hunger_cause claims held',hc,'short persons',short,'aggrieved cohorts',ag,dict(pt))
    print('   cohort claim kinds',led.most_common(8))
run(False); run(True)
