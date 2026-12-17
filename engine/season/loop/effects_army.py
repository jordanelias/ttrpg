"""`season.loop.effects_army` -- the verbs that change a faction's army record: `recruit`, `form_unit`,
`assign_troops`, `order_unit` (ED-IN-0306 phase 2), `disband_unit` and `discharge_troops` (phase 5).

Jordan ruled on 2026-10-28 that a faction's army is an order-of-battle RECORD (kind `army`, `rosters.yaml:
record_kinds`), not only `PersonId[] at weight`. The record's CONTENT -- what it says, every operation on it, and
the recruiting limit -- is `modules/mass_battle/armyrecord.py`'s, reached here by the `mass_battle.army` composition
row, so the four effects below are thin: read the world for the facts the rule needs, build one `ArmyCommand`, call
the entry, and write the `subject_matter` it returns back to the Record. A rule the entry breaks raises ValueError,
which is the verb's refusal (`NO_CHANGE` -> the row's `*.refused`).

THE ONE WRITE IS `(Record, subject_matter)`, a matrix row this position adds: every other Record kind is written
once, inside its mint. Each effect declines a Record that is not an `army`, so no other kind gains a mutable body.

WHAT THE COMMAND SAYS IS THE ACT'S PAYLOAD (a cohort, a troop type, a count, a unit's name and tactics), not
an operand: the operand vocabulary is closed at eight and names none of these (`rosters.yaml: requires_operands`).
So these verbs are reached by a hand-built act -- what the menu builds -- and `Fixtures withheld_verbs` keeps
`decision/options.py::opening_set` from forming them for anybody.

G4 -- WHAT EACH NAMES: THE ARMY RECORD, whole, earning the row's one emitted kind. A command that leaves the record
as it was (the only way the named subject could fail to move) is declined, not written.
"""

from __future__ import annotations

from engine.substrate import composition

from ..data.requires import Observation
from ..queries import world_q
from ..queries.world_q import DESERTED_STEM, faction_holding
from ..queries.inputs import ArmyCommand
from ..state.gate import NO_CHANGE, Change, Subject, may_levy
from .effects_shared import _operand, _scaled, effect_for


def _army(w: "World", a: "Act"):
    """The `army` Record the act names (its `subject`), or `None` -- the subject exists and is held by the actor
    (the row's typed cell), and this reads what it IS, which no cell can."""
    rec = w.records.get(_operand(a, "subject"))
    if rec is None or rec.kind != "army" or not isinstance(rec.subject_matter, dict):
        return None
    # Holding the Record is not commanding the army (a Record can be handed on): the commander is committed to the
    # army's faction, as the minter had to be.
    return rec if faction_holding(w, a.actor) == rec.subject_matter["faction"] else None


def _payload(a: "Act", *names: str) -> dict:
    """The named keys the act's payload carries, those absent left out (an optional tactic is not set by silence)."""
    d = a.payload if isinstance(a.payload, dict) else {}
    return {n: d[n] for n in names if n in d}


def _apply(w: "World", a: "Act", op: str, args: dict, kind: str) -> Change:
    """Run `op` on the named army and write the result back, or decline. The one body of the four effects."""
    rec = _army(w, a)
    if rec is None:
        return NO_CHANGE
    # B22.05: EVERY ARMY VERB THAT WRITES THE RECORD FIRST WRITES WHAT THE READ OF IT SAYS (`world_q.army_read`: the men who came back are put back on their units, the men past their window struck,
    # the deserted among them an Observation on this act's Event, how many from which unit), and its own command is applied to that. Under `aftermath.recuperation: off` the read is the Record untouched.
    base, deserted = world_q.army_read(w, rec)
    try:
        new = composition.require(world_q.ARMY)(ArmyCommand(base, op, args))
    except ValueError:
        return NO_CHANGE
    if new == base:                  # a command that leaves the record as it was is declined, a read's own write beside it or not
        return NO_CHANGE

    def perform() -> None:
        rec.subject_matter = new
    return Change((Subject.entity("records", rec.id, kind, observed=tuple(Observation(rec.id, f"{DESERTED_STEM}{unit}", n) for unit, _c, n in deserted)),), perform)


@effect_for("recruit")
def _eff_recruit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """RAISE TROOPS: `count` of `troop_type`, drawn from the cohort Person `cohort`, into the army's trained pool.

    The limit is the module's (`troop_types/recruitment.py::recruit_limit`): the cohort's weight bounds how many can
    be under arms, and the best Site of the troop type's own kind in the cohort's residence bounds how many of that
    type, and what the cohort has already given to any OTHER army counts against it. This effect supplies those
    facts and refuses what the cohort cannot be: no Person, not a cohort (`weight` of 1 is an individual, whose
    household is not an army's population), or not raisable by the army's faction (`world_q.raisable_by`: it governs
    where the cohort lives, or the cohort is committed to it)."""
    rec = _army(w, a)
    if rec is None:
        return NO_CHANGE
    args = _payload(a, "cohort", "troop_type", "count")
    cohort = w.persons.get(args.get("cohort")) if isinstance(args.get("cohort"), str) else None
    # B21.59 (`06_FA_levy_through_the_seat_B` edit 3): men are levied THROUGH A SEAT -- the seat the act names (`a.via`) is a muster seat of the
    # army's faction whose purview reaches where the cohort lives (`may_levy`), beside `raisable_by` (the faction governs that ground, or the
    # cohort is committed to it: a Query, which the gate may not import).
    faction = rec.subject_matter["faction"]
    if (len(args) != 3 or cohort is None or not cohort.weight > 1
            or not may_levy(w, a.actor, a.via, cohort.id, faction) or not world_q.raisable_by(w, cohort.id, faction)):
        return NO_CHANGE
    # B07.02 (18-A edit 5): the turnout is the band's share of the `count` asked for (`_scaled`; no band, or a full one, is all of it).
    # [ASSUMPTION: `14_VERBS_MILITARY`'s own recruit map is B22's; until it lands the one `task_fraction` table reads here]
    if isinstance(args["count"], int):
        args = dict(args, count=_scaled(args["count"], res))
    args = dict(args, weight=cohort.weight, sites=world_q.training_sites(w, cohort.id),
                full=w.fixtures.get("condition_scale"), others=world_q.other_army_records(w, rec.id))
    return _apply(w, a, "recruit", args, "army.recruited")


@effect_for("form_unit")
def _eff_form_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """FORM A UNIT: an empty, named one of `troop_type` (and optionally a `role` from the type's menu)."""
    return _apply(w, a, "form", _payload(a, "name", "troop_type", "role"), "army.formed")


@effect_for("assign_troops")
def _eff_assign_troops(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """ASSIGN TROOPS: move `count` trained troops of `cohort` into unit `name`, or out of it when `count` is
    negative. No man is created or lost."""
    return _apply(w, a, "assign", _payload(a, "name", "cohort", "count"), "army.assigned")


@effect_for("disband_unit")
def _eff_disband_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """DISBAND A UNIT: remove unit `name`; its troops return to the trained, unassigned pool."""
    return _apply(w, a, "disband", _payload(a, "name"), "army.disbanded")


@effect_for("discharge_troops")
def _eff_discharge_troops(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """DISCHARGE TROOPS: send `count` trained, unassigned troops of `troop_type` from `cohort` home; they leave the army
    and stop counting against the cohort's cap. B21.59: through a seat, as `recruit` is -- the act's `via` must be a muster seat of the army's
    faction whose purview reaches where the cohort lives (`may_levy`); `raisable_by` is not asked, so a lord can send home men whose ground
    his faction has since lost."""
    rec, cohort = _army(w, a), _payload(a, "cohort").get("cohort")
    if rec is None or not isinstance(cohort, str) or not may_levy(w, a.actor, a.via, cohort, rec.subject_matter["faction"]):
        return NO_CHANGE
    return _apply(w, a, "discharge", _payload(a, "cohort", "troop_type", "count"), "army.discharged")


def faction_officers(w: "World", faction: str) -> tuple:
    """The persons of `faction` who may command a unit (B20.17, 27D-3): its members who are people, a cohort being a body of men and no officer. The one reading, the verb's
    refusal and the menu's closed set both ask it."""
    return tuple(p for p in world_q.members(w, faction) if not w.persons[p].is_cohort)


@effect_for("order_unit")
def _eff_order_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """ORDER A UNIT OR THE ARMY: set unit `name`'s `role`, `posture`, `target`, `standing_orders` and `post` (a post of the army's formation; B20.10: a doctrine's row names one)
    (`((trigger, behaviour), ...)`, the closed sets `battle_orders.json` exports; a field the payload leaves out is unchanged), and (B20.17) its `officer`, a person of the
    faction (`faction_officers`, handed to the module as the fact the closed set is), or the army's `strategy` alone, or the unit it rides with, `commander_post`, alone."""
    args = _payload(a, "name", "role", "posture", "target", "standing_orders", "post", "officer", "strategy", "commander_post")
    rec = _army(w, a)
    if "officer" in args and rec is not None:
        args["persons"] = faction_officers(w, rec.subject_matter["faction"])
    return _apply(w, a, "order", args, "army.ordered")
