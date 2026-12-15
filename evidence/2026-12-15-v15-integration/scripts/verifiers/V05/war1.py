import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.state import attribution
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
w=build_realm(seed); d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
for e in w.log:
    if e.kind in ('war.declared','field.lost','field.won','field.unopposed','march.declared'):
        a=None
        try: a=attribution.causing_act(w,e)
        except Exception as ex: a=repr(ex)[:80]
        print(e.kind,e.id,getattr(a,'actor',a),getattr(a,'verb',None),getattr(a,'payload',None) if a is not None and hasattr(a,'payload') else '')
print('fixtures',w.fixtures.get('field_aftermath'),w.fixtures.get('field_provisioning'))
print('records',collections.Counter(r.kind for r in w.records.values()))
print('deaths',sum(1 for e in w.log if e.kind=='person.died'))
print('hash',w.content_hash())
