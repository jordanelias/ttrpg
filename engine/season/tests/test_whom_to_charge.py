"""WHOM A LORD CHARGES (after `ED-IN-0622`): what they remember of an officer's answers, and how they feel about them, counts against the others who could be charged with the same. game-state. Lane: season_loop."""
from __future__ import annotations

import random
from dataclasses import replace

from ..boot.realm import build_realm
from ..decision import assemble
from ..decision.choose import answers_had, charge_term, deliberation_memo, score_terms, whom_to_charge, _CHARGED
from ..queries import person_q, world_q
from ..state.carriers import Candidate, Claim

KING, VOSS, DUKE = "p_npc_020", "p_npc_052", "p_npc_070"


def _charged(king, n, who, answer, when=0):
    """The King's own paper `n` charging `who` with an arrest, and the answer he heard to it."""
    king.ledger += [Claim(f"c_p{n}", KING, f"rec:w{n}", "content:dispensation", {"terms": "x", "to": [who], "warrant": True, "by": KING}, when, "firsthand", 100, "own"),
                    Claim(f"c_a{n}", KING, f"rec:w{n}", answer, True, when, "told_by", 100, "own", lap=9)]


def _warrant(to, subject="p_npc_080"):
    return Candidate("warrant", subject, {"subject": subject, "to": to})


def test_another_is_preferred_to_one_who_has_refused_and_nobody_is_barred(monkeypatch):
    """Of two he feels alike about, whoever obeyed before one who refused, by a step an answer, and a copy of the charge at some effort reads the same; of two who never answered, whoever he likes better.
    CONTROLS: one who is the only choice loses nothing, whatever he remembers of them, and no other act is touched."""
    from ..decision import choose
    w = build_realm(0)
    king, fx = w.persons[KING], w.fixtures
    liking = {VOSS: 0.0, DUKE: 0.0}
    monkeypatch.setattr(choose, "feeling_toward", lambda _p, who, _fx: liking[who])
    worth = lambda *cands: [round(charge_term(c, {_CHARGED: whom_to_charge(king, list(cands), fx)}), 3) for c in cands]
    assert worth(_warrant(VOSS), _warrant(DUKE)) == [0, 0], "CONTROL: nothing remembered, nothing felt"
    liking[DUKE] = -3.0
    assert worth(_warrant(VOSS), _warrant(DUKE)) == [0, -3.0], "a rival is a poor choice before he ever refuses"
    liking[DUKE] = 0.0
    _charged(king, 1, DUKE, "compliance.withheld")
    _charged(king, 2, VOSS, "compliance.given")
    assert answers_had(king) == {DUKE: -1, VOSS: 1}
    good, bad = worth(_warrant(VOSS), _warrant(DUKE))
    assert good == 0 and bad < 0
    king.ledger.append(Claim("c_busy", KING, "rec:busy", "content:dispensation", {"terms": "y", "to": [VOSS], "warrant": True, "by": KING}, 0, "firsthand", 100, "own"))
    assert worth(_warrant(VOSS), _warrant(DUKE)) == [0, 0], "a step less for each person whoever obeyed is already out after: here it makes up for the other's refusal"
    king.ledger.pop()
    assert worth(_warrant(DUKE)) == [0] and worth(_warrant(DUKE), _warrant(VOSS, "p_npc_081")) == [0, 0], "CONTROL: he alone can be charged with it"
    strive = replace(_warrant(DUKE), operands={**_warrant(DUKE).operands, "effort": 2})
    assert worth(_warrant(VOSS), _warrant(DUKE), strive)[1:] == [bad, bad]
    memo = {**deliberation_memo(king, fx)}
    plain = score_terms(king, _warrant(DUKE), fx, memo)[1]
    memo = deliberation_memo(king, fx, [_warrant(VOSS), _warrant(DUKE)])
    assert round(score_terms(king, _warrant(DUKE), fx, memo)[1] - plain, 3) == bad, "and it weighs in the choice"
    order = lambda man, deed: Candidate("dispatch", man, {"subject": man, "deed": deed, "dest": "set_s_001"})
    assert worth(order(VOSS, "mend"), order(DUKE, "mend")) == [0, bad] and worth(order(VOSS, "muster"), order(DUKE, "muster")) == [0, 0], "anyone may mend; an army is its own commander's to raise"
    monkeypatch.setattr(choose, "opening_set", lambda *_a: [_warrant(DUKE), _warrant(VOSS)])
    seen: dict = {}
    q = world_q.questions_for(w, king)[0]
    choose.make_ranker(fx, draw=lambda *_a: random.Random(0), watch=lambda _p, _q, ranked, terms, _s: seen.update({c.operands["to"]: t[1] for c, t in zip(ranked, terms)}))(king, assemble(king, q, fx.get("view_k")))
    assert round(seen[DUKE] - seen[VOSS], 3) <= bad, ("and the chooser itself reads it", seen)
    assert whom_to_charge(king, [Candidate("tell", VOSS, {"to": VOSS}), Candidate("tell", DUKE, {"to": DUKE})], fx) == {}


def test_a_lord_remembers_how_their_orders_were_answered_for_a_year():
    """The paper and its answer outlast a full memory for a year, and no longer. CONTROL: another's order, and the answer to it, do not."""
    w = build_realm(0)
    king = w.persons[KING]
    _charged(king, 1, DUKE, "compliance.withheld")
    king.ledger += [Claim("c_o", KING, "rec:else", "content:dispensation", {"terms": "x", "to": [DUKE], "by": VOSS}, 0, "told_by", 100, "own"), Claim("c_oa", KING, "rec:else", "compliance.withheld", True, 0, "told_by", 100, "own")]
    kept = lambda tick: {c.id for c in king.ledger if c.subject in ("rec:w1", "rec:else") and person_q.held_longer(king, frozenset(), tick)(c) == 2}
    assert kept(3) == {"c_p1", "c_a1"} and kept(4) == set()


def test_no_second_officer_is_sent_after_somebody_until_word_comes_of_the_first():
    """He is out after them from the paper on. ENDS: his refusal, word of an arrest tried since, or a season gone by. CONTROLS: word of one tried before the paper; another lord's warrant."""
    w = build_realm(0)
    king, x = w.persons[KING], "x"
    hunted = lambda tick: {who for who, _sent in person_q.sent_after(king, tick)}
    tried = lambda when, lap: Claim(f"c_t{when}{lap}", KING, x, "arrest.refused", True, when, "told_by", 100, "own", lap=lap)
    _charged(king, 1, DUKE, "compliance.given", when=1)
    paper = king.ledger[-2]
    assert hunted(1) == hunted(2) == {x} and not hunted(3)
    king.ledger.append(tried(0, 5))
    assert hunted(1) == {x}, "CONTROL: tried before"
    king.ledger.append(Claim("c_by", KING, x, "arrest.made", True, 1, "told_by", 100, "own", lap=paper.lap + 1, touched="z"))
    assert hunted(1) == {x}, "CONTROL: an arrest the wanted one made"
    king.ledger.append(tried(1, paper.lap + 1))
    assert not hunted(1)
    _charged(king, 2, DUKE, "compliance.withheld", when=2)
    assert not hunted(2), "he refused"
    king.ledger.append(Claim("c_o", KING, "rec:o", "content:dispensation", {"terms": "y", "to": [DUKE], "warrant": True, "by": VOSS}, 2, "told_by", 100, "own"))
    assert not hunted(2), "CONTROL: another's warrant"
    from ..loop.effects_information import _officer_for
    w, wanted = build_realm(0), "p_npc_031"
    town = world_q.settlement_at(w, world_q.place_of(w, wanted))
    sends = lambda: _officer_for(w, KING, "off_king", wanted, town)
    nearest, other = sends(), {"p_npc_036": "p_npc_070", "p_npc_070": "p_npc_036"}[sends()]
    w.persons[KING].ledger.append(Claim("c_h", KING, "rec:h", "content:dispensation", {"terms": wanted, "to": [other], "warrant": True, "by": KING}, 0, "firsthand", 100, "own"))
    assert sends() == other != nearest, "a sentence goes to the officer already out after them, and to no second"


def test_whoever_is_told_to_take_somebody_weighs_what_that_person_is_to_them(monkeypatch):
    """A friend weighs against obeying and for refusing, somebody disliked the other way, a stranger nothing; their own lord weighs most of all, and a fellow officer of their house less. A weight, never a bar.
    CONTROLS: an order that names nobody it is done to; their own lord's order against a fellow officer, which is the house's own business."""
    from ..decision import choose
    from ..decision.choose import against_term
    w = build_realm(0)
    fx, lord = w.fixtures, "p_npc_052"
    jarl, = [w.persons[t.subject] for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_military_jarl"]
    fellow, = [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_skald_chief"]
    friend = next(x for x in person_q.known_persons(jarl.ledger, jarl.id) if x not in (lord, fellow, KING) and not person_q.officers_named(jarl, person_q.office_factions(jarl)).get(x))
    feels = {}
    monkeypatch.setattr(choose, "regard", lambda _p, who, _fx=None: feels.get(who, 0.0))
    twice = 2 * choose._in_steps(4.0, fx)      # an arrest is twice as grave a harm as a wound (`harm_grades`, ED-FA-0172)

    def weighs(whom, by=KING, verb="comply"):
        jarl.ledger.append(Claim("c_w", jarl.id, "rec:w", "content:dispensation", {"terms": whom, "to": [jarl.id], "warrant": True, "by": by, "touches": [whom] if whom else []}, 0, "told_by", 100, "own"))
        try:
            return against_term(jarl, Candidate(verb, "rec:w", {"subject": "rec:w", "issuer_seat": "off_king"}), fx, deliberation_memo(jarl, fx))
        finally:
            jarl.ledger.pop()
    assert weighs(friend) == 0 and weighs(None) == 0, "a stranger, and nobody"
    feels[friend] = 4.0
    assert (weighs(friend), weighs(friend, verb="evade / defy")) == (-twice, twice)
    feels[friend] = -4.0
    assert weighs(friend) == twice
    assert weighs(lord) < weighs(fellow) < 0
    assert weighs(fellow, by=lord) == 0, "CONTROL"
    monkeypatch.setattr(choose, "known_persons", lambda *_a: ())
    assert weighs(lord) < 0, "a lord they have only heard of is their lord"
