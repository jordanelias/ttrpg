"""v19 FIRST QUARRELS -- a world may open with the family from Skogheim or with whose walls (`deck/grievance.yaml`), each side holding its own account."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import tensions


@pytest.mark.parametrize("card,wronged,other,predicate", [
    ("card_family_taken", "p_npc_073", "p_npc_004", "took_the_family_of_skogheim"),
    ("card_whose_walls", "p_npc_036", "p_npc_070", "keeps_ehrenfeld"),
])
def test_a_world_opens_with_the_quarrel_each_side_holding_its_own_account(card, wronged, other, predicate):
    rows = tuple(c for c in tensions.deck() if c.family != "grievance" or c.id == card)
    with tensions.deck_replaced(rows):
        w = build_realm(0)
    accounts = {who: {c.value for c in w.persons[who].ledger if c.predicate == predicate and c.subject == other} for who in (wronged, other)}
    assert all(len(v) == 1 for v in accounts.values()) and accounts[wronged] != accounts[other], accounts
    assert any(t.kind == "commit" and t.live and t.object.startswith("goal_grievance_") for t in w.tenures if t.subject == wronged)
