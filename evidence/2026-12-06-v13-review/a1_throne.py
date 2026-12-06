import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.boot.chooser import chooser
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
seed=int(sys.argv[1]); seat=sys.argv[2]; n=int(sys.argv[3])
w=build_realm(seed,None); d=SeasonDriver(w)
before=holder(w,seat)
w.step=Step.RESOLVE; w.frozen=False
out=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id='a1_rel',actor=before,verb='release',payload={'subject':seat})],contest_max_depth=w.fixtures.get('contest_max_depth'))
w.log.extend(out); d.witness(mint_token(w,WriteClass.INTERIOR),list(out))
print('release ->',[e.kind for e in out],'holder now',holder(w,seat))
ch=chooser(w,verbs=resolvable_verbs()); n0=len(w.log)
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    ev=[e for e in w.log[n0:] if e.kind.startswith(('succession','tenure','appointment','office','confer','revoc'))]
    print('season',s,'holder of',seat,'=',holder(w,seat),Counter(e.kind for e in ev))
print('turnover acts',[(a.actor,a.verb,a.payload) for a in d.resolved if a.verb in ('succeed','confer','establish','revoke')])
