import sys
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.boot.chooser import chooser
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
seed=int(sys.argv[1])
w=build_realm(seed,None); d=SeasonDriver(w)
king=holder(w,'off_king'); heir=holder(w,'off_heir')
w.step=Step.RESOLVE; w.frozen=False
out=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id='a1_rel',actor=king,verb='release',payload={'subject':'off_king'})],contest_max_depth=w.fixtures.get('contest_max_depth'))
w.log.extend(out); d.witness(mint_token(w,WriteClass.INTERIOR),list(out))
rec=[]
def watch(p,q,ranked,terms,sampled):
    if p.id==heir:
        vs=[(c.verb, c.subject) for c in ranked]
        rec.append((w.tick,q.source,q.about,[i for i,(v,s) in enumerate(vs) if v=='succeed'],len(vs),vs[:4]))
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
print('heir',heir,'deliberations with question',len(rec))
for r in rec: print(r)
print('heir acts',[(a.verb,a.payload.get('subject') if isinstance(a.payload,dict) else None) for a in d.resolved if a.actor==heir])
print('succeed attempts', [(a.actor,a.verb) for a in w.acts if a.verb=='succeed'])
