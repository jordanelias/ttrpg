"""Does the change make people more or less like themselves? Distance between two people's mix of acts, and how alike one person is between arms."""
import sys; sys.path.insert(0,__import__("os").environ.get("VTREE","."))
import pickle,math,itertools,statistics as st
from collections import Counter,defaultdict
def load(n): return pickle.load(open(f"out/nest/{n}_1.pkl","rb"))
def mix(d):
    named={x["p"] for x in d["rows"]}; m=defaultdict(Counter)
    for a,v,f in d["acts"]:
        if a in named: m[a][v]+=1
    return {a:{k:c/sum(m[a].values()) for k,c in m[a].items()} for a in m}
def js(a,b):
    ks=set(a)|set(b); s=0
    for k in ks:
        p,q=a.get(k,0),b.get(k,0); z=(p+q)/2
        s+=(p*math.log2(p/z) if p else 0)/2+(q*math.log2(q/z) if q else 0)/2
    return math.sqrt(s)
for n in sys.argv[1:]:
    d=load(n); m=mix(d); D=[js(m[a],m[b]) for a,b in itertools.combinations(m,2)]
    dec=Counter(("chance" if (x or "").startswith("draw") else "their own reasons" if x and x not in("sole","") else "other") for a,x in d["decided"]); t=sum(dec.values())
    kinds=st.median(len(v) for v in m.values()); top=st.mean(max(v.values()) for v in m.values())
    print(n,"difference between two people",round(st.mean(D),3),"| kinds a person",kinds,"| largest kind's share",round(top,2),"| decided by",{k:round(c/t,2) for k,c in dec.items()})
