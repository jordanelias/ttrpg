import sys; sys.path.insert(0,os.environ['TREE'])
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop import resolve as R
from engine.season.data.matrix import WriteClass
from engine.season.state.carriers import Act, Claim
w=build_realm(0)
# (a) which building a won riot damages
c=Counter()
for r in [r for r in w.rungs.values() if r.kind=='settlement']:
    at={r.id,*Q.descendants(w,r.id)}
    s=sorted((s for s in w.sites.values() if s.rung in at),key=lambda s:(-s.condition,s.id))
    if s: c[s[0].kind]+=1
print('won riot damages, at build',c)
for s in w.sites.values():
    if s.kind not in('dwelling','garrison'): s.condition=900
c=Counter()
for r in [r for r in w.rungs.values() if r.kind=='settlement']:
    at={r.id,*Q.descendants(w,r.id)}
    s=sorted((s for s in w.sites.values() if s.rung in at),key=lambda s:(-s.condition,s.id))
    if s: c[s[0].kind]+=1
print('after ten seasons of wear',c)
# (b) what changes for the lord: play one won riot and diff what the king may do / holds
w=build_realm(0); d=SeasonDriver(w)
p=next(x for x in w.persons.values() if x.id=='cohort_set_s_004'); t='set_s_004'
king='p_npc_020'
def read():
    return dict(gov=(Q.governing_hold(w,t).subject,Q.holder_faction_of(w,t)), levy=len(Q.levy_cohorts(w,king)), unc=Q.uncontrolled(w,'r_valoria'))
b=read(); old=R.degree_of; R.degree_of=lambda *a,**k:'Overwhelming'
ev=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id='a1',actor=p.id,verb='riot',payload={'subject':t})],contest_max_depth=w.fixtures.get('contest_max_depth'))
R.degree_of=old; print([ (e.kind,[(x.subject,x.field) for x in e.changes]) for e in ev]); print('before',b); print('after ',read())
