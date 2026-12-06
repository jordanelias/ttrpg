"""G4 R4: does scarcity produce decisions/conflict with no player? Realm seed S, N seasons, one ARM per process:
SHIPPED (control) | SCARCE (every rung's stores x0.05, int) | GLUT (x20). Same seed, same chooser; only the stores differ."""
import sys, time; sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
seed, n, arm = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
w = build_realm(seed, None)
f = {'SHIPPED': None, 'SCARCE': 0.05, 'GLUT': 20, 'SELFDECLINE': None}[arm]
if arm == 'SELFDECLINE':
    from engine.season.decision import options as O
    _orig = O._operands
    def _patched(*a, **k):
        out = _orig(*a, **k)
        if out and out.get('from') is not None and out.get('from') == out.get('to'):
            return None
        return out
    O._operands = _patched
    print('PATCH: decision/options._operands declines from == to (scratch monkeypatch, repo untouched)', flush=True)
tot0 = Counter()
for r in w.rungs.values():
    if r.stores:
        if f is not None:
            r.stores = {k: int(v * f) for k, v in r.stores.items()}
        for k, v in r.stores.items(): tot0[(r.kind, k)] += v
print(arm, 'stores at build by (rung kind, good):', dict(tot0), flush=True)
d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
ECON = ('transfer', 'exchange', 'requisition', 'give', 'seize', 'migrate', 'move', 'petition', 'raze', 'march', 'fight', 'conspire', 'tend', 'restore', 'work', 'build', 'found', 'sabotage', 'declare', 'challenge', 'issue', 'covenant', 'oblige')
for i in range(n):
    k0, e0 = len(d.resolved), len(w.log)
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    acts = Counter(a.verb for a in d.resolved[k0:])
    ev = Counter(e.kind for e in w.log[e0:])
    short = sum(1 for e in w.log[e0:] for o in (e.observed or ()) if 'shortfall' in str(getattr(o, 'predicate', '')))
    print(f"{arm} season {i} t={round(time.time()-t0)}s acts={sum(acts.values())} econ_attempts={ {v: acts[v] for v in ECON if acts[v]} }", flush=True)
    print(f"   made={ {k: v for k, v in ev.items() if k.split('.')[1] in ('made','taken','given','ceded','seized','tended','built','worked','restored','filed','declared','founded','died','changed') and k.split('.')[0] in ('transfer','exchange','requisition','record','rung','body','site','petition','person','stores','war','fight','march')} }", flush=True)
    print(f"   refused={ {k: v for k, v in ev.items() if k.endswith(('.refused','.unauthorized')) and k.split('.')[0] in ('transfer','exchange','requisition','give','seize','migrate','tend','petition','march','declare')} } shortfall_obs={short} hunger_bands={ev.get('condition.band_crossed',0)}", flush=True)
tot1 = Counter()
for r in w.rungs.values():
    for k, v in (r.stores or {}).items(): tot1[(r.kind, k)] += v
print(arm, 'stores at end:', dict(tot1))
print(arm, 'persons', len(w.persons), 'hash', w.content_hash()[:16], 'wall', round(time.time() - t0))
