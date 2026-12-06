import sys
from collections import Counter
from engine.season.boot.realm import build_realm, draw_tension
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
seed=int(sys.argv[1]); n=int(sys.argv[2])
def run(tn):
    w=build_realm(seed,None,tensions=tn); d=SeasonDriver(w); ch=chooser(w,verbs=resolvable_verbs())
    for _ in range(n): d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    return w,d
t=draw_tension(seed); print('card',t.card,[ (g.id,g.org) for g in t.goals])
w0,d0=run(False); w1,d1=run(True)
key=lambda a:(a.actor,a.verb,str((a.payload or {}).get('subject')) if isinstance(a.payload,dict) else None)
c0=Counter(key(a) for a in d0.resolved); c1=Counter(key(a) for a in d1.resolved)
print('acts control',sum(c0.values()),'tension',sum(c1.values()))
only1=c1-c0; only0=c0-c1
print('acts only in tension arm',len(only1),sum(only1.values()),'only in control',len(only0),sum(only0.values()))
print('by verb tension-only',Counter(k[1] for k in only1.elements()).most_common(8))
g=[x for x in t.goals]
cm=[ (p.id) for p in w1.persons.values() for tt in p.tenures if tt.kind=='commit' and tt.live and tt.object in {x.id for x in g}]
print('persons committed to the card goal',cm[:10],len(cm))
print('hash equal?',w0.content_hash()==w1.content_hash())
