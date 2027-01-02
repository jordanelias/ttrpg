"""The troop class and the matchup rows (MBA-06 steps 1 and 4; B19.62): a troop type has one class, read from its columns, and the ten
★ rows of `references/troops.yaml: matchups` load through `table.matchup_row`. Nothing reads the rows yet (B19.63 does), so these are
the loader's gate; the charge-ordering tests join this file in B19.63.

Each test can observe the failure it excludes (CLAUDE.md §0.1 pt 3): the class test renames every troop type with its columns kept
(a name test moves a class) and flips the columns of one with its name kept (a column read moves it); the rows test plants one row
of each closed-set breach into a copy of the real file, which loads clean beforehand, so the refusal is that key.
"""
import copy

import pytest

from modules.mass_battle import config
from modules.mass_battle.troop_types import table

# The expected class of every troop type, written out by hand from the arm class, `mounted` and `charge` of its row (the columns).
EXPECTED = {
    'levy': 'foot_short', 'light_infantry': 'foot_short', 'infantry': 'foot_short',          # `infantry`: no arm in hand, the melee default
    'heavy_infantry': 'foot_pole', 'spearmen': 'foot_pole', 'knights_templar': 'foot_pole',   # templar: `mounted` false, `charge` 0 (the file's contradiction)
    'hammermen': 'foot_pole', 'armoured_foot': 'foot_short',
    'pike': 'foot_pike', 'pikes_with_swords': 'foot_pike', 'archers_with_spears': 'foot_missile', 'archers_with_swords': 'foot_missile',
    'archers': 'foot_missile', 'crossbow': 'foot_missile', 'sling': 'foot_missile', 'skirmishers': 'foot_missile',
    'artillery': 'crew',
    'cavalry': 'horse_shock', 'light_cavalry': 'horse_light', 'mounted_archers': 'horse_missile',
}


def _swap(monkeypatch, doc):
    monkeypatch.setattr(table, '_data', lambda: doc)


def test_every_troop_type_has_one_class_by_its_columns(monkeypatch):
    """Game-state, lane mass_battle, under a second. One class per type, in the closed set, every class reached, and the class follows
    the columns: the same columns under another name read the same class, and other columns under the same name read another."""
    types = table.troop_types()
    assert set(types) == set(EXPECTED), 'a troop type the test has no expectation for (or one it expects that the file lacks)'
    got = {t: table.troop_class(t) for t in types}
    assert got == EXPECTED
    assert set(got.values()) == set(table.MATCHUP_CLASSES)          # all eight classes are some type's: no class is dead
    doc = copy.deepcopy(table._data())
    renamed = {f'x_{t}': row for t, row in doc['troops'].items()}
    doc['troops'] = renamed
    _swap(monkeypatch, doc)
    checked = 0
    for t in types:
        assert table.troop_class(f'x_{t}') == EXPECTED[t]           # a name test would not know `x_cavalry`
        checked += 1
    assert checked >= len(EXPECTED)
    row = doc['troops']['x_levy']                                    # same name, other columns: a horse that charges
    row['mounted'], row['charge'] = True, 3
    assert table.troop_class('x_levy') == 'horse_shock'
    row['charge'] = 0
    assert table.troop_class('x_levy') == 'horse_light'
    row['primary'] = 'bow'
    assert table.troop_class('x_levy') == 'horse_missile'
    with pytest.raises(KeyError):
        table.troop_class('no_such_troop')


# The ten ★ rows' keys, and the source constant each `stand` is transcribed from (`config.py`; `resolution._charge_shock_sigma`).
STARRED = [
    ('horse_shock', 'foot_pike', 'charge_front_braced'), ('horse_shock', 'foot_pike', 'charge_front_unbraced'),
    ('horse_shock', 'foot_pike', 'charge_flank_or_rear'), ('horse_shock', 'foot_pole', 'charge_front_braced'),
    ('horse_shock', 'foot_pole', 'charge_front_unbraced'), ('horse_shock', 'foot_pole', 'charge_flank_or_rear'),
    ('horse_shock', 'foot_short', 'charge_front_unbraced'), ('horse_shock', 'foot_short', 'charge_flank_or_rear'),
    ('horse_shock', 'foot_missile', 'charge_front_unbraced'), ('*', '*', 'pursuit'),
]


def test_the_ten_starred_rows_load_and_a_missing_row_reads_none(monkeypatch):
    """Game-state, lane mass_battle, under a second. The ten rows load, each a `seed`, each `stand` the factor `_charge_shock_sigma`
    applies today for its arc and brace; a pair the table has no row for reads None (the plain contact draw), and the wildcard is
    read only for `pursuit`."""
    rows = table.matchups()
    assert [(r['a'], r['d'], r['situation']) for r in rows] == STARRED
    assert {r['status'] for r in rows} == {'seed'}
    for a, d, s in STARRED:
        assert table.matchup_row(a, d, s)['situation'] == s
    braced, unbraced, flank = (table.matchup_row(*k) for k in STARRED[:3])
    assert (braced['closes'], braced['close_ob']) == ('draw', 2) and braced['first_tick']['exposure_a'] == 2.0
    assert braced['stand'] == config.MB_SHOCK_BRACE_FLOOR            # the source row's 0.05 (MB_SHOCK_FRONT x MB_SHOCK_HOLD_BRACE is 0.0525)
    assert unbraced['stand'] == config.MB_SHOCK_FRONT and flank['stand'] == 1.0
    for r in rows:
        assert (r['situation'] == 'charge_front_braced') == (r['closes'] == 'draw') == ('close_ob' in r)
        assert r['first_tick']['levels_a'] == r['first_tick']['levels_d'] == 0
    pursuit = table.matchup_row('*', '*', 'pursuit')
    assert pursuit['first_tick'] == {'exposure_a': 0.0, 'exposure_d': 1.0, 'levels_a': 0, 'levels_d': 0} and pursuit['stand'] == 0.0
    # a missing row is None, never a default row and never an error
    assert table.matchup_row('horse_light', 'foot_pole', 'charge_front_braced') is None
    assert table.matchup_row('horse_shock', 'foot_missile', 'charge_front_braced') is None
    assert table.matchup_row('horse_shock', 'horse_shock', 'charge_front_unbraced') is None
    assert table.matchup_row('horse_shock', 'foot_pike', 'in_cover') is None
    # the wildcard answers `pursuit` for any pair and answers nothing else
    assert table.matchup_row('foot_pike', 'horse_shock', 'pursuit') == pursuit
    assert table.matchup_row('foot_pike', 'horse_shock', 'marching') is None
    assert table.matchup_row('*', '*', 'charge_front_unbraced') is None
    # the closed sets: the real file loads clean, and each breach is refused by its own key
    doc = copy.deepcopy(table._data())
    table.check(doc, config_names=())
    breaches = [('a', 'horse_heavy'), ('d', 'crew_of_none'), ('situation', 'on_a_whim'), ('closes', 'maybe'), ('status', 'guess'),
                ('d', '*')]                                           # the wildcard on a row that is not `pursuit`
    refused = 0
    for key, value in breaches:
        bad = copy.deepcopy(doc)
        bad['matchups'][1][key] = value
        with pytest.raises(table.TroopFileError):
            table.check(bad, config_names=())
        refused += 1
    bad = copy.deepcopy(doc)
    bad['matchups'][0].pop('close_ob')                                # a `draw` with no obstacle
    with pytest.raises(table.TroopFileError):
        table.check(bad, config_names=())
    bad = copy.deepcopy(doc)
    bad['matchups'][1]['close_ob'] = 2                                # an obstacle on a row that does not draw
    with pytest.raises(table.TroopFileError):
        table.check(bad, config_names=())
    assert refused == len(breaches)


# ─── B19.63: the charge on the contact draw (MBA-06 steps 2, 3) ────────────────────────────────────────────────────────────────────
# T-6, T-6a and T-6c are read on the season's own field path (`massbattle.resolve_field`, the instrument `tests/sim/gauge_mb.py` uses for
# its T-6 row): the attacker is the horse, a side is OUT when it routed or conceded (`field_degree`), the seeds are shared by every arm.
import math

import yaml

from engine.dice_engine import draw as _draw
from engine.season.data import files as _files
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.rosters import LOST, WON
from engine.season.queries.inputs import FieldOutcome, MassBattleInput
from engine.season.seam.ladder import field_degree
from modules.mass_battle import massbattle, rngsource
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow

_N = 400
_SCALE = DEFAULT_FIXTURES.get("condition_scale")
with open(_files.GEOGRAPHY_YAML, encoding="utf-8") as _fh:
    _GEO = yaml.safe_load(_fh)
_EVEN, _SHAKEN = (0.0, 0.0), (0.0, -3.0)      # `gauge_mb._SHAKEN_STANCE`: the season's shaken, a side's morale start 5 + stance, clamped to 1..7


def _oob(*rows):
    """An order of battle of `(name, troops, role)` rows, each unit its own cohort so the field's parts read per unit."""
    units = tuple(UnitRow(n, n, float(c), role=r) for n, c, r in rows)
    return OrderOfBattle(units, drawn=tuple((u.name, u.name, u.troops) for u in units))


def _field(a, b, stances, seed, key, bouts=1):
    """One field of order `a` (the attacker) against `b`, drawn from `H2(key, seed)` so every arm of a test shares its seeds; `bouts` its most bouts."""
    inp = MassBattleInput(weights=((1.0,), (1.0,)), territory=None, fort_level=0.0, stances=stances, walls_dr=None, origin=None,
                          geography=_GEO, condition_scale=_SCALE, orders_of_battle=(a, b), max_bouts=bouts)
    out = massbattle.resolve_field(inp, _draw.seeded(_draw.H2(key, seed)))
    assert isinstance(out, FieldOutcome), f'the field was refused, not fought: {out!r}'
    return out


def _arm(a, b, stances=_EVEN, key='b1963', n=_N, bouts=1):
    """`(horse wins, horse losses, [fields])` of `n` fields: a win is `field_degree` Won, a loss Lost, anything else a draw."""
    fields = [_field(a, b, stances, s, key, bouts) for s in range(n)]
    bands = [field_degree(f) for f in fields]
    return sum(x == WON for x in bands), sum(x == LOST for x in bands), fields


_HORSE = ('cavalry', 200, 'Shock')


def _loss(side, scale=_SCALE):
    return 1.0 - side.share / scale


def test_t6_charge_ordering():
    """Game-state, lane mass_battle, ~20 s. T-6 (calibration targets section 1): a horse charging frontally wins more fields against unbraced foot
    than against braced pole foot, and against that more than never; shaken foot is charged down more often than the same foot unshaken. Control:
    the horse against itself wins and loses alike, inside the sampling band. n 400 per arm, 160 of the control. Falsifier: a braced pike block the charge beats more
    often than it beats unbraced levy (T-6 inverted)."""
    levy, _l, _f = _arm(_oob(_HORSE), _oob(('levy', 400, None)))
    pike, _l, _f = _arm(_oob(_HORSE), _oob(('pike', 400, 'ShieldWall')))
    shaken, _l, _f = _arm(_oob(_HORSE), _oob(('spearmen', 400, None)), _SHAKEN)
    steady, _l, _f = _arm(_oob(_HORSE), _oob(('spearmen', 400, None)))
    n_self = 160   # over all the season's bouts: one bout decides one such field in ten, too few to see a lean
    wins, losses, _f = _arm(_oob(_HORSE), _oob(_HORSE), n=n_self, bouts=table.deployment()['max_bouts'])
    assert wins + losses > n_self / 2, f'the control decided {wins + losses} of {n_self} fields'
    checked = 0
    for arm in (levy, pike, shaken):
        assert 0 <= arm <= _N
        checked += _N
    print(f'\nB19.63 T-6, n={_N}: horse wins v unbraced levy {levy}, v braced pike {pike}, v shaken spearmen {shaken} '
          f'(unshaken {steady}); horse v horse won {wins} lost {losses}')
    assert checked >= 1200
    assert levy > pike > 0, f'T-6: unbraced {levy} > braced {pike} > 0'
    assert shaken > steady, f'T-6: shaken foot ({shaken}) is charged down more often than the same foot steady ({steady})'
    band = 2.0 * math.sqrt(max(wins + losses - (wins - losses) ** 2 / n_self, 1.0))     # two standard errors of the difference of two shares
    assert abs(wins - losses) <= band, f'the control: horse against itself won {wins}, lost {losses}'


def test_t6a_a_braced_front_throws_back_a_charge():
    """Game-state, lane mass_battle. T-6a: against a braced pike block the horse wins fewer than half its fields and loses the larger share of
    its men; and the brace is what does it, read on spearmen, whom horse does break when they stand unbraced (horse never beats pikes in front, braced or
    not, so a brace shows nothing there). n 400 of pikes, 120 a spear arm over the season's bouts. Falsifier: a braced block the charge beats more
    often than not, or a brace that saves nobody."""
    braced, _l, fields = _arm(_oob(_HORSE), _oob(('pike', 400, 'ShieldWall')))
    horse = sum(_loss(f.attacker) for f in fields) / len(fields)
    block = sum(_loss(f.defender) for f in fields) / len(fields)
    bouts = table.deployment()['max_bouts']
    held, bare = (_arm(_oob(_HORSE), _oob(('spearmen', 400, role)), key='b1963a', n=120, bouts=bouts)[0] for role in ('ShieldWall', None))
    print(f'\nB19.63 T-6a, n={_N}: horse wins {braced} v braced pike, mean loss horse {horse:.3f}, block {block:.3f}; of 120 v spearmen {held} braced, {bare} not')
    assert braced < _N / 2, f'the horse beat the braced block in {braced} of {_N}'
    assert horse > block, f'the horse lost {horse:.3f}, the block {block:.3f}'
    assert held < bare, f'the brace does nothing: {held} braced v {bare} unbraced, of 120'


def test_t6c_a_horse_screen_helps_a_pike_block_under_bows():
    """Game-state, lane mass_battle, ~10 s. T-6c: a pike block under bow fire with no screen loses more of its men than one with a horse screen
    that charges the archers. Control: the same two arms against levy (no bows) lose almost nothing, so the loss is the bows'. n 400 per arm.
    Falsifier: the screen leaves the block no better off."""
    block = ('pike', 400, 'ShieldWall')
    def pike_loss(mine, foe):
        _w, _l, fields = _arm(_oob(*mine), _oob(foe), key='b1963c')
        shares = [next(p.fight_loss for p in f.attacker.parts if p.id == 'pike') for f in fields]
        return sum(shares) / len(shares), len(shares)
    bare, n1 = pike_loss([block], ('archers', 400, None))
    screened, n2 = pike_loss([block, _HORSE], ('archers', 400, None))
    bare_ctl, _n = pike_loss([block], ('levy', 400, None))
    screened_ctl, _n = pike_loss([block, _HORSE], ('levy', 400, None))
    print(f'\nB19.63 T-6c, n={_N}: pike block loss under bows {bare:.3f} bare, {screened:.3f} with a horse screen; v levy {bare_ctl:.3f}, {screened_ctl:.3f}')
    assert n1 + n2 >= 2 * _N
    assert bare > screened, f'the screen did not help the block: {bare:.3f} bare, {screened:.3f} screened'
    assert bare - screened > abs(bare_ctl - screened_ctl), 'the control moves as much as the arm'



def test_plate_hammers_and_light_foot_sent_round_a_side_each_decide_a_field(monkeypatch):
    """Game-state, lane mass_battle, ~20 s. The barracks foot of `proposals/2026-12-25-unit-roster.md`. Three claims, each beside the same field on the same seeds with one thing changed:
    `armoured_foot` beat `spearmen`, and with their plate taken off (`armour: medium`) lose to them; `hammermen` beat `armoured_foot`, and with a blade for the hammer (`primary: heavy_cut`)
    lose to them; beside 600 heavy foot, 300 `light_infantry` ordered round the side (`Flanker`) strike 600 pikes there, and in the line (no role) seldom do, and win fewer fields. Two readings
    against another kind, not controls: `hammermen` lose to `spearmen`; half as many shock horse beat `armoured_foot` with no orders more often than they lose, lose more often than they win to `armoured_foot` told to hold, and lose to a braced pike block of the same
    size. n 40 per arm, the bouts the season fights (`deployment.max_bouts`). Falsifier: a control that does as its subject does (the thing changed is not what decides)."""
    def forget():                                                                   # the loader's cached views, which other tests of this file fill (`stats_for`, `roles_for`)
        for view in (table._stats, table._mounted, table._menus, table._sites):
            view.cache_clear()
    doc = copy.deepcopy(table._data())
    plate, hammer = doc['troops']['armoured_foot'], doc['troops']['hammermen']
    doc['troops']['armoured_foot_unplated'] = dict(plate, armour='medium')          # a new name: `reach_for` is cached by troop type
    doc['troops']['hammermen_with_blades'] = dict(hammer, primary='heavy_cut')
    _swap(monkeypatch, doc)
    n, men, bouts = 40, 600, table.deployment()['max_bouts']

    def fought(mine, foe):
        """`(won, lost, fields in which the foe's side was struck)`; what is left of `n` was drawn."""
        wins, losses, fields = _arm(_oob(*mine), foe if isinstance(foe, OrderOfBattle) else _oob(foe), key='roster', n=n, bouts=bouts)
        return wins, losses, sum(any(ph.flanked[1] for ph in f.report.phases) for f in fields)
    forget()
    try:
        spears, plates, horse, pikes = ('spearmen', men, None), ('armoured_foot', men, None), ('cavalry', men // 2, 'Shock'), ('pike', men, None)
        beats = {'plate v spears': (fought([plates], spears), fought([('armoured_foot_unplated', men, None)], spears)),
                 'hammers v plate': (fought([('hammermen', men, None)], plates), fought([('hammermen_with_blades', men, None)], plates))}
        wide = OrderOfBattle((UnitRow('pike', 'pike', float(men), width=6, depth=2),), drawn=(('pike', 'pike', float(men)),))   # as wide as the heavy foot before them: going round is the way to their side
        round_side, in_line = (fought([('heavy_infantry', men, None), ('light_infantry', men // 2, role)], wide) for role in ('Flanker', None))
        hammers_v_spears = fought([('hammermen', men, None)], spears)
        ridden = {role: fought([horse], ('armoured_foot', men, role)) for role in (None, 'Hold')}
        held = fought([horse], ('pike', men, 'ShieldWall'))
    finally:
        forget()
    print(f'\nroster, (won, lost, side struck) of {n}: claim and control {beats}; light foot beside heavy v pikes: round {round_side}, in the line {in_line}; '
          f'hammers v spears {hammers_v_spears}; horse v plate by role {ridden}, v braced pikes {held}')
    for claim, (subject, control) in beats.items():
        assert subject[0] > n / 2 and control[1] > n / 2, f'{claim}: {subject}, control {control}'
    assert round_side[2] > n / 2 > in_line[2] and round_side[0] > in_line[0]
    assert hammers_v_spears[1] > n / 2 and held[1] > n / 2
    assert ridden[None][0] > ridden[None][1] and ridden['Hold'][1] > ridden['Hold'][0], f'horse on plate foot: {ridden}'


def test_men_sent_round_a_side_do_what_the_same_men_in_line_do_not(monkeypatch):
    """Game-state, lane mass_battle, ~15 s. 600 heavy foot and 300 light foot against 600 pikes who stand as wide as the heavy foot, so going round is the only way to their side. Sent round
    (`Flanker`), the light foot strike the pikes on the side in most fields and the field is won far oftener than with the same men left in line, who never reach it; a unit of light foot
    standing at that side keeps them off it. n 40 an arm, the bouts the season fights. Falsifier: the order earns no more than the line, or a guard makes no difference."""
    from modules.mass_battle import orchestration
    n, bouts, face, struck = 40, table.deployment()['max_bouts'], orchestration._contact_face, set()
    monkeypatch.setattr(orchestration, '_contact_face', lambda d, *x: (lambda f: (f != 'F' and struck.add(d.troop_type), f)[1])(face(d, *x)))
    pikes, guard = UnitRow('pike', 'pike', 600.0, width=6, depth=2), UnitRow('guard', 'light_infantry', 300.0)

    def fought(role, *foes):
        foe = OrderOfBattle(foes, drawn=tuple((u.name, u.name, u.troops) for u in foes))
        won = lost = side = 0
        for seed in range(n):
            struck.clear()
            band = field_degree(_field(_oob(('heavy_infantry', 600, None), ('light_infantry', 300, role)), foe, _EVEN, seed, 'round', bouts))
            won, lost, side = won + (band == WON), lost + (band == LOST), side + ('pike' in struck)
        return won, lost, side
    sent, in_line, met = fought('Flanker', pikes), fought(None, pikes), fought('Flanker', pikes, guard)
    print(f'\n(won, lost, the pikes struck on the side) of {n}: sent round {sent}, in line {in_line}, sent round at a guarded side {met}')
    assert sent[2] > n / 2 > in_line[2] and met[2] < sent[2] / 2
    assert sent[0] > in_line[0] + n / 4 and sent[0] > met[0]


def test_foot_who_press_laden_foot_do_not_charge_them(monkeypatch):
    """Game-state, lane mass_battle, ~3 s. 600 light foot told to press meet 600 heavy foot, whom armour slows: they close faster than on men unladen, and it is still no charge, so nobody is asked to stand
    against one. Control: half as many shock horse charge the same men in every field. n 5. Falsifier: a load that turns a press into a charge."""
    from modules.mass_battle import orchestration
    reads, charged = orchestration._pair_reads, []
    monkeypatch.setattr(orchestration, '_pair_reads', lambda *a: (lambda out: (charged.extend(r[1].troop_type for r in out if r[8]), out)[1])(reads(*a)))

    def charges(*unit, **orders):
        """In how many of five fields that unit charged the heavy foot."""
        fields = 0
        for seed in range(5):
            charged.clear()
            row = UnitRow(unit[0], unit[0], float(unit[1]), role=unit[2], **orders)
            _field(OrderOfBattle((row,), drawn=((unit[0], unit[0], float(unit[1])),)), _oob(('heavy_infantry', 600, None)), _EVEN, seed, 'press', table.deployment()['max_bouts'])
            fields += unit[0] in charged
        return fields
    assert table.carry_factors_of('heavy_infantry')[1] < 1.0, 'control: armour slows them'
    assert charges('light_infantry', 600, None, standing_orders=(('immediate', {'stance': 'aggressive'}),)) == 0
    assert charges('cavalry', 300, 'Shock') == 5


def test_a_wiped_screen_no_longer_takes_the_arrows():
    """Game-state, lane mass_battle, ~2 s. Archers shoot a small horse screen with a pike block behind it: once the screen is wiped, or has fled, its atom is
    no target, so the volleys that follow land on the block (before the close fix a dead atom stayed the nearest target and the block lost
    nothing for the rest of the field). Falsifier: the block loses none of its men over 18 ticks."""
    from modules.mass_battle.hierarchy.units import Army, Unit
    from modules.mass_battle.orchestration import run_battle
    lost = []
    for seed in range(3):
        sh = Unit.of_type('archers', 'Line', 2, (60, 12), troops=300, width=6, depth=2, advance_dir=1, stance='hold', unit_type='ranged')
        screen = Unit.of_type('cavalry', 'Line', 2, (72, 12), troops=30, width=3, depth=2, advance_dir=-1, stance='hold', unit_type='melee')
        block = Unit.of_type('pike', 'Line', 2, (85, 12), troops=300, width=6, depth=2, advance_dir=-1, stance='hold', unit_type='melee')
        ua = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[sh], dr=1)
        ub = Army(name='B', faction='B', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[screen, block], dr=1)
        with rngsource.using(_draw.seeded(_draw.H2('p5dead', seed))):
            run_battle(ua, ub, max_ticks=18)
        assert screen.cur_troops <= 0 or screen.routed, 'the control: the screen was wiped, or broke and ran'
        lost.append(300 - block.cur_troops)
    assert max(lost) > 1.0, f'the block lost {lost}: the dead screen still takes the volleys'


def test_only_shock_horse_draws_the_will_check_into_a_set_wall():
    """Game-state, lane mass_battle, ~5 s. Light cavalry (mounted, `charge` 0) meets a braced pike wall frontally: the matchup table has no
    row for the pair (no `horse_light` row), so it draws no will check to close (`close` draws) and has no first-tick impact; the same wall met
    by the shock horse draws its will check. Both arms are in melee with the wall in the same fields (a `melee` event), so the absence is the
    class's. n 100. THIS IS NOT A REFUSAL: light horse still CLOSES with the wall (no row, so the plain contact draw), and a premise run saw it
    do so in 100 of 100 fields and rout the wall in 80 of 100. That light horse rides into a set wall is an OPEN GAP (no `horse_light` row),
    which this test observes and does not assert away."""
    from modules.mass_battle.config import SIDE_B_START_ROW
    from modules.mass_battle.hierarchy.units import Army, Unit
    from modules.mass_battle.orchestration import run_battle
    from modules.mass_battle.resolution import tracing

    def contacts(horse, seed):
        att = Unit.of_type(horse, 'Line', 2, (SIDE_B_START_ROW, 12), troops=200, width=4, depth=2, advance_dir=1)
        wall = Unit.of_type('pike', 'Line', 2, (SIDE_B_START_ROW + 10, 12), troops=200, width=4, depth=2, advance_dir=-1,
                            instructions=('brace', 'hold'))
        ua = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[att], dr=1)
        ub = Army(name='B', faction='B', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[wall], dr=1)
        with rngsource.using(_draw.seeded(_draw.H2('b1963_light', seed))), tracing() as ev:
            run_battle(ua, ub)
        return sum(1 for e in ev if e.get('cat') == 'draw' and e.get('kind') == 'close'), sum(1 for e in ev if e.get('cat') == 'melee')
    assert table.troop_class('light_cavalry') == 'horse_light' and table.matchup_row('horse_light', 'foot_pike', 'charge_front_braced') is None
    n, closes_shock, closes_light, checked = 100, 0, 0, 0
    for s in range(n):
        c_shock, m_shock = contacts('cavalry', s)
        c_light, m_light = contacts('light_cavalry', s)
        closes_shock += c_shock
        closes_light += c_light
        checked += bool(m_shock) and bool(m_light)
    print(f'\nB19.63 light horse v set wall, n={n}: close draws shock horse {closes_shock}, light horse {closes_light}; both fought the wall in {checked}')
    assert checked >= n // 2, f'the horse met the wall in only {checked} of {n} fields'
    assert closes_shock >= n // 2, 'the control: the shock horse draws its will check against the set wall'
    assert closes_light == 0, f'the light horse drew {closes_light} will checks against a set wall'


def test_men_marching_abreast_on_a_narrower_enemy_reach_him():
    """Game-state, lane mass_battle, ~2 s. Four bodies of heavy foot side by side march on one narrower body that stands its ground: turning toward it they shoulder together, and they still strike it about when one of
    them marching alone does; halfway there they still stand in one line, each on its own ground. Falsifier: they come to a stand short of the enemy, each stopping his neighbour's whole step (until 2026-12-28 these four
    had struck nobody by tick 90), or the wings cut in and come up behind the centre."""
    from modules.mass_battle import orchestration
    from modules.mass_battle.hierarchy.units import Army, Unit

    def arrives(cols):
        def body(kind_men, place, way, stance, width, depth):
            return Unit.of_type('heavy_infantry', 'Line', 2, place, troops=kind_men, width=width, depth=depth, advance_dir=way, stance=stance, unit_type='melee')
        a, b = (Army(name=n, faction=n, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=u, dr=1)
                for n, u in (('A', [body(2000, (225, c), -1, 'balanced', 10, 2) for c in cols]), ('B', [body(600, (190, 190), 1, 'hold', 6, 1)])))
        with rngsource.using(_draw.seeded(_draw.H2('abreast', 1))):
            began, halfway = [u.centroid() for u in a.units], None
            for t in range(1, 73):
                orchestration.run_battle(a, b, max_ticks=1)
                if t == 18:
                    halfway = [u.centroid() for u in a.units]
                if b.units[0].halted_cells:
                    return t, began, halfway
        return None, began, halfway
    (alone, _b, _h), (abreast, began, halfway) = arrives((190,)), arrives((175, 185, 195, 205))
    print(f'\nfirst blow: one body at tick {alone}, four abreast at tick {abreast}; halfway they stand at {halfway}')
    assert alone is not None and abreast is not None and abreast <= alone * 1.25
    rows = [r for r, _c in halfway]
    assert max(rows) - min(rows) < 1 and all(abs(now - then) < 1 for (_r, now), (_q, then) in zip(halfway, began)), 'the line broke up on the march'


def test_a_storm_is_fought_with_one_hand_until_there_is_a_breach():
    """Game-state, lane mass_battle, ~10 s. 1,500 townspeople behind a whole wall: a thousand men never carry it and ten thousand do. A man on a ladder has one hand for his weapon, so heavy foot leave the pole arm for
    their dagger; through a breach (a wall worn until it covers nobody) the pole arm serves, and three to one take from raised heavy foot what they seldom take at a whole wall. Falsifier: the heavy foot storm with the
    voulge in hand, or the breach makes no difference."""
    from modules.mass_battle.core.contact_draw import hand_and_weapon
    from modules.mass_battle.hierarchy.units import Army, Unit
    kit = (('heavy_infantry', 0.45), ('crossbow', 0.25), ('cavalry', 0.2), ('levy', 0.1))

    def rows(men, kit, least=1):
        out = []
        for t, share in kit:
            n = max(least, math.ceil(men * share / 2000))
            out += [UnitRow(f'{t}-{i}', t, men * share / n, role={'crossbow': 'Support', 'cavalry': 'Flanker'}.get(t)) for i in range(n)]
        return OrderOfBattle(tuple(out), drawn=tuple((u.name, u.name, u.troops) for u in out))

    def falls(men, garrison, walls, n):
        won = 0
        for seed in range(n):
            inp = MassBattleInput(weights=((men / 1000,), (1.5,)), territory='T4', fort_level=1.0, stances=_EVEN, walls_dr=walls, origin=None, geography=_GEO, condition_scale=_SCALE,
                                  orders_of_battle=(rows(men, kit), garrison), max_bouts=table.deployment()['max_bouts'])
            won += field_degree(massbattle.resolve_field(inp, _draw.seeded(_draw.H2('storm', seed)))) == WON
        return won
    foot = Unit.of_type('heavy_infantry', 'Line', 2, (60, 12), troops=300, width=6, depth=2)
    host = Army(name='A', faction='A', power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[foot], dr=1)
    in_the_field = hand_and_weapon(foot)[1]
    host.climbing = True
    assert (in_the_field, hand_and_weapon(foot)[1]) == ('voulge', 'dagger')
    raised = rows(1500, (('heavy_infantry', 1.0),), 3)
    few, many = falls(1000, None, None, 10), falls(10000, None, None, 3)
    whole, breach = falls(4500, raised, None, 10), falls(4500, raised, 0, 10)
    print(f'\ntown falls: to 1,000 {few} of 10, to 10,000 {many} of 3; raised heavy foot to 4,500: whole wall {whole} of 10, breach {breach} of 10')
    assert few <= 1 and many == 3 and breach >= 8 and whole <= breach - 4


def test_an_overwhelming_storm_goes_on_to_its_end(monkeypatch):
    """Game-state, lane mass_battle, ~25 s. One of the storms a forced war threw away (seed 1, season 7): 13,944 men, half of them levy, against 4,534 townspeople behind a whole wall. They carry it, and it costs
    them more than twice what the same field costs through a breach, over four battles each. While a wall covered its men to the end of the battle, whoever still stood on it, they were beaten. All the while no man still in the fight stands in an enemy, or
    in a friend of another unit who is still in it, though the broken slip back between their friends. Falsifiers: `Unit.wall_carried` False, and the storm is lost; `Unit.close_ranks` fills a place once emptied, and men stand in one another."""
    from modules.mass_battle import orchestration
    kit = (('cavalry', 920), ('cavalry', 900), ('crossbow', 1154), ('crossbow', 1130), ('heavy_infantry', 1123), ('heavy_infantry', 1122), ('heavy_infantry', 1122), ('levy', 6473))
    rows = tuple(UnitRow(f'{t}-{i}', t, n, role={'cavalry': 'Flanker', 'crossbow': 'Support', 'levy': 'Reserve'}.get(t)) for i, (t, n) in enumerate(kit))
    resolve, closest = orchestration.resolve_engagements, []

    def watched(unit_a, unit_b, pairs, t=None):
        stand = [(side, i, p) for side, army in enumerate((unit_a, unit_b)) for i, u in enumerate(army.units) if u.present and not u.routed for _c, p, men in u.iter_cells() if men > 0]   # a place whose men are all gone holds no man
        near = {}
        for side, i, p in stand:
            near.setdefault((int(p[0] // 2), int(p[1] // 2)), []).append((side, i, p))
        closest.append(min((math.dist(p, q) for (r, c), here in near.items() for dr in (-1, 0, 1) for dc in (-1, 0, 1) for side, i, p in here
                            for s2, i2, q in near.get((r + dr, c + dc), ()) if (side, i) != (s2, i2)), default=9.0))
        return resolve(unit_a, unit_b, pairs, t=t)
    monkeypatch.setattr(orchestration, 'resolve_engagements', watched)

    def field(walls, seed):
        inp = MassBattleInput(weights=((13.944,), (4.534,)), territory='T4', fort_level=1.0, stances=_EVEN, walls_dr=walls, origin=None, geography=_GEO, condition_scale=_SCALE,
                              orders_of_battle=(OrderOfBattle(rows, drawn=tuple((u.name, u.name, u.troops) for u in rows)), None), max_bouts=table.deployment()['max_bouts'], entry_stamina=(0.85, 1.0))
        return massbattle.resolve_field(inp, _draw.seeded(_draw.H2('eight', seed)))
    walled, breached = ([field(walls, s) for s in range(4)] for walls in (3, 0))
    cost, cheap = (sum(_SCALE - f.attacker.share for f in fields) for fields in (walled, breached))
    print(f'\nlost of a thousand, over four battles: at the wall {cost / 4}, through a breach {cheap / 4}; the closest two came {min(closest):.3f}')
    assert [field_degree(f) for f in (*walled, *breached)] == [WON] * 8
    assert cost > 2 * cheap > 0
    assert len(closest) > 60 and min(closest) > 0.99, min(closest)      # men a pitch apart, less the float guard


def test_a_wall_is_not_open_ground():
    """Game-state, lane mass_battle, < 1 s. Horse at a gallop upon one end of a line of townspeople: on open ground it is a charge, on their flank. Where they hold a wall it is neither; where a file of it has nobody steady left the man beside
    the gap is taken in the flank again, and the man farther off is not. Falsifier: `_momentum_speed` reads a stormer's gallop, or `Unit.behind_wall` is False, as both were while every storm of a town opened with a charge of horse."""
    from modules.mass_battle.core.contact_draw import _momentum_speed
    from modules.mass_battle.hierarchy.units import Army, Unit
    from modules.mass_battle.orchestration import _cell_arcs, _contact_face
    army = lambda name, unit: Army(name=name, faction=name, power=4, command=4, discipline=5, discipline_start=5, morale=6, morale_start=6, units=[unit])
    horse = Unit.of_type('cavalry', 'Line', 2, (40, 46), troops=200, width=2, depth=2, advance_dir=-1)
    folk = Unit.of_type('light_infantry', 'Line', 2, (40, 40), troops=600, width=6, depth=2, advance_dir=1)
    host, _town = army('A', horse), army('B', folk)
    end, rider = max(folk.cell_ids(), key=lambda c: c[1]), sorted(horse.cell_ids())[0]
    at = folk.cell_positions()[end]
    horse._node_pos = {c: (at[0] + i // 2, at[1] + 1 + i % 2) for i, c in enumerate(sorted(horse.cell_ids()))}
    horse._facing = (0.0, -1.0)
    horse.cell_last_speed = dict.fromkeys(horse.cell_ids(), 3)
    read = lambda c: (_momentum_speed(horse, [rider]) > 1, _cell_arcs(horse, folk, {c: [rider]}).get(c), _contact_face(folk, horse, [c], [rider]))
    in_the_open = read(end)
    host.climbing = True
    on_the_wall = read(end)
    folk.break_cell(next(c for c in folk.cell_ids() if c[1] == end[1] - 1 and c[0] == 0))
    folk.break_cell(next(c for c in folk.cell_ids() if c[1] == end[1] - 1 and c[0] == 1))
    print(in_the_open, on_the_wall, read(end))
    assert in_the_open[0] and in_the_open[1] != 'front' and in_the_open[2] != 'F', in_the_open
    assert on_the_wall == (False, 'front', 'F')
    assert read(end)[1:] == in_the_open[1:] and folk.behind_wall(horse, [min(folk.cell_ids())])


def test_a_garrison_stands_as_wide_as_the_storm(monkeypatch):
    """Game-state, lane mass_battle, < 5 s. The 30,312 a forced war sent against 6,057 townspeople: at their wall the town stands as wide as the whole storm, in the ranks it keeps in the field and with no man more or fewer; through a breach it
    stands as in the open. A garrison wider than the storm does not draw in, and archers posted behind a wall's first line are not spread. Falsifier: `orderofbattle.manned` hands the garrison back as it came, and the town's line is a fifth of the storm's."""
    kit = (('cavalry', 920), ('cavalry', 900), ('crossbow', 1154), ('crossbow', 1130), ('heavy_infantry', 2237), ('heavy_infantry', 2234), ('heavy_infantry', 2233), ('levy', 9752), ('levy', 9752))
    rows = OrderOfBattle(tuple(UnitRow(f'{t}-{i}', t, float(n)) for i, (t, n) in enumerate(kit)))
    fields = []
    monkeypatch.setattr(massbattle, '_run_and_grade', lambda a, b, *_a, **_k: fields.append((a, b)))

    def storm(mine, theirs, walls=3):
        massbattle.resolve_field(MassBattleInput(weights=((30.312,), (6.057,)), territory='T4', fort_level=1.0, stances=_EVEN, walls_dr=walls, origin=None, geography=_GEO, condition_scale=_SCALE, orders_of_battle=(mine, theirs)))
        return fields[-1]

    def files(units):
        return sum(len({c for _r, c in u.cell_ids()}) for u in units)

    def ranks(army):
        return [len({r for r, _c in u.cell_ids()}) for u in army.units]
    (stormers, town), (_through, breached) = storm(rows, None), storm(rows, None, 0)
    front = files(u for u in stormers.units if u.troop_type != 'crossbow')
    assert 0.98 * front <= files(town.units) <= front and files(breached.units) < front / 3, (front, files(town.units), files(breached.units))
    assert ranks(town) == ranks(breached) and town.total_troops() == breached.total_troops()
    foot = OrderOfBattle(tuple(UnitRow(f'u{i}', 'heavy_infantry', 3000.0) for i in range(3)))
    guard = OrderOfBattle((UnitRow('s', 'spearmen', 3000.0), UnitRow('t', 'archers', 3000.0)))
    (_few, wide), (_many, thin), (_open, field) = storm(OrderOfBattle((UnitRow('a', 'heavy_infantry', 1000.0),)), guard), storm(foot, guard), storm(foot, guard, 0)
    assert [files([u]) for u in wide.units] == [files([u]) for u in field.units]
    assert files([thin.units[0]]) > 2 * files([field.units[0]]) and files([thin.units[1]]) == files([field.units[1]])
    # A storm wider than the field, one that fills it but for its horse, a garrison with horse beside it, and a handful of spearmen before many archers: everybody finds a place on the field, and nobody stands in another.
    levies, horse = [UnitRow(f'l{i}', 'levy', 7700.0) for i in range(5)], UnitRow('h', 'cavalry', 2000.0)
    for army in (*storm(OrderOfBattle(tuple(UnitRow(f'l{i}', 'levy', 9500.0) for i in range(5))), None), *storm(OrderOfBattle((*levies, horse)), OrderOfBattle((UnitRow('s', 'spearmen', 2000.0), horse))),
                 *storm(foot, OrderOfBattle((UnitRow('s', 'spearmen', 200.0), UnitRow('t', 'archers', 4000.0))))):
        stand = [p for u in army.units for p in u.cell_positions().values()]
        assert len(set(stand)) == len(stand)
