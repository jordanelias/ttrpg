"""v17 M.D2: WHAT IS WRITTEN IS READ WHEN IT ARRIVES. A rider makes three days a leg, so what is written over two legs on day 10 is read on day 16, and on no day before.

The world is `test_travel.py`'s: the Duke at S-001 (`HOME`), and the man he writes to at S-006 (`FAR`), two legs away, or S-009 (`NEAR`), one."""

from __future__ import annotations

import pytest

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ..data.days import REPLY, WROTE
from ..data.matrix import Step, WriteClass
from ..epistemic import Seen
from ..harness.flat_fold import flat_fold
from ..harness.probes import apparatus_receipt
from ..loop import resolve as R
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import LETTER_LAPSED
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, Event, Letter, Record, Said, Tenure
from ..state.gate import Change, death_subjects
from ..state.ids import ROOT
from ..state.world import decode, encode
from ._dispatch_realm import mend_order
from .test_travel import FAR, HOME, NEAR, STAYS, WHO, _drive, _move, _world as _roads

DUKE, SEAT = "p_high", "off_duke"


def _world(news=True, **where):
    """`news`: the Duke's order rests on it (`_order`); a test of a man who has heard nothing asks for none. `{person: where he stands}`; the Duke at `HOME`, the man at `FAR`. Nobody misses what is told in his town (`notice_arm` off): what is asked here is the day."""
    w = flat_fold(_roads())
    w.fixtures = w.fixtures.sweep("notice_arm", "off")
    for pid, at in {DUKE: HOME, WHO: FAR, **where}.items():
        for t in w.tenures:
            if t.subject == pid and t.kind in ("contain", "reside"):
                t.object = at
    if news:
        mend_order(w, DUKE, WHO, HOME)
    return w


def _order(key="o1", to=WHO):
    return Act(key, DUKE, "dispatch", via=SEAT, payload={"subject": to, "dest": HOME, "deed": "mend"})      # `_world` plants the news it rests on


def _heard(w, pid):
    """The `(season, day)` of every claim `pid` holds of what an order says."""
    return sorted({(c.when, c.lap) for c in w.persons[pid].ledger if c.predicate == "content:dispensation"})


def _writ(w):
    (rid,) = [r.id for r in w.records.values() if r.kind == "dispensation"]
    return rid


def test_an_order_written_on_day_10_over_two_legs_is_known_on_day_16_and_not_before():
    w = _world(**{STAYS: HOME, "p_mid": FAR})
    _drive(w, [(DUKE, 10, _order())])
    assert w.acts.get("o1").sent_to == WHO, [(e.kind, e.day) for e in w.log]
    assert _heard(w, DUKE) == [(0, 10)], "its writer has it at once"
    assert _heard(w, STAYS) == [(0, 10)], "and so has whoever stood in the room"
    assert _heard(w, WHO) == [(0, 16)], "the man it names learns of it when it comes"
    assert _heard(w, "p_mid") == [(0, 16)], "and so, of a decree, do his neighbours"
    assert w.under_way == [] or all(x.until > (0, 90) for x in w.under_way)
    assert not any(c.predicate == "seen" and "o1" in str(c.value) for c in w.persons[WHO].ledger)


def test_it_is_not_answered_before_it_comes():
    w2 = _world()
    seen = []

    def choose(p, v, s, ask):
        if p.id == WHO:
            seen.append((d.day, world_q.writs_addressed(w2, w2.persons[WHO]), len(w2.under_way)))
        return [_order()] if p.id == DUKE and d.day == 1 else []
    d = SeasonDriver(w2)
    d.season(choose, None, contest_max_depth=1)
    assert [day for day, writs, _n in seen if writs == (_writ(w2),)] == [19, 37, 55, 73], seen
    w3 = _world()
    seen3 = []
    _drive(w3, [(DUKE, 17, _order())], watch=lambda d, day: seen3.append((day, d.w.under_way and [x.until for x in d.w.under_way if x.to == WHO], world_q.writs_addressed(w3, w3.persons[WHO]))))
    assert (19, [(0, 23)], ()) in seen3, "written on day 17 it is still on its way when the next stretch opens"
    assert seen3[-1][2] == (_writ(w3),)


def test_an_answer_is_an_answer_only_once_the_letter_has_come():
    """v18 DAYS/1. The Duke argues a matter to him by letter on day 17; it comes on day 23. At the opening of day 19 a word back about it is one of his five, at day 37 it is the free first reply."""
    w, read = _world(), []

    def choose(p, v, s, ask):
        if p.id == WHO:
            read.append((d.day, world_q.reach_query(w, w.persons[WHO], world_q.letters_sent(w))("argue", {"subject": "S", "to": DUKE}).form))
        return []
    d = SeasonDriver(w)
    w.acts.append(Act("l_1", DUKE, "argue", payload={"subject": "S", "to": WHO}, form=WROTE, sent_to=WHO))
    w.log.append(Event("e_l1", "argument.won", [], ["l_1"], w.tick))
    w.under_way.append(Letter("e_l1", WHO, "reach", (0, 17), (0, 23)))
    d.season(choose, None, contest_max_depth=1)
    assert dict(read)[19] == WROTE and dict(read)[37] == REPLY, read


def test_a_letter_of_day_88_comes_on_day_4_of_the_next_season_and_a_saved_game_keeps_it():
    w = _world()
    _drive(w, [(DUKE, 88, _order())])
    assert _heard(w, WHO) == [] and [x.until for x in w.under_way if x.to == WHO] == [(1, 4)]
    back = decode(encode(w), w.fixtures).world
    assert back.under_way == w.under_way and back.content_hash() == w.content_hash()
    before = w.content_hash()
    kept, w.under_way[:] = list(w.under_way), []
    assert w.content_hash() != before, "what is on its way is part of the world"
    w.under_way[:] = kept
    _drive(w, [])
    assert _heard(w, WHO) == [(1, 4)] and w.under_way == []


def test_one_that_finds_its_reader_dead_comes_back_to_its_writer():
    w = _world()

    def die(d, day):
        if day == 12 and WHO in w.persons:
            w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Person", fieldname="exists", driver="Act", actor=WHO, emits=None,
                    change=Change(death_subjects(w, WHO, "person.died"), lambda: w.remove_person(WHO)))
            SeasonDriver.keep_day(d, day)
    _drive(w, [(DUKE, 10, _order()), (STAYS, 12, Act("u", STAYS, "utter", payload={"subject": "S"}))], watch=die)
    assert WHO not in w.persons
    assert [(c.subject, c.when, c.lap) for c in w.persons[DUKE].ledger if c.predicate == LETTER_LAPSED] == [(WHO, 0, 22)]
    assert not any(c.predicate == LETTER_LAPSED for pid, p in w.persons.items() if pid != DUKE for c in p.ledger) and w.under_way == []


def test_one_who_sets_out_before_it_comes_reads_it_on_the_day_he_arrives(monkeypatch):
    """He left `FAR` for `HOME` on day 10, two legs, and the letter reckoned to `FAR` for day 16 finds nobody there."""
    from ..harness.flat_fold import journeys_arrive
    journeys_arrive(monkeypatch)
    w = _world()
    _drive(w, [(WHO, 10, _move(HOME)), (DUKE, 10, _order())])
    assert [e.day for e in w.log if e.kind == "travel.moved"] == [24] and _heard(w, WHO) == [(0, 24)]


def test_one_written_to_a_man_on_a_road_is_taken_to_where_he_is_going():
    """The petition of day 10 to a man riding from `FAR` to `NEAR` until day 30: one leg from `HOME`, it would be there on day 13, and he reads it when he comes."""
    from ..loop.post import road_of, send
    from ..state.carriers import Underway
    w = _world()
    p = w.persons[WHO]
    for t in p.tenures:
        if t.kind == "contain":
            t.until = 0
    p.under_way = Underway(Act("ride", WHO, "move"), None, FAR, (0, 9), (0, 30), to=NEAR, by=(NEAR,))
    d = SeasonDriver(w)
    act = w.acts.append(Act("pet", DUKE, "petition", payload={"subject": WHO}, day=10, form="wrote", sent_to=WHO))
    e = Event("ev", "petition.filed", [], ["pet"], 0, day=10)
    d.act_of["ev"] = act
    w.step, token = Step.WITNESS, mint_token(w, WriteClass.INTERIOR)
    assert send(d, token, [(DUKE, e, "co_located"), (WHO, e, "document_key")], {}, "document_key") == [(DUKE, e, "co_located")]
    assert [(x.to, x.until) for x in w.under_way] == [(WHO, (0, 30))]
    assert road_of(w, e, DUKE, WHO)[:2] == (HOME, NEAR), "the road it may be taken on is the one it goes by (`witness.letter_taker`)"
    p.under_way = Underway(Act("ride", WHO, "move"), None, FAR, (0, 9), (0, 12), to=NEAR, by=(NEAR,))
    w.under_way.clear()
    send(d, token, [(WHO, e, "document_key")], {}, "document_key")
    assert [(x.to, x.until) for x in w.under_way] == [(WHO, (0, 13))]
    # and one riding to the very town it is written in reads it on arriving
    w.under_way.clear()
    p.under_way = Underway(Act("ride", WHO, "move"), None, FAR, (0, 9), (0, 30), to=HOME, by=(HOME,))
    d.act_of["ev2"] = w.acts.append(Act("word", DUKE, "tell", payload={"subject": WHO, "to": WHO}, day=10, form="reply", sent_to=WHO))
    told = Event("ev2", "news.told", [], ["word"], 0, degree=DEGREE_LABEL[Degree.SUCCESS], day=10)
    send(d, token, [(DUKE, told, "co_located")], {}, "document_key")
    assert (WHO, (0, 30)) in [(x.to, x.until) for x in w.under_way]


def test_one_taken_on_the_road_is_read_by_its_taker_when_it_reaches_him_and_by_nobody_it_was_for():
    """v18 DAYS/1 with NOTICE/4: the letter of day 10 to `WHO`, two legs off, is taken by a man one leg off: he has it on day 13."""
    from ..loop.post import deliver, send
    w = _world(p_mid=NEAR)
    d = SeasonDriver(w)
    act = w.acts.append(Act("pet", DUKE, "petition", payload={"subject": WHO}, day=10, form="wrote", sent_to=WHO))
    e = Event("ev", "petition.filed", [], ["pet"], 0, day=10)
    d.act_of["ev"] = act
    w.step, token = Step.WITNESS, mint_token(w, WriteClass.INTERIOR)
    assert send(d, token, [("p_mid", e, "document_key")], {}, "document_key", {("p_mid", "ev"): "rec:pet"}, {(WHO, "ev")}) == []
    assert [(x.to, x.until, x.taken) for x in w.under_way] == [("p_mid", (0, 13), "rec:pet")]
    w.log.append(e)
    got = deliver(d, token, 18)
    assert [(who, ev.day) for who, ev, _ch in got.read] == [("p_mid", 13)] and got.taken == {("p_mid", "ev"): "rec:pet"}
    again = deliver(d, token, 90)
    assert not got.news and not (again.read or again.news or again.lapsed) and w.under_way == [], "one letter, one reader, once: it is not on its way to him it was for as well"


def test_a_petition_still_on_the_road_is_not_raised_again():
    from ..boot.realm import seed_seat_news
    w = _world()
    seed_seat_news(w)
    matter, p = STAYS, w.persons[WHO]
    said = {"terms": matter, "to": [DUKE]}
    assert DUKE in world_q.governors_named(w, p), "fixture: his lord is the Duke"
    p.ledger.append(Claim("c_filed", WHO, "rec_pet", "content:petition", said, 0, "firsthand", 100, "own", 10, doer=WHO))
    assert world_q.unfiled_matters(w, p, (matter,)) == (matter,), "control: his lord neither holds it nor is about to"
    w._first_by_subject["rec_pet"] = Event("ev", "petition.filed", [], ["pet"], 0, day=10)
    w.under_way.append(Letter("ev", "p_king", "document_key", (0, 10), (0, 40)))
    assert world_q.unfiled_matters(w, p, (matter,)) == (matter,), "control: another lord's copy"
    w.under_way.append(Letter("ev", DUKE, "document_key", (0, 10), (0, 40)))
    assert world_q.unfiled_matters(w, p, (matter,)) == ()


def test_what_no_road_can_take_is_known_lost_that_day(monkeypatch):
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: None)
    w = _world()
    _drive(w, [(DUKE, 10, _order())])
    assert _heard(w, WHO) == [] and w.under_way == []
    assert [(c.subject, c.lap) for c in w.persons[DUKE].ledger if c.predicate == LETTER_LAPSED] == [(WHO, 10)]


def test_the_answer_goes_back_to_its_giver_at_the_same_pace():
    from ._commit_helpers import answers_at
    w = _world()
    _drive(w, [(DUKE, 1, _order())])
    w.fixtures = _roads().fixtures                  # an answer has a band, which the flat fold gives none
    with answers_at():
        _drive(w, [(WHO, 5, Act("ans", WHO, "comply", payload={"subject": "rec:o1"}))])
    given = sorted({(c.when, c.lap) for c in w.persons[DUKE].ledger if c.predicate == "compliance.given"})
    assert given == [(1, 11)], given
    assert {(c.when, c.lap) for c in w.persons[WHO].ledger if c.predicate == "compliance.given"} == {(1, 5)}


def test_one_written_to_a_rider_who_arrives_in_the_same_stretch_is_read_where_he_rode_to(monkeypatch):
    """He leaves `FAR` on day 1 and is at `NEAR`, two legs away, on day 15; a petition of day 3 is there on day 6 and waits for him. By the stretch's end he is off the road, and it is of day 3 that it is asked."""
    from ..harness.flat_fold import journeys_arrive
    journeys_arrive(monkeypatch)
    w = _world()
    _drive(w, [(WHO, 1, _move(NEAR)), (DUKE, 3, Act("pet", DUKE, "petition", payload={"subject": SEAT, "to": WHO, "from": HOME}))])
    assert [e.day for e in w.log if e.kind == "travel.moved"] == [15]
    assert {c.lap for c in w.persons[WHO].ledger if c.predicate == "content:petition"} == {15}, [(e.kind, e.day) for e in w.log]


def test_what_the_dead_wrote_is_still_read():
    """The Duke writes on day 17 and dies on day 18, and nobody holds the paper any more; his man reads on day 23 what it says."""
    w = _world()

    def die(d, day):
        if day == 18 and DUKE in w.persons:
            w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Person", fieldname="exists", driver="Act", actor=DUKE, emits=None,
                    change=Change(death_subjects(w, DUKE, "person.died"), lambda: w.remove_person(DUKE)))
            SeasonDriver.keep_day(d, day)
    _drive(w, [(DUKE, 17, _order()), (STAYS, 18, Act("u", STAYS, "utter", payload={"subject": "S"}))], watch=die)
    assert DUKE not in w.persons and world_q.hold_force(w, _writ(w)) is None
    assert _heard(w, WHO) == [(0, 23)]


def test_a_letter_that_lapsed_over_the_turn_of_the_year_is_counted_from_the_day_it_was_found_out():
    from ..loop.post import deliver
    w = _world()
    d = SeasonDriver(w)
    w.tick, w.step = 1, Step.WITNESS
    w.acts.append(Act("pet", DUKE, "petition", payload={"subject": WHO}, day=80, form="wrote", sent_to=WHO))
    w.log.append(e := Event("ev", "petition.filed", [], ["pet"], 0, day=80))
    d.act_of["ev"] = w.acts.get("pet")
    w.under_way[:] = [Letter("ev", "p_dead", "document_key", (0, 80), (0, 86))]
    assert deliver(d, mint_token(w, WriteClass.INTERIOR), 18).lapsed == [(DUKE, e, "p_dead", 7)]


def _resign(w, day=10):
    """The Duke, standing at `HOME`, lays down the seat: done in person, and news of the realm."""
    _drive(w, [(DUKE, day, Act("rel", DUKE, "release", payload={"subject": SEAT}))])


def _knows(w, pid, predicate):
    return sorted({(c.when, c.lap) for c in w.persons[pid].ledger if c.predicate == predicate})


@pytest.mark.parametrize("pace, arrives", [(3, (0, 16)), (0, (0, 10))])
def test_news_of_the_realm_goes_by_rider_to_every_town_and_nobody_draws_to_hear_it(pace, arrives):
    """NEWS (v19): `notice_arm` on, as shipped, and everyone at `FAR` holds it the day a rider could bring it; at no pace it is known that day."""
    w = _world(**{STAYS: HOME, "p_mid": FAR})
    w.fixtures = w.fixtures.sweep("notice_arm", "on").sweep("days_per_leg_rider", pace)
    _resign(w)
    assert [(e.kind, e.day) for e in w.log if e.kind == "tenure.closed"] == [("tenure.closed", 10)]
    assert [_knows(w, pid, "tenure.closed") for pid in (WHO, "p_mid")] == [[arrives], [arrives]]
    assert _knows(w, STAYS, "tenure.closed") == [(0, 10)], "who stood there has it that day"


def test_what_came_of_a_contested_letter_reaches_its_writer_after_the_road_there_and_back():
    from ..loop.post import send
    w = _world()
    d = SeasonDriver(w)
    act = w.acts.append(Act("ex", DUKE, "give", payload={"subject": HOME, "to": WHO}, day=10, form="wrote", sent_to=WHO))
    e = Event("ev", "give.declined", [], ["ex"], 0, degree="Failure", day=10)
    d.act_of["ev"] = act
    w.step, token = Step.WITNESS, mint_token(w, WriteClass.INTERIOR)
    assert send(d, token, [(DUKE, e, "co_located")], {}, "document_key") == []
    assert sorted((x.to, x.until) for x in w.under_way) == sorted([(DUKE, (0, 22)), (WHO, (0, 16))])


def test_news_of_a_filled_seat_read_late_names_who_was_seated():
    """NEWS (v19): a conferral read by rider seats the man it seated in the reader's belief; it does not tell them the seat is empty."""
    from ..epistemic import hold_holder_news
    w = _world()
    for t in w.tenures:
        if t.object == SEAT:
            t.until = -1                                    # the seat has been empty
    held = Tenure("t_new", WHO, SEAT, "hold", since=0)
    w.add_tenure(held)
    e = Event("ev", "tenure.opened", [_receipt("t_new")], ["a"], 0, day=10)
    assert hold_holder_news(w, e, late=True) == ((SEAT, WHO),)
    held.until = 0
    closed = Event("ev2", "tenure.closed", [_receipt("t_new")], ["a"], 0, day=10)
    assert hold_holder_news(w, closed, late=True) == ((SEAT, None),), "control: a hold ended and given to nobody"


def _receipt(edge):
    from ..state.carriers import StateChange
    return StateChange(edge, "until", "Act")


def test_one_who_has_read_a_paper_is_still_told_what_is_since_done_with_it(monkeypatch):
    """NEWS (v19): a judge who read a petition hears by rider that it was docketed; that he holds its words is no word of that."""
    from ..loop.post import deliver, send
    from .. import epistemic
    monkeypatch.setitem(epistemic.EVENT_REACH, "matter.docketed", "realm")      # since ED-IN-0637 a docketing is served on its judge by name; what is read here is the riders' rule for any news of the realm
    w = _world()
    d = SeasonDriver(w)
    w.records["rec_pet"] = Record("rec_pet", HOME, kind="petition", subject_matter={"terms": STAYS, "to": [WHO], "from": DUKE})
    w.log.append(Event("made", "petition.filed", [apparatus_receipt(w, "rec_pet", "exists", "Act")], [ROOT], 0, day=1))
    w.log.append(e := Event("ev", "matter.docketed", [apparatus_receipt(w, "rec_pet", "matter", "Event")], ["made"], 0, day=1))
    w.persons[WHO].ledger.append(Claim("c_read", WHO, "rec_pet", "content:petition", {}, 0, "told_by", 100, "own", 1))
    w.step, token = Step.WITNESS, mint_token(w, WriteClass.INTERIOR)
    assert send(d, token, [(WHO, e, "reach")], {}, "document_key") == []
    assert [who for who, _e, _ch in deliver(d, token, 90).news] == [WHO]


def test_a_war_declared_from_abroad_is_heard_by_the_power_it_is_declared_on():
    """NEWS (v19): a declaration is made TO somebody: one made outside the realm reaches the head of the power named and, from their seat, their own country."""
    from ..boot.realm import build_realm
    from ..data.rosters import HEAD_SEAT, faction_prop_id
    from ..epistemic import CHANNEL_PREDICATES
    w = build_realm(0)
    abroad = next(p for p in sorted(w.persons) if (at := world_q.place_of(w, p)) and world_q.ancestry(w, at)[-1] != "r_valoria")
    head = world_q.hold_force(w, HEAD_SEAT["Varfell"]).subject
    heard = []
    for enemy in ("Varfell", None):
        act = w.acts.append(Act(f"decl_{enemy}", abroad, "declare", payload={"subject": faction_prop_id(enemy) if enemy else "nobody"}))
        e = Event(f"ev_{enemy}", "war.declared", [], [act.id], 0, day=1)
        w.log.append(e)
        heard.append(CHANNEL_PREDICATES["reach"](w, e, head))
    assert heard == [True, False], heard


def test_a_death_is_told_by_rider_to_those_it_touches_and_to_no_one_else():
    """AFTERMATH (v19): a man far off who is tied to the dead learns of the death when a rider could reach him; a stranger beside him does not (A-33: told, not announced)."""
    from ..loop.matter import _die
    w = _world(**{"p_mid": FAR, "p_high": HOME})
    w.add_tenure(Tenure("t_tie", WHO, DUKE, "tie", since=0))
    d = SeasonDriver(w)
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), DUKE)
    out = list(w._emitted_by_write)
    w.log.extend(out)
    d.lap = 0
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    for _ in range(3):
        from ..loop.post import deliver
        deliver(d, mint_token(w, WriteClass.INTERIOR), 90)
    holds = {pid: any(c.subject == DUKE and c.predicate == "person.died" for c in w.persons[pid].ledger) for pid in (WHO, "p_mid")}
    on_road = [x for x in w.under_way if x.to == WHO]
    assert holds["p_mid"] is False and (holds[WHO] or on_road), (holds, w.under_way)


def test_a_letter_that_found_its_reader_dead_says_so():
    """CHO-054: the writer learns that the one they wrote to is dead, not only that the letter came back."""
    w = _world()
    from ..loop.post import deliver
    d = SeasonDriver(w)
    w.tick, w.step = 1, Step.WITNESS
    w.acts.append(Act("pet", DUKE, "petition", payload={"subject": WHO}, day=80, form="wrote", sent_to=WHO))
    w.log.append(e := Event("ev", "petition.filed", [], ["pet"], 0, day=80))
    d.act_of["ev"] = w.acts.get("pet")
    w.under_way[:] = [Letter("ev", "p_dead", "document_key", (0, 80), (0, 86))]
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert [(c.subject, c.value) for c in w.persons[DUKE].ledger if c.predicate == LETTER_LAPSED] == [("p_dead", "dead")]


def test_a_lord_who_holds_word_that_their_town_is_taken_has_it_to_answer():
    """AFTERMATH (v19): the place is named to whoever it is owed to, and it is their occasion; a telling passed on is not."""
    w = _world()
    p = w.persons[DUKE]
    p.ledger.append(Claim("c_told", DUKE, FAR, "town.taken", True, 0, "told_by", 100, "own", 5, chain=("p_x",)))
    p.ledger.append(Claim("c_seen", DUKE, NEAR, "field.unopposed", True, 0, "told_by", 100, "own", 5))
    assert world_q.towns_lost(w, p) == ()
    p.ledger.append(Claim("c_owed", DUKE, FAR, "town.taken", True, 0, "told_by", 100, "own", 5))
    assert world_q.towns_lost(w, p) == (FAR,)


def test_the_dead_s_own_lord_is_told_and_an_heir_takes_up_his_wrong():
    """v19 AFTERMATH: whom he was bound to hears of the death though the bond ends with him; one kinsman takes up the wrong he held most."""
    from .. import epistemic as EP
    from ..loop.matter import _die
    w = _world()
    w.add_tenure(Tenure("t_bound", "p_mid", DUKE, "oblige", since=0))
    w.add_tenure(Tenure("t_kin", "p_low", DUKE, "kin", since=0, payload="sibling"))
    w.persons[DUKE].pursuits = {"doctrine": 5}      # `record.forged` runs against it (`test_cr88_duty_of_office::_judge`)
    w.persons[DUKE].ledger.append(Claim("c_wrong", DUKE, "p_other", "record.forged", True, 0, "told_by", 100, "own", 1, chain=("p_x",)))
    d = SeasonDriver(w)
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), DUKE)
    out = list(w._emitted_by_write)
    w.log.extend(out)
    d.lap, w.step = 0, Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    died = next(e for e in out if e.kind == "person.died")
    assert "p_mid" in EP.told_of(w, died)
    w.estates[DUKE] = {"tick": 0, "objects": ("rec:gone",), "bound": (), "quarrel": None}      # a paper destroyed since the death is nobody's to inherit
    assert world_q.estates_named(w, w.persons["p_low"]) == ()
    assert [c for c in w.persons["p_low"].ledger if c.subject == "p_other" and c.predicate == "record.forged"], w.persons["p_low"].ledger


def test_who_killed_one_they_held_dear_is_a_thing_to_answer():
    """v19 AFTERMATH: a mourner whose own ledger names the killer has that person to answer; a stranger to the dead has not."""
    from ..data.rosters import PERSON_DIED
    from ..queries.person_q import HAND_PREDICATE
    w = _world()
    for pid in ("p_low", "p_mid"):
        w.persons[pid].ledger.append(Claim(f"c_died_{pid}", pid, DUKE, PERSON_DIED, True, 0, "told_by", 100, "own", 5))
        w.persons[pid].ledger.append(Claim(f"c_hand_{pid}", pid, DUKE, HAND_PREDICATE, "p_other", 0, "told_by", 100, "own", 5))
    w.persons["p_low"].stance.append((DUKE, 2.0, 1.0))
    assert world_q.bereaved_by(w, w.persons["p_low"]) == ("p_other",)
    assert world_q.bereaved_by(w, w.persons["p_mid"]) == ()
    w.add_tenure(Tenure("t_sworn", "p_mid", DUKE, "oblige", since=0))
    w.persons["p_mid"].tenures[-1].until = w.tick        # ended by the death
    assert world_q.bereaved_by(w, w.persons["p_mid"]) == ("p_other",)


def test_an_heir_far_off_takes_up_the_quarrel_when_the_rider_reaches_them():
    """v19 AFTERMATH: the word that comes later brings what the word at once brings."""
    from ..loop.matter import _die
    w = _world(**{"p_low": FAR})
    w.fixtures = w.fixtures.sweep("days_per_leg_rider", 40)     # past this stretch
    w.add_tenure(Tenure("t_kin", "p_low", DUKE, "kin", since=0, payload="sibling"))
    w.persons[DUKE].pursuits = {"doctrine": 5}
    w.persons[DUKE].ledger.append(Claim("c_wrong", DUKE, "p_other", "record.forged", True, 0, "told_by", 100, "own", 1, chain=("p_x",)))
    d = SeasonDriver(w)
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), DUKE)
    out = list(w._emitted_by_write)
    w.log.extend(out)
    d.lap, w.step = 0, Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    heard = lambda: {c.predicate for c in w.persons["p_low"].ledger if c.subject in (DUKE, "p_other")}
    assert "record.forged" not in heard() and w.under_way, (heard(), w.under_way)
    w.tick, w.step = 1, Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert {"person.died", "record.forged"} <= heard(), (heard(), w.under_way)


def test_word_that_found_its_reader_dead_and_that_no_one_wrote_goes_back_to_no_one():
    """v19 AFTERMATH: a hunger death has no act behind it; its word to one since dead stops there."""
    from ..loop.post import deliver
    w = _world()
    d = SeasonDriver(w)
    w.tick, w.step = 1, Step.WITNESS
    w.log.append(Event("ev", "person.died", [], [ROOT], 0, day=80))
    w.under_way[:] = [Letter("ev", "p_gone", "document_key", (0, 80), (0, 86))]
    assert deliver(d, mint_token(w, WriteClass.INTERIOR), 90).lapsed == [] and w.under_way == []
    # nor does word of men levied from a town or of a post filled, which has an act behind it and no writer: whoever did it does not learn by it who has died
    w.acts.append(Act("done", DUKE, "recruit", payload={"subject": "army_x"}, day=80))
    for kind in ("men.levied", "tenure.opened", "succession.claimed"):
        w.log.append(Event(f"ev_{kind}", kind, [], ["done"], 0, day=80))
        w.under_way[:] = [Letter(f"ev_{kind}", "p_gone", "document_key", (0, 80), (0, 86))]
        assert deliver(d, mint_token(w, WriteClass.INTERIOR), 90).lapsed == [], kind


def test_a_town_entered_by_an_enemy_is_told_to_its_lord():
    """v19 AFTERMATH: through WITNESS: the holder of the town is told which town and has it to answer; the one who marched in has not."""
    w = _world()
    w.add_tenure(Tenure("t_town", DUKE, FAR, "hold", since=0))
    d = SeasonDriver(w)
    w.tick, w.step = 1, Step.WITNESS
    w.acts.append(act := Act("m", "p_mid", "march", payload={"subject": FAR}))
    w.log.append(e := Event("ev_m", "field.unopposed", [], ["m"], 1, day=5))
    d.act_of["ev_m"] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), [e])
    for _ in range(2):
        w.tick += 1
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), [])
        if world_q.towns_lost(w, w.persons[DUKE]):
            break
    assert world_q.towns_lost(w, w.persons[DUKE]) == (FAR,) and world_q.towns_lost(w, w.persons["p_mid"]) == ()
    assert world_q.takers_heard(w, w.persons[DUKE]) == ("p_mid",)
    q = [q for q in world_q.questions_for(w, w.persons[DUKE]) if (FAR, "Field") in q.classes]
    assert q and {(FAR, "Complaint"), ("p_mid", "Accusable")} <= set(q[0].classes), q


def test_the_lord_of_the_land_is_owed_a_town_that_is_seized_or_razed():
    """v19 AFTERMATH: a town has no hold of its own: its lord holds the land above, and is owed it though the taker now holds the town or the razing has closed its edge."""
    from .. import epistemic as EP
    w = _world()
    w.add_tenure(Tenure("t_land", DUKE, "D", "hold", since=0))
    w.add_tenure(Tenure("t_new", "p_mid", FAR, "hold", since=0))
    for kind in ("rung.seized", "rung.razed"):
        w.acts.append(Act(f"a_{kind}", "p_mid", "seize_place", payload={"subject": FAR}))
        e = Event(f"ev_{kind}", kind, [], [f"a_{kind}"], 0, day=1)
        w.log.append(e)
        if kind == "rung.razed":
            next(t for t in w.tenures if t.kind == "contain" and t.subject == FAR).until = 0
            del w.rungs[FAR]
        assert EP.told_of(w, e) == {DUKE}, kind


def test_the_heir_of_a_killing_can_name_the_killer():
    """v19 AFTERMATH: the inherited grounds carry the sighting that names the doer."""
    from ..queries import person_q as PQ
    p = _world().persons[DUKE]
    p.pursuits = {"justice": 3.0}
    p.ledger.append(Claim("c_dead", DUKE, WHO, "person.died", True, 0, "firsthand", 100, "own", 1))
    p.ledger.append(Claim("c_hand", DUKE, WHO, PQ.HAND_PREDICATE, "p_mid", 0, "firsthand", 100, "own", 1))
    p.stance.append((WHO, 2.0, 1.0))
    got = PQ.strongest_wrong(p, SeasonDriver(_world()).w.fixtures, 0, {"p_mid", WHO})
    assert got is not None and got[0] == "p_mid" and (WHO, PQ.HAND_PREDICATE, "p_mid", None) in got[1], got


def test_a_death_in_a_fight_is_owed_like_any_other():
    """A fight's death is written on `body`, not `exists`: whom it touches are told all the same."""
    from .. import epistemic as EP
    from ..data.rosters import FELLED, UNTOUCHED
    from .test_cp_t03_02_band_ending_and_body import BYSTANDER, SUBJECT, _fight
    w, out, _ = _fight(UNTOUCHED, FELLED)
    died = next(e for e in out if e.kind == "person.died")
    w.add_tenure(Tenure("t_tie", BYSTANDER, SUBJECT, "tie", since=0))
    assert SUBJECT not in w.persons and BYSTANDER in EP.told_of(w, died)


def test_the_judge_over_a_town_is_owed_it_when_it_is_besieged():
    """The lord of the land and the lord who judges there are told, though only the siege is laid."""
    from .. import epistemic as EP
    from ..data.rosters import faction_prop_id
    from ..state.carriers import Office
    w = _world()
    w.add_tenure(Tenure("t_land", DUKE, "D", "hold", since=0))
    w.rungs["D"].kind = "territory"
    w.offices["off_lord"] = Office("off_lord", "Lord", "D", ["determine"], faction="Valorsmark")
    w.add_tenure(Tenure("t_bench", "p_low", "off_lord", "hold", since=0))
    w.offices["off_far"] = Office("off_far", "Cardinal", "D", ["determine"], faction="Church of Solmund")      # sits there, judges the whole realm
    w.offices["off_far"].scope_rung = "R"
    w.add_tenure(Tenure("t_far", "p_king", "off_far", "hold", since=0))
    w.acts.append(Act("m", "p_mid", "march", payload={"subject": FAR}))
    w.log.append(e := Event("ev_s", "siege.pressed", [], ["m"], 0, day=1))
    assert EP.told_of(w, e) == {DUKE, "p_low"}
    d = SeasonDriver(w)
    w.tick, w.step = 1, Step.WITNESS
    d.act_of["ev_s"] = w.acts.get("m")
    d.witness(mint_token(w, WriteClass.INTERIOR), [e])
    for _ in range(2):
        w.tick += 1
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), [])
    held = {c.predicate for c in w.persons[DUKE].ledger if c.subject == FAR}
    assert "siege.pressed" in held and "town.taken" not in held, held      # told of the siege; nothing is said to have fallen
    w.acts.append(Act("m2", "p_mid", "march", payload={"subject": FAR}, via="off_lord"))      # pressed through a Valorsmark seat: a Valorsmark judge hears nothing against it
    w.log.append(own := Event("ev_own", "siege.pressed", [], ["m2"], 0, day=1))
    assert EP.told_of(w, own) == {DUKE}
    w.add_tenure(Tenure("t_own", "p_king", FAR, "hold", since=0))
    w.add_tenure(Tenure("t_kin_side", "p_king", faction_prop_id("Valorsmark"), "commit", since=0))      # FAR is now held by the marching seat's own side
    assert EP.told_of(w, own) == frozenset()


@pytest.mark.parametrize("kind", ["arrest.made", "person.captured", "person.taken"])
def test_a_taking_is_told_by_name_to_the_captive_s_own(kind):
    """v19 PRIVATE CARDS: kin, friend and sworn lord of the one taken learn of it by rider, far off; a stranger does not, and no letter goes back to the taker."""
    from .. import epistemic as EP
    from ..state.carriers import Receipt
    w = _world(**{"p_low": FAR, "p_mid": FAR})
    w.add_tenure(Tenure("t_kin", "p_low", DUKE, "kin", since=0, payload="sibling"))
    w.add_tenure(Tenure("t_det", DUKE, SEAT, "detain", since=0))
    w.acts.append(Act("tk", "p_king", "arrest", payload={"subject": DUKE}))
    e = Event("ev_t", kind, [Receipt("t_det", "set", "Act", "until", None, None, 1)], ["tk"], 0, day=1)
    assert EP.told_of(w, e) == {"p_low"}


def test_news_goes_by_letter_and_an_argument_does_not():
    """LETTERS: a true word or a lie is written to somebody in another town, who reads it days later, holds it from its writer, and has had no sight of them. Nobody rolls for it: two who are apart have no talk.
    An argument with somebody who is not here cannot be had. CONTROL: one standing here is argued with."""
    w = _world(**{STAYS: HOME})
    duke = w.persons[DUKE]
    duke.ledger += [Claim(f"c_{k}", DUKE, HOME, f"stores:{k}", 7, 0, "firsthand", 90, "own") for k in ("salt", "iron")]
    duke.ledger.append(Claim("c_seen", DUKE, HOME, "seen", Seen(who=WHO), 0, "firsthand", 100, "own", lap=2))      # he takes them to be at his side still
    assert WHO in person_q.present_persons(duke.ledger, DUKE)
    reach = world_q.reach_query(w, duke, world_q.letters_sent(w))
    about = lambda verb, to: reach(verb, {"subject": HOME, "to": to}).shut
    assert about("argue", WHO) and not about("argue", STAYS) and not about("tell", WHO) and not about("lie", WHO)
    say = lambda verb, k, v: Act(f"{verb}1", DUKE, verb, payload={"subject": HOME, "to": WHO, "said": Said(HOME, f"stores:{k}", v, 90, ())})
    _drive(w, [(DUKE, 10, say("tell", "salt", 7)), (DUKE, 10, say("lie", "iron", 9))])
    got = {(c.predicate, c.value, c.chain, c.lap) for c in w.persons[WHO].ledger if c.subject == HOME and c.predicate in ("stores:salt", "stores:iron") and c.chain}
    assert got == {("stores:salt", 7, (DUKE,), 16), ("stores:iron", 9, (DUKE,), 16)}, [(e.kind, e.day) for e in w.log]
    assert not any(c.predicate == "seen" and getattr(c.value, "who", None) == DUKE for c in w.persons[WHO].ledger)
    assert not any(c.subject == HOME and c.chain for c in w.persons[STAYS].ledger) and not any(c.predicate == "news.told" for c in w.persons[STAYS].ledger), "whoever stood by learns neither what was written nor that it was"
    assert [(c.predicate, c.lap) for c in duke.ledger if c.subject == HOME and c.predicate == "news.told"][0] == ("news.told", 10), "its writer knows at once that they wrote"
    assert WHO not in person_q.present_persons(duke.ledger, DUKE), "and has found that their reader is not here"


def test_a_letter_finds_a_reader_who_has_just_come_and_a_prisoner_sends_none():
    """LETTERS: one chosen for a reader elsewhere, who stands in the writer's own town by the day it is written, is read that day and by them alone; the writer who took them to be at their side learns they were not.
    A prisoner may not write, and the fold refuses what they chose before they were taken."""
    from ..loop.post import send
    w = _world(**{STAYS: HOME, WHO: HOME})
    d = SeasonDriver(w)
    act = w.acts.append(Act("word", DUKE, "tell", payload={"subject": HOME, "to": WHO}, day=10, form=WROTE, sent_to=WHO))
    told = Event("ev", "news.told", [], ["word"], 0, degree=DEGREE_LABEL[Degree.SUCCESS], day=10)
    d.act_of["ev"] = act
    w.step, token = Step.WITNESS, mint_token(w, WriteClass.INTERIOR)
    fan = send(d, token, [(DUKE, told, "co_located"), (STAYS, told, "co_located")], {}, "document_key")
    assert {pid for pid, *_ in fan} == {DUKE, WHO} and not w.under_way
    duke = w.persons[DUKE]
    reach = lambda: world_q.reach_query(w, duke, {})("tell", {"subject": HOME, "to": "p_king"})
    was, sent = reach(), R._writes_to(w, act)
    duke.tenures.append(Tenure("held", DUKE, "off_king", "detain", since=0))
    assert (was.shut, sent) == (False, WHO) and reach().shut and R._writes_to(w, act) is None
