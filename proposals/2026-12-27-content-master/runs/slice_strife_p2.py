import sys,collections
sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries import world_q as Q
from engine.season.loop import witness as WT
w=BASE
print('records by kind', collections.Counter(getattr(r,'kind',None) for r in w.records.values()))
print('majority', w.fixtures.get('majority_age') if 'majority_age' in str(type(w.fixtures)) else None, 'strife_reach', w.fixtures.get('strife_reach'))
coh=[p for p in w.persons.values() if p.is_cohort and home_of(w).get(p.id) in {s.rung for s in w.sites.values()}]
done=0
for i in range(120):
    c=coh[i%len(coh)]; s=Scene(); town=home_of(s.w)[c.id]
    n0={p.id:len(p.ledger) for p in s.w.persons.values()}
    r=s.do(c.id,'riot',town,_id=f'rx{i}')
    ev=[e[0] for e in r.get('events',[])]
    if 'riot.made' not in ev: continue
    WT.witness(s.d, mint_token(s.w, WriteClass.INTERIOR), s.last)
    told=[p.id for p in s.w.persons.values() if any(cl.predicate=='riot.made' for cl in p.ledger[n0[p.id]:])]
    lords=[p for p in s.w.persons if any(s.w.offices[t.object].rung and town in {s.w.offices[t.object].rung,*Q.descendants(s.w,s.w.offices[t.object].rung)} and s.w.offices[t.object].rung.startswith(("set_","terr_")) for t in s.w.seat_holds(p))]
    print(i,town,'riot.made told',len(told),'named',sum(1 for x in told if not s.w.persons[x].is_cohort),'holders over town',lords,'told among them',[x for x in lords if x in told])
    print(' troubles',[t.kind for t in Q.troubles(s.w)], 'site changes', r.get('changes')[:2])
    qs=collections.Counter()
    for p in told:
        for q in Q.questions_for(s.w,s.w.persons[p]):
            if 'riot' in repr(q) : qs[(p,getattr(q,'kind',None))]+=1
    print(' questions naming the riot',sum(qs.values()), list(qs)[:5])
    done+=1
    if done>=2: break
