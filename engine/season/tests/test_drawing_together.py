"""The Chronicle's drawing together (`proposals/2027-01-01-chronicle.md`, section 3): a world with two strifes planted by hand, and what each person shares with each of them.
The drawing itself waits for the decks' first cards; `SHARES` is what it is to find in this world, and the test holds the world to it by the readings the game already has."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver
from ..queries import trouble_q as Q
from ..queries import world_q as W
from ..queries.person_q import addressees_of, grievance_against
from ..state.carriers import Act, Claim, Tenure
from .test_v19_plea import PLEADERS, _plead, _run

#: Two towns with lords of two houses, each of whom has left a plea unanswered: the strifes, by the lord asked.
VARFELL, HAFENMARK = "p_npc_052", "p_npc_050"
KING, KINSMAN, BYSTANDER, FRIEND, STRANGER, WRONGED, ASKER, TOWNSMAN, HOUSEMAN, HOUSE, UNTOLD = ("p_npc_020", "p_npc_031", "p_npc_030", "p_npc_032", "p_npc_004", "p_npc_012", "p_npc_002", "p_npc_008", "p_npc_071", "p_npc_072", "p_npc_087")
#: Who shares what with which strife, in the design's words. Nobody else in this world shares anything with a strife they have heard of.
SHARES = {
    (FRIEND, VARFELL): {"friend"}, (FRIEND, HAFENMARK): {"friend"},     # two strifes at once: both are shown, and they choose
    (KING, VARFELL): {"sworn"}, (KING, HAFENMARK): {"sworn"},           # both lords hold their seats of him
    (KINSMAN, HAFENMARK): {"kin"},
    (WRONGED, VARFELL): {"wrong"},
    (ASKER, VARFELL): {"plea"},
    (TOWNSMAN, HAFENMARK): {"town"}, (HOUSEMAN, HAFENMARK): {"town"},   # the second is of the lord's house too, and is here for the town
        **{(f"p_npc_{n:03d}", HAFENMARK): {"town"} for n in range(99, 108)}, **{(f"p_npc_{n:03d}", VARFELL): {"town"} for n in range(108, 116)},      # ED-WR-0130: the new people of the two towns
}


def two_strifes():
    """World 0 with the two pleas unanswered, and beside them: a friend of both lords; one Varfell's lord has wronged; one whose own plea waits on him; two living in Hafenmark's hungry town;
    a kinsman of Hafenmark's lord; the friend's own kinswoman, who has heard of both; the King, to whom both are sworn; one of Hafenmark's house; a stranger who has heard of both; and a friend of Hafenmark's lord who has heard nothing. NOT PLANTED: a case of someone's own waiting on a lord, the other half of the design's plea or case."""
    w = build_realm(0)
    d = SeasonDriver(w)
    lords = [_plead(w, d, pid, f"pet{i}") for i, pid in enumerate(PLEADERS[:2])]
    assert lords == [VARFELL, HAFENMARK], "premise: the two towns ask the two lords"
    own = {"record": "pet_own", "subject": W.containing_rung_of(w.persons[ASKER]), "to": VARFELL, "from": W.containing_rung_of(w.persons[ASKER])}
    w._subsistence_shortfall[ASKER] = {"grain"}
    assert _run(w, d, Act(id="own", actor=ASKER, verb="petition", payload=own)) == ["petition.filed"]
    for who, lord in ((FRIEND, VARFELL), (FRIEND, HAFENMARK), (UNTOLD, HAFENMARK)):
        w.add_tenure(Tenure(f"t_{who}_{lord}", who, lord, "tie", since=0))
    w.add_tenure(Tenure("t_kin", KINSMAN, HAFENMARK, "kin", since=0))
    w.persons[WRONGED].pursuits = {"doctrine": 5}
    w.persons[WRONGED].ledger.extend(Claim(f"c_wrong_{k}", WRONGED, VARFELL, k, True, 0, "firsthand", 100, "own") for k in ("record.forged", "requisition.taken", "transfer.made"))
    for who in (WRONGED, STRANGER, KINSMAN, BYSTANDER):      # each is told of the two pleas
        for n, rid in enumerate(("pet0", "pet1")):
            w.persons[who].ledger.append(Claim(f"c_told_{who}_{n}", who, rid, "petition.filed", True, 0, "told_by", 90, "own"))
    return w


def _shared(w, who, t):
    """What `who` shares with the strife of the one plea `t`, by the game's own readings."""
    (lord,), p = t.sides, w.persons[who]
    return {name for name, so in (
        ("town", W.settlement_at(w, W.containing_rung_of(p)) == t.place),
        ("kin", lord in W._kin_of(w, p)),
        ("friend", lord in W._friends_of(w, p)),
        ("sworn", who in W._sworn_retainers(w, w.persons[lord]) or lord in W._sworn_retainers(w, p)),
        ("wrong", grievance_against(p, lord, w.fixtures, w.tick).deeds > 0),
        ("plea", any(rec.kind == W.PETITION_RECORD_KIND and W.issuer_of(w, rid) == who and lord in addressees_of(rec.subject_matter) and not W.plea_closed(w, rid) for rid, rec in w.records.items())),
    ) if so}


def test_two_strifes_planted_by_hand_and_what_each_person_shares_with_them():
    """game-state. Two unanswered pleas are two strifes; of those who have heard of one, these and no others share a town, a tie, a wrong or a waiting plea with it. One of the lord's house, the friend's kinswoman
    and a stranger have heard and share nothing; a friend of the lord who has not heard is not among them."""
    w = two_strifes()
    rows = [t for t in Q.every_trouble(w) if t.kind == "plea_unanswered"]
    assert sorted(t.sides[0] for t in rows) == sorted((VARFELL, HAFENMARK)) and all(Q.strife_of(w, t, rows) == t for t in rows), rows
    found, heard = {}, set()
    for p in w.persons.values():
        for t, _ in ([] if p.is_cohort else Q.troubles_known(w, p, rows)):
            heard.add((p.id, t.sides[0]))
            if p.id not in t.sides and (shared := _shared(w, p.id, t)):
                found[p.id, t.sides[0]] = shared
    assert found == SHARES
    assert {(STRANGER, VARFELL), (STRANGER, HAFENMARK), (BYSTANDER, VARFELL), (BYSTANDER, HAFENMARK), (HOUSE, HAFENMARK)} <= heard
    assert W.faction_of(w, HOUSE) == W.faction_of(w, HAFENMARK) and FRIEND in W._kin_of(w, w.persons[BYSTANDER])
    (theirs,) = (t for t in rows if t.sides == (HAFENMARK,))
    assert _shared(w, UNTOLD, theirs) == {"friend"} and (UNTOLD, HAFENMARK) not in heard, "the control: the tie is there and the news is not"
