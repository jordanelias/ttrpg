import sys, pickle, time
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.data.fixtures import REALM_FIXTURES
base = sys.argv[1]
for seed in map(int, sys.argv[2:]):
    t = time.time()
    if base == 'ship': w = build_realm(seed)
    elif base == 'gs0': w = build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 0))
    elif base == 'tens': w = build_realm(seed, tensions=True)
    elif base == 'wound': w = build_realm(seed, wound=True)
    elif base == 'gs8': w = build_realm(seed, fixtures=REALM_FIXTURES.sweep('granary_seasons', 8))
    from engine.season.state.world import encode
    open(f"b_{base}_{seed}.snap", "wb").write(encode(w))
    print(base, seed, 'built', round(time.time()-t), 's hash', w.content_hash()[:12], 'persons', len(w.persons), flush=True)
