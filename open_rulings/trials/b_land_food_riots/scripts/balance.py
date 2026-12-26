"""Realm-level sum: harvest drawn by the game's own season draw, every field sound but harbours at 0.95, full hands x 0.975, need fixed by heads. How often does the common store fail?"""
import sys; sys.path.insert(0,os.environ['TREE'])
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.data.fixtures import SITE_YIELD
import math,os
ARMS=os.environ.get('ARMS')=='1'
N=120; seeds=range(6)
H={}
for sd in seeds:
    w=build_realm(sd)
    lab=dict(Q.labour_ratios(w)) if ARMS else {}; sites=[(s.kind,Q.enclosing_territory(w,s.rung),lab.get(s.rung,1)) for s in w.sites.values() if SITE_YIELD.get(s.kind,{}).get('grain')]
    terr=sorted({t for _,t,_l in sites},key=str)
    H[sd]=[sum((0.95 if k=='harbour' else 1.0)*40*f[t]*l for k,t,l in sites) for f in ({r:Q.season_factor_of(w,r,n) for r in terr} for n in range(N))]
print('yield | mean harvest over need | seasons short of grain % | worlds with any | longest short run | mean store (seasons of food)')
for heads in (110,):
  for y in (1.0,1.1,1.2,1.25,1.3,1.35,1.4,1.5):
    short=0;anyw=0;longest=0;st=[]
    for sd in seeds:
        S=2400; run=0; hit=False
        for n in range(N):
            need=heads*10
            take=min(S,need); 
            if take<need: short+=1; hit=True; run+=1; longest=max(longest,run)
            else: run=0
            S-=take; S-=math.ceil(S*.05); S+=H[sd][n]*y; st.append(S/need)
        anyw+=hit
    m=sum(sum(h) for h in H.values())/(6*N)*y/(heads*10)
    print(heads,y,round(m,2),round(100*short/(6*N),1),anyw,longest,round(sum(st)/len(st),1))
