from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
w = build_realm(0, None); w.fixtures = w.fixtures.sweep('illness_rate', 0.05)
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs())
for i in range(2):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
from engine.season.state.attribution import anchor_of, actor_of
for e in w.log:
    if e.kind in ('person.died', 'tenure.closed'):
        try: a = anchor_of(w, e)
        except Exception as x: a = repr(x)[:60]
        print(e.kind, 'anchor', a, 'changes', [str(c)[:90] for c in (e.changes or ())][:2])
