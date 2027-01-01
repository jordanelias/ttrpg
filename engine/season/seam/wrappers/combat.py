"""THE IN-SIDE OF THE PERSONAL-COMBAT SEAM — the seam CALLS the engine that owns the prize.

This module is the HOST (plan position `31b`, A-25): the input builder `combat_input` (`World` ->
`queries/inputs.py::PersonalCombatInput`: the two parties, each one's derived `end`, the wound
quantities to lift) and the adapter `resolve`, which keeps the PARTY-GAP refusals and the seed, calls
the module entry the prize row names (`module_entry:`, registered in `manifest.MODULE_ENTRIES` from its
composition row) and interprets the `CombatOutcome` that comes back (`queries/inputs.py`) -- the wound state with its
refusal, the surrender, the decisive beat and the rounds fought -- and returns the scene's trace beside them (PC-06
M-1). No winner crosses: the integer `wrapper.fight` returns is not lifted (B14.01). The fight itself is
`modules/combat/fight.py`, reached by string; it, not this module, constructs the `Combatant`s and runs their rounds (`fight_round` over `wrapper.engagement`).

⚠ JORDAN, 2026-09-02: *"kill / wound points towards a seam that should be calling in the personal
combat system."* The seam calls the engine; it does not resolve the subsystem by name and refuse.

WHAT THIS IS, AND WHAT IT DELIBERATELY IS NOT
---------------------------------------------
`references/module_contracts.yaml` declares `combat` (plan position `30`; the PROVIDER this module
registers keeps the name `personal_combat`) with `sim_module: modules/combat/` and `resolver: d_sigma`. Its public entry point is
`wrapper.fight(A, B, ...) -> int` (`modules/combat/wrapper.py`) — `+1` A wins, `-1` B wins, and
**`0` UNRESOLVED, which is a RULING and not a failure**: *"NO automatic tiebreak (Jordan
2026-06-02): if neither fighter is felled, the round ends UNRESOLVED... an undecided fight is a
legitimate outcome."*

This module does not decide anything about combat. It derives two parties, hands them to that
engine with a deterministic RNG, and returns what the engine says. Every combat rule stays in
the engine (`modules/combat/`), which this chain may read and may not edit.

⚠ THE LOADER: `composition.require("combat.fight")`, the module entry's own row. This module reads it only for
`engine()`, the availability probe its tests skip on; the roster check below reads the closed set of terms through the row `combat.duel_terms`. The adapter's typed refusal
`ENGINE-UNAVAILABLE` is the unregistered entry's (no driver constructed in the process), as in `sigma.py`.
⚠ THE PARTY DISCIPLINE FOLLOWS `combat_bridge.py` AS PRECEDENT (§0:
*answered by precedent — the tree has already decided this shape somewhere else*): set a field only from
something the actor genuinely has (his authored attributes, PC-06 K-1), leave every
other field at the class's own constructor default, and return a typed gap rather than fabricate a party. The
`Combatant` defaults it names — strength 4, agi 4, end 4, att 3, spirit 3, focus 3, disp 4,
weapon `arming`, armor `light`, tradition `none` — are the class's, not this module's. The record carries
each party's kit (CP-T03-03) and skill score (CR-85, `combat_input`).

⚠ THE ONE FIELD THE SEAM COMPUTES IS `end`, FROM `body_band_penalty`, AND IT INVENTS NO NUMBER. A
`Person` carries `body`, an int on the condition scale, and `attributes` (PC-06 K-1: those ride
whole on `PersonalCombatInput.attributes` and the module maps them by PC-14's `registry_key`, an
absent key at the class default). The tree already owns the body → bands reading: `body_band_penalty`
counts how many `band_floors["body"]` floors a person has fallen below (0 at full operations, +1 per
band), and `H-38` closed with *"`Site.condition` is the model"* so that table is the registered one.
`end` is the Combatant field that reading belongs to — it drives `wound_interval`, `max_wounds` and
`health_full`, i.e. how much punishment the body takes. A healthy person gets his authored
`attr.body.endurance`, else the class default; each band costs one.
Which field the penalty lands on is the injected part and is registered (`H-97`); the magnitude is
not invented, because the bands already exist.

⚠ THE SEAM DOES NOT MINT A DEGREE — IT READS ONE. JORDAN, 2026-09-03: *"kill/wound degrees should be
directly taken from scene combat, which is what actually needs to be called when kill/wound is
considered."*

  `wrapper.fight` returns `+1 / -1 / 0` and THROWS AWAY WHAT IT COMPUTED. But the module entry constructs
  `A` and `B` and still holds them after the call, and each carries a `WoundTracker` (`.wt`) with
  `felled`, `wounds`, `max_wounds`, `health_remaining` and `health_full`. The severity of the
  outcome was computed by scene combat and is sitting on objects the entry owns.

**So the degree is READ OFF THE SCENE, not mapped from a winner.** It invents nothing: the module entry reads
each Combatant's tracker after the fight into a `PartyWounds`, and this module lifts that into `wound_state`.

⚠ WHAT IS STILL REGISTERED, NARROWED RATHER THAN CLOSED (`H-98`). The engine distinguishes exactly
two terminal states — DECIDED (`result != 0`; `wrapper.fight` sets a result when a fighter is
felled, or when an unrefused §11.4 yield ends the scene, which `surrender` on the result carries) and UNRESOLVED (`result == 0`, *"an undecided fight is a legitimate outcome"*, Jordan
2026-06-02) — and the wound counts grade the second. What the DATA does not carry is any
separation of a decisive win from a narrow one beyond wound count on the victor. So the bands
below the felled/unresolved split are the remaining decision, and they are edges over a quantity
that exists rather than a mapping between types that do not meet.
"""
from __future__ import annotations

import copy
import dataclasses
from types import SimpleNamespace
from typing import Any, Callable, Optional
from weakref import WeakKeyDictionary

from engine.dice_engine.draw import Draw
from engine.dice_engine.sigma_leverage import levels_to_net_sigma

from ...data.rosters import ESTIMATE_OUTCOMES, FELLED, SEEN_COMING_KEY, WOUND_QUANTITIES, capability_rows, require_use_site, when_holds
from ...data.rosters import CONTEXT_KEY
from engine.dice_engine.dice_engine import Degree
from ...data.verbs import CONTEXT_TERMS, DETAINEE_CLASS, DUEL_TERMS_BY_VERB, ENEMY_CLASS
from ...decision import body_band_penalty
from ...gaps import Forbidden, Unspecified
# ⚠ THE LEAF, NOT THE PACKAGE'S RE-EXPORT. `manifest/providers.py` imports nothing, so no import
# here closes a loop back into this package (`_entry.py` says the same of the entry lookup).
from ...manifest.providers import provider
from ...queries import person_q
from ...queries.inputs import DECIDE_ROLE, CombatOutcome, MortalResult, PartyWounds, PersonalCombatInput, PlayHost
from ...queries.world_q import detainees_held, enemies_heard, home_of, kit_of, mortal_terms, ruler_spared, stakes_of
from ...decision.options import expected_by
from ...state.carriers import Question, interior_of
from ....substrate import combat_kit, composition
from ....substrate.descriptors import attribute_key
from ...state.ids import draw_factory
from ...state.world import canonical
from ..ladder import COMBAT_BANDS, party_degree
from ._entry import entry_for, played_by
from ._estimate import rng_of, samples_of
from .pool import FIGHT_DICE_SITE, addends_of, pool_pair, score
from .sigma import ADVANTAGE_SOURCES, CAPABILITY, EDGE, WOUNDS, _held_at

_END_KEY = attribute_key("Endurance")      # the registry key of `end` (`descriptors`, the one owner), not a typed literal
assert _END_KEY, "descriptors names no Endurance attribute: party_end would read the default for every person"
# The fight's default for `end` is the combat module's, read once from its typed export through `substrate/combat_kit.py`
# (the artifact's one reader; section `attributes`); the registry's `default: 1` is the sheet scale's floor, a different fact.
_END_DEFAULT = combat_kit.END_DEFAULT
_STRENGTH_KEY = attribute_key("Strength")  # the registry key of `strength` (B18.07): the figure `short` is taken against, the one the module maps to `Combatant.strength`
assert _STRENGTH_KEY, "descriptors names no Strength attribute: party_short would read the default for every person"
_PROVIDER = "personal_combat"
_PRIZE = "the body"                 # the prize row this provider deals (`rosters.yaml`)
PROVIDER = _PROVIDER                # the name `odds_of` asks `_rolled_as` for (a prize row's `provider:`)


def engine() -> Optional[Callable]:
    """The module's `fight` callable, which the composition row `combat.fight` resolves, or `None` when its resolution RAISES (a load failure
    is an absent engine). An AVAILABILITY PROBE only -- the adapter below never calls the engine through it. `composition.require` caches a
    success itself, and the resolution is lazy, so the tracer still imports where the engine tree is absent."""
    try:
        return composition.require(DECIDE_ROLE)
    except Exception:
        return None


_CARRIED_MODELS = ("endurance_cut", "level")      # `Fixtures carried_wound_model`'s two arms (H-434); the control first


def _carried_level_model(fx: Any) -> bool:
    """True under `carried_wound_model` `level` (A-8), False under the control `endurance_cut`; any other value is refused by name, never read as the control."""
    model = fx.get("carried_wound_model")
    if model not in _CARRIED_MODELS:
        raise Unspecified(f"`Fixtures carried_wound_model` is {model!r}, and the arms are {list(_CARRIED_MODELS)}", "data/fixtures.py",
                          needs="one of the two arms", law="B05.61 (`UPR` §3 edit 1; H-434)")
    return model == "level"


def _carried_of(person: Any, fx: Any) -> float:
    """A party's wound carried into the fight as a SIGNED net sigma (B05.61, `UPR` §3 edits 2 and 3): the `wounds` advantage source's
    AGAINST-list for his own `body` and `body_ceiling`, summed by `levels_to_net_sigma`, the sum `advantage_sigma` takes (negative: his own wound is a level
    against his own rolls). The one-member read: `effort`, `capability` and the room's sources bring nothing to a fight [ASSUMPTION; basis: the source's
    "from the `wounds` advantage source ... computed host-side by the one reader"]. `0.0` where `wound_level` is None (the source's control) or he has lost
    less than one `wound_step`. The size is the season's own `wound_level`, never a constant of the module's."""
    _for, against = ADVANTAGE_SOURCES[WOUNDS](fx, {"body": person.body, "body_ceiling": person.body_ceiling})
    return float(levels_to_net_sigma([], against))


def party_end(person: Any, fx: Any) -> int:
    """A `Person`'s `Combatant.end` (`H-97`): the `attr.body.endurance` he HOLDS (authored, or drawn by
    `state/carriers.py::generated_attributes` and seated by `build_realm(cast_attributes=True)`; the class default only where he holds none) less
    one point per body band. The other attributes ride on `PersonalCombatInput.attributes` and the module maps
    them (PC-06 K-1). The module entry builds the `Combatant` from this number (`modules/combat/fight.py`).

    UNDER `carried_wound_model` `level` (B05.61, A-8) NO BAND IS CUT: the authored Endurance arrives whole, so Health, Wound Interval and Max Wounds are
    an unwounded man's, and the wound rides on `PersonalCombatInput.carried` as a level (`_carried_of`). Under the control `endurance_cut`, as before."""
    bands = 0 if _carried_level_model(fx) else body_band_penalty(person, fx)
    # `end`'s default in a fight is the combat export's (`_END_DEFAULT`), not a copy of it. One band = one point, floored at 1: a dying
    # person still fights, which is the same floor `decision.budget` applies for the same reason.
    base_end = person.attributes.get(_END_KEY, _END_DEFAULT)
    return max(1, base_end - bands)


def party_short(person: Any, kit: tuple) -> tuple:
    """A party's `PersonalCombatInput.short` entry (B18.07): `(short with the primary in hand, short with the secondary in hand)`, each the
    Strength points under `combat_kit.carry_demand` he is, `combat_kit.shortfall`, the one rule, evaluated here because the module imports
    nothing of the carry rule. His Strength is the one the module will build him at: the authored `attr.body.strength` he HOLDS, else the combat
    export's default (`STRENGTH_DEFAULT`, as `party_end` reads Endurance); `kit` is `kit_of`'s `(primary, secondary, armor)` (B18.08), and the
    pairing is `combat_kit.short_pair`'s: with the primary in hand he carries the secondary, and the reverse. A kit with no secondary
    carries nothing, so the first is the harness's alone, the charge `act_cost` always made, and the second is `None`."""
    primary, secondary, armour = kit
    return combat_kit.short_pair(primary, secondary, armour, person.attributes.get(_STRENGTH_KEY, combat_kit.STRENGTH_DEFAULT))


_MORTAL_SITE = require_use_site("mortal")    # the `capability_use_sites` site whose `edge` rows `_mortal_operands` reads (B15.07)
_MORTAL_PURPOSE = "fight.mortal"              # the mortal draw's purpose in its key (PHY_A A3, A-30): one draw per felled party per tick


def _tender_value(w: Any, pid: str, fought: tuple, row: Any) -> Any:
    """THE `tender` SIDE OF A `mortal` ROW: the most of `row.key` held by a person at `pid`'s place (`home_of`, the one owner of where a person is)
    who is neither of the two who fought (`fought`) and for whom the row's `when` holds; `None` where nobody there holds any. The place map is
    built only when someone holds the key, so a realm where nobody holds it pays one pass over the persons."""
    held = [(q, v) for q in w.persons if q not in fought
            and (v := _held_at(w.persons[q], row, row.key, "")) is not None and when_holds(row, w.persons[q])]
    if not held:
        return None
    homes = home_of(w)
    here = homes.get(pid)
    at = [v for q, v in held if here is not None and homes.get(q) == here]
    return max(at) if at else None


def _mortal_operands(w: Any, pid: str, fought: tuple, terms: str, keyed: bool = True, cause: str = "", picture: Any = None) -> tuple:
    """ONE PARTY'S `PersonalCombatInput.mortal` ENTRY (B15.07, PHY_A A3): `(pool, obstacle, levels_for, levels_against, key)`, read, never rolled.
      * `(pool, obstacle)` -- `world_q.mortal_terms(w, pid, terms, party_end(person, fixtures))` (B15.06): the one pool rule on the untrained
        default and `mortal_wound_ob[terms]`; a term outside `mortal_causes` is refused there;
      * the levels -- the `mortal` site's `edge` rows (`rosters.yaml: tables.capability_uses`) summed by the ONE `edge` reader
        (`ADVANTAGE_SOURCES[CAPABILITY]`, as `loop/resolve.py::_crisis_net_sigma` reads the crisis site): an `actor` row at what the felled man
        holds (his Endurance as the governing attribute, A-7), a `tender` row at what his best tending ally holds (`_tender_value`); then the
        `wounds` source's levels against him for his body band (A-8, as `_carried_of` and the mark roll read it).
        ⚠ HIS HELD ENDURANCE, NOT `party_end`: under `carried_wound_model` `endurance_cut` `party_end` has already taken a point a body band, and
        the band is charged here once, as levels (one ladder for one quantity, CLAUDE.md §0.06 S). `party_end` is passed to `mortal_terms`, whose
        signature carries it for the spell's caller and which reads it for neither number;
      * `key` -- the key of `(world_seed, tick, pid, "fight.mortal:<cause>")` through the one draw owner (`state.ids.draw_factory`, A-30): never
        the scene's stream. `cause` is the causing act's id (`resolve`'s `causes[0]`), as the scene's own key carries it: a man felled in two
        scenes of one tick draws twice, one draw per key (S33, *unique per DRAW*) [ASSUMPTION; low; PHY_A writes the key without the cause;
        revert: drop it, and a second felling in a tick repeats the first's draw]. `keyed=False` (a sampled estimate, `fight_estimate`) carries `None`: the module then draws off the estimate's own private
        stream, so an estimate never reads the dealt draw.
      * `picture` -- what stands in for him where the draw reads his BODY band (`body`, `body_ceiling`): `None` is the world's person; a believer's
        estimate passes `believed_picture`'s (`combat_input`), so the band the mortal roll charges is the believer's picture of him, as `ends` and
        `carried` are, never the world's.
    Any other `side` on a `mortal` row is refused by name."""
    p, fx = w.persons[pid], w.fixtures
    body_of = p if picture is None else picture
    pool, ob = mortal_terms(w, pid, terms, party_end(p, fx))
    reads = []
    for row in capability_rows(_MORTAL_SITE):
        if row.role != "edge":
            continue
        if row.side == "actor":
            holder, value = p, _held_at(p, row, row.key, "")
        elif row.side == "tender":
            holder, value = p, _tender_value(w, pid, fought, row)
            if value is None:
                continue
        else:
            raise Unspecified(f"a `mortal` row has side {row.side!r}", "rosters.yaml -- tables: capability_uses",
                              needs="`side: actor` or `side: tender`", law="B15.07 (PHY_A A3) -- the draw reads the felled man and his tending ally")
        if row.side == "tender" or when_holds(row, holder):
            reads.append((row, row.key, value))
    cap_for, cap_against = ADVANTAGE_SOURCES[CAPABILITY](fx, {EDGE: tuple(reads)})
    _subject, wound_against = ADVANTAGE_SOURCES[WOUNDS](fx, {"body": body_of.body, "body_ceiling": body_of.body_ceiling})
    return (pool, ob, tuple(cap_for), tuple(cap_against) + tuple(wound_against),
            draw_factory(w.world_seed, lambda: w.tick)(pid, f"{_MORTAL_PURPOSE}:{cause}").key if keyed else None)


def duel_terms_of(verb: str, stakes: Optional[str] = None, context: Optional[str] = None) -> Optional[str]:
    """THE TERMS A VERB'S SCENE IS FOUGHT UNDER (CP-T03-09; `rosters.yaml: duel_terms`), or `None` for a verb the
    roster does not name (its fight is lethal: `PersonalCombatInput.terms`' own default is the one place that says so).

    v10 PC-10b: `stakes`, a standing challenge's term (`queries/world_q.py::stakes_of`, `rosters.yaml:
    challenge_terms`), when the act fights under one -- THE SAME FIELD AND THE SAME CHECK, no second path. `None`
    (no challenge, or a challenge naming no stakes) falls through to the verb's roster line.

    B15.08 (PHY_A A3): `context`, the context of violence that formed the act (its payload's `CONTEXT_KEY`, set by `opening_set`), is the
    LAST of the three: a verb the `duel_terms` roster names keeps its line, and a verb it does not name is fought under
    `rosters.yaml: context_terms`' line for its context. THE ONE PATH, `duel_terms[verb]` else `context_terms[context]` else `None`
    (the record's lethal default). Checked against the engine's tuple like the others.

    ⚠ THE CLOSED SET IS THE ENGINE'S, AND THE CHECK IS AGAINST IT, NEVER A COPY: the term must be a member of
    `modules/combat/wrapper.py::DUEL_TERMS`, read through the composition row `combat.duel_terms`, and a value outside it REFUSES here naming
    the roster (`engine/season/data` cannot import the module, so the seam, which may reach it, is the first place
    the roster meets the tuple). Engine absent: the unchecked term goes on and the call is refused as
    `ENGINE-UNAVAILABLE` by `entry_for`, so a bad term cannot reach a fight."""
    by_verb = DUEL_TERMS_BY_VERB.get(verb)
    term = stakes if stakes is not None else by_verb if by_verb is not None else CONTEXT_TERMS.get(context)
    where = "challenge_terms" if stakes is not None else "duel_terms" if by_verb is not None else "context_terms"
    if term is not None and engine() is not None:
        closed = tuple(composition.require("combat.duel_terms"))
        if STOPS_AS.get(term, term) not in closed:
            raise Forbidden(
                f"`rosters.yaml: {where}` names {verb!r}: {term!r}, which is not one of the engine's "
                f"{closed}", "rosters.yaml",
                needs="a term in `modules/combat/wrapper.py::DUEL_TERMS`",
                law="CP-T03-09 -- a season roster is checked against the engine's closed set, not re-declared")
    return term


def record_of(act: Any) -> Optional[str]:
    """THE RECORD AN ACT IS ABOUT: its `subject` operand (`None` for an act with no dict payload). The one reader for
    `resolve` (the fold's act, off the store, `_cause_act`) and `sigma.odds_of` (the act in hand)."""
    payload = getattr(act, "payload", None)
    return payload.get("subject") if isinstance(payload, dict) else None


def context_of(act: Any) -> Optional[str]:
    """B15.08 (PHY_A A3): THE CONTEXT OF VIOLENCE THAT FORMED AN ACT -- its payload's `CONTEXT_KEY`, which `opening_set` records on a
    `fight` Candidate (`None` for an act formed without one: a hand-built fold, a verb the decline does not govern)."""
    payload = getattr(act, "payload", None)
    return payload.get(CONTEXT_KEY) if isinstance(payload, dict) else None


def seen_coming(act: Any) -> bool:
    """B37.14 (the band table's Partial): DID THE TARGET SEE THE ACTOR COMING -- its payload's `SEEN_COMING_KEY`, which the access draw
    (`loop/encounter.py::_access`) sets on a Partial. `False` for every act it did not mark."""
    payload = getattr(act, "payload", None)
    return isinstance(payload, dict) and bool(payload.get(SEEN_COMING_KEY))


def _cause_act(w: Any, causes: list) -> Any:
    """THE CAUSING ACT, read off the act store (`World.acts`; RESOLVE records the act before it reaches the seam,
    `loop/resolve.py`), or `None` (no cause, a cause the store does not hold, or a world with no store)."""
    store = getattr(w, "acts", None)
    return store.get(causes[0]) if store is not None and causes else None


def _fight_score(w: Any, p: Any, verb: str) -> int:
    """A party's SKILL SCORE for the fight (B05.57, `UPR` §2 edit 2): `pool.score` (no attribute, no addend), `0` where the skill gives
    him none (`untrained: none`, a non-holder). It is what `ob_from_defender` opposes with and the base of his own pool. NOT `pool.faculty`,
    which applies the social pair (`pool_add`, `pool_floor`) and refuses a verb naming no `governing:` attribute (`fight` names none, B05.25)."""
    base = score(w, p, verb)
    return 0 if base is None else base


def believed_picture(w: Any, believer: Any, pid: str) -> tuple:
    """THE BELIEVER'S OWN PICTURE OF ANOTHER PERSON FOR A FIGHT (B14.24; `U5b_PC_residue` §8 item 1): `((weapon, secondary, armor), person)`, `person` standing in
    for him where the fight reads his body (`party_end`, `_carried_of`: `body`, `body_ceiling`, `attributes`). What the believer's ledger gives:
      * HIS KIT -- per field, his latest claim at `person_q.KIT_CLAIM + field`, else the world's where he has SEEN him (`person_q.has_seen`), else the
        Combatant's own default (`combat_kit.DEFAULTS`): a person who knows nothing of the opponent's kit gets the default kit, never the true one;
      * HIS WOUNDS -- his latest `person_q.BODY_CLAIM` (a man of that condition and no lasting mark), else the world's `body` and `body_ceiling` where
        he has seen him, else a man at the top of the condition scale, unmarked.
    Everything else of the opponent (skill score, pool addends, attributes) is read as the dealt fight reads it [ASSUMPTION; medium; Jordan to correct;
    revert: none needed, read-only]: the B14.24 item is the kit and the wounds. Reads `believer`'s ledger and the world only where the ledger says he has seen him."""
    other = w.persons[pid]
    seen = person_q.has_seen(believer, pid)
    held = dict(zip(("weapon", "secondary", "armor"), kit_of(w, pid))) if seen else {**combat_kit.DEFAULTS, "secondary": None}
    at = (w.tick, w.fixtures.claim_decay())          # B09.01: his claims are read faded at this tick, never as stored
    weapon, armor = (held[f] if (said := person_q.believed_kit(believer, pid, f, *at)) is None else said for f in ("weapon", "armor"))
    # B18.08: no claim names a secondary, so he has the world's where he has SEEN him (never the default's: none); a claim of a weapon that is the very one he
    # carries leaves nothing carried.
    kit = (weapon, None if held["secondary"] == weapon else held["secondary"], armor)
    wound = person_q.believed_body(believer, pid, *at)
    scale = w.fixtures.get("condition_scale")
    if wound is not None:
        body, ceiling = wound, scale
    elif seen:
        body, ceiling = other.body, other.body_ceiling
    else:
        body = ceiling = scale
    return kit, SimpleNamespace(body=body, body_ceiling=ceiling, attributes=other.attributes)


#: WOUNDS: A TERM OF THE SEASON'S OWN and the engine term it stops as. `force` ends at a yield as `yield` does, and takes a cause of death of its own
#: (`mortal_wound_ob["force"]`): nobody agreed to terms with a guard or an attacker.
STOPS_AS = {"force": "yield"}


def combat_input(w: Any, claimants: list, verb: str, record: Optional[str] = None, *, believer: Any = None,
                 mortal_keyed: bool = True, cause: str = "", context: Optional[str] = None,
                 terms: Optional[str] = None, seen: bool = False) -> PersonalCombatInput:
    """THE HOST INPUT BUILDER (plan position `31b`, A-25): `World` -> the frozen record the fight reads.

    Reads `w.persons` (the two claimants), `w.records` (a challenge's `stakes`, through `stakes_of`), `w.fixtures`
    and, for each party's `kits` entry, what his rungs store (`world_q.kit_of`, CP-T03-03: his holdings, else his
    residence; the Combatant default for a person who holds no arms while `rosters.yaml:
    arms_kinds` is empty, else `combat_kit.UNARMED`, B18.03), and each party's authored `Person.attributes` (PC-06 K-1), and nothing else; the module that consumes the record never sees `World`. Its precondition is the adapter's PARTY-GAP checks (`resolve`,
    below): two claimants, both persons.

    `verb` (CP-T03-09) is the act's verb and fills `terms` from `rosters.yaml: duel_terms` -- the ONE path a
    non-lethal term reaches the fight by (`duel_terms_of`). A verb the roster does not name leaves `terms` at the
    record's own default, `'death'`, so `fight` builds the record it always built.

    `record` (v10 PC-10b) is the Record the act is about (`record_of` the causing act); a `challenge` Record's `stakes`
    (`world_q.stakes_of`) fill the SAME field through the same `duel_terms_of`, so `accept` is fought under the
    challenge's terms; where it names none the verb's `duel_terms` line stands (`accept: blood`, v11 CR-87) and a
    verb the roster does not name is fought under `'death'`.

    `context` (B15.08, PHY_A A3) is the act's context of violence (`context_of`: its payload's `CONTEXT_KEY`); for a verb `duel_terms` does not
    name it fills the SAME field through the same `duel_terms_of`, from `rosters.yaml: context_terms` (a `crime` or `defence` fight under
    `yield`, a `war` fight under `death`). The act's payload reaches here as this one argument, from `fight_estimate`'s callers and `resolve`.

    `believer` (B14.24), a `Person` who is one of the parties, reads every OTHER party's kit and wounds as `believed_picture` has them (his ledger's,
    the world's where he has seen him, the default kit and an unhurt body where he knows nothing); his own are the world's, and a believer other than
    the target reads no `opener_edge` (what the target expected is the target's). `None` (the dealt fight
    and the display) reads the world's for both, as before.

    `verb` also fills the fight's TWO INPUTS (CR-85, ED-IN-0330; B05.57, `UPR` §2): `scores`, each party's skill score (`_fight_score`), and
    `addends`, each party's registered pool addends (`pool.addends_of`, the one sum `pool.faculty` takes), read from their owner `pool.py`
    (a leaf both this adapter and `sigma.py` import) and never copied. The pool is the module's: `pool_of(score, addends, pool_add,
    pool_floor)` with the fight row's two operands carried raw (`pool_add`, `pool_floor`), the Ob the opponent's skill score alone.
    `opposition_rate` stays `None` (B15.03): the module reads its own constant `MU_PER_DIE`, the same owner the social roll's fixture reads (`test_u1_two_inputs.py` pins the `None`). `carried` (B05.61, A-8) is each party's wound as a signed level (`_carried_of`), filled
    only under `Fixtures carried_wound_model` `level` -- where `party_end` also cuts no band; under the control `endurance_cut` it is `(0.0, 0.0)`. `fight`, `accept` and `capture` draw on the `arms` capability key
    (CP-T03-04, `rosters.yaml: verb_capability`); a person holding no such key reads the untrained score `pool_default`.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the design file; history stays] -- the CR-85 design is UNRATIFIED (ED-IN-0351).

    B15.10 (PC_A): `decisiveness` is each party's `person_q.decisiveness`, the yield roll's σ.

    B15.07 (PHY_A A3): `mortal` is each party's mortal-wound operands (`_mortal_operands`) at the fight's terms, always filled; the module draws
    them for a party the scene fells. `mortal_keyed=False` (`fight_estimate`) carries no dealt key, so a sampled estimate draws its mortal rolls
    off its own private stream and its shares are the dealt fight's distribution, the draw included.

    `terms` (the random-pairs instrument, `harness/pairs.py`) names the terms outright, in place of the roster's line for `verb`, so `mortal`'s
    obstacle is read at the terms the pair is fought under; `None` (every other caller) takes `duel_terms_of`'s one path.

    `seen` (B37.14's Partial band) is the causing act's `seen_coming`: the target saw the actor coming, so -- `expected_by`'s second
    source -- the opener has no edge. `False` (every caller but `resolve`, and every act the access draw did not land Partial) reads as before."""
    a_id, b_id = claimants[0], claimants[1]
    terms = terms if terms is not None else duel_terms_of(verb, stakes_of(w, record), context)
    pa, pb = w.persons[a_id], w.persons[b_id]
    # WHOSE KIT AND WOUNDS THE FIGHT READS: the world's (`kit_of`, the person), or -- `believer` named, B14.24 -- his OWN picture of every party but himself
    (ka, ba), (kb, bb) = ((kit_of(w, pid), p) if believer is None or pid == believer.id else believed_picture(w, believer, pid)
                          for pid, p in ((a_id, pa), (b_id, pb)))
    pool_add, pool_floor = pool_pair(w.fixtures, FIGHT_DICE_SITE)      # the fight row's `dice` names the two fixtures, as the social roll's does
    # B37.15 (`UPR` §6 edit 2; D-41 B, after A-16): THE OPENER'S EDGE -- `Fixtures surprise_level` where the target (`b_id`, the second claimant) did
    # not expect the actor (`options.expected_by` over his frozen interior: what he expected is his own), else `None`. The `Enemy` and `Detainee`
    # classes the `war` and `crime` readers read are stamped here as `questions_for` stamps them (`enemies_heard`, `detainees_held`), on a question
    # that carries nothing else. `None` (the control) reads nothing; B98.51 ships `moderate`.
    # `seen` (B37.14, a Partial access draw): he saw him coming, which expects him as `expected_by` does.
    # A `believer` other than the target (B14.24, an estimate on HIS picture) reads no edge: the target's interior is private to the target, no
    # ledger reader gives the believer it, and `believed_picture`'s rule for what his ledger does not give is the record's own default (`None`).
    level = w.fixtures.get("surprise_level")
    opener_edge = None if level is None or seen or (believer is not None and believer.id != b_id) or expected_by(
        interior_of(pb, w.tick, w.fixtures.claim_decay()), a_id,
        Question(f"q:expects:{b_id}", "need", (), b_id, classes=tuple((e, ENEMY_CLASS) for e in enemies_heard(w, pb))
                 + tuple((d, DETAINEE_CLASS) for d in detainees_held(w, pb))), w.fixtures) else level
    return PersonalCombatInput(
        claimants=(a_id, b_id),
        ends=(party_end(ba, w.fixtures), party_end(bb, w.fixtures)),
        wound_quantities=tuple(WOUND_QUANTITIES),
        kits=(ka, kb),
        short=(party_short(pa, ka), party_short(pb, kb)),   # B18.07: each party's shortfall against what he carries, the DEALT person's Strength (the module builds him from `pa`/`pb`'s attributes) at the kit fought with
        scores=(_fight_score(w, pa, verb), _fight_score(w, pb, verb)),
        addends=(addends_of(w, pa, verb), addends_of(w, pb, verb)),
        pool_add=pool_add, pool_floor=pool_floor,
        carried=(_carried_of(ba, w.fixtures), _carried_of(bb, w.fixtures)) if _carried_level_model(w.fixtures) else (0.0, 0.0),   # B05.61: `level` only
        opposition_rate=None,               # stays None (B15.03): the module reads its own constant `MU_PER_DIE`, the same owner as the social roll's fixture (A-71)
        **({} if terms is None else dict(terms=STOPS_AS.get(terms, terms))),
        # B15.07: each party's mortal-wound operands at the terms the fight is fought under (the record's own default where the roster names none)
        # `wound_harm_model: total` is the control in which ANY wound kills: a man the draw spared would be removed by the arm all the same, with
        # no `person.died` (no party is Felled to license it), so the control runs with no draw -- a felling is the death, as before B15.07.
        mortal=() if w.fixtures.get("wound_harm_model") == "total" else tuple(
            _mortal_operands(w, pid, (a_id, b_id), terms or PersonalCombatInput.terms, mortal_keyed, cause, picture)
            for pid, picture in ((a_id, ba), (b_id, bb))),   # the body band is the picture's (`ba`, `bb`: the person himself, or the believer's picture of him)
        # B15.10 (PC_A, A-24; B10's reader `person_q.decisiveness` is in the tree): each party's σ for the yield roll, read as the development sheet
        # reads it (`decision/sheet.py`: at the chooser's scar shift, hold and mass), so one quantity has one reading. The dealt party's own, never the believer's picture.
        decisiveness=tuple(person_q.decisiveness(p, w.fixtures.get("scar_weight_shift"), hold=w.fixtures.get("scar_hold"),
                                                 mass=w.fixtures.get("scar_primary_mass")) for p in (pa, pb)),
        # PC-06 K-1: the attributes each party HOLDS (authored or drawn), whenever either party holds any -- under the
        # shipped build (`cast_attributes=True`) every person does, so this always passes them; the field's default (the
        # record as it was) is reached only where neither holds one.
        **({} if not (pa.attributes or pb.attributes) else dict(attributes=(dict(pa.attributes), dict(pb.attributes)))),
        opener_edge=opener_edge)


def _party_gap(a: str, b: str) -> dict:
    """The refusal of a fight that is not between two persons (one id as both claimants, or an id the world does not hold): the one
    spelling `fight_estimate` and `resolve` share."""
    return dict(status="PARTY-GAP", why=f"personal combat needs two persons; got {a!r} / {b!r}", module=_PROVIDER)


#: `{World: {what an estimate reads: its answer}}` for the World's current tick (`fight_estimate`): five times a season a person weighs the same fights, each worth dozens of them fought out.
_ESTIMATES: WeakKeyDictionary = WeakKeyDictionary()


def fight_estimate(w: Any, actor: str, via: Any, target: Optional[str], verb: str = "",
                   record: Optional[str] = None, *, believed: bool = False, context: Optional[str] = None) -> dict:
    """THE ODDS A FIGHT WOULD DEAL, SAMPLED LIVE (CP-T03-05; `-08` AM-C-02; MODE (a), THE PLAYER'S DISPLAY ONLY).

    Builds the real `PersonalCombatInput` (`combat_input`, so the fight is the one `resolve` deals when it is AUTOMATED (a fight the player plays turn by turn can end undecided on his withdrawal, which the shares do not assume): the same
    `end`s and the same `terms`: `verb`'s, from `rosters.yaml: duel_terms`, the one path), runs the module entry `estimate_samples` times, and returns the SHARES of the
    four ways a scene can end, `actor_felled`, `subject_felled`, `yielded` and `undecided`, which sum to 1
    (`status` `ESTIMATED`, beside the `samples` count). A refusal is `resolve`'s own dict (`PARTY-GAP`,
    `ENGINE-UNAVAILABLE`). `via` is accepted for the shape of the call and read by nothing today; `verb` names the
    `terms` (CP-T03-09), so a `capture` is sampled under the terms it is fought under, and `record` (the act's
    `subject`, as `resolve` reads it off the causing act) lets a challenge's `stakes` reach the sampler by the same
    `combat_input` path, so an `accept` is sampled under the terms it is fought under; `context` (B15.08, the act's
    `CONTEXT_KEY`) does the same for a `fight`'s `context_terms` line. CP-T04-08's `field_estimate`
    shares the fixture and the stream's key (`_estimate.py`).

    ⚠ THE RNG IS PRIVATE AND IS NOT A SEASON DRAW. It is built here from `H(world_seed, tick, actor,
    "estimate")` and never from `w.new_draw()` or the driver's generator, so the call reads `World` and writes
    nothing: `content_hash` is the same with it and without it, and the display is the same on every ask in a
    tick (a shown figure that moved on re-asking would be noise, not the odds). The fights are NOT the ones the
    fold will deal -- `resolve` seeds its own scene from the causing act -- so the shares are the distribution
    the scene is drawn from, not a forecast of the scene dealt.

    `believed` (B14.24, `U5b_PC_residue` §8) is THE ACTOR'S OWN ESTIMATE OF THE FIGHT, the caller `sigma.believed_chance` reaches by the
    `believed_estimate` role: the input is built on HIS PICTURE of `target` (`believed_picture`: his kit and wounds as his ledger gives them, the
    world's where he has seen him, the default kit and an unhurt body where he knows nothing), the sample count is `believed_fight_samples`
    (a belief is not a measurement: the display's `estimate_samples` stays the display's), the stream is keyed `(world_seed, tick, actor,
    "estimate.fight")` (A-30), and the return gains `subject_bands`, the share of the sampled scenes in which `target`'s own band
    (`ladder.party_degree`, the one grader, at `combat_wounded_above`) was each of `COMBAT_BANDS`. Reads and writes what the display does.

    ASKED TWICE IN A TICK ON THE SAME INPUT, IT IS SAMPLED ONCE. The stream is a function of `(world_seed, tick, actor, purpose)`, so an estimate is a pure function of the entry, its input
    record, the stream's key, the sample count and the grading edge; the answer is kept under exactly those (`_ESTIMATES`), for this World and this tick, outside the World. A kit, a wound, a
    skill or a belief that changes changes the record, and the fight is sampled again."""
    claimants = [actor, target]
    pa, pb = w.persons.get(actor), w.persons.get(target)
    if pa is None or pb is None or actor == target:
        return _party_gap(actor, target)
    n = samples_of(w, "believed_fight_samples" if believed else "estimate_samples")
    entry, refusal = entry_for(_PRIZE, _PROVIDER)
    if entry is None:
        return refusal
    inp = combat_input(w, claimants, verb, record, believer=pa if believed else None, mortal_keyed=False, context=context)
    purpose, edge = "estimate.fight" if believed else "estimate", w.fixtures.get("combat_wounded_above")
    tick, known = _ESTIMATES.get(w, (None, None))
    if tick != (w.world_seed, w.tick):
        known = {}
        _ESTIMATES[w] = (w.world_seed, w.tick), known
    key = (entry.fn, canonical(inp), actor, purpose, n, edge)
    if key not in known:
        known[key] = _sampled(entry.fn, inp, rng_of(w, actor, purpose), n, edge, actor, target, believed)
    return copy.deepcopy(known[key])


def _sampled(fight: Callable, inp: Any, rng: Draw, n: int, edge: float, actor: str, target: str, believed: bool) -> dict:
    """`fight_estimate`'s answer, fought out `n` times."""
    tally = dict.fromkeys(ESTIMATE_OUTCOMES, 0)
    bands = dict.fromkeys(COMBAT_BANDS, 0)
    worst = dict.fromkeys(("actor_beaten", "subject_beaten"), 0)     # v19 DUELS (DUEL-003): a fight that ends `undecided` still leaves one side beaten down, which the four outcomes hide
    for _ in range(n):
        got = fight(inp, rng)
        outcome, yielder = scene_outcome(got, actor, target)
        tally[outcome] += 1
        a_hurt, b_hurt = (party_degree(_wound_state(got.wounds.get(pid), got.mortal.get(pid)), edge) != COMBAT_BANDS[-1] for pid in (actor, target))     # the last band is the unhurt one
        worst["actor_beaten"] += outcome == "actor_felled" or yielder == actor or (yielder is None and a_hurt and not b_hurt)
        worst["subject_beaten"] += outcome == "subject_felled" or yielder == target or (yielder is None and b_hurt and not a_hurt)
        if believed:
            bands[party_degree(_wound_state(got.wounds.get(target), got.mortal.get(target)), edge)] += 1
    return dict(status="ESTIMATED", module=_PROVIDER, samples=n, **{k: v / n for k, v in tally.items()}, **{k: v / n for k, v in worst.items()},
                **(dict(subject_bands={b: v / n for b, v in bands.items()}) if believed else {}))


def scene_outcome(got: CombatOutcome, actor: str, target: str) -> tuple:
    """`(outcome, yielder)` -- HOW ONE SCENE THE MODULE ENTRY DEALT ENDED, THE ONE OWNER OF THAT READING (the random-pairs
    instrument reads a scene the way the display does).
    `outcome` is one of `ESTIMATE_OUTCOMES`; `yielder` is the id `got.surrender.by` names, `None` where
    nobody yielded. `got` is the entry's `CombatOutcome` (`wounds`, `surrender`).

    ⚠ THE FELLING IS `ladder.party_degree`'S VERDICT ON THE PARTY'S TRACKER, his mortal-wound draw mapped on as `resolve` maps it (B15.07: a
    felled man the draw stands up is no felling here, as in the dealt fight) (the walk `_eff_kill` writes by and
    `combat_degree` grades by; it refuses a missing tracker), NEVER the integer `wrapper.fight` returns (not lifted).
    That integer is the engine's own ending (B15.09: the riposte turns a felling on the trackers, so it no longer flips
    after them), and a felled man the mortal-wound draw stands up leaves it naming a winner the fold never grades by. A yield is read first; neither or both down is `undecided` (a draw has
    no one felled; a mutual felling names no one)."""
    a_down, b_down = (party_degree(_wound_state(got.wounds.get(pid), got.mortal.get(pid))) == FELLED for pid in (actor, target))
    if got.surrender is not None:
        return "yielded", got.surrender.by
    if a_down and not b_down:
        return "actor_felled", None
    if b_down and not a_down:
        return "subject_felled", None
    return "undecided", None


@provider("estimate", _PROVIDER)
def estimate(w: Any, act: Any, claimants: list, target: Optional[str]) -> Optional[tuple]:
    """THIS PROVIDER'S CASE FOR `sigma.odds_of`, MODE (a): the
    shares `fight_estimate` samples for the act, as `(actor felled, subject felled, yielded, undecided)`
    (`ESTIMATE_OUTCOMES`' order), or `None` for a party gap or a refusal. `claimants` is the fold's own derivation
    of the act's parties (`loop/sides.py::sides_of`, which `odds_of` calls once for every provider); `target` is
    unused here (the fight's second party is `claimants[1]`). Reads, draws and writes what `fight_estimate` does."""
    if len(claimants) < 2:
        return None
    got = fight_estimate(w, claimants[0], act.via, claimants[1], act.verb, record_of(act), context=context_of(act))
    return tuple(got[k] for k in ESTIMATE_OUTCOMES) if got["status"] == "ESTIMATED" else None


@provider("believed_estimate", _PROVIDER)
def believed_estimate(w: Any, believer: Any, act: Any, claimants: list, bands: Any, target: Optional[str] = None) -> Optional[float]:
    """THIS PROVIDER'S CASE FOR `sigma.believed_chance` (B14.24; `U5b_PC_residue` §8 item 1): the believer's chance that the person the act is aimed at
    (`claimants[1]`, the one its writes land on) ends the fight in ANY of `bands`, the sum of `fight_estimate(believed=True)`'s `subject_bands` over
    them: the resolver sampled on the believer's own picture of him (`believed_picture`), no closed form and no table. The bands are read by the
    scene's own grader (`ladder.party_degree`), so the figure is the chance of the cells the verb's `writes:` lands on the subject, as `believed_chance`
    reads the social roll's bands. `None` for a party gap or a refusal, for another's act (the believer is the act's first claimant), and for a band
    the combat ladder does not carry (no figure here speaks for it). `target` (B20.13: the role's sixth argument, the field's place) is unused here: the
    fight's second party is `claimants[1]`. READ-ONLY: a private stream and no season draw."""
    if len(claimants) < 2 or claimants[0] != believer.id or not bands or any(b not in COMBAT_BANDS for b in bands):
        return None
    got = fight_estimate(w, claimants[0], act.via, claimants[1], act.verb, record_of(act), believed=True, context=context_of(act))
    return sum(got["subject_bands"][b] for b in dict.fromkeys(bands)) if got["status"] == "ESTIMATED" else None   # the bands in the order asked, once each: a set sums in hash-seed order


# ⚠ THE OUTCOME'S SEVERITY, READ OFF THE COMBATANTS THE SCENE JUST FOUGHT WITH (Jordan
# 2026-09-03). No number is invented and no rule is re-implemented: every field below is a
# property the engine's own `WoundTracker` computes, on the objects the module entry constructed
# and lifted into a `CombatOutcome` before `fight()` collapsed the scene to an int (`modules/combat/fight.py`).
_NO_FIELD = object()    # `getattr`'s default for a roster member the lifted record lacks


def _wound_state(lifted: Optional[PartyWounds], mortal: Optional[MortalResult] = None) -> dict:
    """One party's `wound_state` entry: his lifted tracker by `rosters.yaml: wound_quantities`, with his MORTAL-WOUND DRAW (B15.07, PHY_A A3)
    mapped onto it where the module drew one: `felled` is the draw's `mortal`, `wounds` its `wounds`. The map computes nothing (holonic §44.3: a wrapper that computes an outcome is the second resolver):
    the draw and its band are the module's (`fight.py::mortal_wound`)."""
    if lifted is None:                  # ID-5 polarity: absence REFUSES, it does not default
        return dict(available=False)
    if mortal is not None:
        lifted = dataclasses.replace(lifted, felled=mortal.mortal, wounds=mortal.wounds)
    # ⚠ THE FIELD LIST IS `rosters.yaml: wound_quantities`, NOT A LITERAL HERE (`H-98`, plan
    # position `8`) -- the same list `combat_band_edges` is validated against at load, so an
    # edge cannot name a quantity this does not lift. A member the tracker does not carry
    # REFUSES by name; skipping it would hand `combat_degree` a dict that lacks it.
    out = dict(available=True)
    for q in WOUND_QUANTITIES:
        v = getattr(lifted, q, _NO_FIELD)
        if v is _NO_FIELD:
            raise Unspecified(
                f"`wound_quantities` lists {q!r} and the engine's WoundTracker has no such "
                f"field", "S39.4/H-98", needs=f"a `WoundTracker.{q}`, or delete it from "
                "rosters.yaml: wound_quantities and from every edge that reads it",
                law="Jordan 2026-09-03 -- the degree is READ OFF THE SCENE; a quantity the "
                    "scene does not carry cannot be lifted")
        out[q] = v if isinstance(v, bool) else int(v)
    return out


@provider("contest", _PROVIDER)
def resolve(w: Any, claimants: list, causes: list, prize: Any, *,
            verb: str = "", subject: Optional[str] = None,
            rng: Optional[Draw] = None, rung: Optional[str] = None,
            effort: int = 0, host: Optional[PlayHost] = None, via: Optional[str] = None, seat: Optional[str] = None) -> dict:
    """CALL the personal-combat engine. Returns what it said; decides nothing itself. `seat` (B21.61) is accepted and NOT USED HERE, as `via`
    is not: the seam's call is uniform.

    ⚠ `host` (v10 REM-31, IN-46) IS A SECOND INPUT BESIDE §A.2's adapter row's "the projection" (the persons it plays and
    a decider), named here as that row's departure (B4, third disposition) and picked for the reason A-25 gives.
    It is one declared class with `decide`, `duel` and a standing order evaluated into a decider in `seam/wrappers/mass_battle.py::resolve`: callables supplied for persons (A-4).
    IT IS WHERE THE DRIVER SUSPENDS, AND THE ONLY PLACE. `None` -- every RESOLVE
    call, and every season run without a host -- is AUTOMATED, today's call exactly. With a host, the mode
    is a PARTY TEST (A-25, `_entry.py::played_by`, the one place it is made): a fight either of whose claimants the host plays (`PlayHost.persons`)
    and for which it has a decider for the entry's role (`PlayHost.decider_for`) hands that decider to the module entry, which forwards it to the
    engine's own turn loop; every other fight stays AUTOMATED. The suspension is a CALL-OUT, not a return: the scene runs inside this frame with the
    ENCOUNTER token held below it in the driver's argument expression (minted once), the typed record `inp`
    and the `seed` built by the same lines in both modes, and nothing serialized. The decider is handed
    no `World` and no token, and is written not to reach `World.write` or `World.new_draw` -- a CONVENTION
    (a closure over `w` could; the test that planted those two shapes is retired, and
    `test_rem31_grid_suspension.py::test_no_draw_and_no_mint_while_suspended` checks the shipped deciders); it draws only by NOT drawing
    (its turn's draws are the engine's, in the engine's order). The `RESOLVED` dict below gains no mode
    field, so the fold cannot tell the modes apart. Design: `proposals/2026-10-07-grid-mode-suspension.md`
    (PROPOSED, held back) and its `## Re-read at B-L`; reference, never the reason this is correct --
    `engine/season/tests/test_rem31_grid_suspension.py` is.

    `effort` (CP-T01-05) is accepted and NOT USED HERE, as `rung`: the seam's call is uniform, and combat
    sums its own sigma (`modules/combat/core.py`), outside `rosters.yaml: advantage_sources`.

    ⚠ `rung` IS ACCEPTED AND NOT USED HERE, AS `rng` BELOW (`ED-IN-0279` clause (a)). The seam's call is
    uniform; two duellists need no place to scope a derivation over.

    The RNG is seeded from the WORLD's own clock and the causing act, so a contest is reproducible
    exactly as every other draw in this instrument is (`S33`: *unique per DRAW, not per
    operation*). `wrapper.fight`'s own note says to pass `draw.seeded(...)` for determinism.

    ⚠ **`@provider` AND THE KEYWORD PARAMETERS ARE THE PROVIDER SIGNATURE.** ED-SC-0033 clause (1) rules that
    *"the seam dispatches by manifest ROW rather than the hardcoded personal_combat literal"*, so this
    function is reached by lookup; the keywords are the signature the seam calls every provider with.
    ⚠ **`rng` IS ACCEPTED AND NOT USED HERE, DELIBERATELY.** `04 §C.12`'s
    rejection 4 wants the generator constructed by the driver, and `seam/wrappers/sigma.py` is built
    that way. This module derives its own seed from `H(world_seed, tick, a_id,
    f"contest:{prize}:{causes[0]}")` — a DIFFERENT string from the driver's, with a different third
    argument — so consuming the driver's `rng` here would re-seed every `kill / wound`
    result and silently re-record the goldens under cover of a refactor. `04 PART D row 35` needs
    `purpose` UNIQUENESS, not one spelling across providers. The parameter is in the signature because
    the SEAM's call is uniform; whose seed a provider uses is the provider's.
    """
    if len(claimants) < 2:
        # `combat_bridge.derive_parties` returns None on a derivation gap rather than faking a
        # side; the same rule here.
        return dict(status="PARTY-GAP", why=f"personal combat needs two parties; got {len(claimants)}",
                    module=_PROVIDER)
    a_id, b_id = claimants[0], claimants[1]
    pa, pb = w.persons.get(a_id), w.persons.get(b_id)
    if pa is None or pb is None:
        return dict(status="PARTY-GAP", why=f"claimant not a person: {a_id!r} / {b_id!r}",
                    module=_PROVIDER)
    if a_id == b_id:   # `fight_estimate`'s own line: one id as both claimants is refused before the engine is called
        return _party_gap(a_id, b_id)
    act = _cause_act(w, causes)          # v10 PC-10b: the Record the act is about (a `challenge`'s stakes) and, B15.08, the context that formed it
    inp = combat_input(w, claimants, verb, record_of(act), cause=causes[0] if causes else "", context=context_of(act),
                       seen=seen_coming(act))
    rng = draw_factory(w.world_seed, lambda: w.tick)(a_id, f"contest:{prize}:{causes[0] if causes else ''}")
    entry, refusal = entry_for(prize, _PROVIDER)
    if entry is None:
        return refusal
    # THE PARTY TEST (REM-31). The AUTOMATED call is byte-identical: the keyword is passed only when a played
    # person is a claimant, so the two other entries' shared `(inp, rng)` shape is untouched.
    decide = played_by(host, DECIDE_ROLE, (a_id, b_id))
    got = entry.fn(inp, rng) if decide is None else entry.fn(inp, rng, decide=decide)
    # B15.07: a felled party's `felled` and `wounds` are the module's mortal-wound draw's (`got.mortal`), mapped, never computed here
    # ED-FA-0129: a ruler who is largely immune is felled, wounded and exposed as anyone, and left for dead where the draw would have killed them. Here, where the blow dealt is
    # settled, and never in `fight_estimate`, whose draws are what an attacker believes.
    mortal = {pid: dataclasses.replace(m, mortal=False, degree=Degree.PARTIAL.value) if m.mortal and ruler_spared(w, pid, True) else m for pid, m in got.mortal.items()}
    _wounds = {pid: _wound_state(got.wounds.get(pid), mortal.get(pid)) for pid in (a_id, b_id)}

    return dict(status="RESOLVED", module=_PROVIDER, resolver="d_sigma",
                terms=inp.terms,        # WOUNDS: what was agreed decides who may be marked for life or left near death (`_eff_kill`)
                # THE DEGREE SOURCE. A caller reads severity from here; it does not map it from a winner, which
                # carries none (and which this return no longer names: B14.01). `H-98`'s remaining half is which
                # wound counts sit in which band -- an edge over a real quantity, not an invented correspondence.
                # ⚠ An undecided fight is a RULED outcome (Jordan, 2026-06-02: *"an undecided fight is a legitimate
                # outcome."*), and nothing here retries it into a decision.
                wound_state=_wounds,
                # B42.01 (H-577): each felled party's mortal-draw BAND, lifted from the module's field (`MortalResult.degree`), computed
                # nowhere here: `_wounds` above has overwritten `felled` with the draw, so this is where a spared man stays readable.
                mortal={pid: m.degree for pid, m in mortal.items()},
                # §11.4: `None` unless a yield ended the scene (nobody felled, the yielder standing).
                surrender=None if got.surrender is None else dataclasses.asdict(got.surrender),
                # THE WOUND THAT ENDED IT: `None` when nobody was felled.
                beat=None if got.beat is None else dataclasses.asdict(got.beat),
                # THE SCENE'S COURSE, folded from its trace by the module entry (B14.15): `_eff_kill` puts it on the act's Events.
                shape=dataclasses.asdict(got.shape),
                # PC-06 M-1: THE SCENE'S OWN TRACE, AS THE MODULE ENTRY CAPTURED IT, returned for a grid display or
                # B-3's per-event measure. Nothing here or downstream folds it into `World`: `contest()` hands this
                # dict to `_fold` as `Resolution.result`, whose effects read `wound_state`, `mortal`, `surrender`, `beat` and `shape`
                # (`loop/effects_combat.py`); `trace` is read by none, so this key moves no hash by itself.
                trace=list(got.trace))
