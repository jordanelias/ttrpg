"""Count the three governance obstacle members as composed: realm seed 0, 1 season, rank/cross/faction steps on (B98.20 values).
Wraps sigma.OBSTACLE_TERMS entries (observer: returns the original value). usage: obs_census.py OUT.json"""
import sys, json
from collections import Counter
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.seam.wrappers import sigma
fx = REALM_FIXTURES.sweep("rank_step", 0.25).sweep("cross_chain_step", 1.0).sweep("faction_power_step", 1.0)
cnt = Counter()
for name in ("rank_gap", "cross_chain", "faction_power"):
    orig = sigma.OBSTACLE_TERMS[name]
    def wrap(fx_, facts, _o=orig, _n=name):
        out = _o(fx_, facts)
        cnt[_n + ':calls'] += 1
        if out: cnt[_n + ':listed'] += 1
        if facts.get(_n): cnt[_n + ':fact_nonzero'] += 1
        return out
    sigma.OBSTACLE_TERMS[name] = wrap
w = build_realm(0, fixtures=fx)
d = SeasonDriver(w)
d.season(chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
json.dump(dict(cnt=dict(cnt), hash=w.content_hash()), open(sys.argv[1], 'w'))
print(dict(cnt), w.content_hash())
