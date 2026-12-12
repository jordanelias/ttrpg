"""The field scene's report (B20.05, SCN §D): a folded field's band Event carries what each phase of the battle cost each side.

Game state: a real field (the module's own `resolve_field`, not a planted outcome) fought through the real driver, RESOLVE then ENCOUNTER, and the
Observations the band Event carries. Lane: season_loop (`engine/season/tests/`); suite: mb (`references/season_test_suites.yaml`)."""
from __future__ import annotations

from types import SimpleNamespace

from ..data.matrix import Step, WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_combat import PHASE_SUMMARY_STEM
from ..queries import world_q
from ..state.carriers import Act
from ._dispatch_realm import realm_seating_dispatch as build_realm
from ._field_outcomes import SCALE

CROWN, CHURCH = "fac_valorsmark", "fac_church_of_solmund"


def _fought_field(monkeypatch):
    """The Crown pair at `set_s_014` (3,000 troops each) marching on the Church's six at `set_s_036` (10,000 each), the module's real field
    folded through the real driver. Returns the band Event's phase Observations `{phase: value}` and the `FieldOutcome` the module returned
    (read off the entry the seam calls, which is left in place)."""
    from engine.season.seam.wrappers import mass_battle as MB
    seen = []
    real_entry_for = MB.entry_for

    def spy(prize, module):
        entry, refusal = real_entry_for(prize, module)
        if entry is None:
            return entry, refusal

        def fn(inp, rng, **kw):
            out = entry.fn(inp, rng, **kw)
            seen.append(out)
            return out
        return SimpleNamespace(fn=fn), refusal
    monkeypatch.setattr(MB, "entry_for", spy)
    w = build_realm(0)
    for pid in world_q.mustered(w, "set_s_014", CROWN):
        w.persons[pid].weight = 3
    for pid in world_q.mustered(w, "set_s_036", CHURCH):
        w.persons[pid].weight = 10
    act = Act(id="m1", actor="p_npc_033", verb="march", payload={"subject": "set_s_036"}, via="off_spymaster")
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    events = d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
    events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, 2)
    assert len(seen) == 1, "the field was fought once"
    phases = {}
    for e in events:
        if not str(e.kind).startswith("field."):
            continue
        for o in e.observed:
            if str(o.predicate).startswith(PHASE_SUMMARY_STEM):
                assert int(o.predicate[len(PHASE_SUMMARY_STEM):]) not in phases, "one Observation a phase, carried once"
                phases[int(o.predicate[len(PHASE_SUMMARY_STEM):])] = o.value
    return phases, seen[0]


def test_field_event_names_who_broke_first(monkeypatch):
    """SCN gate 3: a folded field's Event carries, for both sides, who broke first and in which phase. Each phase is one Observation
    `(phase, ((lost_share, parts_broken), (lost_share, parts_broken), (flanked, flanked)))`, attacker first.

    Falsifier: a phase's `lost_share` that does not add up to the side's share drop (`FieldOutcome` side `share`, read off the unit's hp, not the
    trace): the phases' losses summed must be exactly `scale - share` for each side. A side with a unit that gave way (the
    side routed, or a part of it did) has a phase in which one broke, and a side with none has none; a side whose first part to break is named
    has a phase naming it; the earliest such phase is the answer to which broke first. Game state: the Observations on the real
    fold's band Event. Lane: season_loop."""
    phases, out = _fought_field(monkeypatch)
    assert phases, "the band Event carries a phase Observation"
    assert sorted(phases) == list(range(len(phases))) and len(phases) <= 3, f"phases 0.. in order, at most three: {sorted(phases)}"
    for side_ix, outcome in enumerate((out.attacker, out.defender)):
        lost = sum(v[side_ix][0] for v in phases.values())
        assert lost == SCALE - outcome.share, f"side {side_ix}: phases lost {lost}, the field took {SCALE - outcome.share}"
    broke = {side_ix: [p for p in sorted(phases) if phases[p][side_ix][1] > 0] for side_ix in (0, 1)}
    for side_ix, outcome in enumerate((out.attacker, out.defender)):
        gave_way = outcome.routed or any(part.routed for part in outcome.parts)
        assert bool(broke[side_ix]) == bool(gave_way), f"side {side_ix} gave way={gave_way} but broke in phases {broke[side_ix]}"
        assert outcome.broke_first is None or broke[side_ix], f"side {side_ix} names {outcome.broke_first} first to break, the report names no phase"
    assert any(broke.values()), "this field is decided by a break: somebody broke, and the Event says in which phase"
