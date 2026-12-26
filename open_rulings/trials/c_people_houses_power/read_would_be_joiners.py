"""Question 2. Would-be joiners after two seasons, judged by the rule as decided. <world>"""
from common import *
from engine.season.state.gate import may_admit, seat_faction
s=int(sys.argv[1]); w=load(s,2); A=attempts(w,2)
seen=set((a.actor,subject_of(a)) for a,m,r in A if a.verb=='commit' and r and subject_of(a) in Q.FACTION_BY_PROP and a.actor in w.persons)
c=Counter(); ok=[]
for p,f in seen:
    seated=any(seat_faction(w,t.object) not in (None,f) for t in w.seat_holds(p))
    adm=[x for x in w.persons if may_admit(w,x,f)]; led=set(PQ.known_persons(w.persons[p].ledger,p))
    r=[PQ.regard(w.persons[x],p,w.fixtures) for x in adm if x in led]
    c['all']+=1; c['holds a post elsewhere']+=seated
    if not seated:
        c['free to ask']+=1; c['free and knows one who may admit']+=bool(r)
        if r and max(r)>=0: c['would be let in']+=1; ok.append((nm(w,p),Q.FACTION_BY_PROP[f],round(max(r),2)))
print(s,dict(c),ok, '| people let in',len({x[0] for x in ok}))
