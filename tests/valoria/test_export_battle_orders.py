"""The battle-orders artifact (`engine/engine_params/battle_orders.json`) round-trips behind `tools/export_battle_orders.py --check`, carrying the squad's
closed sets of conditions and responses (B30.04)."""
import json
import os
import sys
from pathlib import Path

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, ROOT)

import export_battle_orders as ebo  # noqa: E402
from engine.substrate import battle_orders as bo  # noqa: E402


def test_round_trip_carries_the_squad_sets():
    assert ebo.main(['--check']) == 0
    data = json.loads(Path(ebo.OUT).read_text(encoding='utf-8'))
    assert [m['name'] for m in data['conditions']] == list(bo.CONDITIONS) and len(bo.CONDITIONS) == 6
    assert [m['name'] for m in data['responses']] == list(bo.RESPONSES) and len(bo.RESPONSES) == 7
