import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
import pytest
from engine.season.data.fixtures import DEFAULT_FIXTURES as D
D._v['telling_hearers']='known'
D._v['stock_report']='crossing'
from engine.season.tests import test_cr27_lie as T27
from engine.season.seam.wrappers import sigma
from modules.social_contest import proceeding as PR
from engine.season.state.carriers import Act, Scene
from engine.season.state.ids import H
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.harness.play_surface import dispatching_chooser

calls = collections.Counter()
real_fi, real_ins = sigma.false_items, PR.insincerity
def fi(*a, **k):
    r = real_fi(*a, **k); calls['fi_calls'] += 1; calls['fi_nonempty'] += bool(r); return r
def ins(*a, **k):
    r = real_ins(*a, **k); calls['ins_calls'] += 1; calls['ins_pos'] += (r > 0); return r
sigma.false_items = fi; PR.insincerity = ins

def run(verb, n, seed0=0):
    for s in range(n):
        w = T27._world()
        w.world_seed = 1000 + s + seed0
        cand = T27._candidate(w, verb, T27.KNOWNOT)
        assert cand is not None
        d = SeasonDriver(w)
        asked=[]
        def choose(p, v, sc, ask_budget, auto, cand=cand, w=w, asked=asked):
            if asked: return []
            asked.append(1)
            aid = H(w.world_seed, w.tick, p.id, f"act:{verb}:{T27.KNOWNOT}")
            return [Scene(H(w.world_seed, w.tick, p.id, "scene:cr27"), p.id, [Act(aid, p.id, verb, payload={"subject": cand.subject, **cand.operands})])]
        d.season(dispatching_chooser(P.NOCHOOSE, {T27.T: choose}), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        assert asked
for verb in ('lie','tell'):
    calls.clear(); run(verb, 30)
    print(verb, dict(calls))
