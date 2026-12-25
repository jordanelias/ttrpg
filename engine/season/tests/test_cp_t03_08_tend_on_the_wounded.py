"""v11 CP-T03-08 -- `tend` FORMS ON THE WOUNDED.

(i) `queries/world_q.py::wounded_with`, one more term appended to `questions_for`'s `added` splice (REM-21's shared
stamp registry; no second one): the asker himself when his OWN body is below his OWN `body_ceiling` (CP-T03-07), then
each other living person `with` him whom HIS LEDGER'S newest `(person, "body", v)` claim (CP-T03-02's Observation, or a
told copy) puts below `condition_scale`. Stamped as `Person` (`World.class_of`) here; B12c.06 stamps it `Wounded` (the classed tuple of `questions_for`). (ii) `tend` declares
`referent_class: Wounded` (`verb_table.yaml`; `Person` here), so it forms only on a `Wounded`-classed referent.
[ASSUMPTION; medium; Jordan to correct; revert: the row's column and the term -- `revert_cp_t03_08`]

  FALSIFIER (hand-built): the home's case 5 -- a DETAINED man below his ceiling is stamped for himself, `tend` forms on
  him, and the real fold raises him toward `max(body, body_ceiling)` (`_eff_tend`: `tend_share` of the headroom, B37p.04; 1.0, the whole of it, is the control the
  hand-built case here sweeps to).
  THE LAWFUL-INPUT RULE: the stamper reads no other person's TRUE body. `_lawful_input_violations` checks it by
  moving true bodies and beliefs independently; MUTATION (executed below): a stamper that reads true bodies turns it
  red -- an unwitnessed wound is stamped for a stranger.
  CONTROL: `revert_cp_t03_08` (the column emptied, the term returning `()`), which other files' reverts call; the
  realm hashes are `_realm_goldens.py`'s.
  REALM READINGS (seeds 0-2, two seasons, the formation/attempt/execution split by arm) are commit-body readings,
  never assertions here.
"""
from __future__ import annotations

from dataclasses import replace

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import DETAIN_KIND
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..boot.realm import build_realm
from ..harness.populated import run
from ..queries import world_q
from ..state.carriers import Claim, Tenure
from .test_in10_record_operands import _acts, _resolve
from .test_in12_step9 import _world
import pytest


@pytest.fixture(autouse=True)
def _no_labour(monkeypatch):
    """`labour_mode` is `off` here (the control; B12c.12 shipped `on`, whose site crews change who is free to tend and so the count this file pins)."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES as _DF
    monkeypatch.setitem(_DF._v, "labour_mode", "off")

pytestmark = pytest.mark.flat_fold

A, B = "p_low", "p_mid"            # `tiny_world`: both stand at the hearth (`with` each other)
FAR = "p_high"                     # elsewhere


def revert_cp_t03_08(monkeypatch):
    """The item OFF, in process: `tend` declares no `referent_class` (it forms on plain referents, as before) and the
    `wounded_with` term stamps nobody. Other tests that pin a pre-item hash call it."""
    monkeypatch.setitem(VERB_TABLE, "tend", replace(VERB_TABLE["tend"], referent_class=""))
    monkeypatch.setattr(world_q, "wounded_with", lambda w, p: ())


def _believe(w, holder, about, v, cid="c_body", when=0, rnd=0):
    """`holder` holds `(about, "body", v)` -- the Observation CP-T03-02 deposits to a fight's actor."""
    w.persons[holder].ledger.append(Claim(cid, holder, about, world_q.BODY_STEM, v, when, "firsthand", 100, "own",
                                          lap=rnd))


def _tends(w, pid):
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    return [c for q in qs[:1] for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "tend"]


# ---- (i) the row, the stem ---------------------------------------------------------------------------------------

def test_tend_declares_wounded():
    assert VERB_TABLE["tend"].referent_class == "Wounded"      # B12c.06: was `Person`; `wounded_with` stamps the class, `questions_for`


# ---- (ii) the falsifier: case 5, through the fold ----------------------------------------------------------------

def test_case_5_a_detained_man_below_his_ceiling_forms_tend_on_himself_and_is_raised_to_it():
    w, d = _world()
    w.fixtures = w.fixtures.sweep("tend_share", 1.0)      # R04.c2d B37p.04: the whole headroom is the control; the shipped share is test_recovery.py's
    p = w.persons[B]
    seat = next(iter(w.offices))
    w.add_tenure(Tenure("t_det_case5", B, seat, DETAIN_KIND, since=w.tick))
    p.body_ceiling, p.body = 799, 450
    assert world_q.wounded_with(w, p) == (B,)
    q = world_q.questions_for(w, p)[0]
    assert (B, "Wounded") in q.classes, q
    cands = [c for c in _tends(w, B) if c.subject == B]
    assert cands, "case 5: no tend formed on himself"
    assert [e.kind for e in _resolve(w, d, *_acts(w, B, cands[:1]))] == ["body.tended"]
    assert p.body == 799, "healed to his own ceiling, the whole headroom"


def test_control_a_whole_man_is_stamped_for_nobody_and_forms_no_tend_on_himself():
    w, _ = _world()
    for pid in w.persons:
        assert world_q.wounded_with(w, w.persons[pid]) == (), pid
    assert not [c for c in _tends(w, B) if c.subject == B]


# ---- (iii) the lawful-input rule and its mutation ---------------------------------------------------------------

def _lawful_input_violations(stamper) -> list:
    """The rule as a check, by moving TRUE bodies and BELIEFS independently. Empty = the rule holds."""
    bad = []
    w = P.tiny_world()
    scale = w.fixtures.get("condition_scale")
    assert world_q.place_of(w, A) == world_q.place_of(w, B) != world_q.place_of(w, FAR), "setup: who stands with whom"
    # 1. B truly wounded, nobody saw it: B is stamped for himself only.
    w.persons[B].body = scale // 4
    if B in stamper(w, w.persons[A]):
        bad.append("an unwitnessed wound is stamped for a stranger")
    if stamper(w, w.persons[B]) != (B,):
        bad.append(f"the wounded man is not stamped for himself: {stamper(w, w.persons[B])}")
    # 2. A believes B below whole but B is truly whole: the belief, not the body, stamps.
    w = P.tiny_world()
    _believe(w, A, B, scale // 4)
    if B not in stamper(w, w.persons[A]):
        bad.append("a believed wound beside him is not stamped")
    # 3. A's NEWEST belief is whole while B is truly wounded: not stamped.
    w = P.tiny_world()
    w.persons[B].body = scale // 4
    _believe(w, A, B, scale // 4, cid="c_old", when=0)
    _believe(w, A, B, scale, cid="c_new", when=1)
    if B in stamper(w, w.persons[A]):
        bad.append("a stale belief, or the true body, outranks his newest belief")
    # 4. a believed wound on someone not with him: not stamped.
    w = P.tiny_world()
    _believe(w, A, FAR, scale // 4)
    if FAR in stamper(w, w.persons[A]):
        bad.append("a believed wound elsewhere is stamped")
    return bad


def test_the_stamper_reads_no_other_persons_true_body():
    assert _lawful_input_violations(world_q.wounded_with) == []


def test_a_believed_wound_beside_him_forms_tend_on_the_other_through_questions_for():
    w, d = _world()
    w.fixtures = w.fixtures.sweep("tend_share", 1.0)      # R04.c2d B37p.04: the whole headroom is the control
    scale = w.fixtures.get("condition_scale")
    w.persons[B].body = scale // 4
    assert not [c for c in _tends(w, A) if c.subject == B], "CONTROL: no belief, no tend on another"
    _believe(w, A, B, scale // 4)
    cands = [c for c in _tends(w, A) if c.subject == B]
    assert cands
    assert [e.kind for e in _resolve(w, d, *_acts(w, A, cands[:1]))] == ["body.tended"]
    assert w.persons[B].body == scale


def test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige():
    """THE REALM READING, PINNED (seed 0, one season), AS IT NOW STANDS: REM-52's hunger lowers every short cohort's body in MATTER,
    `wounded_with` stamps each for himself below his ceiling, and `_eff_tend` restores `tend_share` of the headroom (the whole of it until #745) to the persons who choose it. The history below is in the older terms (whole headroom, tended within short);
    the assertions are what holds now. History:
    18 of the 40 short (31 at B12b.44's x1 arm, 30 before B34.24's seat-news draw, H-758, 29 since B12a.99, at the `uniform` arm: the pin below), each named by a `body.tended`, every one tended whole, none tended who was not short. THE SIX THE OLD READING TENDED
    ARE A REGRESSION THIS PIN RECORDS, NOT A FINDING: (37, 37) -> (37, 31) at v12 B11.08 (and (37, 30) at B11.14), whose `seed_seat_news` tells every person of every
    seat of his realm, so `seats_named` stamps ~31 Offices on his question and `oblige` forms on them for everyone (`hole_register.yaml`'s
    B11.08 row); the cohorts spend the season on it. The mechanism itself (`wounded_with`, `_eff_tend`'s whole-headroom magnitude, CP-T10-04's
    `tend_share`, unbuilt) is the hand-built tests of this file, unmoved."""
    # B12a.99: the shipped realm leaves nobody short at season 0 (B12a.55's `granary_seasons` 4: every treasury is stocked), so the fall this test reads cannot be
    # observed there; the world is pinned to the `uniform` arm (every settlement a harbour and a seam, every larder empty at build, so all 37 cohorts are short at
    # the first draw), the arm the (37, 30) was measured at, as B12a.54 pinned its sibling tests (`test_hunger.py`'s `UNIFORM`). The arm is set at call time so the
    # `flat_fold` mark's `task_draw_arm: off` is kept.
    w = build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("endowment_mode", "uniform"))
    run(1, 0, w=w)
    short = {pid for pid in w._subsistence_shortfall if pid in w.persons}
    tended = {c.subject for e in w.log if e.kind == "body.tended" for c in e.changes}
    assert short, "setup: nobody went hungry"
    # RE-RECORDED, SAID PLAINLY (measured merge by merge under this file's own marks, seed 0, `PYTHONHASHSEED=0`): `tended <= short` and (40, 31) held up to #737. Since then others are wounded too
    # and tend themselves: `p_npc_001`, `p_npc_075` from #737 (provisional content; a `body.changed` with no act) and `p_npc_073` from #750 (a field he lost on his own march, the armies shipped `mustered`).
    # #743 takes the short from 40 to 54; the hungry who tend read 32 (#737), 29 (#743), 27 (#745), 29 (#750).
    assert sorted(tended - short) == ["p_npc_001", "p_npc_073", "p_npc_075"], sorted(tended - short)
    assert all(any(c.subject == pid and e.kind in ("body.changed", "field.lost", "field.won") for e in w.log for c in e.changes) for pid in tended - short), "a tend by a man nothing wounded"
    # B37p.04 (#745, `tend_share` 0.5): a tend heals that share of the headroom to the ceiling, floored (at least 1, GOODS/2), so a tended man need not end whole. Each receipt's `delta` is ((set, before), (set, after)).
    share, healed = w.fixtures.get("tend_share"), [c for e in w.log if e.kind == "body.tended" for c in e.changes]
    assert healed and all(c.delta[1][1] == c.delta[0][1] + max(int((w.persons[c.subject].body_ceiling - c.delta[0][1]) * share), 1) > c.delta[0][1] for c in healed), healed
    # B11 lane A (the duel chain's reach; re-pinned in B01.02): (37, 37) -> (37, 38): one person tended who was not short
    # (`p_npc_033`, wounded by the reach's new formations). With `revert_b11a_scores` alone it reads (37, 38); with
    # `revert_b11a` too, (37, 37) (scratch, not kept).
    # B01a.99 (every person's attributes are drawn, a population change): (37, 38) -> (37, 37): the duels the drawn sheets
    # resolve do not wound `p_npc_033`, so the tended are exactly the short (`tended - short` and `short - tended` both empty,
    # read in process at PYTHONHASHSEED=0).
    # v12 B11.08 re-pin, SAID PLAINLY: (37, 37) -> (37, 31); the cause is the docstring's.
    # v12 B11.14 (one more cohort no longer tends, attributed to B11.14 by the B11.99 reading):
    # (37, 31) -> (37, 30). A measured pin moved by a declared mover, re-recorded here; the six lost to the flood stand.
    # B12a.99 re-pin, at the `uniform` arm: (37, 30) -> (37, 29). The mover is B12a.62's `hunger_severity_draw` flip (False -> True): one cohort's draw differs where a cohort
    # is short (read at `PYTHONHASHSEED=0`, one season, seed 0, `task_draw_arm: off`: the flip alone, `False` reads (37, 30), `True` (37, 29); `larder_walk` `first` or `through` reads the
    # same). B12a.15 (a same-place `move` refused) and the other movers of the batch leave (37, 30) at this arm (its reading on B12a.15's tree and on B12a.55's: 37, 30).
    # B21b.02 (the guards ship on, three guard cohorts join the realm), on the merge with B12a: (37, 29) -> (40, 30), read at PYTHONHASHSEED=0; `tended <= short` above still holds.
    # B12b.44 re-pin (the x5 `subsistence_weight` arm ships; the world here is not planted at `SUBSISTENCE_X1`, because this pin records the SHIPPED realm's fall): (40, 31) -> (40, 18).
    # Attributed by control, read at `PYTHONHASHSEED=0`, 1 and 7 alike on the B21d-merged tree (89674f4): the same world at `SUBSISTENCE_X1` reads (40, 31), so the arm alone moves it and
    # B21b to B21d move nothing here (the tree before B21d, 19ba197, read (40, 18) too). Of the 13 cohorts that tend at x1 and not at x5: 3 form `tend` and are refused at B12b.42's
    # `fed` conjunct (neutralising it alone reads (40, 21), not (40, 31)); 9 choose an `examine` on their own id that the fold refuses (`exists:Site` 0), the act that stands where
    # the tend stood at x1 (one cohort is in both sets: 11 of the 13 accounted for, 2 not) -- why a refused `examine` outranks `tend` is NOT EXPLAINED here, an owner's (B12b/B98) to read.
    # 21 of the 22 untended are below their ceiling at the season's end, none dead.
    # RE-PIN (Jordan, 2026-12-24: the common people move only when hungry, homeless or in danger): (54, 29) -> (54, 30), seed 0, one season, `uniform` arm, Python 3.11. The mover is that
    # gate (`rosters.yaml: occasion_answers`' `uprooted`, `cohorts_only`): a cohort forms `migrate` only in need. With `OCCASION_COHORT_NARROWS` emptied the same tree reads (54, 29).
    # RE-PIN (v17 DEC-2): (54, 30) -> (54, 31), same arm and seed. The mover is the three weather cards (`deck/weather.yaml`): the season now draws them; on `main` without them the pin reads (54, 30).
    # RE-PIN (v17 DEC-3): (54, 31) -> (54, 30), same arm and seed. The mover is the two sickness cards (`deck/sickness.yaml`), which the season now draws.
    # RE-PIN (ED-MB-0165, the mass-battle movement fixes): (54, 30) -> (54, 29), same arm and seed, `PYTHONHASHSEED=0`. The mover is `modules/mass_battle/hierarchy/units.py::Unit._node_advance`: a unit
    # beside siblings holds its own centre column, a step is its straight-line length, and Discipline slows a march once, which move seed 0's fields. Attributed by control: `ff0896b6` reads (54, 30),
    # and so does this tree with any ONE of the three reverted alone; the three together read (54, 29).
    assert (len(short), len(tended & short)) == (54, 29)      # history below read `len(tended)`, the same set while none but the short tended. R08.IN/1 RE-PIN, SAID PLAINLY: (40, 11) -> (40, 30) -> (40, 31) on the merge of e270d4d83 (main reads red here too), seed 0, one season, `uniform` arm, `PYTHONHASHSEED=0`. The mover is the slate repair: `oblige` forms only on a faction's own seats, so the flood this docstring names no longer spends the cohorts' season, and the tends the flood cost (37 of 37 before B11.08) come back, to 30 of 40. (Read on the tree that already holds R06.ch's `tend` cells, B45.01; before the merge, with `tend` uncelled and with an R08.in draft of the cells, the world read (40, 30) both ways.) CHOICE-TEMPERATURE RE-PIN (0.05 -> 0.1, H-96's rule after B12c.12; `PYTHONHASHSEED=0`, one season, seed 0): (40, 18) -> (40, 11), a colder draw's re-draw of who tends. B34.24, the seat-news draw (H-758): (40, 30) -> (40, 31), read at PYTHONHASHSEED=0
