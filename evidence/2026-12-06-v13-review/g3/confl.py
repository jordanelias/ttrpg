"""G3 P4: creed loyalty row and confliction. (a) count persons whose confliction>0 at build; (b) creed stance rows; (c) 1 season at confliction_weight 0 vs 1."""
import sys, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries.person_q import confliction
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.data import affiliations as aff
seed=int(sys.argv[1]); n=int(sys.argv[2]); k=float(sys.argv[3])
t0=time.time()
def run(fx):
    w=build_realm(seed,None,fixtures=fx)
    d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
    for _ in range(n): d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    return w,d
w=build_realm(seed,None)
print('INCOMPATIBLE pairs',sorted(aff.INCOMPATIBLE)[:10], len(aff.INCOMPATIBLE))
cf={pid:confliction(p) for pid,p in w.persons.items()}
pos={k_:v for k_,v in cf.items() if v>0}
print('persons',len(cf),'confliction>0',len(pos), sorted(pos.items(),key=lambda x:-x[1])[:10])
conv=Counter(a for p in w.persons.values() for a,v in (p.conviction or {}).items() if v>0)
print('conviction holdings by affiliation',dict(conv.most_common(20)))
fids={f for f in w.propositions if f.startswith('fac_')}
rows=[(pid,s) for pid,p in w.persons.items() for s in p.stance if s[0] in fids]
print('creed stance rows (toward fac_* proposition)',len(rows),'nonzero weight',sum(1 for _,s in rows if s[1]*s[2]!=0), Counter((s[1],s[2]) for _,s in rows).most_common(8))
print('loyalty_toward_creed',w.fixtures.get('loyalty_toward_creed'),'confliction_weight shipped',w.fixtures.get('confliction_weight'))
w0,d0=run(REALM_FIXTURES); w1,d1=run(REALM_FIXTURES.sweep('confliction_weight',k))
key=lambda a:(a.actor,a.verb)
c0=Counter(key(a) for a in d0.resolved); c1=Counter(key(a) for a in d1.resolved)
print('k',k,'acts',sum(c0.values()),sum(c1.values()),'act keys only at k',sum((c1-c0).values()),'only at 0',sum((c0-c1).values()))
ch_actors={a for a,_ in (c1-c0)}|{a for a,_ in (c0-c1)}
print('actors whose acts differ',len(ch_actors),'of whom confliction>0',len(ch_actors & set(pos)))
print('hash equal?',w0.content_hash()==w1.content_hash(),'wall',round(time.time()-t0,1))
