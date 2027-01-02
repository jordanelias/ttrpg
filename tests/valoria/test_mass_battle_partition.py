"""The pair rule's gate (`16_PESSIMIST_MB_partition_and_the_pair_rule` gate rows 1-5; MBA-04's GATE, B19.12): a force's result does
not depend on how many bodies its cells are grouped into, numbers tell, and walls hold.

Rows 1-4 fight hand-built armies through `run_battle` (the field's own loop; no side-wide multiplier to swamp a
partition effect); row 5 goes through `resolve_field`, shipped configuration. Every loop asserts it counted (`checked >= n`), n 100
unless said. Footprints are width x depth in cells (S-7: the pair rule's `files`/`ranks`). A side WINS a field when `run_battle`
names it the winner (the other side routed or conceded), or, when the eighteen ticks ran out with both standing, when it kept the
larger share of its men (`hp / hp_max`). [ASSUMPTION: a drawn field is won on the share kept -- basis: one bout rarely routs a side at
the seeded exposure, so `run_battle`'s winner alone reads nearly every field drawn and a band of shares of nothing observes nothing;
the share kept is `_grade`'s own reading of a field; reversible: `_winner`.]

THE SAMPLING BAND (row 1): two standard errors of the difference of two shares of n, at the one-body row's share (the gate's "about ten
points either way at n 100" is the reading at a share near 0.2 or 0.8; at 0.5 it is 14 points). [ASSUMPTION: two standard errors --
basis: the gate names a sampling band and its size at n 100, not a multiple; two is the convention every other band in these files uses.]
"""
import math

import pytest

from engine.dice_engine import draw
from modules.mass_battle import rngsource
from modules.mass_battle.battle_loop import run_battle
from modules.mass_battle.hierarchy.units import Army, Unit

N = 100
ROW_1_N = 400
A_ROW, B_ROW = 30, 36        # the two deployment rows: A advances +row, B -row; six rows apart, so the bodies close in a few ticks
TROOP = 'spearmen'           # a pole arm: its support reaches a second rank, so depth is a live quantity in every row


def _body(row, col, adv, width, depth, troops, troop_type=TROOP):
    return Unit.of_type(troop_type, 'Line', 2, (row, col), troops=float(troops), width=width, depth=depth, advance_dir=adv)


def _army(fac, bodies):
    return Army(name=fac, faction=fac, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6,
                units=list(bodies), dr=1)


def _winner(res, ua, ub):
    """'A', 'B' or 'draw' (the module docstring's reading of a field)."""
    if res['winner'] in ('A', 'B'):
        return res['winner']
    ka, kb = ua.hp / ua.hp_max, ub.hp / ub.hp_max
    return 'A' if ka > kb else ('B' if kb > ka else 'draw')


def _fight(build_a, build_b, seed, tag):
    """One field: `build_a()`/`build_b()` return each side's list of bodies; returns (winner, army A, army B)."""
    ua, ub = _army('A', build_a()), _army('B', build_b())
    with rngsource.using(draw.seeded(draw.H2(f'test_mass_battle_partition|{tag}', seed))):
        res = run_battle(ua, ub, max_ticks=18)
    return _winner(res, ua, ub), ua, ub


def _split(row, col, adv, width, depth, troops, parts):
    """The footprint `width x depth` at `(row, col)` as `parts` bodies side by side, each `width // parts` files wide: the same cells,
    the same men, grouped into more bodies."""
    w = width // parts
    assert w * parts == width
    return [_body(row, col + i * w, adv, w, depth, troops / parts) for i in range(parts)]


def _band(p, n=N):
    return 2.0 * math.sqrt(max(p * (1.0 - p), 0.25 / n) * 2.0 / n)


# (width, depth, men, parts): six files by two deep, two files each; twelve files in one row, four cells each; nine files by two deep, three
# files each. The block facing it is the same footprint and men (a deeper block of the same cells beats a shallow line every field, which leaves
# the one-body row at 0 and its band at the floor). EVERY footprint is 100 men a cell and every split body keeps at least `MIN_CELLS_PER_UNIT`
# cells, so the split is the same cells at the same men grouped into more bodies: a body under four cells is deepened by `footprint_for` (3x2
# of 600 men was one body of 6 cells; its thirds, 1x2 of 200, four cells of 50), and the two arms then fought on different cells.
FOOTPRINTS = ((6, 2, 1200, 3), (12, 1, 1200, 3), (9, 2, 1800, 3))


@pytest.mark.parametrize('role', ['attacker', 'defender'])
def test_partition_same_cells_inside_sampling_band(role):
    """Row 1: one body against a block of the same cells and men, and the same cells as three bodies, on three footprints, as attacker and as defender: every
    row, one body or three, wins between 35 and 65 fields in 100, the design's own bar for the same men in more or fewer units (`ED-MB-0190`, units of 200 and up), over 400 fields a row.
    Falsifier: any row outside it."""
    checked, rows = 0, []
    for width, depth, men, parts in FOOTPRINTS:
        col = 12
        wins = {}
        for k in (1, parts):
            won = 0
            cells = [(len(u.cell_troops), sum(u.cell_troops.values()) / len(u.cell_troops))
                     for u in _split(A_ROW, col, 1, width, depth, men, k)]
            assert sum(n for n, _ in cells) == width * depth and all(m == men / (width * depth) for _, m in cells), \
                (width, depth, k, cells)     # the arms are the same cells at the same men a cell
            for seed in range(ROW_1_N):
                ours = lambda k=k: _split(A_ROW if role == 'attacker' else B_ROW, col, 1 if role == 'attacker' else -1,
                                          width, depth, men, k)
                block = lambda: [_body(B_ROW if role == 'attacker' else A_ROW, col, -1 if role == 'attacker' else 1, width, depth, men)]
                build_a, build_b = (ours, block) if role == 'attacker' else (block, ours)
                winner, _ua, _ub = _fight(build_a, build_b, seed, f'p1|{role}|{width}x{depth}|{k}')
                won += winner == ('A' if role == 'attacker' else 'B')
                checked += 1
            wins[k] = won / ROW_1_N
        rows.append((f'{width}x{depth}', wins[1], wins[parts]))
    print(role, rows)
    assert checked >= len(FOOTPRINTS) * 2 * ROW_1_N
    assert all(0.35 <= w <= 0.65 for r in rows for w in r[1:]), f'{role}: the same men in more or fewer units are not near even (footprint, one body, split): {rows}'


def test_shape_one_rank_loses_but_makes_the_block_pay():
    """Row 2: a one-row line (six files by one) against a block of equal men (three by two) usually loses, wins some, and costs the block at least a third of
    what it loses itself: its end men come round the block's ends, turn in and strike. Falsifier: the line wins at least as often as it
    loses, or never, or its end men stand idle and the block loses next to nothing."""
    checked = won = lost = 0
    fell = [0.0, 0.0]
    for seed in range(N):
        winner, ua, ub = _fight(lambda: [_body(A_ROW, 12, 1, 6, 1, 600)], lambda: [_body(B_ROW, 13, -1, 3, 2, 600)], seed, 'p2')
        won += winner == 'A'
        lost += winner == 'B'
        fell = [fell[0] + ua.hp_max - ua.hp, fell[1] + ub.hp_max - ub.hp]
        checked += 1
    assert checked >= N
    assert lost > won and won > 0, f'line against block: line won {won}, lost {lost} of {N}'
    assert fell[0] > 0 and 3 * fell[1] >= fell[0], f'the line lost {fell[0] / N:.0f} men a field and the block {fell[1] / N:.0f}'


def _fight_out(build_a, build_b, seed, tag):
    """One field over all the bouts a season field is fought in, the armies rested between them as `massbattle` rests them: 'A', 'B' or 'draw'."""
    from engine.substrate.troops import MAX_BOUTS
    from modules.mass_battle.orchestration import between_turn_recovery
    ua, ub = _army('A', build_a()), _army('B', build_b())
    with rngsource.using(draw.seeded(draw.H2(f'test_mass_battle_partition|{tag}', seed))):
        for _bout in range(MAX_BOUTS):
            won = run_battle(ua, ub, max_ticks=18)['winner']
            if won != 'draw' or ua.routed or ub.routed:
                return won
            between_turn_recovery(ua)
            between_turn_recovery(ub)
    return 'draw'


def test_numbers_tell_and_better_men_tell_more():
    """Row 3: one body of spearmen a side, two deep, on open ground, all else equal (Jordan, 2026-12-27: an army of twice the men almost never loses).
    At five to four the smaller wins at least one field in ten, at three to two some, and at two to one the larger wins at least nine in ten. The
    smaller side of plainly better men wins: 2,000 spearmen against 4,000 levy. Falsifier: any of the four; a bigger body of the same men that
    loses to a smaller one is the first."""
    line = lambda row, adv, files, troop=TROOP, n=1: [_body(row, 40 + i * files, adv, files, 2, 100 * files, troop) for i in range(n)]
    won = {}
    for files in (10, 12, 16):
        got = [_fight_out(lambda: line(A_ROW, 1, files), lambda: line(B_ROW, -1, 8), seed, f'p3|{files}') for seed in range(N)]
        won[files] = got.count('A'), got.count('B')
    assert all(big > small for big, small in won.values()), f'(larger won, smaller won) of {N} by files against 8: {won}'
    assert won[10][1] >= N / 10 and won[12][1] > 0 and won[16][0] >= 9 * N / 10, f'(larger won, smaller won) of {N} by files against 8: {won}'
    better = [_fight_out(lambda: line(A_ROW, 1, 10, 'levy', 4), lambda: line(B_ROW, -1, 10, n=2), seed, 'p3|better') for seed in range(20)]
    assert better.count('B') > 10, f'2,000 spearmen won {better.count("B")} of 20 against 4,000 levy'


def test_flank_detachment_helps():
    """Row 4: 600 in front and 300 on the flank rout a three-deep line of 600 more often than 600 alone do. The detachment deploys
    two rows ahead of the frontal body and off the line's end (column 15 against a line on 12-13), so it closes on the line's flank
    while the front holds it."""
    def line():
        return [_body(B_ROW, 12, -1, 2, 3, 600)]

    checked, routs = 0, {}
    for arm, build in (('alone', lambda: [_body(A_ROW, 12, 1, 2, 3, 600)]),
                       ('flank', lambda: [_body(A_ROW, 12, 1, 2, 3, 600), _body(A_ROW + 2, 15, 1, 1, 3, 300)])):
        r = 0
        for seed in range(N):
            _w, _ua, ub = _fight(build, line, seed, f'p4|{arm}')
            r += bool(ub.routed)
            checked += 1
        routs[arm] = r
    assert checked >= 2 * N
    assert routs['flank'] > routs['alone'], f'the flank detachment did not help: routs {routs} of {N}'


def _field(oob_a, oob_b, territory, fort_level, seed):
    import yaml
    from engine.season.data import files
    from engine.season.queries.inputs import MassBattleInput
    from modules.mass_battle.massbattle import resolve_field
    global _GEO
    if _GEO is None:
        with open(files.GEOGRAPHY_YAML, encoding='utf-8') as f:
            _GEO = yaml.safe_load(f)
    from engine.substrate import troops
    inp = MassBattleInput(weights=((10,), (10,)), territory=territory, fort_level=fort_level, stances=(0.0, 0.0), walls_dr=None,
                          origin=None, geography=_GEO, condition_scale=100,
                          orders_of_battle=(oob_a, oob_b), max_bouts=troops.MAX_BOUTS)   # the bouts a season field is fought in (the input's default, 1, is the control arm)
    return resolve_field(inp, draw.seeded(draw.H2('test_mass_battle_partition|p5', seed)))


_GEO = None


def test_walls_hold_back_three_to_one_and_not_ten():
    """Row 5, through `resolve_field`, shipped configuration: 300 spearmen behind walls. 900 spearmen beat them less often than the same 300 on
    open ground. Foot carry the wall at ten to one if they have mail (3,000 heavy foot usually beat them, 900 do not); 3,000 spearmen, with neither mail nor archers, do not (the coordinating session, 2027-01-02, provisional, `ED-MB-0196`), for
    each climbs with a dagger; but 300 cannot be everywhere, and 12,000 carry it. Levy behind the same walls lose somebody to 3,000 in most fields. Levy against levy on open ground: somebody is hurt in most fields. Falsifier: the walls change
    nothing, or stop any number."""
    from engine.season.data.rosters import WON
    from engine.season.seam.ladder import field_degree
    from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow
    from modules.mass_battle import terrain

    def oob(troop_type, n):
        k = math.ceil(n / 3000)
        return OrderOfBattle(tuple(UnitRow(f'body-{i}', troop_type, n / k) for i in range(k)), 'line')

    walled = next(t for t in _walled_territories())
    n, wins, hurt = 60, {}, 0
    for name, arm, men, where in (('open', 'spearmen', 900, (None, 0.0)), ('walls', 'spearmen', 900, (walled, 1.0)), ('spearmen ten to one', 'spearmen', 3000, (walled, 1.0)), ('spearmen forty to one', 'spearmen', 12000, (walled, 1.0)),
                                  ('mail three to one', 'heavy_infantry', 900, (walled, 1.0)), ('mail ten to one', 'heavy_infantry', 3000, (walled, 1.0))):
        fields = [_field(oob(arm, men), oob('spearmen', 300), *where, seed) for seed in range(n if men < 12000 else 6)]
        assert not any(isinstance(out, dict) for out in fields), 'a field was refused'
        wins[name] = sum(field_degree(out) == WON for out in fields)
    assert terrain.terrain_row_for_territory(walled, 1.0, geography=_GEO) == terrain.WALLS
    assert wins['walls'] < wins['open'] and wins['mail three to one'] < n / 10 and wins['mail ten to one'] > n / 2, f'the attacker won, of {n}: {wins}'
    assert wins['spearmen ten to one'] < n / 10 and wins['spearmen forty to one'] > 3, f'the attacker won, of {n} (of 6 at forty to one): {wins}'
    bled = sum(_field(oob('spearmen', 3000), oob('levy', 300), walled, 1.0, seed).defender.share < 100 for seed in range(n))
    assert bled > n / 2, f'behind walls the levy lost nobody in {n - bled} of {n} fields'
    for seed in range(N):
        out = _field(oob('levy', 300), oob('levy', 300), None, 0.0, seed)
        hurt += out.attacker.share < 100 or out.defender.share < 100
    assert hurt > N / 2, f'levy against levy on open ground: nobody hurt in {N - hurt} of {N} fields'


def _walled_territories():
    """Known territories of the geography file: a fielded fortification makes any of them a WALLS field (`terrain_row_for_territory`)."""
    import yaml
    from engine.season.data import files
    global _GEO
    if _GEO is None:
        with open(files.GEOGRAPHY_YAML, encoding='utf-8') as f:
            _GEO = yaml.safe_load(f)
    return sorted(_GEO['areas'])
