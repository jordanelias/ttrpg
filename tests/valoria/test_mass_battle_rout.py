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


def test_rally_roll_reads_the_commanders_record_and_the_armour_step():
    """B19.57 (`16_PESSIMIST_MB_rout_has_two_exits` step 1; `26_..._rout_...` section 5): over 200 field keys one commander record rolls for a routed
    side of unarmoured foot (`levy`, `none`: step -1) and for the same side in heavy armour (`knights_templar`, `heavy`: step +1); the rally is the
    `Degree` `rally_roll` returns (rallied on Success or better). The key is the field's and the side's alone, so each pair of rolls shares one draw
    and differs only in its obstacle. A side whose commander is out (`command` 0) rolls nothing."""
    from collections import Counter

    from engine.dice_engine import draw
    from engine.dice_engine.dice_engine import Degree
    from engine.season.queries.inputs import CommandRecord
    from modules.mass_battle import rngsource

    def routed_side(troop_type, command=4):
        army = _army('Support', troop_type)
        army.commander = CommandRecord('c', 3, 0, 0.0, None, ())
        army.command = command
        army.routed = True
        return army

    def rallies(troop_type):
        counts, checked = Counter(), 0
        for k in range(200):
            with rngsource.using(draw.seeded(draw.H2('b19_57', k))):
                band = _orch.rally_roll(routed_side(troop_type), 12)
            counts[band] += 1
            checked += 1
        return counts, checked

    levy, checked_levy = rallies('levy')
    heavy, checked_heavy = rallies('knights_templar')
    assert checked_levy >= 200 and checked_heavy >= 200
    rallied = lambda c: c[Degree.SUCCESS] + c[Degree.OVERWHELMING]
    show = lambda c: {d.value: n for d, n in c.items()}
    print(f"rally over 200 keys, one commander record: levy {show(levy)}  knights_templar {show(heavy)}")
    assert rallied(levy) > rallied(heavy), (levy, heavy)
    assert 0 < rallied(heavy) and rallied(levy) < 200, "the roll is neither certain nor impossible"

    with rngsource.using(draw.seeded(draw.H2('b19_57', 0))):
        assert _orch.rally_roll(routed_side('levy', command=0), 12) is None, "a side whose commander is out does not roll"
