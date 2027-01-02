"""The Chronicle's drawing together (`proposals/2027-01-01-chronicle.md`, section 3): a world with two strifes planted by hand, and what each person shares with each of them.
It is shown and not weighed: an offer to act on what is shared was built, counted and dropped (ED-WR-0138). `SHARES` is what `trouble_q.in_common` is to find in this world."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..harness import play_surface as PS
from ..harness import whole_view as V
from ..harness.act_render import Words
from ..harness.chronicle import telling
from ..loop.driver import SeasonDriver
from ..queries import trouble_q as Q
from ..queries import world_q as W
from ..state.carriers import OBEYED_WRIT, Act, Claim, Tenure
from ._no_old_quarrels import no_old_quarrels  # noqa: F401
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
    (HOUSE, HAFENMARK): {"wrong"},      # ED-IN-0656, an old wrong: this one and the next know that she had Reichard's post taken from her
    (ASKER, VARFELL): {"plea"},
    (TOWNSMAN, HAFENMARK): {"town"}, (HOUSEMAN, HAFENMARK): {"town", "wrong"},   # the second is of the lord's house too, and is here for the town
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


def _sits(w):
    return lambda seat: held.subject if (held := W.hold_force(w, seat)) is not None else None


def _shared(w, who, t):
    """What `who` shares with the strife of the one plea `t`."""
    return {what for what, _ in Q.in_common(w, w.persons[who], t.place, t.sides, _sits(w))}

@pytest.mark.usefixtures("no_old_quarrels")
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


def test_their_own_page_says_what_they_share_with_a_strife_as_they_know_it():
    """game-state. Beside a strife's card the page says what its reader has in common with it, by who they believe sits in a seat it names; to one who shares nothing it says nothing of the kind, and of a strife
    told as over neither; and a tie to somebody the card does not name is not given away."""
    w = two_strifes()
    plea = next(t for t in Q.every_trouble(w) if t.kind == "plea_unanswered" and t.sides == (HAFENMARK,))
    told = Q.StrifeTold(Q.STANDS, 0, None, None, (w.tick, 1))

    def page(who, predicate=Q.card_predicate(plea), value=told, more=()):
        p = w.persons[who]
        p.ledger = [c for c in p.ledger if c.id not in ("c_card", "c_seat")] + [Claim("c_card", who, plea.place, predicate, value, w.tick, "told_by", 90, "own"), *more]
        pages = PS.Pages(w)
        pages.words = pages.words_for(p)
        (line,) = [x for x in pages.news(p, everything=True) if "lies unanswered by" in x or "than obeyed" in x]
        return line
    hafenmark = PS.Pages(w).words_for(w.persons[FRIEND]).name(HAFENMARK)
    assert f"In common with it: {hafenmark} is a friend of theirs" in page(FRIEND)
    assert "it is their own town" in page(TOWNSMAN)
    assert "In common" not in page(STRANGER) and "In common" not in page(FRIEND, value=told._replace(state=Q.OVER))
    seat = next(h.object for h in w.seat_holds(HAFENMARK))
    of_a_seat = f"strife:seat_unobeyed:{seat}"
    assert f"{hafenmark} is a friend of theirs" in page(FRIEND, of_a_seat, more=(Claim("c_seat", FRIEND, seat, "held_by", HAFENMARK, w.tick, "told_by", 90, "own"),))
    assert "In common" not in page(FRIEND, of_a_seat, more=(Claim("c_seat", FRIEND, seat, "held_by", STRANGER, w.tick, "told_by", 90, "own"),)), "they think somebody else sits there, and the page told them better"
    filed = next(r for r, rec in w.records.items() if r == "pet_own")
    mine = next(t for t in Q.every_trouble(w) if t.kind == "plea_unanswered" and t.sides == (VARFELL,))
    asker, seats = w.persons[ASKER], _sits(w)
    assert ("plea", VARFELL) in Q.in_common(w, asker, mine.place, mine.sides, seats)
    asker.ledger.append(Claim("c_no", ASKER, filed, W.PLEA_PREDICATE, W.REFUSED_PLEA, w.tick, "told_by", 90, "own"))
    assert ("plea", VARFELL) not in Q.in_common(w, asker, mine.place, mine.sides, seats), "answered, and still said to wait"
    away = w.persons[TOWNSMAN]
    next(t for t in away.tenures if t.kind == "contain" and t.live).object = W.containing_rung_of(w.persons[STRANGER])
    w.discard_caches()
    assert ("town", None) in Q.in_common(w, away, plea.place, plea.sides, seats), "a traveller's town is the one they live in"
    seat = next(h.object for h in w.seat_holds(HAFENMARK))
    w.add_tenure(Tenure("t_laid", STRANGER, seat, "oblige", since=0, payload={OBEYED_WRIT: "a_writ"}))
    assert ("sworn", HAFENMARK) not in Q.in_common(w, w.persons[STRANGER], plea.place, plea.sides, seats), "obedience to a writ is said to be an oath"


def test_the_record_says_who_else_took_a_part_and_what_they_share_with_it():
    """game-state. On the Chronicle's page a trouble names those who acted because of what opened it, its own sides left out: each with what they have in common with it, a stranger with nothing."""
    w = two_strifes()
    words = Words(w, telling(), {})
    acts, item_of = V._acts(w, words)
    plea = next(t for t in Q.every_trouble(w, w.tick - 1) if t.kind == "plea_unanswered" and t.sides == (HAFENMARK,))
    acts = {**acts, **{f"planted_{who}": {"who": who, "led": [item_of[plea.opened]]} for who in (FRIEND, STRANGER, HAFENMARK)}}
    (row,) = [r for r in V._troubles(w, words, item_of, acts) if r["opener"] == item_of[plea.opened]]
    shares = dict(map(tuple, row["took"]))
    assert HAFENMARK not in shares and shares[STRANGER] == [] and shares[FRIEND] == [f"{words.name(HAFENMARK)} is a friend of theirs"], row["took"]
