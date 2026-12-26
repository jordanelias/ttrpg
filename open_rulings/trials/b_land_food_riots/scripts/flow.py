import sys, os; sys.path.insert(0,os.environ['TREE'])
import patches; patches.apply({})
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.data.fixtures import SITE_YIELD
seed=int(sys.argv[1]); N=int(sys.argv[2])
w=build_realm(seed); d=SeasonDriver(w)
SeasonDriver._questions_at_barrier=lambda self:{p.id:[] for p in self.w.persons.values()}
inner=chooser(w,verbs=resolvable_verbs()); ch=lambda p,v,s,b:[]
ch.answer=inner.answer
g=lambda: sum((r.stores or {}).get('grain',0) for r in w.rungs.values())
rows=[]
for n in range(N):
    g0=g(); heads=sum(p.weight for p in w.persons.values() if p.is_cohort)
    lab=dict(Q.labour_ratios(w)); ideal=0; f0=0; withhands=0
    for s in w.sites.values():
        b=(SITE_YIELD.get(s.kind) or {}).get('grain')
        if b:
            f=Q.season_factor_of(w,Q.enclosing_territory(w,s.rung)); ideal+=b; f0+=b*f; withhands+=int(b*f*s.condition/1000*lab.get(s.rung,1))
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    sh=sum(k.get('grain',0) for k in w._subsistence_shortfall.values())
    eaten=heads*10-sh; g1=g(); rows.append((n+1,heads,round(f0),withhands,eaten,g0+withhands-eaten-g1,g1))
print('season heads | harvest by weather alone | with hands and condition | eaten | lost (spoiled etc.) | store')
for r in rows[::3]: print(r)
k=len(rows); print('mean', [round(sum(r[i] for r in rows)/k) for i in range(1,6)])
short=[r for r in rows if r[4]<r[1]*10]
print('SUM seed',seed,'heads',rows[0][1],'->',rows[-1][1],'| short seasons',len(short),'first',short[0][0] if short else None,'| lowest store in seasons of food',round(min(r[6]/(r[1]*10) for r in rows),2),'mean',round(sum(r[6]/(r[1]*10) for r in rows)/len(rows),2))
