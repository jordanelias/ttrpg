"""v9 IN-57 (RS-22, A-26) -- `world_q.attention_key`: the order a person answers his questions in is
a tiered read of his own state (0 a claim about an ambition's subject, 1 own tenure or seat purview,
2 a deed claim with nonzero valence under his pursuits, by -|valence|, 3 the standing `need`
question, 4 the rest -- and every claim whose `doer` is the asker, the echo of his own act),
`(order[source], q.id)` the final tiebreak.

What each test proves, and the failure it can observe:

  (a) `test_an_ambition_about_x_is_answered_before_a_hash_earlier_claim_about_y` -- the entry's
      first falsifier. A control asserts the OLD key would have answered Y first, so the test is
      not vacuous; reverting the key reddens it.
  (a2) `test_a_person_whose_only_question_is_need_answers_it` and
      `test_a_tier_1_claim_precedes_the_need_question` -- the `need` question is PLAN `W5`'s
      quiet-season fallback: answered when nothing salient landed, after a salient claim when one
      did. The entry's tier 0 (need first) reddens the second.
  (a3) `test_a_claim_recording_his_own_act_ranks_after_a_foreign_occasioned_claim` -- arm C's
      falsifier: a claim whose `doer` is the asker (his only tier-0 candidate) sorts after a
      foreign-occasioned tier-1 claim and the `need` question; a control asserts it is first with
      `doer` cleared. `test_witness_stamps_doer_exactly_on_the_holders_own_acts` is the stamp's
      own falsifier over a live season (disable the stamp and it reddens).
  (a4) `test_a_tier_1_own_act_claim_is_spared_the_screen_and_tier_0_and_2_are_not` -- CR-10 (arm D2,
      A1-05): the screen demotes a tier-0 or tier-2 own-act claim and spares a tier-1 one.
  (b) `test_the_five_tiers_order_against_the_old_key` -- one person holding a question in every
      tier, ids chosen so the old key orders them otherwise; tier 2 by -|valence|.
  (c) `test_the_same_question_keys_differently_for_two_persons_with_different_state` and
      `test_one_person_keys_alike_under_worlds_differing_only_outside_his_own_state` -- the entry's
      second falsifier. A key that reads the log, another person or the store's size reddens (c2).
  (d) `test_reach_composes_on_own_purview` -- the rule lives once: `reach` is `{p.id}` | the ladder
      | `own_purview`, over every realm person.
  (e) `test_seed_0_season_1_each_person_answers_a_tier_0_or_1_question_first_where_he_has_one` --
      the EXIT line under these tiers, over every `questions_for` call DELIBERATE receives in the
      first season of `build_realm(0)`; it asserts it asserted.
"""
from __future__ import annotations

import copy
import dataclasses

import pytest

from ..data.days import LETTERS
from ..data.fixtures import REALM_FIXTURES
from ..data import verbs as V
from ..data.pursuits import to_axes
from ..data.rosters import QUESTION_SOURCES, SITTING_PREDICATES
from ..harness import populated as POP
from ..boot.realm import build_realm
from ..loop import driver as DRV
from ..data.verbs import CONCLUDED_STEM
from ..queries import world_q
from ..queries.person_q import deed_valence
from ..harness import probes as P
from ..state.carriers import (Claim, Event, Person, Proposition, Question, StateChange,
                              Tenure)
from ..state.containment import home_of, parent_of
from ..state.attribution import causing_act
from ..state.ids import ROOT
from ..state.world import World

ORDER = {s: i for i, s in enumerate(QUESTION_SOURCES)}
PURSUITS = {"community": 3}
NEED_TIER = 3


def old_key(q: Question) -> tuple:
    """The key before IN-57 -- the control every ordering test compares against."""
    return (ORDER[q.source], q.id)


def _claim(cid, holder, subject, predicate="exists:Person", value=1):
    return Claim(cid, holder, subject, predicate, value, 0, "firsthand", 100, "own")


def _deed_kinds(pursuits) -> tuple:
    """Two deed kinds with nonzero valence under `pursuits`, the smaller |valence| first, read off
    the shipped alignment table rather than written here."""
    ax = to_axes(pursuits)
    scored = sorted((abs(deed_valence(ax, _claim("c", "p", "p", k, True))), k)
                    for k in sorted(V.DEED_KINDS))
    nonzero = [(v, k) for v, k in scored if v]
    assert len(nonzero) >= 2 and nonzero[0][0] < nonzero[-1][0]
    return nonzero[0][1], nonzero[-1][1]


def _world_with(p: Person, props=()) -> World:
    w = World(0)
    for pr in props:
        w.propositions[pr.id] = pr
    w.persons[p.id] = p
    return w


def _ambitious(pid="p_a") -> tuple:
    """A person committed to an OUGHT about `X`, and his world."""
    p = Person(pid, pid)
    p.tenures.append(Tenure(f"t_{pid}_o", pid, "o_x", "commit", 0))
    return p, _world_with(p, [Proposition("o_x", "OUGHT", "X", "X ought to be so", True, 0)])


def _admits_x(p: Person) -> None:
    """A claim about X reaches `p`'s questions only through `reach`; a `hold` on X puts it there.
    Tier 0 is tested before tier 1, so the claim still reads as the ambition's."""
    p.tenures.append(Tenure(f"t_{p.id}_x", p.id, "X", "hold", 0))


# ---------------------------------------------------------------------------
# (a), (a2), (b) -- the order
# ---------------------------------------------------------------------------

def test_an_ambition_about_x_is_answered_before_a_hash_earlier_claim_about_y():
    p, w = _ambitious()
    _admits_x(p)
    # Y is the person himself (reach's limb 1, no tier) and, second, one of his own tenure's
    # objects (tier 1): the claim about X answers first against either.
    p.tenures.append(Tenure("t_y", p.id, "Y", "hold", 0))
    p.ledger += [_claim("c_000", p.id, "Y"), _claim("c_001", p.id, p.id),
                 _claim("c_zzz", p.id, "X")]
    qs = world_q.questions_for(w, p)
    assert sorted(qs, key=old_key)[0].referents == ("Y",), "control: the old key answered Y first"
    assert qs[0].source == "claim_landed" and qs[0].referents == ("X",), [q.id for q in qs]


def test_a_person_whose_only_question_is_need_answers_it():
    p, w = _ambitious()
    qs = world_q.questions_for(w, p)
    assert [q.id for q in qs] == ["q:need:o_x"]
    # ... and a claim with no tier (about himself, no deed) stays behind it
    p.ledger.append(_claim("c_000", p.id, p.id))
    qs = world_q.questions_for(w, p)
    assert sorted(qs, key=old_key)[0].id == "q:claim:c_000", "control: the old key put it first"
    assert qs[0].id == "q:need:o_x", [q.id for q in qs]


def test_a_tier_1_claim_precedes_the_need_question():
    p, w = _ambitious()
    p.tenures.append(Tenure("t_obj", p.id, "obj_t", "hold", 0))
    p.ledger.append(_claim("c_3", p.id, "obj_t"))
    qs = world_q.questions_for(w, p)
    key = world_q.attention_key(w, p)
    assert [q.id for q in qs] == ["q:claim:c_3", "q:need:o_x"], [q.id for q in qs]
    assert [key(q)[0] for q in qs] == [1, NEED_TIER]


def _echo_world():
    """p_a: an ambition about X (whose claims reach him through a `hold` on X) and a tenure on Y.
    He holds a claim about X recording HIS OWN refused act (`doer` = p_a, as WITNESS stamps it) --
    his only tier-0 candidate -- and a claim about Y recording p_q's act. The own-act claim's id
    sorts first."""
    p, w = _ambitious()
    _admits_x(p)
    p.tenures.append(Tenure("t_y", p.id, "Y", "hold", 0))
    w.persons["p_q"] = Person("p_q", "p_q")
    own = _claim("c_000", p.id, "X", "release.refused", True)
    p.ledger += [dataclasses.replace(own, doer=p.id), _claim("c_zzz", p.id, "Y", "speech.made", True)]
    return p, w


def test_a_claim_recording_his_own_act_ranks_after_a_foreign_occasioned_claim():
    """C's falsifier: the echo of his own act is not news. Without `doer` the own-act claim about
    his ambition's subject is tier 0 and answered first (the control below); with it, the claim
    sorts with the rest, after the foreign-occasioned claim (tier 1) and the `need` question."""
    p, w = _echo_world()
    qs = world_q.questions_for(w, p)
    assert [q.about for q in qs] == ["c_zzz", "o_x", "c_000"], [q.id for q in qs]
    assert [world_q.attention_key(w, p)(q)[0] for q in qs] == [1, NEED_TIER, 4]
    p.ledger[-2] = dataclasses.replace(p.ledger[-2], doer=None)
    assert world_q.questions_for(w, p)[0].about == "c_000", (
        "control: without `doer` the own-act claim about X is tier 0 and first")


def test_another_persons_doer_is_not_the_screen():
    """The key compares `doer` with the ASKER: a claim stamped with someone else's id (which
    WITNESS never writes, asserted below on a live season) does not demote it."""
    p, w = _echo_world()
    p.ledger[-2] = dataclasses.replace(p.ledger[-2], doer="p_q")
    assert world_q.questions_for(w, p)[0].about == "c_000"


def test_a_tier_1_own_act_claim_is_spared_the_screen_and_tier_0_and_2_are_not():
    """CR-10, arm D2 (A1-05): the own-act screen spares tier 1 and demotes the rest. The same claim
    keys one tier lower with `doer` cleared only where the screen applies: tier 0 (about X, the
    ambition's subject) 4 with `doer` and 0 without; tier 2 (a deed claim with valence) 4 and 2;
    tier 1 (about Y, his own tenure's object) 1 either way. Reverting to the every-tier screen
    reddens the tier-1 line (it reads 4)."""
    p, w = _ambitious()
    _admits_x(p)
    p.pursuits = dict(PURSUITS)
    p.tenures.append(Tenure("t_y", p.id, "Y", "hold", 0))
    _, big = _deed_kinds(PURSUITS)
    claims = [_claim("c_x", p.id, "X", "release.refused", True),
              _claim("c_y", p.id, "Y", "release.refused", True),
              _claim("c_d", p.id, "elsewhere", big, True)]
    tiers = {}
    for doer in (p.id, None):
        p.ledger[:] = [dataclasses.replace(c, doer=doer) for c in claims]
        key = world_q.attention_key(w, p)
        tiers[doer] = {c.id: key(Question(f"q:claim:{c.id}", "claim_landed", (c.subject,), c.id))[0]
                       for c in claims}
    assert tiers[p.id] == {"c_x": 4, "c_y": 1, "c_d": 4}, tiers
    assert tiers[None] == {"c_x": 0, "c_y": 1, "c_d": 2}, tiers


def test_the_five_tiers_order_against_the_old_key():
    p, w = _ambitious()
    _admits_x(p)
    p.pursuits = dict(PURSUITS)
    small, big = _deed_kinds(p.pursuits)
    p.tenures.append(Tenure("t_obj", p.id, "obj_t", "hold", 0))
    p.ledger += [
        _claim("c_0", p.id, p.id),                               # tier 4: about me, no deed
        _claim("c_1", p.id, p.id, small, True),                  # tier 2, small |valence|
        _claim("c_2", p.id, p.id, big, True),                    # tier 2, large |valence|
        _claim("c_3", p.id, "obj_t"),                            # tier 1: my own tenure's object
        _claim("c_4", p.id, "X"),                                # tier 0: my ambition's subject
    ]
    qs = world_q.questions_for(w, p)
    ids = [q.id for q in qs]
    assert [q.id for q in sorted(qs, key=old_key)] == [
        "q:claim:c_0", "q:claim:c_1", "q:claim:c_2", "q:claim:c_3", "q:claim:c_4", "q:need:o_x"]
    assert ids == ["q:claim:c_4", "q:claim:c_3", "q:claim:c_2", "q:claim:c_1", "q:need:o_x",
                   "q:claim:c_0"], ids
    key = world_q.attention_key(w, p)
    assert [key(q)[0] for q in qs] == [0, 1, 2, 2, NEED_TIER, 4]


def _scar_flip():
    """Two held pursuits `(a, b)` and two deed kinds whose tier-2 order (by -|valence|, then id)
    differs between `crisis_weights` at shift 0 and at shift 1 when `a` is scarred to threshold --
    read off the shipped tables, the first such quadruple in sorted order. None if the tables hold
    none (the test then fails rather than pass vacuously)."""
    from ..data.rosters import PURSUITS as ALL
    from ..queries.person_q import SCAR_WEIGHT_SHIFT_AT, projected_axes
    kinds = sorted(V.DEED_KINDS)
    for a in sorted(ALL):
        for b in sorted(ALL):
            if a == b:
                continue
            p = Person("p_s", "p_s")
            p.pursuits, p.scar = {a: 1.0, b: 1.0}, {a: SCAR_WEIGHT_SHIFT_AT}

            def size(shift):
                ax = projected_axes(p, shift)
                return {k: abs(deed_valence(ax, _claim("c", "p", "p", k, True))) for k in kinds}
            v0, v1 = size(0.0), size(1.0)
            for i, k1 in enumerate(kinds):
                for k2 in kinds[i + 1:]:
                    # all four nonzero (both claims stay in tier 2) and strictly ordered both ways
                    if 0 < v0[k2] < v0[k1] and 0 < v1[k1] < v1[k2] or 0 < v0[k1] < v0[k2] and 0 < v1[k2] < v1[k1]:
                        return a, b, k1, k2
    return None


def test_the_scar_shift_arm_reorders_tier_2():
    """`attention_key` projects with `Fixtures.scar_weight_shift`, the value `choose` projects with:
    a person scarred to threshold on one held pursuit ranks two deed claims about himself one way at
    shift 0 and the other way at shift 1. MUTATION (run): `attention_key` reading `0` in place of
    `w.fixtures.get("scar_weight_shift")` leaves the two orders equal -> red."""
    from ..queries.person_q import SCAR_WEIGHT_SHIFT_AT
    flip = _scar_flip()
    assert flip is not None, "no pursuit pair and kind pair flip under the shift: the arm is unobservable"
    a, b, k1, k2 = flip
    p = Person("p_a", "p_a")
    p.pursuits, p.scar = {a: 1.0, b: 1.0}, {a: SCAR_WEIGHT_SHIFT_AT}
    p.ledger += [_claim("c_1", p.id, p.id, k1, True), _claim("c_2", p.id, p.id, k2, True)]
    w = _world_with(p)
    orders = {}
    for shift in (0.0, 1.0):
        w.fixtures = w.fixtures.sweep("scar_weight_shift", shift)
        key = world_q.attention_key(w, p)
        qs = [q for q in world_q.questions_for(w, p) if q.about in ("c_1", "c_2")]
        assert len(qs) == 2 and all(key(q)[0] == 2 for q in qs), [(q.id, key(q)) for q in qs]
        orders[shift] = [q.about for q in qs]
    assert orders[0.0] != orders[1.0], (flip, orders)


def test_a_seat_purview_is_tier_1_and_the_ladder_above_home_is_not():
    """Limb 4 (the seat's rung and below) is tier 1; limb 3 (the ladder) is in `reach` but is no
    tier (`own_purview` is limbs 2 and 4 only)."""
    w = build_realm(0)
    seated = [(p, t) for p in w.persons.values() for t in p.tenures
              if t.kind == "hold" and t.live and t.object in w.offices
              and w.offices[t.object].rung is not None]
    assert seated
    p, t = seated[0]
    rung = w.offices[t.object].rung
    key = world_q.attention_key(w, p)
    assert key(Question("q:claim:z", "claim_landed", (rung,), "z"))[0] == 1
    mine = world_q.own_purview(w, p)
    ladder, cur = [], home_of(w).get(p.id)
    while cur is not None and cur not in ladder:
        ladder.append(cur); cur = parent_of(w, cur)
    outside = [r for r in ladder if r not in mine]
    assert outside, "control: a rung on the ladder lies outside his purview"
    assert key(Question("q:claim:z", "claim_landed", (outside[-1],), "z"))[0] == 4


# ---------------------------------------------------------------------------
# (c) -- the key reads only the person's own state
# ---------------------------------------------------------------------------

PROBES = (
    Question("q:claim:c9", "claim_landed", ("X",), "c9"),
    Question("q:claim:c8", "claim_landed", ("obj_t",), "c8"),
    Question("q:claim:c7", "claim_landed", ("p_a",), "c7"),
    Question("q:claim:c6", "claim_landed", ("elsewhere",), "c6"),
    Question("q:need:o_x", "need", ("X",), "o_x"),
    Question("q:claim:c5", "claim_landed", ("X",), "c5"),   # his own act's echo: tier 4, not 0
)


def test_the_same_question_keys_differently_for_two_persons_with_different_state():
    a, w = _ambitious("p_a")
    b = Person("p_b", "p_b")
    w.persons[b.id] = b
    q = PROBES[0]                                                # a claim about X
    assert world_q.attention_key(w, a)(q) != world_q.attention_key(w, b)(q)
    assert world_q.attention_key(w, a)(q)[0] == 0 and world_q.attention_key(w, b)(q)[0] == 4
    b.tenures.append(Tenure("t_bx", b.id, "X", "hold", 0))      # B's own tenure on X: tier 1
    assert world_q.attention_key(w, b)(q)[0] == 1
    # tier 2 is read through the person's own pursuits: the same deed claim, two holders
    small, big = _deed_kinds(PURSUITS)
    c = _claim("c_d", "p_a", "elsewhere", big, True)
    a.pursuits = dict(PURSUITS)
    a.ledger.append(c); b.ledger.append(c)
    qd = Question("q:claim:c_d", "claim_landed", ("elsewhere",), "c_d")
    assert world_q.attention_key(w, a)(qd)[0] == 2 and world_q.attention_key(w, b)(qd)[0] == 4


def _other_state(w: World) -> World:
    """`w` changed ONLY outside p_a's own state: another person with an ambition about every probe
    referent, a seat and a ledger; an unrelated OUGHT; an Event in the log."""
    w2 = copy.deepcopy(w)
    w2.propositions["o_y"] = Proposition("o_y", "OUGHT", "elsewhere", "another ought", True, 0)
    q = Person("p_q", "p_q", pursuits={"family": 5})
    q.tenures += [Tenure("t_q1", "p_q", "o_y", "commit", 0),
                  Tenure("t_q2", "p_q", "obj_t", "hold", 0)]
    q.ledger += [_claim("c_q", "p_q", "X"), _claim("c9", "p_q", "X", "bond.formed", True)]
    w2.persons[q.id] = q
    w2.log.append(Event(id="e_other", kind="body.changed",
                        changes=[P.apparatus_receipt(w2, "p_q", "set", "MATTER", "f")],
                        causes=[ROOT], emitted_at=0))
    return w2


def test_one_person_keys_alike_under_worlds_differing_only_outside_his_own_state():
    p, w = _ambitious()
    p.pursuits = dict(PURSUITS)
    p.tenures.append(Tenure("t_obj", p.id, "obj_t", "hold", 0))
    p.ledger.append(_claim("c7", p.id, p.id, _deed_kinds(PURSUITS)[1], True))
    p.ledger.append(dataclasses.replace(_claim("c5", p.id, "X", "release.refused", True), doer=p.id))
    w2 = _other_state(w)
    p2 = w2.persons[p.id]
    assert len(w2.log) > len(w.log) and len(w2.persons) > len(w.persons)   # the worlds differ
    k1, k2 = world_q.attention_key(w, p), world_q.attention_key(w2, p2)
    tiers = {k1(q)[0] for q in PROBES}
    assert tiers == {0, 1, 2, NEED_TIER, 4}, tiers                # every tier is probed
    for q in PROBES:
        assert k1(q) == k2(q), q.id


# ---------------------------------------------------------------------------
# (d) -- one rule
# ---------------------------------------------------------------------------

def test_reach_composes_on_own_purview():
    w = build_realm(0)
    checked = 0
    for p in w.persons.values():
        ladder, cur = set(), home_of(w).get(p.id)
        while cur is not None and cur not in ladder:
            ladder.add(cur); cur = parent_of(w, cur)
        assert world_q.reach(w, p) == {p.id} | ladder | world_q.own_purview(w, p), p.id
        checked += 1
    assert checked >= 50


# ---------------------------------------------------------------------------
# (e) -- the EXIT line: seed 0, season 1
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def season_1():
    """Every `questions_for` call DELIBERATE receives in `build_realm(0)`'s first season, with the
    tier of each question taken at the call (the key reads the state then)."""
    w = build_realm(0)
    real, seen = DRV.questions_for, []

    def spy(w_, p, since=None, flows=None):
        out = real(w_, p, since, flows)
        key = world_q.attention_key(w_, p)
        seen.append((p.id, [key(q)[0] for q in out], [q.id for q in out],
                     [q.id for q in sorted(out, key=old_key)], [q.mandatory for q in out]))
        return out

    DRV.questions_for = spy
    try:
        POP.run(1, 0, w=w)
    finally:
        DRV.questions_for = real
    return seen, w


def _doer_stamps(w):
    """`(stamped, unstamped, sitting)`: the held claims of `w` by whether `Claim.doer` is set, each asserted against the log as it is counted."""
    dep, ev = {}, {}
    for e in w.log:
        ev[e.id] = e
        if e.kind == "claim.deposited":
            for c in e.changes:
                dep[c.subject] = [x for x in (e.causes or []) if x != ROOT]
    stamped = unstamped = sitting = 0
    sat = set(SITTING_PREDICATES.values())
    for p in w.persons.values():
        for c in p.ledger:
            if c.id not in dep:
                continue
            if c.predicate in sat and not c.chain:         # what he saw there himself; told of a sitting by another he may well be its subject, and is asked as any told claim is
                # B24p.99: a SITTING claim (B24p.22) is what a man saw ANOTHER do in a room (`_sitting_claims`: "a man holds no claim of
                # himself"), so it records no act of its holder's whatever caused the Event, even a sitting his own act opened: `doer` None.
                assert c.doer is None and c.subject != p.id, (p.id, c)
                sitting += 1
                continue
            # A CONCLUSION IS NOT ITS MAKER'S DEED: `loop/witness.py` (B11.73) deposits what a `reconstruct` reached with `doer=None` -- it records whom he concluded did it.
            if c.predicate.startswith(CONCLUDED_STEM + ":"):
                assert c.doer is None, (p.id, c)
                unstamped += 1
                continue
            # v17 M.C: A FOUND DEED IS NOT THE FINDER'S. What an inquiry turns up is deposited `inferred`, caused by the finding and by the deed found, and records the deed
            # (`_found_claims`, `doer=None`); no realm season reached a find before the season had its days.
            records = [ev[x] for x in dep[c.id] if x in ev]
            if c.source == "inferred" and len(records) > 1:
                records = [e for e in records if e.kind != "finding.made"]
            own = any((a := causing_act(w, e)) is not None and a.actor == p.id for e in records)
            # NEWS (v19): what became of a letter of his own reaches its writer by word (`told_by`, no chain) and records his deed still
            by_word = any((a := causing_act(w, e)) is not None and a.actor == p.id and a.form in LETTERS for e in records)
            assert c.doer in (None, p.id), (p.id, c)
            assert (c.doer == p.id) == own, (p.id, c.id, c.predicate, c.doer, own)
            if c.doer is not None:
                assert (c.source != "told_by" or by_word) and not c.chain, c
            stamped += c.doer is not None
            unstamped += c.doer is None
    return stamped, unstamped, sitting


def test_witness_stamps_doer_exactly_on_the_holders_own_acts(season_1):
    """`Claim.doer` is set on a held claim IF AND ONLY IF the Event it records was caused by the
    holder's own act -- read here the long way, through the log (`claim.deposited` -> the recorded
    Event -> `causing_act`), which the key may not do and a test may. Never on a told copy, never
    anyone's id but the holder's; asserts it asserted (stamped and unstamped both populated).
    READ IN TWO WORLDS, seeds 0 and 2, since WAR/1 (v18): a season whose lesser lords declare no war holds fewer deeds (seed 0: 1,015 stamped before, 831
    after), so one world no longer fills the floor. Every claim of both is asked. ⚠ NOT SEED 1, where the property has one exception, on `main` before
    WAR/1 as after it: a `seen` claim INFERRED from two Events, the holder's own `finding.made` and another's `cover.assumed`, is left unstamped."""
    second = build_realm(2, fixtures=REALM_FIXTURES.sweep("season_laps", 2))          # two stretches: the second world only has to hold both kinds of claim
    POP.run(1, 2, w=second)
    counts = [_doer_stamps(w) for w in (season_1[1], second)]
    stamped, unstamped, sitting = map(sum, zip(*counts))
    assert all(own and other for own, other, _ in counts), counts
    # MEASURED at IN-57, `build_realm(0)`, one season: 1,652 of 5,238 held claims stamped.
    assert stamped >= 1000 and unstamped >= 1000, (stamped, unstamped)
    assert sitting >= 1, "no sitting claim was held: the sitting rule above did not run"


def test_seed_0_season_1_each_person_answers_a_tier_0_or_1_question_first_where_he_has_one(
        season_1):
    checked = moved = overtaken = 0
    for pid, tiers, ids, old_ids, mandatory in season_1[0]:
        # B10.71 (A-47): a MANDATORY question sorts ahead of every other and the tiers order within each side. Some goals
        # open mandatory on the shipped realm since the provisional content pass (PR #737, H-1688).
        assert mandatory == sorted(mandatory, reverse=True), (pid, list(zip(ids, mandatory)))
        for side in (True, False):
            # WANTS: a person's own want opens their season ahead of the tiers, so its question is left out of the tier order (`test_wants.py` reads that rank).
            group = [t for t, m, i in zip(tiers, mandatory, ids) if m is side and not i.startswith("q:need:prop_")]
            assert group == sorted(group), (pid, side, list(zip(ids, tiers, mandatory)))      # the tiers order within each side
        rest = [t for t, m, i in zip(tiers, mandatory, ids) if not m and not i.startswith("q:need:prop_")]
        if not any(t <= 1 for t in rest):
            continue
        checked += 1
        assert rest[0] <= 1, (pid, list(zip(ids, tiers, mandatory)))
        if mandatory[0]:
            overtaken += 1
        else:
            moved += ids[0] != old_ids[0]
    # MEASURED at IN-57 (with the own-act screen): 390 calls, 133 holding a tier-0/1 question, 80 of
    # those first questions moved against the old key; first-question tiers {0: 28, 1: 105, 2: 1,
    # 3 (need): 108, 4: 105}. Without the screen 299 calls held one: most were his own act's echo.
    # RE-RECORDED at CR-10 (arm D2: tier 1 spared), `build_realm(0)`, one season: 404 calls, 298
    # holding a tier-0/1 question, 120 of those first questions moved; first-question tiers
    # {0: 67, 1: 231, 2: 4, 3: 55, 4: 10}. The every-tier screen on the same tree (CR-10's control):
    # 402 calls, 161, 115, {0: 66, 1: 95, 2: 13, 3: 95, 4: 96}.
    assert checked >= 100, checked
    assert moved >= 1, "control: the tiered key changed no person's first question"
    assert overtaken >= 1, "control: no mandatory question went ahead of a tier-0/1 one, so the mandatory side above did not run"


# ---------------------------------------------------------------------------
# (f) -- CR-101 (v12 B11F2.08): flow salience in the key, `Fixtures flow_salience_gain`, shipped 0
# ---------------------------------------------------------------------------
#
#  1. A question whose referent is at stake for `p` -- in the within-stamp (`flow_stakes_within`, a person who has heard of nothing) or in his own ledger's
#     stamp (`flow_stakes`) -- sorts earlier at gain > 0 than at 0, INSIDE its tier (tier 2 here); a second world whose only stake question is a tier-4
#     own-act echo is byte-identical at any gain.
#  2. A person with no stake in either stamp is byte-identical at any gain.
#  3. The bump never crosses a tier: a stake on tiers 0, 2 and 3 questions at a gain of 1000 leaves every tier slot and the position of a tier-1 question as at 0.
# Each loop asserts that it asserted (`CLAUDE.md` §0.1 pt 2). `revert_cr101` is the revert: the gain at the 0 it ships at.

GAIN = "flow_salience_gain"
BIG = 1000.0          # a gain no |valence| or cosine reaches: a bump that could cross a tier would cross it here


def revert_cr101(monkeypatch, w):
    """THE REVERT: the gain at the 0 it ships at (`H-1594`'s control)."""
    monkeypatch.setitem(w.fixtures._v, GAIN, 0)


def _gain(monkeypatch, w, g):
    monkeypatch.setitem(w.fixtures._v, GAIN, g)


def _field():
    """`test_strife_flows._rising()`: an open strand at settlement `S` naming `S` and `p_high`; `p_other` lives at its hearth and holds nothing of it."""
    from .test_strife_flows import _rising
    w = _rising()
    return w, world_q.flows_in(w)


def _deeds(p, *rows):
    """Deed claims in `p`'s ledger, `(id, subject, kind)` each, not his own act."""
    p.pursuits = dict(PURSUITS)
    for cid, subject, kind in rows:
        p.ledger.append(_claim(cid, p.id, subject, kind, True))


def _qs(w, p, flows=None):
    return world_q.questions_for(w, p, flows=flows)




def test_cr101_arm_1_a_within_stake_sorts_earlier_at_gain_above_zero_and_only_inside_its_tier(monkeypatch):
    w, flows = _field()
    p = w.persons["p_other"]
    small, big = _deed_kinds(PURSUITS)
    _deeds(p, ("c_stake", "p_high", small), ("c_big", "p_mid", big))
    assert world_q.flow_stakes_within(w, p, flows) == ("S", "p_high") and world_q.flow_stakes(w, p) == ()   # the unaware: his own ledger holds none of it
    seen = {}
    for g in (0, 10):
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        qs = [q for q in _qs(w, p, flows) if q.about in ("c_stake", "c_big")]
        assert [key(q)[0] for q in qs] == [2, 2] and len(qs) == 2
        seen[g] = ([q.about for q in qs], {q.about: key(q) for q in qs})
    assert seen[0][0] == ["c_big", "c_stake"], seen
    assert seen[10][0] == ["c_stake", "c_big"], seen
    assert seen[0][1]["c_big"] == seen[10][1]["c_big"]                        # the non-stake question's key is not touched
    assert seen[10][1]["c_stake"][1] < seen[0][1]["c_stake"][1]               # the stake's salience slot is
    # inside its tier: the whole slate keeps its tier sequence, ascending, at both gains
    for g in (0, 10):
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        tiers = [key(q)[0] for q in _qs(w, p, flows)]
        assert tiers == sorted(tiers) and len(tiers) >= 2
    revert_cr101(monkeypatch, w)


def test_cr101_arm_1_the_own_ledger_stamp_bumps_alike(monkeypatch):
    w, _ = _field()
    p = w.persons["p_low"]                                                   # witnessed the rising: `flow_stakes` holds it, no `flows` passed
    small, big = _deed_kinds(PURSUITS)
    _deeds(p, ("c_stake", "p_high", small), ("c_big", "p_other", big))          # (`p_mid` is tied to him: his own purview, tier 1)
    assert "p_high" in world_q.flow_stakes(w, p) and "p_other" not in world_q.flow_stakes(w, p)
    order = {}
    for g in (0, 10):
        _gain(monkeypatch, w, g)
        order[g] = [q.about for q in _qs(w, p) if q.about in ("c_stake", "c_big")]
    assert order == {0: ["c_big", "c_stake"], 10: ["c_stake", "c_big"]}, order
    revert_cr101(monkeypatch, w)


def test_cr101_arm_1_a_tier_4_own_act_echo_on_a_stake_is_byte_identical_at_any_gain(monkeypatch):
    w, flows = _field()
    p = w.persons["p_other"]
    p.ledger += [dataclasses.replace(_claim("c_zz", p.id, "p_high", "release.refused", True), doer=p.id),     # his own act's echo, on a stake; the later id
                 _claim("c_aa", p.id, "p_mid", "speech.made", True)]                                          # a plain claim, tier 4 too, the earlier id
    assert "p_high" in world_q.flow_stakes_within(w, p, flows)
    out = {}
    for g in (0, 10, BIG):
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        qs = [q for q in _qs(w, p, flows) if q.about in ("c_zz", "c_aa")]
        assert len(qs) == 2 and {key(q)[0] for q in qs} == {4}
        out[g] = (_qs(w, p, flows), [(q.about, key(q)) for q in qs])
    assert [a for a, _ in out[0][1]] == ["c_aa", "c_zz"]                       # control: the echo sorts after the plain claim by id
    assert out[0] == out[10] == out[BIG]
    revert_cr101(monkeypatch, w)


def test_cr101_arm_2_a_person_with_no_stake_in_either_stamp_is_byte_identical_at_any_gain(monkeypatch):
    w, flows = _field()
    small, big = _deed_kinds(PURSUITS)
    checked = 0
    for pid in ("p_far", "p_king"):
        p = w.persons[pid]
        _deeds(p, ("c_a", pid, small), ("c_b", pid, big), ("c_c", pid, "release.refused"))
        assert world_q.flow_stakes_within(w, p, flows) == () and world_q.flow_stakes(w, p) == (), pid
        out = {}
        for g in (0, 10, BIG):
            _gain(monkeypatch, w, g)
            out[g] = _qs(w, p, flows)
        assert len(out[0]) >= 3 and out[0] == out[10] == out[BIG], pid
        checked += 1
    assert checked == 2
    revert_cr101(monkeypatch, w)


def test_cr101_arm_3_the_bump_never_crosses_a_tier_and_a_tier_1_question_is_never_displaced(monkeypatch):
    w, flows = _field()
    p = w.persons["p_other"]
    w.propositions["o_s"] = Proposition("o_s", "OUGHT", "S", "S ought to be so", True, 0)
    p.tenures += [Tenure("t_cr101_o", p.id, "o_s", "commit", 0), Tenure("t_cr101_obj", p.id, "obj_t", "hold", 0)]
    small, big = _deed_kinds(PURSUITS)
    _deeds(p, ("c_s", "S", small),            # tier 0: his ambition's subject, and a stake
             ("c_obj", "obj_t", small),       # tier 1: his own tenure's object
             ("c_hi", "p_high", small),       # tier 2, a stake
             ("c_mid", "p_mid", big))         # tier 2, not a stake, the larger valence
    assert {"S", "p_high"} <= set(world_q.flow_stakes_within(w, p, flows))
    seen = {}
    for g in (0, BIG):
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        qs = [q for q in _qs(w, p, flows) if q.about in ("c_s", "c_obj", "c_hi", "c_mid") or q.source == "need"]
        seen[g] = ([(q.about, key(q)[0]) for q in qs])
    assert [t for _, t in seen[0]] == [0, 1, 2, 2, 3], seen[0]                 # control: every tier is probed
    assert [t for _, t in seen[BIG]] == [t for _, t in seen[0]], seen          # no tier slot moved at the huge gain
    assert [a for a, _ in seen[BIG]][:2] == ["c_s", "c_obj"] == [a for a, _ in seen[0]][:2]    # the tier-1 question keeps its place behind tier 0 and ahead of the rest
    assert [a for a, _ in seen[BIG]][2:4] == ["c_hi", "c_mid"] and [a for a, _ in seen[0]][2:4] == ["c_mid", "c_hi"]   # inside tier 2 only the stake moved
    revert_cr101(monkeypatch, w)


def _two_ambitions(w, p):
    """`p` committed to two OUGHTs of equal salience (neither is a goal or a faction's creed: 0.0), the one about the strand's stake `S`, the other about `p_mid`, who is none; the stake's
    ids sort AFTER the other's at every slot but the bump, so only the gain can bring it first."""
    for oid, subject in (("o_aa_plain", "p_mid"), ("o_zz_stake", "S")):
        w.propositions[oid] = Proposition(oid, "OUGHT", subject, f"{subject} ought to be so", True, 0)
        p.tenures.append(Tenure(f"t_cr101_{oid}", p.id, oid, "commit", 0))


def _slate_order(monkeypatch, w, p, flows, about, gains=(0, 10)):
    """`{gain: [(about, tier), ...]}` of the questions of `about`, in the order `attention_key` sorts them (the sort `questions_for` ships)."""
    out = {}
    for g in gains:
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        out[g] = [(q.about, key(q)[0]) for q in sorted(_qs(w, p, flows), key=key) if q.about in about]
    return out


def test_cr101_arm_1_a_tier_0_stake_question_sorts_earlier_at_gain_above_zero_and_only_inside_its_tier(monkeypatch):
    """Tier 0 (an ambition's referent): the bump is subtracted from its second slot, where two ambitions of equal salience otherwise tie to the id."""
    w, flows = _field()
    p = w.persons["p_other"]
    small, _big = _deed_kinds(PURSUITS)
    _two_ambitions(w, p)
    _deeds(p, ("c_aa_plain", "p_mid", small), ("c_zz_stake", "S", small))
    assert {"S", "p_high"} == set(world_q.flow_stakes_within(w, p, flows)) and "p_mid" not in world_q.flow_stakes_within(w, p, flows)
    got = _slate_order(monkeypatch, w, p, flows, ("c_aa_plain", "c_zz_stake"))
    assert got[0] == [("c_aa_plain", 0), ("c_zz_stake", 0)], got                # both tier 0, the tie to the id at gain 0
    assert got[10] == [("c_zz_stake", 0), ("c_aa_plain", 0)], got               # the stake first at gain > 0, still tier 0
    huge = _slate_order(monkeypatch, w, p, flows, ("c_aa_plain", "c_zz_stake"), gains=(BIG,))[BIG]
    assert [t for _, t in huge] == [0, 0]                                       # no gain lifts it out of tier 0
    revert_cr101(monkeypatch, w)


def test_cr101_arm_1_a_tier_3_need_question_whose_referent_is_a_stake_sorts_earlier_at_gain_above_zero(monkeypatch):
    """Tier 3 (the standing `need` question): two ambitions of equal salience raise two `need` questions, the stake's after the other's by id until the gain brings it first."""
    w, flows = _field()
    p = w.persons["p_other"]
    _two_ambitions(w, p)
    assert {"S", "p_high"} == set(world_q.flow_stakes_within(w, p, flows))
    needs = ("q:need:o_aa_plain", "q:need:o_zz_stake")
    out = {}
    for g in (0, 10, BIG):
        _gain(monkeypatch, w, g)
        key = world_q.attention_key(w, p, stakes=world_q.flow_stakes_within(w, p, flows))
        qs = [q for q in world_q.questions_for(w, p, flows=flows) if q.id in needs]
        assert len(qs) == 2 and {key(q)[0] for q in qs} == {NEED_TIER}
        out[g] = [q.id for q in sorted(qs, key=key)]
    assert out[0] == list(needs), out                                           # control: gain 0 sorts by id
    assert out[10] == out[BIG] == list(reversed(needs)), out                    # the stake's `need` first at any gain > 0, inside its tier
    revert_cr101(monkeypatch, w)
