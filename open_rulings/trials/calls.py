"""How much calls on each named person in a season, against the five meetings they may start. Args: seed"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S, statistics as st, inspect
from collections import defaultdict,Counter
seed=int(sys.argv[1]); r=S.Run(seed); w=r.w; d=r.d
from engine.season.decision.choose import OCCASION_ANSWERS
from engine.season.queries import world_q as Q
orig=d._questions_at_barrier; stop=[]; calls=defaultdict(lambda: defaultdict(set)); rows=[]
def spy(*a,**k):
    qs=orig(*a,**k); lap=len(stop); stop.append(1)
    for pid,ql in qs.items():
        p=w.persons.get(pid)
        if p is None or p.is_cohort: continue
        for q in (ql if isinstance(ql,(list,tuple)) else [ql]):
            for oid,name in (q.occasions or ()):
                if name in OCCASION_ANSWERS: calls[pid][lap].add((name,oid))
    return qs
d._questions_at_barrier=spy
r.season()
hold=Counter(t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices)
tot={p:len(set().union(*v.values())) for p,v in calls.items()}
named=[p.id for p in w.persons.values() if not p.is_cohort]
for lab,ids in (('office',[p for p in named if hold[p]]),('none',[p for p in named if not hold[p]])):
    x=sorted(tot.get(p,0) for p in ids); print(seed,lab,len(ids),'distinct calls in the season: min/median/max',x[0],st.median(x),x[-1],'over five:',sum(v>5 for v in x))
    y=[len(v) for p in ids for v in calls[p].values()]; print('   at one opening: median',st.median(y) if y else 0,'max',max(y or [0]))
c=Counter(n for v in calls.values() for l in v.values() for n,_ in l); print(c.most_common(25))
top=sorted(tot,key=tot.get,reverse=True)[:6]; print([(r.names.n(p),tot[p]) for p in top])
started=Counter(a.actor for a in w.acts if a.day and a.form=='met'); print('meetings used, median named', st.median([started[p] for p in named]))
real={p:{(n,o) for v in d2.values() for n,o in v if n not in ('lead','faction_seat')} for p,d2 in calls.items()}
for lab,ids in (('office',[p for p in named if hold[p]]),('none',[p for p in named if not hold[p]])):
    x=sorted(len(real.get(p,())) for p in ids); print(seed,'WITHOUT leads',lab,'min',x[0],'median',st.median(x),'max',x[-1],'over five',sum(v>5 for v in x),'none at all',sum(v==0 for v in x),'of',len(x))
    y=[sum(n not in ('lead','faction_seat') for n,_ in v) for p in ids for v in calls[p].values()]; print('   at one opening: median',st.median(y),'max',max(y))
top=sorted(real,key=lambda p:-len(real[p]))[:6]; print([(r.names.n(p),len(real[p]),Counter(n for n,_ in real[p]).most_common(6)) for p in top])
