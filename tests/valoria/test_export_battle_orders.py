"""The battle-orders artifact (`engine/engine_params/battle_orders.json`) round-trips behind `tools/export_battle_orders.py --check`, and a squad
member's standing-order sheet (`queries/inputs.py::SquadMember`) is refused by name when a row names a condition or a response outside the
exported closed sets, or runs past `standing_order_cap` (B30.04). Each refusal is shown against a clean control sheet."""
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, ROOT)

import export_battle_orders as ebo  # noqa: E402
from engine.season.queries.inputs import SquadMember  # noqa: E402
from engine.substrate import battle_orders as bo  # noqa: E402


def test_round_trip_carries_the_squad_sets():
    assert ebo.main(['--check']) == 0
    data = json.loads(Path(ebo.OUT).read_text(encoding='utf-8'))
    assert [m['name'] for m in data['conditions']] == list(bo.CONDITIONS) and len(bo.CONDITIONS) == 6
    assert [m['name'] for m in data['responses']] == list(bo.RESPONSES) and len(bo.RESPONSES) == 7


def test_a_condition_with_no_text_is_refused_by_name(monkeypatch):
    from modules.mass_battle import orderofbattle
    monkeypatch.setattr(orderofbattle, 'SQUAD_CONDITIONS', orderofbattle.SQUAD_CONDITIONS + ('planted_condition',))
    with pytest.raises(SystemExit) as e:
        ebo.build()
    assert 'planted_condition' in str(e.value)


def _member(orders=(), **kw):
    return SquadMember(person='p', row=kw.get('row', 'front'), file=kw.get('file', 1), standing_orders=orders)


def test_a_sheet_is_refused_by_name_and_the_clean_one_loads():
    assert _member((('own_wounds', 'defensive'),) * bo.STANDING_ORDER_CAP).standing_orders          # control: the cap's own length loads
    cases = [
        ('an unknown condition', _member, ((('planted_cond', 'normal'),),), 'planted_cond'),
        ('an unknown response', _member, ((('round', 'planted_resp'),),), 'planted_resp'),
        ('more rows than the cap', _member, ((('round', 'normal'),) * (bo.STANDING_ORDER_CAP + 1),), 'standing_order_cap'),
    ]
    for what, make, args, needle in cases:
        with pytest.raises(ValueError) as e:
            make(*args)
        assert needle in str(e.value), what
    with pytest.raises(ValueError, match='file'):
        _member(file=0)
    with pytest.raises(ValueError, match='row'):
        _member(row='middle')
