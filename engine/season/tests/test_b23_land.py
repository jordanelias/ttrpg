"""B23.05 (U5d-LAND edits 3-4, D5-D7; A-68, A-70, A-76): leave is not occupation, and an unopposed entry onto held land is read by one draw.

The occupation is made by a real `march` (`test_in12_raze._occupy`'s act: the Crown's army arrives unopposed at the Hafenmark town). The covenant, its two
commits and the release are real folds; the realm bench's determination is planted as the fold logs one (`test_cr89_clocks._sit`'s shape). Lane: the
faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from ._commit_helpers import commits_at                   # B28.08: a planted `commit` folds at Success (it is drawn)
from engine.season.queries import world_q
from engine.season.state.carriers import Act, Event, Proposition, Tenure

from .test_b23_04_seize_place import _copy, _planted
from ._dispatch_realm import armyless_fixtures
from .test_in12_raze import ACTOR, CROWN, SEAT, TOWN, _occupy
from .test_march import _fold_one, _patch_won, _station

HAFENMARK = "fac_hafenmark"
DUCHESS, DUCHY_SEAT = "p_npc_050", "off_duchess_hafenmark"     # the Hafenmark seat granting `issue`: she grants the leave
KING_SEAT = "off_king"                                          # scoped on the realm rung, granted `determine`; its bench there is four


def _fold(w, act):
    """ONE act through the real RESOLVE, the act in the act store so its Events' causes resolve."""
    w.step, w.frozen = Step.RESOLVE, False
    a = w.acts.append(act)
    with commits_at():                                   # B28.08: `commit` is drawn; a planted commit is plumbing here, so it folds at Success
        out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [a], w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return [e.kind for e in out]


def _march(w, act_id="m1"):
    """The Crown's unopposed march on the Hafenmark town, through RESOLVE and ENCOUNTER; the arrival Event."""
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    a = w.acts.append(Act(id=act_id, actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))
    depth = w.fixtures.get("contest_max_depth")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    return next(e for e in out if e.kind == "army.arrived")


def test_a_faction_present_under_a_live_covenant_does_not_occupy():
    """game-state. Arm (f): the Crown's army stands in the Hafenmark town (an aggression at seed 0, so it occupies); the Duchess covenants passage
    to its marshal and both commit -- the Crown is present by leave, does not occupy, and `seize_place` is refused; the marshal releases, the
    covenant closes, and the same act at the same band seizes the town. CONTROL: before the covenant the licence is the Crown's."""
    w = _occupy(build_realm(0))
    assert world_q.occupies(w, TOWN, CROWN) and world_q.occupying_faction(w, SEAT, TOWN) == CROWN
    w.propositions["prop:pass"] = Proposition(id="prop:pass", mood="OUGHT", subject=CROWN, predicate="passage", value=TOWN, when=w.tick)
    assert _fold(w, Act(id="cv1", actor=DUCHESS, verb="covenant", via=DUCHY_SEAT, payload={"subject": "prop:pass", "to": ACTOR})) == ["covenant.offered"]
    assert not world_q.passage_granted(w, CROWN, HAFENMARK, TOWN), "an offer nobody has accepted is no leave"
    assert _fold(w, Act(id="c1", actor=DUCHESS, verb="commit", payload={"subject": "prop:pass"})) == ["commitment.refused"]      # BONDS/2: the covenant already bound its maker
    assert _fold(w, Act(id="c2", actor=ACTOR, verb="commit", payload={"subject": "prop:pass"})) == ["commitment.made"]
    assert world_q.passage_granted(w, CROWN, HAFENMARK, TOWN)
    assert world_q.mustered(w, TOWN, CROWN) and not world_q.occupies(w, TOWN, CROWN), "a guest by leave occupies"
    assert world_q.occupying_faction(w, SEAT, TOWN) is None
    assert _planted(_copy(w), "Success") == ["seize.unauthorized"], "a guest by leave was admitted to seize"
    assert "commitment.ended" in _fold(w, Act(id="r1", actor=ACTOR, verb="release", payload={"subject": "prop:pass"}))
    assert not world_q.passage_granted(w, CROWN, HAFENMARK, TOWN) and world_q.occupies(w, TOWN, CROWN)
    assert _planted(w, "Success") == ["rung.seized"] and world_q.holder_faction_of(w, TOWN) == CROWN


def test_entry_draw_off_writes_no_ending_and_every_entry_occupies():
    """game-state. Arm (i), the control, and D6's draw. One unopposed entry on the Hafenmark town at world seeds 0-39. `entry_draw: off`: no Event of
    the march carries an ending (`Event.ending` enters `World.content_hash` only where non-empty, so the log's bytes are today's) and every entry
    occupies and licenses `seize`, today's behaviour. `on` (shipped): every arrival carries one reading, both readings land, an aggression occupies and
    licenses, a trespass does neither while the army stands there. Pinning the band at Success makes the spread assertion red."""
    base = build_realm(0)
    readings = set()
    for seed in range(40):
        off = _copy(base)
        off.world_seed = seed
        off.fixtures = off.fixtures.sweep("entry_draw", "off")
        _march(off)
        assert all(e.ending == () for e in off.log if e.causes and e.causes[0] == "m1"), seed
        assert world_q.occupies(off, TOWN, CROWN) and world_q.occupying_faction(off, SEAT, TOWN) == CROWN, seed
        on = _copy(base)
        on.world_seed = seed
        arrived = _march(on)
        reading = world_q.entry_reading(on, TOWN, CROWN)
        assert reading in (world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS) and dict(arrived.ending)[world_q.ENTRY_TAG] == reading, seed
        assert world_q.mustered(on, TOWN, CROWN), "the army arrives either way"
        aggression = reading == world_q.ENTRY_AGGRESSION
        assert world_q.occupies(on, TOWN, CROWN) == aggression, (seed, reading)
        assert (world_q.occupying_faction(on, SEAT, TOWN) == CROWN) == aggression, (seed, reading)
        readings.add(reading)
    assert readings == {world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS}, readings


def test_parliament_sits_reads_a_realm_bench_determined_within_the_year():
    """game-state. D7 (A-76 (B), the `bench` stand-in): no determination, no parliament; a matter determined this season through the King's seat (scoped
    on the realm, a bench of four) sits it, under either reading; CONTROLS, each one change: the same determination through a seat not on the realm,
    one a year old, and a quorum above the bench's size, each read False."""
    def sat(via, tick_back=0, quorum=None, reading="bench"):
        w = build_realm(0)
        w.tick = 8
        if quorum is not None:
            w.fixtures = w.fixtures.sweep("bench_quorum", quorum)
        w.fixtures = w.fixtures.sweep("parliament_reading", reading)
        assert not world_q.parliament_sits(w)
        a = Act("a_det", world_q.hold_force(w, via).subject, "determine", payload={"subject": "p_npc_036"}, via=via)
        w.acts.append(a)
        w.log.append(Event("ev_det", "matter.determined", [], [a.id], w.tick - tick_back))
        return world_q.parliament_sits(w)

    assert sat(KING_SEAT) and sat(KING_SEAT, reading="body")
    assert sat(KING_SEAT, tick_back=3), "a determination within the year (four seasons, this one included)"
    assert not sat(KING_SEAT, tick_back=4), "a determination a year old sits nothing"
    assert not sat(DUCHY_SEAT), "a duchy's bench is no realm bench"
    assert len(set(world_q.judging_set(build_realm(0), "r_valoria"))) == 4
    assert not sat(KING_SEAT, quorum=5), "a bench below quorum is not working"


def _trespassed():
    """The first world seed (0-39) whose unopposed entry on the Hafenmark town reads as a trespass: the Crown stands there and does not occupy it."""
    base = build_realm(0)
    for seed in range(40):
        w = _copy(base)
        w.world_seed = seed
        _march(w)
        if world_q.entry_reading(w, TOWN, CROWN) == world_q.ENTRY_TRESPASS:
            break
    assert world_q.mustered(w, TOWN, CROWN) and not world_q.occupies(w, TOWN, CROWN)
    return w


def test_a_won_field_where_the_army_stands_clears_an_older_trespass(monkeypatch):
    """game-state. The Crown's army stands in the Hafenmark town on a trespass reading (no occupation). A Hafenmark defender is stationed there and the
    marshal marches on the town again; the field is won by an army that makes no journey, so the fold publishes `field.won` and no `army.arrived`. The
    won field reads no trespass: the Crown occupies the town and holds the licence. CONTROL: before the field it did neither."""
    w = _trespassed()
    assert world_q.occupying_faction(w, SEAT, TOWN) is None
    _station(w, [DUCHESS], TOWN, "t_f1_def")
    _patch_won(monkeypatch)
    w.tick += 1                                          # the next season: one march a season into a territory (`march_cap_per_territory`)
    a = w.acts.append(Act(id="m2", actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))
    out = _fold_one(w, a)
    w.log.extend(out)
    kinds = [e.kind for e in out if e.causes and e.causes[0] == "m2"]
    assert "field.won" in kinds and "army.arrived" not in kinds, kinds
    assert world_q.entry_reading(w, TOWN, CROWN) is None
    assert world_q.occupies(w, TOWN, CROWN) and world_q.occupying_faction(w, SEAT, TOWN) == CROWN


def test_a_trespass_reading_does_not_count_against_a_new_holder():
    """game-state. The Crown's army stands in the Hafenmark town on a trespass reading, drawn against Hafenmark. The territory it is held through passes
    to a Church person: the trespass was read against the old holder, so the Crown now occupies the town against the new one. CONTROL: before the
    title moved, it did not."""
    w = _trespassed()
    held = world_q.governing_hold(w, TOWN)
    held.until = w.tick
    w.add_tenure(Tenure("t_f1_church", "p_npc_004", held.object, "hold", w.tick))
    assert world_q.holder_faction_of(w, TOWN) == "fac_church_of_solmund"
    assert world_q.occupies(w, TOWN, CROWN)


def test_an_entry_under_the_holders_leave_takes_no_draw():
    """game-state. The Duchess's passage covenant for the Crown is in force BEFORE the marshal marches on the Hafenmark town: the army arrives, its
    arrival carries no entry reading, and the Crown, there by leave, does not occupy. CONTROL: the same march with no covenant carries a reading."""
    control = build_realm(0)
    assert world_q.ENTRY_TAG in dict(_march(control).ending)
    w = build_realm(0)
    w.propositions["prop:pass"] = Proposition(id="prop:pass", mood="OUGHT", subject=CROWN, predicate="passage", value=TOWN, when=w.tick)
    _fold(w, Act(id="cv1", actor=DUCHESS, verb="covenant", via=DUCHY_SEAT, payload={"subject": "prop:pass", "to": ACTOR}))
    _fold(w, Act(id="c1", actor=DUCHESS, verb="commit", payload={"subject": "prop:pass"}))
    _fold(w, Act(id="c2", actor=ACTOR, verb="commit", payload={"subject": "prop:pass"}))
    assert world_q.passage_granted(w, CROWN, HAFENMARK, TOWN)
    arrived = _march(w)
    assert arrived.ending == () and world_q.entry_reading(w, TOWN, CROWN) is None
    assert world_q.mustered(w, TOWN, CROWN) and not world_q.occupies(w, TOWN, CROWN)


def test_an_open_strand_and_a_war_raise_the_entry_draws_aggression_count(monkeypatch):
    """game-state. D6's levels, read off the draw (H-1301). TREATED: the marshal declares war on Hafenmark and wins a field over the Duchess at the
    Hafenmark town, which opens one strife strand naming both factions and keeps it open (the war); CONTROL: the same realm with neither. For 40 act ids the
    entry draw onto the town (`entry_ending`, the one reader `_eff_march` calls) carries the `strands` and `war` levels on the treated world and neither on
    the control, and reads aggression strictly more often on the treated world. BOTH REALMS ARE ARMYLESS (B22.33): the premise is a field over the Duchess, and with Hafenmark's army mustered its levy cohort fights
    in her place; a cohort is committed to no faction, so that field's strand names no Hafenmark party."""
    treated = build_realm(0, fixtures=armyless_fixtures())
    assert _fold(treated, Act(id="d1", actor=ACTOR, verb="declare", payload={"subject": HAFENMARK}, via=SEAT)) == ["war.declared"]
    _station(treated, [DUCHESS], TOWN, "t_f8_def")
    _patch_won(monkeypatch)
    treated.log.extend(_fold_one(treated, treated.acts.append(Act(id="m0", actor=ACTOR, verb="march", payload={"subject": TOWN}, via=SEAT))))
    assert world_q.open_strands_between(treated, CROWN, HAFENMARK) == 1 and world_q.at_war(treated, CROWN, HAFENMARK)
    control = build_realm(0, fixtures=armyless_fixtures())
    assert world_q.open_strands_between(control, CROWN, HAFENMARK) == 0 and not world_q.at_war(control, CROWN, HAFENMARK)
    lv = treated.fixtures.get("entry_draw_levels")
    counts = {"treated": 0, "control": 0}
    for i in range(40):
        for name, w in (("treated", treated), ("control", control)):
            ending = dict(world_q.entry_ending(w, f"e{i}", ACTOR, TOWN, CROWN, HAFENMARK))
            levels = dict(ending["levels"])
            assert (levels["strands"], levels["war"]) == ((lv["strands"], lv["war"]) if name == "treated" else (0, 0)), (name, levels)
            counts[name] += ending[world_q.ENTRY_TAG] == world_q.ENTRY_AGGRESSION
    assert counts["treated"] > counts["control"], counts


OWN_TOWN, UNHELD_TOWN = "set_s_007", "set_s_037"     # a Crown-held settlement and one nobody holds (build seed 0)


def _move(w, act_id="mv1", dest=TOWN, actor=ACTOR):
    """A `move` of `actor` to `dest` through RESOLVE (a journey needs no encounter); the Events it caused."""
    _fold(w, Act(id=act_id, actor=actor, verb="move", payload={"to": dest}))
    return [e for e in w.log if e.causes and e.causes[0] == act_id and e.kind.startswith("travel.")]


def _disarm(w, pid):
    """Strip every arms kind from the stores kit_of reads for `pid` (his holdings and his residence): he fights with the fist."""
    for rid in (*world_q.holdings_of(w, pid), world_q.lives_in(w.persons[pid])):
        w.rungs[rid].stores = {k: n for k, n in (w.rungs[rid].stores or {}).items() if k not in world_q.ARMS_KINDS}
    assert not world_q.bears_arms(w, pid)


def test_a_move_of_an_armed_man_into_held_land_takes_the_entry_draw():
    """game-state (F2: the draw belongs to the ARRIVAL, not the verb). The Crown's marshal, armed, `move`s to the Hafenmark town at world seeds 0-39. Where
    the journey arrives (`travel.moved`) the Event carries the entry reading, `entry_reading` reads it, and an aggression occupies and licenses `seize`
    while a trespass (a Failure of the draw among its bands) does neither: it keeps him out of occupation though he stands there. Both readings land.
    CONTROLS, each one change from the treated arrival: `entry_draw: off` (no ending, every entry occupies), a man who bears no arms, and a destination
    the Crown holds or nobody does: none carries a reading."""
    base = build_realm(0)
    readings, arrivals, arrived = set(), 0, {}
    for seed in range(40):
        w = _copy(base)
        w.world_seed = seed
        ev = _move(w)
        if [e.kind for e in ev] != ["travel.moved"]:
            continue                                     # the journey's own draw turned him back: no arrival, no entry
        arrivals += 1
        reading = world_q.entry_reading(w, TOWN, CROWN)
        assert reading in (world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS) and dict(ev[0].ending)[world_q.ENTRY_TAG] == reading, seed
        assert world_q.holder_faction_of(w, TOWN) == HAFENMARK and ACTOR in world_q.mustered(w, TOWN, CROWN), "he arrives either way"
        aggression = reading == world_q.ENTRY_AGGRESSION
        assert world_q.occupies(w, TOWN, CROWN) == aggression, (seed, reading)
        assert (world_q.occupying_faction(w, SEAT, TOWN) == CROWN) == aggression, (seed, reading)
        readings.add(reading)
        for name, control in (("off", lambda c: setattr(c, "fixtures", c.fixtures.sweep("entry_draw", "off"))),
                              ("unarmed", lambda c: _disarm(c, ACTOR))):
            c = _copy(base)
            c.world_seed = seed
            control(c)
            cev = _move(c)
            assert [e.kind for e in cev] == ["travel.moved"] and not any(world_q._tagged(e, world_q.ENTRY_TAG) for e in cev), (name, seed)
            assert world_q.entry_reading(c, TOWN, CROWN) is None and world_q.occupies(c, TOWN, CROWN), (name, seed)
        for dest in (OWN_TOWN, UNHELD_TOWN):
            c = _copy(base)
            c.world_seed = seed
            cev = _move(c, dest=dest)
            assert not any(world_q._tagged(e, world_q.ENTRY_TAG) for e in cev) and world_q.entry_reading(c, dest, CROWN) is None, (dest, seed)
            arrived[dest] = arrived.get(dest, 0) + (1 if [e.kind for e in cev] == ["travel.moved"] else 0)
    assert arrivals >= 10 and readings == {world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS}, (arrivals, readings)
    # the own-faction control must observe ARRIVALS, not turned-back moves; the unheld town is refused at admission for this mover at every seed (`arrived` reads 0 there), so
    # its no-draw reading is not evidence about an arrival and is kept only as the refusal's own control (a Failure/blocked move carries no reading)
    assert arrived.get(OWN_TOWN, 0) >= 5, ("the own-faction control must observe arrivals, not turned-back moves", arrived)

def test_the_realm_s_armies_hold_no_unit_past_the_ceiling_and_are_raised_to_peace_strength():
    """game-state (W6, v17 ARMY/1): across ten seeds the armies the world is made with hold no unit past `config.MAX_TROOPS_PER_UNIT`, also after the organising orders, and no cohort has
    more under arms than its peace strength, so a war has someone to recruit. THE FALSIFIER: one unit a kind, raised to full strength, puts a levy of 14,000 in one unit at seed 2."""
    from modules.mass_battle import armyrecord as A
    from modules.mass_battle.config import MAX_TROOPS_PER_UNIT
    from modules.mass_battle.troop_types.recruitment import under_arms_cap
    from engine.season.queries.inputs import ArmyCommand
    from engine.season.harness import army_presets as AP, military_menu as MM
    from engine.season.harness.flat_fold import flat_fold_fixtures
    checked = at_war = 0
    for seed in range(10):
        w = build_realm(seed)
        for rec in (r.subject_matter for r in w.records.values() if r.kind == "army"):
            sm = rec
            for c in {c for c, _t, _n in sm["trained"]} | {c for sf in sm["units"] for c, _n in sf["assigned"]}:
                assert sum(A.by_type(sm, c).values()) <= under_arms_cap(w.persons[c].weight) * A.FOOTING_SHARE["peace"], (seed, c)
            for _ in range(3):
                for op in ("form", "assign"):
                    sm = A.apply(ArmyCommand(sm, op, {}))
            for sf in (*rec["units"], *sm["units"]):
                assert sum(n for _c, n in sf["assigned"]) <= MAX_TROOPS_PER_UNIT, (seed, sm["faction"], sf["name"])
                checked += 1
        # the same armies at war strength, raised through the fold (flat: every order lands), where the ceiling binds
        w.fixtures = flat_fold_fixtures(w.fixtures)
        driver = SeasonDriver(w)
        for rid, r in [(i, r) for i, r in w.records.items() if r.kind == "army"]:
            who = world_q.hold_force(w, rid).subject
            for verb, payload in (("order_unit", {"footing": "war"}), ("recruit", {}), ("form_unit", {}), ("assign_troops", {})):
                AP._fold(w, driver, MM.act_for(w, who, verb, **payload))
            for sf in w.records[rid].subject_matter["units"]:
                held = sum(n for _c, n in sf["assigned"])
                assert held <= MAX_TROOPS_PER_UNIT, (seed, r.subject_matter["faction"], sf["name"], held)
                at_war += held > MAX_TROOPS_PER_UNIT // 2
    assert checked >= 10, "vacuous: no army holds a unit"
    assert at_war >= 1, "vacuous: no army at war strength fills a unit past half the ceiling"


def test_a_move_to_a_place_under_held_land_is_an_entry_onto_it():
    """game-state (F2, the terminal critique's reading): the draw is keyed on the place the man is sent to, and `occupies(TOWN)` reads `entry_reading(TOWN)`: a journey to a rung UNDER the
    held town (a hearth, a building) must be read as an entry onto the town, so a trespass there keeps him out of occupation exactly as one at the town's own id does."""
    base = build_realm(0)
    under = sorted(r for r in base.rungs if r != TOWN and TOWN in world_q.ancestry(base, r) and base.rungs[r].kind not in world_q.ARRIVAL_ONLY_KINDS)
    assert under, "the premise: the Hafenmark town holds a rung under it"
    dest, readings, arrivals = under[0], set(), 0
    for seed in range(40):
        w = _copy(base)
        w.world_seed = seed
        ev = _move(w, dest=dest)
        if [e.kind for e in ev] != ["travel.moved"]:
            continue
        arrivals += 1
        reading = world_q.entry_reading(w, TOWN, CROWN)
        assert reading in (world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS), (seed, dest, reading)
        assert world_q.occupies(w, TOWN, CROWN) == (reading == world_q.ENTRY_AGGRESSION), (seed, reading)
        readings.add(reading)
    assert arrivals >= 5 and readings == {world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS}, (arrivals, readings, dest)

