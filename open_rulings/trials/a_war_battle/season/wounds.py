import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from collections import Counter,defaultdict
F=[100,500,800]
def band(b): return sum(b<f for f in F)
def up(b,c): return min(c,next((f for f in F if f>b),1000))
for f in sys.argv[1:]:
    w=pickle.load(open(f,'rb')); T=w.tick
    named=[p for p in w.persons.values() if not p.is_cohort]; ids={p.id for p in named}
    cur={p:1000 for p in ids}; new={p:1000 for p in ids}; hurt=defaultdict(set); src=Counter(); end=defaultdict(dict); endn=defaultdict(dict)
    last=0
    def close(t):
        for p in ids:
            end[t][p]=cur[p]
            if p not in hurt[t]: new[p]=up(new[p],1000)
            endn[t][p]=new[p]
    for e in w.log:
        while e.emitted_at>last: close(last); last+=1
        for o in (e.observed or ()):
            pr=getattr(o,'predicate',None); s=getattr(o,'subject',None); v=getattr(o,'value',None)
            if pr=='body' and s in ids and isinstance(v,(int,float)):
                if v<cur[s]:
                    a=next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
                    src[(a.verb if a else e.kind, 'to near death' if v<100 else 'less')]+=1; hurt[last].add(s)
                    new[s]=max(1,int(new[s]*v/max(1,cur[s])))
                cur[s]=v
    close(last)
    print(f,'named',len(ids),'| near death now',sum(p.body<100 for p in named),'badly hurt',sum(100<=p.body<500 for p in named),'hurt',sum(500<=p.body<800 for p in named),'| ceilings',dict(Counter(p.body_ceiling for p in named)))
    print('   wounds by cause',dict(src))
    print('   near death at each season end, today',[sum(v<100 for v in end[t].values()) for t in sorted(end)],' one step a season',[sum(v<100 for v in endn[t].values()) for t in sorted(endn)])
    print('   below sound at each season end, today',[sum(v<800 for v in end[t].values()) for t in sorted(end)],' one step a season',[sum(v<800 for v in endn[t].values()) for t in sorted(endn)])
