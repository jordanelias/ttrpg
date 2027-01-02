"""WHERE THEY WENT (after `ED-IN-0622`): whoever sees somebody set out or arrive knows where to, and who did not knows no more than their home. game-state. Lane: season_loop."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..decision.budget import Allowance
from ..decision.choose import Ranked, pack_scenes
from ..loop.driver import SeasonDriver
from ..queries import person_q, world_q
from ..state.carriers import Act, Candidate, Claim, Record
from . import test_sentence as T

KOLBRUN, KING, VOSS = "p_npc_033", "p_npc_020", "p_npc_036"


def test_who_saw_them_go_knows_where_to_and_nobody_else():
    """Kolbrun leaves the barracks at Ehrenfeld for the King's town. Those there who saw it can say where to, and an officer who comes there learns it. CONTROL: the King, who saw nothing, still thinks they are at home."""
    w = build_realm(0)
    d = SeasonDriver(w)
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
    assert len(saw) >= 3 and set(saw.values()) == {town}, "everybody in the room with them, with no draw"
    assert KING not in saw and world_q.last_known(w, KING, KOLBRUN) == home, "CONTROL"
    assert world_q.whereabouts_told(w, VOSS, KOLBRUN, home) is not None


def test_a_lord_keeps_the_newest_word_of_whoever_they_hunt():
    """However full their memory, for as long as the warrant is remembered. CONTROLS: older word of them, and word of somebody they have no business with."""
    king = build_realm(0).persons[KING]
    went = lambda n, who, when, to: Claim(n, KING, who, "travel.moved", True, when, "told_by", 50, "own", lap=1, touched=to)
    king.ledger += [Claim("c_w", KING, "rec:w", "content:dispensation", {"terms": KOLBRUN, "to": [VOSS], "warrant": True, "by": KING}, 0, "firsthand", 100, "own"),
                    went("old", KOLBRUN, 0, "set_s_031"), went("new", KOLBRUN, 1, "set_s_033"), went("other", "p_npc_050", 1, "set_s_028")]
    rank = person_q.held_longer(king, frozenset(), 2)
    assert {c.id: rank(c) for c in king.ledger if c.id in ("old", "new", "other")} == {"old": 0, "new": 2, "other": 1}, "older word of anybody goes first"


def test_whoever_sent_the_officer_hears_in_their_report_where_the_wanted_went(monkeypatch):
    """The officer does not find them, is told at their home where they went, and the King learns it from the report he is owed, by no other letter. CONTROL: until it comes he thinks they are at home."""
    w = build_realm(0)
    d = SeasonDriver(w)
    home, town = world_q.settlement_at(w, world_q.place_of(w, KOLBRUN)), world_q.settlement_at(w, world_q.place_of(w, KING))
    w.records["wr"] = Record("wr", "off_king", "dispensation", subject_matter={"terms": KOLBRUN, "to": [VOSS], "by": "off_king", "at": home, "force": "Success", "warrant": True})
    w.persons[VOSS].ledger.append(Claim("did", VOSS, "wr", "compliance.given", True, w.tick, "firsthand", 100, "own", doer=VOSS))
    monkeypatch.setattr(world_q, "issuer_of", lambda _w, rid: KING if rid == "wr" else None)       # no act made this paper
    d.lap = 0

    def day(n, act):
        d.day = n
        events = d.resolve(T.mint_token(w, T.WriteClass.ACTS), [act], w.fixtures.get("contest_max_depth"), scenes=None) if act else d._serve(VOSS, "wr", None, w.fixtures.get("contest_max_depth"), arriving=True)
        happened = d.happen(events)
        d.keep_day(n)
        d.keep_holders(events)
        d.witness(T.mint_token(w, T.WriteClass.INTERIOR), happened)
        return events
    barracks = world_q.place_of(w, KOLBRUN)
    day(1, Act("go", KOLBRUN, "move", payload={"to": town}, day=1))
    next(t for t in w.tenures if t.kind == "contain" and t.live and t.subject == VOSS).object = barracks      # the officer comes there after they left
    w.discard_caches()
    assert world_q.last_known(w, KING, KOLBRUN) == home, "CONTROL"
    assert [e.kind for e in day(2, None)][:1] == ["arrest.refused"] and world_q.last_known(w, VOSS, KOLBRUN) == town, "told by those who saw them go"
    assert world_q.last_known(w, KING, KOLBRUN) == town, "and his report says so"


def test_nobody_known_to_be_in_custody_is_given_a_post_or_an_order():
    """A lord who heard somebody was taken, however long ago, gives them nothing to do until they hear of the pardon, but judges them still. CONTROL: before they hear, they may, and so they may whoever made an arrest."""
    w = build_realm(0)
    king = w.persons[KING]
    gifts = [Candidate("confer", "off_royal_steward", {"to": VOSS}), Candidate("dispatch", VOSS, {"subject": VOSS}), Candidate("determine", VOSS, {"subject": VOSS})]

    def given():
        offers = Ranked(gifts)
        offers.leans = lambda c: True
        packed = pack_scenes(king, offers, Allowance(5, wrote=5, day=1, last=90, end=90), w.fixtures, lambda *a: ":".join(map(str, a)))
        return sorted(a.verb for sc in packed for a in sc.acts)
    heard = lambda kind, when, whom=VOSS: king.ledger.append(Claim(f"c_{kind}{whom}", KING, VOSS, kind, True, when, "told_by", 90, "own", touched=whom))
    free = ["confer", "determine", "dispatch"]
    assert given() == free, "CONTROL"
    heard("arrest.made", -6, KOLBRUN)
    assert given() == free, "CONTROL: they made that arrest"
    heard("arrest.made", -5)
    assert given() == ["determine"]
    heard("detention.ended", w.tick)
    assert given() == free


def test_the_newest_sighting_is_believed_and_kept_however_late_an_older_one_is_heard():
    w = build_realm(0)
    king = w.persons[KING]
    here, home = (world_q.settlement_at(w, world_q.place_of(w, x)) for x in (KING, KOLBRUN))
    there = next(s for p in w.persons if (s := world_q.settlement_at(w, world_q.place_of(w, p))) not in (here, home, None))
    king.ledger.append(Claim("c_case", KING, "case", "case.opened", True, w.tick, "firsthand", 100, "own", doer=KING, touched=KOLBRUN))
    seen = Claim("c_seen", KING, KOLBRUN, "travel.moved", True, w.tick, "firsthand", 100, "own", 30, doer=KOLBRUN, touched=here)
    told = Claim("c_told", KING, KOLBRUN, "travel.ordered", True, w.tick, "told_by", 90, "own", 40, chain=(VOSS,), doer=KOLBRUN, touched=there, as_of=(w.tick, 5))
    king.ledger.append(told)
    w.discard_caches()
    assert world_q.last_known(w, KING, KOLBRUN) == there, "CONTROL: it is all they have heard, and an order's road is a road"
    king.ledger.append(seen)
    w.discard_caches()
    assert world_q.last_known(w, KING, KOLBRUN) == here
    rank = person_q.held_longer(king, set(), w.tick + 1)
    assert (rank(told), rank(seen)) == (0, 2), "whoever brings a case against them keeps the newest sighting alone"
