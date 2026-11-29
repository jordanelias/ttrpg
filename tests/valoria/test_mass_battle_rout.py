"""B19.56 (`16_PESSIMIST_MB_rout_has_two_exits` step 3): who may pursue is read from the troop registry.

`orchestration.may_pursue` is the one owner of that predicate: a unit pursues if its troop type is mounted
(`registry.is_mounted`) or it carries the `pursue` instruction. `Army.speed` is not read.
"""

import modules.mass_battle.hierarchy.units as _hu
import modules.mass_battle.orchestration as _orch
from systems.mass_battle.sim.engine import build_army


def _army(role, troop_type, **spec):
    return build_army([{'role': role, 'troop_type': troop_type, **spec}], 'R', 'A')


def test_may_pursue_reads_the_registry_not_the_speed():
    cav = _army('Shock', 'cavalry')
    assert cav.speed == 'Standard'
    assert _orch.may_pursue(cav.units[0]), "a mounted type pursues at speed Standard"

    foot = _army('ShieldWall', 'heavy_infantry')
    assert 'pursue' not in foot.units[0].instructions
    assert not _orch.may_pursue(foot.units[0]), "heavy foot with no Pursue instruction does not"

    foot.units[0].instructions = ('pursue',)   # what the Pursue role hands out
    assert _orch.may_pursue(foot.units[0]), "the same foot told to pursue does"

    foot.speed = 'Fast'
    foot.units[0].instructions = ()
    assert not _orch.may_pursue(foot.units[0]), "speed alone grants nothing"
    assert _hu.ROLE_INSTRUCTION_PRIMITIVES['pursue'][0] is not None, "the keyword is wired to a primitive"
