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

WHAT A SPOKEN COMMAND SAYS IS THE ACT'S PAYLOAD (a cohort, a troop type, a count, a unit's name and tactics), not
an operand: the operand vocabulary is closed at eight and names none of these (`rosters.yaml: requires_operands`).
A spoken command is a hand-built act -- what the menu builds. A person who holds an army Record is offered each verb with NO command
(B22.21, B22.26): that is THE DOCTRINE'S STEP, the module's `armyrecord.step` for the op, over the facts the world gives it here, and
the band the act's draw landed in (`res.degree`, as a member of the dice engine's `Degree`) reaches the module as `args['band']`
(an effect is reached only on a won draw: a failed one is the row's `draw` refusal, written by the fold, nothing here).
EVERY ARMY EVENT carries what the commander may now read of the army (`ARMY_STATE_STEMS`, read from `world_q.army_state` of the
record as the act leaves it). He is offered only the verbs his army has something for (`world_q.army_needs`), read off the army and not off this.

G4 -- WHAT EACH NAMES: THE ARMY RECORD, whole, earning the row's one emitted kind. A command that leaves the record
as it was (the only way the named subject could fail to move) is declined, not written.
"""

from __future__ import annotations

from engine.dice_engine.dice_engine import DEGREE_LABEL
from engine.substrate import composition

from ..data.requires import ARMY_STATE_STEMS, Observation
from ..queries import world_q
from ..queries.world_q import DESERTED_STEM, LEVIED_STEM, MEN_LEVIED, faction_holding
from ..queries.inputs import ArmyCommand, ArmyOptionsQuery
from ..state.gate import ENTITY, NO_CHANGE, Change, Subject, may_levy
from .effects_shared import _operand, _scaled, _share, effect_for, short_of

#: The ladder's own `Degree` of each token an act's `res.degree` carries (`DEGREE_LABEL` read backwards: one table, not a second one).
_DEGREE_OF = {label: degree for degree, label in DEGREE_LABEL.items()}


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


def _apply(w: "World", a: "Act", op: str, args: dict, kind: str, res: "Resolution | None" = None) -> Change:
    """Run `op` on the named army and write the result back, or decline. The one body of the six effects."""
    rec = _army(w, a)
    if rec is None:
        return short_of(a, "no army of that name that he commands")
    # B22.05: EVERY ARMY VERB THAT WRITES THE RECORD FIRST WRITES WHAT THE READ OF IT SAYS (`world_q.army_read`: the men who came back are put back on their units, the men past their window struck,
    # the deserted among them an Observation on this act's Event, how many from which unit; B22.22: an army nobody held has thinned), and its own command is applied to that. Under
    # `aftermath.recuperation: off` and `leaderless_dispersal: None` the read is the Record untouched.
    base, deserted = world_q.army_read(w, rec)
    if res is not None:                                  # B22.24: the band the draw landed in, the ladder's own value (the module compares it to `Degree`'s members)
        args = {**args, "band": _DEGREE_OF[res.degree]}
    try:
        new = composition.require(world_q.ARMY)(ArmyCommand(base, op, args))
    except ValueError:
        return short_of(a, f"the army cannot {op} that way")
    if new == base:                  # a command that leaves the record as it was is declined, a read's own write beside it or not
        return short_of(a, f"nothing {op} can change now")

    # B22.21, B22.25: WHAT THE COMMANDER MAY READ OF THE ARMY NOW, from the record as this act leaves it, one Observation per stem.
    state = world_q.army_state(w, rec.id, a.actor, new)
    observed = (tuple(Observation(rec.id, f"{DESERTED_STEM}{unit}", n) for unit, _c, n in deserted)
                + tuple(Observation(rec.id, f"{stem}:{a.actor}", state[stem]) for stem in ARMY_STATE_STEMS))

    def perform() -> None:
        rec.subject_matter = new
    return Change((Subject.entity("records", rec.id, kind, observed=observed), *(_towns_levied(w, rec.id, base, new) if op == "recruit" else ())), perform)


def _levied_through_seat(w: "World", a: "Act", faction: str, raising: bool = False) -> tuple:
    """The cohorts the doctrine's step may raise or send home for this act: those the actor's seat may levy (`world_q.levy_cohorts`) THROUGH THE SEAT THE ACT NAMES (`a.via`, `may_levy`)."""
    return tuple(c for c in world_q.levy_cohorts(w, a.actor, raising) if may_levy(w, a.actor, a.via, c[0], faction, raising=raising)
                 and not (raising and world_q.barred_from_raising(w, faction, c[0])))


def _claimed(w: "World", a: "Act", rid: str, faction: str) -> tuple:
    """The men an act that raises more may not have: those of every other army, and those the actor leaves in their towns (`world_q.kept_on_the_walls`, ED-SE-0130)."""
    return world_q.other_army_records(w, rid) + world_q.kept_on_the_walls(w, a.actor, faction)


def _step_facts(w: "World", a: "Act", rec, res: "Resolution | None", raising: bool = False) -> dict:
    """What the doctrine's step of `recruit` or `discharge_troops` reads of the world: the cohorts this seat may levy, the condition scale, the other armies, the band's share (`_share`, a Fraction)."""
    faction = rec.subject_matter["faction"]
    return dict(cohorts=_levied_through_seat(w, a, faction, raising), full=w.fixtures.get("condition_scale"),
                others=_claimed(w, a, rec.id, faction) if raising else world_q.other_army_records(w, rec.id), share=_share(res))


def _unit_of(w: "World", a: "Act", base: dict, faction: str, args: dict, res: "Resolution | None", rid: str) -> dict:
    """`base` with one new unit of `args['troop_type']`, filled `from` a place: of the `count` asked, the band's share come (one roll), no more than the people there can give, taken from each cohort
    by its room. ValueError where nothing can be raised. [ASSUMPTION; Jordan to correct]"""
    module, kind, count = composition.require(world_q.ARMY), args.get("troop_type"), args.get("count")
    if not isinstance(count, int) or count < 1:
        raise ValueError("a unit is asked for a whole number of men")
    homes, full = world_q.residence_of(w), w.fixtures.get("condition_scale")
    cohorts = tuple(c for c in _levied_through_seat(w, a, faction, raising=True) if args["from"] in world_q.ancestry(w, homes.get(c[0])))
    others = _claimed(w, a, rid, faction)
    rows = composition.require(world_q.ARMY_OPTIONS)(ArmyOptionsQuery(base, cohorts, full, others, "peace"))["raise"]
    room = {c: n for c, t, n in rows if t == kind}
    men = left = min(_scaled(count, res), sum(room.values()), world_q.unit_cap())      # a unit holds no more than the module's ceiling
    if men < 1:
        raise ValueError("no man there can be raised for that kind")
    name = args.get("name") or next(f"{kind}-{i}" for i in range(1, len(base["units"]) + 2) if f"{kind}-{i}" not in {u["name"] for u in base["units"]})
    new = module(ArmyCommand(base, "form", {"name": name, "troop_type": kind}))
    facts = {c: (wt, sites) for c, wt, sites in cohorts}
    for c in sorted(room):
        n = min(left, room[c], -(-men * room[c] // sum(room.values())))
        if n > 0:
            new = module(ArmyCommand(new, "recruit", {"cohort": c, "troop_type": kind, "count": n, "weight": facts[c][0], "sites": facts[c][1], "full": full, "others": others}))
            new = module(ArmyCommand(new, "assign", {"name": name, "cohort": c, "count": n}))
            left -= n
    return new


def _raise(w: "World", a: "Act", rec, args: dict, res: "Resolution | None") -> Change:
    """RAISE TROOPS INTO UNITS IN ONE ACT (v19 ARMIES): the unit an order names (`_unit_of`), or, naming nothing, the doctrine's step, its men formed and assigned in the same act so none waits on paper.
    The one other writer of an army beside `_apply` (several module commands, one Change); it reads and observes as `_apply` does."""
    module, faction = composition.require(world_q.ARMY), rec.subject_matter["faction"]
    base, deserted = world_q.army_read(w, rec)
    try:
        if args:
            new = _unit_of(w, a, base, faction, args, res, rec.id)
        else:
            new = module(ArmyCommand(base, "recruit", _step_facts(w, a, rec, res, raising=True)))
            if new != base:
                new = module(ArmyCommand(module(ArmyCommand(new, "form", {})), "assign", {}))
    except ValueError as why:
        return short_of(a, str(why))
    if new == base:
        return short_of(a, "nobody there can be raised now")
    state = world_q.army_state(w, rec.id, a.actor, new)
    observed = (tuple(Observation(rec.id, f"{DESERTED_STEM}{unit}", n) for unit, _c, n in deserted)
                + tuple(Observation(rec.id, f"{stem}:{a.actor}", state[stem]) for stem in ARMY_STATE_STEMS))

    def perform() -> None:
        rec.subject_matter = new
    return Change((Subject.entity("records", rec.id, "army.recruited", observed=observed), *_towns_levied(w, rec.id, base, new)), perform)


def _towns_levied(w: "World", rid: str, base: dict, new: dict) -> tuple:
    """THE TOWNS AN ACT RAISED MEN FROM, one subject each, named by the town, with how many men of it came (ORDERS: a muster draws on several in one act, and each is to know it). What moves is the army's paper, as for a
    death that empties a seat (`state/gate.py::Subject.seat`): the town's own row is not written, its people only stand under arms."""
    def men(record: dict) -> dict:
        out: dict = {}
        for c, n in (*((c, n) for c, _t, n in record["trained"]), *(row for u in record["units"] for row in u["assigned"])):
            if (town := world_q.settlement_at(w, world_q.lives_in(w.persons[c])) if c in w.persons else None) is not None:
                out[town] = out.get(town, 0) + n
        return out
    before, after = men(base), men(new)
    for t in [t for t in after if world_q.enemy_stands(w, world_q.enclosing_territory(w, t) or t)]:
        del after[t]          # with an enemy on its land its men are raised for the town itself: nothing was taken from it
    return tuple(Subject(t, (ENTITY, "records", rid, None), MEN_LEVIED, (Observation(t, LEVIED_STEM, after[t] - before.get(t, 0)),))
                 for t in sorted(after) if after[t] > before.get(t, 0))


@effect_for("recruit")
def _eff_recruit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """RAISE TROOPS. ONE ORDER RAISES A UNIT (v19 ARMIES): `troop_type` and `count` `from` a territory (`name` optional), the men who come formed into a new unit; naming no command, THE DOCTRINE'S STEP
    (`armyrecord.step`): the army raised toward its target from the cohorts the act's seat may levy, each count scaled by the band's share and rounded up, its men formed and assigned in the same act.
    The narrower command `cohort`, `troop_type`, `count` puts that cohort's men into the trained pool, to be formed and assigned by hand.

    The spoken command's limit is the module's (`troop_types/recruitment.py::recruit_limit`): the cohort's weight bounds how many can
    be under arms, and the best Site of the troop type's own kind in the cohort's residence bounds how many of that
    type, and what the cohort has already given to any OTHER army counts against it. This effect supplies those
    facts and refuses what the cohort cannot be: no Person, not a cohort (`weight` of 1 is an individual, whose
    household is not an army's population), or not raisable by the army's faction (`world_q.raisable_by`: it governs
    where the cohort lives, or the cohort is committed to it)."""
    rec = _army(w, a)
    if rec is None:
        return NO_CHANGE
    args = _payload(a, "cohort", "troop_type", "count", "from", "name")
    if not args or "from" in args:                       # no command: the doctrine's step (none to take is the module's decline, refused under `write`); `from`: a unit raised in one order
        return _raise(w, a, rec, args, res)
    cohort = w.persons.get(args.get("cohort")) if isinstance(args.get("cohort"), str) else None
    # B21.59 (`06_FA_levy_through_the_seat_B` edit 3): men are levied THROUGH A SEAT -- the seat the act names (`a.via`) is a muster seat of the
    # army's faction whose purview reaches where the cohort lives (`may_levy`), beside `raisable_by` (the faction governs that ground, or the
    # cohort is committed to it: a Query, which the gate may not import).
    faction = rec.subject_matter["faction"]
    if (len(args) != 3 or cohort is None or not cohort.weight > 1
            or not may_levy(w, a.actor, a.via, cohort.id, faction) or not world_q.raisable_by(w, cohort.id, faction) or world_q.barred_from_raising(w, faction, cohort.id)):
        return NO_CHANGE
    # B07.02 (18-A edit 5), B22.21: the turnout is the band's share of the `count` asked for (`_scaled`; no band, or a full one, is all of it): the one `task_fraction` table.
    if isinstance(args["count"], int):
        args = dict(args, count=_scaled(args["count"], res))
    args = dict(args, weight=cohort.weight, sites=world_q.training_sites(w, cohort.id),
                full=w.fixtures.get("condition_scale"), others=_claimed(w, a, rec.id, faction))
    return _apply(w, a, "recruit", args, "army.recruited", res)


@effect_for("form_unit")
def _eff_form_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """FORM A UNIT: an empty, named one of `troop_type` (and optionally a `role` from the type's menu); or, naming none, the doctrine's step (a unit of each kind of trained troop that has none)."""
    return _apply(w, a, "form", _payload(a, "name", "troop_type", "role"), "army.formed", res)


@effect_for("assign_troops")
def _eff_assign_troops(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """ASSIGN TROOPS: move `count` trained troops of `cohort` into unit `name`, or out of it when `count` is
    negative. No man is created or lost. Naming none, the doctrine's step: every trained man into the weakest unit of his kind (a Partial band moves half, B22.05's recall among them: the men a unit holds
    absent are `armyrecord.restore`'s, written by the read)."""
    return _apply(w, a, "assign", _payload(a, "name", "cohort", "count"), "army.assigned", res)


@effect_for("disband_unit")
def _eff_disband_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """DISBAND A UNIT: remove unit `name`; its troops return to the trained, unassigned pool. Naming none, the doctrine's step:
    every unit under the rout floor that no trained man waits to fill."""
    return _apply(w, a, "disband", _payload(a, "name"), "army.disbanded", res)


@effect_for("discharge_troops")
def _eff_discharge_troops(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """DISCHARGE TROOPS: send `count` trained, unassigned troops of `troop_type` from `cohort` home; they leave the army
    and stop counting against the cohort's cap. B21.59: through a seat, as `recruit` is -- the act's `via` must be a muster seat of the army's
    faction whose purview reaches where the cohort lives (`may_levy`); `raisable_by` is not asked, so a lord can send home men whose ground
    his faction has since lost. B22.21: naming no command, the doctrine's step (what the army holds over its target, and every man of a cohort the seat may no longer levy).
    v19 ROLLS: no die, so the whole count goes."""
    rec, cohort = _army(w, a), _payload(a, "cohort").get("cohort")
    if rec is None:
        return NO_CHANGE
    if not _payload(a, "cohort", "troop_type", "count"):
        facts, base = _step_facts(w, a, rec, res), world_q.army_read(w, rec)[0]
        if world_q.cut_too_small(base, facts):
            return short_of(a, "the army would be left too small to be one")
        return _apply(w, a, "discharge", facts, "army.discharged", res)
    if not isinstance(cohort, str) or not may_levy(w, a.actor, a.via, cohort, rec.subject_matter["faction"], raising=False):
        return NO_CHANGE
    return _apply(w, a, "discharge", _payload(a, "cohort", "troop_type", "count"), "army.discharged", res)


def faction_officers(w: "World", faction: str) -> tuple:
    """The persons of `faction` who may command a unit (B20.17, 27D-3): its members who are people, a cohort being a body of men and no officer. The one reading, the verb's
    refusal and the menu's closed set both ask it."""
    return tuple(p for p in world_q.members(w, faction) if not w.persons[p].is_cohort)


@effect_for("order_unit")
def _eff_order_unit(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """ORDER A UNIT OR THE ARMY: set unit `name`'s `role`, `posture`, `target`, `standing_orders` and `post` (a post of the army's formation; B20.10: a doctrine's row names one)
    (`((trigger, behaviour), ...)`, the closed sets `battle_orders.json` exports; a field the payload leaves out is unchanged), and (B20.17) its `officer`, a person of the
    faction (`faction_officers`, handed to the module as the fact the closed set is), or the army's `strategy` alone, or the unit it rides with, `commander_post`, alone, or (B22.24) its `footing` or
    `doctrine` alone. Naming none, he drills the unit `world_q.unit_to_drill` names, where it names one (`ED-IN-0627`: a season's drill, one step); else the doctrine's step: each unit's fields that differ from its doctrine row, and the footing the wars he has heard of want (`world_q.footing_wanted`), which comes before the drill."""
    args = _payload(a, "name", "role", "posture", "target", "standing_orders", "post", "officer", "strategy", "commander_post", "footing", "doctrine")
    rec = _army(w, a)
    if rec is None:
        return NO_CHANGE
    footing = world_q.footing_wanted(w, a.actor, rec.subject_matter["faction"])
    settled = rec.subject_matter.get("footing", "peace") == footing           # a war is made ready for, and an army stood down after one, before anybody is drilled
    if not args and settled and (unit := world_q.unit_to_drill(w, w.persons[a.actor], rec.id)) is not None:       # `ED-IN-0627`: a season's drill
        return _apply(w, a, "drill", {"name": unit, "tick": w.tick}, "army.drilled", res)
    if not args:
        args = {"footing_wanted": footing}
    if "officer" in args:
        args["persons"] = faction_officers(w, rec.subject_matter["faction"])
    return _apply(w, a, "order", args, "army.ordered", res)
