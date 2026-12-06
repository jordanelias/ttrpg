from collections import Counter
from engine.season.tests.test_u7_remit import _world,_fold,_issue,DUKE,PARTY,SEAT
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.data.matrix import WriteClass
from engine.season.boot.chooser import chooser
res=Counter()
for seed in range(1,9):
    w,d=_world(); w.world_seed=seed
    w.persons[DUKE].attributes={**(w.persons[DUKE].attributes or {}),"attr.social.charisma":5}
    out=_fold(w,d,_issue(f"x{seed}"))
    if out[0].degree=="Failure": continue
    d.witness(mint_token(w,WriteClass.INTERIOR),list(out))
    ch=chooser(w, verbs=resolvable_verbs())
    n0=len(w.log)
    for s in range(2):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    ev=[e for e in w.log[n0:] if e.kind.startswith(('compliance','dispens','scruple','construal','terms','travel'))]
    acts=Counter((a.actor,a.verb) for a in d.resolved if a.actor==PARTY)
    print(seed,out[0].degree,'events:',Counter(e.kind for e in ev),'PARTY acts:',dict(acts))
