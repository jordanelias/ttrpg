"""WHILE THE HEAD OF A HOUSE IS HELD (after `ED-IN-0622`): whoever stands next in the house rules in their place, and gives it back when they are free. game-state. Lane: season_loop."""
from __future__ import annotations

from dataclasses import replace

from .. import epistemic
from ..boot.realm import build_realm
from ..loop.driver import SeasonDriver
from ..data.rosters import faction_prop_id
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, Event, Receipt, Record, Tenure
from ..state.ids import ROOT
from ..state.gate import _seat_grants, held_ruler, may_claim, may_keep, titles_held
from ..data.matrix import Step
from . import test_sentence as T

DUCHESS, SEAT, KING = "p_npc_050", "off_duchess_hafenmark", "p_npc_020"


def _taken():
    w = build_realm(0)
    d = SeasonDriver(w)
    w.add_tenure(Tenure("t_held", DUCHESS, "off_king", "detain", since=w.tick))
    w.discard_caches()
    return w, d, next(p for p in w.persons if may_keep(w, p, SEAT))


def _claims(w, d, who, day=1):
    d.lap, d.day = 0, day
    return d.resolve(T.mint_token(w, T.WriteClass.ACTS), [Act(f"rule{who}{day}", who, "succeed", payload={"subject": SEAT}, day=day)], w.fixtures.get("contest_max_depth"), scenes=None)


def _matter(w, d):
    w.step = Step.MATTER
    events = d.matter(T.mint_token(w, T.WriteClass.MATTER), [])
    w.discard_caches()
    return events


def _rules_for_her(w, d, nxt):
    assert any("succession.claimed" in [e.kind for e in _claims(w, d, nxt, day)] for day in range(1, 9))
    w.discard_caches()


def test_whoever_stands_next_rules_while_the_head_is_held_and_gives_it_back():
    w, d, nxt = _taken()
    p = w.persons[nxt]
    assert SEAT not in world_q.heirs_named(w, p), "they have not heard of it"
    p.ledger.append(Claim("c_taken", nxt, DUCHESS, "arrest.made", True, w.tick, "told_by", 90, "own"))
    assert SEAT in world_q.heirs_named(w, p)
    p.ledger[-1] = replace(p.ledger[-1], predicate="matter.determined")
    assert SEAT in world_q.heirs_named(w, p), "a court's sentence is word of it too"
    taken = Event("e_taken", "arrest.made", [Receipt("t_held", "set", "Act", "since")], ["ROOT"], w.tick)
    assert nxt in epistemic.told_of(w, taken), "they are told by name"
    next(t for t in w.tenures if t.id == "t_held").subject = KING
    w.discard_caches()
    assert nxt not in epistemic.told_of(w, taken), "CONTROL: of their own head's taking"
    next(t for t in w.tenures if t.id == "t_held").subject = DUCHESS
    w.discard_caches()
    other = next(x for x in w.persons if x not in (nxt, DUCHESS, KING) and w.seat_holds(x))
    assert [e.kind for e in _claims(w, d, other)] == ["succession.refused"], "CONTROL: nobody else may"
    assert any("succession.claimed" in [e.kind for e in _claims(w, d, nxt, day)] for day in range(1, 9)), "the house's own room hears them, and may take more than one asking"
    act = w.offices[SEAT].remit_acts[0]
    w.discard_caches()
    assert world_q.hold_force(w, SEAT).subject == nxt and _seat_grants(w, nxt, SEAT, act) and not _seat_grants(w, DUCHESS, SEAT, act)
    assert any(t.object == SEAT and t.live for t in w.seat_holds(DUCHESS)), "the post stays hers"
    next(t for t in w.tenures if t.id == "t_held").until = w.tick
    w.discard_caches()
    assert held_ruler(w, SEAT) is None and world_q.hold_force(w, SEAT).subject == DUCHESS
    assert _seat_grants(w, DUCHESS, SEAT, act) and not _seat_grants(w, nxt, SEAT, act), "given back the moment they are free"


def test_the_rule_kept_lapses_once_the_head_is_free_or_dead_and_not_before():
    """The seat is empty after a captive's death, and whoever may claim it may; it is their own again after a release."""
    for freed in (True, False):
        w, d, nxt = _taken()
        votes = {t: v for t, (h, v, _n) in world_q.town_votes(w).items() if h == DUCHESS}
        _rules_for_her(w, d, nxt)
        assert votes == {t: v for t, (h, v, _n) in world_q.town_votes(w).items() if h == DUCHESS}, "her towns vote as they did"
        keeper = lambda: any(t.object == SEAT and t.live for t in w.persons[nxt].tenures)
        _matter(w, d)
        assert keeper(), "CONTROL: she is held still"
        if freed:
            next(t for t in w.tenures if t.id == "t_held").until = w.tick
        else:
            w.write("exists", T.mint_token(w, T.WriteClass.MATTER), lambda: w.remove_person(DUCHESS), record_kind="Person", fieldname="exists", driver="Event", emits="person.died", subject=DUCHESS, causes=[ROOT])
        w.discard_caches()
        if not freed:
            claims = {t for p in w.persons.values() if p.id != nxt for t in [p.id] if may_claim(w, p.id, w.offices[SEAT], titles_held(w, p.id))}
            assert claims, "her heirs need not wait for the season to turn"
        ended = [e for e in _matter(w, d) if e.kind == "tenure.closed"]
        assert all((world_q.rule_given_back(w, e) == (SEAT, DUCHESS)) is freed for e in ended) and ended
        assert not keeper() and (getattr(world_q.hold_force(w, SEAT), "subject", None) == (DUCHESS if freed else None))


def test_whoever_keeps_it_and_is_taken_too_gives_way_to_the_next():
    w, d, nxt = _taken()
    _rules_for_her(w, d, nxt)
    w.add_tenure(Tenure("t_held2", nxt, "off_king", "detain", since=w.tick))
    w.discard_caches()
    _matter(w, d)
    after = [p for p in w.persons if may_keep(w, p, SEAT)]
    assert len(after) == 1 and after[0] not in (nxt, DUCHESS)


def test_word_that_the_rule_is_given_back_leaves_nobody_thinking_the_seat_empty():
    w, d, nxt = _taken()
    _rules_for_her(w, d, nxt)
    next(t for t in w.tenures if t.id == "t_held").until = w.tick
    w.discard_caches()
    ended = [e for e in _matter(w, d) if e.kind == "tenure.closed"]
    d.day = 1
    d.witness(T.mint_token(w, T.WriteClass.INTERIOR), ended)
    told = [p for p in w.persons.values() if any(c.subject == SEAT and c.predicate == person_q.TENURE_OPENED and c.when == w.tick for c in p.ledger)]
    assert told and not any(person_q.vacant_named(p.ledger, SEAT) for p in told) and all(DUCHESS in person_q.holders_named(p.ledger, SEAT) for p in told)


def test_taking_the_head_of_a_house_is_laid_to_whoever_it_was_done_for_and_told_to_their_house():
    """A captive duchess's own officer holds it against the King as well as against his officer, and it goes into the quarrel of the two houses, as whoever keeps her rule knows it. CONTROL: a taking of somebody
    who heads nothing and is nothing to them."""
    w, d, nxt = _taken()
    p, when = w.persons[nxt], w.tick
    king = lambda: person_q._harms(p, KING)
    before = king()
    p.ledger.append(Claim("c_else", nxt, KING, "arrest.made", True, when, "told_by", 90, "own", touched="p_npc_086"))
    assert king() == before, "CONTROL"
    p.ledger += [Claim("c_hers", nxt, DUCHESS, "arrest.made", True, when, "told_by", 90, "own"), Claim("c_his", nxt, KING, "arrest.made", True, when, "told_by", 90, "own", touched=DUCHESS)]
    assert sum(king()) < sum(before)
    assert any("succession.claimed" in [e.kind for e in _claims(w, d, nxt, day)] for day in range(1, 9))
    w.discard_caches()
    house, crown = (faction_prop_id(f) for f in ("Hafenmark", "Valorsmark"))
    assert world_q.head(w, house) == nxt and any(i == "c_his" for _when, _grade, i in world_q.harms_between(w, p, house, crown))


def test_word_of_an_arrest_says_in_whose_name_it_was_made(monkeypatch):
    """The officer who takes the Duchess at the King's court does it for the King: whoever hears of it holds it as the deed of both."""
    w = build_realm(0)
    d = SeasonDriver(w)
    officer, court = "p_npc_036", world_q.place_of(w, KING)
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.subject in (DUCHESS, officer):
            t.object = court
    w.records["wr"] = Record("wr", "off_king", "dispensation", subject_matter={"terms": DUCHESS, "to": [officer], "by": "off_king", "at": world_q.settlement_at(w, court), "force": "Success", "warrant": True})
    w.persons[officer].ledger.append(Claim("did", officer, "wr", "compliance.given", True, w.tick, "firsthand", 100, "own", doer=officer))
    monkeypatch.setattr(world_q, "issuer_of", lambda _w, rid: KING if rid == "wr" else None)       # no act made this paper
    monkeypatch.setattr(world_q, "issuing_seat", lambda _w, rid: "off_king" if rid == "wr" else None)
    d._goes_quietly = lambda *a: True
    w.discard_caches()
    d.lap, d.day = 0, 1
    events = d._serve(officer, "wr", None, w.fixtures.get("contest_max_depth"), arriving=True)
    assert [e.kind for e in events] == ["arrest.made"]
    happened = d.happen(events)
    d.keep_day(1)
    d.keep_holders(events)
    d.witness(T.mint_token(w, T.WriteClass.INTERIOR), happened)
    laid = {pid: {c.subject for c in p.ledger if c.predicate == "arrest.made" and c.touched == DUCHESS} - {DUCHESS} for pid, p in w.persons.items() if any(c.predicate == "arrest.made" for c in p.ledger)}
    assert laid[DUCHESS] == {officer, KING} and sum(got == {officer, KING} for got in laid.values()) >= 3, laid
