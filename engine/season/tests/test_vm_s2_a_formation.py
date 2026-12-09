"""v12 B25.02 (`14_VERBS_SOCIAL2_A_formation_on_what_is_known` edit 5; A-63, an `interview` is a visit): `interview` IS OF A PERSON WHO IS PRESENT.

Lane: the season loop's formation (`decision/options.py::opening_set`) and its fold (`loop/resolve.py::_admits`), suite `fi` (game-state: it
observes which Candidates a person forms and whom the season's admitted interviews were of).

  * `test_interview_forms_only_on_a_present_person`: a person who knows a present person, an absent person, a rung and a Record is offered
    `interview` on the present one alone under `telling_hearers: seen_since_move`, and never on himself; the control arm `known` forms it on the
    absent one too (formation drops nobody there; the fold's world-only `with` refuses him);
  * `test_speak_and_open_case_partition_the_docket` (B25.03, edits 1 and 3): of two persons a seat-holder knows, the docketed party P is a `Matter` of the docket
    question and `speak` forms on P and not on the undocketed Q, while `open_case` forms on Q and not on P (S2A's Falsifier: red on the parent, where
    `speak` formed on every plain referent and `open_case` on the docketed party the fold then refused). Each question is read as the one delivered
    first, which is where `questions_for` stamps a question's own referents;
  * `test_a_summoned_bench_answers_the_sitting_first` (B25.26): a person a fired sitting names on its bench (`sittings_before`) answers its question first,
    ahead of the tier-1 claims that sorted before it at B25.03 (red there); the control, a witness of the docketing and of the firing who sits on no
    bench, is not pulled to the docket question;
  * `test_s2a_refusals_and_executions`: the gate's reading (S2A "Gate", as amended at B25.02: the source's base counted the interviews of absent
    persons and of oneself that this item removes) at seeds 0-2, one season, read at the fold: no `interview` is attempted on a non-person or on
    the actor himself, every admitted one is of a present other person, and the base's own count of those was 0, 0, 0 at the item's parent, so no floor is asserted. B25.03
    extends it (no `speak` on an undocketed subject, read at the fold), and B25.15 will.
The realm hash is a commit-body reading, never an assertion here.
"""
from __future__ import annotations

import dataclasses
from collections import Counter

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import WriteClass
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.harness.populated import run
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.state.carriers import Claim

from .test_in53_vacancy_need import _formed, _know
from .test_cp_t05_02_self_plea import _docketed_party
from .test_sc01_fired_slot import _sitting
from .test_u7_remit import DUKE, OUTSIDER, _fold, _open, _world as _remit_world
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


def test_speak_and_open_case_partition_the_docket():
    w, _ = _docketed_party()                                   # the Duke (`p_high`, holds `off_duke`) opened a case on P; P holds the docketing claim
    duke, P, Q = "p_high", "p_mid", OTHER
    _know(w, duke, P, Q)

    def formed(q):
        """What the Duke forms when `q` is the question delivered first: its own referents of a declared class stamped as that class (`questions_for`'s term)."""
        q = dataclasses.replace(q, classes=tuple(dict.fromkeys(q.classes + tuple((r, w.class_of(r)) for r in world_q.own_referents_of_class(w, q)))))
        out: dict = {}
        for c in _formed(w, duke, q):
            out.setdefault(c.verb, set()).add(c.subject)
        return out

    qs = world_q.questions_for(w, w.persons[duke])
    docket = next(q for q in qs if q.id.startswith("q:docket:"))
    assert docket.classes == ((P, "Matter"),) and docket.referents == (), docket
    on_docket = formed(docket)
    on_q = formed(next(q for q in qs if q.referents == (Q,)))
    assert on_docket.get("speak") == {P} and Q not in on_docket.get("open_case", set()) and P not in on_docket.get("open_case", set()), on_docket
    assert on_q.get("open_case") == {Q} and "speak" not in on_q, on_q


def _summoned_world():
    """`test_sc01_fired_slot`'s sitting (`tiny_world`: the Duke convenes at `S`, it fires, he hears it) with the Duke's `open_case` on P filling its slot,
    witnessed, so the Duke holds the firing's claim, sits on the bench (`judging_set`) and saw the docketing; and the King, outside the duchy and on
    no bench, handed the Duke's claims of the docketing and of the firing (a witness of both, off the bench)."""
    w, d = _remit_world()
    did = _sitting(w, d)
    out = _fold(w, d, _open("oc"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    duke, king = w.persons[DUKE], w.persons[OUTSIDER]
    king.ledger.extend(dataclasses.replace(c, holder=OUTSIDER) for c in duke.ledger
                       if c.predicate in world_q.DOCKETING_KINDS or c.predicate == "date.fired")
    return w, did, duke, king


def test_a_summoned_bench_answers_the_sitting_first():
    """B25.26: a person a fired sitting names on its bench answers its question first -- here over tier-1 claims about his own duchy that sort
    ahead of it at B25.03 (red there: the Duke's first question was a `q:claim`); the docket question he also holds keeps its tier, below it. The
    CONTROL: the King holds the same docketing and firing claims and sits on no bench; his first question is not the docket question, and none of
    his heads tier 0 (a summons keyed on the question's `Matter` class instead of the bench would put his docket question first: the falsifier)."""
    w, did, duke, king = _summoned_world()
    party = world_q.sittings_before(w, duke)[0][2]
    qs = world_q.questions_for(w, duke)
    assert qs[0].id == f"q:sitting:{did}:{'|'.join(party)}", [q.id for q in qs[:3]]
    assert any(q.id.startswith("q:docket:") for q in qs[1:]), "the bench member holds no docket question: the order below the summons is unobserved"
    assert world_q.sittings_before(w, king) == [] and world_q._docketed_in_ledger(w, king), "the control saw no docketing, or sits on the bench"
    kq = world_q.questions_for(w, king)
    docket = [q for q in kq if q.id.startswith("q:docket:")]
    assert docket and kq[0] is not docket[0] and len(kq) > 1, [q.id for q in kq]
    assert world_q.attention_key(w, king)(kq[0])[0] != 0, kq[0]


def _interviews_at_fold(monkeypatch, seed):
    """`({(kind, admitted): n}, {(verb, docketed): n})` over one realm season at `seed`, read as the fold reads each act. The first: the `interview`
    acts, `kind` `self`, `non-person`, `present` (an other person where the actor is, `place_of`, the `with` stem's own owner) or `absent`. The second
    (B25.03): the `speak` and `open_case` acts, `docketed` whether the subject is on the docket when the fold reads it (`world_q.docketed`, the one
    owner): an undocketed `speak` is the `exists:DocketItem=0` refusal, a docketed `open_case` the `write` clause's (`_eff_open_case`'s `docketed`
    decline). One count per act."""
    seen: dict = {}
    docket: dict = {}
    admits = SeasonDriver._admits

    def reading(self, w, a, row):
        out = admits(self, w, a, row)
        s = a.payload.get("subject") if isinstance(a.payload, dict) else None
        if a.verb == "interview" and a.id not in seen:
            kind = ("self" if s == a.actor else "non-person" if s not in w.persons
                    else "present" if world_q.place_of(w, s) == world_q.place_of(w, a.actor) else "absent")
            seen[a.id] = (kind, bool(out[0]))
        if a.verb in ("speak", "open_case") and a.id not in docket:
            docket[a.id] = (a.verb, bool(s) and bool(world_q.docketed(w, s)))
        return out

    monkeypatch.setattr(SeasonDriver, "_admits", reading)
    w = build_realm(seed)
    run(1, seed, w=w)
    return Counter(seen.values()), Counter(docket.values())


def test_s2a_refusals_and_executions(monkeypatch):
    # B25.03: the base (6ef9d90) attempted `speak` on an undocketed subject 10, 5, 5 times at seeds 0-2 (`aperture 1 s`: `exists:DocketItem=0`), so the
    # first docket assert is red there; `open_case` on a docketed subject read 0, 0, 0 at the base (the audit's 3 of 11 no longer occurs at one season).
    # Executions of `speak` and `open_case` were 0, 0, 0 at the base, so no floor is asserted (a `0 >= 0` observes nothing, CLAUDE.md §0.1 pt 2).
    checked = 0
    for seed in SEEDS:
        tally, docket = _interviews_at_fold(monkeypatch, seed)
        assert not [k for k in tally if k[0] in ("self", "non-person")], (seed, tally)   # no non-person and no self-interview is attempted
        assert not [k for k in tally if k[1] and k[0] != "present"], (seed, tally)       # every admitted interview is of a present other person
        assert not docket[("speak", False)], (seed, docket)                              # no `speak` on a matter not on the docket
        # No assert on `open_case` attempts at a docketed subject: formation reads what a man believes and the fold reads the docket (as `with`: "a man who is
        # wrong is still refused there"), so a man who never saw the docketing may attempt it and is refused at the `write` clause, by design. At B25.03's parent that
        # read 0, 0, 0 only because no realm docket existed at one season; with B24a's docket in the realm it reads 0, 1, 0 (seed 1). The half of S2A's partition that
        # is observable is the one above (`speak`) and the hand-built `test_speak_and_open_case_partition_the_docket` (a seat-holder who knows both).
        checked += 1
    assert checked == len(SEEDS)
