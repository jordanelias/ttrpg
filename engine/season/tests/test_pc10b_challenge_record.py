"""v10 PC-10b (RS-25; H-240 route (1)) -- A CHALLENGE IS A RECORD, `accept` BINDS TO IT, AND A DUEL MAY END IN A YIELD.

`challenge` mints a `challenge` Record (`rosters.yaml: record_kinds`: `terms` the challenged, `to` the same person as
addressee, `stakes` the duel's term, `challenger` the actor) through `_eff_challenge`. `accept` declares
`referent_class: Record`, `counterparty: to`, and a cell asking `exists:challenge` and the new `names:<operand>` stem
(`data/requires.py`, WORLD-ONLY): `names:to` -- the Record's `challenger` is the opponent -- and `names:actor` -- its
`terms` is the acceptor. The duel is fought under the Record's `stakes`, through CP-T03-09's ONE path
(`seam/wrappers/combat.py::combat_input` -> `PersonalCombatInput.terms`), `'blood'` where it names none (v11 CR-87,
`duel_terms`' `accept` line; PC-10b had `'death'`); the yield rides
the result (`surrender`), earning `duel.yielded` for the yielder alone, never a band (H-98).

  FALSIFIER: a seeded `blood` challenge resolves with `surrender` set; under `death` Felled stays reachable; the
  Record's `stakes` holds the term and `terms` the person (the key split); an `accept` with no challenge behind it is
  refused AT ITS CELL, before any draw; a hand-built `accept` on a challenge reaches the seam with two Person claimants;
  a `blood` duel whose first wound is not decisive emits `duel.yielded` and no `person.died` (seeds picked as
  `tests/valoria/test_combat_duel_terms.py::_blood_cases` picks them -- no universal is asserted); a yield read as a
  fourth band fails.
  PLANTED FAILURE: the `names` conjuncts deleted, a no-challenge `accept` executes.
  CONTROLS: no challenge Record -> `accept` refuses; `stakes: death` builds today's lethal duel exactly; an
  unchallenged `fight` between the same pair stays lethal; `challenge_terms` equals the engine's `DUEL_TERMS` (a test,
  never an import into `engine/season/data`).
"""
from __future__ import annotations

import dataclasses
import importlib
import types
from unittest import mock

import pytest

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

from ..data import requires as REQ
from ..data.matrix import Step, WriteClass
from ..data.requires import CELL_STEMS, REQUIRES_STEMS, UNKNOWN, WORLD_ONLY_STEMS, Relation, build_typed_requires
from ..data.rosters import CHALLENGE_TERMS, COMBAT_BANDS
from ..data.verbs import KIND_VERB, RECORD_REFERENT_KINDS, VERB_TABLE
from ..decision.options import holds_own_document
from ..gaps import Forbidden
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..loop.matter import _die
from ..queries import world_q
from ..seam import Resolution
from ..seam.wrappers import combat
from ..state.carriers import Act, Office, Record, Tenure
from ..state.world import Claim

from ._seat_at_success import challenge_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = pytest.mark.usefixtures("challenge_at_success")   # B28.06: the Record, `accept` and the duel are the question here, not the issue's draw

ACC, CHAL, THIRD = "p_low", "p_mid", "p_other"     # tiny_world: all three live at the hearth `Hh`
TRIES = 80                                            # accept act ids scanned for a scene of a given shape


@pytest.fixture(autouse=True)
def _a_dispute_behind_every_challenge(monkeypatch):
    """v11 CR-87 added `challenge`'s DISPUTE conjunct (`dispute`, `person_q.holds_dispute`); this file's subject is the
    Record, the terms and the yield, so every challenger here holds his dispute. `test_cr87_violence_contexts.py` owns
    the conjunct (it reads the real owner, and its control strips the conjunct)."""
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read: True)


def _world():
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _run(w, d, *acts):
    """RESOLVE then ENCOUNTER (`the body` is fought at ENCOUNTER), logged as a season does."""
    depth = w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    return out


def _kinds(events):
    return [e.kind for e in events]


def _challenge(stakes=None, actor=CHAL, subject=ACC, aid="ch0"):
    payload = {"subject": subject} if stakes is None else {"subject": subject, "stakes": stakes}
    return Act(id=aid, actor=actor, verb="challenge", payload=payload)


def _accept(i, record="rec:ch0", to=CHAL, actor=ACC):
    return Act(id=f"acc{i}", actor=actor, verb="accept", payload={"subject": record, "to": to})


def _challenged(stakes=None):
    """A world in which `CHAL` has challenged `ACC` (a real `challenge` act through the fold)."""
    w, d = _world()
    out = _run(w, d, _challenge(stakes))
    assert _kinds(out) == ["challenge.issued"], _kinds(out)
    return w, d


class _Spy:
    """Records every scene the personal-combat entry fights: the typed input and the module's return. Wraps
    `combat.entry_for`, the module global `combat.resolve` reads at call time, so the fold's own path is observed."""

    def __init__(self):
        self.calls = []
        self._real = combat.entry_for

    def __call__(self, prize, module, *rest):
        entry, refusal = self._real(prize, module, *rest)
        if entry is None:
            return entry, refusal

        def fn(inp, rng, **kw):
            got = entry.fn(inp, rng, **kw)
            self.calls.append((inp, got))
            return got
        return types.SimpleNamespace(fn=fn), refusal

    def patch(self):
        return mock.patch.object(combat, "entry_for", self)


def _first_wound_not_decisive(trace) -> bool:
    """`_blood_cases`' test on the season's own scene: the lethal control's FIRST wound fells nobody and the fight runs
    at least one more turn after it -- so a duel stopped by `blood` there is observably a yield, not a felling."""
    k = next((i for i, e in enumerate(trace) if e.get("kind") == "wound"), None)
    if k is None or trace[k].get("felled"):
        return False
    return any(e.get("kind") == "round_start" for e in trace[k + 1:])


# ---------------------------------------------------------------------------------------------------------------
# 1 -- THE ROSTER, THE STEM, THE ROW
# ---------------------------------------------------------------------------------------------------------------

def test_challenge_terms_equal_the_engines_duel_terms():
    """The roster is checked against the engine's closed set by this test alone; that no `engine/season/data` module
    reaches the engine is `tests/valoria/test_engine_does_not_import_systems.py`'s (a file-path subprocess probe)."""
    assert combat.engine() is not None
    # by name, inside the function: `test_importing_every_engine_module_pulls_in_no_subsystem` fails on a module-scope import and the ratchet counts a written one
    wrapper = importlib.import_module("modules.combat.wrapper")
    assert set(CHALLENGE_TERMS) == set(wrapper.DUEL_TERMS), (CHALLENGE_TERMS, wrapper.DUEL_TERMS)


def test_names_is_a_world_only_grammar_stem_and_not_a_cell():
    assert "names" in REQUIRES_STEMS and "names" in WORLD_ONLY_STEMS and "names" not in CELL_STEMS
    assert REQ.OPERAND_NAMED_STEMS == frozenset({"names"})


def test_the_operand_named_shape_is_closed_to_its_stems():
    rel = Relation("subject", "names:to")
    assert rel.operands() == ("subject", "to") and rel.stems() == ("names",)
    with pytest.raises(SystemExit):
        Relation("subject", "names")                 # the stem needs its operand
    with pytest.raises(SystemExit):
        Relation("to", "with:to")                    # a bare stem may not name one
    with pytest.raises(SystemExit):                  # an operand outside the closed roster refuses at load
        build_typed_requires("accept", {"form": "relation", "of": "subject", "relation": "names:nobody"})


def test_the_accept_row_binds_a_challenge_record_against_the_opponent_on_to():
    row = VERB_TABLE["accept"]
    assert row.referent_class == "Record.challenge" and row.referent_named and row.counterparty == "to"
    assert row.opponent_operand() == "to"
    assert set(row.requires_typed.stems()) == {"exists", "names", "answerable", "with", "individual"}      # `answerable`: REFUSE/2
    assert "accept" in resolvable_verbs()
    assert RECORD_REFERENT_KINDS == frozenset({"dispensation", "challenge"})
    assert VERB_TABLE["challenge"].writes == ("Record.exists",)
    assert "duel.yielded" not in KIND_VERB                  # B15.10: `fight` declares it too, so it names no single verb
    assert VERB_TABLE["fight"].emits_by_degree["Wounded"].count("duel.yielded") == row.emits_by_degree["Wounded"].count("duel.yielded") == 1


def test_a_yield_is_not_a_fourth_band():
    """H-98: the yield rides the result. `accept`'s bands are `fight`'s, the band roster carries no yield, and only
    `Wounded` declares `duel.yielded` (a standing yielder reads his own tracker)."""
    acc, fgt = VERB_TABLE["accept"], VERB_TABLE["fight"]
    assert set(acc.emits_by_degree) == set(fgt.emits_by_degree) == set(acc.writes_by_degree)
    assert not any("yield" in b.lower() for b in COMBAT_BANDS), COMBAT_BANDS
    assert [b for b, ks in acc.emits_by_degree.items() if "duel.yielded" in ks] == ["Wounded"]


# ---------------------------------------------------------------------------------------------------------------
# 2 -- THE RECORD
# ---------------------------------------------------------------------------------------------------------------

def test_a_challenge_mints_a_record_whose_stakes_hold_the_term_and_whose_terms_hold_the_person():
    w, _ = _challenged("blood")
    rec = w.records["rec:ch0"]
    assert rec.kind == "challenge"
    assert rec.subject_matter == {"terms": ACC, "to": [ACC], "stakes": "blood", "challenger": CHAL, "force": "Success",   # B28.06: the issue's band (`challenge_at_success`)
                                  "grounds": []}            # B28.38: the dispute is answered by hand here (`_a_dispute_behind_every_challenge`), so no wrong grounds it
    assert world_q.stakes_of(w, rec.id) == "blood" != rec.subject_matter["terms"]     # the key split
    assert any(t.kind == "hold" and t.subject == CHAL and t.object == rec.id and t.live for t in w.tenures)


def test_a_computed_challenge_names_no_stakes_and_its_duel_is_fought_to_blood():
    """v11 CR-87 (ED-IN-0336): a challenge naming no stakes falls through to `rosters.yaml: duel_terms`' `accept` line,
    `blood` (was `death`, PC-10b's default) -- the one terms path, no second."""
    w, _ = _challenged(None)
    assert w.records["rec:ch0"].subject_matter["stakes"] is None
    assert world_q.stakes_of(w, "rec:ch0") is None
    assert combat.combat_input(w, [ACC, CHAL], "accept", "rec:ch0").terms == "blood"


def test_a_stakes_outside_the_roster_is_refused_naming_it():
    w, d = _world()
    with pytest.raises(Forbidden) as e:
        _run(w, d, _challenge("mercy"))
    assert "challenge_terms" in str(e.value)
    assert "rec:ch0" not in w.records


def test_writs_addressed_stamps_a_held_addressed_challenge_and_the_audience_limb_does_not_open_on_it():
    w, _ = _challenged("blood")
    w.add_tenure(Tenure("t_given", ACC, "rec:ch0", "hold", since=w.tick))        # as a `give` would leave it
    assert world_q.writs_addressed(w, w.persons[ACC]) == ("rec:ch0",)
    seat = "off_duke"                                                            # its purview reaches the hearth
    with mock.patch.object(world_q, "guard_weight", lambda *_: 1), \
            mock.patch.object(world_q, "governors_of", lambda *_: ()):
        with mock.patch.object(world_q, "_creating_act",
                               lambda *_: Act(id="x", actor=CHAL, verb="challenge", via=seat)):
            assert world_q.admits_audience(w, ACC, "Hh") is False
        # CONTROL: the same held Record read as minted by `issue` through that seat opens the limb
        with mock.patch.object(world_q, "_creating_act",
                               lambda *_: Act(id="x", actor=CHAL, verb="issue", via=seat)):
            assert world_q.admits_audience(w, ACC, "Hh") is True


# ---------------------------------------------------------------------------------------------------------------
# 3 -- THE REFUSALS, AT THE CELL, BEFORE ANY DRAW
# ---------------------------------------------------------------------------------------------------------------

def _refuses_before_any_scene(w, d, act):
    spy = _Spy()
    with spy.patch():
        out = _run(w, d, act)
    assert _kinds(out) == ["accept.refused"], _kinds(out)
    assert spy.calls == [], "a scene was fought for an accept the cell refuses"
    return out


def test_control_no_challenge_record_an_accept_is_refused_at_its_cell():
    w, d = _world()
    out = _refuses_before_any_scene(w, d, _accept(0, record="rec:none"))
    assert any(o.predicate == "exists:challenge" for o in out[0].observed)
    # the pre-PC-10b shape -- a PERSON as the subject -- is refused the same way
    _refuses_before_any_scene(w, d, Act(id="acc_old", actor=ACC, verb="accept", payload={"subject": CHAL, "to": CHAL}))
    assert ACC in w.persons and CHAL in w.persons


def test_an_accept_against_someone_who_never_challenged_is_refused_on_names_to():
    w, d = _challenged("blood")
    out = _refuses_before_any_scene(w, d, _accept(0, to=THIRD))
    assert any(o.predicate == f"names:to:{THIRD}" and o.value is False for o in out[0].observed)


def test_an_accept_by_someone_the_record_does_not_challenge_is_refused_on_names_actor():
    w, d = _challenged("blood")
    out = _refuses_before_any_scene(w, d, _accept(0, actor=THIRD))
    assert any(o.predicate == f"names:actor:{THIRD}" and o.value is False for o in out[0].observed)


def test_planted_failure_the_names_conjuncts_deleted_lets_a_no_challenge_accept_execute():
    """The mutant cell is `accept`'s less its two `names` conjuncts. The SAME no-challenge `accept` (the challenge is
    `CHAL`'s; the acceptor fights `THIRD`, who never challenged) is refused on the shipped cell and fought on the
    mutant -- so the stem is what refuses it."""
    row = VERB_TABLE["accept"]
    clauses = [c for c in row.requires_typed.requirement.clauses
               if not (isinstance(c, Relation) and c.stems() == ("names",))]
    assert len(clauses) == len(row.requires_typed.requirement.clauses) - 2
    mutant = dataclasses.replace(row, requires_typed=REQ.TypedRequires(REQ.AllOf(tuple(clauses))))
    w, d = _challenged("blood")
    _refuses_before_any_scene(w, d, _accept(0, to=THIRD))
    w, d = _challenged("blood")
    spy = _Spy()
    with mock.patch.dict(VERB_TABLE, {"accept": mutant}), spy.patch():
        out = _run(w, d, _accept(1, to=THIRD))
    assert "accept.refused" not in _kinds(out) and "accept.declared" in _kinds(out), _kinds(out)
    assert [inp.claimants for inp, _ in spy.calls] == [(ACC, THIRD)]


# ---------------------------------------------------------------------------------------------------------------
# 4 -- THE DUEL: TWO PERSONS, THE TERMS, THE YIELD
# ---------------------------------------------------------------------------------------------------------------

def test_a_hand_built_accept_on_a_challenge_reaches_the_seam_with_two_person_claimants():
    w, d = _challenged("blood")
    spy = _Spy()
    with spy.patch():
        out = _run(w, d, _accept(0))
    assert "accept.refused" not in _kinds(out) and "accept.declared" in _kinds(out), _kinds(out)
    assert len(spy.calls) == 1, "no scene, or more than one"
    inp, got = spy.calls[0]
    assert inp.claimants == (ACC, CHAL) and all(c in w.persons or c in (ACC, CHAL) for c in inp.claimants)
    assert got.claimants == (ACC, CHAL) and inp.terms == "blood"


def _scan(stakes):
    """`[(act index, scene input, scene return, events)]` for `TRIES` accepts, each on a fresh challenged world."""
    out = []
    for i in range(TRIES):
        w, d = _challenged(stakes)
        spy = _Spy()
        with spy.patch():
            evs = _run(w, d, _accept(i))
        assert len(spy.calls) == 1, (i, _kinds(evs))
        out.append((i, spy.calls[0][0], spy.calls[0][1], evs, w))
    return out


def test_a_seeded_blood_challenge_resolves_with_surrender_set():
    scenes = _scan("blood")
    assert all(inp.terms == "blood" for _, inp, _, _, _ in scenes)
    yielded = [i for i, _, got, _, _ in scenes if got.surrender is not None]
    assert yielded, "no blood duel in the scan stopped on its term: the falsifier observed nothing"


def test_under_death_felled_stays_reachable_and_a_duel_yield_is_unaccepted():
    """B15.10 (A-24): under `death` a wounded duellist can fail his yield roll and the scene ends with both alive; the yield is then no acceptance
    (`accepted` is `None`: what the victor does with an unresisting man is the host's), and felling stays reachable."""
    scenes = _scan("death")
    assert all(inp.terms == "death" for _, inp, _, _, _ in scenes)
    assert any("person.died" in _kinds(evs) for _, _, _, evs, _ in scenes), "no death under lethal terms"
    yielded = [got for _, _, got, evs, _ in scenes if "duel.yielded" in _kinds(evs)]
    assert yielded and all(got.surrender is not None and got.surrender.accepted is None for got in yielded)


def test_a_blood_duel_whose_first_wound_is_not_decisive_emits_duel_yielded_and_no_death():
    """Seeds picked on the LETHAL CONTROL of the same act (`stakes: death`, the same scene seed): its first wound fells
    nobody and the fight goes on. Under `blood` the yield is ONE keyed roll per wounded party per round
    (`wrapper.settle_round`), so a given seed need not yield (it may pass the roll and fight on, and end in a felling that
    `blood` does not make a death). The law is therefore two-sided: under `blood` nobody dies, and the seam carries
    `duel.yielded` exactly where the module's own trace carries a failed `yield` -- and most picked seeds do yield."""
    lethal = {i: got for i, _, got, _, _ in _scan("death")}
    picked = [i for i, got in lethal.items() if _first_wound_not_decisive(got.trace)]
    assert picked, "no scene with a non-decisive first wound in the scan: the falsifier observed nothing"
    checked = yielded = 0
    for i, inp, got, evs, w in _scan("blood"):
        if i not in picked:
            continue
        ks = _kinds(evs)
        assert "person.died" not in ks, (i, ks)
        assert ACC in w.persons and CHAL in w.persons
        drawn = [e for e in got.trace if e.get("kind") == "yield"]               # the module's own yield, if its roll failed
        assert ("duel.yielded" in ks) == bool(drawn) == (got.surrender is not None), (i, ks, drawn, got.surrender)
        if drawn:
            yielder = got.surrender.by
            assert [e["by"] for e in drawn] == [yielder] and drawn[0]["degree"] == "fail", drawn
            ev = next(e for e in evs if e.kind == "duel.yielded")
            assert ev.degree == "Wounded", ev.degree                              # a band, not a fourth one
            assert {c.subject for c in ev.changes} == {yielder}, "the yield was earned by someone who did not yield"
            yielded += 1
        checked += 1
    assert checked == len(picked) >= 1
    assert yielded * 2 > checked, f"{yielded} of {checked} non-decisive-first-wound blood duels yielded: the yield roll is not firing"


def test_control_stakes_death_builds_todays_duel_exactly():
    """The record a death-stakes challenge's `accept` builds is the record a lethal `fight` between the pair builds --
    the input the scene is drawn from, so the duel is today's. (A stakes-less challenge is fought to `blood` since
    v11 CR-87: the test above.)"""
    w, _ = _challenged("death")
    assert (combat.combat_input(w, [ACC, CHAL], "accept", "rec:ch0")
            == combat.combat_input(w, [ACC, CHAL], "fight"))


def test_the_sampler_reads_the_challenges_stakes_the_fold_fights_under():
    """`fight_estimate` takes the record the act names and builds the SAME input `resolve` does (batch close, A2): a
    `death` challenge is sampled under lethal terms (a yield there is the roll's, a smaller share than the `yield` term's: B15.10), a `yield`
    challenge under the yield term."""
    w_death, _ = _challenged("death")
    w_yield, _ = _challenged("yield")
    dead = combat.fight_estimate(w_death, ACC, None, CHAL, "accept", "rec:ch0")
    yld = combat.fight_estimate(w_yield, ACC, None, CHAL, "accept", "rec:ch0")
    assert dead["status"] == yld["status"] == "ESTIMATED"
    assert 0.0 < dead["yielded"] < yld["yielded"], (dead, yld)


def test_control_an_unchallenged_fight_between_the_same_pair_stays_lethal():
    w, d = _challenged("blood")
    spy = _Spy()
    with spy.patch():
        _run(w, d, Act(id="f0", actor=ACC, verb="fight", payload={"subject": CHAL}))
    assert [inp.terms for inp, _ in spy.calls] == ["death"]


def test_the_names_reader_answers_off_the_one_map():
    w, _ = _challenged("yield")
    assert world_q.record_names(w, "rec:ch0", "to", CHAL) is True
    assert world_q.record_names(w, "rec:ch0", "to", ACC) is False
    assert world_q.record_names(w, "rec:ch0", "actor", ACC) is True
    assert world_q.record_names(w, "rec:ch0", "from", CHAL) is UNKNOWN             # the kind maps no `from`
    assert world_q.record_names(w, "rec:none", "to", CHAL) is UNKNOWN
    w.records["rec:writ"] = Record("rec:writ", "Hh", "dispensation",
                                   subject_matter={"terms": ACC, "to": [CHAL], "at": None, "force": None})
    assert world_q.record_names(w, "rec:writ", "to", CHAL) is True                  # an addressee list names each


# ---------------------------------------------------------------------------------------------------------------
# WAR/1 -- A CHALLENGE SPOKEN FACE TO FACE STANDS; "STILL OPEN" HAS ONE READING
# ---------------------------------------------------------------------------------------------------------------

SPOKEN = "rec:ch0"


def _spoken(band=Degree.SUCCESS, stakes=None, aid="ch0"):
    """`CHAL` calls `ACC` out to his face, at `band`: the real fold, then the real WITNESS, so `ACC` hears it."""
    w, d = _world()
    out = _say(w, d, band, aid, stakes)
    return w, d, out


def _say(w, d, band=Degree.SUCCESS, aid="ch0", stakes=None):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), _challenge(stakes, aid=aid), Resolution(DEGREE_LABEL[band], {}))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _next_season(w, d):
    w.tick += 1
    out = d.matter(mint_token(w, WriteClass.MATTER), [])
    d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _declined(w):
    return [c for p in w.persons.values() for c in p.ledger if c.predicate == world_q.CHALLENGE_DECLINED_KIND]


def test_a_spoken_challenge_left_unanswered_reads_declined():
    w, d, out = _spoken()
    assert _kinds(out) == ["challenge.issued"]
    assert world_q.served_at(w, SPOKEN, ACC) == w.tick, "heard in person is not served"
    _next_season(w, d)
    assert _declined(w), "a challenge made in person and left unanswered was never read as declined"


def test_once_the_decline_has_been_read_the_challenge_cannot_be_fought():
    """The answer window's last season is open until the ripening is read; a later lap of that season finds it closed."""
    w, d, _ = _spoken()
    _next_season(w, d)
    assert _declined(w) and world_q.challenges_heard(w, w.persons[ACC]) == ()


def test_a_laughed_off_challenger_can_challenge_again():
    """The paper stays in his hand, but the room laughed: by his own ledger it is closed, so it declines no new `challenge` of his. CONTROL: one that
    landed still does. The man he called out may still answer, so until the window has passed HE is not offered again: the fold would refuse a second."""
    for band, holds in ((Degree.FAILURE, False), (Degree.SUCCESS, True)):
        w, d, _ = _spoken(band)
        assert holds_own_document(w.persons[CHAL], "challenge") == holds, band
    w, d, _ = _spoken(Degree.FAILURE)
    for season, offered in enumerate((False, False, True)):
        assert (ACC in world_q.disputes_held(w, w.persons[CHAL])) == offered, season
        assert _kinds(_say(w, d, aid=f"ch_again{season}")) == ["challenge.issued" if offered else "challenge.refused"], season
        _next_season(w, d)


def test_a_laughed_off_challenge_stands_and_refusing_it_costs_nothing():
    w, d, out = _spoken(Degree.FAILURE)
    assert _kinds(out) == ["challenge.failed"]
    assert w.records[SPOKEN].subject_matter["force"] == DEGREE_LABEL[Degree.FAILURE]
    assert world_q.challenges_heard(w, w.persons[ACC]) == (SPOKEN,), "a challenge spoken to his face did not stand"
    assert world_q.served_at(w, SPOKEN, ACC) == w.tick
    _next_season(w, d)
    assert _declined(w) == []


def test_a_second_challenge_is_refused_while_one_is_open():
    w, d, _ = _spoken()
    assert _kinds(_say(w, d, aid="ch1")) == ["challenge.refused"]
    assert "rec:ch1" not in w.records
    w.tick += w.fixtures.get("challenge_answer_ticks") + 1          # CONTROL: the first one lapsed
    assert _kinds(_say(w, d, aid="ch2")) == ["challenge.issued"]


def test_a_call_out_never_heard_bars_the_next_for_the_window_only():
    """He left before the lap was witnessed, so nothing served it and nothing reads it declined; it barred every later call-out of him, for ever."""
    w, d, _ = _spoken()
    w.persons[ACC].ledger[:] = [c for c in w.persons[ACC].ledger if c.subject != SPOKEN]
    ticks = w.fixtures.get("challenge_answer_ticks")
    assert world_q.served_at(w, SPOKEN, ACC) is None and _kinds(_say(w, d, aid="ch1")) == ["challenge.refused"]
    assert holds_own_document(w.persons[CHAL], "challenge", (w.tick, ticks)), "within the window his own paper bars him"
    w.tick += ticks + 1
    assert not holds_own_document(w.persons[CHAL], "challenge", (w.tick, ticks)), "the paper in his hand barred him from calling out anyone"
    assert _kinds(_say(w, d, aid="ch2")) == ["challenge.issued"]
    # the old paper put in his hand after it does not open a second duel beside the new one
    w.persons[ACC].ledger.append(Claim("c_late", ACC, SPOKEN, sorted(world_q.TENDER_KINDS)[0], True, w.tick, "firsthand", 100, "own"))
    assert world_q.served_at(w, SPOKEN, ACC) == w.tick and world_q.challenges_heard(w, w.persons[ACC]) == ("rec:ch2",)


def test_a_lapsed_challenge_is_closed_to_the_prompt_and_the_fold():
    w, d, _ = _spoken()
    ticks = w.fixtures.get("challenge_answer_ticks")
    w.tick += ticks                                                # the last season it may be answered in
    assert world_q.challenges_heard(w, w.persons[ACC]) == (SPOKEN,)
    w.tick += 1
    assert world_q.challenges_heard(w, w.persons[ACC]) == ()
    body = {pid: w.persons[pid].body for pid in (ACC, CHAL)}
    for i in range(10):
        out = _run(w, d, _accept(i))
        assert "body.changed" not in _kinds(out) and "person.died" not in _kinds(out), (i, _kinds(out))
    assert {pid: w.persons[pid].body for pid in (ACC, CHAL)} == body


def test_an_accept_declared_and_never_fought_leaves_the_challenge_open():
    w, d, _ = _spoken()
    w.persons[ACC].ledger.append(Claim("c_declared", ACC, SPOKEN, "accept.declared", True, w.tick, "firsthand", 100, "own", doer=ACC))
    assert world_q.challenges_heard(w, w.persons[ACC]) == (SPOKEN,)


def test_an_answered_challenge_is_not_offered_again_whatever_the_duel_did():
    untouched = 0
    for i in range(400):                                           # an untouched scene is rare under `death` (about 1 in 400)
        w, d, _ = _spoken(stakes="death")
        out = _run(w, d, _accept(i))
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        if "contest.undecided" not in _kinds(out):
            continue
        untouched += 1
        assert world_q.challenges_heard(w, w.persons[ACC]) == (), (i, _kinds(out))
        break
    assert untouched, "no scanned scene ended untouched, so the claim was never tested"


@pytest.mark.parametrize("dies", [False, True])
def test_a_dead_challengers_call_out_is_neither_answered_nor_declined(dies):
    """PREMISE-CHECK 2026-12-24: after the challenger died the challenged was still offered the duel and was then read as
    declining it. CONTROL: with him alive it is open and, unanswered past the window, declined by `ACC`."""
    w, d = _challenged()
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), list(w.log))        # hearing it serves it
    if dies:
        w.step, w._emitted_by_write = Step.MATTER, []
        _die(w, mint_token(w, WriteClass.MATTER), CHAL)
    assert world_q.challenges_heard(w, w.persons[ACC]) == (() if dies else ("rec:ch0",))
    w.tick = 1
    assert world_q.challenge_declined_by(w, "rec:ch0") == (None if dies else ACC)
