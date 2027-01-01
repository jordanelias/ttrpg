"""WHERE THEY WENT (after `ED-IN-0622`): whoever sees somebody set out or arrive knows where to, and who did not knows no more than their home. game-state. Lane: season_loop."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..loop import witness
from ..loop.driver import SeasonDriver
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim
from . import test_sentence as T

KOLBRUN, KING, VOSS = "p_npc_033", "p_npc_020", "p_npc_036"


def test_who_saw_them_go_knows_where_to_and_nobody_else(monkeypatch):
    """Kolbrun leaves the barracks at Ehrenfeld for the King's town. Those there who saw it can say where to, and an officer who comes there learns it. CONTROL: the King, who saw nothing, still thinks they are at home."""
    w = build_realm(0)
    d = SeasonDriver(w)
    monkeypatch.setattr(witness, "notice", lambda *_a, **_k: None)      # whoever stands there sees it: the draw is not what is asked here
    home, town = world_q.settlement_at(w, world_q.place_of(w, KOLBRUN)), world_q.settlement_at(w, world_q.place_of(w, KING))
    assert home != town
    act = Act("go", KOLBRUN, "move", payload={"to": town}, day=1)
    d.lap, d.day = 0, 1
    events = d.resolve(T.mint_token(w, T.WriteClass.ACTS), [act], w.fixtures.get("contest_max_depth"), scenes=None)
    happened = d.happen(events)
    d.keep_day(1)
    d.keep_holders(events)
    d.witness(T.mint_token(w, T.WriteClass.INTERIOR), happened)
    saw = {pid: world_q.last_known(w, pid, KOLBRUN) for pid, p in w.persons.items() if pid != KOLBRUN and any(c.subject == KOLBRUN and c.predicate == "travel.set_out" for c in p.ledger)}
    assert saw and set(saw.values()) == {town}, saw
    assert KING not in saw and world_q.last_known(w, KING, KOLBRUN) == home, "CONTROL"
    assert world_q.whereabouts_told(w, VOSS, KOLBRUN, home) is not None


def test_a_lord_keeps_the_newest_word_of_whoever_they_hunt():
    """However full their memory, for as long as the warrant is remembered. CONTROLS: older word of them, and word of somebody they have no business with."""
    king = build_realm(0).persons[KING]
    went = lambda n, who, when, to: Claim(n, KING, who, "travel.moved", True, when, "told_by", 50, "own", lap=1, touched=to)
    king.ledger += [Claim("c_w", KING, "rec:w", "content:dispensation", {"terms": KOLBRUN, "to": [VOSS], "warrant": True, "by": KING}, 0, "firsthand", 100, "own"),
                    went("old", KOLBRUN, 0, "set_s_031"), went("new", KOLBRUN, 1, "set_s_033"), went("other", "p_npc_050", 1, "set_s_028")]
    rank = person_q.held_longer(king, frozenset(), 2)
    assert {c.id for c in king.ledger if c.id in ("old", "new", "other") and rank(c) == 2} == {"new"}
