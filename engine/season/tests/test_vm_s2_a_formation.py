"""v12 B25.02 (`14_VERBS_SOCIAL2_A_formation_on_what_is_known` edit 5): `interview` FORMS ONLY ON A PERSON WHO IS PRESENT.

Lane: the engine's formation (`decision/options.py::opening_set`) and the aperture's per-verb counts (game-state: it observes which Candidates a
person forms and which acts the season executes or refuses).

  * `test_interview_forms_only_on_a_present_person`: a person who knows a present person, an absent person, himself, a rung and a Record is
    offered `interview` on the first alone, under `telling_hearers: seen_since_move`; the control arm `known` forms it on the absent one too;
  * `test_s2a_refusals_and_executions`: the gate's reading function (S2A "Gate"), over `harness/aperture.py`'s counts at seeds 0-2, one season:
    no `interview` refused on `exists:Person=0` and none on its own subject, and executions not below the base reading. B25.03 and B25.15 extend it.
The realm hash is a commit-body reading, never an assertion here.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness import aperture
from engine.season.queries import world_q
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.state.carriers import Claim

from .test_in53_vacancy_need import _formed, _know
from .test_works_founding import ABSENT, PRESENT, _world

# `aperture 1 s` on the base `f22bdda`, `PYTHONHASHSEED=0`, the realm world's `interview` executions (the source's `4/5/5` pre-dates B01, C3-N27).
BASE_INTERVIEW_EXECUTED = {0: 5, 1: 3, 2: 6}
OTHER = "p_other"                                   # a third person at the harbour (`tiny_world`: `p_low`, `p_mid`, `p_other` in `Hh`)


def _interviews(w, pid):
    return [c for q in world_q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "interview"]


def _sighting(w, pid, who, cid="c_saw"):
    w.persons[pid].ledger.append(Claim(cid, pid, who, SEEN_PREDICATE, Seen(stratum="speech", who=who), 0, "firsthand", 100, "own", 0))


def _subjects(arm, who, seen=()):
    """The subjects PRESENT is offered `interview` on, when he knows `who` and has seen `seen`, at `telling_hearers` = `arm`."""
    w, _ = _world(telling_hearers=arm)
    _know(w, PRESENT, *who)
    for i, x in enumerate(seen):
        _sighting(w, PRESENT, x, f"c_saw{i}")
    return w, {c.subject for c in _interviews(w, PRESENT)}


def test_interview_forms_only_on_a_present_person():
    row = VERB_TABLE["interview"]
    assert "subject" in row.with_operands() and row.referent_class == "Person" and row.counterparty == "subject"
    _, control = _subjects("known", (ABSENT,))
    assert control == {ABSENT}, "the control forms no interview on a known person: the arm under test cannot show a removal"
    assert _subjects("seen_since_move", (ABSENT,))[1] == set()                 # known, placed nowhere with him: no interview
    assert _subjects("seen_since_move", (OTHER,), seen=(OTHER,))[1] == {OTHER}   # his own sighting places OTHER with him: the one he is offered
    w, every = _subjects("seen_since_move", (OTHER, ABSENT, "S", "Hh"), seen=(OTHER,))   # a rung or a Record he knows of is never an interviewee
    assert every == {OTHER} and PRESENT not in every and every <= set(w.persons)
    assert any(r not in w.persons for q in world_q.questions_for(w, w.persons[PRESENT]) for r in q.referents), "no non-person question: nothing was excluded"


def test_s2a_refusals_and_executions():
    checked = 0
    for seed, base in BASE_INTERVIEW_EXECUTED.items():
        m = aperture.measure_world(build_realm, seed, 1)
        reasons = m["reasons"].get("interview", {})
        assert not [r for r in reasons if "exists" in r or "counterparty" in r], (seed, reasons)   # no non-person, no self-subject refusal
        ex = aperture.verb_counts(m, ["interview"], m["foldable"])["interview"]["ex"]
        assert ex >= base, (seed, ex, base)
        checked += 1
    assert checked == len(BASE_INTERVIEW_EXECUTED)
