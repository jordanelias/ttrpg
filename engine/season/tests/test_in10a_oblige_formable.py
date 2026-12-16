"""IN-10 (a) (H-203, DECISION 2026-10-13 [ASSUMPTION; medium; Jordan to correct]) -- `oblige`
FORMABLE: a person forms an `oblige` on a seat he has been TOLD OF, and on no other.

#453 `:524`: *"type clause 1 once a seat can be a referent -- from a held Record's `terms` (the
enabler) or a `tenure.opened` deposit (K-25)"*; `:1389-1391`: the row is unchanged. Built as
`referent_class: Office` on the untyped row (IN-53 D1's partition), fed by
`queries/world_q.py::seats_named` (a ledger claim about the seat, or a held document whose `terms`
names it), spliced onto the question the person answers in `questions_for`, and the seat carried on
`subject` by `decision/options.py::_operands` so both counterparty clauses see it.

  (1) `seats_named`: nothing for a person told of nothing; the seat for a deposit about it and for a
      held document whose `terms` names it; NOT for a document naming it only as its addressee;
  (2) `questions_for` carries the named seat as an `Office` referent on its first question, and with
      no claim the questions are unchanged (the control);
  (3) the Candidate formed from that question folds to `duty.taken` -- the edge `establishment_of`
      reads -- and a person told of no seat forms none;
  (4) RETIRED 2026-10-13 (the session user's "Relax exit rules"; plan §0.5): the realm falsifier
      and exit on `build_realm(0)` at 4 seasons. The falsifier read `ledger_names`, the function the
      formation reads (H-203's own note: circular), and was non-vacuous only when seed 0's season-4
      `confer` executed; (1)-(3) and the partition control below prove the wiring.

MUTATIONS, run at the build: `seats_named` returning every office (the seat no longer named by a
deposit or a Record) reddens (1) and (2) -- formation still holds, because `referent_named` asks the
same owner (`person_q.ledger_names`) person-side; deleting that decline in `opening_set` reddens
`test_in10a_a_conferrers_vacancy_is_not_a_seat_he_was_told_of` and `test_obligees.py::test_17a_...`.
"""
import pytest

from engine.season.data.matrix import Step, WriteClass
from engine.season.decision import assemble
from engine.season.decision.choose import _payload_of
from engine.season.decision.options import opening_set
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act, Claim

from ._gov_fixtures import commit as _commit
from engine.season.data.rosters import faction_prop_id

SEAT = "off_duke"


def _of_its_faction(w, pid, seat=SEAT):
    """R08.in/1 (S-R08.02): `oblige` forms only on a told-of seat of a faction he is in (`world_q.faction_seats`), so the person joins the seat's faction first."""
    _commit(w, pid, faction_prop_id(w.offices[seat].faction))


def _world():
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _told(w, pid, subject, predicate="tenure.opened", value=True, n=0):
    w.persons[pid].ledger.append(Claim(f"c_told_{pid}_{n}", pid, subject, predicate, value, 0,
                                       "firsthand", 100, "own"))


def _oblige_formed(w, pid):
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    if not qs:
        return []
    return [c for c in opening_set(p, assemble(p, qs[0], 12), qs[0], w.fixtures)
            if c.verb == "oblige"]


# (1) ----------------------------------------------------------------------------------------------

def test_in10a_seats_named_reads_deposits_and_a_held_documents_terms_only():
    w, _ = _world()
    p = w.persons["p_mid"]
    assert world_q.seats_named(w, p) == ()
    _told(w, "p_mid", SEAT)
    assert world_q.seats_named(w, p) == (SEAT,)
    w2, _ = _world()
    _told(w2, "p_mid", "rec_w", "content:dispensation",
          (("terms", SEAT), ("to", ("p_mid",)), ("at", None)))
    assert world_q.seats_named(w2, w2.persons["p_mid"]) == (SEAT,)
    w3, _ = _world()
    _told(w3, "p_mid", "rec_w", "content:dispensation",
          (("terms", "p_low"), ("to", (SEAT,)), ("at", None)))
    assert world_q.seats_named(w3, w3.persons["p_mid"]) == (), "an addressee is not what it is about"


# (2) ----------------------------------------------------------------------------------------------

def test_in10a_questions_carry_a_named_seat_as_an_office_and_nothing_otherwise():
    w, _ = _world()
    p = w.persons["p_mid"]
    before = world_q.questions_for(w, p)
    assert all(not q.classes for q in before)
    _told(w, "p_mid", SEAT)
    after = world_q.questions_for(w, p)
    assert after and (SEAT, "Office") in after[0].classes, after[:1]
    assert all(not q.classes for q in after[1:])
    # the plain referents, id and source of the question he answers are not touched (the partition)
    if before:
        assert (after[0].id, after[0].source) == (before[0].id, before[0].source)


# (3) ----------------------------------------------------------------------------------------------

def test_in10a_a_seat_he_was_told_of_forms_an_oblige_that_executes():
    w, d = _world()
    assert _oblige_formed(w, "p_mid") == [], "an `oblige` formed with no seat named"
    _told(w, "p_mid", SEAT)
    assert _oblige_formed(w, "p_mid") == [], "R08.in/1 control: told of the seat but in none of its faction, no `oblige` forms"
    _of_its_faction(w, "p_mid")
    got = _oblige_formed(w, "p_mid")
    assert [(c.subject, c.operands) for c in got] == [(SEAT, {"subject": SEAT})], got
    a = Act(id="ob_in10a", actor="p_mid", verb="oblige", payload=_payload_of(got[0]))
    # swearing to a seat is a draw (B25.04): the fold is given a PLANTED Success band, so this observes the edge the formed act opens and not the dice
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), a, Resolution("Success", {}))
    assert [e.kind for e in out] == ["duty.taken"], [e.kind for e in out]
    assert "p_mid" in world_q.establishment_of(w, SEAT)


def test_in10a_a_conferrers_vacancy_is_a_seat_he_was_told_of():
    """ONE CLASS, ONE SOURCE (`referent_named`): RE-RECORDED AT v12 B11.08 (`08_FI_01` edit 3), which made a vacancy the claims his OWN ledger
    holds of it -- it was a world read, so `p_king` was offered the empty `off_reeve` as `Office` and `confer` formed with nothing in his ledger
    naming it, and `oblige` (which needs the seat named) did not until he was told of it. Now a seat he may fill and has heard empty IS one he
    was told of: `confer` and `oblige` both form on it; one he has heard nothing of forms neither (the control: no question at all)."""
    from .test_fi_referents import hears_of
    from .test_g3_not_yours import _gov_world
    w, _ = _gov_world()
    p = w.persons["p_king"]
    assert world_q.questions_for(w, p) == [], "control: he has heard nothing of the seat, so it is no occasion"
    hears_of(p, "off_reeve", "p_gone", kind="tenure.closed", when=-2)
    _of_its_faction(w, "p_king", "off_reeve")
    (q,) = world_q.questions_for(w, p)
    assert ("off_reeve", "Office") in q.classes, q
    got = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    assert any(c.verb == "confer" and c.subject == "off_reeve" for c in got)
    assert "off_reeve" in {c.subject for c in got if c.verb == "oblige"}


def test_in10a_the_seat_holder_is_offered_his_own_seat_and_the_fold_refuses_it():
    """The referent is a fact about what he was told, not a filter on what he may do: the duke told
    of his own seat forms the Candidate and `_req_oblige` clause 3 refuses it (`duty.refused`)."""
    w, d = _world()
    _told(w, "p_high", SEAT)
    _of_its_faction(w, "p_high")
    got = _oblige_formed(w, "p_high")
    assert [c.subject for c in got] == [SEAT]
    a = Act(id="ob_in10a_self", actor="p_high", verb="oblige", payload=_payload_of(got[0]))
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["duty.own_seat"], [e.kind for e in out]      # B21.83: the `own_seat` clause's kind


def test_in10a_a_precondition_refusal_closes_the_seat_for_the_season_and_a_lost_contest_does_not(monkeypatch):
    """S-R03.01 through the DRIVER (the unit test hand-builds `_refused`): the duke offered his own seat every lap is refused `duty.own_seat`
    (no degree: a precondition) in lap 0 and the seat is closed to him for the rest of the season -- one refusal, not one per lap. THE CONTROLS:
    with the closure disabled the same chooser is refused every lap (the count can see a re-formation); and a refusal AT a band (a lost
    contest, `degree` set) is not recorded, so the same seat is offered and refused again."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES
    from engine.season.harness.play_surface import dispatching_chooser
    from engine.season.loop import deliberate as DEL
    from engine.season.state.carriers import Scene

    real_closed = DEL._closed_by_refusal

    def season(closure=True, band=None):
        w = P.tiny_world(DEFAULT_FIXTURES.sweep("scene_budget", 5))
        d = SeasonDriver(w)
        _told(w, "p_high", SEAT)
        _of_its_faction(w, "p_high")
        got = _oblige_formed(w, "p_high")
        n = [0]

        def choose(p, v, s, ask_budget, auto):
            n[0] += 1
            a = Act(id=f"ob_{n[0]}", actor=p.id, verb="oblige", payload=_payload_of(got[0]))
            return [Scene(f"sc_{n[0]}", p.id, [a])]
        # set on EVERY call (not only to disable it): a patch left from the control season would otherwise stay on for the band season,
        # which would then pass with the `degree is None` bar removed, because no closure would be running to be tested.
        monkeypatch.setattr(DEL, "_closed_by_refusal", real_closed if closure else (lambda p, refused: set()))
        if band is not None:
            orig = d.resolve

            def banded(token, acts, *a, **k):
                out = orig(token, acts, *a, **k)
                for e in out:
                    e.degree = band
                return out
            d.resolve = banded
        d.season(dispatching_chooser(P.NOCHOOSE, {"p_high": choose}), question=None,
                 contest_max_depth=w.fixtures.get("contest_max_depth"))
        return [e for e in w.log if e.kind == "duty.own_seat"]

    closed = season()
    assert len(closed) == 1, [e.kind for e in closed]
    assert len(season(closure=False)) >= 2, "control: without the closure the refused seat is offered every lap"
    assert len(season(band="Failure")) >= 2, "a refusal at a band is a lost contest, and is retried"


@pytest.mark.parametrize("verb,value,match", [
    ("oblige", "true", "is `true` or `false`"),
    ("give", True, "without a referent_class"),
])
def test_in10a_the_loader_refuses_a_malformed_referent_named(monkeypatch, verb, value, match):
    from engine.season.data import verbs as _verbs
    from .test_in53_vacancy_need import _planted
    _planted(monkeypatch, verb, "referent_named", value)
    with pytest.raises(SystemExit, match=match):
        _verbs._load_verb_table()


def test_in10a_the_partition_moves_no_other_rows_formations():
    """THE CROWD-OUT CONTROL AT FORMATION, BY CONSTRUCTION (`test_in53v_a_the_partition_...`'s form,
    with every person TOLD OF every seat): every row declaring no `referent_class:` forms exactly
    what the same question forms with its classed referents stripped."""
    from engine.season.data.verbs import VERB_TABLE
    from .test_g3_not_yours import _gov_world
    from .test_in53_vacancy_need import _sig
    import dataclasses
    classed_rows = {v for v, r in VERB_TABLE.items() if r.referent_class}
    w, _ = _gov_world()
    for i, pid in enumerate(w.persons):
        for j, o in enumerate(sorted(w.offices)):
            _told(w, pid, o, n=f"{i}_{j}")
        for fac in sorted({o.faction for o in w.offices.values()}):
            _commit(w, pid, faction_prop_id(fac))      # R08.in/1: a member of every faction, so every told-of seat is one of his own
    checked = 0
    for pid, p in w.persons.items():
        for q in world_q.questions_for(w, p):
            v = assemble(p, q, 12)
            got = opening_set(p, v, q, w.fixtures)
            bare = opening_set(p, v, dataclasses.replace(q, classes=()), w.fixtures)
            assert _sig(c for c in got if c.verb not in classed_rows) == _sig(bare), (pid, q.id)
            checked += any(c.verb == "oblige" for c in got)
    assert checked >= 3, checked
