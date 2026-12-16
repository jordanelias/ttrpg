"""HOW A SPELL OF ILLNESS GOES -- the `bodies` module's entry (R04.c2d, B37.04; `HAP_A` edit 4; the shape of `modules/settlements/exposure.py`).

MODULE ENTRY: reached by the composition row whose target is `spell` below (`entry: step_call` -- MATTER's bodies pass calls it once a season).
Registered in `manifest.MODULE_ENTRIES` by the registrar at driver construction and held there by `manifest/registrar.py::require_entries` against
the host's declared need (`loop/matter.py::STEP_CALLS`).

It takes the host's typed input record and returns a typed outcome, importing the record types and the one roller, nothing else. It never reads or
writes `World`, holds no token and keeps no state between calls. IT DRAWS: each struck person's `draw_key` is the host's keyed draw
`(world_seed, tick, pid, "spell")` (A-30), seeded through the one constructor (`engine.dice_engine.draw.seeded`).

THE RULE: one roll per struck person, `roll_net_continuous(pool, rng=seeded(draw_key))` against his obstacle, banded by `degree_from_net`. WHAT A
DEGREE COSTS (a body step, a death) is the host's: the module returns the degree and nothing else.
"""
from __future__ import annotations

from engine.dice_engine.dice_engine import degree_from_net
from engine.dice_engine.draw import seeded
from engine.dice_engine.sigma_leverage import roll_net_continuous
from engine.season.queries.inputs import SpellInput, SpellOutcome


def spell(inp: SpellInput) -> SpellOutcome:
    """Each struck person of `inp` takes one keyed draw; `SpellOutcome.rows` is `(pid, degree)` in the input's order."""
    return SpellOutcome(tuple((pid, degree_from_net(roll_net_continuous(pool, rng=seeded(key)), obstacle))
                              for pid, pool, obstacle, key in inp.strikes))
