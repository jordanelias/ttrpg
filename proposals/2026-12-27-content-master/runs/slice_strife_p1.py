import sys,collections
sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries import world_q as Q
w=BASE
print('troubles at build',[(t.kind,t.place) for t in Q.troubles(w)])
sites={s.rung for s in w.sites.values()}
coh=[p for p in w.persons.values() if p.is_cohort and home_of(w).get(p.id) in sites]
print('cohorts in site towns',len(coh), coh[0].id, home_of(w)[coh[0].id])
for deg_try in range(12):
    s=Scene(); c=coh[deg_try%len(coh)]; town=home_of(s.w)[c.id]
    n0={p.id:len(p.ledger) for p in s.w.persons.values()}
    r=s.do(c.id,"riot",town,_id=f"riot_{deg_try}")
    from engine.season.loop import witness as WT
    if r.get("events"): WT.witness(s.d, mint_token(s.w, WriteClass.INTERIOR), s.last)
    kinds=r.get('events')
    if not r['ok'] : print(r); continue
    got=collections.Counter(); ex=None; who=[]
    for p in s.w.persons.values():
        new=p.ledger[n0[p.id]:]
        for cl in new:
            got[(cl.predicate, str(cl.value)[:30], cl.subject[:12])]+=1
        if new: who.append(p.id)
    print(town,c.id,kinds,'| people told:',len(who),'| claims',got.most_common(5))
    print('   troubles after',[(t.kind,t.place) for t in Q.troubles(s.w)])
    if deg_try>=5: break
