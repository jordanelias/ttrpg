import sys; sys.path.insert(0,os.environ['TREE'])
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.data.fixtures import SITE_YIELD, SUBSISTENCE_WEIGHTS
from engine.season.data.rosters import roster_map
import statistics as st
print('spoil', roster_map('store_spoil','rates') if True else '')
for seed in (0,1,2,3,4,5):
    w=build_realm(seed)
    sites=[s for s in w.sites.values() if SITE_YIELD.get(s.kind)]
    terr={s.id:Q.enclosing_territory(w,s.rung) for s in sites}
    n=200; tot=[];bands=Counter()
    hands=dict(Q.labour_ratios(w))
    for t in range(n):
        f={r:Q.season_factor_of(w,r,t) for r in set(terr.values())}
        for r in f: bands[Q.season_band_of(w,r,t)]+=1
        tot.append(sum(40*f[terr[s.id]] for s in sites if s.kind in('field','harbour')))
    c=sum(bands.values())
    need=sum(p.weight for p in w.persons.values() if p.is_cohort)*10
    yr=[sum(tot[i:i+4]) for i in range(0,n,4)]
    print(seed,'need grain/season',need,'mean harvest',round(st.mean(tot)),'min year share',round(min(yr)/(4*need),2),'worst 2yr',round(min(a+b for a,b in zip(yr,yr[1:]))/(8*need),2),'years short',sum(y<4*need for y in yr),'of',len(yr),{k:round(v/c,2) for k,v in bands.items()}, 'season terms', [round(Q.season_term(w,'yield',t),2) for t in range(4)],[round(Q.season_term(w,'hardship',t),2) for t in range(4)])
