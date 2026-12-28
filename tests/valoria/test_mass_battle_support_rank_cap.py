"""MB-07, J-18 (A): cap the depth support stack at the ranks a troop type's weapon reaches.

The uncapped stack counts every rank behind the contact rank — 1.0, 0.7, 0.5, then 0.3 at EVERY depth
with no cutoff — so of two forces of EQUAL troops the deeper one keeps adding pool from ranks its weapons
could never bring to bear. `registry.support_weight` is the single owner of a rank's weight; with
`MB_SUPPORT_RANK_CAP` ON, a rank past `support_ranks_for(troop_type)` weighs 0.

SHIPPED ON (MB-07r, J-18 (A)): the flag's default flipped when `POOL_QUALITY_SCALE` was recalibrated so the
capped bat.py battery finishes inside the golden gate's timeout (config.py at the flag). Every assertion
here still sets the flag explicitly, and the OFF control reproduces the uncapped stack to the last float
digit, so the flip moved no number that the OFF arm reads.

The forces: a tier-4 Line (7 files x 5 ranks) and a tier-4 Column (5 files x 7 ranks) — 35 cells and the
same 800 troops each, so the only difference is depth. Contact is each force's front rank (orig row 0).
"""
import os

import pytest

import modules.mass_battle.config as C
from modules.mass_battle.troop_types.registry import support_ranks_for, support_weight
from modules.mass_battle.core.exchange import _support_at, ranks_behind
from modules.mass_battle.hierarchy.units import Unit

from .test_reach_weapon_class import _charge_vs_brace, _standing, field_path  # noqa: F401  (fixture re-export)
from engine.dice_engine import draw

def _engaged(atom, front):
    """The men `atom` brings to bear on a contact of its cells `front`: theirs, and the weight of those who back them, as the contact draw reads it."""
    return sum(atom.cell_troops[c] + sum(m * _support_at(d, atom.troop_type, atom.in_hand) for d, m in behind)
               for c, behind in ranks_behind(atom, front).items())


_TYPES = ('infantry', 'heavy_infantry', 'pike', 'cavalry')
_SHAPES = ('Line', 'Column')

# Measured on the pre-MB-07 tree (HEAD bec707aa, Python 3.11.17): full engaged troops and the share
# carried by ranks past each type's cap. Identical for every type uncapped (troop_type was not read).
_UNCAPPED_FULL = {'Line': 560.0000000000002, 'Column': 468.5714285714283}
_UNCAPPED_BEYOND = {
    ('infantry', 'Line'): 240.00000000000028, ('infantry', 'Column'): 239.99999999999974,
    ('heavy_infantry', 'Line'): 128.00000000000028, ('heavy_infantry', 'Column'): 159.99999999999977,
    ('pike', 'Line'): 48.00000000000023, ('pike', 'Column'): 102.85714285714266,
    ('cavalry', 'Line'): 128.00000000000028, ('cavalry', 'Column'): 159.99999999999977,
}


def _force(troop_type, shape):
    """A fresh tier-4 subunit and its front-rank contact cells (ids: the starting formation's rank 0)."""
    atom = Unit.of_type(troop_type, shape, 4, (10, 20))
    front = {cid for cid in atom.cell_ids() if cid[0] == 0}
    assert front, f"{troop_type}/{shape}: no front-rank contact cells resolved"
    return atom, front


_cap = support_ranks_for


def _pool(troop_type, shape):
    """(full engaged troops, the share carried by ranks past the cap, troops removed to measure it)."""
    atom, front = _force(troop_type, shape)
    full = _engaged(atom, front)
    removed = 0.0
    for pid in list(atom.cell_troops):
        if pid[0] > _cap(troop_type):           # depth behind contact rank 0 == orig row
            removed += atom.cell_troops[pid]
            atom.cell_troops[pid] = 0.0
    return full, full - _engaged(atom, front), removed


@pytest.fixture
def capped(monkeypatch):
    """The cap ON. Read at call time by registry.support_weight, so no module reload."""
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', True)


@pytest.fixture
def uncapped(monkeypatch):
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', False)


# ── the shipped default ───────────────────────────────────────────────────────────────────────────

def test_shipped_default_is_on():
    if 'MB_SUPPORT_RANK_CAP' in os.environ:
        pytest.skip("ambient MB_SUPPORT_RANK_CAP — the shipped-default arm cannot be observed here")
    assert C.MB_SUPPORT_RANK_CAP is True, "the cap ships ON since MB-07r"


def test_off_control_is_the_uncapped_stack_exactly(uncapped):
    for tt in _TYPES + (None, 'no_such_type'):
        for d in range(1, 12):
            assert support_weight(d, tt) == C.SUPPORT_WEIGHTS.get(d, C.SUPPORT_WEIGHT_FLOOR), (tt, d)
    checked = 0
    for tt in _TYPES:
        for shape in _SHAPES:
            full, beyond, _ = _pool(tt, shape)
            assert full == pytest.approx(_UNCAPPED_FULL[shape], rel=1e-12), (tt, shape, repr(full))
            assert beyond == pytest.approx(_UNCAPPED_BEYOND[(tt, shape)], rel=1e-12), (tt, shape, repr(beyond))
            checked += 1
    assert checked == 8


# ── the falsifier ─────────────────────────────────────────────────────────────────────────────────

def test_equal_forces_have_equal_troops_and_differ_only_in_depth():
    for tt in _TYPES:
        line, _ = _force(tt, 'Line')
        col, _ = _force(tt, 'Column')
        assert line.cur_troops == col.cur_troops, tt
        assert len({p[0] for p in line.cell_troops}) == 5
        assert len({p[0] for p in col.cell_troops}) == 7


def test_control_deep_and_shallow_differ_beyond_the_cap(uncapped):
    """RED premise: uncapped, the ranks past the weapon DO add pool, and depth alone decides how much."""
    differ = 0
    for tt in _TYPES:
        line = _pool(tt, 'Line')[1]
        col = _pool(tt, 'Column')[1]
        assert line > 0.0 and col > 0.0, f"{tt}: uncapped stack added nothing past the cap"
        if abs(col - line) > 1e-6:
            differ += 1
    # infantry (cap 1) ties up to float rounding: 7 files x (0.7+0.5+0.3) == 5 files x (0.7+0.5+0.3x3)
    assert differ == 3, f"{differ} troop types differ beyond the cap uncapped, expected 3"


def test_capped_ranks_past_the_cap_add_nothing_to_the_pool(capped):
    """GREEN with the cap ON. Planted: remove every rank past the weapon's reach; the pool is unchanged."""
    checked = 0
    for tt in _TYPES:
        for shape in _SHAPES:
            _, beyond, removed = _pool(tt, shape)
            assert removed > 0, f"{tt}/{shape}: nothing past cap {_cap(tt)} to remove — vacuous"
            assert beyond == 0.0, f"{tt}/{shape}: ranks past cap {_cap(tt)} still add {beyond} to the pool"
            checked += 1
    assert checked == len(_TYPES) * len(_SHAPES)


def test_capped_ranks_within_the_cap_still_count(capped):
    for tt in _TYPES:
        cap = _cap(tt)
        assert cap >= 1
        for d in range(1, cap + 1):
            assert support_weight(d, tt) == C.SUPPORT_WEIGHTS.get(d, C.SUPPORT_WEIGHT_FLOOR), (tt, d)
        assert support_weight(cap + 1, tt) == 0.0, tt


def test_table_follows_the_weapon_classes():
    """P-DEC-1 weapon classes: non-pole 1 < pole/lance 2 < pike 3; unmapped = non-pole."""
    assert _cap('infantry') < _cap('heavy_infantry') < _cap('pike')
    assert _cap('heavy_infantry') == _cap('cavalry')
    assert _cap('no_such_type') == _cap('infantry') == 1
    # derived from the primary arm's class, so EVERY troop row is covered and a class edit moves its rank
    from modules.mass_battle.troop_types import table
    from modules.mass_battle.troop_types.registry import reach_for
    expect = {0.1: 1, 0.2: 2, 0.3: 3}
    rows = table.troop_types()
    assert len(rows) == 20      # 12 + spearmen, skirmishers, light_cavalry (ED-IN-0306) + armoured_foot, hammermen, pikes_with_swords, archers_with_spears, archers_with_swords
    assert {t: _cap(t) for t in rows} == {t: expect[reach_for(t)] for t in rows}


# ── what the cap does to play (measured, Python 3.11.18, POOL_QUALITY_SCALE 0.8) ─────────────────────────────────────────

@pytest.mark.slow
def test_capped_pike_out_retains_heavy_after_repelling_a_charge(field_path, monkeypatch):
    """The braced matchup rows (pike, heavy infantry: both reach the lance's 0.2 or past it) repel the charge, so in BOTH arms
    the braced pike and the braced heavy line keep more men than the braced levy line, by more than the seed noise (0.02). The
    cap's own effect on the fight is read off the levy-v-levy standing pair, which no matchup row touches: its retention rises
    with the cap ON (0.899 -> 0.939 for the first line at the 12 seeds of `_standing`). The cap reaches the fight through
    `registry.support_weight` -> `contact_draw`'s support; the per-type ordering of pike over heavy is not pinned (the pool that
    gave it one was deleted at B19.12)."""
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', False)
    pike0, heavy0, levy0 = (_charge_vs_brace(t) for t in ('pike', 'heavy_infantry', 'levy'))
    assert pike0 > levy0 + 0.02 and heavy0 > levy0 + 0.02, (pike0, heavy0, levy0)
    ll_off = _standing('levy', 'levy')
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', True)
    pike, heavy, levy = (_charge_vs_brace(t) for t in ('pike', 'heavy_infantry', 'levy'))
    assert pike > levy + 0.02 and heavy > levy + 0.02, (pike, heavy, levy)
    ll_on = _standing('levy', 'levy')
    assert ll_on[0] > ll_off[0], (ll_off, ll_on)


@pytest.mark.slow
def test_capped_pike_outfights_levy_in_standing_melee(field_path, monkeypatch):
    """With the cap ON the pike side (3 ranks) out-retains the levy side (1 rank) on either side of the field (pike-v-levy and
    levy-v-pike), and the cap is what the fight reads: levy-v-levy retention RISES with the cap ON, for both lines (measured
    0.899/0.9106 off, 0.9394/0.9413 on: the third-rank support the cap zeroes no longer lifts the deeper line's pool, so both
    keep more men). The rise is asserted, not the numbers; the cap-OFF equality of the three pairs held only while the old pool
    ignored the troop row (deleted at B19.12)."""
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', False)
    ll_off = _standing('levy', 'levy')
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', True)
    pl, lp, ll = _standing('pike', 'levy'), _standing('levy', 'pike'), _standing('levy', 'levy')
    assert pl[0] > pl[1] and lp[1] > lp[0], (pl, lp)
    assert ll[0] > ll_off[0] and ll[1] > ll_off[1], (ll_off, ll)


# ── MB-07r: the cap reaches the season's own entry ───────────────────────────────────────────────

def _engaged_by_resolve_field(monkeypatch, weight):
    """The troops `resolve_field` would bring to bear on contact for a headcount side of `weight`: the Army it builds
    is captured at `_run_and_grade` (no battle is fought), and its one subunit is read through the same
    `ranks_behind` the contact draw uses, with the front rank (orig row 0) as the contact. Returns (troops, engaged, ranks)."""
    from engine.season.queries.inputs import MassBattleInput
    from engine.season.tests._field_outcomes import SCALE
    from modules.mass_battle import massbattle

    seen = []
    monkeypatch.setattr(massbattle, '_run_and_grade', lambda unit_a, unit_b, *a, **k: seen.append(unit_a) or {})
    massbattle.resolve_field(MassBattleInput(
        weights=((weight,), (10,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,
        geography={}, condition_scale=SCALE), draw.seeded(draw.H2("test_mass_battle_support_rank_cap", 1)))
    assert len(seen) == 1
    atom = seen[0].units[0]
    ids = atom.cell_ids()
    front = {cid for cid in ids if cid[0] == 0}
    assert front
    return atom.cur_troops, _engaged(atom, front), len({cid[0] for cid in ids})


def test_resolve_field_at_3000_troops_engages_every_trooper_the_cap_never_binds(monkeypatch):
    """B17.16: a side of weight 9 is 9,000 troops (`under_arms_cap`, 1,000 a weight), cut into three units of 3,000 (`massbattle._cut`), and
    the first of them is the unit read. At the shipped deployment 3000 troops are 60 cells of 50 in 30 files by 2 ranks: the depth is
    1 + `support_ranks_for('infantry')`, the contact rank and the one rank the weapon reaches, so no rank past the cap exists to be
    zeroed and the cap does not bind: the line engages all 3000 with the cap OFF and ON alike. (Before B19.12 the line was 30
    cells of 100 in 5 ranks, engaging 2100 uncapped and 1200 capped.) The depth is read off the oriented cells, not assumed."""
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', False)
    troops_off, engaged_off, ranks_off = _engaged_by_resolve_field(monkeypatch, 9)
    monkeypatch.setattr(C, 'MB_SUPPORT_RANK_CAP', True)
    troops_on, engaged_on, ranks_on = _engaged_by_resolve_field(monkeypatch, 9)
    assert troops_off == troops_on == 3000.0
    assert ranks_off == ranks_on == 1 + support_ranks_for('infantry'), (ranks_off, ranks_on)
    assert engaged_off == engaged_on == 3000.0, (engaged_off, engaged_on)
