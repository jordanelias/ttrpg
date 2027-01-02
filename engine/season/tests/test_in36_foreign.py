"""v9 IN-36 (batch B-V): AN EXTERNAL EMPIRE AS PERSONS, AND IN-60's GUARD CONTENT.

THE EXIT (#453/#457, verbatim): *with the cast on, a foreign `march` reaches the mass-battle seam against a
realm settlement through the real chooser, with no hand-built act; off, byte-identical to today.*

  (ED-IN-0310: `foreign` now defaults to True, so "the control arm" below is `build_realm(0, foreign=False)`.)
  (a) THE CONTROL ARM is the realm before the empire existed: `build_realm(0, foreign=False)` seats no Altonian entity of any
      kind, leaves the three cast rows unplaced exactly as before, and its content hash is the pre-change
      `d3edd90a` (read on the base commit; a hash is not pinned in this file, because a later position that
      moves the default realm would turn a pin into a false alarm - the structural assertions are the guard).
  (b) THE CAST ON: Altonia is in `FACTION_BY_PROP` in BOTH arms (it is a `factions` member), its Proposition,
      members, two seats, holds and goals exist only with `foreign=True`.
  (c) THE BORDER: the foreign root is a `territory` outside every `realm` rung, so `endings_reached`'s victory
      selector and `census`'s `uncontrolled_in_realm` do not count it, even when nobody holds it.
  (d) A FOREIGN MARCH REACHES THE SEAM THROUGH THE REAL CHOOSER: the Katepano is asked a real `Question` whose
      one referent is a realm settlement, the real `make_chooser` forms the act and names `via` itself, and the
      real driver folds it to the mass-battle entry. ⚠ SCOPE, STATED: two shapes. (1) the chooser restricted to
      `march` (`test_march.py::test_a_real_chooser_forms_and_folds_a_march_...`'s own shape): the march FORMS
      and FOLDS. (2) the UNRESTRICTED chooser (`resolvable_verbs()`) on the Katepano's own goal Question, at a
      WITNESS SEED (H-175's precedent): it PICKS the march and the fold reaches the seam. That second test
      is an existence witness and NOT a rate: the march is in the first released scene at tick 0 in 10 of 80 seeds
      (re-scanned at v10 REM-27 with the Katepano told of the capital, `_told_of_the_capital`; the v9 scan, before
      the told claim was needed, read 7 of 80; later ticks unmeasured) (H-233's FREQUENCY half, Jordan's: the
      convictions or IN-08's march cells).
  (e) IN-60's GUARD CONTENT: with `guards=True` the throne's and each duchy seat's holder has a sworn cohort
      posted at the exact rung he is present at, the King's heavier than a duke's; an ordinary rung with one
      sworn resident reads 0; end the swearer's `oblige` and the value falls with nothing else written.
"""
from __future__ import annotations


import functools

import pytest

from engine.season.data import cast
from engine.season.data.verbs import opportunity_key
from engine.season.data.rosters import ENDINGS, FACTION_BY_PROP, FACTIONS, FOREIGN_CAST, FOREIGN_SEATS, faction_prop_id
from engine.season.decision import aggregate_questions, assemble, budget
from engine.season.decision.choose import make_chooser
from engine.season.decision.options import opening_set
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import populated as POP
from engine.season.harness.probes import plant_cohort
from engine.season.boot.realm import COHORT_PREFIX, _slug, build_realm, guard_rows
from engine.season.queries.world_q import ancestry, descendants
from engine.season.queries import world_q
from engine.season.seam.wrappers import mass_battle as wrapper
from engine.season.state.attribution import causing_act
from engine.season.state.carriers import Act, Claim, Question, Sensation, Tenure, View
from engine.season.state.ids import H, draw_factory

from .test_in27_endings import _all_but_one_under_the_crown, _settled_territories
from .test_cp_t09_declare import _war
from .test_march import _fold_one
from ._before_walls import before_the_walls, give_army  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

EMPIRE = "Altonia"
FID = faction_prop_id(EMPIRE)
CAST = ("p_npc_011", "p_npc_089", "p_npc_090")           # the three cast rows whose faction cell reads `Altonia`
#: Every id a foreign world adds is spelled with one of these, by the places and seats `foreign_cast` /
#: `foreign_seats` author; the control arm must hold none.
FOREIGN_MARKERS = ("alt_1", "terr_alt", "fac_altonia", "off_katepano", "off_kommerkiarios", "goal_altonia",
                   "goal_katepano", "goal_kommerkiarios")
KATEPANO, CAPITAL = "p_npc_089", "set_s_001"


def _told_of_the_capital(w):
    """v10 REM-27 (B10-06): THE KATEPANO IS TOLD OF THE CAPITAL, PLANTED AT TEST SCOPE -- THE CAST ALONE NO LONGER
    SUFFICES. `march` declares `referent_class: Rung` (`verb_table.yaml`), so it forms only on a Rung the question
    carries as `Rung`, which `world_q.places_named` stamps from the person's OWN ledger; his goal Question names
    `CAPITAL` only as a plain referent, and `Rung` is a `rosters.yaml: occasion_only_classes` member. Before REM-27
    the plain referent formed the march; now he must know of the place. No world builder seats a belief about a PLACE
    at build (since v11 CR-81 `build_realm` writes only `exists:Person` acquaintance claims; `harness/corpus_run.py`'s
    `knows:` is refused by name, an AX-7 Layer-1 question), so the claim is planted here, in `test_referent_class_stamps.py::_told_of_field`'s shape. CONTROL:
    without it the goal Question carries no `Rung` pair and no march forms (the witness tests below go red)."""
    w.persons[KATEPANO].ledger.append(
        Claim("c_in36_capital", KATEPANO, CAPITAL, "exists:Rung", 1, 0, "firsthand", 100, "own"))
    # B22.29: `march` declares `Field` and forms only against a faction he knows he is at war with, so the empire's head declares on the Crown, through the real fold (`test_cp_t09_declare._war`).
    _war(w, SeasonDriver(w), "fac_altonia", "fac_valorsmark")
    return w


def _under_arms(w):
    """WAR/4: the Katepano commands an army with men in it, so his march may be formed and set out; the three Altonians are still the host."""
    give_army(w, KATEPANO, "off_katepano")
    return w


def _man_the_passes(w):
    """Men of each pass town's holder put in it (this module's walls are unmanned), so an entry from beyond the border is fought for. Spartfell gets more, so
    Lowenskyst, the Crown's (whom the empire is at war with), is the weaker pass."""
    for i, (town, weight) in enumerate((("set_s_007", 2), ("set_s_021", 6))):
        plant_cohort(w, f"cohort_in36_pass_{i}", town, weight=weight)
        w.add_tenure(Tenure(f"t_in36_pass_{i}", f"cohort_in36_pass_{i}", world_q.holder_faction_of(w, town), "commit", 0))
    return w


@pytest.fixture(scope="module")
def control():
    # ED-IN-0310: `foreign` now defaults to True, so the control arm (the realm before the empire was authored) is asked for by name.
    return build_realm(0, foreign=False)


@pytest.fixture(scope="module")
def foreign():
    return _told_of_the_capital(build_realm(0, foreign=True))


@pytest.fixture(scope="module")
def guarded():
    return build_realm(0, guards=True)


def _ids(w) -> set:
    return ({*w.rungs, *w.persons, *w.propositions, *w.offices} | {t.id for t in w.tenures}
            | {t.object for t in w.tenures} | {t.subject for t in w.tenures})


# ---------------------------------------------------------------------------------------------- (a) + (b)

def test_the_control_arm_seats_no_altonian_entity_and_leaves_the_cast_rows_unplaced(control, foreign):
    mentions = sorted(i for i in _ids(control) if any(m in str(i).lower() for m in FOREIGN_MARKERS))
    assert mentions == [], mentions
    assert set(control.persons) == set(foreign.persons), "the arms differ in who is placed, not in who is cast"
    unplaced = dict(control._unplaced_cast)
    assert {c: unplaced.get(c) for c in ("NPC-011", "NPC-089", "NPC-090")} == {
        "NPC-011": "Altonia", "NPC-089": "Altonia", "NPC-090": "Altonia"}, unplaced
    # three in the foreign arm are placed
    assert FID not in control.propositions


def test_the_shipped_default_seats_the_empire():
    """ED-IN-0310 (Jordan, 2026-11-04): `build_realm(0)` with no argument is the foreign arm, byte for byte, and the control arm is only
    reached by `foreign=False`. FALSIFIER: the two worlds hash differently, so a default that silently reverted would fail here."""
    shipped, on, off = build_realm(0), build_realm(0, foreign=True), build_realm(0, foreign=False)
    assert shipped.content_hash() == on.content_hash() != off.content_hash()
    assert FID in shipped.propositions and FID not in off.propositions


def test_the_empire_is_a_faction_in_both_arms_and_its_cast_resolves_with_no_edit(control, foreign):
    assert EMPIRE in FACTIONS and FACTION_BY_PROP[FID] == EMPIRE
    assert set(FOREIGN_CAST) == {EMPIRE}, "a second foreign faction needs its own test row"
    assert [cast.faction_of(cast.row(c))[0] for c in ("NPC-011", "NPC-089", "NPC-090")] == [EMPIRE] * 3
    assert FID in foreign.propositions and str(foreign.propositions[FID].mood) == "HOLDS"
    assert sorted(world_q.members(foreign, FID)) == sorted(CAST)
    # NOT a member of the control arm: the three are unplaced there
    assert not any(t.object == FID for t in control.tenures)


def _beyond() -> str:
    return f"terr_{FOREIGN_CAST[EMPIRE]['territory']['code']}"


def test_the_empires_persons_live_in_the_one_place_beyond_the_border(foreign):
    """ED-IN-0609: no Altonian town. The three stand in one territory with nothing under it but themselves, and nobody holds it."""
    root = _beyond()
    assert foreign.rungs[root].kind == "territory"
    for pid in CAST:
        assert world_q.home_of(foreign)[pid] == root and world_q.residence_of(foreign)[pid] == root
    assert not [r for r in descendants(foreign, root) if foreign.rungs[r].kind != "person"]
    assert world_q.holder_faction_of(foreign, root) is None
    assert cast.faction_leader(EMPIRE) == "NPC-089"


def test_nobody_can_march_on_the_place_beyond_the_border():
    w = build_realm(0)
    root = _beyond()
    seats = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and "dispatch" in t.granted_acts}
    assert len(seats) > 1
    for seat, holder in seats.items():
        assert world_q.field_defender(w, seat, root) is None and world_q.occupying_faction(w, seat, root, unheld=True) is None, seat
        assert root not in world_q.fields_in_reach(w, w.persons[holder]), seat
    seat, holder = next((s, h) for s, h in sorted(seats.items()) if world_q.seat_faction(w, s) == "fac_valorsmark")
    events = _fold_one(w, Act("in36_on_the_place", holder, "march", payload={"subject": root}, via=seat))
    assert [e.kind for e in events] == ["march.declared", "march.refused"], [e.kind for e in events]      # given, and turned down: nobody moves and nothing is fought
    assert world_q.uncontrolled(w, root) == [], "unheld, and still nobody's to take"


def test_an_altonian_march_on_a_realm_town_goes_through_a_pass_and_meets_the_pass_town_first():
    """ED-IN-0609, on the shipped walls: the capital is declared, and the act that is folded is a march on a pass town -- the one with fewer to hold it,
    and the other once men are put to the first. FALSIFIER: the capital is never fought or entered."""
    def goes_by(w):
        _war(w, SeasonDriver(w), "fac_altonia", "fac_valorsmark")
        _under_arms(w)
        events = _fold_one(w, Act("in36_by_the_pass", KATEPANO, "march", payload={"subject": CAPITAL}, via="off_katepano"))
        kinds = [e.kind for e in events]
        assert "march.declared" in kinds and any(k.startswith("field.") for k in kinds), kinds      # a field at the pass, fought or walked onto
        return w.acts.get("in36_by_the_pass").payload["subject"]

    passes = {"set_s_007", "set_s_021"}
    w = build_realm(0)
    first = goes_by(w)
    assert first in passes and world_q.place_of(w, KATEPANO) != CAPITAL
    held = build_realm(0)
    plant_cohort(held, "cohort_in36_at_the_pass", first, weight=40)
    held.add_tenure(Tenure("t_in36_at_the_pass", "cohort_in36_at_the_pass", world_q.holder_faction_of(held, first), "commit", 0))
    assert {first, goes_by(held)} == passes


def _offered(w, pid) -> set:
    return {r for q in world_q.questions_for(w, w.persons[pid]) for r, cls in q.classes if cls == "Haven"}


def test_an_altonian_goes_into_the_realm_by_a_pass_and_home_again():
    """People cross the border, soldiers or no (ED-WR-0079: envoys and trade). The Katepano has heard of the realm and of no town in it, so he is offered the two
    pass towns; he sets out, and from the pass he may go on, or home. CONTROL: a journey to the realm itself is still refused, and nobody is offered one."""
    w, passes = build_realm(0), {"set_s_007", "set_s_021"}
    assert _offered(w, KATEPANO) == passes
    assert not any("r_valoria" in _offered(w, pid) for pid in w.persons)
    assert [e.kind for e in _fold_one(w, Act("in36_to_no_town", KATEPANO, "move", payload={"to": "r_valoria"}))] == ["travel.blocked"]
    assert [e.kind for e in _fold_one(w, Act("in36_to_the_pass", KATEPANO, "move", payload={"to": "set_s_007"}))] == ["travel.set_out"]
    there = build_realm(0)
    next(t for t in there.persons[KATEPANO].tenures if t.kind == "contain" and t.live).object = "set_s_007"
    assert world_q.place_of(there, KATEPANO) == "set_s_007"
    assert _offered(there, KATEPANO) >= {_beyond()} and "set_s_021" not in _offered(there, KATEPANO)
    assert [e.kind for e in _fold_one(there, Act("in36_home", KATEPANO, "move", payload={"to": _beyond()}))] == ["travel.set_out"]


def test_the_road_from_beyond_the_border_runs_through_the_nearer_pass(foreign):
    """One leg to the pass and the road on from it, or the road to it and a leg: a road is priced by the ground it enters, so the two may differ, as Stillhelm's do.
    FALSIFIERS: the capital is as near to the empire as the pass town is; the way home is the way out."""
    leg, out = foreign.fixtures.get("days_per_leg_traveller"), _beyond()
    assert world_q.road_days(foreign, out, "set_s_007") == world_q.road_days(foreign, out, "set_s_021") == leg
    passes, days = ("set_s_007", "set_s_021"), {}
    for town in (CAPITAL, "set_s_012"):
        came, went = (min(world_q.road_days(foreign, *way) for way in ways) for ways in ([(g, town) for g in passes], [(town, g) for g in passes]))
        days[town] = world_q.road_days(foreign, out, town), world_q.road_days(foreign, town, out)
        assert came > 0 and days[town] == (leg + came, leg + went), town
    assert days["set_s_012"][0] != days["set_s_012"][1], "premise: a road that is longer one way than the other"


def test_a_ruined_pass_town_stops_no_traveller():
    w = build_realm(0)
    before = world_q.road_days(w, _beyond(), CAPITAL)
    for town in ("set_s_007", "set_s_021"):
        del w.rungs[town]
    w.discard_caches()
    assert world_q.road_days(w, _beyond(), CAPITAL) == before


def test_two_seats_are_held_and_the_head_alone_may_march(foreign):
    assert [r["faction"] for r in FOREIGN_SEATS] == [EMPIRE, EMPIRE]
    held = {t.object: t.subject for t in foreign.tenures if t.kind == "hold" and t.live
            and t.object in {r["id"] for r in FOREIGN_SEATS}}
    assert held == {"off_katepano": "p_npc_089", "off_kommerkiarios": "p_npc_090"}
    for oid in held:
        o = foreign.offices[oid]
        assert o.faction == EMPIRE and o.rung == _beyond()
    granted = {pid: {a for t in foreign.persons[pid].tenures if t.kind == "hold" and t.live
                     for a in (t.granted_acts or ())} for pid in ("p_npc_089", "p_npc_090")}
    assert "dispatch" in granted["p_npc_089"] and "dispatch" not in granted["p_npc_090"], granted


def test_altonias_goal_rows_are_seeded_with_the_seats_goals_derived_from_the_empires(foreign):
    ids = {"goal_altonia_conquer_valoria", "goal_katepano_press_the_capital"}
    assert ids <= set(foreign.propositions)
    assert "goal_kommerkiarios_treaty_order" not in foreign.propositions       # an orientation mints nothing
    committed = {gid: sorted(t.subject for t in foreign.tenures if t.kind == "commit" and t.live
                             and t.object == gid) for gid in ids}
    assert committed["goal_altonia_conquer_valoria"] == sorted(CAST)
    assert committed["goal_katepano_press_the_capital"] == ["p_npc_089"]
    assert foreign.propositions["goal_katepano_press_the_capital"].subject == "set_s_001"


# ---------------------------------------------------------------------------------------------- (c)

def test_the_foreign_root_is_outside_the_realm_for_endings_and_the_uncontrolled_census(control):
    foreign = build_realm(0, foreign=True)          # its own world: the falsifier below ends a hold
    root = f"terr_{FOREIGN_CAST[EMPIRE]['territory']['code']}"
    assert not any(foreign.rungs[a].kind == "realm" for a in ancestry(foreign, root)), "the border is breached"
    assert [r for r in foreign.rungs.values() if r.kind == "realm"] == [foreign.rungs["r_valoria"]]
    # NOBODY holds it (ED-IN-0609), and the census is the control arm's, which seats no empire at all.
    assert world_q.holder_faction_of(foreign, root) is None
    assert POP.census(foreign)["uncontrolled_in_realm"] == POP.census(control)["uncontrolled_in_realm"]
    # and the victory selector, CALLED (`world_q._ending_edges`, as `test_in27_endings` calls it): with every realm
    # territory a Crown man's, the empire's HELD root is not among the rungs it selects. Were it, Altonia's hold
    # would make the one-faction condition fail and `selected` would come back empty.
    sel = build_realm(0, foreign=True)
    last = _all_but_one_under_the_crown(sel)
    sel.add_tenure(Tenure("t_in36_planted_abroad", "p_npc_089", root, "hold", 0))     # PLANTED: a hold on it, so the selector's own exclusion is what is read
    sel.add_tenure(Tenure("t_in36_last_crown", last, faction_prop_id("Valorsmark"), "commit", 0))
    assert world_q.governing_hold(sel, root) is not None, "the empire's root must be HELD for this to bite"
    selected = {t.object for t in world_q._ending_edges(sel, ENDINGS["peninsular_sovereignty"]) if t.kind == "hold"}
    assert root not in selected and selected == set(_settled_territories(sel)) and len(selected) >= 15, selected


# ---------------------------------------------------------------------------------------------- (d)

def _march_candidate(w, target: str):
    p = w.persons["p_npc_089"]
    # v10 REM-27: `march` forms only on a `Rung` pair (`test_march.py`'s and `test_migrate_capacity.py`'s shape).
    q = Question("q:in36_chooser_march", "need", (target,), classes=((target, "Field"),))
    v = View(p.id, [], w.fixtures.get("view_k"), q)
    return p, v, [c for c in opening_set(p, v, q, w.fixtures) if c.verb == "march"]


def test_the_natural_goal_question_forms_a_march_candidate_on_the_capital_for_the_head_alone():
    """The goal row's own Question (`q:need:<goal id>`, Q4) names `set_s_001` (Valorsplatz, the Crown's
    capital), and clause 3 forms a march Candidate on it for the Katepano - and for nobody else of the empire
    (no `dispatch`). Since v10 REM-27 the capital rides that Question as a `Rung` pair, stamped by `places_named`
    from the claim `_told_of_the_capital` plants (the `foreign` fixture), and the no-dispatch control's Question
    carries the same pair, so it still observes the seat being what withholds the march.

    ⚠ v11 CR-81: with the realm's starting acquaintances the Katepano's first question at build is a claim he holds
    (`q:claim:c_acq_p_npc_089_p_npc_011`, `attention_key`'s order), and the standing occasions -- the capital's `Rung`
    pair among them -- ride `out[0]`, the question he answers (`questions_for`). So the goal Question is still delivered
    and still names the capital, but the march forms on the question he answers. With `acquaintances=False` the goal
    Question is `out[0]` and carries the pair, as before (asserted below, the control)."""
    foreign = _under_arms(_told_of_the_capital(build_realm(0, foreign=True)))      # its own world: an army is added
    p = foreign.persons["p_npc_089"]
    out = world_q.questions_for(foreign, p)
    qs = {q.id: q for q in out}
    assert qs["q:need:goal_katepano_press_the_capital"].referents == ("set_s_001",)
    q = out[0]
    assert ("set_s_001", "Field") in q.classes, q
    off = _under_arms(_told_of_the_capital(build_realm(0, foreign=True, acquaintances=False)))
    next(t for t in off.persons["p_npc_089"].tenures if t.kind == "commit" and t.object == "prop_npc_089").until = off.tick     # their own want let go, so the goal's question is the first
    off_first = world_q.questions_for(off, off.persons["p_npc_089"])[0]
    assert off_first.id == "q:need:goal_katepano_press_the_capital" and ("set_s_001", "Field") in off_first.classes
    cands = opening_set(p, View(p.id, [], foreign.fixtures.get("view_k"), q), q, foreign.fixtures)
    assert any(c.verb == "march" and c.subject == "set_s_001" for c in cands)
    for pid in ("p_npc_011", "p_npc_090"):
        other = foreign.persons[pid]
        q2 = Question("q:in36_nodispatch", "need", ("set_s_001",), classes=(("set_s_001", "Field"),))
        assert not [c for c in opening_set(other, View(pid, [], foreign.fixtures.get("view_k"), q2), q2,
                                           foreign.fixtures) if c.verb == "march"], pid


def test_a_march_formed_by_a_chooser_restricted_to_march_folds_to_the_mass_battle_entry():
    w = _under_arms(build_realm(0, foreign=True))       # its own world: the driver below relocates the three Altonians
    _war(w, SeasonDriver(w), "fac_altonia", "fac_valorsmark")      # v19 TOWN WALLS: in peace the entry is judged first and may be let in unfought; this test reads a fought field
    target = "set_s_007"                  # Lowenskyst, the Crown's pass town (ED-IN-0609: an army from beyond the border goes no further at once), with Crown men put in it
    _man_the_passes(w)
    assert world_q.holder_faction_of(w, target) == "fac_valorsmark" and world_q.mustered(w, target, "fac_valorsmark")
    p, v, cands = _march_candidate(w, target)
    assert [(c.subject, c.operands.get("posture")) for c in cands] == [(target, "storm"), (target, "besiege")], "the head forms no march on a realm settlement"
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    for seed in range(20):                 # v19 TOWN WALLS: the two postures are drawn between; a siege fights no field, so the first seed that draws a storm is taken
        chooser = make_chooser(w.fixtures, mint, verbs=frozenset({"march"}),
                               draw=draw_factory(seed, lambda: w.tick))
        scenes = chooser(p, v, Sensation(), lambda: 1)
        if scenes[0].acts[0].payload.get("posture") == "storm":
            break
    assert len(scenes) == 1 and len(scenes[0].acts) == 1, scenes
    act = scenes[0].acts[0]
    assert act.verb == "march" and act.payload["subject"] == target and act.actor == "p_npc_089"
    assert act.via == "off_katepano", f"the chooser did not name the empire's seat: {act.via!r}"   # read, not set

    records = []
    real = wrapper.field_input
    wrapper.field_input = lambda *a, **k: records.append(real(*a, **k)) or records[-1]
    try:
        events = _fold_one(w, act)
    finally:
        wrapper.field_input = real
    kinds = [e.kind for e in events]
    assert "march.declared" in kinds and "field.unopposed" not in kinds, kinds
    assert len(records) == 1, f"the mass-battle entry was reached {len(records)} times, not once: {kinds}"
    rec = records[0]
    assert rec.territory == "T3", rec
    assert rec.origin == FOREIGN_CAST[EMPIRE]["territory"]["code"], f"not marched from the foreign root: {rec}"
    assert len(rec.weights[0]) == 3 and len(rec.weights[1]) >= 1, rec.weights    # the three Altonians vs the Crown's


def test_the_same_march_with_no_defender_arrives_unopposed_at_the_chokepoint():
    """Lowenskyst has no Crown member present as built (its barracks held only the Altonian Doux, who now lives
    beyond the border), so a march on the pass is walked into, not fought for - which is why the
    Katepano's goal is aimed at the capital behind it and not at the pass. Recorded as a FINDING, not a design
    (H-233): the realm's defence of its chokepoint is garrison Site and nobody."""
    w = _under_arms(build_realm(0, foreign=True))
    assert world_q.mustered(w, "set_s_007", "fac_valorsmark") == []
    p, v, _ = _march_candidate(w, "set_s_007")
    act = make_chooser(w.fixtures, lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}"),
                       verbs=frozenset({"march"}), draw=draw_factory(w.world_seed, lambda: w.tick))(
        p, v, Sensation(), lambda: 1)[0].acts[0]
    events = _fold_one(w, act)
    assert "field.unopposed" in [e.kind for e in events]
    assert world_q.home_of(w)["p_npc_089"] == "set_s_007", "the army did not arrive"


#: WITNESS SEEDS for the natural-play tests below are FOUND, not pinned: the first two seeds of 0-79 (`foreign=True`, tick 0)
#: where the REAL unrestricted chooser's first released scene on the Katepano's goal Question holds a `march` on
#: Valorsplatz, `via == "off_katepano"`. The draws are keyed on (verb, subject), so which seeds those are re-rolls whenever
#: any upstream input moves; the property the tests state is that such a seed EXISTS and that its march folds to the seam
#: (alone, and in a full one-season run). [ASSUMPTION; medium; Jordan to correct -- two witnesses, not a rate.]
_WITNESS_COUNT = 2


@functools.lru_cache(maxsize=None)
def _witness_seeds() -> tuple:
    found = []
    for seed in range(80):
        if _first_scene_of_the_goal_question(seed)[2] is not None:
            found.append(seed)
            if len(found) == _WITNESS_COUNT:
                break
    return tuple(found)


def _first_scene_of_the_goal_question(seed: int):
    """The Katepano's first released scene on `q:need:goal_katepano_press_the_capital`, from the SHIPPED path:
    `questions_for` -> the shipped aggregation -> `assemble` -> the real unrestricted `make_chooser`
    (`aperture.instrumented_season`'s own construction). Returns `(world, person, act or None)`; the act is READ
    off the scene, never set. The Katepano is told of the capital first (`_told_of_the_capital`, REM-27)."""
    w = _man_the_passes(_under_arms(_told_of_the_capital(build_realm(seed, foreign=True))))
    w._rehome()
    p, fx = w.persons["p_npc_089"], w.fixtures
    qs = world_q.questions_for(w, p, None)
    assert "q:need:goal_katepano_press_the_capital" in {x.id for x in qs}, [x.id for x in qs]
    q = aggregate_questions(qs, fx.get("question_aggregation_rule"))
    # v11 CR-81: the realm starts with acquaintances, so the Katepano's FIRST question at tick 0 is a claim he holds at
    # build (`q:claim:c_acq_p_npc_089_p_npc_011`, ranked first by `attention_key`), not his goal's `need`. The capital rides
    # the question he answers as a `Rung` pair (`questions_for`'s standing occasions are stamped onto `out[0]`), so the
    # march is read on THAT question; before CR-81 it was the goal Question (`acquaintances=False` still reads so).
    assert q is not None and ("set_s_001", "Field") in q.classes, q
    v = assemble(p, q, fx.get("view_k"))
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    chooser = make_chooser(fx, mint, verbs=resolvable_verbs(), draw=draw_factory(w.world_seed, lambda: w.tick))
    scenes = chooser(p, v, Sensation(), lambda: max(0, budget(p, v, fx.get("scene_budget"), fx)))
    # v19 TOWN WALLS: a march may now sit before the walls (`besiege`), and a siege fights no field, so a witness is a STORM (`test_march.py`'s own chooser test takes its seed the same way)
    acts = [a for a in (scenes[0].acts if scenes else ()) if a.verb == "march" and a.payload.get("subject") == "set_s_001" and a.payload.get("posture") == "storm"]
    return w, p, (acts[0] if acts else None)


def test_the_unrestricted_chooser_picks_the_march_at_a_witness_seed_and_the_fold_reaches_the_seam():
    """H-233's chosen half, met AT A WITNESS SEED and nowhere claimed beyond it (H-175's precedent). The real
    unrestricted chooser, on the Katepano's own goal Question (`q:need:goal_katepano_press_the_capital`), releases
    a first scene holding a `march` on Valorsplatz, and the real driver folds it to `mass_battle.field_input`
    once, with no `field.unopposed`.

    SCOPE, STATED: this is an existence witness, NOT a rate. The march scores far below `create_record` on that
    question, so it is in the first scene at only a minority of seeds at tick 0 (Gumbel order, `choice_temperature`
    over ~30 candidates), and the combined rate over later ticks is NOT measured. The frequency is H-233's remaining
    half and is the convictions' or IN-08's march cells', not this test's. THE DRAWS ARE KEYED ON (verb, subject), so
    which seeds are witnesses re-rolls whenever any upstream input moves (a candidate, a score, a seed's cast).
    THE WITNESSES ARE SCANNED (`_witness_seeds`: seeds 0-79, `foreign=True`; per seed `questions_for` ->
    `aggregate_questions` -> `assemble` -> `make_chooser(... verbs=resolvable_verbs())`, scene 0 holds `march` on
    `set_s_001` with `via == "off_katepano"`), so no seed is pinned; the test fails, and does not skip, when none exists."""
    witnesses = _witness_seeds()
    assert len(witnesses) == _WITNESS_COUNT, (
        "no seed in 0-79 has the Katepano's first scene on her goal Question hold a march on set_s_001: the march is "
        "no longer reachable by the unrestricted chooser from the empire's seat")
    for seed in witnesses:
        _the_witness_seed_picks_the_march_and_the_fold_reaches_the_seam(seed)


def _the_witness_seed_picks_the_march_and_the_fold_reaches_the_seam(seed):
    w, p, act = _first_scene_of_the_goal_question(seed)
    assert act is not None, seed
    assert act.actor == "p_npc_089" and act.via == "off_katepano", f"the chooser did not name the empire's seat: {act.via!r}"
    assert world_q.holder_faction_of(w, "set_s_001") == "fac_valorsmark" and world_q.mustered(w, "set_s_001", "fac_valorsmark")
    records = []
    real = wrapper.field_input
    wrapper.field_input = lambda *a, **k: records.append(real(*a, **k)) or records[-1]
    try:
        events = _fold_one(w, act)
    finally:
        wrapper.field_input = real
    kinds = [e.kind for e in events]
    assert "march.declared" in kinds and "field.unopposed" not in kinds, kinds
    assert len(records) == 1, f"the mass-battle entry was reached {len(records)} times, not once: {kinds}"
    assert records[0].territory == "T3" and records[0].origin == FOREIGN_CAST[EMPIRE]["territory"]["code"], records[0]


@pytest.mark.stretches(1)
def test_the_witness_seed_reaches_the_seam_in_a_full_one_season_run_too():
    """The fold above takes the chosen act in isolation. H-233 records seeds whose same march folds to the seam alone
    and arrives `field.unopposed` in the full run, so a witness is not honest until a whole season (here of one stretch) is run:
    `aperture.instrumented_season` (the realm section's own instrument, the unrestricted chooser throughout) on each
    witness seed (`_witness_seeds`) reaches `mass_battle.field_input` at least once, from the empire's root or on a field she fought on her own march from ground an earlier one reached. The
    Katepano is told of the capital first (`_told_of_the_capital`, REM-27)."""
    witnesses = _witness_seeds()
    assert len(witnesses) == _WITNESS_COUNT, "fewer than two seeds in 0-79 are witnesses (see the test above)"
    for seed in witnesses:
        _the_witness_seed_reaches_the_seam_in_a_full_season(seed)


def _the_witness_seed_reaches_the_seam_in_a_full_season(seed):
    from engine.season.harness import aperture
    w = _man_the_passes(_under_arms(_told_of_the_capital(build_realm(seed, foreign=True))))
    records = []
    real = wrapper.field_input
    wrapper.field_input = lambda *a, **k: records.append(real(*a, **k)) or records[-1]
    try:
        run = aperture.instrumented_season(w, 1)
    finally:
        wrapper.field_input = real
    assert run["attempted"]["p_npc_089"].get("march", 0) >= 1, run["attempted"]["p_npc_089"]
    # HER ENTRY: from the empire's root, or -- where her host has already marched into the realm (seed 0 since #737) -- the field she fought on her own march, from ground an earlier march of hers reached
    code = lambda rung: (world_q.enclosing_territory(w, rung) or "").removeprefix("terr_")
    hers = [(e.kind, a.payload["subject"]) for e in w.log if (a := causing_act(w, e)) and a.actor == KATEPANO and a.verb == "march"]
    fought = {code(at) for kind, at in hers if kind in ("field.won", "field.lost")}
    reached = {code(at) for kind, at in hers if kind == "army.arrived"}
    assert any(r.origin == FOREIGN_CAST[EMPIRE]["territory"]["code"] or (r.origin in reached and r.territory in fought) for r in records), (
        f"witness seed {seed} does not reach the seam in a full season ({len(records)} entries; hers: {hers})")


# ---------------------------------------------------------------------------------------------- (e)

# The guard reading is IN-60's Query, `world_q.guard_weight` (`test_in60_guard_weight.py` holds its falsifiers).

def test_the_control_arm_seats_no_guard_and_reads_zero_at_every_hearth():
    # ED-IN-0317: `guards` now defaults to True, so the no-guard control arm is asked for by name (the `control` fixture stays
    # `foreign=False` alone: its other tests compare it with the `foreign` fixture, which carries the shipped guards).
    off = build_realm(0, foreign=False, guards=False)
    assert not [p for p in off.persons if p.startswith(COHORT_PREFIX + "guard_")]
    assert all(world_q.guard_weight(off, r) == 0 for r in off.rungs if off.rungs[r].kind == "hearth")


def test_a_guard_stands_where_each_principal_is_and_the_king_is_guarded_harder_than_a_duke(guarded):
    w = guarded
    home = world_q.home_of(w)
    by_seat = {row["seat"]: row["weight"] for row in guard_rows()}
    assert set(by_seat) == {"off_king", "off_duchess_hafenmark", "off_duke_varfell"}
    authored = w._office_census["authored"]
    reads = {}
    for seat, wt in by_seat.items():
        holder = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == authored[seat])
        reads[seat] = world_q.guard_weight(w, home[holder])
        assert reads[seat] == wt > 1, (seat, reads[seat], wt)
    assert reads["off_king"] > reads["off_duchess_hafenmark"] and reads["off_king"] > reads["off_duke_varfell"], reads
    # An ordinary rung - the inn a sworn Crown obligee lives at - reads 0 with no principal present: the
    # Grand Master (NPC-070, the throne's named obligee) is sworn to the King, and lives apart from him.
    gm_home = home["p_npc_070"]
    assert home["p_npc_020"] != gm_home and world_q.guard_weight(w, gm_home) == 0
    # v19 OFFICIALS: she holds a seat, so she is no guard anywhere; a sworn man who holds none shows it is the principal's absence that reads 0
    w.add_tenure(Tenure("t_in36_apart", "p_npc_001", "off_king", "oblige", 0))
    assert home["p_npc_001"] != home["p_npc_020"] and world_q.guard_weight(w, home["p_npc_001"]) == 0
    # the guard is a cohort (S9) and holds no title and no commitment
    for pid in (p for p in w.persons if p.startswith(COHORT_PREFIX + "guard_")):
        assert w.persons[pid].weight > 1 and not [t for t in w.tenures if t.subject == pid and t.kind in ("hold", "commit")]


def test_the_shipped_default_seats_the_guards():
    """ED-IN-0317: `build_realm(0)` with no argument is the guards arm, byte for byte, and the control arm is only reached by
    `guards=False`. FALSIFIER: the two worlds hash differently, so a default that silently reverted would fail here; the guards arm's
    own readings (the cohorts, their oaths, the King's `guard_weight`) are `guarded`'s tests above."""
    assert build_realm(0).content_hash() == build_realm(0, guards=True).content_hash() != build_realm(0, guards=False).content_hash()


def test_ending_the_guards_oblige_drops_the_reading_with_no_other_write():
    w = build_realm(0, guards=True)
    holder = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == w._office_census["authored"]["off_king"])
    rung = world_q.home_of(w)[holder]
    before = world_q.guard_weight(w, rung)
    assert before == {r["seat"]: r["weight"] for r in guard_rows()}["off_king"]
    for t in w.tenures:
        if t.kind == "oblige" and t.subject == f"{COHORT_PREFIX}guard_off_king":
            t.until = w.tick
    assert world_q.guard_weight(w, rung) == 0, "the guard's live oblige edge is what the definition reads; closing it must drop the read"


def test_guard_rows_refuse_what_they_cannot_read():
    from engine.season.gaps import Forbidden, Unspecified
    with pytest.raises(Unspecified):
        guard_rows("guards: []\n")
    with pytest.raises(Forbidden):
        guard_rows("guards:\n- {seat: off_king, weight: 1}\n")
    with pytest.raises(Unspecified):
        guard_rows("guards:\n- {seat: off_nowhere, weight: 2}\n")
    with pytest.raises(Unspecified):
        guard_rows("guards:\n- {seat: off_king, weight: 2}\n- {seat: off_king, weight: 3}\n")


def test_a_march_turned_to_a_pass_leaves_the_town_aimed_at_to_be_marched_on():
    """game-state. What is remembered as done is the march on the pass, not the one first named, so the capital is not barred for the rest of the season."""
    w = build_realm(0)
    d = SeasonDriver(w)
    _war(w, d, "fac_altonia", "fac_valorsmark")
    _under_arms(w)
    d.season(lambda p, v, s, ask: [Act("in36_onward", KATEPANO, "march", payload={"subject": CAPITAL}, via="off_katepano", day=1)] if p.id == KATEPANO and d.lap == 0 else [], None, contest_max_depth=2)
    assert any(e.kind == "march.declared" for e in w.log)
    assert opportunity_key("march", CAPITAL, {"subject": CAPITAL}) not in d._realised.get(KATEPANO, set())

