"""B19.56 (`16_PESSIMIST_MB_rout_has_two_exits` step 3): who may pursue is read from the troop registry.

`orchestration.may_pursue` is the one owner of that predicate: a unit pursues if its troop type is mounted
(`registry.is_mounted`) or it carries the `pursue` instruction. `Army.speed` is not read.
"""

import math

import pytest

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


# ─── B19.58: the rout's two exits run at the end of `run_battle` (16_PESSIMIST_MB_rout_has_two_exits steps 1, 2, 4) ─────────────────────────────────
# A FIELD here is a MIRROR (the same one-unit army both sides) in which one side's will is gone: its morale is 0, so it breaks on the first tick
# and the field ends in a rout. The cheapest field that does: a natural 18-tick mirror of foot loses about 5% a side and does not break (measured:
# 0 of 12 mirrors of `infantry`), so waiting for one would cost minutes a test. The side that breaks alternates with the seed; both armies carry
# the default commander (`COMMAND_DEFAULT`), so each routed side rolls its rally.

_FIELDS = 200


def _gap(a, b):
    """The distance between the nearest two places of the two bodies."""
    return min(math.dist(p, q) for p in a.cells_float() for q in b.cells_float())


def _in_reach(a, b, gap=4.0):
    """The two armies brought `gap` apart: at four, horse reach a runner and foot cannot fight before one side breaks; foot told to chase catch only whom they touch (one)."""
    rows = lambda x: [r for u in x.units for r, _c in u.cells_float()]
    step = min(rows(a)) - max(rows(b)) - gap
    for u in b.units:
        u.translate(step, 0)
    return a, b


def _mirror(k, troop_type, instructions=None):
    """One mirror field, the side `k % 2` routed from the first tick: `(ran, loser, winner)` after `run_battle`."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    spec = {'troop_type': troop_type, 'shape': 'Line', 'tier': 3}
    if instructions is not None:
        spec['instructions'] = tuple(instructions)
    a, b = _in_reach(build_army([dict(spec)], 'A', 'A'), build_army([dict(spec)], 'B', 'B'), 4.0 if instructions is None else 1.0)
    loser, winner = (a, b) if k % 2 == 0 else (b, a)
    _break_will(loser)
    with rngsource.using(draw.seeded(draw.H2('b19_58', k))):
        ran = _orch.run_battle(a, b)
    return ran, loser, winner


def _break_will(army):
    """The army's morale to 0: the unit pool, and every unit that carries its own (a built unit does)."""
    army.set_morale(0.0)
    for atom in army.units:
        if atom.morale is not None:
            atom.set_morale(0.0)


_RUNS = {}


def _runs(label, troop_type, instructions=None):
    """The `_FIELDS` mirror fields of one composition, cached: a row per field for its routed side."""
    if label not in _RUNS:
        rows = []
        for k in range(_FIELDS):
            ran, loser, winner = _mirror(k, troop_type, instructions)
            side, other = ('a', 'b') if loser.faction == 'A' else ('b', 'a')
            rows.append({'rallied': ran[f'{side}_rallied'], 'out': ran[f'{side}_rallied'] or loser.routed,
                         'pursuit': ran[f'{side}_pursuit_loss'], 'other_pursuit': ran[f'{other}_pursuit_loss'],
                         'lost': 1.0 - loser.hp / loser.hp_max, 'winner': ran['winner'], 'loser_side': loser.faction})
        _RUNS[label] = rows
    return _RUNS[label]


def _checked(rows):
    """The fields that ended in a rout: the routed side is out (routed, or rallied) and the other side is the winner."""
    return sum(1 for r in rows if r['out'] and r['winner'] == ('B' if r['loser_side'] == 'A' else 'A'))


def test_rallied_in_some_not_all():
    """B19.58 gate 1 (`16_PESSIMIST_MB_rout_has_two_exits`): over 200 mirror fields that end in a rout, the routed side is rallied in some and not in
    all (both counts above zero); a rallied side is still the field's loser (`winner` is the other side's) with its `routed` cleared and its morale
    one step above zero. Game state: the armies after `run_battle` and the dict it returns. Lane: mass_battle. Runtime: seconds."""
    rows = _runs('heavy', 'heavy_infantry')
    checked = _checked(rows)
    rallied = sum(r['rallied'] for r in rows)
    print(f"\nB19.58 rally over {len(rows)} routed mirror fields (heavy_infantry): rallied {rallied}, not rallied {len(rows) - rallied}")
    assert checked >= 200, f'only {checked} of {len(rows)} fields ended in one side out'
    assert 0 < rallied < len(rows), (rallied, len(rows))
    for k in range(40):
        ran, loser, _w = _mirror(k, 'heavy_infantry')
        if ran['a_rallied'] or ran['b_rallied']:
            assert loser.rallied and not loser.routed and all(not u.routed for u in loser.units), 'routed clears, on the units too'
            assert loser.units[0].eff_morale == _orch.RALLIED_MORALE, 'morale is one step above zero, not its start'
            break
    else:
        raise AssertionError('no rallied field in the first 40 to read the cleared state off')


def test_cavalry_pursues_infantry_without_pursue_role_does_not():
    """B19.58 gate 2: over 200 mirror fields that end in a rout, a winner holding a cavalry unit inflicts `pursuit_loss > 0` in some fields and 0 in
    some; a winner of heavy infantry with no `Pursue` role inflicts 0 in all; the same infantry given what the `Pursue` role hands out
    (`ROLE_SPEC['Pursue']['instructions']`, no menu change) inflicts more than 0 in some. A side that rallied is not pursued (0). Falsifier: heavy
    foot that is ever chased with no instruction, or cavalry that never is. Game state: the dict `run_battle` returns. Lane: mass_battle."""
    from modules.mass_battle.config import ROLE_SPEC
    pursue = tuple(ROLE_SPEC['Pursue']['instructions'])
    assert 'pursue' in pursue, 'the Pursue role hands out its keyword'
    cav, foot, role = _runs('cav', 'cavalry'), _runs('heavy', 'heavy_infantry'), _runs('heavy_role', 'heavy_infantry', pursue)
    for name, rows in (('cavalry', cav), ('heavy_infantry', foot), ('heavy_infantry + Pursue', role)):
        chased = [r['pursuit'] for r in rows if r['pursuit'] > 0]
        print(f"B19.58 {name}: pursuit_loss > 0 in {len(chased)} of {len(rows)} fields, rallied {sum(r['rallied'] for r in rows)}, "
              f"mean men felled when felled {sum(chased) / max(1, len(chased)):.2f} (of 400)")
        assert _checked(rows) >= 200
    assert any(r['pursuit'] > 0 for r in cav) and any(r['pursuit'] == 0 for r in cav)
    assert all(r['pursuit'] == 0 for r in foot), 'heavy foot with no Pursue role chases nobody'
    assert any(r['pursuit'] > 0 for r in role) and any(r['pursuit'] == 0 for r in role)
    assert all(r['pursuit'] == 0 for r in cav + role if r['rallied']), 'a rallied side is not pursued'
    assert all(r['other_pursuit'] == 0 for r in cav + foot + role), 'only the routed side is chased'


def test_pursued_loser_loses_more_than_unpursued():
    """B19.58 gate 3: over 200 mirror fields that end in a rout, the mean loss of a loser that did not rally and was chased (the winner holds cavalry)
    exceeds that of one that was not chased (the same seeds, heavy foot with no `Pursue` role, which never chases). The fields are mirrors of one
    tick, so the fight takes next to nothing from either and the chase is what is left. Game state: the armies after `run_battle`. Lane: mass_battle."""
    cav, foot = _runs('cav', 'cavalry'), _runs('heavy', 'heavy_infantry')
    pursued = [r['lost'] for r in cav if not r['rallied']]
    unpursued = [r['lost'] for r in foot if not r['rallied']]
    mean = lambda xs: sum(xs) / len(xs)
    print(f"\nB19.58 loser's loss, unrallied: chased by cavalry {mean(pursued):.5f} (n {len(pursued)}), not chased {mean(unpursued):.5f} (n {len(unpursued)})")
    assert _checked(cav) >= 200 and _checked(foot) >= 200
    assert mean(pursued) > mean(unpursued)


def test_rally_and_pursuit_draws_are_keyed_by_purpose():
    """B19.58 (A-30): the rally and each chase are draws keyed by the field's key, the tick, the side and their purpose, so the same field and side give
    the same draw whatever else ran. Over 60 fields the same seed is fought twice, the second after the stream is burned of seven draws (the engine's
    own stream moves, a keyed draw does not): the rally and the chase's men are equal; and the chase's key differs by side, tick, bout and unit slot."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.core.contact_draw import pursuit_z

    def fight(k, burn):
        a, b = _in_reach(*(build_army([{'troop_type': 'cavalry', 'shape': 'Line', 'tier': 3}], f, f) for f in 'AB'))
        _break_will((a, b)[k % 2])
        rng = draw.seeded(draw.H2('b19_58_keyed', k))
        for _ in range(burn):
            rng.random()
        with rngsource.using(rng):
            ran = _orch.run_battle(a, b)
        return ran['a_rallied'], ran['b_rallied'], ran['a_pursuit_loss'], ran['b_pursuit_loss']
    checked = chased = 0
    for k in range(60):
        plain, burned = fight(k, 0), fight(k, 7)
        assert plain == burned, (k, plain, burned)
        checked += 1
        chased += plain[2] > 0 or plain[3] > 0
    assert checked >= 60 and chased >= 1, 'the comparison must cover a chase, or it compares two zeros'
    with rngsource.using(draw.seeded(draw.H2('b19_58_keys', 1))):
        z = pursuit_z(1, 5, 'B', 0)
        assert pursuit_z(1, 5, 'B', 0) == z, 'one key, one draw'
        assert len({z, pursuit_z(1, 5, 'A', 0), pursuit_z(1, 6, 'B', 0), pursuit_z(2, 5, 'B', 0), pursuit_z(1, 5, 'B', 1)}) == 5


# ─── B19.60: the captured share (26_MASS_BATTLE_rout_pursuit_and_giving_ground section 4) ───────────────────────────────────────────────────────────────

def test_captured_share_varies_across_routed_fields(monkeypatch):
    """B19.60 gate 5, first half: over 200 mirror fields that end in a rout, with a winner of cavalry (mounted pursuit) and `stand.arm` as shipped (`on`), the
    part chased holds men captured alive in some fields and none in others (the draw is the pursuer's Discipline pool against obstacle 2, graded on the one
    ladder, so the share is one of the four data values); never more than it lost to the chase; each captured field's draw is traced (`kind='captured'`);
    and `_person_namer` carries the unit's captured share onto its `PartOutcome`. CONTROL, `stand.arm` `off` on the same seeds: nothing is captured in any
    of them. Falsifier: a captured count at one value at every seed. Game state: the armies after `run_battle`. Lane: mass_battle. Runtime: seconds."""
    from modules.mass_battle import config as _cfg
    from modules.mass_battle.massbattle import _person_namer
    from modules.mass_battle.resolution import tracing
    shares = {0.0, 0.25, 0.5, 0.75}

    def fields():
        out = []
        for k in range(_FIELDS):
            ran, loser, winner = _mirror(k, 'cavalry')
            side = 'a' if loser.faction == 'A' else 'b'
            out.append({'out': ran[f'{side}_rallied'] or loser.routed, 'won': ran['winner'] == ('B' if loser.faction == 'A' else 'A'),
                        'lost': sum(u.pursuit_lost for u in loser.units), 'captured': sum(u.captured_men for u in loser.units), 'loser': loser})
        return out

    with monkeypatch.context() as control:
        control.setitem(_cfg.STAND, 'arm', 'off')
        off = fields()
    on = fields()
    checked = sum(1 for r in on if r['out'] and r['won'])
    chased = [r for r in on if r['lost'] > 0]
    some, none = [r for r in chased if r['captured'] > 0], [r for r in chased if r['captured'] == 0]
    print(f"\nB19.60 over {len(on)} routed mirror fields (cavalry pursuit, arm on): chased {len(chased)}, captured above zero {len(some)}, zero {len(none)}; "
          f"mean captured of the men felled, when captured {sum(r['captured'] / r['lost'] for r in some) / max(1, len(some)):.3f}; arm off: "
          f"captured above zero in {sum(1 for r in off if r['captured'] > 0)} of {len(off)}")
    assert checked >= 200, f'only {checked} of {len(on)} fields ended in one side out'
    assert some and none, (len(some), len(none))
    assert all(r['captured'] == 0 for r in off), 'at `stand.arm: off` nothing is captured'
    assert all(any(abs(r['captured'] / r['lost'] - s) < 1e-9 for s in shares) for r in chased), 'one routed unit, one of the four shares'
    assert all(r['captured'] <= r['lost'] + 1e-9 for r in on), 'no more captured than the chase felled'
    sample = some[0]['loser']
    parts, _credit = _person_namer(['p0'], [0])(sample, 1000)
    assert parts[0].captured == sample.units[0].captured_men / sample.units[0].pursuit_lost > 0, parts
    for k in range(_FIELDS):
        with tracing() as events:
            _mirror(k, 'cavalry')
        if any(e.get('kind') == 'captured' for e in events):
            break
    else:
        raise AssertionError('no field traced a captured draw')


# ─── B19.64: the chase's casualties are the contact draw under the `pursuit` row (MBA-04 step 5) ──────────────────────────────────────────────────────

def _chase_fields(fleer, n=_FIELDS, tier=3):
    """`n` chases that ran (the routed side did not rally), by `rout_exits` on fresh armies: a cavalry winner, a routed `fleer`. Rows
    `(men the winner lost to the chase, men the loser lost to it, winner, loser)`."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    rows = []
    for k in range(5 * n):
        win = build_army([{'troop_type': 'cavalry', 'shape': 'Line', 'tier': tier}], 'A', 'A')
        run = build_army([{'troop_type': fleer, 'shape': 'Line', 'tier': tier}], 'B', 'B')
        hp0, men0 = win.hp, [a.cur_troops for a in win.units]
        run.routed = True
        for atom in run.units:
            atom.routed = True
        with rngsource.using(draw.seeded(draw.H2('b19_64', k))):
            _lost_win, lost_run = _orch.rout_exits(win, run, 1 + k)
        if run.rallied:
            continue
        rows.append(((hp0 - win.hp) + sum(m - a.cur_troops for m, a in zip(men0, win.units)), lost_run, win, run))
        if len(rows) == n:
            break
    return rows


def _chase_vectors(monkeypatch, fleer, ticks, tier=4):
    """`[(vector, men felled)]` of `ticks` chases of a routed `fleer` army by a cavalry army, the vector read off the contact draw `pursuit_damage` calls."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    import modules.mass_battle.core.contact_draw as _cd
    seen, real = [], _cd.contact_casualties
    with monkeypatch.context() as spy:
        spy.setattr(_cd, 'contact_casualties', lambda vec, tbl, z: (seen.append(vec), real(vec, tbl, z))[1])
        win = build_army([{'troop_type': 'cavalry', 'shape': 'Line', 'tier': tier}], 'A', 'A')
        run = build_army([{'troop_type': fleer, 'shape': 'Line', 'tier': tier}], 'B', 'B')
        run.routed = True
        with rngsource.using(draw.seeded(draw.H2('b19_64_vec', 0))):
            felled = [_cd.pursuit_damage(win, win.units[0], run, tick=t) for t in range(ticks)]
    assert len(seen) == ticks, 'every chase drew once'
    return list(zip(seen, felled))


def test_chase_casualties_are_the_contact_draw_under_the_pursuit_row(monkeypatch):
    """B19.64 (MBA-04 step 5): a chase's casualties are the contact draw on the routing unit's vector, under the `pursuit` matchup row. Over 200
    chases the pursuer loses nobody and no hp; the routing unit's mean is `mu` of the vector `pursuit_damage` drew on within 1% (a vector with
    `mu >= 5`, the form of `test_contact_draw_mean_equals_mu_above_five`); a planted `pursuit` row with `exposure_d: 0.0` fells nobody in any of
    200 chases, one with `exposure_d` halved and `levels_d` -2 draws on a smaller `mu` (the row is read, not copied); and the chase moves with the
    routing unit's armour (MBA-04 falsifier (e): a chase whose casualties do not move with armour is a second law). CONTROL: the shipped row fells
    men in some of the same chases. Game state: the armies after `rout_exits`, the vector the draw read. Lane: mass_battle. Runtime: seconds."""
    import copy
    from modules.mass_battle.core import contact_draw as _cd, contact_table
    from modules.mass_battle.troop_types import table
    shipped = _chase_fields('levy')
    checked = len(shipped)
    assert checked >= 200, f'only {checked} chases ran'
    assert all(lost_win == 0 for lost_win, _lr, _w, _r in shipped), 'the pursuer takes no casualties from the chase'
    assert all(w.units[0].pursuit_lost == 0 for _a, _b, w, _r in shipped), 'the pursuer carries no pursuit loss'
    assert any(lost_run > 0 for _a, lost_run, _w, _r in shipped), 'control: the shipped row fells men'

    doc = copy.deepcopy(table._data())
    row = next(r for r in doc['matchups'] if (r['a'], r['d'], r['situation']) == ('*', '*', 'pursuit'))
    row['first_tick']['exposure_d'] = 0.0
    with monkeypatch.context() as plant:
        plant.setattr(table, '_data', lambda: doc)
        none = _chase_fields('levy')
    assert len(none) >= 200
    assert all(lost_run == 0 and all(u.pursuit_lost == 0 for u in r.units) for _a, lost_run, _w, r in none), 'exposure_d 0.0: no field loses a man'
    checked += len(none)

    vecs = _chase_vectors(monkeypatch, 'levy', 4000)
    mu = _cd.contact_mu_var(vecs[0][0], contact_table)[0]
    assert len({_cd.contact_mu_var(v, contact_table)[0] for v, _m in vecs}) == 1 and mu >= 5.0, mu
    got = sum(m for _v, m in vecs) / len(vecs)
    print(f"\nB19.64 levy chased by cavalry, tier 4: mu {mu:.3f}, mean felled {got:.3f} over {len(vecs)} ticks")
    assert abs(got - mu) <= 0.01 * mu, (got, mu)
    checked += len(vecs)

    row['first_tick'].update(exposure_d=0.5, levels_d=-2)
    with monkeypatch.context() as plant:
        plant.setattr(table, '_data', lambda: doc)
        planted = _chase_vectors(monkeypatch, 'levy', 1)[0][0]
    assert planted.exposure_d == 0.5 * vecs[0][0].exposure_d and planted.levels_d == vecs[0][0].levels_d + (-2.0,), planted
    assert _cd.contact_mu_var(planted, contact_table)[0] < mu / 2

    means = []
    for fleer in ('levy', 'infantry', 'heavy_infantry', 'knights_templar'):   # armour none, light, medium, heavy
        run = _chase_vectors(monkeypatch, fleer, 600)
        means.append((run[0][0].armour_d, _cd.contact_mu_var(run[0][0], contact_table)[0], sum(m for _v, m in run) / len(run)))
    print("B19.64 chase by routing armour:", [(a, round(m, 3), round(g, 3)) for a, m, g in means])
    assert all(x[1] > y[1] and x[2] > y[2] for x, y in zip(means, means[1:])), means
    assert checked >= 200


# ─── ED-MB-0170: a chase is a move, and it ends when there is nothing left to follow ──────────────────────────────────────────────────────────

def test_a_chase_follows_a_fleeing_body_and_ends_when_it_is_gone():
    """`ED-MB-0170`: horse close on foot who run; with that body gone they are free to chase another; foot weighed down by what they carry fall behind foot who run, fresh or spent, and foot
    who are not keep up only while they have strength; a unit slower than the runner does not set out. Before the fix the chaser stood still and stayed bound to its first runner for the rest of the bout. Game state: the units' positions
    after `chase_step` and the commit of the tick. Falsifier: a chaser that does not move, or one still bound to a runner with no men. Lane: mass_battle."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.battle_loop import chase_step
    from modules.mass_battle.hierarchy.units import resolve_toi_and_commit

    def army(faction, *specs):
        return build_army([dict({'shape': 'Line', 'tier': 3}, **s) for s in specs], faction, faction)

    hunter = army('A', {'troop_type': 'cavalry'})
    quarry = army('B', {'troop_type': 'levy'}, {'troop_type': 'levy'})
    chaser, first, second = hunter.units[0], *quarry.units
    chasing = {}

    def chase(runner, tick):
        before = chaser.centroid()[0], runner.centroid()[0]
        chaser.target_atom = runner   # what `run_battle` leaves for the chase site; it clears it again while the chase lasts
        chase_step(hunter, quarry, tick, chasing)
        chaser.target_atom = None
        resolve_toi_and_commit(hunter.units, quarry.units)   # a chase asks for its move; the tick commits it with every other
        return chaser.centroid()[0] - before[0], runner.centroid()[0] - before[1]

    with rngsource.using(draw.seeded(draw.H2('ed_mb_0170', 0))):
        first.routed = True
        apart = gap = _gap(chaser, first)
        for tick in (1, 2, 3):
            moved, fled = chase(first, tick)
            assert fled * first.advance_dir < 0 and _gap(chaser, first) <= gap + 1e-6 and moved * fled > 0, (tick, moved, fled)
            gap = _gap(chaser, first)
        assert gap < apart - 1.0, ('horse close on foot who run', apart, gap)
        first.cell_troops = {c: 0.0 for c in first.cell_troops}
        second.routed = True
        apart = _gap(chaser, second)
        moved, fled = chase(second, 4)
        assert fled * second.advance_dir < 0 and _gap(chaser, second) < apart, ('a new runner', moved, fled)

        def opened(troop_type, spent):
            """How far foot told to chase, touching foot who run, are left behind in three ticks."""
            ours, theirs = _in_reach(army('A', {'troop_type': troop_type, 'instructions': ('pursue',)}), army('B', {'troop_type': 'light_infantry'}), 1.0)
            (us,), (them,), kept = ours.units, theirs.units, {}
            them.routed, before = True, _gap(us, them)
            for b in ours.col_grid if spent else ():
                b.stamina = 0.0
            for tick in (1, 2, 3):
                us.target_atom = them
                chase_step(ours, theirs, tick, kept)
                resolve_toi_and_commit(ours.units, theirs.units)
            return _gap(us, them) - before
        for spent in (False, True):
            assert opened('armoured_foot', spent) > 0.1, 'loaded foot fall behind'
        assert opened('light_infantry', False) == pytest.approx(0.0, abs=1e-6) and opened('light_infantry', True) > 0.1, 'foot who carry little keep up while they have strength'

        foot, horse = army('A', {'troop_type': 'heavy_infantry', 'instructions': ('pursue',)}), army('B', {'troop_type': 'cavalry'})
        horse.units[0].routed = True
        foot.units[0].target_atom = horse.units[0]
        stood = foot.units[0].centroid(), horse.units[0].centroid()
        none = {}
        chase_step(foot, horse, 1, none)
        assert none == {} and (foot.units[0].centroid(), horse.units[0].centroid()) == stood, 'foot cannot follow horse'


def test_a_chased_unit_runs_from_its_chaser_through_the_battles_own_tick():
    """Game state, lane mass_battle. One tick of `run_battle`: a routed unit of a standing army, chased by horse, goes toward its own rear, and the horse after it.
    Falsifier: the runner is given an ordinary march at the enemy over its flight (it was, while the chase was a wanted move and the march was laid over it)."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.battle_loop import run_battle
    horse = build_army([{'shape': 'Line', 'tier': 3, 'troop_type': 'cavalry', 'starting_position': (200, 190)}], 'A', 'A')
    levy = build_army([{'shape': 'Line', 'tier': 3, 'troop_type': 'levy', 'starting_position': p} for p in ((195, 190), (150, 230), (150, 250))], 'B', 'B')
    chaser, runner = horse.units[0], levy.units[0]
    runner.routed, chaser.target_atom = True, runner
    at = chaser.centroid()[0], runner.centroid()[0]
    with rngsource.using(draw.seeded(draw.H2('chase_in_the_tick', 0))):
        got = run_battle(horse, levy, max_ticks=1)
    assert got['chased'] == [('A', 0)] and not levy.routed
    assert (runner.centroid()[0] - at[1]) * runner.advance_dir < -0.5, 'the runner did not run'
    assert (chaser.centroid()[0] - at[0]) * chaser.advance_dir > 0.5, 'the chaser did not follow'


def test_a_broken_unit_nobody_chases_leaves_those_who_broke_it():
    """Game state, lane mass_battle. A broken unit in contact with foot, who do not chase: in six ticks it is gone from them and neither holds the other.
    Falsifier: it stands where it broke and its victors are halted on it (it was so for as long as the bouts lasted)."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.battle_loop import run_battle
    foot = build_army([{'shape': 'Line', 'tier': 3, 'troop_type': 'heavy_infantry', 'starting_position': (200, 190)}], 'A', 'A')
    levy = build_army([{'shape': 'Line', 'tier': 3, 'troop_type': 'levy', 'starting_position': p} for p in ((198, 190), (150, 230), (150, 250))], 'B', 'B')
    victor, runner = foot.units[0], levy.units[0]
    with rngsource.using(draw.seeded(draw.H2('unchased', 0))):
        run_battle(foot, levy, max_ticks=1)
        assert victor.halted_cells and runner.halted_cells, 'the control: the two are in contact'
        runner.routed, at = True, runner.centroid()[0]
        got = run_battle(foot, levy, max_ticks=6)
    assert got['chased'] == [] and not levy.routed
    assert (runner.centroid()[0] - at) * runner.advance_dir < -3.0, 'the broken unit did not leave'
    assert not victor.halted_cells, 'its victors are still held by it'


def test_a_broken_man_with_nowhere_to_run_is_taken_and_one_behind_his_friends_slips_through():
    """Game state, lane mass_battle. One man of a broken unit with enemies all round him: he is taken at once (gone from the field, a prisoner, off his army's count), or cut down where that enemy
    was told to take no prisoners. With formed friends at his back and on both hands he runs, an enemy touching him or none: he gives way between their files (v19 part 11, GROUND; until 2027 he stood until they moved,
    and held them where they were). Nobody behind him: he runs. Falsifier: friends bar him, or enemies do not."""
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.battle_loop import _run
    lay = lambda t, row: {'shape': 'Line', 'tier': 3, 'troop_type': t, 'starting_position': (row, 190)}

    def fate(pressed, behind=None, quarter=True):
        foe, own = build_army([lay('heavy_infantry', 200)], 'A', 'A'), build_army([lay('levy', 100), lay('levy', 50)], 'B', 'B')
        (runner, friends), back = own.units, -own.units[0].advance_dir
        wall = [(150, 189), (150, 191)] + [(150 + back, c) for c in (189, 190, 191)]
        put = [(runner, [(150, 190)]), (friends, wall if behind == 'friends' else []), (foe.units[0], ([(150 - back, 190)] if pressed else []) + (wall if behind == 'enemies' else []))]
        for k, (u, places) in enumerate(put):    # the men under test where they are put, every other one far off and apart
            places = places + [(300 + 10 * k, 5.0 * n) for n in range(len(u.cell_ids()) - len(places))]
            u._node_pos = {c: (float(r), float(q)) for c, (r, q) in zip(sorted(u.cell_ids()), places)}
        foe.units[0].captured = None if quarter else 0
        man, runner.routed, count = sorted(runner.cell_ids())[0], True, own.hp
        his = runner.cell_troops[man]
        _run(foe, own, 1)
        if man in runner.taken:
            assert runner.taken == {man} and man not in runner.cell_positions() and count - own.hp == pytest.approx(his) == pytest.approx(runner.pursuit_lost)
            return 'taken' if runner.captured_men == pytest.approx(his) else 'killed' if runner.captured_men == 0 else 'both'
        assert own.hp == count
        r, c, to_r, to_c = runner._node_pending_proposal[man]
        return 'stands' if (r, c) == (to_r, to_c) else 'runs'
    assert (fate(True, 'enemies'), fate(True, 'friends'), fate(False, 'friends'), fate(True), fate(False)) == ('taken', 'runs', 'runs', 'runs', 'runs')
    assert fate(True, 'enemies', quarter=False) == 'killed', 'an enemy ordered to take no prisoners took one'

    # horse in line, friends at both hands, the next line two rows behind and the enemy touching: no room for a whole pace of three, room for one
    from modules.mass_battle.battle_loop import _ways_out
    from modules.mass_battle.hierarchy.units import Unit
    horse = Unit.of_type('cavalry', 'Line', 3, (100, 100), troops=400, width=4, depth=2, advance_dir=1)
    at = horse.cell_positions().values()
    front, rear, left, right = max(r for r, _ in at), min(r for r, _ in at), min(c for _, c in at), max(c for _, c in at)
    foes = [(front + 1.0, c) for _, c in at]
    friends = [(r, c) for r in (front, rear) for k in range(6) for c in (left - 1 - k, right + 1 + k)]
    ways, taken = _ways_out(horse, 3.0, foes, foes + friends + [(rear - 2.0, left - 6 + k) for k in range(16)])
    assert len(ways) == 8 and not taken and all(w == pytest.approx((-1.0, 0.0)) for w in ways.values()), (ways, taken)


def test_a_broken_unit_of_bowmen_shoots_nobody():
    """Game state, lane mass_battle. Bowmen with their enemy in range fell somebody standing, and nobody once broken. Falsifier: men in flight go on shooting."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.armies import build_army
    from modules.mass_battle.core.volley import volley_phase
    lay = lambda t, row: [{'shape': 'Line', 'tier': 3, 'troop_type': t, 'starting_position': (row, 100)}]
    bows, foe = build_army(lay('archers', 100), 'A', 'A'), build_army(lay('spearmen', 112), 'B', 'B')
    felled = []
    for broken in (False, True):
        bows.units[0].routed = broken
        with rngsource.using(draw.seeded(draw.H2('bowmen', 1))):
            felled.append(volley_phase(bows, foe, 1)['loss_b'])
    assert felled[0] > 0 and felled[1] == 0, felled


def test_an_army_breaks_when_more_than_half_its_men_are_in_broken_files_and_nobody_fresh_is_left():
    """Game state, lane mass_battle. Three units of a thousand, the files of one, then of two of them broken. One: the army stands. Two, all having fought: it routs. Two, with the third not yet in the fight: it stands for
    that bout and routs in the next. Falsifier: it breaks at a third of its men, or before its fresh unit has had its bout, or that unit holds it up for ever."""
    from modules.mass_battle.armies import build_army

    def stands(broken, fresh, bouts):
        army = build_army([{'shape': 'Line', 'tier': 4, 'troop_type': 'spearmen', 'starting_position': (100, 100 + 40 * k)} for k in range(3)], 'A', 'A')
        for u in army.units:
            u._fought = True
        army.units[2]._fought = not fresh
        for u in army.units[:broken]:
            for c in u.cell_ids():
                u.break_cell(c)
        for army._bout in bouts:
            army.derive_rout()
        return not army.routed
    assert stands(1, False, (1, 2)) and not stands(2, False, (1,))
    assert stands(2, True, (1, 1)) and not stands(2, True, (1, 2))


def test_a_charge_the_horse_refused_presses_nobody(monkeypatch):
    """Game state, lane mass_battle. Horse ride at a braced pike block. Where their will fails at the points the two have not met: no cell of the pikes is strained by it and neither has fought.
    Control: where it holds, both have. Falsifier: a charge that never went home tires the wall, or uses up its army's fresh horse."""
    from engine.dice_engine import draw
    from modules.mass_battle import orchestration, rngsource
    from modules.mass_battle.hierarchy.units import Army, Unit

    def fought(closes):
        monkeypatch.setattr(orchestration, 'charge_closes', lambda *_a: closes)
        put = lambda t, row, way, stance: Unit.of_type(t, 'Line', 2, (row, 100), troops=400, width=4, depth=2, advance_dir=way, stance=stance, unit_type='melee')
        horse, pikes = put('cavalry', 110, -1, 'aggressive'), put('pike', 100, 1, 'hold')
        a, b = (Army(name=n, faction=n, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[u], dr=1) for n, u in (('A', horse), ('B', pikes)))
        met, real = [], orchestration.resolve_engagements
        monkeypatch.setattr(orchestration, 'resolve_engagements', lambda *x, **k: met.append(bool(x[2])) or real(*x, **k))
        with rngsource.using(draw.seeded(draw.H2('refused', 1))):
            while not (met and met[-1]) and len(met) < 30:
                orchestration.run_battle(a, b, max_ticks=1)
        monkeypatch.setattr(orchestration, 'resolve_engagements', real)
        assert met[-1], 'vacuous: they never touched'
        return bool(getattr(horse, '_fought', 0)), bool(getattr(pikes, '_fought', 0)), any(g.stamina < 100 for g in b.col_grid)
    assert fought(True) == (True, True, True) and fought(False) == (False, False, False)


def test_a_beaten_army_is_hunted_until_night_unless_the_hunters_are_called_back():
    """Game state, lane mass_battle. Horse at the backs of a broken spear block. With a longer day left they fell more of it, tick by tick; told to leave the runners be at the first
    window they fell fewer and stand down; a block out of their reach when night falls loses nobody. Falsifier: one blow whatever the day left, a call that changes nothing, or a blow
    struck across the field."""
    from engine.dice_engine import draw
    from modules.mass_battle import rngsource
    from modules.mass_battle.core.contact import _apply_order
    from modules.mass_battle.hierarchy.units import Army, Order, Unit

    def hunted(daylight, called=False, gap=1.0):
        felled = 0.0
        for seed in range(6):
            horse = Unit.of_type('cavalry', 'Line', 3, (100, 100), troops=400, width=4, depth=2, advance_dir=1)
            spears = Unit.of_type('spearmen', 'Line', 3, (110, 100), troops=800, width=8, depth=2, advance_dir=-1)
            a, b = (Army(name=n, faction=n, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[u], dr=1) for n, u in (('A', horse), ('B', spears)))
            b.command = 0                                            # nobody to rally them
            b.routed = spears.routed = True
            front, back = max(r for r, _ in horse.cells_float()), min(r for r, _ in spears.cells_float())
            spears.translate(front + gap - back, 0)
            word = lambda t: _apply_order(a, horse, Order('immediate', {'pursue': False}), t) if called else None
            with rngsource.using(draw.seeded(draw.H2('hunted', seed))):
                felled += _orch.rout_exits(a, b, 0, on_window=word, daylight=daylight)[1]
            assert horse.called_back is called
        return felled
    short, long, called, far = hunted(6), hunted(36), hunted(36, called=True), hunted(6, gap=40.0)
    assert 0 < short < long / 2 and called == short and far == 0, (short, long, called, far)
