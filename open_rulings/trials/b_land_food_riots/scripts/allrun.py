"""Everyone acts on current main (TREE = repo). Dumps acts and events of interest each season."""
import sys, json, time, os
sys.path.insert(0,os.environ['TREE'])
from collections import Counter
seed=int(sys.argv[1]); N=int(sys.argv[2])
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
from engine.season.queries.person_q import containing_rung_of
w=build_realm(seed); d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
out=open(os.environ.get('OUT','.')+f'/runs/A_s{seed}.jsonl','w')
W=lambda **k: (out.write(json.dumps(k,default=str)+'\n'), out.flush())
seen=0; seena=0
coh=lambda p: p in w.persons and w.persons[p].is_cohort
for n in range(1,N+1):
    t=time.time(); short=None
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    draw=Q.subsistence_draw(w); towns=[r.id for r in w.rungs.values() if r.kind=='settlement']
    W(t='season',n=n,sec=round(time.time()-t),heads=sum(p.weight for p in w.persons.values() if p.is_cohort),named=sum(not p.is_cohort for p in w.persons.values()),towns=len(towns),
      starving=[r for r in towns if Q.hunger(w,r,draw)[0]=='starving'], causes={r:Q.hunger_cause(w,r,draw) for r in towns if Q.hunger(w,r,draw)[0]=='starving'})
    new=w.log[seen:]; seen=len(w.log); na=w.acts[seena:] if isinstance(w.acts,list) else list(w.acts)[seena:]; seena+=len(na)
    acts={a.id:a for a in w.acts}
    W(t='verbs',n=n,v=Counter(a.verb for a in na),crowd=Counter(a.verb for a in na if coh(a.actor)))
    for e in new:
        if e.kind.startswith(('riot','petition','matter','transfer','requisition','site.','rung.','restore','person.died','migrate','person.migr','order.','field.','war.')) :
            a=next((acts[x] for x in e.causes if x in acts),None)
            W(t='ev',n=n,k=e.kind,deg=str(e.degree),day=e.day,actor=a and a.actor,crowd=bool(a and coh(a.actor)),short=bool(a and a.actor in w._subsistence_shortfall),pay={k:v for k,v in (a.payload or {}).items() if isinstance(v,(str,int))} if a and isinstance(a.payload,dict) else None,
              ch=[(c.subject,c.field) for c in e.changes][:4], sk=[w.sites[c.subject].kind for c in e.changes if c.subject in w.sites][:2])
