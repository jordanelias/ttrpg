"""X4 micro activation probes (NOCHOOSE: no acts; matter switches only). Thin-margin harbour world (A4 RUN A's shape):
realm > territory > settlement(harbour, stock 0) > hearth(cohort weight W, dwellings D). Seeds 0..S-1, N seasons.
usage: python micro.py ARM S N W D
ARMS (each a Fixtures sweep on DEFAULT_FIXTURES, or a SEASON_TERMS patch):
 ship | per_head | famine250 | famine500 | ph_f250 | mend | ph_f250_mend | regrow1 | regrow2 | winter | winter_h1 | spell | endur2 |
 wear_draw6 | dwell_wear | combo  (combo = per_head+famine250+mend+regrow1+winter(swept arm)+spell)
"""
import sys, json, copy
sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter
from engine.season.data.fixtures import DEFAULT_FIXTURES as F
from engine.season.data import rosters as R
from engine.season.state.world import World
from engine.season.state.carriers import Rung, Site, Tenure
from engine.season.boot.realm import place_person
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.harness import invariants as INV
from engine.season.queries import world_q

arm, S, N, W, D = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
WINTER = {"yield": 0.25, "want": 1.5, "illness": 2.0, "hardship": 0}       # rosters.yaml:2441's swept arm
sweeps = {
    'ship': {}, 'per_head': {'hunger_loss': 'per_head'}, 'famine250': {'famine_loss': 250}, 'famine500': {'famine_loss': 500},
    'ph_f250': {'hunger_loss': 'per_head', 'famine_loss': 250}, 'mend': {'body_mend': True},
    'ph_f250_mend': {'hunger_loss': 'per_head', 'famine_loss': 250, 'body_mend': True},
    'regrow1': {'regrow_seasons': 1}, 'regrow2': {'regrow_seasons': 2}, 'winter': {}, 'winter_h1': {},
    'spell': {'season_spell_draw': (-1, 0, 1)}, 'endur2': {'season_endurance': 2},
    'wear_draw6': {'wear_draw': True, 'wear_draw_pool': 6, 'wear_draw_ob_step': 0.12},
    'tys075': {'territory_yield_scale': (('t', 0.75),)}, 'dwell_wear': {}, 'combo': {'hunger_loss': 'per_head', 'famine_loss': 250, 'body_mend': True, 'regrow_seasons': 1,
                                'season_spell_draw': (-1, 0, 1)},
}[arm]
fx = F
for k, v in sweeps.items():
    fx = fx.sweep(k, v)
if arm == 'dwell_wear':
    t = dict(fx.get('wear_per_season')); t['dwelling'] = 10; t['garrison'] = 10; fx = fx.sweep('wear_per_season', t)
saved = copy.deepcopy(R.SEASON_TERMS)
if arm in ('winter', 'combo'):
    R.SEASON_TERMS['winter'].update(WINTER)
if arm == 'winter_h1':
    R.SEASON_TERMS['winter'].update(dict(WINTER, hardship=1))


def mk(seed):
    w = World(seed, fx)
    scale = w.fixtures.get("condition_scale")
    for rid, k, st in (("r", "realm", None), ("t", "territory", None), ("s", "settlement", {'grain': 0, 'salt': 0}), ("h", "hearth", None)):
        w.rungs[rid] = Rung(rid, k, stores=st)
    for i, (a, b) in enumerate((("t", "r"), ("s", "t"), ("h", "s"))):
        w.add_tenure(Tenure(f"c{i}", a, b, "contain", 0))
    w.sites["harb"] = Site("harb", "s", "harbour", condition=scale)
    for i in range(D):
        w.sites[f"dw{i}"] = Site(f"dw{i}", "h", "dwelling", condition=scale)
    w.sites["gar"] = Site("gar", "s", "garrison", condition=scale)
    place_person(w, "pop", "the people", "h", weight=W)
    return w


res = []
try:
    for seed in range(S):
        w = mk(seed)
        d = SeasonDriver(w)
        trail = []
        for i in range(N):
            d.season(P.NOCHOOSE, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
            p = w.persons.get("pop")
            trail.append((p.body, p.weight) if p else ('DEAD', 0))
        k = Counter(e.kind for e in w.log)
        short = sum(1 for e in w.log for o in (e.observed or ()) if str(getattr(o, 'predicate', '')).startswith('shortfall:'))
        wch = [(e.emitted_at, [(c.delta) for c in e.changes if getattr(c, 'field', '') == 'weight']) for e in w.log if e.kind == 'weight.changed']
        res.append(dict(seed=seed, trail=trail, died=k.get('person.died', 0), short=short, wchanged=len(wch), wch=wch[:6],
                        body_ch=k.get('body.changed', 0), up=sum(1 for e in w.log if e.kind == 'condition.band_crossed'),
                        harb=w.sites['harb'].condition, dw=[w.sites[f'dw{i}'].condition for i in range(D)][:2], gar=w.sites['gar'].condition,
                        stores=dict(w.rungs['s'].stores or {}), viol=len(INV.violations(w)), hash=w.content_hash()[:10],
                        reads={kk: w.fixtures.reads.get(kk, 0) for kk in sweeps}))
finally:
    for s in R.SEASON_TERMS:
        R.SEASON_TERMS[s].clear(); R.SEASON_TERMS[s].update(saved[s])

agg = dict(arm=arm, seeds=S, seasons=N, weight=W, dwellings=D,
           deaths=sum(r['died'] for r in res), short_obs=sum(r['short'] for r in res), weight_changed=sum(r['wchanged'] for r in res),
           body_changed=sum(r['body_ch'] for r in res), viol=sum(r['viol'] for r in res),
           final_weight=[r['trail'][-1][1] for r in res], final_body=[r['trail'][-1][0] for r in res],
           harb=[r['harb'] for r in res][:4], dwell=[r['dw'] for r in res][:2], gar=[r['gar'] for r in res][:2])
print(json.dumps(agg))
json.dump(dict(agg=agg, res=res), open(f'/tmp/claude-0/s/820534643000/scratchpad/x4/micro_{arm}_W{W}_D{D}.json', 'w'), default=str)
