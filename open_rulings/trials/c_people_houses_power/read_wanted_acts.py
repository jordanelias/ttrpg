"""Question 6. Share of acts aimed at the thing a person wants. <world> <tag,tag,...>"""
from common import *
s=int(sys.argv[1]); tags=sys.argv[2].split(',')
def acts(w): return Counter((a.actor,a.verb,subject_of(a)) for a,m,r in attempts(w,1) if not w.persons.get(a.actor,None) or not w.persons[a.actor].is_cohort)
b=load(s,1); B=acts(b)
import want_targets; WM=want_targets.build(b)
def aim(w,A):
    # acts by people with a readable want, on the thing it names
    n=t=0; vs=Counter()
    for (p,v,x),k in A.items():
        if p in WM:
            t+=k
            if any(x in ref(b) for ref,_ in WM[p]): n+=k; vs[v]+=k
    return n,t,vs.most_common(8)
print('seed',s,'base',sum(B.values()),'on the thing wanted',aim(b,B))
for t in tags:
    try: w=load(s,1,t)
    except FileNotFoundError: continue
    A=acts(w); same=sum((A&B).values()); print('  ',t,sum(A.values()),'share of acts that differ',round(1-2*same/(sum(A.values())+sum(B.values())),3),'on the thing wanted',aim(w,A))
