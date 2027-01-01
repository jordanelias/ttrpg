"""v17 LAW-2 (K08 data): the kinds of order. ORD-1 is the first reader and judges obedience; until then what is observed is the loaded rows
against the verb table the game runs on, and that each kind is addressed to one person (`13_content.md` D3)."""
import pytest

from engine.season.data import content
from engine.season.data.verbs import VERB_TABLE
from engine.season.gaps import Unspecified

# the deed each agreed kind names (`04_first_content.md` §3)
DEEDS = {"hold": "move", "carry_word": "tell", "mend": "restore", "attend": "move", "muster": "recruit", "drill": "order_unit", "see": "interview"}


def test_every_agreed_order_kind_names_a_deed_the_game_performs_and_one_addressee():
    rows = {o.id: o for o in content.order_kinds()}
    assert {k: o.deed for k, o in rows.items()} == DEEDS
    checked = 0
    for kid, o in rows.items():
        assert o.deed in VERB_TABLE, kid
        assert o.args[0] == "person", f"{kid}: the first argument is the one named person it is sent to"
        checked += 1
    assert checked == len(DEEDS)
    with pytest.raises(Unspecified, match="one named person"):
        content.parse_order_kinds({"ids": ["x"], "order_kinds": [{"id": "x", "deed": "march", "args": ["garrison", "place"], "obeyed": "y"}]})
