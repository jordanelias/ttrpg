"""v9 IN-12 step 11 -- `raze` (#453 §9.2, §10.4 step 11): the closer of `H-166` limit 3, licensed by
OCCUPATION (the exercised seat's faction `mustered` at a settlement another faction holds -- the read
`loop/effects_information.py::_seize_rung` inlines, copied into `loop/effects_founding.py::_eff_raze`).

The entry's falsifier, verbatim: *"`w.rungs` shrinks; a `raze` where the seat has no army is refused"*.
Every test drives the act through the REAL fold (`SeasonDriver.resolve`, the gate, the cascade) on
`build_realm(0)`; the occupation is made by a real `march` (`army.arrived`), never planted. Each claim
has a control one change away (no march, so no army), so the cause is the occupation and nothing else.

What is pinned AS IT READS, not as a design (`hole_register.yaml` H-228): the cascade is Layer 1's and
nothing else (`architecture/meta/04_CODE_ARCHITECTURE.md` §B.8), so what stood in the razed town is left
placeless (the Site half closed at B22.31: a razed town's Sites end with it). Those assertions redden when H-228 closes.
"""

from engine.season import epistemic as EP
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import populated as POP
from engine.season.boot.realm import build_realm
from engine.season.seam.contest import Resolution
from engine.season.harness.scenarios import roads_end
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.state import gate as G
from engine.season.state.carriers import Act, Tenure
import pytest
from ._march_road import comes_up

pytestmark = pytest.mark.flat_fold

CROWN = "fac_valorsmark"
TOWN = "set_s_016"            # Hafenmark-held; no Crown member stands there at build
ACTOR, SEAT = "p_npc_036", "off_royal_marshal"   # a Crown seat granted `dispatch` (the Spymaster's grant is `issue` alone, B21.03); his army stands at `set_s_001`
ORIGIN = "set_s_001"          # the Crown town the army marches from (the Marshal's home)
DEST = "set_s_002"            # a settlement with room for the razed town's cohort (`set_s_001` is full)


def _fold(w, act, encounter=False):
    """Fold ONE act through the real driver's RESOLVE (and ENCOUNTER, for a `march`), into `w.log`."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    depth = w.fixtures.get("contest_max_depth")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], depth)
    if encounter:
        out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
        out = out + comes_up(w, d, depth)
    w.log.extend(out)
    return [e.kind for e in out]


def _raze(w, target=TOWN, act_id="rz1", actor=ACTOR, via=SEAT, band="Success"):
    """ONE `raze` folded at a PLANTED band (B22.31: the row is drawn, so a fold through the draw would read the draw and not the licence these tests state)."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id=act_id, actor=actor, verb="raze", payload={"subject": target}, via=via), Resolution(band, {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _occupy(w, town=TOWN):
    """The Crown's army marches on `town` through the real fold and ARRIVES (`Unopposed`: no Hafenmark
    member defends it) -- occupation made by the verb that makes it, not planted."""
    kinds = _fold(w, Act(id="m1", actor=ACTOR, verb="march", payload={"subject": town}, via=SEAT),
                  encounter=True)
    assert "army.arrived" in kinds, kinds
    assert world_q.mustered(w, town, CROWN), "the Crown does not stand there"
    assert world_q.holder_faction_of(w, town) == "fac_hafenmark", "an arrival wrote a title (R-6)"
    return w


def test_in12_11_a_raze_where_the_seat_has_no_army_is_refused():
    """THE ENTRY'S SECOND FALSIFIER: no march, so the Crown is not `mustered` at the Hafenmark town --
    the same act, actor and seat is `raze.refused`, `w.rungs` is unmoved and the town stands. Its
    CONTROL is the next test (one change: the march)."""
    w = build_realm(0)
    assert world_q.mustered(w, TOWN, CROWN) == [], "fixture: the Crown already stands there"
    n = len(w.rungs)
    assert _raze(w) == ["raze.refused"]
    assert len(w.rungs) == n and TOWN in w.rungs
    assert "rung.razed" not in [e.kind for e in w.log]


def test_in12_11_an_occupied_settlement_is_razed_and_w_rungs_shrinks():
    """THE ENTRY'S FIRST FALSIFIER, `H-166` limit 3's: after the Crown's army arrives, the SAME act is
    `rung.razed` -- the town leaves `w.rungs` (one fewer), the Event is in `w.log` naming it, and no live
    Tenure names it any more."""
    w = _occupy(build_realm(0))
    n = len(w.rungs)
    assert _raze(w) == ["rung.razed", "site.razed"]
    assert len(w.rungs) == n - 1 and TOWN not in w.rungs
    razed = [e for e in w.log if e.kind == "rung.razed"]
    assert len(razed) == 1 and any(c.subject == TOWN for c in razed[0].changes), razed
    assert not [t for t in w.tenures if t.live and TOWN in (t.subject, t.object)]


def test_in12_11_every_closed_edge_is_admitted_under_the_cascade_and_nothing_opens(monkeypatch):
    """THE WRITE IS LAYER 1's CASCADE AND NOTHING ELSE (`04_CODE_ARCHITECTURE.md` §B.8): every Tenure
    the razing changes is a CLOSURE of an edge naming the town, none opened, each admitted by the gate:
    the RAZER'S OWN `contain` there under `T-m` (asked first: an owner closing his own edge), every
    other under `cascade` (the Rung is in the write's `gone`)."""
    w = _occupy(build_realm(0))
    naming = {t.id: t.subject for t in w.tenures if t.live and TOWN in (t.subject, t.object)}
    assert len(naming) >= 3, "fixture: the town carries its own contain and what stands in it"
    assert ACTOR in naming.values(), "fixture: the razer's army stands in the town"
    seen = []
    real = G.tenure_write_basis

    def spy(*args, **kw):
        out = real(*args, **kw)
        seen.append((args[1].id, args[2] is None, out))
        return out
    monkeypatch.setattr(G, "tenure_write_basis", spy)
    assert _raze(w) == ["rung.razed", "site.razed"]
    assert {tid for tid, _, _ in seen} == set(naming), seen
    assert not any(opened for _, opened, _ in seen), seen
    assert all(basis == (G.T_M if naming[tid] == ACTOR else G.CASCADE) for tid, _, basis in seen), seen


def test_in12_11_each_decline_of_the_occupation_read_is_refused():
    """`_eff_raze`'s declines, each one change from the admitted razing above (the Crown's army stands
    under each place, the same seat and actor): the TERRITORY above the occupied town (the Crown is
    mustered under it and Hafenmark holds it -- only the kind test refuses; so the territory set
    `rosters.yaml: endings.peninsular_sovereignty` selects is never shrunk by a razing), and the
    Crown's OWN town its army marched from (`set_s_014`: mustered, but nothing foreign to raze). Each
    is `raze.refused` and the place stands."""
    w = build_realm(0)
    assert world_q.holder_faction_of(w, ORIGIN) == CROWN and world_q.mustered(w, ORIGIN, CROWN)
    assert _raze(w, ORIGIN, act_id="rz_own") == ["raze.refused"]
    assert ORIGIN in w.rungs
    _occupy(w)
    assert w.rungs["terr_T7"].kind == "territory" and world_q.mustered(w, "terr_T7", CROWN)
    assert world_q.holder_faction_of(w, "terr_T7") == "fac_hafenmark"
    territories = sum(1 for r in w.rungs.values() if r.kind == "territory")
    assert _raze(w, "terr_T7", act_id="rz_terr") == ["raze.refused"]
    assert sum(1 for r in w.rungs.values() if r.kind == "territory") == territories


def test_in12_11_a_place_nobody_holds_is_not_razed():
    """`_eff_raze`'s `holder is None` decline (H-166: who holds an unheld place is unruled), ONE change
    from the admitted razing: the town is occupied by the real march, and every live `hold` on its
    ancestry is then closed (`holder_faction_of` is `None`) while the Crown still stands there --
    `raze.refused` and the town stands. MUTATION, run 2026-10-22: `holder is None or` deleted from
    `_eff_raze` -> RED (`['rung.razed']`), restored -> GREEN. (The `mine is None` decline has no such test: an Office
    without a faction is refused at construction (H-99, `data/rosters.py`), and forced past it by
    attribute the next clause's `mustered(w, rid, None)` is empty and declines anyway -- the clause
    is never the sole cause, so a test of it could not observe its removal.)"""
    w = _occupy(build_realm(0))
    chain = set(world_q.ancestry(w, TOWN)) | {TOWN}
    for t in w.tenures:
        if t.live and t.kind == "hold" and t.object in chain:
            t.until = w.tick
    assert world_q.holder_faction_of(w, TOWN) is None
    assert world_q.mustered(w, TOWN, CROWN) and G.seat_faction(w, SEAT) == CROWN
    assert _raze(w) == ["raze.refused"]
    assert TOWN in w.rungs


def test_in12_11_somebody_learns_of_the_razing():
    """A razing is WITNESSED: the real WITNESS barrier (`SeasonDriver.witness`, the shipped fan-out
    mode) over the `rung.razed` Event leaves a `rung.razed` claim in some living person's ledger. The
    Event is handed to WITNESS directly because a season run after the fold fans only its own Events.
    POSITIVE CONTROL, same world: before the razing the march's `army.arrived` (act-caused, placed at
    the town) has observers, so an empty fan here would be the razing's, not the instrument's.
    ⚠ The razer's own `contain` closes in the razing write, so `event_place` is `None` and the
    co-located channel admits nobody; `witness_key` admits the razer and those whose location it closed."""
    w = _occupy(build_realm(0))
    mode = w.fixtures.get("fan_out_mode")
    arrived = [e for e in w.log if e.kind == "army.arrived"][-1]
    w.discard_caches()
    assert EP.observers_for(w, arrived, mode, list(w.persons)), "CONTROL: the arrival fans to nobody"
    assert _raze(w) == ["rung.razed", "site.razed"]
    ev, = [e for e in w.log if e.kind == "rung.razed"]
    SeasonDriver(w).witness(mint_token(w, WriteClass.INTERIOR), [ev])
    knowers = [p.id for p in w.persons.values() if any(c.predicate == ev.kind for c in p.ledger)]
    assert knowers, "nobody's ledger holds a claim about the razing"


def test_in12_11_h228_what_stood_in_the_town_is_left_placeless_pinned_as_it_reads():
    """H-228, PINNED AS IT READS (#453's own recorded GAP): the cascade closes the `contain` of what stood
    in the town and re-homes nothing -- the town's cohort is placeless, its quarters are roots, the
    occupying army stands nowhere. (Its Sites end with it since B22.31: the Site half of H-228 is closed.) Each
    assertion reddens when H-228 closes. And THE SEASON RUNS ON: one season through `populated.run`
    after the razing completes without a raise (the world survives the dangling references)."""
    w = _occupy(build_realm(0))
    cohort, quarter = f"cohort_{TOWN}", "q_s_016_market_quarter"
    army = world_q.mustered(w, TOWN, CROWN)
    sites = sorted(s.id for s in w.sites.values() if s.rung == TOWN)
    assert sites and army
    assert _raze(w) == ["rung.razed", "site.razed"]
    homes = world_q.home_of(w)
    assert world_q.place_of(w, cohort) is None and homes.get(cohort) is None
    assert all(homes.get(p) is None for p in army), [(p, homes.get(p)) for p in army]
    assert not any(t.live and t.kind == "contain" and t.subject == quarter for t in w.tenures)
    assert quarter in w.rungs
    assert not [s for s in w.sites.values() if s.rung == TOWN], "B22.31 closed H-228's Site half: the razed town's Sites end with it"
    POP.run(seasons=1, seed=0, w=w)
    assert TOWN not in w.rungs


# ---- Jordan 2026-12-24 (verb design change 21 (a), (b)): the razed may set out, and learn their place was destroyed ------------------------------------------------

def test_a_razed_resident_may_set_out_for_another_place():
    """A person with no location has no path by the ladder; he may set out for any rung all the same. The migration is folded at a planted band, so what is read
    is the row's admission and not the draw. CONTROL: a person who has a location and no `contain` path is still refused one (a Rung he is not under)."""
    w = _occupy(build_realm(0))
    cohort = f"cohort_{TOWN}"
    assert _raze(w) == ["rung.razed", "site.razed"]
    assert world_q.place_of(w, cohort) is None
    assert world_q.WorldReader(w, cohort).read(cohort, f"contain.path:{DEST}") is True
    # and the commander who arrived and razed in one season: home's `contain`, home's again (v17 M.D7: the day his army comes up he stands where he set out from) and the town's ended together, and the town was the latest
    ended = [t for t in w.persons[ACTOR].tenures if t.kind == "contain"]
    assert len({t.until for t in ended}) == 1 and ended[0].object in w.rungs and [t.object for t in ended] == [ended[0].object] * 2 + [TOWN], ended
    assert world_q.WorldReader(w, ACTOR).read(ACTOR, f"contain.path:{DEST}") is True
    d = SeasonDriver(w)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="mg1", actor=cohort, verb="migrate", payload={"to": DEST}), Resolution("Success", {}))
    assert [e.kind for e in out] == ["travel.set_out"]
    assert [e.kind for e in roads_end(w, d)] == ["residence.changed"] and world_q.place_of(w, cohort) == DEST


def test_no_location_without_a_destroyed_place_is_no_licence_to_set_out():
    """A person whose `contain` ended on a rung that still stands (as a traveller between places would) has no location and may not set out for anywhere."""
    w = build_realm(0)
    cohort = f"cohort_{TOWN}"
    for t in w.persons[cohort].tenures:
        if t.kind == "contain":
            t.until = w.tick
    assert world_q.place_of(w, cohort) is None and TOWN in w.rungs
    assert world_q.WorldReader(w, cohort).read(cohort, f"contain.path:{DEST}") is not True


@pytest.mark.parametrize("gone_since", [False, True])
def test_a_razed_resident_learns_their_place_was_destroyed(gone_since):
    """The razing closes the `contain` of what stood in the town, so they are placed nowhere the co-located channel reaches. WITNESS still tells them: the Event
    closed their own location, and tells them though they have set out for another town by the time it runs (v17 M.C). CONTROL: a person elsewhere in the realm, on no other channel, is not told."""
    w = _occupy(build_realm(0))
    cohort = f"cohort_{TOWN}"
    assert _raze(w) == ["rung.razed", "site.razed"]
    ev, = [e for e in w.log if e.kind == "rung.razed"]
    d = SeasonDriver(w)
    if gone_since:
        ev.day = 5
        d.keep_day(5)
        w.add_tenure(Tenure("t_set_out", cohort, ORIGIN, "contain", since=w.tick))
    d.witness(mint_token(w, WriteClass.INTERIOR), [ev])
    assert any(c.predicate == ev.kind and c.subject == TOWN for c in w.persons[cohort].ledger)
    assert not any(c.predicate == ev.kind for c in w.persons[f"cohort_{ORIGIN}"].ledger)


# ---- v17 S3d: a razing ends an occupation, it does not unmake it ----------------------------------------------------------------

@pytest.mark.parametrize("taken_first", [False, True])
def test_a_razing_ends_the_occupation_and_leaves_it_on_the_record(taken_first):
    """The army arrives (the occupation opens), the town is razed: the trouble stays listed, between the same two, closed by the razing in its
    season -- also where the army took the town before razing it (there the taking closes it). CONTROL: before the razing it stands (or, taken, is
    already over), so the row is not the razing's own making."""
    w = _occupy(build_realm(0))

    def occupations():
        return [t for t in world_q.troubles(w) if t.kind == "occupation" and t.place == TOWN]

    if taken_first:
        w.step, w.frozen = Step.RESOLVE, False
        w.log.extend(SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), Act(id="sz1", actor=ACTOR, verb="seize_place", payload={"subject": TOWN}, via=SEAT),
                                           Resolution("Success", {})))
        assert world_q.holder_faction_of(w, TOWN) == CROWN, "fixture: the taking was refused"
    before, = occupations()
    assert (before.closed is None) is not taken_first
    w.tick = 3
    assert _raze(w)[0] == "rung.razed"
    after, = occupations()
    assert after.sides == before.sides == (CROWN, "fac_hafenmark") and after.opened == before.opened
    assert after.closed == (before.closed if taken_first else [e.id for e in w.log if e.kind == "rung.razed"][0])
    assert after.closed_season == (before.closed_season if taken_first else 3)
