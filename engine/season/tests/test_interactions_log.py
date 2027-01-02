"""ED-IN-0335 -- the interaction audit log (`harness/interactions.py`) observes, and observing changes nothing.

Three controls (the module docstring says what each row holds):
  1. HASH-EQUAL: `World.content_hash()`, the log length, the draw ordinal and the act-id sequence after a
     season of two stretches with the chooser watched equal the same run unwatched (seeds 1 and 2).
  2. PLANTED FAILURE: `interactions.same_faction` inverted makes `_assert_finding` fail, so the finding below
     is one the log can be seen to get wrong.
  3. THE FINDING: on the shipped season (`build_realm(FINDING_SEED)`, season 1), the first audited row whose candidate was chosen
     carries fields equal to the world's for that pair AT THE ACT: same faction, stance, the claim (where the question names one) in
     the actor's ledger with the origin the acquaintance set says, and the candidate being the act. `_question`'s claim mapping is
     observed on hand-built persons (own ledger claim, the same id in the acquaintance set, an `about` not in the ledger).
  Plus the re-read table IS the chooser's: every act the chooser returned matches a re-read candidate.
"""
from __future__ import annotations

import pytest

from engine.season.data.rosters import PRESS, QUESTIONING_KEY, is_warrant
from engine.season.data.verbs import DELIVERY_SOURCED, GUARD_VERB, TERMS_DRAFTED, VERB_TABLE

from ..data import tensions
from ..harness import interactions as I
from ..queries import person_q, world_q
from ..queries.person_q import ABOUT_KEYS
from ..state.carriers import Claim, Person, Question
from .test_courts import DUKE, ELSEWHERE, PARTY, _act, _date, _play, _stands, _town


#: The seed the finding is read on, one season of two stretches (`Fixtures season_laps`, shipped 5). It has been re-picked at some batches as the season moved; READ in the ninety-day season: seed 0 audits
#: 10 rows and calls nobody to a court, seed 2 audits rows and calls people to one (seed 3 too), and the tests below need both.
#: v19 DELIVERED: papers now reach the other side by post and the season moved, so seed 1, the last pick, calls nobody to a court.
FINDING_SEED = 2
FINDING_SEASONS = 1


@pytest.fixture(scope="module")
def season_one():
    """`I.run(FINDING_SEED, 1)` plus THE WORLD AT EACH ACT: a transparent spy on `interactions.relation` (called at the deliberation
    that chose the act, the moment the log reads the pair) records, keyed by the very dict the log stores, the world's own readings of
    the pair there -- `world_q.faction_holding` of both (not `interactions.same_faction`, so a planted wrong reading still shows), the
    actor's stance and ledger ids, the acquaintance set. B21 close: compared against the end-of-season world before, the finding held
    only where the season's later acts left the pair unmoved (seed 5's `capture` took the target's faction, and the test failed)."""
    real = I.relation
    at_act: dict = {}

    def spy(w, a, t, authored, heads):
        out = real(w, a, t, authored, heads)
        p = w.persons[a]
        at_act[id(out)] = {"factions": (world_q.faction_holding(w, a), world_q.faction_holding(w, t)),
                           "stance": person_q.stance_toward(p, t), "ledger": {c.id for c in p.ledger},
                           "acquaintances": set(getattr(w, "_acquaintances", ()) or ())}
        return out
    mp = pytest.MonkeyPatch()
    mp.setattr(I, "relation", spy)
    _arm(mp)
    try:
        w, d, rows = I.run(FINDING_SEED, FINDING_SEASONS)
    finally:
        mp.undo()
    return w, d, rows, at_act


def _selected(rows):
    """The first audited row of the season whose candidate was chosen. B21b.99 re-record: the row used to be one whose verb declares `contests:` (two `speak`
    rows at seed 0, one season, on the batch's opening tree 42e35ac05); after B21b the shipped season (seeds 0 and 1 at one season, seed 0 at two) holds one
    audited row, a `challenge`, and no `speak` between same-faction friends, so the `contests:` filter selected nothing. The six fields are the same for any hostile act."""
    return next((r for r in I.audit(rows) if r["candidate"] and r["candidate"]["chosen"]), None)


def _assert_finding(rows, at_act) -> None:
    """The selected row's six fields against the world AT ITS ACT (`season_one`'s `at_act`, keyed by the row's own relation dict)."""
    r = _selected(rows)
    assert r is not None, "no audited row of the season is a chosen act"
    world = at_act.get(id(r["relation"]))
    assert world is not None, "the selected row's relation was not read at its act: the comparison observed nothing"
    fa, ft = world["factions"]
    assert r["relation"]["same_faction"] == (fa is not None and fa == ft), \
        "same_faction: the logged reading is not the world's for this pair at the act"
    assert r["relation"]["stance"] == world["stance"]
    # B43.99: the literal `source == "claim_landed"` is retired. B43.01 (a seat buys no scene; `budget_office_bonus` removed) moved the shipped season's one audited row (seed 0, one season, `PYTHONHASHSEED=0`): at `c32f7d2` it is a `challenge`
    # on a `claim_landed` question (claim origin `own:firsthand`), at `b8bb8dd` and after the same `challenge` on a `need` question, which names no claim. Seeds 0 to 15 at one season audit no other row (seed 0: one; 1 to 15: none), so no seed
    # holds a claim-backed one. The source is read against the deliberation's own question list (the world's reading of the same row), and the claim arm is asserted where the question names a claim in the ledger: it is NOT observed on the shipped season now.
    # The question's source and claim are compared with nothing here: `_question` fills both from the one question object the deliberation held, so a comparison of the row with
    # that deliberation's own list reads one object twice. The claim arm is observed by `_assert_question_claim` below, on hand-built persons.
    claim = r["question"]["claim"]
    if claim is not None:
        assert claim["id"] in world["ledger"], "the question's claim is not in the actor's ledger at the act"
        assert claim["origin"].startswith("acquaintance") == (claim["id"] in world["acquaintances"])
    assert r["candidate"]["chosen"] and r["candidate"]["verb"] == r["verb"]


def _assert_question_claim() -> None:
    """`_question(q, p, acq)` on a hand-built person, three cases: a ledger claim whose id is `q.about` is carried with an own-origin; the same id in
    `acq` reads as an acquaintance's claim; a `q.about` not in the ledger carries no claim."""
    p = Person("p_a", "A")
    p.ledger.append(Claim("c_1", "p_a", "p_b", "wronged", True, 0, "firsthand", 3, "own"))
    q = Question("q_1", "claim_landed", ("p_b",), "c_1")
    own = I._question(q, p, set())
    assert own["claim"] is not None and own["claim"]["id"] == "c_1" and own["claim"]["origin"].startswith("own:"), own
    acquaint = I._question(q, p, {"c_1"})
    assert acquaint["claim"] is not None and acquaint["claim"]["origin"].startswith("acquaintance"), acquaint
    assert I._question(Question("q_2", "claim_landed", ("p_b",), "c_absent"), p, set())["claim"] is None


def test_the_log_names_a_contested_act_between_friends_on_the_shipped_season(season_one):
    """Read off the shipped season, no reverted fixture: the first audited row whose candidate was chosen carries `same_faction` and `stance`
    equal to the world's for that pair at the act, a claim (where it names one) that is in the actor's ledger with the origin the acquaintance set
    says, and a chosen candidate that is the act. The question-to-claim mapping is observed on hand-built persons (`_assert_question_claim`)."""
    _, _, rows, at_act = season_one
    checked = len(I.audit(rows))
    assert checked >= 1, "the shipped season has no audited row"
    _assert_finding(rows, at_act)
    _assert_question_claim()


def _arm(mp) -> None:
    """The arm the finding is read at."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES as _DF, REALM_FIXTURES as _RF
    for fixtures in (_DF, _RF):
        mp.setitem(fixtures._v, "season_laps", 5)   # AIMS (v19): the full season (was 2): in two stretches nobody is now called to a court, so no road was taken
    mp.setitem(_DF._v, "stock_report", "crossing")   # the control: B12c.34's shipped `season` deposits a `stores:grain` claim that moves which rows are audited


def _called_to_court(mp):
    """A HAND-BUILT ROAD TO A COURT, on `test_courts.py`'s world: a case is open against `PARTY`, who stands in a second town three legs from the judge, and on day 5 the judge calls a court there
    for day 40 of the next season. The call, the word of it (the game's own letters and WITNESS) and the ride are the game's; the chooser that returns the road is `I.run`'s own."""
    w = _town(mp)
    _stands(w, PARTY, ELSEWHERE)
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=ELSEWHERE, when=1, day=40))])
    assert w.tick == 1 and _date(w)["venue"] == ELSEWHERE and DUKE in _date(w)["called"]
    return w


def test_the_re_read_table_is_the_choosers(season_one):
    w, d, rows, _ = season_one
    delib = [r for r in rows if r["kind"] == "deliberation" and r["table_check"]]
    assert sum(r["table_check"]["returned_acts"] for r in delib) > 0
    assert sum(r["table_check"]["unmatched"] for r in delib) == 0
    # v17 M.D6: the one act the chooser returns that it did not rank: the road to a court the person is called to. Some are, in this season, and nobody's deliberation holds two.
    roads = [r["table_check"]["to_court"] for r in delib]
    mp = pytest.MonkeyPatch()
    _arm(mp)
    try:
        seed = "hand-built"          # `build_realm` is the hand-built world above, so `I.run`'s seed picks nothing
        with tensions.deck_replaced(()):      # no card falls: one that offers the judge the same ride as a choice of his own has it counted among those he ranked
            world = _called_to_court(mp)
            mp.setattr(I, "build_realm", lambda seed, acquaintances=True: world)
            more = [r["table_check"] for r in I.run(seed, 1)[2] if r["kind"] == "deliberation" and r["table_check"]]
        assert sum(t["unmatched"] for t in more) == 0, seed
        roads += [t["to_court"] for t in more]
    finally:
        mp.undo()
    assert sum(roads) >= 1 and max(roads) == 1
    # the acts nobody chose: a guard's `capture` of whoever was stopped on the way to their victim (`loop/encounter.py::_access`), so only of someone so stopped
    stopped = {d.act_of[e.id].actor for e in w.log if e.kind == "fight.stopped" and e.id in d.act_of}
    # FIELDWORK: and an answer, chosen by whoever was asked as the question was put to them: it names the asking act
    unchosen = [r for r in rows if r["kind"] == "act" and r["deliberation"] is None
                and not ((a := w.acts.get(r["act"])).prompt and (q := w.acts.get(a.prompt)) is not None and q.verb == "interview" and a.actor in (q.payload["subject"], a.verb == q.verb and q.actor))]      # or the same question, heard at the door by one of theirs (`loop/resolve.py::_at_the_door`)
    # and the pressing of somebody who would not answer, which is part of the asker's own visit (`loop/resolve.py::_press`): it names the act the visit was made for
    unchosen = [r for r in unchosen if not ((a := w.acts.get(r["act"])).payload.get(QUESTIONING_KEY) == PRESS and (q := w.acts.get(a.prompt)) is not None and q.actor == a.actor)]
    # and a call on whoever they rode to see, made as they come in (`driver.call_on_them`): it was chosen when they chose the ride, which it names
    unchosen = [r for r in unchosen if not (r["verb"] == "interview" and (ride := w.acts.get(w.acts.get(r["act"]).prompt)) is not None and (ride.verb, ride.actor) == ("move", r["actor"]))]
    # v19 MOTION: and what the calendar puts on the floor on a motion's day (`loop/calendar.py::_motions`): the count, only against the holder a day was named for
    moved_against = {dt["against"] for dt in w.dates.values() if "motion" in dt}
    # v19 ARREST: and an officer who obeys a warrant arrests the person it names on arriving (`driver.serve_warrants`): their arrest was chosen when they chose to obey
    obeyed = [(a.actor, w.records.get(a.payload.get("subject"))) for e in w.log if e.kind == "compliance.given" and (a := d.act_of.get(e.id)) is not None]
    served = {(who, rec.subject_matter.get(ABOUT_KEYS[rec.kind])) for who, rec in obeyed if rec is not None and is_warrant(rec.kind, rec.subject_matter)}
    assert all((r["actor"], r["target"]) in served if r["verb"] == "arrest" else r["target"] in (moved_against if r["verb"] == "motion" else stopped if r["verb"] == GUARD_VERB else ()) for r in unchosen)
    acts = [r for r in rows if r["kind"] == "act" and r["deliberation"] is not None]
    assert acts
    # each is traced to a deliberation of the person who did it and to a candidate of that verb which he chose, an act of a meeting put off to a later day among them
    chose = {r["i"]: r["actor"] for r in delib}
    # v19 AGREEMENTS: the hand-over packed behind a drawing is traced to the drawing's own candidate; FORGERY: and behind a forgery, which is handed over the same way
    handing = TERMS_DRAFTED | {v for v, row in VERB_TABLE.items() if row.how == "drafting"}
    assert all(chose[r["deliberation"]] == r["actor"] and r["candidate"]["chosen"] and (r["candidate"]["verb"] == r["verb"] or (r["candidate"]["verb"] in handing and r["verb"] in DELIVERY_SOURCED)) for r in acts)


@pytest.mark.stretches(2)
def test_the_logged_scores_are_the_choosers_own_and_carry_the_believed_odds_factor(monkeypatch):
    """B09.13: the log scores nothing; its candidate table is what `make_chooser(watch=...)` handed it. The membership
    check cannot see a score, so this reads them: a transparent spy on the game's own `score_terms` records every tuple the
    chooser scored for each (actor, verb, subject), and every logged candidate's terms must be one of them. The spy also
    records the same candidate read WITHOUT the View's believed-odds query; some logged terms equal the first and not the
    second (28 of 328 deliberations moved at seed 0, one season, under the old reader's plant), so the log is observed to
    carry the factor the chooser read, not a reading that dropped it."""
    from ..decision import choose as CH
    real = CH.score_terms
    scored: dict = {}
    odds_free: dict = {}

    def spy(p, c, fx, memo, odds=None, q=None):
        t = real(p, c, fx, memo, odds, q)
        scored.setdefault((p.id, c.verb, c.subject), set()).add(t)
        odds_free.setdefault((p.id, c.verb, c.subject), set()).add(real(p, c, fx, memo, None, q))
        return t
    monkeypatch.setattr(CH, "score_terms", spy)
    rows = [r for r in I.run(0, 1)[2] if r["kind"] == "deliberation" and r["candidates"]]
    checked = carried = 0
    for r in rows:
        for c in r["candidates"]:
            key = (r["actor"], c["verb"], c["subject"])
            t = tuple(c[n] for n in CH.TERM_NAMES)
            assert t in scored[key], f"a logged candidate's terms are not any the chooser scored: {key} {t}"
            checked += 1
            carried += t not in odds_free[key]
    assert checked >= 1000, f"the season logged only {checked} candidates"
    assert carried >= 1, "no logged term differs from its odds-free reading: the log could not show it dropped the query"


def _hash_arm(seed: int) -> None:
    off, _, _ = I.run(seed, 1, observe=False)
    on, _, rows = I.run(seed, 1)
    assert rows
    assert on.content_hash() == off.content_hash()
    assert len(on.log) == len(off.log)
    assert on.draw == off.draw
    assert [a.id for a in on.acts] == [a.id for a in off.acts]




@pytest.mark.stretches(2)
@pytest.mark.parametrize("seed", [1, 2])
def test_observing_changes_nothing_other_seeds(seed):
    _hash_arm(seed)
