"""ED-IN-0306 phase 2 -- the rules under the season's army verbs: how many troops a place can raise
(`troop_types/recruitment.py`) and what an army record says and how it changes (`armyrecord.py`).

Both are pure, so they are tested without a `World`. What each test is able to see go wrong is stated beside it:
a recruit limit that ignored population, or infrastructure, or a type's own kind of infrastructure, fails the
test named for that; a record operation that lost or invented a man fails the conservation test.
"""
from engine.dice_engine import draw

import pytest

from engine.season.data.rosters import SITE_KINDS
from engine.season.queries.inputs import FieldOutcome, MassBattleInput
from modules.mass_battle import armyrecord as A
from modules.mass_battle import massbattle
from modules.mass_battle.troop_types import recruitment as R
from modules.mass_battle.troop_types.registry import TROOP_TYPE_STATS

FULL = 1000


def _limit(t, weight=12, sites=None, raised=None):
    return R.recruit_limit(t, weight, sites or {}, raised or {}, FULL)


# ----------------------------------------------------------------------------------- recruiting limits
def test_population_bounds_the_army():
    small, big = _limit('levy', weight=2), _limit('levy', weight=12)
    assert 0 < small < big, "more population must allow more troops, and a small place some"
    assert big == R.under_arms_cap(12) == int(12 * R.TROOPS_PER_WEIGHT * R.MUSTER_FRACTION)


def test_levy_needs_no_infrastructure_but_a_trained_type_does():
    assert R.training_site_for('levy') is None and _limit('levy') > 0
    assert _limit('archers') == 0, "archers with no archery range must raise none"
    assert _limit('archers', sites={'archery_range': FULL}) == R.under_arms_cap(12)


def test_each_kind_of_troop_needs_its_own_kind_of_site():
    kinds = {k for k, _ in R.TRAINING_SITE.values()}
    assert len(kinds) == 4, "vacuous if the types do not span four kinds of site"
    for t, (kind, _floor) in R.TRAINING_SITE.items():
        for other in kinds - {kind}:
            assert _limit(t, sites={other: FULL}) == 0, f"{t}: a {other} must not train it"
        assert _limit(t, sites={kind: FULL}) > 0, f"{t}: its {kind} must train it"


def test_a_half_built_site_trains_half_and_an_elite_floor_blocks_it():
    full = _limit('heavy_infantry', sites={'barracks': FULL})
    half = _limit('heavy_infantry', sites={'barracks': FULL // 2})
    assert 0 < half < full and abs(half - full // 2) <= 1
    assert _limit('knights_templar', sites={'stable': FULL * 0.4}) == 0       # below the elite floor
    assert _limit('knights_templar', sites={'stable': FULL * 0.5}) > 0
    assert _limit('cavalry', sites={'stable': FULL * 0.4}) > 0                # no floor for ordinary horse


def test_the_two_bounds_compose():
    cap = R.under_arms_cap(12)
    sites = {'barracks': FULL, 'archery_range': FULL}
    # archers are limited by what the whole cap leaves once heavy infantry hold most of it
    assert _limit('archers', sites=sites, raised={'heavy_infantry': cap - 5}) == 5
    # a type's own raised troops count against its own share, not only the total
    assert _limit('heavy_infantry', sites={'barracks': FULL // 4}, raised={'heavy_infantry': cap // 4}) == 0
    assert _limit('levy', raised={'levy': cap}) == 0 and _limit('levy', raised={'levy': cap + 50}) == 0


def test_limits_refuse_nonsense_loudly():
    with pytest.raises(ValueError):
        _limit('dragons')
    with pytest.raises(ValueError):
        R.recruit_limit('levy', 12, {}, {}, 0)


def test_every_trained_type_names_a_real_site_kind_and_a_real_troop_type():
    for t, (kind, floor) in R.TRAINING_SITE.items():
        assert t in TROOP_TYPE_STATS, t
        assert kind in SITE_KINDS, f"{t}: {kind} is not a roster site kind"
        assert 0.0 <= floor <= 1.0


def test_every_stat_preset_type_is_trainable_or_a_levy():
    assert set(TROOP_TYPE_STATS) - set(R.TRAINING_SITE) == {'levy'}, (
        "a troop type with a stat line but no training rule could never be recruited")


# ------------------------------------------------------------------------------------- the army record
def _army():
    a = A.new('fac_valorsmark')
    a = A.raised(a, 'c1', 'heavy_infantry', 60)
    a = A.raised(a, 'c2', 'heavy_infantry', 40)
    a = A.raised(a, 'c1', 'archers', 50)
    a = A.form(a, 'wall', 'heavy_infantry', role='ShieldWall')
    a = A.form(a, 'bows', 'archers')
    return a


def test_assign_and_release_conserve_every_trooper_and_never_mutate():
    a = _army()
    before = A.by_type(a)
    a2 = A.assign(a, 'wall', 'c1', 30)
    assert A.by_type(a) == before and A.by_type(a2) == before, "assigning moved or lost troops"
    assert A.unassigned(a, 'c1', 'heavy_infantry') == 60 and A.unassigned(a2, 'c1', 'heavy_infantry') == 30
    a3 = A.release(a2, 'wall', 'c1', 30)
    assert a3 == a, "release did not undo assign"
    for r in (a, a2, a3):
        A.validate(r)


def test_record_refusals():
    a = _army()
    cases = (lambda: A.assign(a, 'wall', 'c1', 61),            # more than trained
             lambda: A.assign(a, 'wall', 'c9', 1),             # a cohort that raised none
             lambda: A.assign(a, 'nobody', 'c1', 1),           # no such unit
             lambda: A.assign(a, 'bows', 'c2', 1),             # c2 trained no archers
             lambda: A.form(a, 'wall', 'levy'),                # duplicate name
             lambda: A.form(a, ['x'], 'levy'),                 # a name that is no string would crash the battle's name set
             lambda: A.form(a, 5, 'levy'),
             lambda: A.form(a, 'x', 'heavy_infantry', role='Kite'),
             lambda: A.raised(a, 'c1', 'dragons', 5),
             lambda: A.raised(a, 'c1', 'levy', 0),
             lambda: A.raised(a, 'c1', 'levy', 2.5),
             lambda: A.order(a, 'wall', posture='retreat'),
             lambda: A.order(a, 'wall', fall_back_at=1.5),
             lambda: A.set_strategy(a, 'rout'))
    for bad in cases:
        with pytest.raises(ValueError):
            bad()
    full = A.new('f')
    for i in range(11):
        full = A.form(full, f's{i}', 'levy')
    with pytest.raises(ValueError):
        A.form(full, 'twelfth', 'levy')


def test_order_changes_only_what_it_names():
    a = A.assign(_army(), 'wall', 'c1', 30)
    b = A.order(a, 'wall', posture='hold', target='weakest')
    sf = b['units'][0]
    assert (sf['posture'], sf['target'], sf['role'], sf['assigned']) == ('hold', 'weakest', 'ShieldWall', (('c1', 30),))
    c = A.order(b, 'wall', posture=None, fall_back_at=0.4)
    assert c['units'][0]['posture'] is None and c['units'][0]['fall_back_at'] == 0.4


def test_order_sets_a_units_formation_and_the_battle_row_carries_it():
    """B19.17: the unit row's optional `depth` and `width` (cells) are set by `order`, dropped by None, refused when not a whole number
    of at least 1, and reach the `UnitRow` the battle builds; a row that names neither reads as before (None, the troop file's)."""
    a = A.assign(_army(), 'wall', 'c1', 60)
    assert not {'depth', 'width'} & set(a['units'][0]) and A.to_order_of_battle(a).units[0].depth is None
    b = A.order(a, 'wall', depth=3, width=5)
    A.validate(b)
    assert (b['units'][0]['depth'], b['units'][0]['width']) == (3, 5)
    oob = A.to_order_of_battle(b)
    assert (oob.units[0].depth, oob.units[0].width) == (3, 5)
    assert not {'depth', 'width'} & set(A.order(b, 'wall', depth=None, width=None)['units'][0])
    refused = 0
    for bad in (0, -1, 2.5, True, '3'):
        with pytest.raises(ValueError):
            A.order(a, 'wall', depth=bad)
        with pytest.raises(ValueError):
            A.validate({**a, 'units': ({**a['units'][0], 'width': bad},)})
        refused += 1
    assert refused == 5


def test_record_to_order_of_battle_scales_by_fitness_and_drops_the_empty():
    a = A.assign(A.assign(_army(), 'wall', 'c1', 60), 'wall', 'c2', 40)
    a = A.order(A.set_strategy(a, 'advance'), 'wall', fall_back_at=0.5)
    oob = A.to_order_of_battle(a)                      # 'bows' has nobody assigned: dropped
    assert [s.name for s in oob.units] == ['wall'] and oob.strategy == 'advance'
    assert oob.units[0].troops == 100 and oob.units[0].fall_back_at == 0.5
    hurt = A.to_order_of_battle(a, fitness=lambda c: 0.5 if c == 'c1' else 1.0)
    assert hurt.units[0].troops == 60 * 0.5 + 40
    with pytest.raises(ValueError):
        A.to_order_of_battle(_army())                  # nothing assigned anywhere


def test_validate_rejects_a_malformed_record():
    a = _army()
    for bad in ({k: v for k, v in a.items() if k != 'trained'}, {**a, 'extra': 1}, {**a, 'strategy': 'x'},
                {**a, 'trained': (('c', 'levy', 0),)}):
        with pytest.raises(ValueError):
            A.validate(bad)


def test_commander_post_naming_no_unit_is_refused():
    """27A-3: the commander's post is a unit's name on the record, and a record carries the post or does not."""
    a = _army()
    A.validate({**a, 'commander_post': 'wall'})                 # control: a post that names a unit of the record
    A.validate({k: v for k, v in a.items() if k != 'commander_post'})   # a record without the key validates as before
    with pytest.raises(ValueError, match="no unit"):
        A.validate({**a, 'commander_post': 'nobody'})
    # disbanding the unit the commander rides with returns him to the rear centre: the record validates and a later `order` applies
    posted = A.set_commander_post(a, 'wall')
    gone = A.disband(posted, 'wall')
    assert gone['commander_post'] is None and A.disband(posted, 'bows')['commander_post'] == 'wall'
    A.validate(gone)
    assert A.apply(_cmd(gone, 'order', commander_post='bows'))['commander_post'] == 'bows'


# ----------------------------------------------------------------- the record reaches the battle
def _field(oob_a, oob_b, seed=7):
    return massbattle.resolve_field(MassBattleInput(
        weights=((10,), (10,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,
        loyalties=(0.0, 0.0), loyalty_gain=0, geography={}, condition_scale=FULL,
        orders_of_battle=(oob_a, oob_b)), draw.seeded(draw.H2("test_mass_battle_army_record", seed)))


def test_an_army_record_fights():
    # Every unit is at least 120 troops: under 80 a subunit routs at the first check and under 100 the army
    # does, so a smaller army would "fight" without anyone fighting. The assertion is that blood was drawn.
    a = A.raised(A.raised(_army(), 'c1', 'heavy_infantry', 60), 'c1', 'archers', 70)            # c1: 120 / 120
    a = A.assign(A.assign(a, 'wall', 'c1', 120), 'bows', 'c1', 120)
    b = A.assign(A.raised(A.form(A.new('fac_guilds'), 'rabble', 'levy'), 'g1', 'levy', 240), 'rabble', 'g1', 240)
    r = _field(A.to_order_of_battle(a), A.to_order_of_battle(b))
    assert type(r) is FieldOutcome and r.ended in ('rout', 'concession', 'time')
    assert min(r.attacker.share, r.defender.share) < FULL, "vacuous: nobody took a casualty"


# ------------------------------------------------- B17.03: a part is a cohort, cut by the unit it fed
def _two_cohort_line(holder_troops=200, breaker_troops=60):
    """An army of two units fed by two cohorts: `wall`, heavy infantry from c1, a body big enough to hold, and `rabble`, a
    levy from c2 below `UNIT_ROUT_FLOOR`, which routs on the first check whatever the enemy does to it."""
    a = A.raised(A.raised(A.new('fac_valorsmark'), 'c1', 'heavy_infantry', holder_troops), 'c2', 'levy', breaker_troops)
    a = A.form(A.form(a, 'wall', 'heavy_infantry', role='ShieldWall'), 'rabble', 'levy')
    return A.assign(A.assign(a, 'wall', 'c1', holder_troops), 'rabble', 'c2', breaker_troops)


def _enemy_line(troops=300):
    return A.assign(A.raised(A.form(A.new('fac_guilds'), 'foe', 'heavy_infantry'), 'g1', 'heavy_infantry', troops), 'foe', 'g1', troops)


def _cuts_each_cohort_by_its_own_unit(side):
    """THE CLAIM (B17.03 gate 4): the cohorts that fed a routed unit and the cohorts that fed a holding one are cut by different
    amounts, each by the unit it was drawn into, so a side's parts do not all read the side's own share. A planted "side share
    for every cohort" outcome fails this: every part reads `side.share`."""
    return len({part.share for part in side.parts}) > 1 and any(part.share != side.share for part in side.parts)


def test_routed_and_holding_units_cut_their_own_cohorts():
    """B17.03 gate 4: an army field in which one unit routs and another holds leaves the cohorts that fed them with different
    bodies. The parts of an army side are its cohorts, in the order the order of battle drew them, each cut by the surviving
    fraction of the unit it was assigned to (`OrderOfBattle.drawn`); the routed unit's cohort reads routed and the holding one's
    does not. Seeds 0 to 19 are all fought, and only the fields that are THIS claim are asserted on (the wall held, the rabble
    routed and the line was hurt: at the rest the foe never reached the wall, and a side with nothing taken from it cuts every
    cohort alike); the loop asserts that it asserted. CONTROL: a planted side-share-for-every-cohort outcome reddens
    `_cuts_each_cohort_by_its_own_unit`."""
    import dataclasses
    from engine.season.queries.inputs import PartOutcome
    checked = 0
    for seed in range(20):
        got = _field(A.to_order_of_battle(_two_cohort_line()), A.to_order_of_battle(_enemy_line()), seed)
        side = got.attacker
        assert tuple(part.id for part in side.parts) == ('c1', 'c2'), side.parts
        by_id = {part.id: part for part in side.parts}
        if by_id['c1'].routed or not by_id['c2'].routed or min(part.share for part in side.parts) == FULL:
            continue
        assert _cuts_each_cohort_by_its_own_unit(side), (seed, side)
        planted = dataclasses.replace(side, parts=tuple(PartOutcome(p.id, side.share, p.routed) for p in side.parts))
        assert not _cuts_each_cohort_by_its_own_unit(planted), "the planted side-share-for-every-cohort outcome was not caught"
        assert side.broke_first == 'c2', ("the unit that broke on its own account first was the rabble, fed by c2", side.broke_first)
        checked += 1
    assert checked >= 3, checked


def test_a_cohort_fed_two_units_is_cut_by_the_troop_weighted_mean_of_them():
    """B17.03 step 2, `OrderOfBattle.drawn = ((unit, cohort, troops), ...)`: a cohort that fed two units is cut by the sum of
    each unit's surviving fraction applied to the troops it gave that unit, over what it gave in all. Hand-built `drawn` rows, so
    the arithmetic is observed with no battle in the way."""
    drawn = (('wall', 'c1', 100.0), ('bows', 'c1', 50.0), ('bows', 'c2', 50.0))
    left = {'wall': 0.5, 'bows': 1.0}
    got = {c: massbattle._cohort_share(drawn, left, c, FULL) for c in ('c1', 'c2')}
    assert got == {'c1': round(FULL * (100 * 0.5 + 50 * 1.0) / 150), 'c2': FULL}, got
    assert A.to_order_of_battle(A.assign(A.assign(_army(), 'wall', 'c1', 30), 'wall', 'c2', 10)).drawn == (
        ('wall', 'c1', 30.0), ('wall', 'c2', 10.0))


# ---------------------------------------------------------------------------- the season's one entry, `apply`
def _cmd(record, op, **args):
    from engine.season.queries.inputs import ArmyCommand
    return ArmyCommand(record, op, args)


def test_the_roster_and_the_module_name_the_same_army_keys():
    from engine.season.data.rosters import RECORD_KIND_KEYS
    assert tuple(RECORD_KIND_KEYS['army']) == A.KEYS, "rosters.yaml: record_kinds.army drifted from armyrecord.KEYS"


def test_apply_runs_each_season_command_and_refuses_each_rule_it_breaks():
    a = A.new('fac_valorsmark')
    sites = {'barracks': FULL}
    r = A.apply(_cmd(a, 'recruit', cohort='c1', troop_type='heavy_infantry', count=40, weight=12, sites=sites, full=FULL))
    assert A.by_type(r) == {'heavy_infantry': 40}
    r = A.apply(_cmd(r, 'form', name='wall', troop_type='heavy_infantry', role='ShieldWall'))
    r = A.apply(_cmd(r, 'assign', name='wall', cohort='c1', count=25))
    assert A.unassigned(r, 'c1', 'heavy_infantry') == 15
    r = A.apply(_cmd(r, 'assign', name='wall', cohort='c1', count=-5))
    assert A.unassigned(r, 'c1', 'heavy_infantry') == 20 and A.by_type(r) == {'heavy_infantry': 40}
    r = A.apply(_cmd(r, 'order', name='wall', posture='hold'))
    assert r['units'][0]['posture'] == 'hold'
    assert A.apply(_cmd(r, 'order', strategy='defend'))['strategy'] == 'defend'
    assert A.apply(_cmd(r, 'validate')) == r
    # the recruit limit is per cohort: a second cohort has its own population, the first has spent 40 of its cap
    cap = R.under_arms_cap(12)
    over = dict(cohort='c1', troop_type='heavy_infantry', weight=12, sites=sites, full=FULL)
    A.apply(_cmd(r, 'recruit', count=cap - 40, **{k: v for k, v in over.items() if k != 'count'}))
    other = A.apply(_cmd(r, 'recruit', count=cap, **{**over, 'cohort': 'c2'}))
    assert A.by_type(other, 'c2') == {'heavy_infantry': cap} and A.by_type(other, 'c1') == {'heavy_infantry': 40}
    for bad in (_cmd(r, 'recruit', count=cap - 40 + 1, **{k: v for k, v in over.items() if k != 'count'}),   # over the cap
                _cmd(r, 'recruit', count=1, cohort='c1', troop_type='archers', weight=12, sites=sites, full=FULL),
                _cmd(r, 'assign', name='wall', cohort='c1', count=0),
                _cmd(r, 'order', name='wall'),
                _cmd(r, 'order', name='wall', strategy='line'),
                _cmd(r, 'march'),
                _cmd(r, 'form', troop_type='levy'),                          # a missing field is a refusal
                _cmd(r, 'recruit', cohort='c1', troop_type='levy', count=None, weight=12, sites=sites, full=FULL),
                _cmd({**r, 'strategy': 'rout'}, 'validate')):
        with pytest.raises(ValueError):
            A.apply(bad)
