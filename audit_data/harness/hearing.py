"""hearing.py -- run the engine's `hearing` scenario and print the sitting: every exchange, its speaker, move, ground, result.
Command (from scratchpad/sim): PYTHONHASHSEED=0 python harness/hearing.py SEED [SEED ...]"""
import os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simlib import *  # noqa
from engine.season.harness import scenarios
import modules.social_contest.proceeding as PR
from engine.season.harness.governance_spine import ACCUSED, sitting_events

import functools
LOG = []
_real = PR.proceed
@functools.wraps(_real)
def spy(inp, rng, decide=None, deciders=None, rulings=None):
    out = _real(inp, rng, decide=decide, deciders=deciders, rulings=rulings)
    LOG.append((inp, out))
    return out
PR.proceed = spy
import engine.season.seam.wrappers as W  # noqa

for seed in map(int, sys.argv[1:]):
    LOG.clear()
    r = scenarios.run("hearing", seed, 2)
    w = r["world"]
    N = Namer(); N.refresh(w)
    print(f"=== hearing seed {seed}: ending {r['ending']} ({r['kind']}), tick {r['tick']}, sittings captured {len(LOG)}")
    for inp, out in LOG:
        print("INPUT fields:", [f for f in getattr(inp, "__dataclass_fields__", {})])
        for f in ("rite", "question", "matter", "sides", "present", "items", "exhibits", "speakers", "voices", "bench", "judges", "budget", "rounds"):
            if hasattr(inp, f):
                print(f"  {f}: {N.tr(repr(getattr(inp, f)))[:700]}")
        print("OUTCOME fields:", [f for f in getattr(out, "__dataclass_fields__", {})])
        for f in getattr(out, "__dataclass_fields__", {}):
            v = getattr(out, f)
            print(f"  {f}: {N.tr(repr(v))[:1500]}")
    for e in w.log:
        if e.kind.startswith(("matter", "sitting", "exhibit", "speech", "verdict", "item", "case", "docket", "claim.argued", "proceeding", "hearing")):
            print("  ", N.tr(f"{e.kind} degree={e.degree} changes={[(c.subject, c.field) for c in e.changes]}")[:300])
