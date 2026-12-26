import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter,defaultdict
from engine.season.queries import world_q as q
from engine.season.queries import faction_q as fq
for s in (0,1,2):
    w=pickle.load(open(f'w_s{s}_t0.pkl','rb'))
    named=[p for p in w.persons.values() if not p.is_cohort]; co=[p for p in w.persons.values() if p.is_cohort]
    print('seed',s,'named',len(named),'cohorts',len(co),'weights',Counter(p.weight for p in co).most_common(8),'commit cohorts',sum(any(t.kind=='commit' and t.live for t in p.tenures) for p in co))
    sett=[r for r in w.rungs.values() if r.kind=='settlement']
    print(' settlements',len(sett),'held',sum(q.holder_faction_of(w,r.id) is not None for r in sett))
    g=Counter(si.kind for si in w.sites.values()); print(' sites',dict(g))
    nod=0;cw=Counter()
    for r in sett:
        f=q.holder_faction_of(w,r.id)
        if f is None: continue
        m=q.mustered(w,r.id,f)
        sub=q._subtree(w,r.id)
        crowd=sum(p.weight for p in co if any(t.kind=='contain' and t.live and t.object in sub for t in p.tenures))
        gar=[si for si in w.sites.values() if si.kind=='garrison' and getattr(si,'rung',None) in sub]
        cw[(len(m)>0,crowd,round(q.fortification_of(w,r.id),2))]+=1
    print(' (defended by named?, crowd weight, walls):',dict(cw))
    for rid,rec in w.records.items():
        if rec.kind=='army':
            sm=rec.subject_matter; print('  army',rid,sm.get('faction'),'units',[(u['name'],u.get('type'),sum(n for _,n in u['assigned'])) for u in sm['units']],{k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in sm.items() if k!='units'})
