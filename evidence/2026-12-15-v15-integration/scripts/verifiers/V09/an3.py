import json, random, math
from collections import Counter
D=json.load(open("/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V09/watch_s0_1.json")); rows=D["rows"]
def collapse(r, keep):
    cs=[c for c in r["c"] if c[0]!="oblige"]
    ob=sorted([c for c in r["c"] if c[0]=="oblige"], key=lambda c:-c[2])[:keep]
    return cs+ob
def sim(sel, tau, reps=80, seed=3):
    rnd=random.Random(seed); cnt=Counter(); tot=0; top=0
    for r in rows:
        cs=sel(r)
        if not cs: continue
        best=max(c[2] for c in cs)
        for _ in range(reps):
            b=max(cs,key=lambda c:c[2]/tau - math.log(-math.log(rnd.random() or 1e-300)))
            cnt[b[0]]+=1; tot+=1; top+= abs(b[2]-best)<1e-9
    return cnt,tot,top/tot
base,tb,_=sim(lambda r:r["c"],0.1)
for label,sel in (("as is",lambda r:r["c"]),("oblige one copy per slate (best seat)",lambda r:collapse(r,1)),("oblige 3 copies",lambda r:collapse(r,3)),("no oblige",lambda r:collapse(r,0))):
    c,t,ts=sim(sel,0.1)
    d={k:(c[k]/t-base[k]/tb)*100 for k in set(c)|set(base)}
    gain=sorted(d.items(),key=lambda kv:-kv[1])[:4]
    print(f"{label:38s} oblige {100*c['oblige']/t:5.1f}% distinct {len(c)} P(top) {ts:.2f}; biggest gainers (pts): {[(k,round(v,1)) for k,v in gain]}")
