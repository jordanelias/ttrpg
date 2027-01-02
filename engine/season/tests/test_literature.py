"""LITERATURE (ED-IN-0653): a writing may say several things, and whoever reads it learns each of them as its writer's word."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import claims_seed
from ..data.verbs import VERB_TABLE
from ..decision.choose import named_in
from ..loop import witness
from ..data.rosters import UNKNOWN_HAND
from ..harness import probes as P
from ..harness.act_render import Words
from ..harness.chronicle import telling
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..queries.person_q import known_persons
from ..state.carriers import Act, Event, Record, Said, Tenure
from .test_playable_inquiry import _look

pytestmark = pytest.mark.notice_off      # as `test_vm_mat_d_paper.py`: what a reader comes to hold, not who happened to look

OWNER, READER, OTHER = "p_low", "p_mid", "p_high"
LINES = (("Hh", "calamity_blamed_on", "nobody"), ("Hh", "conquest_was", "a_taking"), ("Hh", "secession_was", "a_quarrel"))


def _book(writer, lines=LINES, tongue=None):
    said = [{"subject": s, "predicate": p, "value": v, "confidence": 100, "chain": [writer] if writer else []} for s, p, v in lines]
    return {"terms": lines[0][0], "said": said[0], **({"further": said[1:]} if said[1:] else {}), **({"tongue": tongue} if tongue else {})}


def _shelve(w, rid, holder, content):
    w.records[rid] = Record(rid, "Hh", "account", subject_matter=content)
    w.add_tenure(Tenure(f"t_{rid}", holder, rid, "hold", 0))


def _read(p):
    return [(c.subject, c.predicate, c.value) for c in p.ledger if c.source == "told_by" and (c.subject, c.predicate) in {x[:2] for x in LINES}]


def _give(w, d, rid, to, key="g"):
    out = _look(w, d, Act(id=key, actor=OWNER, verb="give", payload={"subject": rid, "to": to}), "Success")
    assert [e.kind for e in out] == ["record.given"], [e.kind for e in out]


def test_whoever_takes_a_longer_writing_in_hand_or_consults_it_learns_each_thing_it_says():
    """Given a book of three things, its new holder holds all three, each with the writer behind it; so does one who consults it where it is kept, and the book stays with its owner. Nobody's faith moves."""
    for how in ("given", "consulted"):
        w = P.tiny_world()
        d = SeasonDriver(w)
        _shelve(w, "rec:book", OWNER, _book(OTHER))
        p = w.persons[READER]
        before = (dict(p.conviction or {}), dict(p.pursuits or {}), p.scar)
        if how == "given":
            _give(w, d, "rec:book", READER)
        else:
            _look(w, d, Act(id="c", actor=READER, verb="research", payload={"subject": "rec:book"}), "Success")
            assert world_q.hold_force(w, "rec:book").subject == OWNER
        assert sorted(_read(p)) == sorted(LINES), (how, _read(p))
        assert {c.chain for c in p.ledger if (c.subject, c.predicate, c.value) in LINES} == {(OTHER,)}, how
        assert (dict(p.conviction or {}), dict(p.pursuits or {}), p.scar) == before, how


def test_a_writing_burned_after_it_was_consulted_leaves_what_was_read_and_stops_nothing():
    w = P.tiny_world()
    d = SeasonDriver(w)
    _shelve(w, "rec:book", OWNER, _book(OTHER))
    real = d.witness
    d.witness = lambda token, events: (w.records.pop("rec:book"), real(token, events))[1]      # gone between the reading and the days' telling
    _look(w, d, Act(id="c", actor=READER, verb="research", payload={"subject": "rec:book"}), "Success")
    (known,) = [dict(c.value) for c in w.persons[READER].ledger if c.predicate == "content:account"]
    assert len(known["further"]) == len(LINES) - 1


def test_whoever_has_a_longer_writing_from_the_first_day_has_read_it(monkeypatch):
    lines = tuple(("r_valoria", p, v) for _, p, v in LINES)
    row = claims_seed.SeedClaim("a_book", ("NPC-113",), None, None, None, "test", {"kind": "account", "content": _book(None, lines)})
    real = claims_seed.claims()
    monkeypatch.setattr(claims_seed, "claims", lambda: (*real, row))
    w = build_realm(0)
    held = {(c.subject, c.predicate, c.value) for c in w.persons["p_npc_113"].ledger if c.chain == (UNKNOWN_HAND,)}
    assert held == set(lines), held


def test_a_writing_is_read_whoever_wrote_it_or_nobody_knows_who():
    """By somebody since dead, by nobody who signed, and under the name of one who never wrote it. An unknown hand is no person: nobody can be known by it, and it is told as such."""
    for name in ("p_gone", None, OTHER):
        w = P.tiny_world()
        d = SeasonDriver(w)
        _shelve(w, "rec:book", OWNER, _book(name))
        _give(w, d, "rec:book", READER)
        p = w.persons[READER]
        assert sorted(_read(p)) == sorted(LINES), name
        assert {c.chain for c in p.ledger if (c.subject, c.predicate, c.value) in LINES} == {(name or UNKNOWN_HAND,)}
        assert UNKNOWN_HAND not in known_persons(p.ledger, READER)
    assert Words(w, telling(), {}).name(UNKNOWN_HAND) == "an unknown hand"
    assert named_in(Said(*LINES[0], 100, (UNKNOWN_HAND, OTHER))) == ("nobody", OTHER), "nobody is asked about an unknown hand"


def test_two_copies_may_differ_by_a_whole_thing_and_two_people_hold_each_in_good_faith():
    """The shortened copy's reader holds two things and no word of the third; the whole one's holds three."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    _shelve(w, "rec:whole", OWNER, _book(None))
    _shelve(w, "rec:short", OWNER, _book(None, LINES[:2]))
    _give(w, d, "rec:whole", READER, "g1")
    _give(w, d, "rec:short", OTHER, "g2")
    assert sorted(_read(w.persons[READER])) == sorted(LINES) and sorted(_read(w.persons[OTHER])) == sorted(LINES[:2])


def test_a_book_in_a_tongue_they_do_not_read_tells_its_holder_nothing_it_says(monkeypatch):
    """Taken in hand, consulted where it is kept, or had from the first day: who reads the tongue learns each thing; who does not knows what it is about and in what tongue, and nothing it says, by any road."""
    content = _book(None, tongue="old_einhir")
    for how in ("given", "consulted"):
        for reads in ((), ("old_einhir",)):
            w = P.tiny_world()
            d = SeasonDriver(w)
            _shelve(w, "rec:book", OWNER, content)
            p = w.persons[READER]
            p.tongues = reads
            if how == "given":
                _give(w, d, "rec:book", READER)
            else:
                _look(w, d, Act(id="c", actor=READER, verb="research", payload={"subject": "rec:book"}), "Success")
            assert sorted(_read(p)) == (sorted(LINES) if reads else []), (how, reads)
            (known,) = [dict(c.value) for c in p.ledger if c.subject == "rec:book" and c.predicate == "content:account"]
            assert known["terms"] == "Hh" and known["tongue"] == "old_einhir" and ("said" in known) == ("further" in known) == bool(reads), (how, known)
        # read out before a room by one who cannot read it, it tells the room no more than it tells them
        cite = Act(id="s", actor=OWNER, verb="speak", payload={"subject": OWNER, "cites": ("rec:unread",)})
        _shelve(w, "rec:unread", OWNER, content)
        spoken = Event("e", VERB_TABLE["speak"].emits_at("Success")[0], [], ["ROOT"], w.tick, degree="Success")
        said = []
        for w.persons[OWNER].tongues in ((), ("old_einhir",)):
            said += witness._told_items(w, spoken, cite, 100)
        assert ["further" in dict(x.value) for x in said] == [False, True], said
    first = claims_seed.claims()
    rows = [claims_seed.SeedClaim(f"a_book_{h}", (h,), None, None, None, "test", {"kind": "account", "content": content | {"terms": "r_valoria"}}) for h in ("NPC-113", "NPC-112")]
    monkeypatch.setattr(claims_seed, "claims", lambda: (*first, *rows))
    w = build_realm(0)
    told = {h: sum(c.chain == (UNKNOWN_HAND,) for c in w.persons[h].ledger) for h in ("p_npc_113", "p_npc_112")}
    assert told == {"p_npc_113": len(LINES), "p_npc_112": 0}, told      # the provost reads the old tongue; the tally clerk, a reciter's child, does not
