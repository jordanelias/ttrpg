import sys
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
from engine.season.queries import world_q
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
w=build_realm(0,None); d=SeasonDriver(w)
king=holder(w,'off_king'); heir=holder(w,'off_heir'); print('king',king,'heir',heir)
w.step=Step.RESOLVE; w.frozen=False
out=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id='a1_rel',actor=king,verb='release',payload={'subject':'off_king'})],contest_max_depth=w.fixtures.get('contest_max_depth'))
print([e.kind for e in out])
# does the heir know the throne is empty? (he only learns via witness) -> run witness for the event
w.log.extend(out)
d.witness(mint_token(w,WriteClass.INTERIOR),list(out))
p=w.persons[heir]
qs=world_q.questions_for(w,p)
print('n questions',len(qs))
found=False
for q in qs:
    cs=opening_set(p,assemble(p,q,12),q,w.fixtures)
    vs=[c.verb for c in cs]
    if 'succeed' in vs or 'off_king' in q.referents_for('Office'):
        print('Q',q.source,q.about,'office refs',q.referents_for('Office'),'verbs',sorted(set(vs))[:15]); found=True
print('found',found)
print('heir knows throne vacant?', any(c.subject=='off_king' for c in p.ledger))
