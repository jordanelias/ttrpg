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
    'pike': 'foot_pike',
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
