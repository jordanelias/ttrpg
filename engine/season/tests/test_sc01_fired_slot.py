"""v9 SC-01 FIRED-SLOT STEP -- *an `open_case` fills a fired slot, and a judge is asked about a docketed
matter* (`workplans/valoria_master_workplan_v9_part6.md` §SC-01, the v9 STEP paragraph; #453 pass-1
step 4; H-163 limit 2). Three parts, each with its [ASSUMPTION; medium; Jordan to correct] written
where the code reads it:
  (i)   `_eff_convene` gives the Date a holder, the convener's seat (`Act.via`);
  (ii)  `_eff_open_case` fills the nearest open slot of a sitting whose venue holds the matter
        (`world_q.slot_for`), and appends the dateless item only where none is open;
  (iii) `world_q.questions_for` asks each judge on a fired sitting's bench about its docketed matters
        (`world_q.sittings_before`), citing his `date.fired` claim, so a `determine` formed from it
        walks back to the firing.

The world is `test_u7_remit.py`'s (`probes.tiny_world`, one MATTER barrier): `p_high` holds `off_duke`
(rung and scope `D`) and stands in `S`; the party `p_mid` lives in `Hh` < `S` < `D`. Sittings are
convened at `S`, where the Duke stands, so CALENDAR's `date.fired` reaches his ledger (IN-29's
co-located channel); nobody stands at `D` itself.

THE FALSIFIERS (the plan's STEP FALSIFIER and STEP EXIT), each seen red before the reader landed and
green after, 2026-10-16:
  * a date with no holder still fires and lapses (a `date.fired`, no `docket.formed`, no slot) --
    beside a convened date, which now forms one (red before: the convened date lapsed too);
  * an `open_case` with no open slot holding the matter still appends the dateless item -- beside one
    that fills the slot (red before: it appended beside the slot);
  * a bench question names exactly the docketed matters before a sitting the judge heard fire, and
    nothing once the matter leaves the docket (red before: no such question);
  * THE STEP EXIT, W26's proof (`architecture/PLAN.md` W26, intent only), in one seeded run, twice,
    with an equal `World.content_hash()`.
ADDED AT THE B-N PHASE-1 REVIEW, each red on the step's tree and green after the fix in `world_q`:
  * a case on a matter that is no person (a rung) fills no slot and raises no sitting question, and a
    later case on a person fills the slot it left open (red before: the rung held the slot);
  * each sitting cites its OWN firing's claim; a later firing at the venue does not stand for an
    earlier one (red before: both cited the newer claim);
  * a slot emptied and refilled in one RESOLVE is asked under a new question id (red before: same id);
  * the off-bench control holds the firing's claim, so only `judging_set` keeps him off (mutation:
    the `judging_set` conjunct deleted -- red).
No test here asserts execution in the seed-0 realm (v9 §0.5's relaxed exit).
"""

from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..decision import opening_set
from ..gaps import Forbidden
from ..decision.choose import pack_scenes
from ..loop.driver import mint_token
from ..queries import world_q
from ..state.carriers import Claim, Rung, Tenure, View
from .test_u7_remit import (_judge_no_ruler, DUKE, JUDGE, OPENS, PARTY, SEAT, _act, _determine, _fold, _kinds, _knows, _open,
                            _world)

VENUE = "S"                     # where the Duke stands, inside his seat's scope `D`


def _convene(w, d, key="cv", venue=VENUE, via=SEAT):
    """A Date nobody called, the shape a corpus fixture builds: held by a seat, no list. v19 COURT: a computed `convene` calls a court only where something waits and lists it (`test_courts.py`), so the
    slot mechanics read here are a hand-built Date's."""
    did = f"d_{key}_{venue}"
    w.dates[did] = {"id": did, "venue": venue, "holder": via, "due_at": w.tick + 1, "fired": False}       # the season after: these tests turn the seasons over by hand
    return did


def _next_season_calendar(w, d):
    """The next season's barrier 1: the tick advances and CALENDAR runs (its Events reach the log)."""
    w.tick += 1
    return d.calendar(mint_token(w, WriteClass.CALENDAR))


def _sitting(w, d):
    """A convened sitting at `VENUE` that has fired and been witnessed: its date id."""
    did = _convene(w, d, key="cv" if w.tick == 0 else f"cv{w.tick}")
    cal = _next_season_calendar(w, d)
    d.witness(mint_token(w, WriteClass.INTERIOR), cal)
    return did


def _walks_to(w, e, target) -> bool:
    by_id = {x.id: x for x in w.log}
    stack, seen = list(e.causes), set()
    while stack:
        c = stack.pop()
        if c == target:
            return True
        if c in seen or c not in by_id:
            continue
        seen.add(c)
        stack.extend(by_id[c].causes)
    return False


# ======================================================================================
# (i) A CONVENED DATE HAS A HOLDER; A VACANT DATE STILL FIRES AND LAPSES
# ======================================================================================

def test_a_convened_date_is_held_by_the_conveners_seat_and_takes_what_waits_where_a_vacant_one_lapses():
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    out = _fold(w, d, _act("cv", "convene", via=SEAT, subject=VENUE, when=w.tick + 1))
    assert _kinds(out) == ["date.scheduled"], _kinds(out)
    did, = w.dates
    assert w.dates[did]["holder"] == SEAT, w.dates[did]
    # CONTROL, the plan's first falsifier clause: a date nobody holds, due the same season.
    w.dates["d_vacant"] = dict(id="d_vacant", venue="D", due_at=w.tick + 1, holder=None, fired=False)
    cal = _next_season_calendar(w, d)
    assert w.dates[did]["fired"] and w.dates["d_vacant"]["fired"]
    assert len([e for e in cal if e.kind == "date.fired"]) == 2, _kinds(cal)
    formed = [e for e in cal if e.kind == "docket.formed"]
    assert len(formed) == 1 and world_q.anchor_of(w, formed[0]) == VENUE, (
        f"the court's list takes the waiting item and nothing is formed for the vacant one: {_kinds(cal)}")
    assert [(i["matter"], i["date"]) for i in w.docket] == [(PARTY, did)], w.docket
    # The vacant date decided nothing: no slot names it; a called court takes no late case.
    assert world_q.open_slots(w, "D") == [] and world_q.open_slots(w, VENUE) == [] and world_q.sittings_before(w, w.persons[DUKE]) == []


# ======================================================================================
# (ii) OPEN_CASE FILLS THE SLOT, AND APPENDS ONLY WHERE NONE HOLDS THE MATTER
# ======================================================================================

def test_open_case_with_no_open_slot_holding_the_matter_still_appends_the_dateless_item():
    """The plan's second falsifier clause: today's shape where no sitting holds the matter -- in a world
    with no slot, and in one whose only open slot sits at a sibling settlement `S2` (`D` > `S2`), which
    does not hold `Hh`: the venue is the match key."""
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert w.docket == [{"date": None, "matter": PARTY, world_q.DOCKET_ARRANGEMENT: "arbitration",
                         world_q.DOCKET_PETITION: None,
                         world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0, world_q.DOCKET_CASE: "rec:oc"}], w.docket
    w, d = _world()
    w.rungs["S2"] = Rung("S2", "settlement")
    w.add_tenure(Tenure("t_s2", "S2", "D", "contain", since=0))
    did = _convene(w, d, venue="S2")
    _next_season_calendar(w, d)
    assert world_q.open_slots(w, "S2") == [{"date": did, "matter": None}]
    assert world_q.slot_for(w, PARTY) is None
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert w.docket == [{"date": did, "matter": None},
                        {"date": None, "matter": PARTY, world_q.DOCKET_ARRANGEMENT: "arbitration",
                         world_q.DOCKET_PETITION: None,
                         world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0, world_q.DOCKET_CASE: "rec:oc"}], w.docket


def test_open_case_fills_the_nearest_fired_slot_holding_the_matter_and_appends_nothing():
    w, d = _world()
    far = _convene(w, d, key="cv_far", venue="D")
    near = _convene(w, d, key="cv_near", venue=VENUE)
    _next_season_calendar(w, d)
    assert len(w.docket) == 2 and all(i["matter"] is None for i in w.docket), w.docket
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert len(w.docket) == 2, f"a dateless item was appended beside the slots: {w.docket}"
    filled, = world_q.docketed(w, PARTY)
    assert filled == {"date": near, "matter": PARTY, world_q.DOCKET_ARRANGEMENT: "arbitration",
                      world_q.DOCKET_PETITION: None,
                      world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0, world_q.DOCKET_CASE: "rec:oc"}, filled
    assert world_q.open_slots(w, "D") == [{"date": far, "matter": None}]
    # A second matter in the same duchy fills the far sitting's slot (`S`'s is taken).
    _knows(w, DUKE, "p_low")
    assert _kinds(_fold(w, d, _open("oc2", subject="p_low"))) == ["case.opened"]
    assert world_q.docketed(w, "p_low")[0]["date"] == far and len(w.docket) == 2, w.docket


# ======================================================================================
# (iii) THE BENCH IS ASKED ABOUT WHAT IS ON THE DOCKET, AND ABOUT NOTHING ELSE
# ======================================================================================

def test_a_bench_question_names_exactly_the_docketed_matters_of_a_sitting_its_judge_heard_fire():
    """The plan's third falsifier clause. Controls: an empty slot names nothing; a dateless docket item
    is no sitting; a person off the bench, or a judge who never heard the date fire, is not asked; and
    once the determination takes the matter off the docket the question is gone. (v9 SC-03b: `determine`
    is contested, so the bench is a strong judge -- `JUDGE` -- and the determination below opens.)"""
    w, d = _world(**JUDGE)
    duke = w.persons[DUKE]
    did = _sitting(w, d)
    heard, = [c for c in duke.ledger if c.predicate == "date.fired" and c.subject == VENUE]
    assert world_q.sittings_before(w, duke) == [], "an empty slot named a matter"
    # A dateless item for another matter: docketed, but before no sitting.
    w.docket.append({"date": None, "matter": "p_low", world_q.DOCKET_ARRANGEMENT: None,
                     world_q.DOCKET_PETITION: None})
    assert world_q.sittings_before(w, duke) == []
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    got = world_q.sittings_before(w, duke)
    assert [(g[0], g[1].id, g[2]) for g in got] == [(did, heard.id, (PARTY,))], got
    qs = world_q.questions_for(w, duke)
    q, = [q for q in qs if q.id == f"q:sitting:{did}:{PARTY}"]
    # B25.26: the summoned judge answers the sitting first, so it is `out[0]` and carries, after its own `Matter`, the standing occasions `questions_for`'s
    # splice stamps on the first question (`_stamped`): what it is ABOUT (`asked_about`) is still the matter alone. B25.03's exact-classes read was of a
    # question that sorted below the first.
    assert q is qs[0], [x.id for x in qs[:3]]
    assert (q.source, q.referents, q.classes[0], q.about, q.asked_about()) == ("claim_landed", (), (PARTY, "Matter"), heard.id, (PARTY,)), q   # B25.03: a Matter, no plain referent
    assert [rc for rc in q.classes if rc[1] == "Matter"] == [(PARTY, "Matter")], q.classes
    assert {m for m, c in q.classes if c == "Matter"} <= {i["matter"] for i in w.docket if i["date"] is not None}
    # Off the bench: the King stands outside the duchy and holds no judging seat.
    assert world_q.sittings_before(w, w.persons["p_king"]) == []
    # Off the bench WITH the firing heard: the copyist lives inside the venue (`Hh` < `S`), holds no
    # seat, and is handed the very claim the Duke holds -- only `judging_set` keeps him off.
    low = w.persons["p_low"]
    low.ledger.append(Claim("c_heard", "p_low", VENUE, "date.fired", True, w.tick, "firsthand", 100,
                            "own"))
    assert world_q.sittings_before(w, low) == [], "a person holding no seat was asked to judge"
    # A judge who never heard the sitting fire is not asked.
    kept = list(duke.ledger)
    duke.ledger[:] = [c for c in kept if c.predicate != "date.fired"]
    assert world_q.sittings_before(w, duke) == []
    duke.ledger[:] = kept
    # Determined: off the docket, and the question with it.
    out = _fold(w, d, _determine("dt"))
    assert _kinds(out) == ["matter.determined"] and out[0].degree in OPENS, out
    assert world_q.sittings_before(w, duke) == []
    assert not [q for q in world_q.questions_for(w, duke) if q.id.startswith("q:sitting:")]


def test_a_matter_that_is_no_person_fills_no_slot_and_raises_no_bench_question():
    """Only a matter `determine`'s party cell can clear may fill a slot: the one writer that empties a
    slot is `_eff_determine`, which binds a person. A case opened on a rung under the venue (`Hh` <
    `S`) is appended dateless; the slot stays open, no sitting question names the rung, and a later
    case on a person at that venue fills it."""
    w, d = _world()
    duke = w.persons[DUKE]
    did = _sitting(w, d)
    _knows(w, DUKE, "Hh", "Rung")
    assert _kinds(_fold(w, d, _open("oc_rung", subject="Hh"))) == ["case.opened"]
    assert world_q.open_slots(w, VENUE) == [{"date": did, "matter": None}], w.docket
    assert world_q.docketed(w, "Hh") == [{"date": None, "matter": "Hh", world_q.DOCKET_ARRANGEMENT: "arbitration",
                                          world_q.DOCKET_PETITION: None,
                                          world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0, world_q.DOCKET_CASE: "rec:oc_rung"}], w.docket
    assert world_q.sittings_before(w, duke) == []
    assert not [q for q in world_q.questions_for(w, duke)
                if q.id.startswith("q:sitting:") and "Hh" in q.referents]
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert world_q.docketed(w, PARTY)[0]["date"] == did and world_q.open_slots(w, VENUE) == [], w.docket


def test_each_sitting_is_asked_on_its_own_firing_and_not_on_a_later_one():
    """Two dates at one venue, fired a season apart, each slot holding a matter. The question for the
    FIRST sitting cites the FIRST firing's claim; a judge holding only the later claim is not asked
    about the earlier sitting (a firsthand `date.fired` lands on the tick the date fired)."""
    w, d = _world()
    _judge_no_ruler(w)
    duke = w.persons[DUKE]
    first = _sitting(w, d)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    second = _sitting(w, d)
    _knows(w, DUKE, "p_low")
    assert _kinds(_fold(w, d, _open("oc2", subject="p_low"))) == ["case.opened"]
    c1, c2 = sorted((c for c in duke.ledger if c.predicate == "date.fired" and c.subject == VENUE),
                    key=lambda c: c.when)
    assert c1.when == w.dates[first]["due_at"] and c2.when == w.dates[second]["due_at"] > c1.when
    got = {g[0]: (g[1].id, g[2]) for g in world_q.sittings_before(w, duke)}
    assert got == {first: (c1.id, (PARTY,)), second: (c2.id, ("p_low",))}, got
    q, = [q for q in world_q.questions_for(w, duke) if q.id == f"q:sitting:{first}:{PARTY}"]
    assert q.about == c1.id, (q.about, c1.id, c2.id)
    duke.ledger[:] = [c for c in duke.ledger if c.id != c1.id]
    assert [g[0] for g in world_q.sittings_before(w, duke)] == [second], "asked on a later firing"


def test_a_slot_refilled_in_one_resolve_is_asked_under_a_new_question_id():
    """The question's id names its matters: a determination and a new case in ONE RESOLVE empty the
    slot and refill it, so the judge's question changes id with what is before him. (Strong judge, as
    above: the determination must open for the slot to empty.) B24.10 REPOINT: a determination is sat at ENCOUNTER, after the whole RESOLVE, so the new
    case no longer refills a slot the same RESOLVE emptied (it is filed first and takes no slot); the determination and the new case are two folds of
    one sitting (the determination's lap, then the next case), and what is asserted is the same: the slot is emptied and refilled and the id changes."""
    w, d = _world(**JUDGE)
    duke = w.persons[DUKE]
    did = _sitting(w, d)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    before = [q.id for q in world_q.questions_for(w, duke) if q.id.startswith("q:sitting:")]
    assert _kinds(_fold(w, d, _determine("dt"))) == ["matter.determined"]
    _knows(w, DUKE, "p_low")
    assert _kinds(_fold(w, d, _open("oc2", subject="p_low"))) == ["case.opened"]
    assert world_q.docketed(w, "p_low")[0]["date"] == did, w.docket
    after = [q.id for q in world_q.questions_for(w, duke) if q.id.startswith("q:sitting:")]
    assert len(before) == len(after) == 1 and before != after, (before, after)


# ======================================================================================
# THE STEP EXIT -- W26's proof, one seeded run
# ======================================================================================

def _w26_run():
    w, d = _world(**JUDGE)
    duke = w.persons[DUKE]
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]     # something waits
    assert _kinds(_fold(w, d, _act("cv", "convene", via=SEAT, subject=VENUE, when=w.tick + 1))) == ["date.scheduled"]      # a convene by a seated holder
    did, = w.dates
    w.persons[PARTY].ledger.append(Claim("c_word", PARTY, did, "date.scheduled", True, w.tick, "told_by", 100, "own"))      # a hand-built act posts no summons
    cal = _next_season_calendar(w, d)                              # next season: the list is drawn and it fires
    fired, = [e for e in cal if e.kind == "date.fired"]
    assert [e.kind for e in cal] == ["docket.formed", "date.fired"], _kinds(cal)
    assert d.witness(mint_token(w, WriteClass.INTERIOR), cal) > 0
    assert any(c.predicate == "date.fired" for c in duke.ledger), "no date.fired claim reached a ledger"
    assert w.docket == [{"date": did, "matter": PARTY, world_q.DOCKET_ARRANGEMENT: "arbitration",
                         world_q.DOCKET_PETITION: None,
                         world_q.DOCKET_ARRANGER: DUKE, world_q.DOCKET_RIG: 0.0, world_q.DOCKET_CASE: "rec:oc"}], "the court's list is the waiting item"
    # The bench member's COMPUTED question names the docketed party ...
    q, = [q for q in world_q.questions_for(w, duke) if (PARTY, "Matter") in q.classes and q.id.startswith("q:sitting:")]
    # ... the person-side opening set forms the determination on it ...
    det, = [c for c in opening_set(duke, View(duke.id, [], w.fixtures.get("view_k"), q), q, w.fixtures)
            if c.verb == "determine"]
    assert det.subject == PARTY, det
    # ... released as DELIBERATE releases a scene (`loop/deliberate.py`: registered, act stamped) ...
    acts = []
    for sc in pack_scenes(duke, [det], 5, w.fixtures, lambda pid, verb, s: f"w26:{verb}:{s}", occasion=q):
        w.acts.add_scene(sc)
        for a in sc.acts:
            a.scene = sc.id
            acts.append(a)
    out = _fold(w, d, *acts)
    done, = [e for e in out if e.kind == "matter.determined"]
    assert done.degree in OPENS, done.degree
    # ... and the determination's `causes[]` walk back to the date that raised it.
    assert _walks_to(w, done, fired.id), (done.causes, fired.id)
    assert world_q.docketed(w, PARTY) == []
    return w.content_hash()


def test_w26_a_convened_sitting_fires_takes_a_case_and_its_bench_determines_it():
    first = _w26_run()
    assert _w26_run() == first, "the same seeded run hashed differently"


# ======================================================================================
# THE KEYS A FILLED SLOT GAINS ARE MATRIX CELLS (04 PART D row 3; §C.2's write gate)
# ======================================================================================

def test_the_keys_a_case_writes_into_a_slot_are_matrix_cells_its_verb_declares():
    """`_eff_open_case` fills a slot CALENDAR formed as `{date, matter}` with `_docket_item`'s
    `arrangement` and `petition` keys, so it writes two keys into an item another step created.
    `Record.subject_matter`'s exemption (a key set once, inside its own creating write, has no row)
    does not cover that, so each key is a `(DocketItem, <key>)` matrix row at RES, and `open_case` and
    `carry` (whose appended item carries the same keys) declare both as check-only pairs, as they
    declare `DocketItem.matter`. The gate admits each at RESOLVE with an ACTS token and refuses it at
    CALENDAR as a marked cell written at the wrong step. Red before the rows existed: the gate raised
    `Unspecified` (an unmarked cell) at both steps, and neither verb declared either key."""
    w, _ = _world()
    for key in (world_q.DOCKET_ARRANGEMENT, world_q.DOCKET_PETITION):
        cell = f"{world_q.DOCKET_KIND}.{key}"
        for verb in ("open_case", "carry"):
            assert cell in VERB_TABLE[verb].writes, (verb, VERB_TABLE[verb].writes)
        w.step = Step.RESOLVE
        w.write(cell, mint_token(w, WriteClass.ACTS), lambda: None,
                record_kind=world_q.DOCKET_KIND, fieldname=key, driver="Act")
        w.step = Step.CALENDAR
        with pytest.raises(Forbidden, match="written during CALENDAR"):
            w.write(cell, mint_token(w, WriteClass.CALENDAR), lambda: None,
                    record_kind=world_q.DOCKET_KIND, fieldname=key, driver="Event")


def test_a_docket_item_whose_date_is_no_date_is_no_sitting():
    """`slot_venue` reads `w.dates`, not `place_of` (which answers a rung, person, site or record
    id too): an item dated with the rung `S` neither opens a slot nor raises in `questions_for`'s
    bench pass (Phase 3 F3). Control: the same item dated with a held, fired Date is a sitting."""
    w, d = _world()
    item = {"date": VENUE, "matter": None}
    w.docket.append(item)
    assert world_q.slot_venue(w, item) is None
    assert world_q.open_slots(w, VENUE) == []
    w.docket.append({"date": VENUE, "matter": PARTY})
    checked = 0
    for pid in w.persons:
        assert world_q.sittings_before(w, w.persons[pid]) == []
        checked += 1
    assert checked >= 3, checked


# ======================================================================================
# (iv) CALENDAR FIRES WHAT IS DUE, NOT ONLY WHAT IS DUE TODAY (B36.09)
# ======================================================================================

def test_due_date_in_the_past_fires_once():
    """A Date whose `due_at` has passed unfired fires at the next barrier, once; a Date due later waits;
    a Date already fired is not fired again. A realm never holds an overdue Date, so this is a hand-built world."""
    w, d = _world()
    w.tick = 2
    for name, due in (("d_past", 1), ("d_today", 2), ("d_later", 3)):
        w.dates[name] = dict(id=name, venue="D", due_at=due, holder=None, fired=False)
    first = d.calendar(mint_token(w, WriteClass.CALENDAR))
    assert w.dates["d_past"]["fired"] and w.dates["d_today"]["fired"] and not w.dates["d_later"]["fired"]
    assert len([e for e in first if e.kind == "date.fired"]) == 2, _kinds(first)
    w.tick = 3
    second = d.calendar(mint_token(w, WriteClass.CALENDAR))
    assert w.dates["d_later"]["fired"]
    assert len([e for e in second if e.kind == "date.fired"]) == 1, _kinds(second)


def test_an_overdue_date_asks_its_bench_on_the_tick_it_fired():
    """H-1181: a Date that fires late (B36.09) is a sitting its bench is asked about, on the firing's own tick, and `sitting_asked` counts a failure from that tick, not from `due_at`. CONTROL: the on-time sitting reads `due_at`."""
    w, d = _world()
    _judge_no_ruler(w)
    duke = w.persons[DUKE]
    did = _convene(w, d)
    due = w.dates[did]["due_at"]
    w.tick = due + 1                                               # the barrier at `due` never ran: the Date is overdue
    cal = d.calendar(mint_token(w, WriteClass.CALENDAR))
    d.witness(mint_token(w, WriteClass.INTERIOR), cal)
    assert w.dates[did]["fired"] and world_q.fired_tick(w, w.dates[did]) == (due + 1, 1)
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    assert [(g[0], g[2]) for g in world_q.sittings_before(w, duke)] == [(did, (PARTY,))]
    w2, d2 = _world()
    _judge_no_ruler(w2)
    did2 = _sitting(w2, d2)
    assert world_q.fired_tick(w2, w2.dates[did2]) == (w2.dates[did2]["due_at"], 1)
