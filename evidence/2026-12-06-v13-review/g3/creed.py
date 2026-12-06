"""G3 P4 link 3/6: does the creed loyalty row (boot/realm.py:1888-1897, stance toward the faction Proposition) change what people do?
Arm ON shipped; arm OFF: the same build with every stance row naming a fac_* Proposition removed (the docstring's control removes them by stubbing faction_leader). 1 season, seed S."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
seed=int(sys.argv[1]); n=int(sys.argv[2]); t0=time.time()
def subj(a):
    p=a.payload if isinstance(a.payload,dict) else {}
    return str(p.get('subject') or p.get('object') or p.get('to') or '')
def run(strip):
    w=build_realm(seed)
    fids={f for f in w.propositions if f.startswith('fac_')}
    removed=0
    if strip:
        for p in w.persons.values():
            keep=[s for s in p.stance if s[0] not in fids]; removed+=len(p.stance)-len(keep); p.stance[:]=keep
    d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
    for _ in range(n): d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    on_creed=Counter(a.verb for a in d.resolved if subj(a) in fids)
    rel=sum(1 for e in w.log if e.kind=='tenure.closed' and any(str(getattr(c,'subject',''))in fids or str(c).find('fac_')>=0 for c in getattr(e,'changes',[]) ))
    return w,d,removed,on_creed,rel
w1,d1,r1,oc1,rel1=run(False); w0,d0,r0,oc0,rel0=run(True)
print('rows removed in OFF arm',r0)
key=lambda a:(a.actor,a.verb)
c1=Counter(key(a) for a in d1.resolved); c0=Counter(key(a) for a in d0.resolved)
print('acts ON',sum(c1.values()),'OFF',sum(c0.values()),'differing keys only-ON',sum((c1-c0).values()),'only-OFF',sum((c0-c1).values()))
print('verbs only-ON',Counter(k[1] for k in (c1-c0).elements()).most_common(8))
print('verbs only-OFF',Counter(k[1] for k in (c0-c1).elements()).most_common(8))
print('acts whose subject is a faction creed: ON',dict(oc1),'OFF',dict(oc0))
print('tenure.closed touching a fac_ object: ON',rel1,'OFF',rel0)
print('hash equal?',w1.content_hash()==w0.content_hash(),'wall',round(time.time()-t0,1))
