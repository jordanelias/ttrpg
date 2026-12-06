import sys
from collections import Counter
from engine.season.tests.test_u7_remit import _world,_fold,_issue,DUKE,PARTY,SEAT
from engine.season.tests.test_in53_vacancy_need import _formed
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.data.matrix import WriteClass
from engine.season.harness import probes as P
from engine.season.queries import world_q
# find world seeds giving each band
for seed in range(12):
    w,d=_world(); w.world_seed=seed
    w.persons[DUKE].attributes={**(w.persons[DUKE].attributes or {}),"attr.social.charisma":5}
    out=_fold(w,d,_issue(f"x{seed}"))
    band=out[0].degree
    d.witness(mint_token(w,WriteClass.INTERIOR),list(out))
    rec=[w.records[c.subject] for c in out[0].changes if c.subject in w.records][0]
    # what is the addressee offered next?
    q=None
    try:
        qs=world_q.questions_for(w,w.persons[PARTY]) if hasattr(world_q,'questions_for') else None
    except Exception as e: qs=repr(e)
    print(seed,band,[e.kind for e in out],'| writ force',rec.subject_matter.get('force'),'| party holds writ edge:',[ (t.kind,t.object) for t in w.persons[PARTY].tenures if t.object==rec.id])
    if seed==3: break
