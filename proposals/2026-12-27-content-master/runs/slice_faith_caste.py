import collections
from engine.season.harness import storybar as SB
from engine.season.queries import person_q as P
w,d,b=SB.drive(0,1,"off")
n=0;nz=[];ppl=0
for p in w.persons.values():
    h=P._filed(p.ledger).heritages
    if h: ppl+=1
    for q in h:
        v=P.heritage_regard(p,q,w.fixtures)
        if v: nz.append((p.id,q,round(v,2),h[q][-1]))
print('people who have seen a descent:',ppl,'nonzero caste regards:',len(nz))
print(collections.Counter((x[3],x[2]>0) for x in nz).most_common(8))
past=[c for p in w.persons.values() for c in p.ledger if c.predicate in('einhir_family_taken','standing_stones_broken','einhir_lodge_searched','calamity_blamed_on')]
print('history claims held after a season:',len(past),'holders', len({p.id for p in w.persons.values() for c in p.ledger if c in past}),'any is_deed:',any(P.is_deed(c) for c in past))
acts=[a for a in d.act_of.values() if a.payload and isinstance(a.payload,dict) and a.payload.get('said') and any(k in str(a.payload['said']) for k in('einhir','calamity','standing_stones'))]
print('acts that said a history:',len({a.id for a in acts}), collections.Counter(a.verb for a in {a.id:a for a in acts}.values()))
