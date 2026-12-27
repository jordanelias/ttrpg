"""B21s.01 (CR-73) -- the strife instrument's SH reading: a natural shock is a LOW DRAW THAT BITES.

`harness.strife.natural_shocks` reads the log and the draw after the run: a `(territory, tick)` at which the larder pass logged a `shortfall:<kind>` at a
settlement of the territory AND whose draw of the season BEFORE (`world_q.season_band_of(w, territory, tick - 1)`, asked again) landed in the lowest band.
The lag is MATTER's order (a season's larder is drawn against last season's stores, the yield replenishes after), so the bite is a season behind the draw.
The worlds are hand-built one-territory towns (`test_season_weather._town`), two MATTER barriers each, and differ in one thing:

  * a lowest draw at tick 0 and a shortfall at tick 1             -> one shock, at tick 1 (the lag);
  * the same draw and a full larder (no shortfall is logged)      -> none (weather alone, a bad season at worst);
  * a shortfall at tick 1 after a draw that is not the lowest     -> none (a shortfall without a shock is not SH).

The draw is keyed `(world_seed, tick, territory)`, so the seed picks the band; the tests find a seed by asking the draw, never by hard-coding one.
Run once and not kept: dropping the draw condition makes the third world read a shock.
"""

from __future__ import annotations

from ..data.requires import SHORTFALL_PREDICATE
from ..harness import strife as H
from ..queries import world_q
from .test_season_weather import TOWN, UNIT, _matter, _no_spoilage, _town as _weather_town  # noqa: F401  (`_no_spoilage` is the file's autouse fixture)

TERRITORY = "terr_town"
FULL = {"grain": 10_000, "salt": 10_000}


def _town(table, seed: int = 0):
    """`test_season_weather._town` at `hunger_loss: per_cohort` (B98.31 ships `per_head`; `per_cohort` is the arm it flipped from): the reading is a shortfall a season
    after a draw, and the per-head loss leaves a weight-15 cohort nearly whole, so no non-lowest draw logs a tick-1 shortfall at all (measured: 0 of 40 seeds, 17 of 40 at the control)."""
    w = _weather_town(table, seed)
    w.fixtures = w.fixtures.sweep("hunger_loss", "per_cohort")
    for p in w.persons.values():          # FIXTURE EDIT, NAMED: mouths enough that even a good year's one harvest is eaten before the next (v19 FIELDS)
        if p.is_cohort:
            p.weight *= 8
    return w


def _lowest_bands() -> set:
    f = world_q.SEASON_BAND_FACTORS
    return {b for b, v in f.items() if v == min(f.values())}


def _two_barriers(seed: int, stores=None):
    """Four MATTER barriers from the harvest season (tick 2) on over the town, its larder `stores` where given; returns (world, the ticks a shortfall was logged at)."""
    w = _town(UNIT, seed)
    if stores is not None:
        w.rungs[TOWN].stores = dict(stores)
    w.tick = 2
    ticks = []
    for _ in range(4):
        evs = _matter(w)
        if any(str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE for e in evs for o in e.observed):
            ticks.append(w.tick)
        w.tick += 1
    return w, ticks


def _after(ticks) -> list:
    return [t for t in ticks if t > 2]          # a shortfall at tick 2 is the year before's, not this harvest's


def _seed_where(low: bool, stores=None) -> int:
    """A seed whose harvest (tick 2) is (or is not) in the lowest band and whose town logs a shortfall before the next harvest."""
    for seed in range(200):
        w = _town(UNIT, seed)
        if (world_q.season_band_of(w, TERRITORY, 2) in _lowest_bands()) == low and _after(_two_barriers(seed, stores)[1]):
            return seed
    raise AssertionError("no seed in 200 draws the wanted band with a shortfall after it")


def _case_a_lowest_member_draw_then_a_shortfall_reads_one_sh_a_season_later():
    w, ticks = _two_barriers(_seed_where(low=True))
    assert _after(ticks), "the town must log a shortfall after the harvest, or this reads nothing"
    assert H.natural_shocks(w) == {(TERRITORY, t) for t in _after(ticks)}


def _case_the_same_draw_with_a_full_larder_reads_none():
    w, ticks = _two_barriers(_seed_where(low=True), FULL)    # FULL never runs short, so this seed is read for its draw alone
    assert not ticks
    assert H.natural_shocks(w) == frozenset()


def _case_a_shortfall_at_a_middle_or_high_draw_reads_none():
    seed = _seed_where(low=False, stores={})
    w, ticks = _two_barriers(seed, {})
    assert _after(ticks)
    assert world_q.season_band_of(w, TERRITORY, 2) not in _lowest_bands()
    assert H.natural_shocks(w) == frozenset()


def test_a_natural_shock_needs_a_lowest_draw_and_a_shortfall():
    """A natural shock is read only when a lowest-band draw is followed by a shortfall."""
    failures = []
    try:
        _case_a_lowest_member_draw_then_a_shortfall_reads_one_sh_a_season_later()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_lowest_member_draw_then_a_shortfall_reads_one_sh_a_season_later", str(e)))
    try:
        _case_the_same_draw_with_a_full_larder_reads_none()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_same_draw_with_a_full_larder_reads_none", str(e)))
    try:
        _case_a_shortfall_at_a_middle_or_high_draw_reads_none()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_shortfall_at_a_middle_or_high_draw_reads_none", str(e)))
    assert not failures, failures


def test_season_factor_of_with_no_tick_is_todays_value():
    """The optional `tick` defaults to `w.tick`, and a past tick recomputes that season's draw from its key."""
    w = _town(UNIT, 4)
    now = world_q.season_factor_of(w, TERRITORY)
    assert world_q.season_factor_of(w, TERRITORY, w.tick) == now
    before = w.content_hash()
    w.tick = 1
    assert world_q.season_factor_of(w, TERRITORY, 0) == now        # tick 0 asked from tick 1: the draw of the past season
    w.tick = 0
    assert w.content_hash() == before                              # reading draws advances no state


# ---- B21s.02 (CR-74, PAP-A edit 5): CH, a religious sanction is a restraint opened through a church seat -----------------------------------------
# A restraint's causing act names the seat it was exercised through (`Act.via`); the seat is a church's when its faction's role template is
# `ecclesiastical` (`ROLE_TEMPLATE_OF`), never by a faction's name. Hand-built: one `arrest.made` per world, differing only in the seat.

import pytest  # noqa: E402

from collections import Counter  # noqa: E402

from ..data.rosters import ROLE_TEMPLATE_OF  # noqa: E402
from ..harness import probes as P  # noqa: E402
from ..state.carriers import Act, Event, Office  # noqa: E402

CHURCH, SECULAR, SCHISM = "Church of Solmund", "Valorsmark", "Altonia"


def _arrest_through(faction: str):
    """A world holding one `arrest.made`, caused by an `arrest` act exercised through a seat of `faction`: `(world, event)`."""
    w = P.tiny_world()
    w.offices["off_watch"] = Office("off_watch", "Watch", "S", ["dispatch"], faction=faction)
    w.acts.append(Act(id="a_ar", actor="p_mid", verb="arrest", payload={"subject": "p_low"}, via="off_watch"))
    e = Event("e_ar", "arrest.made", [], ["a_ar"], 1)
    w.log.append(e)
    return w, e


def _counted(w, e):
    seen, act, residue = Counter(), Counter(), Counter()
    H.count_event(e, H.readers_for(w), seen, act, residue)
    return act, residue


def _case_a_restraint_through_a_church_seat_reads_ch():
    w, e = _arrest_through(CHURCH)
    before = w.content_hash()
    act, residue = _counted(w, e)
    assert act == {("CH", None): 1} and not residue
    assert w.content_hash() == before                                   # the reading writes nothing


def _case_the_same_restraint_through_a_secular_seat_lands_in_the_labelled_residue():
    w, e = _arrest_through(SECULAR)
    act, residue = _counted(w, e)
    assert not act and residue == {("arrest.made", "arrest", None): 1}
    m = {"seasons": 0, "seeds": (), "rows": [], "seen": Counter(), "act": act, "residue": residue}
    assert "arrest, not through a church seat (BR, CA, PU kind-only)" in H.report(m)


def _case_a_second_ecclesiastical_faction_reads_ch_with_no_edit(monkeypatch):
    w, e = _arrest_through(SCHISM)
    assert _counted(w, e)[0] == Counter()                               # not yet a church: Altonia has no template
    monkeypatch.setitem(ROLE_TEMPLATE_OF, SCHISM, "ecclesiastical")     # a roster row, not a code edit
    assert _counted(w, e)[0] == {("CH", None): 1}


def _case_the_strand_reading_keeps_the_kind_only_codes_of_an_arrest_and_adds_ch_only_through_a_church_seat():
    church, secular = (_arrest_through(f) for f in (CHURCH, SECULAR))
    assert H.move_codes(secular[1], H.readers_for(secular[0])) == ["BR", "CA", "PU"]
    assert H.move_codes(church[1], H.readers_for(church[0])) == ["BR", "CA", "CH", "PU"]


def test_a_restraint_reads_ch_only_through_a_church_seat(monkeypatch):
    """An arrest reads CH only through a seat of an ecclesiastical faction, and keeps its kind-only codes."""
    failures = []
    try:
        _case_a_restraint_through_a_church_seat_reads_ch()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_restraint_through_a_church_seat_reads_ch", str(e)))
    try:
        _case_the_same_restraint_through_a_secular_seat_lands_in_the_labelled_residue()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_same_restraint_through_a_secular_seat_lands_in_the_labelled_residue", str(e)))
    try:
        with monkeypatch.context() as m:
            _case_a_second_ecclesiastical_faction_reads_ch_with_no_edit(m)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_second_ecclesiastical_faction_reads_ch_with_no_edit", str(e)))
    try:
        _case_the_strand_reading_keeps_the_kind_only_codes_of_an_arrest_and_adds_ch_only_through_a_church_seat()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_strand_reading_keeps_the_kind_only_codes_of_an_arrest_and_adds_ch_only_through_a_church_seat", str(e)))
    assert not failures, failures


# ---- B21s.04: the kinds the game emits, a leader dying, and a closing read by the verb that closed it ----------------------------------------
# Hand-built: one Event per world, planted through the act that caused it (a death, through MATTER's own death write), counted by the instrument's own `count_event` and graded by its own
# `grade`, so a row that names a kind but never counts it is red. The reading writes nothing.

from ..data.matrix import Step, WriteClass  # noqa: E402
from ..data.verbs import VERB_TABLE  # noqa: E402
from ..harness.strife_data import MOVES, SIGNATURES  # noqa: E402
from ..loop.driver import mint_token  # noqa: E402
from ..loop.matter import _die  # noqa: E402
from ..state.ids import ROOT  # noqa: E402

# the eight kinds the game emits that no row named, each with the verb that emits it and the row it reads under
EMITTED = (("person.captured", "capture", "CA"), ("place.surrendered", "surrender", "SB"), ("war.declared", "declare", "XA"),
           ("plot.laid", "conspire", "OP"), ("plot.joined", "conspire", "SP"), ("order.marshaled", "marshal", "MO"),
           ("siege.pressed", "march", "WN"), ("field.drawn", "march", "WN"))


def _plant(kind: str, verb=None):
    """A tiny world holding one Event of `kind` caused by an act of `verb` (or by no act)."""
    w = P.tiny_world()
    cause = ROOT
    if verb is not None:
        w.acts.append(Act(id="a_x", actor="p_mid", verb=verb, payload={}))
        cause = "a_x"
    e = Event("e_x", kind, [], [cause], 2)
    w.log.append(e)
    return w, e


def _rows_reading(w, e) -> set:
    """The codes of the rows that count `e` (or its kind), as the instrument's table grades them, and the residue."""
    seen, act, residue = Counter(), Counter(), Counter()
    H.count_event(e, H.readers_for(w), seen, act, residue)
    sig = {g["code"] for g in SIGNATURES}
    return {r["code"] for r in MOVES if H.grade(r, seen, act, r["code"] in sig or "reading" in r)[1]}, residue


def test_each_emitted_conflict_kind_reads_under_a_row_and_not_the_residue():
    for kind, verb, code in EMITTED:
        assert verb in VERB_TABLE and kind in VERB_TABLE[verb].emits, (kind, verb)     # the control: the game emits it, by that verb
        w, e = _plant(kind, verb)
        codes, residue = _rows_reading(w, e)
        assert code in codes and not residue, (kind, code, codes, dict(residue))


def test_a_death_reads_as_a_leader_dying_only_for_a_seat_holder():
    """Both men die through MATTER's own death write (`loop/matter.py::_die`), the Duke first, at one tick and with one `causes`
    (`[ROOT]`: neither has a prior death), so the reading must tell the two deaths apart by more than their write's key. The real
    cascade pops the Duke and his seat, so nothing of his `hold` is left in `w.tenures` to find: the seat is read off the log.
    MUTATION, run once: reading the seat from `w.tenures` (the pre-fix `held(e, "hold")`) reads the Duke's death as residue."""
    w = P.tiny_world()
    w.step = Step.MATTER
    for who in ("p_high", "p_low"):                                       # p_high holds off_duke; p_low holds no seat
        _die(w, mint_token(w, WriteClass.MATTER), who)
    duke, commoner = (e for e in w.log if e.kind == "person.died")
    assert [c.subject for c in duke.changes] == ["p_high"] and [c.subject for c in commoner.changes] == ["p_low"]
    assert duke.causes == commoner.causes and duke.emitted_at == commoner.emitted_at, "the two deaths must share a key"
    assert [[c.subject for c in e.changes] for e in w.log if e.kind == "tenure.closed"] == [["off_duke"]]
    assert "p_high" not in w.persons and not [t for t in w.tenures if t.kind == "hold" and t.object == "off_duke"]
    rd = H.readers_for(w)
    assert [code for code, _ in H.classify(duke, rd)] == ["DN"]
    assert H.classify(commoner, rd) == []                                 # a commoner's death is neither DN ...
    seen, act, residue = Counter(), Counter(), Counter()
    for e in (duke, commoner):
        H.count_event(e, rd, seen, act, residue)
    assert act == {("DN", None): 1} and residue == {("person.died", None, None): 1}


def test_a_closing_reads_as_a_revocation_only_when_a_revoke_closed_it():
    revoked, a = _plant("tenure.closed", "revoke")
    released, b = _plant("tenure.closed", "release")
    assert H.move_codes(a, H.readers_for(revoked)) == ["RV"]
    assert H.move_codes(b, H.readers_for(released)) == []                # ... and the holder's own release is neither breach nor revocation
    assert _rows_reading(released, b)[0] == {"BR"}                       # the table's BR row stays a kind-only upper bound (it names the kind)
