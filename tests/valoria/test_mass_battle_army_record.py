"""ED-IN-0306 phase 2 -- the rules under the season's army verbs: how many troops a place can raise
(`troop_types/recruitment.py`) and what an army record says and how it changes (`armyrecord.py`).

Both are pure, so they are tested without a `World`. What each test is able to see go wrong is stated beside it:
a recruit limit that ignored population, or infrastructure, or a type's own kind of infrastructure, fails the
test named for that; a record operation that lost or invented a man fails the conservation test.
"""
from engine.dice_engine import draw

import pytest
from fractions import Fraction

from engine.season.queries.inputs import FieldOutcome, MassBattleInput
from modules.mass_battle import armyrecord as A
from modules.mass_battle import massbattle
from modules.mass_battle.config import MAX_TROOPS_PER_UNIT
from modules.mass_battle.troop_types import recruitment as R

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
             lambda: A.order(a, 'wall', standing_orders=(('own_strength:1.5', {'stance': 'retreat'}),)),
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
    c = A.order(b, 'wall', posture=None, standing_orders=(('own_strength:0.4', {'stance': 'retreat'}),))
    assert c['units'][0]['posture'] is None and c['units'][0]['standing_orders'] == (('own_strength:0.4', {'stance': 'retreat'}),)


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
    a = A.order(A.set_strategy(a, 'envelopment'), 'wall', standing_orders=(('own_strength:0.5', {'stance': 'retreat'}),))
    oob = A.to_order_of_battle(a)                      # 'bows' has nobody assigned: dropped
    assert [s.name for s in oob.units] == ['wall'] and oob.strategy == 'envelopment'
    assert oob.units[0].troops == 100 and oob.units[0].standing_orders == (('own_strength:0.5', {'stance': 'retreat'}),)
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
        geography={}, condition_scale=FULL,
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


# ------------------------------------------------------------------- what an army lost, by kind (B22.02)
def _manned():
    return A.assign(A.assign(_army(), 'wall', 'c1', 60), 'wall', 'c2', 40)        # 'wall': c1 60, c2 40


def test_lose_lowers_assigned_by_the_four_kinds_and_holds_two():
    """`lose` takes a unit's four kinds of loss off `assigned` and keeps the injured and the fled in `absent`, as men still the cohort's;
    the dead and the taken are gone from both. Falsifier: a count that vanished (assigned less the four kinds is not what stayed)."""
    a = _manned()
    b = A.lose(a, 'wall', (('c1', 5, 4, 3, 2),), tick=7)                            # c1: dead 5, injured 4, fled 3, taken 2
    A.validate(b)
    sf = b['units'][0]
    assert dict(sf['assigned']) == {'c1': 60 - 14, 'c2': 40}
    assert sf['absent'] == (('c1', 'injured', 4, 7), ('c1', 'fled', 3, 7)), "only the injured and the fled are held, dead and taken are not"
    assert a['units'][0].get('absent') is None, "the argument was mutated"
    assert A.apply(_cmd(a, 'lose', name='wall', losses=(('c1', 5, 4, 3, 2),), tick=7)) == b, "`apply` is the same op"
    gone = A.lose(a, 'wall', (('c2', 0, 0, 0, 40),), tick=7)                          # a cohort wholly lost leaves no row at all
    assert dict(gone['units'][0]['assigned']) == {'c1': 60} and not gone['units'][0].get('absent')
    with pytest.raises(ValueError):
        A.lose(a, 'wall', (('c1', 30, 20, 11, 0),), tick=7)                           # 61 men from a row of 60


def test_restore_returns_absent_men_and_refuses_more_than_are_absent():
    """`restore` moves a count back from `absent` to `assigned`, oldest loss first. Falsifier: a restore past what is absent, a kind that
    is not held (the dead), or a cohort with none absent returns men that were never lost."""
    a = A.lose(A.lose(_manned(), 'wall', (('c1', 0, 4, 0, 0),), tick=3), 'wall', (('c1', 0, 6, 2, 0),), tick=5)
    b = A.restore(a, 'wall', 'c1', 'injured', 7)
    A.validate(b)
    assert dict(b['units'][0]['assigned'])['c1'] == (60 - 12) + 7
    assert [(k, n, t) for c, k, n, t in b['units'][0]['absent'] if k == 'injured'] == [('injured', 3, 5)], "the older loss returned first"
    assert A.restore(a, 'wall', 'c1', 'injured', 10)['units'][0]['absent'] == (('c1', 'fled', 2, 5),)
    for bad in (('c1', 'injured', 11), ('c1', 'fled', 3), ('c1', 'dead', 1), ('c2', 'injured', 1), ('c1', 'injured', 0)):
        with pytest.raises(ValueError):
            A.restore(a, 'wall', *bad)


def test_absent_men_still_count_against_their_cohort():
    """Men in `absent` are alive and still the cohort's: they count against what the army may hold of that cohort, in `by_type`,
    `cohort_claims` and the recruit limit, and `options` reports them. Falsifier: the cap read off `assigned` alone, so a wounded
    man's place could be recruited twice."""
    a = _manned()
    hurt = A.lose(a, 'wall', (('c1', 0, 10, 5, 0),), tick=1)
    assert A.by_type(hurt, 'c1') == A.by_type(a, 'c1') == {'heavy_infantry': 60, 'archers': 50}
    assert A.cohort_claims(hurt, (), 'c1') == A.cohort_claims(a, (), 'c1')
    dead = A.lose(a, 'wall', (('c1', 15, 0, 0, 0),), tick=1)
    assert A.by_type(dead, 'c1')['heavy_infantry'] == 45, "control: the dead leave the cohort's count"
    from engine.season.queries.inputs import ArmyOptionsQuery
    q = lambda r: A.options(ArmyOptionsQuery(r, (('c1', 12, {'barracks': FULL}),), FULL, ()))
    assert q(hurt)['absent_men'] == 15 and q(a)['absent_men'] == 0 and q(dead)['absent_men'] == 0


def test_absent_kinds_are_a_closed_set():
    """`ABSENT_KINDS` is the two kinds a row holds; `validate` refuses a third, a count that is not positive and a `last_field` that is not
    a (season, day, share) triple. Control: the same record with a well-formed entry validates."""
    assert A.ABSENT_KINDS == ('injured', 'fled')
    a = A.lose(_manned(), 'wall', (('c1', 0, 4, 0, 0),), tick=2)
    A.validate(a)
    A.validate(A.lose(a, 'wall', (), tick=2, last_field=(2, 9, 0.4)))
    sf = a['units'][0]
    for bad in (dict(absent=(('c1', 'dead', 4, 2),)), dict(absent=(('c1', 'injured', 0, 2),)), dict(absent=(('c1', 'injured', 4),)),
                dict(last_field=(2, 9, 1.5)), dict(last_field=(2, 0.4)), dict(last_field=(2, -1, 0.4)), dict(last_field='full')):
        with pytest.raises(ValueError):
            A.validate({**a, 'units': ({**sf, **bad}, *a['units'][1:])})


def test_how_an_army_comes_to_a_field_is_its_lowest_cause_and_never_their_sum():
    """v19 TIRED AND HUNGRY: of a hard battle, a long march and an empty store the lowest alone counts, a day put mends 30 of the first two and none of the third, and a march costs 5 a leg beyond the first, 15 at
    most. Falsifier: causes added together, a march that costs without end, or hunger slept off."""
    left = lambda **k: round(100 * A.entering(**{**dict(left=None, rested=0, road=0, arrived=0, hungry=False), **k}))
    assert left() == left(road=1) == 100
    assert [left(road=n) for n in (2, 4, 40)] == [95, 85, 85]
    assert left(road=40, arrived=1) == 100 and left(left=0.2, rested=1) == 50 and left(left=0.2, rested=9) == 100
    assert left(hungry=True) == left(hungry=True, arrived=9, rested=9, left=0.2) == 85
    assert left(left=0.2, road=40, hungry=True) == 20 and left(left=0.88, road=2, hungry=True) == 85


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
    assert A.apply(_cmd(r, 'order', strategy='refused_flank'))['strategy'] == 'refused_flank'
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


# ------------------------------------------------------------------------- the doctrine's step (B22.18)
def _facts(*weights, share=1, others=()):
    from types import SimpleNamespace
    sites = {k: FULL for k, _f in R.TRAINING_SITE.values()}
    cohorts = tuple((f'c{i + 1}', w, dict(sites)) for i, w in enumerate(weights))
    return SimpleNamespace(cohorts=cohorts, full=FULL, others=others, share=share)


def _fold(record, op, facts):
    """The step through the season's one entry, as the host calls it."""
    return A.apply(_cmd(record, op, cohorts=facts.cohorts, full=facts.full, others=facts.others, share=facts.share))


def test_step_recruit_is_target_less_held():
    f = _facts(12, 8)
    a = A.new('fac_valorsmark')
    aim = A.target(a, f.cohorts, FULL, ())
    assert len({t for _c, t in aim}) >= 3, "vacuous unless the doctrine asks for several kinds of troop"
    cmds = A.step(a, 'recruit', f)
    assert {(x['cohort'], x['troop_type']): x['count'] for _op, x in cmds} == aim, "an empty army recruits the whole target"
    a = A.raised(a, 'c1', 'heavy_infantry', 5)
    asked = {(x['cohort'], x['troop_type']): x['count'] for _op, x in A.step(a, 'recruit', f)}
    assert asked[('c1', 'heavy_infantry')] == aim[('c1', 'heavy_infantry')] - 5, "what the army holds of a kind is not asked again"
    done = _fold(a, 'recruit', f)
    assert {k: v for k, v in aim.items()} == {(c, t): n for c in ('c1', 'c2') for t, n in A.by_type(done, c).items()}
    assert A.step(done, 'recruit', f) == () and A.options(_q(done, f))['muster_room'] is False, "an army at its target has no room"
    assert A.options(_q(a, f))['muster_room'] is True
    war = {**A.new('fac_valorsmark'), 'footing': 'war'}
    assert sum(A.target(war, f.cohorts, FULL, ()).values()) > sum(aim.values()), "war footing raises more than peace"


def _q(record, f):
    from engine.season.queries.inputs import ArmyOptionsQuery
    return ArmyOptionsQuery(record, f.cohorts, f.full, f.others)


def test_step_discharge_releases_unassigned_first():
    f = _facts(12)
    aim = A.target(A.new('fac_valorsmark'), f.cohorts, FULL, ())
    over = aim[('c1', 'levy')] + 30
    a = A.form(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', over), 'screen', 'levy')
    a = A.assign(a, 'screen', 'c1', over - 10)                       # 10 are trained and in no unit, the rest stand in the unit
    cmds = A.step(a, 'discharge', f)
    assert cmds[0] == ('discharge', {'cohort': 'c1', 'troop_type': 'levy', 'count': 10}), "the unassigned go first"
    assert cmds[1][0] == 'assign' and cmds[1][1]['count'] == -20 and cmds[2] == ('discharge', {'cohort': 'c1', 'troop_type': 'levy', 'count': 20}), "then the unit's men are released and sent home"
    done = _fold(a, 'discharge', f)
    assert A.by_type(done, 'c1') == {'levy': aim[('c1', 'levy')]} and A.options(_q(done, f))['surplus'] is False and A.options(_q(a, f))['surplus'] is True
    gone = A.raised(A.new('fac_valorsmark'), 'c9', 'levy', 7)           # a cohort the actor may not levy: every trooper goes
    assert A.by_type(_fold(gone, 'discharge', f)) == {}, "a cohort outside the actor's levy is sent home whole"


def test_share_scales_each_count_rounding_up():
    f, half = _facts(11, 7), _facts(11, 7, share=Fraction(1, 2))
    a = A.new('fac_valorsmark')
    full = {(x['cohort'], x['troop_type']): x['count'] for _op, x in A.step(a, 'recruit', f)}
    got = {(x['cohort'], x['troop_type']): x['count'] for _op, x in A.step(a, 'recruit', half)}
    assert any(n % 2 for n in full.values()), "vacuous unless one count is odd (a half rounded up differs from a half rounded down)"
    assert got == {k: -(-n // 2) for k, n in full.items()}, "a Partial raises half of each count, rounded up"
    assert A.by_type(_fold(a, 'recruit', half), 'c1') == {t: n for (c, t), n in got.items() if c == 'c1'}
    assert A.by_type(_fold(a, "recruit", _facts(11, 7, share=0))) == {}, "a Failure raises nobody"


def test_a_record_without_doctrine_and_footing_validates_with_the_defaults():
    from engine.season.harness import military_menu
    a = A.new('fac_valorsmark')
    assert (a['doctrine'], a['footing']) == (A.DEFAULT_DOCTRINE, A.DEFAULT_FOOTING) and a == military_menu._empty_army('fac_valorsmark'), "the minted shape is the module's"
    bare = {k: v for k, v in a.items() if k not in ('doctrine', 'footing')}
    A.validate(bare)
    f = _facts(12)
    assert A.target(bare, f.cohorts, FULL, ()) == A.target(a, f.cohorts, FULL, ()), "a record without the keys is raised to the defaults"
    for bad in ({**a, 'doctrine': 'no_such_doctrine'}, {**a, 'footing': 'siege'}):
        with pytest.raises(ValueError):
            A.validate(bad)


# ----------------------------------------------------------------------------------- B22.24: the band and the four organising steps
def _drilled():
    """An army of one levy unit of 100 men and 60 more trained and waiting, two cohorts on it (the band tests' one subject)."""
    a = A.form(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', 160), 'screen', 'levy')
    return A.assign(a, 'screen', 'c1', 100)


def _by(record, op, band, **args):
    from engine.dice_engine.dice_engine import Degree
    return A.apply(_cmd(record, op, band=Degree[band], **args))


def test_the_organising_step_cuts_a_kind_into_units_none_past_the_ceiling():
    """W6 (v17 ARMY/1): `form` gives a kind as many units as `MAX_TROOPS_PER_UNIT` requires and `assign` fills none past it; what `UNIT_CAP` leaves no room for waits.
    THE FALSIFIER: one unit per kind puts 25,000 men in one unit of 25,000."""
    from modules.mass_battle.armies import UNIT_CAP
    from modules.mass_battle.config import MAX_TROOPS_PER_UNIT as CEILING

    def organise(a):
        for _ in range(5):                      # repeated success, as a commander would give the two orders season on season
            for op in ('form', 'assign', 'disband'):
                a = A.apply(_cmd(a, op))
        return a

    def sizes(a):
        return [sum(n for _c, n in sf['assigned']) for sf in a['units']]

    a = organise(A.raised(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', 10_000), 'c2', 'levy', 15_000))
    assert len(sizes(a)) >= 3 and max(sizes(a)) <= CEILING and sum(sizes(a)) == 25_000 and not a['trained'], sizes(a)
    assert min(sizes(a)) > CEILING // 2, ("the units are even, not two full and a remnant", sizes(a))
    huge = organise(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', CEILING * (UNIT_CAP + 3)))
    assert len(huge['units']) == UNIT_CAP and max(sizes(huge)) <= CEILING and sum(n for _c, _t, n in huge['trained']) == CEILING * 3, "what cannot be placed waits"
    # fewer men past a full unit than a unit can stand on wait: a unit of them would be disbanded and formed again without end
    over = organise(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', CEILING + 50))
    assert sizes(over) == [CEILING] and over['trained'] == (('c1', 'levy', 50),) and not A.step(over, 'form', None) and not A.step(over, 'disband', None), sizes(over)
    # the first unit of a kind too: a beaten army's last 60 men wait, where a unit of them was formed, filled and disbanded for ever
    rump = A.raised(A.new('fac_valorsmark'), 'c1', 'levy', 60)
    assert not A.step(rump, 'form', None) and A.step(A.raised(rump, 'c1', 'levy', 20), 'form', None), "the floor is where a unit stands, 80"
    # a unit that already holds absent men counts them against its room: they come back to it
    held = A.assign(A.form(A.raised(A.new('fac_valorsmark'), 'c1', 'levy', CEILING + 100), 'screen', 'levy'), 'screen', 'c1', CEILING)
    hurt = A.lose(held, 'screen', (('c1', 0, 400, 0, 0),), tick=1)
    back = organise(hurt)
    screen = next(sf for sf in back['units'] if sf['name'] == 'screen')
    assert sum(n for _c, n in screen['assigned']) + 400 <= CEILING, "the injured are owed their place"


def test_each_op_writes_the_record_its_band_names():
    """B22.24's table, one case per cell: a Partial moves half (rounded up), sends half of a disbanded unit's men home, and sets
    only one field of an order, the first that differs. The band makes nobody drilled (`ED-IN-0627`: a season's drill does). THE FALSIFIER: the `band` ignored reads the three bands as one record."""
    a = _drilled()
    forms = {b: _by(a, 'form', b, name='guard', troop_type='heavy_infantry') for b in ('OVERWHELMING', 'SUCCESS', 'PARTIAL')}
    assert {A_unit(forms[b], 'guard')['drill'] for b in forms} == {-1}, 'new men are raw at every band'
    # assign: 60 trained and waiting; a unit of 100 takes them all, or half, and 30 on 100 does not double it
    moved = {b: sum(n for _c, n in A_unit(_by(a, 'assign', b, name='screen', cohort='c1', count=60), 'screen')['assigned']) for b in ('OVERWHELMING', 'SUCCESS', 'PARTIAL')}
    assert moved == {'OVERWHELMING': 160, 'SUCCESS': 160, 'PARTIAL': 130}
    # disband: the unit's 100 men and 60 trained; a Partial returns half of the unit's men and sends half home
    gone = {b: _by(a, 'disband', b, name='screen') for b in ('OVERWHELMING', 'SUCCESS', 'PARTIAL')}
    assert [sum(n for _c, _t, n in gone[b]['trained']) for b in ('OVERWHELMING', 'SUCCESS', 'PARTIAL')] == [160, 160, 110] and all(not gone[b]['units'] for b in gone)
    # order: a Partial sets the first field that differs (the role) and leaves the rest (v17 ARMY/2)
    ordered = _by(a, 'order', 'PARTIAL', name='screen', role='Support', posture='hold', target='weakest')
    unit = A_unit(ordered, 'screen')
    assert (unit['role'], unit['posture'], unit['target']) == ('Support', None, None)
    full = A_unit(_by(a, 'order', 'SUCCESS', name='screen', role='Support', posture='hold', target='weakest'), 'screen')
    assert (full['role'], full['posture'], full['target']) == ('Support', 'hold', 'weakest')
    assert len({str(gone[b]) for b in gone}) == 2, "the band reaches the record"


def A_unit(record, name):
    return next(sf for sf in record['units'] if sf['name'] == name)


def test_a_units_drill_is_added_to_its_kinds_discipline_floor_one():
    """`drill` reaches the built unit as so much more or less Discipline, never below 1. THE FALSIFIER: the field not passed to `UnitRow` builds the units alike."""
    from modules.mass_battle.orderofbattle import build_unit
    from modules.mass_battle.troop_types.registry import stats_for

    def built(kind, drill):
        a = A.assign(A.form(A.raised(A.new('f'), 'c1', kind, 400), 'line', kind), 'line', 'c1', 400)
        return build_unit(A.to_order_of_battle({**a, 'units': (dict(a['units'][0], drill=drill),)}), 'x', 'A', morale_start=6).units[0].eff_discipline
    base = stats_for('heavy_infantry')['discipline']
    assert [built('heavy_infantry', d) for d in (-1, 0, 1)] == [base - 1, base, base + 1] and base > 1
    assert stats_for('levy')['discipline'] == 1 and [built('levy', d) for d in (-1, 0, 1)] == [1, 1, 2], 'the floor is 1'


def test_a_season_or_a_battle_drills_a_unit_a_step_and_new_men_cost_it_one():
    """`ED-IN-0627`, on the record: heavy foot start raw and levy as raised; a season's drill adds a step, one a season, up to trained; a battle fought lifts raw men one step and nobody past `as raised`; when a third of the unit is new since its last
    drill, whether they came at once or a few at a time, it drops a step, never below where its kind starts; the dead cost it nothing. THE FALSIFIER: a second step in one season, or new men who cost nothing."""
    def unit(kind, men=300):
        return A.assign(A.form(A.raised(A.new('f'), 'c1', kind, 1000), 'u', kind), 'u', 'c1', men)
    at = lambda r: A_unit(r, 'u').get('drill', 0)
    foot, levy = unit('heavy_infantry'), unit('levy')
    assert (at(foot), at(levy)) == (-1, 0)
    seasons = [foot]
    for tick in (1, 1, 2, 3):
        seasons.append(A.drill(seasons[-1], 'u', tick))
    assert [at(r) for r in seasons] == [-1, 0, 0, 1, 1], 'one step a season, up to trained'
    fought = A.lose(foot, 'u', (('c1', 100, 0, 0, 0),), 1, None, True)
    assert at(fought) == 0 and at(A.drill(fought, 'u', 1)) == 0, 'the battle was that season\'s drill'
    assert at(A.lose(fought, 'u', (('c1', 50, 0, 0, 0),), 2, None, True)) == 0, 'a battle trains nobody'
    assert at(A.lose(seasons[-1], 'u', (('c1', 100, 0, 0, 0),), 4, None, True)) == 1, 'the dead cost it nothing'
    trained = seasons[-1]                                                                           # 300 men
    assert at(A.assign(trained, 'u', 'c1', 100)) == 1 and at(A.assign(trained, 'u', 'c1', 150)) == 0          # 100 of 400; 150 of 450
    assert at(A.assign(A.assign(trained, 'u', 'c1', 75), 'u', 'c1', 75)) == 0, 'a few at a time are as new'
    assert at(A.assign(A.drill(A.assign(trained, 'u', 'c1', 100), 'u', 9), 'u', 'c1', 100)) == 1, 'men who have drilled are new no longer'
    assert at(A.assign(A.release(A.assign(trained, 'u', 'c1', 100), 'u', 'c1', 100), 'u', 'c1', 1)) == 1, 'new men who have left are counted no longer'
    raised = A.assign(seasons[1], 'u', 'c1', 60)
    assert at(raised) == 0 and A_unit(raised, 'u')['new'] == 60 and A_unit(A.lose(raised, 'u', (('c1', 180, 0, 0, 0),), 9), 'u')['new'] == 30, 'nor of a unit no better than as raised'
    hurt = A.lose(trained, 'u', (('c1', 0, 240, 0, 0),), 9)
    assert at(A.assign(hurt, 'u', 'c1', 30)) == 1, 'the wounded who will come back are still its men'
    assert at(A.assign(levy, 'u', 'c1', 600)) == 0, 'a levy goes no lower'
    A.validate(A.assign(trained, 'u', 'c1', 100))


def test_drilled_levies_win_more_often_than_undrilled():
    """Game-state, lane mass_battle, ~10 s: 1,000 levy a season's drill better than 1,000 others beat them clearly more often than not. n 100, the sides changed over. THE FALSIFIER: drill that wins nothing."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.hierarchy.units import Army
    from modules.mass_battle.orchestration import run_battle
    from modules.mass_battle.orderofbattle import build_unit
    raised = A.assign(A.form(A.raised(A.new('f'), 'c1', 'levy', 1000), 'line', 'levy'), 'line', 'c1', 1000)
    drilled, won, lost = A.drill(raised, 'line', 1), 0, 0
    for seed in range(100):
        first, second = (drilled, raised) if seed % 2 else (raised, drilled)
        with rngsource.using(draw.seeded(draw.H2('drill', seed))):
            winner = run_battle(build_unit(A.to_order_of_battle(first), 'x', 'A', morale_start=5), build_unit(A.to_order_of_battle(second), 'y', 'B', morale_start=5), max_ticks=108)['winner']
        won, lost = won + (winner == 'BA'[seed % 2]), lost + (winner == 'AB'[seed % 2])
    print(f'drilled levies v undrilled, of 100: won {won}, lost {lost}')
    assert won > 1.5 * lost and won + lost > 50, (won, lost)

def test_a_spoken_assign_never_takes_a_unit_past_the_ceiling():
    """PREMISE-CHECK 2026-12-24: a spoken `assign` put 15,000 men in one unit and the battle then refused the whole field
    (`SCALE-GAP`). The unit's absent count against its places, so returning injured cannot take it past either."""
    r = A.form(A.raised(A.new('fac_x'), 'c1', 'levy', MAX_TROOPS_PER_UNIT + 5_000), 'a', 'levy')
    with pytest.raises(ValueError):
        A.assign(r, 'a', 'c1', MAX_TROOPS_PER_UNIT + 1)
    full = A.assign(r, 'a', 'c1', MAX_TROOPS_PER_UNIT)                                    # control: the ceiling itself is taken
    hurt = A.lose(full, 'a', (('c1', 0, 4_000, 0, 0),), tick=0)
    with pytest.raises(ValueError):
        A.assign(hurt, 'a', 'c1', 4_000)                                                  # the injured come back to those places
    back = A.restore(hurt, 'a', 'c1', 'injured', 4_000, tick=0)
    assert sum(n for _c, n in back['units'][0]['assigned']) == MAX_TROOPS_PER_UNIT
