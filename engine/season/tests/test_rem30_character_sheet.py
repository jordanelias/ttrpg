"""v10 REM-30 (IN-47): the character sheet's three spaces (`decision/sheet.py`), executed.

THE FALSIFIER AND THE CONTROL the plan names, and what each can observe:

  * The creation arm switched off (`seat(rows, None, ...)`) is the shipped state; the realm hashes are
    `_realm_goldens.py`'s and this file pins none.
  * CONTROL -- the arm ON with the development space's `take_ranked` pick is the automated chooser by
    construction (same `make_ranker` order, same `release`): equal hash.
  * MOVER -- the arm ON with a pick that differs from the ranking moves the hash (the space reaches the
    world only through the acts RESOLVE folds).
  * REFUSALS -- creation seats only a person the builder seated; development selects only among the
    candidates the opening set formed (no second option generator).
  * CHRONICLING writes nothing: reading every person's chronicle between seasons leaves the hash equal.
  * THE WRITE FALSIFIER is not here: a space that assigns a `Person` field reddens
    `test_g2_token.py::test_g2_deliberate_mutates_no_store_by_any_route` (its spaces arm).
"""
import pytest

from engine.season.decision import make_chooser
from engine.season.decision.sheet import (
    chronicle, creation_sheet, development_space, seat, take_ranked,
)
from engine.season.gaps import Forbidden
from engine.season.harness import headless as HL
from engine.season.boot.realm import build_realm
from engine.season.harness.play_surface import dispatching_chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.state.carriers import Claim, Person
from engine.season.state.ids import H, draw_factory


def _wiring(w):
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    draw = draw_factory(w.world_seed, lambda: w.tick)
    return mint, draw


def _run(w, seasons, person_id=None, pick=take_ranked, between=None):
    """`populated.run`'s chooser, behind the creation arm: `person_id=None` is the arm off."""
    mint, draw = _wiring(w)
    auto = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(), draw=draw)
    space = development_space(w.fixtures, mint, pick, verbs=resolvable_verbs(), draw=draw)
    choose = dispatching_chooser(auto, seat(creation_sheet(w.persons.values()), person_id, space))
    d = SeasonDriver(w)
    for _ in range(seasons):
        d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        if between is not None:
            between(w)
    return w.content_hash()



def _counting(pick, seen):
    def counted(sheet):
        seen.append(len(sheet.candidates))
        return pick(sheet)
    return counted


@pytest.mark.stretches(2)
def test_rem30_development_space_taking_the_ranking_is_the_automated_chooser():
    """At the realm's first person by id and at Carin (`headless`): seated, with the control pick, equal
    hash; and the space was really called with candidates (a seat nobody deliberated for proves nothing)."""
    for build, seasons in ((lambda: HL.build_world(0), 2), (lambda: build_realm(0), 1)):
        off = _run(build(), seasons)
        w = build()
        pid = min(i for i, p in w.persons.items() if not p.is_cohort) if len(w.persons) > 3 else "p_carin"
        seen: list = []
        on = _run(w, seasons, pid, _counting(take_ranked, seen))
        assert on == off
        assert seen and max(seen) >= 1, (pid, seen)


def test_rem30_the_offer_taken_whole_stamps_what_decided_each_act():
    """An act carries what spoke for it (`Act.decided`) and the chronicle tells it, so the offer taken whole has to stamp it as the automated chooser does. The same person, asked the same question on the same world, by each."""
    w = HL.build_world(0)
    mint, draw = _wiring(w)
    auto = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(), draw=draw)
    space = development_space(w.fixtures, mint, take_ranked, verbs=resolvable_verbs(), draw=draw)
    seen: list = []

    def both(p, v, s, ask_budget):
        ours, theirs = space(p, v, s, ask_budget), auto(p, v, s, ask_budget)
        seen.extend((x.decided, y.decided) for a, b in zip(theirs, ours) for x, y in zip(a.acts, b.acts))
        return theirs

    SeasonDriver(w).season(both, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert any(a for a, _ in seen), "no act of the automated chooser's says what decided it"
    assert all(a == b for a, b in seen), [x for x in seen if x[0] != x[1]][:3]


def test_rem30_a_pick_that_differs_from_the_ranking_moves_the_hash():
    off = _run(HL.build_world(0), 2)
    seen: list = []
    flipped = _counting(lambda sh: list(reversed(range(len(sh.candidates)))), seen)
    on = _run(HL.build_world(0), 2, "p_carin", flipped)
    assert max(seen) >= 2, f"no deliberation offered two candidates to reverse: {seen}"
    assert on != off


def test_rem30_creation_seats_only_a_person_the_builder_seated():
    w = HL.build_world(0)
    rows = creation_sheet(w.persons.values())
    assert [r.id for r in rows] == sorted(w.persons)
    assert seat(rows, None, object()) == {}
    assert list(seat(rows, "p_carin", "space")) == ["p_carin"]
    with pytest.raises(Forbidden):
        seat(rows, "p_minted_by_the_player", "space")
    # the row is a copy: writing through it raises, and the person is untouched
    with pytest.raises(TypeError):
        rows[0].pursuits["planted"] = 1
    assert "planted" not in w.persons[rows[0].id].pursuits


@pytest.mark.parametrize("bad", [lambda sh: [len(sh.candidates)], lambda sh: [0, 0]])
def test_rem30_development_refuses_a_pick_outside_the_formed_set(bad):
    with pytest.raises(Forbidden):
        _run(HL.build_world(0), 1, "p_carin", bad)


def test_rem30_chronicling_writes_nothing():
    off = _run(HL.build_world(0), 2)
    read: list = []
    on = _run(HL.build_world(0), 2,
              between=lambda w: read.extend(chronicle(p) for p in w.persons.values()))
    assert on == off
    assert any(c.ledger for c in read), "no chronicle read a ledger; the arm observed nothing"


def test_rem30_chronicle_splits_scar_by_roster_and_by_holding():
    """The review's display rules (a) and (b), on a planted person: two rosters; a count on an unheld
    creed is history. And `beliefs` is `LedgerReader`'s pick per subject, not a re-ranking."""
    from engine.season.data.rosters import AFFILIATIONS
    held, unheld = sorted(AFFILIATIONS)[:2]
    p = Person("p_plant")
    p.scar = {"wealth": 2, held: 3, unheld: 1}
    p.conviction = {held: 4}
    old = Claim("c_old", "p_plant", "p_x", "at", "here", 0, "seen", 9, "own")
    new = Claim("c_new", "p_plant", "p_x", "at", "there", 1, "seen", 5, "own")
    mine = Claim("c_self", "p_plant", "p_plant", "self:wealth", True, 0, "firsthand", 100, "own")     # B10.65: he recognises the pursuit he is scarred on
    p.ledger = [old, new, mine]
    c = chronicle(p)
    assert dict(c.scar_pursuits) == {"wealth": 2}
    assert dict(c.scar_affiliations_held) == {held: 3}
    assert dict(c.scar_affiliations_history) == {unheld: 1}
    assert c.beliefs == (("p_x", new), ("p_plant", mine))
    assert c.ledger == (old, new, mine)


# ---------------------------------------------------------------------------------------------------
# B38.75 (`30_GO_F`): the plot as he is shown it -- the marker, his stories, the portents, the recap and how he stands to another.
# Every reader is person-side: what a person holds, plus the plain values handed down on his View. THE FALSIFIERS the item names:
# a surface that differs for two persons with identical ledgers and View halves read the containment tree; the marker moving with no claim landing
# reads live state; a portent with no basis, or one that can never be false, is omniscient.
# ---------------------------------------------------------------------------------------------------

def _view(pid, strands=(), facts=(), calendar=(3, 1), head_seats=("off_king",), questions=()):
    from engine.season.state.carriers import View
    return View(pid, [], 8, questions[0] if questions else None, tuple(questions), None, strands, calendar, head_seats, facts)


def _held_by(cid, seat, holder, when, pid):
    return Claim(cid, pid, seat, "held_by", holder, when, "firsthand", 100, "own")


def test_the_marker_names_the_holder_he_believes_not_the_one_who_sits():
    from engine.season.decision.sheet import marker
    w = build_realm(0)
    sits = next(t.subject for t in w.tenures if t.object == "off_king" and t.kind == "hold" and t.live)
    pid, other = sorted(x for x in w.persons if x != sits)[:2]
    p = w.persons[pid]
    p.ledger = [_held_by("c_old", "off_king", other, 2, pid)]
    v = _view(pid)
    m = marker(p, v)
    assert (m.holder, m.standing, m.as_of, m.year, m.season) == (other, "held", (2, 0), 3, 1)
    assert m.holder != sits, "the belief and the seat's actual holder must differ for this to observe anything"
    # CONTROL: a person who has heard nothing reads `unknown`, and one whose newest claim names the sitter reads the sitter
    blank = marker(Person("p_blank"), _view("p_blank"))
    assert (blank.holder, blank.standing, blank.as_of) == (None, "unknown", ())
    p.ledger.append(_held_by("c_new", "off_king", sits, 3, pid))
    assert marker(p, v).holder == sits and marker(p, v).as_of == (3, 0)
    # THE HEAD SEAT: `rosters.HEAD_SEATS` lists the sovereign's seat first, so a person holding a `held_by` claim on a Church seat AND the throne reads the throne's holder (the realm's head, as
    # `world_q.realm_head_seat`'s era does). CONTROL: the sorted tuple the two callers once spelt puts `off_confessor` before `off_king` and reads the Church's holder from the same ledger.
    from engine.season.data.rosters import HEAD_SEAT, HEAD_SEATS
    two = Person("p_two")
    two.ledger = [_held_by("c_church", "off_confessor", "p_priest", 2, "p_two"), _held_by("c_throne", "off_king", "p_king", 1, "p_two")]
    assert HEAD_SEATS[0] == "off_king" and set(HEAD_SEATS) == set(HEAD_SEAT.values())
    assert marker(two, _view("p_two", head_seats=HEAD_SEATS)).holder == "p_king"
    assert marker(two, _view("p_two", head_seats=tuple(sorted(set(HEAD_SEAT.values()))))).holder == "p_priest"
    # FALSIFIER: the world changes and no claim lands: the marker does not move (it would, were it reading live state)
    before = marker(p, v)
    for t in w.tenures:
        if t.object == "off_king" and t.kind == "hold" and t.live:
            t.until = w.tick
    assert marker(p, v) == before and not any(t.live for t in w.tenures if t.object == "off_king" and t.kind == "hold")


def test_a_death_and_a_vacancy_are_two_recap_lines():
    from engine.season.decision.sheet import marker, recap
    from engine.season.state.carriers import Question
    p = Person("p_reader")
    p.ledger = [Claim("c_before", "p_reader", "p_gone_earlier", "person.died", True, 1, "firsthand", 100, "own"),
                Claim("c_death", "p_reader", "p_king", "person.died", True, 3, "told_by", 100, "own"),
                _held_by("c_empty", "off_king", None, 3, "p_reader")]
    v = _view("p_reader")
    earlier = Person("p_reader")                                        # the same person before the change landed: he had heard of no seat
    earlier.ledger = [c for c in p.ledger if c.when < 3]
    before = marker(earlier, _view("p_reader", calendar=(2, 0)))
    r = recap(p, v, (3, 0), before)
    assert [row.claim.id for row in r.deaths] == ["c_death"]
    assert [row.claim.id for row in r.seats] == ["c_empty"]
    assert (r.marker_before.standing, r.marker_after.standing) == ("unknown", "vacant"), "the recap shows the era before and after the change that landed"
    assert not {row.claim.id for row in r.deaths} & {row.claim.id for row in r.seats}
    assert r.unattributed >= 1, "a death no claim of his names a doer of counts as a change with no author"
    # Five planted stories against `since` (3, 0): a (opened before, took a move since, open) TURNED; b (opened since) OPENED; c (opened before, concluded since) CLOSED; d (opened AND concluded
    # since) is in `opened` and in `closed`, both having happened; e (quiet) is in none. `waits` is the mandatory question and not the other. FALSIFIER: the same ledger read `since` (5, 0) moves
    # every list, so each assertion below could have failed.
    p = Person("p_reader")
    when = {"a0": 1, "a1": 4, "b0": 4, "c0": 1, "c1": 4, "d0": 4, "d1": 5, "e0": 1}
    p.ledger = [Claim(n, "p_reader", f"p_x_{n[0]}", "arrest.made", True, w_, "firsthand", 100, "own") for n, w_ in when.items()]
    strands = tuple(_strand(sid, "r_duchy", [n for n in when if n[0] == sid[0]], (f"p_x_{sid[0]}",)) for sid in ("a0", "b0", "c0", "d0", "e0"))
    facts = tuple((s.id, s.id in ("c0", "d0"), False, 9) for s in strands)
    qs = (Question("q_wait", "need", ("p_x_a",), mandatory=True), Question("q_free", "need", ("p_x_b",)))
    v = _view("p_reader", strands, facts, questions=qs)
    before = marker(Person("p_reader"), v)
    r = recap(p, v, (3, 0), before)
    assert (r.opened, r.turned, r.closed) == (("b0", "d0"), ("a0",), ("c0", "d0"))
    assert [a.question.id for a in r.waits] == ["q_wait"]
    later = recap(p, v, (5, 0), before)
    assert (later.opened, later.turned, later.closed) == ((), (), ("d0",)) and [a.question.id for a in later.waits] == ["q_wait"]


def _strand(sid, rung, moves, referents=("p_a",)):
    from engine.season.queries.world_q import Move, Strand
    ms = tuple(Move(c, i, "arrest.made", None, frozenset(referents), rung, i == 0, False) for i, c in enumerate(moves))
    return Strand(sid, rung, ms, frozenset(referents), frozenset(referents), frozenset(referents))


def test_stories_are_presented_by_capacity_and_the_rest_are_not():
    from engine.season.decision.sheet import stories
    p = Person("p_reader")
    claims = {n: Claim(n, "p_reader", "p_a", "arrest.made", True, w_, "firsthand", 100, "own") for n, w_ in
              (("s1", 1), ("s2", 2), ("s3", 3), ("s4", 4), ("s5", 5))}
    p.ledger = list(claims.values())
    strands = tuple(_strand(n, "r_duchy" if n != "s5" else "r_realm", [n]) for n in claims)
    facts = (("s1", False, False, 2), ("s2", True, False, 2), ("s3", False, False, 2), ("s4", False, False, 2), ("s5", False, True, 1))
    rows = {r.id: r for r in stories(p, _view("p_reader", strands, facts))}
    assert len(rows) == 5
    # the duchy presents two: the open ones, newest first (s4, s3); the concluded s2 and the oldest open s1 are not presented (`slot` None)
    assert [rows[n].slot for n in ("s1", "s2", "s3", "s4", "s5")] == [None, None, "r_duchy", "r_duchy", "r_realm"]
    assert rows["s2"].concluded and not rows["s1"].concluded
    # a View handed no facts reads every story open and presents none
    bare = stories(p, _view("p_reader", strands))
    assert len(bare) == 5 and all(not r.concluded and r.slot is None for r in bare)
    # the slate and the account file their rows under a story: a question about `p_a` names the ground that raised it, whether he may pass it, and the first story it bears on
    from engine.season.decision.sheet import account, firmness, situation
    from engine.season.state.carriers import Question
    q = Question("q_a", "need", ("p_a",), occasions=(("p_a", "vacancy"),), mandatory=True)
    v = _view("p_reader", strands, facts, questions=(q,))
    (asked,) = situation(p, v, lambda: 3).asked
    assert (asked.ground, asked.mandatory, asked.story) == ("vacancy", True, "s1")
    quiet = Question("q_b", "need", ("p_elsewhere",))
    assert situation(p, _view("p_reader", strands, facts, questions=(quiet,)), lambda: 3).asked[0].story is None
    rows = account(p, (0, 0), v)
    assert {r.claim.id: r.story for r in rows} == {n: n for n in claims} and {r.firmness for r in rows} == {"firm"}       # each claim is a move of its own story, not filed under the first that shares its subject
    assert [r.story for r in account(p, (0, 0))] == [None] * 5            # handed neither View nor settings, the rows are `person_q.account`'s
    from engine.season.data.fixtures import DEFAULT_FIXTURES
    assert [firmness(c, DEFAULT_FIXTURES) for c in (100, 67, 66, 34, 33, 0)] == ["firm", "firm", "half", "half", "doubted", "doubted"]


def _planted_world_for_portents(now=0):
    """A realm, and a person who holds a sign of each of the five kinds, every one in his own ledger or edges: a claim that the man he believes holds the head seat is hurt, a termed
    oath that falls due two seasons after `now`, a seized rung, an old strife claim, and a stance against the holder of a seat his question is about."""
    from engine.season.state.carriers import Tenure, Term
    w = build_realm(0)
    sits = next(t.subject for t in w.tenures if t.object == "off_king" and t.kind == "hold" and t.live)
    pid = sorted(x for x in w.persons if x != sits)[0]
    p = w.persons[pid]
    p.ledger = [_held_by("c_held", "off_king", sits, 2, pid),
                Claim("c_hurt", pid, sits, "body.changed", True, 2, "told_by", 40, "own"),
                Claim("c_seized", pid, "r_unquiet", "rung.seized", True, 2, "firsthand", 100, "own"),
                Claim("c_old", pid, "p_a", "arrest.made", True, 0, "firsthand", 100, "own")]
    p.tenures.append(Tenure("t_due", pid, "off_due", "oblige", 0, None, term=Term(now + 2, "act_x")))
    p.stance = [("p_hated", -3, 2)] + list(p.stance)
    return w, p, sits


def test_every_portent_cites_a_claim_he_holds():
    from engine.season.data.rosters import PORTENT_KINDS
    from engine.season.decision.sheet import portents
    from engine.season.state.carriers import Question
    from engine.season.data.rosters import SEASONS_OF_YEAR
    w, p, sits = _planted_world_for_portents(now=10 * len(SEASONS_OF_YEAR))
    p.ledger.append(_held_by("c_hated", "off_hated", "p_hated", 2, p.id))
    q = Question("q_x", "need", ("off_king", "r_unquiet", "off_hated"))
    v = _view(p.id, (_strand("c_old", "r_unquiet", ["c_old"]),), (("c_old", False, False, 1),), calendar=(10, 0), questions=(q,))
    rows = portents(p, v)
    held = {c.id for c in p.ledger} | {t.id for t in p.tenures}
    assert {r.kind for r in rows} >= set(PORTENT_KINDS), [r.kind for r in rows]
    assert all(r.kind in PORTENT_KINDS for r in rows)
    checked = 0
    for r in rows:
        assert r.basis and set(r.basis) <= held, r
        checked += 1
    assert checked >= 5
    # a portent grades by the weakest claim it rests on: `c_hurt` is deposited at 40 of 100 (a half), the held claims at 100
    assert {r.kind: r.firmness for r in rows}["failing"] == "half" and {r.kind: r.firmness for r in rows}["due_lapsing"] == "firm"
    # a person holding nothing is shown nothing
    assert portents(Person("p_blank"), _view("p_blank")) == ()


def test_a_portent_can_be_false():
    from engine.season.decision.sheet import portents
    w, p, sits = _planted_world_for_portents()
    rows = [r for r in portents(p, _view(p.id)) if r.kind == "failing"]
    assert [r.subject for r in rows] == [sits] and rows[0].basis == ("c_hurt",)
    # the world disagrees: the man he believes failing was never hurt (no `body.changed` Event names him, and his own ledger holds none)
    assert not any(e.kind == "body.changed" and any(c.subject == sits for c in e.changes) for e in w.log)
    assert not any(c.predicate == "body.changed" for c in w.persons[sits].ledger)
    # and the other way: the world hurts him for real and a person who has heard nothing is shown nothing, while the liar's portent does not move
    heard = portents(p, _view(p.id))
    w.persons[sits].body -= 1
    bystander = w.persons[sorted(x for x in w.persons if x not in (sits, p.id))[0]]
    bystander.ledger = [c for c in bystander.ledger if c.predicate != "body.changed"]
    assert not [r for r in portents(bystander, _view(bystander.id)) if r.kind == "failing"]
    assert portents(p, _view(p.id)) == heard
    # the same reading with the lie gone is silent: the portent follows the claim, not the world
    p.ledger = [c for c in p.ledger if c.id != "c_hurt"]
    assert not [r for r in portents(p, _view(p.id)) if r.kind == "failing"]


def test_no_reader_in_sheet_takes_a_world():
    import inspect
    import re
    from engine.season.decision import sheet
    from engine.season.state.carriers import View
    readers = (sheet.marker, sheet.stories, sheet.portents, sheet.recap, sheet.standing_to, sheet.firmness, sheet.regard_band, sheet.account, sheet.situation, sheet.offer)
    inspected = 0
    for fn in readers:
        for name, prm in inspect.signature(fn).parameters.items():
            assert name not in ("w", "world") and not re.search(r"\bWorld\b", str(prm.annotation)), (fn.__name__, name)
            inspected += 1
    assert inspected >= 28     # `offer` takes a sheet and a reach since v19 REFUSALS, seven operands fewer
    # the View hands the resolver's half down as plain values, never a store
    v = _view("p_reader", (_strand("s1", "r_x", ["s1"]),), (("s1", False, False, 1),))
    assert all(isinstance(getattr(v, s), tuple) for s in ("strands", "strand_facts", "calendar", "head_seats"))
    assert all(isinstance(x, (str, bool, int)) for f in v.strand_facts for x in f)
    with pytest.raises(Forbidden):
        v.world


def test_standing_to_never_reads_the_other_s_conviction():
    from engine.season.data.rosters import AFFILIATIONS
    from engine.season.decision.sheet import standing_to
    a = sorted(AFFILIATIONS)[0]
    p, other = Person("p_reader"), Person("p_other")
    p.conviction = {a: 5}
    other.conviction = {a: 0}
    p.ledger = [Claim("c_wrong", "p_reader", "p_other", "compliance.withheld", True, 1, "firsthand", 100, "own")]   # an act every creed condemns
    assert standing_to(p, other.id) == "against"
    other.conviction = {a: 5, "thread_truth": 5}                      # the other's whole vector changes; he reads none of it
    assert standing_to(p, other.id) == "against"
    p.ledger.append(Claim("c_oath", "p_reader", "p_other", "duty.taken", True, 2, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_oath2", "p_reader", "p_other", "commitment.made", True, 2, "firsthand", 100, "own"))
    assert standing_to(p, other.id) == "of_your_mind"                 # two vows kept against one act every creed condemns: the mean turns
    # CONTROL: his OWN vector moves the answer, so the reading can observe a change; and a man he holds nothing of is `unknown`
    p.conviction = {a: 0}                                              # a stored 0 is a considered rejection: the signs flip
    assert standing_to(p, other.id) == "against"
    p.conviction = {}
    assert standing_to(p, other.id) == "apart"
    assert standing_to(p, "p_stranger") == "unknown"


def test_the_view_the_loop_builds_carries_the_strand_facts_the_story_rows_read():
    """The resolver's half of a story (`world_q.strand_facts_known`, handed down by `loop/deliberate.py`) reaches the surface: the View a seated person's
    callback is given holds his strand, its facts, and a `StoryRow` that the rung's capacity presents."""
    from engine.season.decision.sheet import stories
    from engine.season.queries import world_q
    w = HL.build_world(0)
    p = w.persons["p_carin"]
    p.ledger += [Claim("c_s1", "p_carin", "p_bailiff", "arrest.made", True, 0, "firsthand", 100, "own"),
                 Claim("c_s2", "p_carin", "p_bailiff", "field.lost", True, 0, "firsthand", 100, "own")]
    views: list = []
    mint, draw = _wiring(w)
    space = development_space(w.fixtures, mint, lambda sh: (views.append(sh.view), take_ranked(sh))[1], verbs=resolvable_verbs(), draw=draw)
    auto = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(), draw=draw)
    SeasonDriver(w).season(dispatching_chooser(auto, {"p_carin": space}), None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    v = views[0]
    assert [s.id for s in v.strands] == ["c_s1"] and v.calendar == (0, 0) and v.head_seats
    assert v.strand_facts == world_q.strand_facts_known(w, p, v.strands) == (("c_s1", False, False, world_q.flow_capacity("hearth")),)
    (row,) = stories(p, v)
    assert (row.id, row.opened_on, row.subject, row.rung, row.own, row.concluded, row.slot) == (
        "c_s1", "arrest.made", ("p_bailiff",), "hearth_ostvik", False, False, "hearth_ostvik")
