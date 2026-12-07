"""v12 B25.02 (`14_VERBS_SOCIAL2_A_formation_on_what_is_known` edit 5; A-63, an `interview` is a visit): `interview` IS OF A PERSON WHO IS PRESENT.

Lane: the season loop's formation (`decision/options.py::opening_set`) and its fold (`loop/resolve.py::_admits`), suite `fi` (game-state: it
observes which Candidates a person forms and whom the season's admitted interviews were of).

  * `test_interview_forms_only_on_a_present_person`: a person who knows a present person, an absent person, a rung and a Record is offered
    `interview` on the present one alone under `telling_hearers: seen_since_move`, and never on himself; the control arm `known` forms it on the
    absent one too (formation drops nobody there; the fold's world-only `with` refuses him);
  * `test_s2a_refusals_and_executions`: the gate's reading (S2A "Gate", as amended at B25.02: the source's base counted the interviews of absent
    persons and of oneself that this item removes) at seeds 0-2, one season, read at the fold: no `interview` is attempted on a non-person or on
    the actor himself, every admitted one is of a present other person, and the base's own count of those was 0, 0, 0 at the item's parent, so no floor is asserted. B25.03 and B25.15 extend it.
The realm hash is a commit-body reading, never an assertion here.
"""
from __future__ import annotations

from collections import Counter

from engine.season.boot.realm import build_realm
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.harness.populated import run
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.state.carriers import Claim

from .test_in53_vacancy_need import _formed, _know
from .test_works_founding import ABSENT, PRESENT, _world

# The seeds of the gate's reading. The base's admitted `interview`s of a present person other than the actor, read at the fold at B25.02's
# parent (e8a47dc, after B25.04), were 0, 0, 0 (81c73c2, before B25.04: 1, 0, 0), so a "not below the base" assert would read 0 >= 0 and
# observe nothing (CLAUDE.md §0.1 pt 2): the gate is held by the two asserts below, each red on the base.
SEEDS = (0, 1, 2)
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
    _, control = _subjects("known", (ABSENT,))
    assert control == {ABSENT}, "the control forms no interview on a known person: the arm under test cannot show a removal"
    assert _subjects("seen_since_move", (ABSENT,))[1] == set()                 # known, placed nowhere with him: no interview
    assert _subjects("seen_since_move", (OTHER,), seen=(OTHER,))[1] == {OTHER}   # his own sighting places OTHER with him: the one he is offered
    w, every = _subjects("seen_since_move", (OTHER, ABSENT, "S", "Hh"), seen=(OTHER,))   # a rung or a Record he knows of is never an interviewee
    assert every == {OTHER} and PRESENT not in every and every <= set(w.persons)
    assert any(r not in w.persons for q in world_q.questions_for(w, w.persons[PRESENT]) for r in q.referents), "no non-person question: nothing was excluded"


def _interviews_at_fold(monkeypatch, seed):
    """`{(kind, admitted): n}` over the `interview` acts the fold reads in one realm season at `seed`: `kind` is `self`, `non-person`, `present`
    (an other person where the actor is, `place_of`, the `with` stem's own owner) or `absent`, read as the fold reads them. One count per act."""
    seen: dict = {}
    admits = SeasonDriver._admits

    def reading(self, w, a, row):
        out = admits(self, w, a, row)
        if a.verb == "interview" and a.id not in seen:
            s = a.payload.get("subject") if isinstance(a.payload, dict) else None
            kind = ("self" if s == a.actor else "non-person" if s not in w.persons
                    else "present" if world_q.place_of(w, s) == world_q.place_of(w, a.actor) else "absent")
            seen[a.id] = (kind, bool(out[0]))
        return out

    monkeypatch.setattr(SeasonDriver, "_admits", reading)
    w = build_realm(seed)
    run(1, seed, w=w)
    return Counter(seen.values())


def test_s2a_refusals_and_executions(monkeypatch):
    checked = 0
    for seed in SEEDS:
        tally = _interviews_at_fold(monkeypatch, seed)
        assert not [k for k in tally if k[0] in ("self", "non-person")], (seed, tally)   # no non-person and no self-interview is attempted
        assert not [k for k in tally if k[1] and k[0] != "present"], (seed, tally)       # every admitted interview is of a present other person
        checked += 1
    assert checked == len(SEEDS)
