import sys; sys.path.insert(0,'@WORK@/main')
import pickle,sys
from collections import Counter
from engine.season.queries import world_q as q
tot=Counter()
for f in sys.argv[1:]:
    w=pickle.load(open(f,'rb')); c=Counter()
    for e in w.log:
        if e.kind in('field.won','field.lost','field.drawn','field.unopposed'):
            obs=[o for o in (e.observed or ())]
            if e.kind=='field.unopposed': c['nobody there']+=1; continue
            ps=[getattr(o,'subject',None) or (o[0] if isinstance(o,tuple) else None) for o in obs]
            names=[s.subject for s in e.changes]
            co=any(x in w.persons and w.persons[x].is_cohort for x in ps+names)
            c['with soldiers' if co else 'people of name only']+=1
    print(f,dict(c)); tot+=c
print(dict(tot))
