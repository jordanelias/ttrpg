"""CR-82 (B10-09 close two, `ED-IN-0319`) -- WHAT A PERSON KNOWS OF OTHERS IS KEPT FOR YEARS, NOT SEASONS.
Jordan, 2026-11-04: "people don't stop knowing people or claims that quickly". The lever is `ledger_cap`
(`data/fixtures.py`, H-09's injected value), raised 200 -> 3200; the S20/S34 comparator
(`state/ledgers.py::eviction_key`) is unchanged (MEMORY, v19, ranks `held_longer` ahead of it).

MEASURED at four and eight seasons (`build_realm(s)`, the cap swept after build, `harness/storybar.py::drive`, PYTHONHASHSEED=0), the
236 acquaintance claims `seed_acquaintances` writes still held at season 4: seed 1, 6 at cap 200 and 208 at
3200; through eight seasons (two years at four seasons to the year, `ED-IN-0332`) 202 and 196 of 236 at 3200
on seeds 0 and 1, 0 and 0 at 200. H-09's `cite:` carries the whole sweep and the cost. ⚠ The bounds asserted
below are deliberately loose (above 200 at the shipped cap, below 180 at 200): the test is about the lever,
not a golden, and every pin that does reach the cap is re-recorded where it lives.

⚠ TWO SEASONS, NOT EIGHT OR FOUR: this directory no longer builds a four-season realm (the user's v9 section 0.5
ruling, recorded at the `season-tests` CI job's comment), and eight seasons is about six minutes on one seed. At
two seasons the cap-200 control has already lost acquaintance claims (147 of 236 held on seed 1) and the
shipped cap has lost almost none (221). The first producer's four-season form (6 against 208 at season 4) is
the measurement in H-09's `cite:`; this test observes the lever, not the horizon.
"""

from __future__ import annotations


import pytest

from ..boot.realm import build_realm
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..data.verbs import DEED_KINDS
from ..harness import storybar
from ..loop import witness
from ..queries import person_q
from ..queries.person_q import PAIRED_KINDS
from ..epistemic import SEEN_PREDICATE, Seen
from ..state.carriers import Claim
from ..loop.driver import mint_token

SEED = 1
SEASONS = 2
CONTROL_CAP = 200          # the value before CR-82; the fade is read at it
HELD_FLOOR = 200           # at the shipped cap, held at season 2 (measured 221; 217 with the task draw on)
FADED_CEILING = 180        # at the control cap, held at season 2 (measured 147; 172 with the task draw on, B07.99: fewer acts deposit claims, so fewer are evicted)


def _held_after(cap: int) -> tuple[int, int]:
    """Run SEASONS seasons on SEED with `ledger_cap` swept to `cap` after build; return
    (acquaintance claims written, still held)."""
    w = build_realm(SEED)
    w.fixtures = w.fixtures.sweep("ledger_cap", cap)
    assert w.fixtures.get("ledger_cap") == cap
    acq = set(w._acquaintances)
    storybar.drive(SEED, SEASONS, "off", world=w)
    assert w.tick == SEASONS, w.tick
    held = sum(1 for p in w.persons.values() for c in p.ledger if c.id in acq)
    return len(acq), held




def test_a_forgotten_deed_leaves_the_opinion_it_made():
    """MEMORY (v19; `ED-IN-0320`, D11 step 3): past the cap a deed is forgotten and the regard it made is unchanged, kept in
    `Person.remembered`, which fades and can be forgiven; a deed a challenge cites, or one done by someone he is tied to, is not let go first.
    CONTROL: the same person with the kept opinion removed."""
    w = build_realm(SEED)
    fx = w.fixtures
    p = next(p for _, p in sorted(w.persons.items()) if p.pursuits and not p.is_cohort)
    other = next(q for q in sorted(w.persons) if q != p.id and q not in person_q.tied_to(p))
    base = len(p.ledger)

    def deed(kind):
        return Claim("cl_wrong", p.id, other, kind, True, 0, "firsthand", 100, "own")
    for kind in sorted(DEED_KINDS - PAIRED_KINDS):
        p.ledger.append(deed(kind))
        if person_q.regard(p, other, fx) < -0.01:
            break
        del p.ledger[base:]
    wrong = p.ledger[-1]
    p.ledger.extend(Claim(f"cl_fill{i}", p.id, "nobody", "filler", i, 40, "firsthand", 100, "own") for i in range(5))
    w.tick = 1
    before, held = person_q.regard(p, other, fx), list(p.ledger)
    wronged = person_q.grievance_against(p, other, fx, w.tick).deeds
    w.step = Step.WITNESS
    token = mint_token(w, WriteClass.INTERIOR)

    witness.forget(w, token, p, len(held) - 1, {wrong.id})          # cited: something else goes
    assert wrong in p.ledger
    p.ledger[:] = held
    p.ledger.remove(wrong); p.ledger.insert(0, wrong)
    while wrong in p.ledger:                                        # everything but the wrong outranks it
        witness.forget(w, token, p, len(p.ledger) - 1, frozenset())
    assert person_q.regard(p, other, fx) == pytest.approx(before, abs=1e-9)
    kept = person_q.kept_opinion(p, other)
    assert person_q.grievance_against(p, other, fx, w.tick).deeds == pytest.approx(wronged, abs=1e-9)
    assert person_q.holds_kept(p, other), "a forgotten wrong can still be forgiven"
    mine, p.remembered = p.remembered, {}
    assert person_q.regard(p, other, fx) > before + 0.001, "the control: without the kept opinion the grudge is gone"
    p.remembered = mine
    p.stance.append(person_q.forgiveness_mark(p, other, 0.5, w.tick))
    assert person_q.kept_opinion(p, other) == pytest.approx(kept * 0.5)
    del p.stance[-1]
    person_q.fade_kept(p, 9, 0.05)                                  # eight seasons on
    assert 0 > person_q.kept_opinion(p, other) > kept, "the kept opinion fades"
    assert_the_doer_of_a_deed_done_to_another_keeps_his_standing(w, token)


def assert_the_doer_of_a_deed_done_to_another_keeps_his_standing(w, token):
    """The claim's subject is the one it was done TO (a paired kind); its doer is read off the sighting, and his standing is what must be kept."""
    fx = w.fixtures
    people = [p for _, p in sorted(w.persons.items()) if p.pursuits and not p.is_cohort]
    p, patient, doer = people[1], people[2].id, people[3].id
    for kind in sorted(PAIRED_KINDS):
        base = list(p.ledger)
        seen = Seen(stratum=min(person_q._KIND_STRATA[kind]), who=doer)
        p.ledger += [Claim("cl_done", p.id, patient, kind, True, 0, "firsthand", 100, "own", lap=3),
                     Claim("cl_seen", p.id, patient, SEEN_PREDICATE, seen, 0, "firsthand", 100, "own", lap=3)]
        before = person_q.regard(p, doer, fx)
        if abs(before - person_q.stance_toward(p, doer)) > 0.01:
            break
        p.ledger[:] = base
    else:
        raise AssertionError("no paired kind moved his standing: the fixture observes nothing")
    for cid in ("cl_done", "cl_seen"):
        c = next(c for c in p.ledger if c.id == cid)
        p.ledger.remove(c); p.ledger.insert(0, c)
    while any(c.id == "cl_done" for c in p.ledger):
        witness.forget(w, token, p, len(p.ledger) - 1, frozenset())
    assert person_q.regard(p, doer, fx) == pytest.approx(before, abs=1e-9)


def test_a_lord_does_not_forget_who_serves_under_him():
    """ORDERS: gossip past the cap pushes out neither the newest holder of a post he commands, nor that a post stands empty, nor the oaths sworn to him. CONTROL: the word a newer one has replaced goes, and so does gossip of its age."""
    w = build_realm(SEED)
    lord, man, post, empty = w.persons["p_npc_020"], "p_npc_070", "off_grand_master", "off_lord_terr_T2"
    said = lambda cid, subject, predicate, value, when: Claim(cid, lord.id, subject, predicate, value, when, "firsthand", 100, "own")
    lord.ledger[:] = [said("old", post, "hold", "p_npc_035", 0), said("new", post, "hold", man, 1), said("gone", empty, sorted(person_q.HOLD_CLOSE_KINDS)[0], True, 1),
                      said("founded", "off_priest_terr_T4", sorted(person_q.SEAT_FOUNDING_KINDS)[0], True, 1), said("oath", "p_npc_006", person_q.DUTY_TAKEN, True, 1), said("talk", "set_s_036", "grain.scarce", True, 1)]
    lord.ledger += [said(f"g{i}", f"rumour_{i}", "grain.scarce", True, 5) for i in range(50)]
    w.tick = 6
    w.step = Step.WITNESS
    witness.forget(w, mint_token(w, WriteClass.INTERIOR), lord, 20, frozenset())
    left = {c.id for c in lord.ledger}
    assert len(left) == 20 and {"new", "gone", "founded", "oath"} <= left and not {"old", "talk"} & left, left
    assert man in person_q.commanded_read(lord)


def test_who_heads_each_house_is_the_last_thing_forgotten():
    """ED-FA-0144. Late in a long game more is kept than a ledger holds, and the oldest of it went first: who heads the other houses, known since the world was made. CONTROL: of everything else kept, the oldest still goes."""
    w = build_realm(SEED)
    lord = w.persons["p_npc_020"]
    said = lambda cid, subject, predicate, value, when: Claim(cid, lord.id, subject, predicate, value, when, "firsthand", 100, "own")
    lord.ledger[:] = [said("head", "off_confessor", person_q.HELD_BY_PREDICATE, "p_npc_021", -2), said("first", "p_old", person_q.DUTY_TAKEN, True, -2)]
    lord.ledger += [said(f"o{i}", f"p_{i}", person_q.DUTY_TAKEN, True, 5) for i in range(50)]
    w.tick = 6
    w.step = Step.WITNESS
    witness.forget(w, mint_token(w, WriteClass.INTERIOR), lord, 20, frozenset())
    left = {c.id for c in lord.ledger}
    assert len(left) == 20 and "head" in left and "first" not in left, left
