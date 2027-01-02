"""B23.08, B23.09, B23.18: what a won march lets the winner take, read once, and whom the loser blames.

  * B23.08 (WAR-B edit 6): `seize_place` is offered on land the seat's faction occupies by aggression. An entry read as a trespass,
    or presence by the holder's leave, offers none.
  * B23.09 (AGG): a `Won` field (the defender routed, conceded, or routed and then rallied) writes no title in its fold, and the
    aggressor's `seize_place` then passes the land and its anchored seats. A drawn field moves no tenure. A battle of several bouts
    folds one end state.
  * B23.18 (H-342): the loser's grudge row names the winning army's commander, and names the winning faction only when the
    winning side fought under no army Record.

Every march goes through the real driver. Lane: the faction-actions suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import military_menu as MM
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.queries.inputs import FieldOutcome, PartOutcome
from engine.season.seam.contest import Resolution
from engine.season.seam.ladder import field_degree
from engine.season.state.carriers import Act, Proposition

from ._dispatch_realm import undrawn
from ._field_outcomes import field_outcome, side
from .test_b23_04_seize_place import _copy, _formed
from .test_cp_t09_declare import _war
from .test_b23_land import DUCHESS, DUCHY_SEAT, HAFENMARK, _fold, _march, _carry
from .test_in12_raze import ACTOR, CROWN, SEAT, TOWN
from .test_march import CHURCH, _contested, _fold_one, _lap_end, _march_act, _new_rows, _patch_lost, _patch_won, build_realm
import pytest
from ._before_walls import before_the_walls, give_men  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

FIELD = "set_s_036"                                 # the Church's town; six Church persons defend it at build
MARCHER, MARCHER_SEAT = "p_npc_033", "off_spymaster"  # a Crown seat granting `issue`; he marches from `set_s_014`
CHURCH_COMMANDER = "p_npc_004"                      # the Senior Inquisitor, a defender whose seat may mint the Church's army
TOWN_SEAT = "off_cardinal_prudence"                 # a Church seat, anchored on FIELD below with `revocation: holder_of_rung`
END_STATES = ("field.won", "field.lost", "field.drawn")


def _holds(w):
    return {(t.subject, t.object) for t in w.tenures if t.kind == "hold" and t.until is None}


def _patch_field(monkeypatch, outcome):
    """The mass-battle entry, patched to return `outcome`; the provider, `field_degree` and the fold stay real."""
    from engine.season.seam.wrappers import mass_battle as MB
    entry = SimpleNamespace(fn=lambda inp, rng, **_: outcome)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (entry, None))
    monkeypatch.setattr(MB, "squad_field", lambda w, inp: False)      # B30.05: a person-vs-person field routes to the squad entry, which this patch does not stand in for (`test_march.py::_patch_won`)


def _seated_field(w):
    w.offices[TOWN_SEAT] = replace(w.offices[TOWN_SEAT], rung=FIELD, revocation="holder_of_rung")
    return w


def _seize(w):
    """`seize_place` on FIELD by the marcher, folded at a planted Success."""
    w.step, w.frozen = Step.RESOLVE, False
    act = Act(id="sp1", actor=MARCHER, verb="seize_place", payload={"subject": FIELD}, via=MARCHER_SEAT)
    out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _mint_army(w, commander):
    """Mints the commander's faction's army through the real fold. The holder of the Record is its commander."""
    w.step, w.frozen = Step.RESOLVE, False
    a = w.acts.append(MM.act_for(w, commander, "create_record"))
    with undrawn(w):
        assert "record.created" in [e.kind for e in SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [a], w.fixtures.get("contest_max_depth"))]


# ---- B23.08 ----------------------------------------------------------------------------------------------------------------------

def test_seize_place_is_offered_on_an_aggression_and_not_on_a_trespass():
    """game-state. One unopposed entry on the Hafenmark town at world seeds 0-39 (the entry draw is shipped on). The marshal is offered
    `seize_place` on the town exactly when the arrival was read as aggression, and both readings land."""
    base = build_realm(0)
    give_men(base, ACTOR, SEAT)                          # WAR/4: the marshal sets out with men
    offered = set()
    for seed in range(40):
        w = _copy(base)
        w.world_seed = seed
        _march(w)
        reading = world_q.entry_reading(w, TOWN, CROWN)
        assert world_q.mustered(w, TOWN, CROWN), seed
        assert (TOWN in _formed(w)) == (reading == world_q.ENTRY_AGGRESSION), (seed, reading)
        offered.add(reading)
    assert offered == {world_q.ENTRY_AGGRESSION, world_q.ENTRY_TRESPASS}, offered


def test_a_holder_by_leave_is_offered_no_seize_place():
    """game-state. The Crown's army stands in the Hafenmark town on an aggression reading. Once the Duchess's passage covenant is in
    force, the marshal is offered no `seize_place` there. CONTROL: before the covenant, and after the marshal releases it, he is offered it."""
    for seed in range(40):                               # the first seed whose entry reads aggression
        w = build_realm(0)
        w.world_seed = seed
        give_men(w, ACTOR, SEAT)
        _march(w)
        if world_q.entry_reading(w, TOWN, CROWN) == world_q.ENTRY_AGGRESSION:
            break
    assert TOWN in _formed(w)
    w.propositions["prop:pass"] = Proposition(id="prop:pass", mood="OUGHT", subject=CROWN, predicate="passage", value=TOWN, when=w.tick)
    _fold(w, Act(id="cv1", actor=DUCHESS, verb="covenant", via=DUCHY_SEAT, payload={"subject": "prop:pass", "to": ACTOR}))
    _carry(w, "rec:cv1", ACTOR)
    _fold(w, Act(id="c1", actor=DUCHESS, verb="commit", payload={"subject": "prop:pass"}))
    _fold(w, Act(id="c2", actor=ACTOR, verb="commit", payload={"subject": "prop:pass"}))
    assert world_q.passage_granted(w, CROWN, HAFENMARK, TOWN)
    assert TOWN not in _formed(w), "a guest by leave was offered seize_place"
    _fold(w, Act(id="r1", actor=ACTOR, verb="release", payload={"subject": "prop:pass"}))
    assert TOWN in _formed(w)


# ---- B23.09 ----------------------------------------------------------------------------------------------------------------------

def _won_outcomes():
    """AGG gate rows 1 and 2: the defender concedes at his retreat line with two-thirds of his army left, and the defender routs and rallies."""
    conceded = FieldOutcome(ended="concession", ticks=18, attacker=side(1.0), defender=side(2 / 3, conceded=True))
    d = side(0.5, routed=True)
    rallied = FieldOutcome(ended="rout", ticks=18, attacker=side(1.0),
                           defender=replace(d, parts=(PartOutcome(CHURCH_COMMANDER, d.share, True, rallied=True),)))
    return {"conceded": conceded, "rallied": rallied}


def test_won_writes_no_title_in_the_fold(monkeypatch):
    """game-state. For each won field (conceded, and routed then rallied), graded `Won` by `field_degree`: the field's fold moves no
    `hold`, the town stays the Church's, and the Crown's army stands on it."""
    for name, outcome in _won_outcomes().items():
        assert field_degree(outcome) == "Won", name
        _patch_field(monkeypatch, outcome)
        w = _seated_field(_contested(build_realm(0)))
        before = _holds(w)
        events = _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT))
        assert ("field.won", "Won") in [(e.kind, e.degree) for e in events], name
        assert _holds(w) == before, f"{name}: the field's fold moved a hold"
        assert world_q.holder_faction_of(w, FIELD) == CHURCH and MARCHER in world_q.mustered(w, FIELD, CROWN), name


def test_seize_after_won_passes_land_and_anchored_seats(monkeypatch):
    """game-state. After a won field (the defender conceded), the marcher is offered `seize_place` on the town, and at a planted Success
    the title passes to him and the town's `holder_of_rung` seat closes. CONTROL: with no won field (the march lost), nothing is offered
    and nothing passes."""
    _patch_field(monkeypatch, _won_outcomes()["conceded"])
    w = _seated_field(_contested(build_realm(0)))
    # B38.88: a cohort forms only the heavy moves (A-56); the marcher is a cohort and `seize_place` and `raze` are none, so this arm reads the unrestricted offer
    w.fixtures = w.fixtures.sweep("cohort_moves_on", False)
    _lap_end(w, _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)))
    assert FIELD in _formed(w, MARCHER)
    seat_hold = next(t for t in w.tenures if t.kind == "hold" and t.object == TOWN_SEAT and t.until is None)
    assert _seize(w) == ["rung.seized"]
    assert world_q.governing_hold(w, FIELD).subject == MARCHER and world_q.holder_faction_of(w, FIELD) == CROWN
    assert seat_hold.until == w.tick, "the town's seat did not close with it"

    _patch_lost(monkeypatch)
    lost = _seated_field(_contested(build_realm(0)))
    _lap_end(lost, _fold_one(lost, _march_act(MARCHER, FIELD, MARCHER_SEAT)))
    assert FIELD not in _formed(lost, MARCHER)
    assert world_q.holder_faction_of(lost, FIELD) == CHURCH


def test_drawn_last_bout_moves_no_tenure(monkeypatch):
    """game-state. AGG gate row 3, the planted half: a six-bout field drawn at its last bout moves no `hold`, leaves both armies at their
    stations, and offers the marcher no `seize_place`."""
    _patch_field(monkeypatch, replace(field_outcome(0.8, 0.7), bouts=6))
    w = _seated_field(_contested(build_realm(0)))
    before, attackers, defenders = _holds(w), world_q.mustered(w, "set_s_014", CROWN), world_q.mustered(w, FIELD, CHURCH)
    _lap_end(w, _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)))
    assert [e.kind for e in w.log if e.kind in END_STATES] == ["field.drawn"]
    assert _holds(w) == before
    assert world_q.mustered(w, "set_s_014", CROWN) == attackers and world_q.mustered(w, FIELD, CHURCH) == defenders
    assert FIELD not in _formed(w, MARCHER)


def test_a_real_battle_of_several_bouts_folds_one_end_state(monkeypatch):
    """game-state. Real fields (the module unpatched, its outcome recorded as it passes) at world seeds 0-4, bodies near enough in size to fight on past a lull (some eight processor seconds a field; each of the five runs two bouts). Each march folds exactly one
    end state, and that end state is `field_degree`'s grade of the outcome after the last bout. That a drawn one moves no `hold` is the test above's. At least
    one field runs more than one bout."""
    from engine.season.seam.wrappers import mass_battle as MB
    real_entry_for, seen = MB.entry_for, []

    def recording(prize, module):
        entry, refusal = real_entry_for(prize, module)
        if entry is None:
            return entry, refusal
        return SimpleNamespace(fn=lambda *a, **k: seen.append(entry.fn(*a, **k)) or seen[-1]), None
    monkeypatch.setattr(MB, "entry_for", recording)
    multi = 0
    for seed in range(5):
        w = _contested(build_realm(0), attacker_weight=12, defender_weight=2)   # 26,000 on 18,000. At 1 and 9 it set 2,000 on 81,000, and the crowd took nine minutes
        give_men(w, MARCHER, MARCHER_SEAT)                # WAR/4: the two marchers' own two thousand, as a cohort sworn to his seat
        _war(w, SeasonDriver(w), CROWN, CHURCH)           # at war: in peace the entry is judged first and at some seeds let in unfought, and this test reads fought fields
        w.world_seed = seed
        seen[:] = []
        events = _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT))
        ends = [e for e in events if e.kind in END_STATES]
        assert len(seen) == 1 and len(ends) == 1, (seed, [e.kind for e in ends], len(seen))
        assert ends[0].degree == field_degree(seen[0]), seed
        multi += seen[0].bouts > 1
    assert multi >= 1, "no field ran more than one bout; this test can no longer see the bout loop"


# ---- B23.18 ----------------------------------------------------------------------------------------------------------------------

def _lost_field_rows(monkeypatch, with_army):
    """A Crown march on the Church's town, lost (planted), with or without the Church's army minted by a defender. Returns the attackers'
    new stance rows and the two weights."""
    _patch_lost(monkeypatch)
    w = build_realm(0)
    if with_army:
        _mint_army(w, CHURCH_COMMANDER)                # minted on the unweighed realm, as `test_fa_levy_through_the_seat` mints it
    w = _contested(w)
    w.fixtures = w.fixtures.sweep("field_grudge_weight", 3)
    if with_army:
        assert world_q.army_commander(w, CHURCH, world_q.mustered(w, FIELD, CHURCH))[1] == CHURCH_COMMANDER
    attackers = world_q.mustered(w, "set_s_014", CROWN)
    before = {pid: list(w.persons[pid].stance or []) for pid in attackers}
    events = _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT))
    assert ("field.lost", "Lost") in [(e.kind, e.degree) for e in events]
    return ({pid: _new_rows(w, pid, before) for pid in attackers},
            w.fixtures.get("field_grudge_weight"), w.fixtures.get("field_morale_weight"))


def test_a_lost_field_grudge_names_the_winning_commander(monkeypatch):
    """game-state. H-342. A lost field whose winning side fought under the Church's army: each loser's grudge row names the army's commander,
    not the Church. CONTROL: with no army on the winning side it names the Church. In both, the morale row toward the loser's own faction is
    the same row. The attacker-won direction: the beaten defenders' grudge names the Crown army's commander."""
    named, grudge_w, morale_w = _lost_field_rows(monkeypatch, with_army=True)
    plain, _, _ = _lost_field_rows(monkeypatch, with_army=False)
    assert grudge_w != morale_w
    for pid, rows in named.items():
        assert (CHURCH_COMMANDER, -1.0, grudge_w) in rows and (CHURCH, -1.0, grudge_w) not in rows, (pid, rows)
        assert (CHURCH, -1.0, grudge_w) in plain[pid] and (CHURCH_COMMANDER, -1.0, grudge_w) not in plain[pid], (pid, plain[pid])
        assert (CROWN, -1.0, morale_w) in rows and (CROWN, -1.0, morale_w) in plain[pid], pid
        assert rows - {(CHURCH_COMMANDER, -1.0, grudge_w)} == plain[pid] - {(CHURCH, -1.0, grudge_w)}, pid

    _patch_won(monkeypatch)
    w = build_realm(0)
    _mint_army(w, MARCHER)
    w = _contested(w)
    defenders = world_q.mustered(w, FIELD, CHURCH)
    before = {pid: list(w.persons[pid].stance or []) for pid in defenders}
    assert ("field.won", "Won") in [(e.kind, e.degree) for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT))]
    grudge_w = w.fixtures.get("field_grudge_weight")
    for pid in defenders:
        rows = _new_rows(w, pid, before)
        assert (MARCHER, -1.0, grudge_w) in rows and (CROWN, -1.0, grudge_w) not in rows, (pid, rows)
