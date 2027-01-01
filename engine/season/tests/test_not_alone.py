"""WHAT CANNOT BE DONE ALONE IS NOT OFFERED (after `ED-IN-0622`): emptying a post no seat of theirs may empty, and a case against somebody already before a court. game-state. Lane: season_loop."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..queries import world_q
from ..queries.world_q import reach_query
from ..state.carriers import Record, Tenure

KING, ACCUSED = "p_npc_020", "p_npc_070"


def test_a_post_only_another_may_empty_is_not_offered_to_the_king():
    """A duke's post is not the King's to empty unless the duchy is his holding, and a post of the realm is Parliament's alone. CONTROLS: a lord of the King's own duchy; the duchy once it is his."""
    w = build_realm(0)
    king = w.persons[KING]
    shut = lambda seat, via: reach_query(w, king, {})("revoke", {"subject": seat}, via).shut
    assert shut("off_duke_varfell", "off_king") and shut("off_royal_marshal", "off_king")
    assert not shut("off_lord_terr_T18", "off_duke_valorsmark"), "CONTROL"
    w.add_tenure(Tenure("t_varfell", KING, w.offices["off_duke_varfell"].rung, "hold", 0))
    assert not shut("off_duke_varfell", "off_king"), "CONTROL: a duke of the King's own land"


def test_nobody_brings_a_case_against_someone_they_know_is_before_a_court(monkeypatch):
    """Their own case, or another's they have heard of. CONTROLS: another's they have not heard of; and the same person once the court is done with them."""
    w = build_realm(0)
    king = w.persons[KING]
    shut = lambda: reach_query(w, king, {})("open_case", {"subject": ACCUSED}, "off_king").shut
    assert not shut()
    w.records["rec:c"] = Record("rec:c", w.offices["off_king"].rung, "case", subject_matter={"terms": ACCUSED, "charge": None, "arrangement": None, "accuser": "p_npc_050"})
    w.docket.append({"date": None, "matter": ACCUSED, "case": "rec:c"})
    assert not shut(), "CONTROL: another's, unheard of"
    with monkeypatch.context() as m:
        m.setattr(world_q, "_docketed_in_ledger", lambda _w, p: [(None, (ACCUSED,))] if p is king else [])
        assert shut(), "another's they have heard of"
        file = w.records.pop("rec:c")
        assert not shut(), "CONTROL: its file is gone, and it may be brought afresh"
        w.records["rec:c"] = file
    w.records["rec:c"].subject_matter["accuser"] = KING
    assert shut()
    w.docket[-1]["matter"] = None
    assert not shut(), "CONTROL: it has been judged"
