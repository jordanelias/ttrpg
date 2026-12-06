"""Exact death schedule of the bodies pass under a UNIFORM hazard h, from the keyed draws alone (no season run).
The pass draws keyed(pid,'body_hazard').random() < h per living individual per tick (matter.py:863-867); the draw does not
depend on h, so one table of uniforms gives every h. Assumes no OTHER deaths (control: 0 in 2 seasons) and the build cast."""
import sys, json
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.state.ids import draw_factory
from engine.season.boot.realm import build_realm
from engine.season.data import fixtures as FX
seed = int(sys.argv[1]); T = int(sys.argv[2])
w = build_realm(seed, fixtures=FX.DEFAULT_FIXTURES.sweep(*FX.REALM_SWEEP))
pids = sorted(p for p, x in w.persons.items() if not x.is_cohort)
holds = {}
for t in w.tenures:
    if t.kind == 'hold' and t.object in w.offices and t.live:
        holds.setdefault(t.subject, []).append(t.object)
heads = set()
from engine.season.queries import world_q
for f in world_q.faction_props(w):
    h = world_q.head(w, f)
    if h: heads.add(h)
tick = [0]
keyed = draw_factory(w.world_seed, lambda: tick[0])
U = {}
for t in range(T):
    tick[0] = t
    for p in pids:
        U[(p, t)] = keyed(p, 'body_hazard').random()
out = {'seed': seed, 'individuals': len(pids), 'seat_holders': len(holds), 'seats': sum(len(v) for v in holds.values()), 'heads': len(heads)}
for h in (0.004, 0.01, 0.02, 0.05):
    alive = set(pids); sched = []
    for t in range(T):
        dead = sorted(p for p in alive if U[(p, t)] < h)
        alive -= set(dead); sched.append(dead)
    def first(n):
        return sum(len(x) for x in sched[:n])
    seats_lost = lambda n: sum(len(holds.get(p, [])) for x in sched[:n] for p in x)
    heads_lost = lambda n: sum(1 for x in sched[:n] for p in x if p in heads)
    out[str(h)] = {f'deaths_by_s{n}': first(n) for n in (1, 2, 4, 8, 20, 40) if n <= T}
    out[str(h)].update({f'seats_emptied_by_s{n}': seats_lost(n) for n in (1, 2, 8, 20, 40) if n <= T})
    out[str(h)].update({f'heads_dead_by_s{n}': heads_lost(n) for n in (2, 8, 20, 40) if n <= T})
    out[str(h)]['s1_s2_dead'] = [sched[0], sched[1]]
print(json.dumps(out, indent=1))
