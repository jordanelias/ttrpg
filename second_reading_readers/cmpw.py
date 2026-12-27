import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; sys.path.insert(0,S+"/after"); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle, engine.season.boot.realm
from engine.season.state.world import canonical
a,b=[pickle.load(open(f"{S}/out/obs_after_1_{p}_2.pkl","rb")) for p in("run","surface")]
def items(x):
    if hasattr(x,"items"): return dict(x.items())
    return {getattr(v,"id",i):v for i,v in enumerate(x)}
for n in (*a._STATE_COLLECTIONS,*a._STATE_SEQUENCES):
    x,y=items(getattr(a,n) or {}),items(getattr(b,n) or {}); 
    bad=[k for k in x.keys()|y.keys() if k not in x or k not in y or canonical(x[k])!=canonical(y[k])]
    print(n,len(x),"differ",len(bad))
    for k in sorted(bad,key=str)[:6]:
        u,v=x.get(k),y.get(k)
        fs=[f for f in getattr(u,"__dataclass_fields__",getattr(u,"__slots__",())) if canonical(getattr(u,f,None))!=canonical(getattr(v,f,None))] if u is not None and v is not None else "missing"
        print("   ",k,fs)
        if fs!="missing":
            for f in list(fs)[:3]: print("       plain",str(getattr(u,f))[:350]); print("       rec  ",str(getattr(v,f))[:350])
for s in ("acts",):
    st=getattr(a,s); print(type(st),[x for x in dir(st) if not x.startswith("__")][:30])
for k,(u,v) in enumerate(zip(a.booked,b.booked)):
    for f in u:
        if canonical(u[f])!=canonical(v[f]): print(k,u.get("asker"),f,"plain",repr(u[f])[:300],"| recorded",repr(v[f])[:300])
