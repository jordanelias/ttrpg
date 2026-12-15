import sys
from engine.season.harness import decision_spread as DS
seed=int(sys.argv[1])
grid=[0.0,0.01,0.02,0.03,0.05,0.1,0.25,0.5,1.0]
d={}
for g in grid:
    w=DS._build(seed,False); w.fixtures=w.fixtures.sweep("choice_temperature",g)
    sp=DS.read_decisions(w)["split"]
    d[g]=(sp["read"]-sp["tie"]-sp["outvoted"], sp["read"]-sp["field_zero"], sp["tie"], sp["outvoted"])
    print(g,d[g])
for s in grid:
    dec,n=d[s][0],d[s][1]
    hot=[g for g in grid if g>s]
    ok = dec*2>n and bool(hot) and all(d[g][0]*2<=d[g][1] for g in hot)
    print("shipped",s,"above half",dec*2>n,"hotter all <= half",all(d[g][0]*2<=d[g][1] for g in hot),"GREEN" if ok else "red")
