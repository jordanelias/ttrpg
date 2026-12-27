import sys; sys.path.insert(0,'.')
from engine.season.harness import storybar as SB
from engine.season.queries import person_q as PQ
w,d,b=SB.drive(1,1,"off")
N=lambda i: w.persons[i].name if isinstance(i,str) and i in w.persons else str(i)[:40]
rank={r.id:r for r in w.records.values() if r.kind=='challenge'}
for r in list(rank.values()):
    sm=r.subject_matter; ch=sm.get('challenger'); to=sm.get('to')
    led={c.id:c for c in w.persons[ch].ledger} if ch in w.persons else {}
    print(N(ch),'->',N(to),sm.get('stakes'),[(led[g].predicate, N(led[g].subject), 'told' if led[g].chain else 'own') for g in sm.get('grounds',()) if g in led][:5])
ties=[t for t in w.tenures if t.kind=='tie']
neg=sum(1 for t in ties if PQ.stance_toward(w.persons[t.subject],t.object)<0); pos=sum(1 for t in ties if PQ.stance_toward(w.persons[t.subject],t.object)>0)
rec=sum(1 for t in ties if any(u.subject==t.object and u.object==t.subject for u in ties))
print('ties',len(ties),'live',sum(t.live for t in ties),'to someone disliked',neg,'liked',pos,'mutual',rec)
from collections import Counter
c=Counter(); n=0
for r in rank.values():
    sm=r.subject_matter; p=w.persons[sm['challenger']]; led={x.id:x for x in p.ledger}
    ks={led[g].predicate for g in sm.get('grounds',()) if g in led}
    n+=1
    for k in ks: c[k]+=1
    done=[g for g in sm.get('grounds',()) if g in led and led[g].subject==p.id]
print('challenges',n,dict(c))
