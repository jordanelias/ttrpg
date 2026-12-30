"""`season.loop.effects_combat` -- casualties and morale: fight (renamed from "kill / wound") and
the duel's `accept`, capture, march; and the person raised (v9 IN-12 step 9, G15): tend, train; and the
grudge's closer (v9 IN-12 step 13, G15): forgive.

Holds the two effects that read a
severity off a scene the seam already resolved rather than choosing one (Jordan, 2026-09-04: *"the
combat engine determines the result there. your code just has to accept the result."*) -- personal
combat's `fight` and mass battle's `march`. The moral-layer scar is written by the fold on the
act's OBSERVERS (`loop/resolve.py::_scar_witnesses`), not by an effect. See `effects_shared.py` for `effect_for`
and `_operand`, the helpers `march` takes from `effects_shared.py`; its arrival also calls
`effects_migration.py::_relocate`, the journey `move` shares (v9 IN-13).
"""

from __future__ import annotations

from dataclasses import replace

from engine.dice_engine.dice_engine import Degree, degree_from_net
from engine.dice_engine.sigma_leverage import levels_to_net_sigma, pool_of
from engine.substrate import composition, descriptors, troops as _troops

from ..data.rosters import (
    DECLARED, DRAWN, ENDING_FELLED, ENDING_LEFT_FOR_DEAD, ENDING_PREVAILED, ENDING_SPARED, ENDING_UNDECIDED, ENDING_YIELDED, FELLED, FIELD_AFTERMATHS, FIELD_CASUALTY_MODELS, FIELD_WINNER_CASUALTY_ARMS, INVESTED, LOST, SUBTREE_OCCUPATION_KINDS, UNOPPOSED, UNTOUCHED, WON,
    WOUND_HARM_MODELS, BODY_MARK_MODELS, CHALLENGE_KIND, STOPPED_KEY, SURRENDER_KEY, require_member,
)
from ..data.days import FIRST_DAY, NO_END
from ..data.matrix import matrix_row
from typing import Optional

from ..data.requires import Observation
from ..data.rosters import SUBTREE_OCCUPATION_KINDS
from ..data.verbs import VERB_CAPABILITY, VERB_TABLE, VOCATION_SOURCED, VOCATIONS
from ..gaps import Unspecified
from ..queries.inputs import ArmyCommand, RALLY_DRAW
from ..queries.person_q import DUEL_FOUGHT, HAND_PREDICATE, forgiveness_mark, held_against
from ..queries.world_q import flock, is_townspeople, aftermath_band, ancestry, ARMY, army_commander, army_of, army_read, arrival_entry, hold_force, BODY_STEM, DESERTED_STEM, DETAIN_KIND, entry_ending, faction_holding, field_defender, holder_faction_of, home_of, passage_granted, restrained, SPENT_STAGE, withdrawal_rung, enrolled_men, free_men, host_men, place_of, relief_of, towns_shut_by
from ..seam.ladder import party_degree
from ..seam.wrappers.pool import pool_pair, untrained
from ..seam.wrappers.sigma import ADVANTAGE_SOURCES, WOUNDS
from ..state.carriers import Underway, subject_of
from ..state.gate import (
    NO_CHANGE, PERSON_DIED, Change, Subject, death_subjects, may_determine, may_muster, own_kinds, seat_faction,
)
from ..state.ids import draw_factory

from ..queries.world_q import _may_close_custody, custody_seat, holds_against, place_of
from .effects_migration import _relocate, arrived, at_observed
from .effects_shared import _debit, _detain_edge, _operand, _scaled, effect_for, short_of


# `accept` (the duel pair's second half) is the same contest over the same prize, `contests: "the
# body"`, with the same degree-keyed writes read off the same scene: one effect registered twice.
# The fold's scar reads `a.verb`, so a duel's moral layer reads `accept`'s own alignment cells. (`challenge`
# writes nothing and needs no effect: `VerbRow.effect_carried`.) `fight` was RENAMED from
# "kill / wound" (plan `FIGHT-RENAME`); only the `EFFECTS` key and its row moved.
CAPTURED = "person.captured"        # the one kind `capture`'s opened `detain` earns (`verb_table.yaml`'s `capture` row)
# WOUNDS: the field's own kind, a prisoner of war: not `person.captured`, whose claims name a captor (`offences.yaml: unlawful_holding`) that a lost march's
# act would name wrongly (its actor is the beaten marcher).
TAKEN = "person.taken"
DUEL_YIELDED = "duel.yielded"       # v10 PC-10b: the kind a duel's yielder earns (`verb_table.yaml`'s `accept` row)
CEILING = "body_ceiling"          # v11 CP-T03-07: the cell the lasting mark writes (`write_matrix.yaml`)


def _yielder(res: "Resolution") -> "str | None":
    """THE PARTY THE SCENE'S `surrender` NAMES (`modules/combat/fight.py::_surrender`, lifted onto the result), or
    `None`. The one reader both effects ask. `_eff_kill` refuses a `res` with no dict result only AFTER its
    opponent-not-a-person early return, so `_eff_capture` reaches this with such a `res` in a hand call: `None`."""
    if res is None or not isinstance(res.result, dict):
        return None
    return (res.result.get(SURRENDER_KEY) or {}).get("by")


def _stopped(res: "Resolution") -> "str | None":
    """B37.12 (`HAP_C` edit 8b): THE MAN WHOSE ACCESS DRAW THIS ENCOUNTER ENDED IN A FAILURE, read off the result's
    `STOPPED_KEY` as `_yielder` reads `SURRENDER_KEY`, or `None`. Only the formed act's synthetic result (edit 4) carries the
    key. The one reader both `_eff_capture`'s licence and the fold's write (`loop/resolve.py::_apply_write`) ask."""
    if res is None or not isinstance(res.result, dict):
        return None
    return res.result.get(STOPPED_KEY)


@effect_for("fight")
@effect_for("accept")
def _eff_kill(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3: writes `(Person, body)`, `(Person, exists)` and `(Tenure, until)` -- ON EACH PARTY, by his
    own band (CP-T03-00, `-08` AM-C-01): the actor as well as the subject. Where this docstring says
    "the subject" below, read "each party"; the rules are unchanged, and each runs per party.

    ⚠⚠ G4 -- WHAT IT NAMES, AND THE ONE EFFECT THAT NARROWS ITS SUBJECT TO A FIELD. The subject is
    the person wounded, read as PRESENCE and `body` (`fields=("body",)`) -- the two cells the
    band's own kinds name (`person.died` is existence, `body.changed` is body). TWO THINGS THE
    SAME WRITE DOES ARE DELIBERATELY NOT PART OF WHAT THE GATE JUDGES (a third, `scar`, left this
    effect at IN-08 H3: the fold writes it on the act's observers AFTER the outcome, as its own
    gated write, so a wound the gate refuses scars nobody):
      * the CASCADE (`remove_person`'s closures). A consequence of the existence change, which IS
        judged; F3 admits each closure as `destroy's cascade`. If existence did not move the cascade
        did not run. ⚠ CP-T02-01: ONE PART OF IT IS NOW NAMED -- each SEAT `hold` the death closes,
        as a `Subject.seat` earning `tenure.closed` and receipted under the Office's id
        (`state/gate.py::death_subjects`), so the death names the seats it empties. The other edges
        are still not named.
      * the dead person's own `person`-kind rung, popped by the same owner -- the same reasoning.
    THE NO-OP THIS MAKES VISIBLE: a `Wounded` outcome under `scene_fraction` whose fraction
    rounds back to the body it started from (`max(1, body * left // full)` at `body == 1`, or a
    scene that took no health) is `fight.refused`, not `body.changed` over an unchanged body.

    ⚠ AND THE TWO `Unspecified` RAISES COME BEFORE ANYTHING IS WRITTEN: both are read while the
    `Change` is built, which touches nothing.

    ⚠ THE TENURE ENDS THROUGH THE DEATH, which is §15.3's rule and the reason this is ONE effect
    rather than three writes a caller sequences: "a plague that kills the praefect ends his
    tenure THROUGH THE DEATH; A STORM CANNOT TOUCH IT." A wound that does not kill writes only
    the band, so the same verb covers both -- which is why the table's row is `kill / wound`.

    ⚠ `W-E`: THE EFFECT TAKES THE RESOLUTION, AND THERE IS NO `harm` OPERAND (`H-114`): an effect
    that read `harm` with the person's ENTIRE body as its fallback would, at degree `Wounded`,
    reach `p.body == 0`, pass `if p.body > 0`, and DELETE THE PERSON.
    ⚠ THE `harm` SPELLING IS DELIBERATELY NOT QUOTED IN THIS DOCSTRING: `W-C`'s guard
    (`test_wc_no_operand_is_defaulted_by_a_get_or_setdefault_in_shape_py_outside_eff_kill`) scans
    RAW SOURCE TEXT, so quoting it would keep a carve-out "used" and leave an open licence on the
    name `harm`.

    WHERE THE MAGNITUDE COMES FROM NOW, AND WHY IT IS NOT INVENTED. JORDAN, 2026-09-04, VERBATIM:
    *"the combat engine determines the result there. your code just has to accept the result."*
    So the harm is not a number this file chooses: it is the LOSS THE SCENE ALREADY COMPUTED, on
    the engine's own `WoundTracker`, read as the fraction of the subject's health the fight left
    standing. No constant is introduced by the default arm -- a fraction needs none, which is
    exactly why it is the default and the other two arms are the sweep.

    THE THREE ARMS (`wound_harm_model`, registered at `H-123`, injected at `DEFAULT_FIXTURES`):
      `scene_fraction`  body <- body x health_remaining / health_full. The scene decides.
      `total`           any wound is lethal. ⚠ THIS IS THE CONTROL: it is the arm that shows what
                        the degree is worth.
      `none`            a wound writes nothing. The fold's own write-nothing guard then emits the
                        REFUSAL rather than the success -- the second control, and it isolates
                        "the band selected a different write set" from "the band changed a value".

    ⚠ A WOUND CANNOT KILL, AND THE FLOOR IS STRUCTURAL RATHER THAN NUMERIC. The `Wounded` band
    means the engine did NOT fell this person; a model that took their body to 0 would contradict
    the band it is implementing. `max(1, ...)` is `seam/wrappers/combat.py::party_end`'s own floor
    (*"a dying person still fights"*), followed rather than reinvented."""
    d = a.payload if isinstance(a.payload, dict) else {}
    # THE OPPONENT IS THE ROW'S OWN (`VerbRow.opponent_operand`, the fold's `_target` rule): `subject` for
    # `fight` and `capture`, `to` for `accept` since v10 PC-10b (its `subject` is the challenge Record).
    row = VERB_TABLE[a.verb]
    who = d.get(row.opponent_operand())
    if who not in w.persons:
        return NO_CHANGE
    # ⚠ NO SCENE, NO HARM -- AND THIS IS A REFUSAL TO INVENT, NOT A MISSING FEATURE. `kill / wound`
    # declares `contests: the body`, so the only lawful route into this effect is through the
    # seam; an act folded without one has no scene to read a severity off, and killing would invent one.
    # `writes_at(None)` already refuses one line earlier for the same
    # reason, so this is the second gate on the same road rather than a new rule.
    if res is None or not isinstance(res.result, dict):
        raise Unspecified(
            f"`kill / wound` on {who!r} was folded with no scene to read a severity from",
            "S39.4/H-98",
            needs="a Resolution from `resolve()`'s seam branch -- the personal-combat scene",
            law="Jordan 2026-09-03 -- kill/wound degrees are taken directly from scene combat. A "
                "harm this function chose would be the number `H-114` measured: the old default "
                "was the person's whole body, so an act naming no harm killed")
    states = res.result.get("wound_state") or {}
    model = w.fixtures.get("wound_harm_model")
    require_member(
        model,
        WOUND_HARM_MODELS,
        f"wound-harm model {model!r} is not in the roster",
        "H-123",
        law="`observers_for`'s precedent and its reason -- *an unrecognised mode silently "
            "falling back would make every measurement of this sweep read the control*")
    # CP-T03-00 (`-08` AM-C-01): BOTH PARTIES TAKE THEIR BAND. The actor and the subject are each read
    # off the scene by his OWN band (`seam/ladder.py::party_degree`, the walk `combat_degree` takes the
    # worst of) and written by it: `Felled` -> body 0 and `World.remove_person`; `Wounded` ->
    # `wound_harm_model`; `Untouched` -> nothing. A party who is no
    # longer a person is not written (the subject's case is the `NO_CHANGE` above).
    above = w.fixtures.get("combat_wounded_above")
    bands = {}
    for pid in dict.fromkeys((a.actor, who)):
        if pid in w.persons:
            band = party_degree(states.get(pid), above)
            if band != UNTOUCHED:
                bands[pid] = band
    bodies = {pid: _harm(w.persons[pid], band, model, states[pid])
              for pid, band in bands.items()}
    # v11 CP-T03-07: THE LASTING MARK, and the written body held under the ceiling it leaves (a body is never above
    # its ceiling; the Observation below reports the body as written).
    # WOUNDS (A-125, decision A2 rule 2): A DUEL ON AGREED TERMS NEVER LEAVES ANYONE NEAR DEATH -- the worst it does is badly hurt -- and only a fight to the
    # death marks for life. `terms` is the scene's own (`seam/wrappers/combat.py::resolve`); a result that names none was fought to the death.
    lethal = res.result.get("terms", "death") == "death"
    if a.verb == "accept" and not lethal:
        floor = min(w.fixtures.get("band_floors")["body"].values())
        bodies = {pid: body if not body else max(body, min(floor, w.persons[pid].body)) for pid, body in bodies.items()}
    marks = _marks(w, bodies, states) if lethal else {}
    for pid, ceiling in marks.items():
        bodies[pid] = min(bodies[pid], ceiling)
    grown = _grown(w, a, (a.actor, who), bands, bodies)
    ending = fight_ending(w, (a.actor, who), res, above)      # read once, before the write: the Change's, `hand_observed`'s and the settlement's
    # B28.37 (v14 D-23, D-37; ED-IN-0336, "a martial means to resolve a dispute"): A DECIDED DUEL SETTLES THE DISPUTE IT ANSWERED. Where the act
    # answers a challenge Record (`accept`; `fight` and `capture` answer none) and the scene's ending is decided (a party not `undecided`), each
    # party left standing appends B28.05's forgiveness mark toward the other at factor 0 -- `_eff_forgive`'s row, built by its one owner
    # `person_q.forgiveness_mark`, which `person_q.forgiven_since` reads -- so `holds_dispute` reads False both ways until a later deed. An undecided duel
    # settles nothing (D-37). [ASSUMPTION; medium; Jordan to correct; revert: one line, the test below admits `ENDING_UNDECIDED`]
    answered = w.records.get(d.get("subject")) if isinstance(d.get("subject"), str) else None
    challenge = answered if answered is not None and answered.kind == CHALLENGE_KIND else None
    settled = challenge is not None and any(end != ENDING_UNDECIDED for _, end in ending)
    parties = tuple(dict.fromkeys((a.actor, who)))
    forgiven = {pid: [*w.persons[pid].stance, *(forgiveness_mark(w.persons[pid], o, 0.0, w.tick) for o in parties if o != pid)]
                for pid in parties if settled and pid in w.persons and bodies.get(pid) != 0}
    # B28.07 (S1-D edit 6a; `04` §B.8, what an act can open an act can close): THE CHALLENGE IS SPENT BY THE FIGHT IT LICENSED, at whatever band
    # the effect runs (`Felled`, `Wounded`): its Record gains `world_q.SPENT_STAGE`, `(tick, "spent", act id, band)`, and `world_q.challenges_heard`
    # no longer hears it, so no second `accept` forms on it. `Untouched` runs no effect (`_grown`'s note) and spends nothing, a limit stated.
    spent = None if challenge is None else [*challenge.stages, (w.tick, SPENT_STAGE, a.id, res.degree)]

    def perform() -> None:
        if spent is not None:
            challenge.stages = spent
        for pid, stance in forgiven.items():
            w.persons[pid].stance = stance
        for pid, ceiling in marks.items():
            w.persons[pid].body_ceiling = ceiling
        for pid, body in bodies.items():
            if body is not None:
                _wound(pid, body)
        for pid, raised in grown.items():
            w.persons[pid].capability = raised

    def _wound(pid: str, body: int) -> None:
        w.persons[pid].hurt(body, w.tick)
        if a.verb == "accept" and not lethal:
            w.persons[pid].hurt_at = w.tick  # a new wound, though an agreed duel's floor may leave the body where it was
        if body > 0:
            return
        # ⚠ `w.tenures`, NOT `p.tenures + w._unowned`: `p.tenures` is the tenures this person is the
        # SUBJECT of (§15.1 -- a Tenure is owned by its subject), so a scan of it cannot see an edge
        # ANOTHER PERSON owns that names the dead one as its OBJECT, which would DANGLE once
        # `remove_person` deletes the person it points at. §15.3: the tenure ends THROUGH THE
        # DEATH. `w.tenures` is owner-first over every person plus `_unowned`. The cascade lives in
        # `World.remove_person` because MATTER is a SECOND way to die (a body reaching 0 from an
        # empty larder), and two sites closing tenures by hand is how the two drift apart (§8).
        # ⚠ G3: THESE CLOSURES ARE `destroy's cascade`, AND THE GATE RECOGNISES THEM BY
        # OBSERVATION. They run inside this act's own gated write (the `(Person, body)` pair, the
        # first in the `Felled` band), `remove_person` takes `who` out of `w.persons` in the same
        # `apply()`, and the gate admits a closure of an edge naming an id THE SAME WRITE removed
        # -- and nothing else. A cascade that closed the edges and left the person standing would
        # be refused and put back.
        w.remove_person(pid)
    # CP-T02-01 / HR-1: EVERY SUBJECT NAMES ITS KINDS. Each party earns HIS band's own kinds
    # (`own_kinds`: `body.changed` on `Wounded`), plus `person.died` where this write takes his body to
    # 0; each seat his death empties earns `tenure.closed`, its receipt naming the Office
    # (`death_subjects`). A band that does not declare a kind still does not emit it (`_fold`).
    # CP-T03-00: A FELLED PARTY EARNS THE DEATH'S KINDS ALONE. The `Felled` cell's
    # `body.changed` is there for the OTHER party of a mixed fight -- the cell is the ACT's band, the
    # worst over both, so it must license what a Wounded party earns beside a felled one -- and is not
    # the felled man's own kind. And because `_fold` gives each kind's Event only its earners' changes,
    # the person.died Event of a felled actor names him, never the standing subject.
    # v10 PC-10b: `duel.yielded` IS EARNED BY THE YIELDER ALONE -- the party the scene's `surrender`
    # (`modules/combat/fight.py::_surrender`, lifted off the trace) names. A band declaring it (`accept`'s
    # `Wounded`) would otherwise hand it to every wounded party, a yield nobody made (ID-9). Read off the
    # result, never the verb: a row whose band does not declare the kind emits nothing of it (`_fold`).
    yielder = _yielder(res)
    named: tuple = ()
    for pid, band in bands.items():
        declared = own_kinds(row.emits_at(band))
        own = tuple(k for k in declared if k == DUEL_FOUGHT) if band == FELLED else declared     # v19 DUELS: the fallen too is known to have fought one
        own = tuple(k for k in own if (k != DUEL_YIELDED or pid == yielder) and k not in GROWN_KINDS)
        if bodies[pid] == 0:
            # B14.03: THE FELLED PARTY'S OWN SUBJECT (the first `death_subjects` names; the seats follow) carries the
            # wound that felled him, a source and a weapon and no doer, on the death Event WITNESS deposits.
            dead = death_subjects(w, pid, own, fields=("body",))
            # B14.16: A FELLED ACTOR'S death also names the party left standing (`hand_observed`).
            named += (replace(dead[0], observed=fell_observed(pid, res.result.get("beat"))
                              + hand_observed(pid, a.actor, ending)),) + dead[1:]
            continue
        # CP-T03-02 (ii): A WOUNDED PARTY'S SUBJECT CARRIES WHAT HIS BODY NOW IS -- `(pid, "body", v)`, `v` the
        # value `perform` WRITES (`bodies`), never `w.persons[pid].body` read here, which is the pre-fight body
        # (the item's mutation). It rides each Event this subject earns (`body.changed`; a yielder's
        # `duel.yielded`), so WITNESS deposits it as it deposits `stores:<kind>` and `condition`: by the shipped
        # `observation_deposit_mode` (`actor`: the act's actor alone), no new channel. A `none`-model party
        # (`bodies[pid] is None`) observes no body; a wounded ACTOR's subject also carries `hand_observed` (B42.13: who struck him).
        # [ASSUMPTION; medium; Jordan to correct; revert: the field and the Observation]
        clamped = a.verb == "accept" and not lethal and bodies[pid] == w.persons[pid].body     # an agreed duel's floor: the body stays and the wound is new (`hurt_at`)
        named += (Subject.entity("persons", pid, earns=own, fields=(BODY_STEM, CEILING, "hurt_at") if clamped else (BODY_STEM, CEILING),
                                 observed=body_observed(pid, bodies[pid]) + marked_observed(w, pid, marks)
                                 + hand_observed(pid, a.actor, ending)),)       # B42.13: a wounded ACTOR names who struck him
    # CP-T03-04 (iv): EACH GROWN PARTY IS ITS OWN SUBJECT ON `capability`, earning the `(Person, capability)` cell's
    # kind alone -- never a body subject's kind, and never on a party who did not grow (the filter above).
    named += tuple(Subject.entity("persons", pid, earns=GROWN_KINDS, fields=("capability",)) for pid in grown)
    # B14.15: THE SCENE'S SHAPE rides each success Event once (`scene_observed`, `carry_scene`).
    named = carry_scene(named, scene_observed(parties, res.result.get("shape")))
    # B28.37: each settling party is its own subject on `stance`, earning the `(Person, stance)` matrix row's own kind (read off its owner, as
    # `GROWN_KINDS` is), which `accept` does not declare: the mark rides no Event (`_fold` emits a band's declared kinds only).
    named += tuple(Subject.entity("persons", pid, earns=matrix_row("Person", "stance").emits, fields=("stance",)) for pid in forgiven)
    # B28.07: the spent challenge is its own subject on `stages`. R05.del/1 (ED-IN-0453) left `(Record, stages)` no kind, so it earns the act's own
    # kind about the Record it answers, as `_eff_determine`'s case file earns its act's: `accept`'s `Declared`-band kind, read off the row. Every kind
    # of the `Felled`/`Wounded` band is ONE PARTY's (the yielder's `duel.yielded`, the dead man's `person.died`, a wounded man's `body.changed`), and a
    # challenge receipt riding one would put the Record on a deed no Record did; the band does not declare `Declared`'s kind, so the stage rides no
    # Event, as before R05.del. [ASSUMPTION; medium; Jordan to correct; revert: earn the parties' band kinds and ride their Events]
    if spent is not None:
        named += (Subject.entity("records", challenge.id, earns=row.emits_at(DECLARED), fields=("stages",)),)
    return Change(named, perform, ending)


# CP-T03-04 (iv): THE KINDS A GROWN PARTY EARNS -- the `(Person, capability)` matrix row's own `emits:`
# (`write_matrix.yaml`), `train`'s kind, read off its owner rather than spelt.
GROWN_KINDS = matrix_row("Person", "capability").emits


def raised_capability(p: "Person", key: str) -> "dict | None":
    """`p.capability` with `key` raised by ONE whole point, the unit of a dice count -- `_eff_train`'s write and
    `_grown`'s, one body.

    B05.09 (CORE Edit 9) -- A FIRST RANK IS MINTED: a person who holds no `key` is written `{key: 1}`, and his opposition
    and his fight score do not move, because `pool.score` is `max(untrained score, rank)`: a rank below `pool_default` gives no dice and takes
    none there. HIS SOCIAL POOL DOES GAIN A DIE (`pool.faculty` adds the raw rank: "a first rank always adds a die"; B05 close, K4). The rule that kept
    a key from being minted, `{arms: 1}` replacing `pool_default`, no longer holds. [ASSUMPTION; medium; Jordan
    to correct; revert: restore the never-minted rule, `None` for a key `p` does not hold].

    B04.15 -- A RANK NEVER PASSES ITS ROW'S CEILING: `None` where the raised rank would pass
    `descriptors.capability(key).ceiling`, the ceiling of the skill row's `scale` (7 for every row shipped); a rank at its
    ceiling is not raised, by `train` or by `_grown`."""
    held = p.capability or {}
    raised = int(held[key]) + 1 if key in held else 1
    if raised > descriptors.capability(key).ceiling:
        return None
    return {**p.capability, key: raised}


def _grown(w: "World", a: "Act", parties, bands: dict, bodies: dict) -> dict:
    """v11 CP-T03-04 (iv), BUILD-BY-DOING: `{pid: raised capability}` for each party of a fight THAT DREW BLOOD (some
    party `Wounded` or `Felled`, i.e. `bands` is not empty) who SURVIVES it (his written body is not 0), for the key the verb draws on (`VERB_CAPABILITY[a.verb]`, derived from the verb table's `capability:` column over `descriptors.CAPABILITIES` -- `arms` for the
    three verbs contesting `the body`; the name is read there, never spelt here). Raised by ONE whole point,
    `_eff_train`'s unit.

    ⚠ A FIRST RANK IS MINTED (B05.09, `raised_capability`): a surviving party who holds no `arms` key is written `{arms: 1}`,
    and his opposition and fight score do not move (`pool.score` is `max(untrained score, rank)`); his social pool gains a die (`pool.faculty` adds the raw rank).
    ⚠ ONLY WHERE BLOOD WAS DRAWN, AND THE REASON IS THE FOLD, NOT TASTE: `fight`'s and `accept`'s `Untouched` band
    writes nothing, so the fold never runs this effect there (`loop/resolve.py`, `_pairs`); declaring a
    `Person.capability` write on it would turn every untouched fight between non-holders into `fight.refused`
    (the gate's no-op refusal) where it emits `contest.undecided`. `capture` runs this effect at `Untouched` (its
    `Tenure.since`), and the same rule (`bands` empty) holds it to the same answer.
    [ASSUMPTION; medium; Jordan to correct; revert: return `{}` here, and the three bands' `Person.capability`
    write and `capability.raised` kind in `verb_table.yaml`]."""
    key = VERB_CAPABILITY.get(a.verb)
    if not key or not bands:
        return {}
    out = {}
    for pid in dict.fromkeys(parties):
        p = w.persons.get(pid)
        raised = None if p is None or bodies.get(pid) == 0 else raised_capability(p, key)
        if raised is not None:
            out[pid] = raised
    return out


def body_observed(pid: str, body: "int | None") -> tuple:
    """CP-T03-02 (ii): the Observation a wounded party's write carries -- `(pid, "body", v)`, `v` the WRITTEN body
    -- or `()` where the write writes nothing (`wound_harm_model: none`)."""
    return (Observation(pid, BODY_STEM, body),) if body is not None else ()


BROKE_STEM = "broke"


def broke_observed(pid: str, broke: "str | None") -> tuple:
    """CP-T04-01, B17.03: the Observation the person whose part BROKE FIRST on his side carries on the field's band Event --
    `(pid, "broke", True)` -- or `()` for every other person and for a side that names nobody (the `side` arm, or a side
    whose units did not break on their own account). Written for BOTH sides (`SideOutcome.broke_first`), the winning side's too.
    An Event carries no payload (`Event.ending`'s note), so the cause rides `Event.observed`, deposited by WITNESS as
    `body_observed` is. It is a named predicate (`BROKE_STEM`), NOT a member of `rosters.yaml: observation_terms`, which is
    `epistemic.Seen`'s field list (`FELL_TO_STEM`'s precedent below). [ASSUMPTION; medium; Jordan to correct;
    revert: the Observation, and the field's cause is unnamed]"""
    return (Observation(pid, BROKE_STEM, True),) if pid == broke else ()


RALLIED_STEM, PURSUIT_LOSS_STEM, CAPTURED_STEM = "field:rallied", "field:pursuit_loss", "field:captured"


def field_observed(pid: str, part: "object | None", scale: int) -> tuple:
    """B19.60 (`16_PESSIMIST_MB_rout_has_two_exits` step 5, D-U1-06): the values of the part `pid` is, as Observations on the field's band Event --
    `(pid, "field:rallied", True)` where the part rallied, `(pid, "field:pursuit_loss", n)` where a chase felled men and `(pid, "field:captured", n)` where some of them were
    taken alive, `n` a count of men on the body scale (`round(scale x pursuit_loss)`, and of that `x captured`) -- each only for a value that is not the default, `()` for a
    part the side does not name (the `side` arm). Named predicates, NOT members of `rosters.yaml: observation_terms` (`epistemic.Seen`'s field list; `BROKE_STEM`'s precedent).
    The count of the captured is all a cohort's captured has until SE has a place for prisoners. [ASSUMPTION; medium; Jordan to correct; basis: `27_MB_C`'s `draw:<kind>`
    form for the same channel, and the names are the item's; revert: the three Observations]"""
    if part is None:
        return ()
    felled = round(scale * part.pursuit_loss)
    taken = round(scale * part.pursuit_loss * part.captured)
    return ((Observation(pid, RALLIED_STEM, True),) if part.rallied else ()) \
        + ((Observation(pid, PURSUIT_LOSS_STEM, felled),) if felled > 0 else ()) \
        + ((Observation(pid, CAPTURED_STEM, taken),) if taken > 0 else ())


PHASE_SUMMARY_STEM = "phase_summary:"


def phase_summary_observed(place: str, report: "object | None") -> tuple:
    """B20.05 (SCN §D, D-U1-06): one Observation per phase of the field's report, `(place, "phase_summary:<phase>", ((lost, broke), (lost, broke), (flanked, flanked)))`
    -- the attacker's `(lost_share, parts_broken)`, the defender's, and whether each was struck on the flank or rear (`PhaseSummary`'s fields,
    attacker first) -- or `()` where no phase was fought (`Unopposed`, a field no trace reached). `place` is the territory fought over, so a phase is about
    the ground and not any one person. The phase is in the predicate and not the value because WITNESS keeps one claim per `(subject, predicate)` of an Event
    (`loop/witness.py`'s `seen_obs`), so three phases at one subject need three predicates. A named predicate beside `BROKE_STEM` and no member of
    `rosters.yaml: observation_terms`, which is `epistemic.Seen`'s field list (`BROKE_STEM`'s precedent, B17.03): a member would be a fifth term of the
    `seen` struct with no reader. The value is plain tuples of ints and bools, which the world's hash and a telling carry as they are, so a bystander's
    account of a battle is something `tell` can carry. [ASSUMPTION; medium; Jordan to correct; basis: SCN §D names the carrier and not the predicate; revert:
    the Observations]"""
    phases = getattr(report, "phases", ()) or ()
    return tuple(Observation(place, f"{PHASE_SUMMARY_STEM}{p.phase}", (tuple(p.attacker), tuple(p.defender), tuple(p.flanked))) for p in phases)


ORDER_FIRED_STEM = "order_fired:"
INTERVENTION_STEM = "intervention:"


def orders_observed(place: str, outcome: "object | None") -> tuple:
    """B20.06 (MGR §6, D-U1-06): the field's orders and actions as Observations on the band Event, as `phase_summary_observed` writes the phases (same carrier,
    same subject `place`, a named predicate that is no member of `rosters.yaml: observation_terms`, and an index in the predicate because WITNESS keeps one
    claim per `(subject, predicate)`). `order_fired:<i>` is `(tick, unit, trigger)`, the i-th of `outcome.report.orders_fired`, a standing order the engine applied; `intervention:<i>` is
    `(side, window, kind, unit, arg)`, the i-th of `outcome.interventions`, a commander's action taken at a window (read there and not copied into the
    report: the outcome already carries it, so there is one copy). An `arg` that is a behaviour dict rides as its sorted `(field, value)` pairs, so the value is
    plain tuples the world's hash and a telling carry. `()` for a field that fired no order and took no action, and for no outcome (`Unopposed`).
    [ASSUMPTION; medium; Jordan to correct; basis: MGR §6 names the carrier and not the predicates; revert: the Observations]"""
    if outcome is None:
        return ()
    fired = tuple(Observation(place, f"{ORDER_FIRED_STEM}{i}", tuple(o)) for i, o in enumerate(getattr(outcome.report, "orders_fired", ()) or ()))
    taken = tuple(Observation(place, f"{INTERVENTION_STEM}{i}",
                              (side, window, act.kind, act.unit, tuple(sorted(act.arg.items())) if isinstance(act.arg, dict) else act.arg))
                  for i, (side, window, act) in enumerate(getattr(outcome, "interventions", ()) or ()))
    return fired + taken


DRAW_STEM = "draw:"


def draws_observed(place: str, outcome: "object | None") -> tuple:
    """B20.23 (27_MB_C 27C-1, D-U1-06): the named draws the field made, as Observations on the band Event, beside the phases and the orders (same carrier, same subject
    `place`). One Observation per KIND that fired, `(place, "draw:<kind>", ((bout, tick, side, unit, band), ...))`, the kind's draws of `outcome.report.draws` in the
    order they fell: WITNESS keeps one claim per `(subject, predicate)`, and the kind is the predicate the plan names (`draw:<kind>`), so a kind's draws ride as
    one value, plain tuples the world's hash and a telling carry. A named predicate and no member of `rosters.yaml: observation_terms` (`epistemic.Seen`'s field list; the
    form B20.05 and B20.06 took, `BROKE_STEM`'s precedent), so the plan's "appended to `observation_terms`" is not done. `()` for a field that made no named draw and for no
    outcome (`Unopposed`). Every draw of the report is written, not only those that changed the end state: which did is a counterfactual the field does not run.
    [ASSUMPTION; medium; Jordan to correct; basis: 27_MB_C names the carrier and the predicate form; revert: the Observations]"""
    by_kind: dict = {}
    for bout, tick, side, unit, kind, band in getattr(getattr(outcome, "report", None), "draws", ()) or ():
        by_kind.setdefault(kind, []).append((bout, tick, side, unit, band))
    return tuple(Observation(place, f"{DRAW_STEM}{kind}", tuple(rows)) for kind, rows in by_kind.items())


FELL_TO_STEM = "fell_to"


def fell_observed(pid: str, beat: "dict | None") -> tuple:
    """B14.03 (D-U1-06, C3-L5): the Observation a felled party's Subject carries -- `(pid, "fell_to", "<source>:<weapon>")`,
    read off the scene's `DecisiveBeat` (lifted onto the result as a dict) -- or `()` where the scene names no beat or the
    beat's victim is another party. It names the engine's site of the wound and the weapon, NEVER the striker (`beat["by"]`
    is not read): a deed others can hold without a doer. An Event carries no payload, so the cause rides `Event.observed`
    as `broke_observed`'s does. [ASSUMPTION; medium; Jordan to correct; revert: drop the Observation]"""
    if not beat or beat.get("victim") != pid:
        return ()
    return (Observation(pid, FELL_TO_STEM, f"{beat['source']}:{beat['weapon']}"),)


def hand_observed(pid: str, actor: str, ending: tuple) -> tuple:
    """B14.16, B42.13 (D-U1-06; `16_PESSIMIST_PC_C` 2): the Observation the act's ACTOR's Subject carries, naming the HAND THAT STRUCK HIM --
    `(pid, "struck_by", <the other party>)` -- or `()` for a subject who is not the actor (the `seen.who` pairing names the actor
    his striker there: the one reading a subject's wound needs, and under `actor` mode a hand minted on him would reach the ACTOR's
    ledger, not his). The other party of a two-party fight is the only man who can have struck him. A FELLED actor's hand is the party
    left standing, the one `ending` reads `prevailed`, `spared` or `left_for_dead` (the scene's own verdict, so no second reading of the bands is made here), and `()`
    where none stood (both felled with neither let live; a yield). A WOUNDED actor's (B42.13, the survivor's grudge) is the other party whatever his
    ending: a wounded man who prevailed or yielded was struck by the man he fought, so the standing rule would name nobody for him.
    `ending` is `fight_ending`'s `(party, ending)` pairs. Unlike `fell_to` it NAMES A PERSON: `queries/person_q.py::deed_doer` reads it
    before the pairing, which cannot name who struck an attacker (it sees him as `who` of his own death or wound). It rides
    `Event.observed` as `fell_to` does, and which witness holds it is WITNESS's mode, not a filter here. [ASSUMPTION; medium; Jordan to
    correct; revert: drop the Observation, its call in the Wounded branch of `_eff_kill`, and `deed_doer`'s read]"""
    if pid != actor:
        return ()
    felled = (pid, ENDING_FELLED) in ending
    # a felled actor's hand is the party left standing: one the draw spared or left for dead (B42.01) stands as well as one who prevailed
    others = [p for p, e in ending if p != pid and (e in (ENDING_PREVAILED, ENDING_SPARED, ENDING_LEFT_FOR_DEAD) or not felled)]
    return (Observation(pid, HAND_PREDICATE, others[0]),) if len(others) == 1 else ()


# B14.15's four scene predicates, spelt once here (the writer) and read by `harness/chronicle.py`; none is an `observation_terms` member.
BLOWS_LANDED, FIGHT_ROUNDS, FIRST_BLOOD, LEAD_CHANGES = "blows_landed", "fight_rounds", "first_blood", "lead_changes"
SHAKEN, RALLIED = "shaken", "rallied"       # B42.01: the yield roll's counts, per party (`SceneShape.shaken`, `.rallied`)


def scene_observed(parties: tuple, shape: "dict | None") -> tuple:
    """B14.15 (D-U1-06; `16_PESSIMIST_PC_C` 1): the Observations a fight's success Events carry of the scene's course, read off
    the `shape` the seam lifted onto the result (`SceneShape` as a dict), or `()` where the result carries none. For each party
    `p`, `(p, "blows_landed", n)`, and `(p, "shaken", n)` / `(p, "rallied", n)` where the yield roll shook or rallied him (B42.01); once per scene, `(actor, "fight_rounds", n)`, `(first_blood, "first_blood", True)` where a
    blow landed, and `(actor, "lead_changes", n)` -- `parties[0]` the actor. Numbers and one name, never a doer of a killing:
    `first_blood` names who struck first, which is not who prevailed. They ride `Event.observed` as `fell_to` does (the
    predicates are not `observation_terms` members, B14.03's reading). [ASSUMPTION; medium; Jordan to correct; revert: drop
    the Observations]"""
    if not shape:
        return ()
    blows = shape.get("blows") or {}
    actor = parties[0]
    out = [Observation(p, BLOWS_LANDED, blows[p]) for p in parties if p in blows]
    for predicate in (SHAKEN, RALLIED):       # B42.01: a party the yield roll never touched is absent from the map, so no Observation
        out += [Observation(p, predicate, shape[predicate][p]) for p in parties if p in (shape.get(predicate) or {})]
    out.append(Observation(actor, FIGHT_ROUNDS, shape["rounds"]))
    if shape.get("first_blood") is not None:
        out.append(Observation(shape["first_blood"], FIRST_BLOOD, True))
    out.append(Observation(actor, LEAD_CHANGES, shape["lead_changes"]))
    return tuple(out)


def carry_scene(named: tuple, obs: tuple) -> tuple:
    """`named` with `obs` placed on the subjects so that each success Event carries them ONCE. `_fold` gives a kind's Event the
    `observed` of every subject riding it, and a subject rides the kinds it earns (every kind, where it names none), so `obs` goes
    to a subject only if none of its kinds is already ridden by an earlier one that carries them: a kind two subjects earn
    (both parties wounded) carries them once, and a subject that would double a covered kind is passed over (its other kind
    is left without them, for the sake of no repeated Observation)."""
    if not obs:
        return named
    everything, covered, out = object(), set(), []
    for s in named:
        kinds = set(s.kinds) or {everything}
        fresh = not (covered & kinds) and everything not in covered and (everything not in kinds or not covered)
        out.append(replace(s, observed=tuple(s.observed) + obs) if fresh else s)
        covered |= kinds
    return tuple(out)


# the mortal-draw bands a felled man lives at (B42.01): `core._COMBAT_LABEL`'s partial, success and overwhelming; its failure label is `fail`, a death
_SURVIVOR_BANDS = (Degree.PARTIAL.value, Degree.SUCCESS.value, Degree.OVERWHELMING.value)


def fight_ending(w: "World", parties, res: "Resolution", above) -> tuple:
    """CP-T03-02 (i): `Event.ending` -- `(pid, <a member of `rosters.yaml: fight_endings`>)` for each party still a person,
    in party order, read off the scene's lifted `wound_state` (`party_degree`, the walk `_eff_kill` writes by) and
    `surrender` (`_yielder`). Read BEFORE the write, which is right: it reports the scene, not the world.

    B14.02 (A-81, D-U1-11a): a party who is neither felled nor the yielder is `prevailed` where the OTHER party is felled or
    the yielder -- the one left standing -- and `undecided` only where neither is. A party is read down from the scene
    whether or not he is still a person, so a felled opponent already removed from the world still makes the survivor
    `prevailed`. [ASSUMPTION; medium; Jordan to correct; revert: the field and the Observation]"""
    states = res.result.get("wound_state") or {}
    yielder = _yielder(res)
    held = tuple(dict.fromkeys(parties))
    felled = {pid: party_degree(states.get(pid), above) == FELLED for pid in held}
    # B42.01 (H-577): the seam has written the mortal draw over `wound_state`, so a felled man the draw let stand reads neither felled
    # nor yielded there; the band it left him at (`result["mortal"]`, lifted) says he was felled and lives: Partial left for dead,
    # Success and Overwhelming spared. `felled` and `yielded` are read first.
    mortal = res.result.get("mortal") or {}
    lived = {pid: ENDING_LEFT_FOR_DEAD if mortal[pid] == Degree.PARTIAL.value else ENDING_SPARED
             for pid in held if mortal.get(pid) in _SURVIVOR_BANDS}
    down = {pid: felled[pid] or pid == yielder or pid in lived for pid in held}
    out = []
    for pid in held:
        if pid not in w.persons:
            continue
        out.append((pid, ENDING_FELLED if felled[pid]
                    else ENDING_YIELDED if pid == yielder
                    else lived[pid] if pid in lived
                    else ENDING_PREVAILED if any(down[o] for o in held if o != pid) else ENDING_UNDECIDED))
    return tuple(out)


@effect_for("capture")
def _eff_capture(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """CP-T03-09 (`-08` AM-C-03): `fight`'s WOUNDS, AND THE BEATEN MAN TAKEN INTO A SEAT'S CUSTODY WHERE THE SCENE
    ENDED IN HIS YIELD OR WITH HIM ON THE GROUND. A named fold of `fight`, not a second fight: `_eff_kill` is called and its `Change` is the
    base (each party written by his own band, `seam/ladder.py::party_degree`), to which ONE `detain` EDGE is added,
    the captive (the act's `subject`) -> THE COURT WHOSE WARRANT IT IS: custody goes to the court whose warrant it is,
    `arrest`'s rule, one owner (B29.02, `14_VERBS_PHYSICAL_A` A2): the issuing seat (`issuing_seat`) of the first warrant
    the actor holds or was addressed and heard of (`world_q.warrants_for`) naming him whose seat's holder could close the
    custody (`_may_close_custody`). Where no such warrant stands -- a capture in war, or on a man no warrant names -- it is the
    nearest seat at or above the exercised one (`Act.via`) whose holder could close it (WAR/5, `_nearest_custody_seat`); PC-10b's challenge Record is
    `accept`'s, not `capture`'s.

    WHAT LICENSES THE EDGE, EACH ONE OWNER OF ITS RULE (`_eff_arrest`'s tests, minus the warrant): (1) the scene's
    `surrender` (`modules/combat/fight.py::_surrender`, lifted off the trace) names the SUBJECT as the one who
    yielded, or (v18 DAYS/1) the subject was felled and lives and the actor was not: a man beaten to the ground does not walk
    away from his arrest. A yield by the actor, or neither, opens nothing; (2) the subject is a person other than the actor and
    not already in custody (`restrained`, one live `detain` per prisoner); (3) the exercised seat may take him
    (`may_warrant`, the gate's own predicate) -- or (B37.12) the prisoner is the man this encounter's access draw stopped
    (`_stopped`) -- AND the seat the custody goes to (above) has a live holder who could close it
    (`_may_close_custody`, `pardon`'s basis), so an act the precondition admitted is never killed at the gate and a custody nothing could
    release is never opened. The gate's `warrant` clause admits an opened `detain` whose object is a seat under `may_warrant`;
    its `detention` clause (B37.12) the stopped man's `detain` on `via` by a man sworn to it. Anything else leaves the base: the wounds `fight` would have dealt, or, where
    nobody was written, `NO_CHANGE` and `capture.refused` (the write clause) -- not `contest.undecided`.

    The kind is a LITERAL and the effect is registered for `capture` ALONE, so `data/verbs.py::
    _derive_openers_from_effects` reads `capture` (not `fight` or `accept`, which share `_eff_kill`) as a
    `detain` opener beside `arrest`. G4 -- WHAT IT NAMES: the edge, which always moves (absent -> present), earning
    `person.captured` alone."""
    # B37.14 (`HAP_C` edit 4): THE FORMED ACT FOUGHT NO SCENE. Its synthetic result (`loop/encounter.py::_access`) carries `surrender` and
    # `stopped` and no wound state, so there is no wound to read: its base writes nothing, and the edge below is the whole of its write.
    stopped = _stopped(res)
    base = NO_CHANGE if stopped is not None else _eff_kill(w, a, res)
    # ⚠ THE WOUNDED PARTY DOES NOT EARN THE CAPTURE. `_eff_kill` names each party with his band's declared kinds
    # (`own_kinds`), and `Wounded` declares `person.captured` so a wounded yielder's Event can be emitted; left
    # on the party, a wounded scene with NO yield would report a capture nobody made (ID-9). Only the edge earns it.
    base = replace(base, subjects=tuple(replace(s, earns=tuple(k for k in s.kinds if k != CAPTURED))
                                        if CAPTURED in s.kinds else s for s in base.subjects))
    prisoner = _operand(a, "subject")
    bands = (res.result.get("mortal") or {}) if stopped is None and res is not None and isinstance(res.result, dict) else {}
    beaten = _yielder(res) == prisoner or (bands.get(prisoner) in _SURVIVOR_BANDS and a.actor not in bands)
    if not beaten or prisoner not in w.persons or prisoner == a.actor:
        return base
    # A PARTY THE BASE REMOVES CANNOT BE HELD OR HOLD. `person.died` is the base's own record of it: a felled party
    # (every arm), and a WOUNDED one under `wound_harm_model: total` (`_harm` writes body 0 there, so `_wound`
    # removes him). Read off the base's subjects, the one owner, never recomputed from the band: an edge on a man
    # the same write removes -- or opened by a seat whose holder it removes -- is refused at the gate
    # (`NotYours`); the fold catches that and emits the row's refusal (B03.76), which would refuse the whole
    # act; returning `base` keeps the capture.
    if any(PERSON_DIED in s.kinds for s in base.subjects) or restrained(w, prisoner, DETAIN_KIND):
        return base
    if a.via is None:
        return base
    # B37.12 (`HAP_C` edit 8b, A-97): THE EXERCISED SEAT MAY TAKE HIM -- `may_warrant` (asked in `custody_seat`, REFUSE/2), or he is the man this encounter's
    # access draw stopped (`_stopped`), whom the gate's `detention` admits to the guard sworn to `via`.
    # B29.02 (`14_VERBS_PHYSICAL_A` A2 [ASSUMPTION; medium; Jordan to correct; revert: `seat = a.via`]): CUSTODY GOES TO THE COURT WHOSE WARRANT IT IS --
    # `_eff_arrest`'s rule (the issuing seat of the first warrant `warrants_for` reads whose holder could close the custody), read here and not
    # re-decided; with no such warrant it is the nearest seat at or above the exercised one whose holder could close it (WAR/5). THE STOPPED MAN IS HELD FOR `via` ALONE: his
    # detention is the gate's `detention` basis, which admits a `detain` on the seat the guard is sworn to and no other, so a warrant from
    # another seat the guard happens to hold is not read for him (it would point the edge at a seat that basis does not reach).
    if stopped == prisoner:
        seat = a.via if _may_close_custody(w, a.via, prisoner) else None
    else:       # WAR/5: a warrant's court first, else the nearest seat at or above the exercised one whose holder could close the custody
        seat = custody_seat(w, a.actor, a.via, prisoner)
    if seat is None:
        return base
    nt = _detain_edge(w, a, prisoner, seat)

    def perform() -> None:
        base.apply()
        w.add_tenure(nt)
    return replace(base, subjects=base.subjects + (Subject.edge(nt, earns=CAPTURED),), apply=perform)


def marked_ceiling(ceiling: int, floors) -> int:
    """v11 CP-T03-07 (P32): THE CEILING A MARK LEAVES -- one below the highest body band floor at or beneath `ceiling`
    (`band_floors["body"]`, the floors `decision/budget.py::body_band_penalty` counts): 1000 -> 799 -> 499 -> 99 on the
    shipped floors. With no floor at or beneath it, `ceiling` unchanged: the marks are as many as the body has floors,
    and no count is spelt here."""
    # a floor of 1 or less would leave a ceiling of 0 or below, which `_wound` reads as a death: only floors above 1 mark
    below = [int(f) for f in floors if 1 < int(f) <= ceiling]
    return max(below) - 1 if below else ceiling


MARKED_STEM = "marked"
MARK_ROLE = "combat.resolve"                    # the composition row whose module rolls the mark: `roll_net + net_boost`, one owner
QUERY_ENTRIES = ((MARK_ROLE, "query"),)         # the host's declared need, held at driver construction (`registrar.require_entries`)


def marked_observed(w: "World", pid: str, marks: dict) -> tuple:
    """B14.23: the Observation a DRAWN mark carries -- `(pid, "marked", the ceiling it left)` -- or `()` where no mark fell on `pid`, and at every arm but
    `drawn` (`deepest_gate` and `none` tell no mark, so the shipped arm's Events are the pre-item ones). Rides `Event.observed` as `broke` and
    `fell_to` do: an Observation predicate is not a member of `rosters.yaml: observation_terms`, which is `epistemic.Seen`'s field list."""
    if pid not in marks or w.fixtures.get("body_mark_model") != "drawn":
        return ()
    return (Observation(pid, MARKED_STEM, marks[pid]),)


def _survivor_roll(w: "World", pid: str, body: int, ceiling: int, purpose: str, ob: float) -> Degree:
    """THE ONE ROLL A SURVIVOR MAKES FOR HIMSELF (the mark's, and WOUNDS' escape from a lost field): the untrained pool, his wounds as levels, the one
    sampler and ladder, keyed `(world_seed, tick, pid, purpose)`, so the roll reads `World` and writes nothing."""
    fx = w.fixtures
    add, floor = pool_pair(fx)
    pool = pool_of(untrained(fx), 0, add, floor)
    _for, against = ADVANTAGE_SOURCES[WOUNDS](fx, {"body": body, "body_ceiling": ceiling})
    sigma = levels_to_net_sigma(_for, against)
    rng = draw_factory(w.world_seed, lambda: w.tick)(pid, purpose)
    return degree_from_net(composition.require(MARK_ROLE)(pool, sigma, rng, ob)[1], ob)


def _mark_degree(w: "World", pid: str, body: int, ceiling: int) -> Degree:
    """B14.23 (`U5b_PC_residue` section 7; A-5 to A-8, A-30): THE BAND OF ONE SURVIVOR'S MARK ROLL. The pool is the one pool rule on the
    untrained default -- `pool_of(pool_default, 0, pool_add, pool_floor)`, no skill being authored for mending clean -- and his body band enters as
    LEVELS through the `wounds` source (`ADVANTAGE_SOURCES[WOUNDS]`, the roller's own wound against him, as `combat._carried_of` reads it), summed by
    `levels_to_net_sigma` and applied as `net_boost`, never a die and never an obstacle term. The roll is the module's (`combat.resolve`, reached by role: `roll_net_continuous` plus `net_boost`, the one sampler); the
    obstacle is the fixture `mark_ob`, graded on the one ladder (`degree_from_net`). The stream is the survivor's own, keyed
    `(world_seed, tick, victim, "fight.mark")` (`state.ids.draw_factory`, A-30): never a position in the scene's stream and never the season's draw,
    so the roll reads `World` and writes nothing. SETTLED AS WRITTEN (B98.04's pre-flip read): the key holds no act id, so a man left at his limit
    by two fights in one tick draws the same variates twice (his body and ceiling read afresh each time). Kept: whether he mends clean is one fact of his
    body in that tick, keyed by who and what for (A-30), and an act id in the key would hand a man who fights twice in a tick a second, independent
    chance to escape the mark; `test_combat_module.py`'s keyed-by-victim test pins the sharing.
    [ASSUMPTION; medium; Jordan to correct; revert: `body_mark_model: deepest_gate`]"""
    return _survivor_roll(w, pid, body, ceiling, "fight.mark", w.fixtures.get("mark_ob"))


def _marks(w: "World", bodies: dict, states: dict) -> dict:
    """v11 CP-T03-07: `{pid: new body_ceiling}` for each party of a fight who SURVIVES it (his written body is above 0;
    a `none`-arm party, written nothing, is not marked) at the engine's DEEPEST GATE SHORT OF FELLING -- `wounds >=
    max_wounds` on his lifted tracker (`rosters.yaml: wound_quantities`) -- and whose ceiling the mark lowers
    (`marked_ceiling`). `body_mark_model: none` (`H-258`, the control) marks nobody.
    `drawn` (B14.23, `H-567`; shipped, B98.04): each such survivor rolls ONCE (`_mark_degree`, keyed `fight.mark`) and Failure or Partial lowers the
    ceiling once, as `deepest_gate` does, Success and better not at all. WOUNDS: a person already marked is not marked again.
    [ASSUMPTION; medium; Jordan to correct; revert: `body_mark_model: deepest_gate`]"""
    mode = w.fixtures.get("body_mark_model")
    require_member(
        mode, BODY_MARK_MODELS, f"body-mark model {mode!r} is not in the roster", "H-258",
        law="`wound_harm_model`'s precedent -- an unrecognised mode silently falling back would make every "
            "measurement of the sweep read the control")
    if mode == "none":
        return {}
    floors = w.fixtures.get("band_floors")["body"].values()
    out = {}
    for pid, body in bodies.items():
        if not body:
            continue
        st = states[pid]
        if st.get("wounds") is None or st.get("max_wounds") is None:
            raise Unspecified(
                f"the scene reports no wound gate for {pid!r} ({st!r})", "S39.4/H-258",
                needs="`wounds` and `max_wounds` on the party's wound state",
                law="the mark is READ off the scene's tracker; a scene that carries no gate cannot be read")
        p = w.persons[pid]
        if int(st["wounds"]) < int(st["max_wounds"]) or p.body_ceiling < w.fixtures.get("condition_scale"):       # WOUNDS: one lasting mark, once
            continue
        if mode == "drawn" and _mark_degree(w, pid, body, p.body_ceiling) in (Degree.SUCCESS, Degree.OVERWHELMING):
            continue
        after = marked_ceiling(p.body_ceiling, floors)
        if after != p.body_ceiling:
            out[pid] = after
    return out


def _harm(p: "Person", band: str, model: str, st: dict) -> "int | None":
    """THE BODY ONE PARTY OF A FIGHT IS LEFT WITH, by his own band (CP-T03-00; `_eff_kill`'s three arms,
    unchanged): `0` on `Felled` (every arm -- the arms grade a WOUND, and a felling is not one); on
    `Wounded`, `None` (not written) under `none`, `0` under `total`, else the scene's fraction
    `max(1, body x health_remaining // health_full)`."""
    if band == FELLED:
        # The scene says this person went down, and the table says that is the kill.
        return 0
    if model == "none":
        return None                             # the control arm: the body is not written
    if model == "total":
        return 0
    full = int(st.get("health_full") or 0)      # `scene_fraction`
    left = int(st.get("health_remaining") or 0)
    if full <= 0:
        raise Unspecified(
            f"the scene reports no health scale for {p.id!r} ({st!r})", "S39.4/H-123",
            needs="`health_full` on the party's wound state",
            law="the magnitude is READ from the scene; a scene that carries none cannot be "
                "read, and choosing a number here is what this arm exists not to do")
    return max(1, p.body * max(0, left) // full)


def _army_aftermath(w: "World", a: "Act", outcome: "object", fielded: tuple, factions: tuple, sides: tuple, scale: int, rally_of) -> tuple:
    """B22.03 and B22.04 (`27_MB_E` 27E-2, 27E-3): WHAT A FIELD WRITES ON THE ARMY ROWS OF THE SIDES THAT FOUGHT AS AN ORDER OF BATTLE, PLANNED BEFORE ANYTHING IS WRITTEN: `(rows, dead_share)`, `rows` the
    `((army Record id, its new subject_matter, the deserted it struck as Observations), ...)` and `dead_share` `{cohort id: the share of its body that stays on the body scale}` (empty off `aftermath.recuperation`).

    TWO ARMS (`fatigue.carry` ships off, `aftermath.recuperation` on), so the loop is the loop it was where neither is on (`rows` and `dead_share` both empty, no row read): `fatigue.carry: on` writes each fielded unit's `last_field`,
    `(this season, the stamina its men ended with)`, the one reader of which is `seam/wrappers/mass_battle.py::_entry_stamina`; `aftermath.recuperation: on` writes the loss by kind. A unit is fielded where
    some cohort of its row has a part in the outcome and a body to field (`fit`, as `_order_of_battle` reads it: 1.0 under recuperation, the loss being already on the row, the body over the scale otherwise).

    THE LOSS OF A PART, per its men at the start (`PartOutcome`): `fight_loss` is injured (the share `injured_share` names at the band of the draw keyed `(field, part, "injured")`, its obstacle the
    terms `injured_held` where its side held the field and `injured_pursued` where it was chased) or dead; `pursuit_loss` is dead or taken (`captured`), never injured; of the survivors of a part that ENDED
    `routed` (not rallied, not withdrawn in order) the share `fled_share` names at the band of the draw keyed `(field, part, "fled")` (its obstacle `fled_rally` at the band of its last rally draw) FLED. The
    dead and the taken are gone from the row, the injured and the fled held on it as `absent`; the body of the cohort is cut by the dead alone, so a loss is counted ONCE (the row's, never the body's too:
    `armyrecord.to_order_of_battle`'s reading of `assigned` with no fitness). A part's shares are applied to every unit it fed, to each cohort's count in that unit (whole men, never above what it holds).
    THE MEN WHO STOOD BESIDE THE ARMY (the townsfolk and guard present, `seam/wrappers/mass_battle.py::_order_of_battle`) have no row to hold their hurt and fled: their part of the whole loss is
    cut from the body, as a headcount side's is, so `dead_share` is the two mixed by the men of each [ASSUMPTION; Jordan to correct]. `sides` is the persons of each side.
    NOT DONE: the fled draw's mounted-pursuit and Discipline terms (a part carries neither, and a unit's pursuer is not named on the outcome)."""
    cfg, carry = _troops.aftermath(), _troops.fatigue()["carry"] == "on"
    recup = cfg["recuperation"] == "on"
    if not (recup or carry) or outcome is None:
        return (), {}
    terms, command = cfg["terms"], composition.require(ARMY)
    rows, dead_share = [], {}
    for ix, side in enumerate((outcome.attacker, outcome.defender)):
        faction, drawn = factions[ix], fielded[ix]
        rid = army_of(w, faction) if faction is not None and drawn is not None else None
        if rid is None or not side.parts:
            continue
        record, deserted = army_read(w, w.records[rid])           # B22.05: the army as the field read it; its write-through is this write
        parts = {p.id: p for p in side.parts}
        other = (outcome.defender, outcome.attacker)[ix]
        held = (other.routed or other.conceded) and not (side.routed or side.conceded)
        shares = {}
        for pid, part in parts.items():
            injured = fled = 0.0
            if recup:
                survivors = max(0.0, 1.0 - part.fight_loss - part.pursuit_loss)
                if part.fight_loss > 0:
                    band = aftermath_band(w, a.id, f"{pid}:injured", terms["injured_held"] * held + terms["injured_pursued"] * (part.pursuit_loss > 0))
                    injured = part.fight_loss * cfg["injured_share"][band]
                if part.ended == "routed" and survivors > 0:
                    rally = rally_of(ix, pid, record)
                    band = aftermath_band(w, a.id, f"{pid}:fled", terms["fled_rally"][rally] if rally is not None else 0)
                    fled = survivors * cfg["fled_share"][band]
                dead = part.fight_loss - injured + part.pursuit_loss * (1.0 - part.captured)
                dead_share[pid] = scale - round(scale * min(1.0, dead))
                shares[pid] = (dead, injured, fled, part.pursuit_loss * part.captured)
        if recup:
            enrolled = enrolled_men(w)
            for pid in (p for p in parts if p in sides[ix] and p in w.persons and w.persons[p].is_cohort):
                beside, on_row = free_men(w, pid, enrolled), sum(n for sf in record["units"] for c, n in sf["assigned"] if c == pid)
                if beside:
                    dead_share[pid] = round((on_row * dead_share[pid] + beside * parts[pid].share) / (on_row + beside))
        for sf in record["units"]:
            losses, weight, tired = [], 0.0, 0.0
            for cohort, n in sf["assigned"]:
                part, who = parts.get(cohort), w.persons.get(cohort)
                fit = 0.0 if who is None or not who.is_cohort else (1.0 if recup else max(0.0, min(1.0, who.body / scale)))
                if part is None or fit <= 0:
                    continue
                weight, tired = weight + n * fit, tired + n * fit * part.stamina_left
                if recup:
                    left, counts = n, []
                    for frac in shares[cohort]:
                        counts.append(min(left, round(n * frac)))
                        left -= counts[-1]
                    losses.append((cohort, *counts))
            if weight <= 0:
                continue
            args = {"name": sf["name"], "losses": tuple(losses), "tick": w.tick, "last_field": (w.tick, tired / weight)}
            record = command(ArmyCommand(record, "lose", args))
        if record != w.records[rid].subject_matter:
            rows.append((rid, record, tuple(Observation(rid, f"{DESERTED_STEM}{unit}", n) for unit, _c, n in deserted)))
    return tuple(rows), dead_share


@effect_for("march")
def _eff_march(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """§E3 (M4, `ED-IN-0279` clause (a)): writes `(Person, body)` and `(Person, stance)` -- ON
    THE LOSING SIDE, on either band. Jordan's ruling on clause (b): a loss writes *"casualties
    only, decrease in morale, and a grudge token"* and nothing else -- the ruling specifies nothing
    for the winner.

    ⚠ B17.03 (THE FIELD'S TYPED OUTCOME): the magnitude is read off the module's frozen `FieldOutcome` (`res.result["result"]`), each
    share an integer on `condition_scale` (a body is cut `body x share // scale`, exact: a side the battle never touched reads the
    scale and loses nothing). A person the side's `parts` name -- a member of the `person` arm, a cohort of an army -- is cut by HIS
    part's share, anyone else by the side's; `broke_observed` rides the part that broke first on each side, winners' too.

    ⚠ CR-24 (`field_winner_casualties`, `H-360`, M4 Ask B (b)): UNDER `engine` (SHIPPED) THE WINNERS TAKE THEIR OWN
    ENGINE CASUALTIES, ON `body` ONLY -- each winner at his own side's share (`SideOutcome.share`) or, where the side's `parts`
    name him, his own part's, never the loser's, and never above the scale (a winner is not raised). A winner is NOT a loser: he is not appended to `touched`,
    so he earns no grudge against his own faction and no morale hit, and he gets no stance row. A winner who also
    marches is one Subject (the mover's). Under `field_casualty_model: total` ("any wound is lethal") a winner who took a
    casualty (his ratio below 1) takes the loser's body-to-0 and the same death write (`death_subjects`,
    `remove_person`) -- no death edge the losers do not have -- and, being dead, does not arrive; a winner at ratio 1
    took none and is untouched. [ASSUMPTION; medium; the entry says "the same engine death rule" and the arm's own rule
    is that a casualty is lethal; killing every winner whatever his ratio would annihilate both sides; revert: every
    winner dies under `total`.] `off` is the field as it was.

    ⚠ v9 IN-13 (#453 §10.4 step 8, THE ARRIVAL): ONE WRITE IS ADDED, AND IT IS PRESENCE, NOT TITLE. On
    `Won` and `Unopposed` every claimant is relocated to the destination (`_relocate`'s pair, keyed on
    the mover: his live `contain` closes and one opens to the target), emitting `army.arrived` beside the band's kind; the gate admits another person's
    legs under its `muster` basis (`state/gate.py::may_muster`). The winner's STANCE is
    never written (his BODY is, under CR-24's `engine` arm, above), and no `hold` moves (R-6, β: title moves by `seize`, `give`, `release` or
    death). `Lost` is unchanged: a routed army stays at its origin (R-7).
    B23.09: the `Won` fold runs casualties, the arrival, then the beaten's withdrawal and the ration, and writes no title; the end-state rule is `seam/ladder.py::field_degree`'s.

    ⚠ `Won`/`Lost` NAME THE ATTACKER'S OWN OUTCOME (`seam/ladder.py::field_degree`), NOT WHICH
    SIDE THIS WRITE LANDS ON. `Won` means the DEFENDERS lost; `Lost` means the ATTACKER'S OWN
    claimants lost. Reading both sides off `res.result["parties"]` and picking the loser by
    `res.degree` is the whole of that translation. This is NOT `kill / wound`'s *"the band is
    read off the ACT'S SUBJECT, never off `the loser` as a fixed party"* correction reapplied --
    that correction was about a payload naming ONE person; a field battle genuinely has two
    candidate losing SIDES and `res.degree` already names which one.

    ⚠ B17.01 (A-67, A-68, A-70, A-80, A-81), `Drawn`: A FIELD IN WHICH BOTH SIDES ARE OUT OR NEITHER IS HAS NO LOSER. Every member
    of both sides (or the drawn cohorts of a side that fought as an order of battle) has his `body` scaled by his own side's, or
    his own subunit's, share under `field_casualty_model` exactly as a winner's is above (`win_share` holds them), and the ration is debited
    as on `Won` and `Lost`. No stance row is written, and nobody is relocated: a drawn army stands at its station, the
    aggressor where the march began and the defender at its own base, so there is no journey for `_relocate` to write (it
    would only close a `contain` edge and open another at the same place). The winners' arm `field_winner_casualties` is the
    winner's switch and a drawn field has none, so it does not gate this write. The fatigue half of A-69 is `27_MB_E`'s (B22).

    ⚠ THE MAGNITUDE IS READ FROM THE ENGINE, NOT INVENTED, ON `wound_harm_model`'s OWN PRECEDENT.
    `field_casualty_model` (`H-148`) names three arms: `scaled_by_degree` (the default -- each
    loser's body scales by the survivor fraction the engine computed for his part, else for his whole side,
    `SideOutcome.share` over `condition_scale`), `total` (every loser's body to 0 -- the control,
    re-running "losing costs everything" deliberately), `none` (body is not written at all -- the
    second control, isolating the write from the band). The default is settled by Jordan's
    2026-09-04 ruling on `wound_harm_model` -- *"the combat engine determines the result there"*
    -- applied to this magnitude too, not by a fresh measurement (`rosters.yaml`'s
    `field_casualty_models` note).

    ⚠ THE STANCE ROWS FOLLOW THE SEEDED-LOYALTY SHAPE (`harness/data/cast.py`'s own
    `stance_from_loyalty`): a FIXED valence of `-1.0` (both are negative sentiments; the sign is
    not swept) and a WEIGHT that is (`field_morale_weight`/`field_grudge_weight`, `H-148`,
    swept `0`/`1`/`3`). The grudge targets the winning army's commander (B23.18, H-342), else the WINNING faction; the morale hit targets the
    LOSER'S OWN faction -- both re-derived from `a.via` (the office the act was exercised
    through, `seat_of`'s own field) and `world_q.field_defender` on the target rung,
    exactly as `loop/sides.py::sides_of` derives them, because both are facts about the ACT and
    re-deriving them here is cheaper and safer than threading a third value through `Resolution`
    for one reader.

    ⚠ v9 IN-52 (the levy-to-field feed, [ASSUMPTION LF-3]): on `Won` and `Lost` each side's treasury is
    debited by what its field ate (`_ration_debits`, the provider's `provision` key), after the casualties
    and the arrival. The treasuries are NOT re-derived here: they are what the provider bounded the troops
    by, and the debit must land on the store that was read. Empty while `field_provisioning` is off.

    ⚠ B20.14 (SCN section G, `field_aftermath`; A-80, A-57/58/66's "a routed defender is re-homed"), `Won` ONLY AND `withdraw` SHIPPED: each routed defender who
    is not removed is re-homed by `_relocate` (`world_q.withdrawal_rung` names where: the nearest rung his own faction holds above the field, else a rung one of the
    faction's seats sits at), and each winner who holds a negative row toward his own faction loses ONE (the newest: a field's morale row is written last). A
    defender is routed when his own part is, else when his side is (the `side` arm names no part), and a side that conceded took all its people off. Title never
    moves here (R-6): the defenders' faction still holds the town, and the aggressor's own `seize` or `seize_place` is what passes it. `off` is the field as it was. [ASSUMPTION;
    medium; Jordan to correct; revert: `field_aftermath = off`. The row `loses one` names no order; the newest is read because it is the one the last field wrote.]

    ⚠ B19.60 (`26_MASS_BATTLE_rout_pursuit_and_giving_ground` section 4, "what the season writes"): a crowd that lost is cut by its part's `share` (its men
    after the fight and the whole chase), so the men the chase TOOK ALIVE leave its body as the men it felled do. The loser's Subject carries the part's
    `field:rallied`, `field:pursuit_loss` and `field:captured`.

    ⚠ WOUNDS (A2; ED-898): NO PERSON OF NAME IS CUT BY THEIR TROOPS' SHARE, AND NONE DIES. The winners are not harmed; each of the beaten rolls once to get
    away, and one who fails is held by the winner's side (`_captor_seat`, `person.taken`). A squad has no troops: its persons are cut by their own parts."""
    if res is None or not isinstance(res.result, dict):
        raise Unspecified(
            f"`march` on {_operand(a, 'subject')!r} was folded with no result to read a "
            f"casualty count from", "S39.4/H-98",
            needs="a Resolution from `resolve()`'s seam branch -- the mass_battle provider",
            law="M4 (`ED-IN-0279` clause (a)) -- the magnitude is READ from the engine's own "
                "survivor ratio, never invented here")
    if res.degree == DECLARED:
        return NO_CHANGE
    if res.degree == INVESTED:
        return _siege(w, a, res)
    parties = res.result.get("parties") or {}
    attackers = list(parties.get("claimants") or [])
    defenders = list(parties.get("subject_members") or [])
    # B17.03: the module's frozen `FieldOutcome`, `None` where no field was fought (`Unopposed`; `Invested` returned above).
    outcome = res.result.get("result")
    if outcome is None and res.degree != UNOPPOSED:
        raise Unspecified(
            f"`march` on {_operand(a, 'subject')!r} was folded as {res.degree!r} with no field outcome to read a casualty from",
            "S39.4/H-98", needs="a `FieldOutcome` under `Resolution.result['result']` (the mass_battle provider's)",
            law="B17.03 -- the magnitude is READ from the engine's own outcome, never invented here")
    sides = (None, None) if outcome is None else (outcome.attacker, outcome.defender)
    scale = w.fixtures.get("condition_scale")
    target = _operand(a, "subject")
    # v9 IN-13 (#453 §9.6, THE ARRIVAL): on `Won` and `Unopposed` every claimant is relocated to the
    # destination through `move`'s one journey body (`_relocate`, keyed on the mover), and the band
    # emits `army.arrived` beside its own kind. A claimant ALREADY PRESENT under the destination (an
    # army marching on the settlement it stands in) makes no journey [ASSUMPTION; medium; Jordan to
    # correct; revert: relocate him onto the settlement rung anyway]; a band whose army moves nobody
    # and fells nobody declines (`march.refused`), never a fabricated `army.arrived`.
    # ⚠ `Lost` IS UNCHANGED -- #453 R-7 [ASSUMPTION; medium; Jordan to correct; revert: Jordan
    # states that a routed army arrives, and `test_march.py`'s exit (i) Lost arm is re-pinned]: A
    # ROUTED ARMY STAYS AT ITS ORIGIN. And R-6, carried: a won field writes PRESENCE, never title --
    # β, occupation then `seize` (`_eff_seize`'s Rung half), not α (a won field transferring the
    # hold): ruled, A-66 (presence, then the victor's choice), A-58, A-68, A-70.
    arrive = res.degree in (WON, UNOPPOSED)
    # ⚠ THE MOVERS ARE THE CLAIMANTS THE GATE'S `muster` BASIS WILL ADMIT (`state/gate.py::may_muster`
    # and `refuse_unauthored`'s `rehomed`), asked HERE so an act the precondition admitted is never
    # killed at the gate -- `_eff_seize`'s precedent (`may_seize` inside the effect). DEFENSIVE: in the
    # fold `_admits` re-runs at ENCOUNTER and `mustered` is live commit ∩ live contain, so a claimant
    # the seat may not muster, or one with no home to re-home from, is reachable only through a
    # hand-built `Resolution`; he stays where he is. The actor's own legs are `T-m`'s.
    movers = (_not_yet_under(w, attackers, target, a.actor, a.via) if arrive else [])
    # B23.05 (U5d-LAND edit 4; A-68, A-70): AN UNOPPOSED ENTRY ONTO LAND ANOTHER FACTION HOLDS takes D6's one draw (`world_q.arrival_entry`, keyed on the act) and
    # its Events carry the reading (`Change.ending`): `aggression` occupies, `trespass` does not (`world_q.occupies`). The army arrives either way; title never
    # moves here. `entry_draw: off` (the control) draws nothing and every such entry is aggression, as before. An entry the holder's leave covers
    # (`world_q.passage_granted`) is no entry onto another's land against his will: no draw is taken and no reading is carried.
    entry = arrival_entry(w, a.id, a.actor, target, seat_faction(w, a.via)) if res.degree == UNOPPOSED and movers else ()
    attacker_lost = res.degree == LOST
    drawn_field = res.degree == DRAWN
    losers = [] if res.degree in (UNOPPOSED, DRAWN) else (attackers if attacker_lost else defenders)
    # ED-IN-0306: a side that fought as an order of battle bleeds only where it fought -- the cohorts its troops were
    # drawn from (`parties["fielded"]`, the provider's) -- not everybody who happened to be mustered beside them. A
    # side that fought as a headcount (None) loses all its mustered people, as before.
    drawn = (parties.get("fielded") or (None, None))[0 if attacker_lost else 1]
    if drawn is not None and res.degree not in (UNOPPOSED, DRAWN):
        losers = list(drawn)             # cohorts do not stand beside their army: they are the people at home
    loser_side = 0 if attacker_lost else 1

    def share_of(side_ix: int, pid: str) -> int:
        """B17.03: the share (an integer on `scale`) a person is cut by -- his own part's where his side's `parts` name him (a
        member of the `person` arm, a cohort of an army), else his side's. The `side` arm names no part, so it is the side's
        one share for everyone, as it was."""
        side = sides[side_ix]
        return next((part.share for part in side.parts if part.id == pid), side.share)

    def part_of(side_ix: int, pid: str):
        """B19.60: the part of side `side_ix` that names `pid`, or None (the `side` arm names none)."""
        return next((part for part in sides[side_ix].parts if part.id == pid), None)

    # B17.03: the part that broke first on EACH side (`SideOutcome.broke_first`), whichever side lost: `broke_observed` rides it.
    side_broke = tuple(None if side is None else side.broke_first for side in sides)
    touched = [pid for pid in losers if pid in w.persons]
    model = w.fixtures.get("field_casualty_model")
    require_member(
        model, FIELD_CASUALTY_MODELS, f"field-casualty model {model!r} is not in the roster",
        "H-148", law="`wound_harm_model`'s own precedent -- an unrecognised mode silently "
        "falling back would make every measurement of this sweep read the control")
    winner_arm = w.fixtures.get("field_winner_casualties")
    require_member(
        winner_arm, FIELD_WINNER_CASUALTY_ARMS, f"field-winner-casualties arm {winner_arm!r} is not in the roster",
        "H-360", law="`field_casualty_model`'s own precedent -- an unrecognised arm silently falling back would "
        "make every measurement of this switch read the control")
    fielded = parties.get("fielded") or (None, None)
    # B22.03, B22.04: what the field writes on the army rows of the sides that fought as an order of battle (`_army_aftermath`; none where `aftermath.recuperation` is off, which reads no row and calls nothing here), and,
    # under `aftermath.recuperation`, the share of each cohort's body that stays once the dead alone are cut from it (the rest of its loss is on the row, never in the body too).
    def rally_of(ix: int, pid: str, record: dict):
        """The band of the last rally draw (`FieldReport.draws`) of a unit the cohort `pid` fed on side `ix`, or None where none was drawn."""
        units = {sf["name"] for sf in record["units"] if any(c == pid for c, _n in sf["assigned"])}
        bands = [d[5] for d in outcome.report.draws if d[2] == "AB"[ix] and d[4] == RALLY_DRAW and d[3] in units]
        return bands[-1] if bands else None
    army_rows, dead_share = _army_aftermath(w, a, outcome, fielded, (seat_faction(w, a.via), field_defender(w, a.via, target)) if outcome is not None else (None, None), (attackers, defenders), scale, rally_of) \
        if (_troops.fatigue()["carry"] == "on" or _troops.aftermath()["recuperation"] == "on") else ((), {})

    # WOUNDS (decision A2 rule 3; ED-898): A FIELD NEVER CUTS A PERSON OF NAME BY THEIR TROOPS' SHARE, and the winners are not harmed. Each of the beaten makes
    # ONE roll to get away (`escape_ob`, harder in a stormed town): Success or better, away unhurt; Partial, away one step worse; Failure, one step worse and
    # held at a seat of the winner's side. `total` and `none` are the controls and keep the field as it was.
    # A SQUAD -- persons of name alone, no crowd and no army row on either side -- has no troops' share: each one's part is their own fighting and is cut as
    # before, winners and a draw too; only the taking of the beaten is added.
    scaled = model == "scaled_by_degree"
    squad = tuple(fielded) == (None, None) and not any(w.persons[p].is_cohort for p in (*attackers, *defenders) if p in w.persons)
    spared = scaled and not squad
    worse, taken = {}, {}                   # pid -> his body after; pid -> the `detain` edge a failed roll opens
    if scaled and res.degree in (WON, LOST):      # the roll
        floors = w.fixtures.get("band_floors")["body"].values()
        stormed = (res.degree == WON and target in w.rungs and w.rungs[target].kind in SUBTREE_OCCUPATION_KINDS
                   and relief_of(w, seat_faction(w, a.via), target) is None)          # a relief is fought outside the walls
        ob = w.fixtures.get("escape_ob")["stormed" if stormed else "field"]
        winners = [p for p in (defenders if attacker_lost else attackers) if p in w.persons]
        for pid in (attackers if attacker_lost else defenders):
            person = w.persons.get(pid)
            if person is None or person.is_cohort:
                continue
            degree = _survivor_roll(w, pid, person.body, person.body_ceiling, "field.escape", ob)
            if degree in (Degree.SUCCESS, Degree.OVERWHELMING):
                continue
            if spared:
                worse[pid] = marked_ceiling(person.body, floors)  # one step down: to just under the floor they stand at
            held = None if degree is Degree.PARTIAL else _captor_seat(w, a, target, winners, not attacker_lost, pid)
            if held is not None:
                taken[pid] = _detain_edge(w, a, pid, held[0]), held[1]

    def body_share(side_ix: int, pid: str) -> int:
        """The share of a person's body that stays: his part's dead-only share where the field wrote his loss on his army's row (`dead_share`), else `share_of`."""
        return dead_share[pid] if pid in dead_share else share_of(side_ix, pid)

    # CR-24: THE WINNERS, A SEPARATE LIST -- NEVER `touched` (which feeds the stance rows below), so a winner earns no
    # grudge against his own faction and no morale hit. The winning side is the one `losers` is not; a side that fought as
    # an order of battle bleeds only its drawn cohorts (`fielded`), as the loser does. Each carries his own share: his part's
    # (a person the side names, or a cohort), else his side's, an integer on `scale` so a winner is never raised. Under `total`
    # only a winner who took a casualty (his share below the scale) dies.
    win_share: dict = {}                     # pid -> his share; its keys ARE the winners (both sides, on `Drawn`), in side order
    win_side: dict = {}                      # pid -> which side he is on (0 the attacker's, 1 the defender's), for `broke_observed`
    if drawn_field:
        # B17.01: nobody lost, so both sides are written as a winner is, each by its own share.
        take = ((0, fielded[0] if fielded[0] is not None else attackers),
                (1, fielded[1] if fielded[1] is not None else defenders))
    elif winner_arm == "engine" and res.degree != UNOPPOSED:
        win_ix = 1 - loser_side
        win_drawn = fielded[win_ix]
        take = ((win_ix, win_drawn if win_drawn is not None else (attackers if win_ix == 0 else defenders)),)
    else:
        take = ()
    if model != "none":
        loser_set = set(losers)
        for side_ix, win_side_pids in take:
            for pid in win_side_pids:
                if pid not in w.persons or pid in loser_set or pid in win_share or (spared and not w.persons[pid].is_cohort):
                    continue
                mine = body_share(side_ix, pid)
                if model == "total" and mine >= scale:
                    continue            # under `total` only a winner who took a casualty dies
                win_share[pid], win_side[pid] = min(scale, max(0, mine)), side_ix
    if model == "total":
        movers = [pid for pid in movers if pid not in win_share]     # a winner the arm kills does not arrive
    debits = _ration_debits(w, res)
    aftermath = w.fixtures.get("field_aftermath")
    require_member(
        aftermath, FIELD_AFTERMATHS, f"field-aftermath arm {aftermath!r} is not in the roster",
        "B20.14", law="`field_winner_casualties`' own precedent -- an unrecognised arm silently falling back would make every measurement of this switch read the control")
    # B20.14: THE AFTERMATH OF A WON FIELD, decided BEFORE perform so each Subject is named for what it will be written by. `retreat` is `{pid: the rung he is re-homed to}`
    # for each routed defender who is not removed (under `total` every loser dies, so none is); `eased` is `{pid: his own faction}` for each winner who holds a row against it
    # and does not die (under `total` a winner who took a casualty does: `win_share`'s keys).
    retreat, eased = {}, {}
    if aftermath == "withdraw" and res.degree == WON:
        homes = home_of(w) if model != "total" else {}
        for pid in (pid for pid in losers if pid in w.persons and model != "total" and pid not in taken):
            part, side = part_of(1, pid), sides[1]
            # ⚠ THE GATE'S `muster` BASIS ADMITS A RE-HOME ONLY OF A PERSON THE ACT'S SEAT MAY MUSTER (`may_muster`: committed to the seat's faction, or sworn to it), as
            # `_not_yet_under` asks of the marchers; a beaten defender is the OTHER faction's, so the gate refuses the whole march (`march.refused`, casualties and all) the
            # moment his `contain` is rewritten under this act. He is asked of here for `_eff_seize`'s reason (an act the precondition admitted is not killed at the gate), which
            # leaves the retreat reaching only a defender the seat may muster. S-R04.c4.05: EVERY OTHER BEATEN DEFENDER WITHDRAWS BY HIS OWN `move` (`T-m`), formed on
            # `world_q.withdrawals` (the same `withdrawal_rung`) on a later day -- the rival's flight is his own act, not the winner's march.
            if (side.conceded or (part.routed if part is not None else side.routed)) and may_muster(w, a.actor, a.via, pid):
                dest = withdrawal_rung(w, target, pid, homes.get(pid))
                if dest is not None:
                    retreat[pid] = dest
        victors = fielded[0] if fielded[0] is not None else attackers
        for pid in dict.fromkeys(victors):
            fac = faction_holding(w, pid) if pid in w.persons and not (model == "total" and pid in win_share) else None
            if fac is not None and held_against(w.persons[pid], fac):
                eased[pid] = fac
    # A WON RELIEF BREAKS THE SIEGE: the besiegers' commander is no longer in it. A lost or drawn one leaves it standing. [ASSUMPTION; Jordan to correct]
    relieved = relief_of(w, seat_faction(w, a.via), target) if res.degree == WON else None
    if not touched and not movers and not debits and not win_share and not retreat and not eased and not army_rows and not worse and relieved is None:
        return NO_CHANGE
    attacker_faction = seat_faction(w, a.via)
    defender_faction = field_defender(w, a.via, target)          # B23.10: `sides_of`'s one owner of the defence, so the title tail names the defender it mustered
    winner_faction = defender_faction if attacker_lost else attacker_faction
    winning_side = defenders if attacker_lost else attackers
    loser_faction = attacker_faction if attacker_lost else defender_faction
    if model == "none" and winner_faction is None and loser_faction is None:
        touched = []
        if not movers and not debits and not retreat and not eased and relieved is None:
            return NO_CHANGE
    morale_w = w.fixtures.get("field_morale_weight")
    grudge_w = w.fixtures.get("field_grudge_weight")
    # B23.18 (H-342, CF-E8-6; A-2, A-59): THE LOSER'S GRUDGE NAMES THE VICTOR -- the person who holds the winning army's command (`world_q.army_commander`,
    # the army Record's holder, when he stood on the winning side), and the winning faction only when the winning side fought under no such army. The morale
    # row toward the loser's own faction is unchanged. [ASSUMPTION; medium; Jordan to correct; revert: `grudge_at = winner_faction`.]
    grudge_at = army_commander(w, winner_faction, winning_side)[1] or winner_faction
    # The fold emits the kinds its subjects EARN (`loop/resolve.py`: an empty `earned` set means
    # *every* declared kind, a non-empty one means *only* those). So the kinds are earned as a whole:
    # with an army that moves, the band publishes both its kind and the arrival; with nobody moving
    # (`Lost`, or a `Won` whose army already stood there), the losers earn the band's own kind alone and
    # no arrival is published.
    # CP-T02-01 / HR-1: THE SAME RULE WITH EVERY SUBJECT'S KINDS NAMED. `Won` and `Lost` declare
    # `person.died` and `tenure.closed` too, so a subject earning `None` (every declared kind) would
    # publish a death on every fought field; and a dead loser naming `person.died` beside subjects
    # earning `None` would silence the band's kind and the arrival (`_fold` keeps only named kinds once
    # any is named). So a mover earns the band's own kinds (`own_kinds`: the band's kind and the
    # arrival), a loser and a treasury the same beside a moving army and the band's kind alone when
    # nobody moves, and a loser the `total` arm
    # kills earns `person.died` beside them, his seats `tenure.closed` (`death_subjects`).
    own = tuple(k for k in own_kinds(VERB_TABLE["march"].emits_at(res.degree)) if k != TAKEN)     # only a `detain` edge earns it
    loser_earns = own if movers else (_band_kind(res.degree),)
    dies = model == "total"

    def perform() -> None:
        _casualties()
        for pid, body in worse.items():
            if pid in w.persons:
                w.persons[pid].hurt(body, w.tick)
        for pid, (edge, place) in taken.items():
            w.add_tenure(edge)
            if place != place_of(w, pid):
                _relocate(w, a.id, place, pid)      # brought to where the seat's holder stands
        # THE ARRIVAL, AFTER THE CASUALTIES: on `Won` the losers are the defenders, never a mover.
        for pid in movers:
            _relocate(w, a.id, target, pid)
        # B20.14: THE BEATEN WITHDRAW, and each winner's newest row against his own faction is eased (read now, after the casualties: a loser's own rows are not his).
        for pid, dest in retreat.items():
            _relocate(w, a.id, dest, pid)
        for pid, fac in eased.items():
            p = w.persons[pid]
            row = held_against(p, fac)[-1]
            rows = list(p.stance)
            rows.pop(len(rows) - 1 - rows[::-1].index(row))
            p.stance = rows
        if relieved is not None and relieved.actor in w.persons:
            w.persons[relieved.actor].under_way = None
        # v9 IN-52 [LF-3]: THE FIELD EATS ITS RATION from each side's treasury, last.
        for rid, consumed in debits:
            for kind, units in consumed:
                _debit(w.rungs[rid], kind, units)

    def _casualties() -> None:
        for pid in touched:
            p = w.persons[pid]
            if model == "total":
                p.hurt(0, w.tick)
            elif scaled and (p.is_cohort or squad):
                # B17.01: capped as the winner's is, a loss never raises; B17.03: exact integer arithmetic on the body scale
                # B19.60: the part's own share, its men after the fight and the WHOLE chase: the men taken alive leave the body like the men the chase
                # felled (custody is not wired, so they are the loser's loss and nobody's gain; the count rides the Event as `field:captured`)
                p.hurt(max(1, int(p.body) * min(scale, max(0, body_share(loser_side, pid))) // scale), w.tick)
            # `none`: the control arm -- body is not written at all.
            rows = list(p.stance or [])
            if grudge_at:
                rows.append((grudge_at, -1.0, grudge_w))
            if loser_faction:
                rows.append((loser_faction, -1.0, morale_w))
            p.stance = rows
            # ⚠ `remove_person` ON THE `total` ARM'S OWN body==0, `_eff_kill`'s PRECEDENT (whenever a
            # write leaves `p.body <= 0`): without it `total` would leave a living person recorded at
            # body 0, a state no other path in this engine produces, and ED-IN-0279's own first row
            # named `Person.exists` on participants. `scaled_by_degree` floors at 1 and never reaches
            # this, on `wound_harm_model`'s own precedent that a wound (never total) cannot kill.
            if p.body <= 0:
                w.remove_person(pid)
        # CR-24: the winners' casualty is `body` ONLY -- no stance row (the loop above is the only place one is written).
        for pid in win_share:
            p = w.persons[pid]
            p.hurt(0 if model == "total" else max(1, int(p.body) * win_share[pid] // scale), w.tick)
            if p.body <= 0:
                w.remove_person(pid)       # the `total` arm's own death rule, as the loser's above
        # B22.03, B22.04: THE ARMY ROWS, at this same site, on every band that writes a casualty (`Drawn`'s both sides too): the loss by kind and the unit's last field.
        for rid, new, _seen in army_rows:
            w.records[rid].subject_matter = new
    fields = ("stance",) if model == "none" else ("body", "stance")
    # G4 -- WHAT IT NAMES: the losers by the fields the casualty writes (earning as above); the movers
    # WHOLE, `move`'s reason (a `contain` leg is stored on its Person, so his digest carries the legs).
    # v9 IN-52: each debited treasury is a subject by its `stores`, earning what the losers earn
    # (`loser_earns`): the band's own kinds beside a moving army, the band's kind alone when nobody
    # moves.
    losers_named = tuple(
        s for pid in touched
        for s in (death_subjects(w, pid, loser_earns, fields=fields) if dies
                  else (Subject.entity("persons", pid, earns=loser_earns, fields=None if pid in retreat or pid in taken else fields,     # B20.14: a retreater is WHOLE, as a mover is
                                       observed=broke_observed(pid, side_broke[loser_side])
                                       + (field_observed(pid, part_of(loser_side, pid), scale) if sides[loser_side] is not None else ())
                                       + (at_observed(pid, retreat[pid]) if pid in retreat else ())),)))      # B22.07: a retreater went somewhere too
    # CR-24: a winner who also moves is ONE Subject -- the mover's, whole-entity -- so only a winner who stays is named
    # here, by `body` alone (the field he is written by); under `total` a dying winner is named by his death.
    # B20.14: and a winner whose row is eased is one Subject too, `stance` beside the `body` he may be written by; one who is only eased carries no `broke` Observation.
    movers_set = set(movers)
    escaped = tuple(Subject.entity("persons", pid, earns=loser_earns, fields=None if pid in taken else ("body",))
                    for pid in dict.fromkeys([*worse, *taken]) if pid not in set(touched))
    captives = tuple(Subject.edge(edge, earns=TAKEN) for edge, _place in taken.values())
    winners_named = tuple(
        s for pid in dict.fromkeys(list(win_share) + list(eased)) if pid not in movers_set
        for s in (death_subjects(w, pid, loser_earns, fields=("body",)) if dies and pid in win_share
                  else (Subject.entity("persons", pid, earns=loser_earns,
                                       fields=(("body",) if pid in win_share else ()) + (("stance",) if pid in eased else ()),
                                       observed=broke_observed(pid, side_broke[win_side[pid]]) if pid in win_share else ()),)))
    # B20.05: the field's report rides the band Event, once (`carry_scene`): what each phase cost each side.
    return Change(carry_scene(losers_named + winners_named + escaped + captives
                              + tuple(Subject.entity("persons", pid, earns=own, observed=broke_observed(pid, side_broke[0]) + arrived(w, pid, target))
                                      for pid in movers)
                              + tuple(Subject.entity("persons", pid, earns=loser_earns, fields=("under_way",))
                                      for pid in ((relieved.actor,) if relieved is not None and relieved.actor in w.persons else ()))
                              + tuple(Subject.entity("rungs", rid, earns=loser_earns, fields=("stores",))
                                      for rid in dict.fromkeys(rid for rid, _ in debits))
                              + tuple(Subject.entity("records", rid, earns=loser_earns, observed=seen) for rid, _new, seen in army_rows),
                              phase_summary_observed(target, None if outcome is None else outcome.report) + orders_observed(target, outcome) + draws_observed(target, outcome)), perform,
                  ending=entry, taken=frozenset(taken))


def _captor_seat(w: "World", a: "Act", target: str, winners: list, attacker_won: bool, prisoner: str) -> Optional[tuple]:
    """WOUNDS (CRT-008): `(seat, place)` A PERSON TAKEN ON A LOST FIELD IS HELD AT -- a seat of the winning side, and the place its holder stands, where the
    prisoner is brought. The winner's army commander's seats first, then the seat the march was made through where the marcher won, then the winning
    faction's others; of those, one whose holder could release them there (`may_determine` asked `at` that place) comes before one that could not, whose
    prisoner waits for a peace's terms (decision B6, WAR AND PEACE's line). `None`, the winning side holding no seat: they get away, hurt. [ASSUMPTION;
    medium; Jordan to correct]"""
    faction = seat_faction(w, a.via) if attacker_won else field_defender(w, a.via, target)
    commander = army_commander(w, faction, winners)[1]
    seats = sorted(t.object for t in (w.persons[commander].tenures if commander is not None else ()) if t.kind == "hold" and t.live and t.object in w.offices)
    if attacker_won:
        seats.append(a.via)
    if faction is not None:
        seats += sorted(o for o in w.offices if seat_faction(w, o) == faction)
    found = []                              # (could not release them, order, seat, place)
    for n, seat in enumerate(seats):
        held = hold_force(w, seat)
        place = None if held is None or held.subject == prisoner else place_of(w, held.subject)
        if place is not None and w.contain_ascends(prisoner, place):
            found.append((not may_determine(w, held.subject, seat, prisoner, at=place), n, seat, place))
    return min(found)[2:] if found else None


def _siege(w: "World", a: "Act", res: "Resolution") -> Change:
    """THE `Invested` BAND: AN ARMY THAT OUTNUMBERS THE MEN ON THE WALLS SHUTS THE TOWN IN. Its commander is in the middle of the siege from today (`Person.under_way` with no last day; `queries/world_q.py::at_work`), and
    that is all that is written: the walls are not worn and nobody is hurt or moved. What the siege does is read off it: the town is cut off (`world_q._beyond_towns`), the besiegers eat from
    their march's treasury (`world_q.away`, `loop/matter.py`), the holder may surrender (`world_q.towns_to_yield`) or march to relieve it (`world_q.relief_of`).

    MEN ARE COUNTED THE SAME ON BOTH SIDES (`world_q.host_men`), and no ratio is asked: more than the men on the walls, not three to one. A target that shuts no town in (land with none held
    through it) is no siege. `NO_CHANGE` otherwise, and the act is `march.refused`. [ASSUMPTION; Jordan to correct: strictly more men invests; a siege wears no wall; the walls are a town's, so a march on land shuts in the towns held
    through it]"""
    target = _operand(a, "subject")
    parties = res.result.get("parties") or {}
    p, here = w.persons.get(a.actor), place_of(w, a.actor)
    if (p is None or here is None or not towns_shut_by(w, target)
            or host_men(w, parties.get("claimants") or (), seat_faction(w, a.via)) <= host_men(w, parties.get("subject_members") or (), field_defender(w, a.via, target))):
        return short_of(a, "the army does not outnumber the men on the walls")
    u = p.under_way
    again = u is not None and u.until == NO_END
    if again and subject_of(u.act) == target:
        begun = u.begun                 # pressing again keeps the days already sat
    else:
        begun = u.until if u is not None and not again else (w.tick, FIRST_DAY)
    sat = Underway(a, here, here, begun, NO_END)

    def perform() -> None:
        p.under_way = sat
    return Change((Subject.entity("persons", p.id, earns=_band_kind(INVESTED), fields=("under_way",)),), perform)


def _ration_debits(w: "World", res: "Resolution") -> list:
    """v9 IN-52 [ASSUMPTION LF-3, delegated-ruled]: WHAT THE FIELD EATS, `[(treasury rung, consumed), ...]`,
    attacker then defender -- the provider's `provision` key (`seam/wrappers/mass_battle.py::resolve`), the
    `settlements.provision` entry's `consumed` beside the treasury it was bounded by. A side with no
    treasury rung, or nothing consumed, is left out. EMPTY WHILE `field_provisioning` IS OFF (a hand-built world; ON in the shipped, uncapped realm): the
    entry consumes nothing on the control arm, so this reads no fixture of its own and the arm has one
    owner. An `Unopposed` march fought no field and its result carries no `provision`."""
    return [(rid, tuple(consumed)) for rid, consumed in (res.result.get("provision") or ())
            if rid is not None and consumed and rid in w.rungs]


def _band_kind(degree: str) -> str:
    """The kind a band names for its OWN outcome: the FIRST of `march`'s `emits[degree]`, by the
    row's declared order (`verb_table.yaml`, `march`'s `emits_note`: the band's kind first, then the
    arrival). Read off the table, so no kind is spelt here."""
    return VERB_TABLE["march"].emits_at(degree)[0]


def _not_yet_under(w: "World", pids: list, target: str, actor: "str | None" = None,
                   via: "str | None" = None) -> list:
    """The claimants in `pids` (in order) who are persons, are NOT already present under `target`, and
    whose journey the gate will admit: present = his live `contain` target and everything above it
    (`world_q.home_of` + `ancestry`, the two owners), and a march on a rung in that chain is no
    journey. `home_of` is read ONCE for the whole band, and only if some claimant is a person; the
    chain is walked once per distinct home.

    ADMITTED = the actor (his own legs are `T-m`'s, home or none), or another person the seat may
    muster (`may_muster`) who HAS a home: the gate's `muster` basis admits only a re-home, a `contain`
    closed AND opened (`refuse_unauthored`'s `rehomed`), so a claimant with no live `contain` has
    nothing to close and the gate would refuse his opening alone. He is left where he is."""
    live = [pid for pid in pids if pid in w.persons]
    if not live:
        return []
    homes = home_of(w)
    chains: dict = {}
    out = []
    # ED-IN-0306 phase 4: what "already there" means is `world_q.occupies`'s, so the two cannot disagree. Beneath a
    # settlement is there; a territory is occupied only AT it, so an army housed in one of its towns still arrives.
    by_subtree = w.rungs[target].kind in SUBTREE_OCCUPATION_KINDS if target in w.rungs else True
    for pid in live:
        here = homes.get(pid)
        if here not in chains:
            chains[here] = ancestry(w, here)
        if target in chains[here] and (by_subtree or here == target):
            continue
        if pid != actor and not (here is not None and may_muster(w, actor, via, pid)):
            continue
        out.append(pid)
    return out


# =================================================================================================
# v9 IN-12 step 9 (#453 §9.4, G15 *the person*): THE TWO ACTS THAT RAISE A PERSON'S OWN STATE --
# `tend` (the body) and `train` (a capability). Here, beside the body's other writers, because `tend`
# is the first path that raises what `fight`, `march` and MATTER only lower, and `train` is its sibling
# on the same G15 row (#453: *'`train` -- axis: field (body vs capability)'*).
# =================================================================================================

@effect_for("tend")
def _eff_tend(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 9 (#453 §9.4) -- `tend` RAISES THE SUBJECT'S `Person.body` TO THE BODY'S SCALE.

    THE MAGNITUDE IS `restore`'s FORMULA READ ON A BODY (`loop/effects_economy.py::_rise`): the headroom
    to the ceiling -- the person's own `Person.body_ceiling` (v11 CP-T03-07), built at `condition_scale` and lowered
    only by a fight's lasting mark (`_marks`) -- of which `Fixtures.tend_share` lands (R04.c2d B37p.04: 0.5 ships, a share, so a wound mends in more than one tend;
    1.0 is the whole headroom), taken whole at a full band, because the `share` term is the commons of a fabric and a body has none, and
    `f(degree)` is `rosters.yaml: task_fraction`'s share of it (B07.02, `H-164`; the identity with no band, share 1; a share of a gap already closed
    writes the body to itself, which the gate reads as no change -> `tend.refused`). So one tender restores a person whole in one act at `tend_share` 1.0 (the control; 0.5 ships, R04.c2d B37p.04), as
    one hand raises a fabric to its ceiling [ASSUMPTION; medium; Jordan to correct; revert: a swept
    fixture fraction of the headroom -- #453's *'fast partial and slow full form'*, C-48].

    DECLINES: a subject that is no person (dead, or never one) is `NO_CHANGE` -> `tend.refused`; a body
    already whole is written to itself, which the gate reads as no change (`NoOpReceipt`) -> `tend.refused`.
    Two tenders on one person in one fold: the first restores him, the second moves nothing and is refused
    -- the outcome is the same whichever arrives first.

    B12a.69 (U5d_WR §3, F-WR-23) -- A TEND IS WITNESSED: its subject carries the `(who, "body", v)` Observation `_eff_kill` writes (`body_observed`),
    `v` the MENDED body written (`whole`, a marked man's ceiling), never `p.body` read here (the pre-tend body). It rides the
    `body.tended` Event, which WITNESS deposits to the tender, so his claim of the wound is superseded by a claim of the mended
    body (`world_q.wounded_with`: newest claim wins) and the healed man stops drawing `tend`. A refused tend (no person; a body already
    whole, `NoOpReceipt`) writes nothing and so deposits nothing. MATTER's recovery writes it too (B37p.05, `loop/matter.py`)."""
    who = _operand(a, "subject")
    p = w.persons.get(who)
    if p is None or (is_townspeople(w, who) and who not in flock(w, a.actor)):
        return NO_CHANGE     # v19 HOLY PLACES: a town's own crowd is tended only by the Church's man where a church stands; anyone may still tend one person
    # v11 CP-T03-07: HEALS TOWARD THE PERSON'S OWN CEILING, never `condition_scale`: a marked man is restored to his mark.
    # B07.02 (18-A edit 5, D-05): the band lets a share of the headroom land (`_scaled`; share 1, or no band, is the whole).
    # R04.c2d B37p.04 (CP-T10-04 items 3, 4): `tend` HEALS `tend_share` OF THE HEADROOM to the ceiling (floored, at least 1 while a gap is open), then the band's share of that; `tend_share` 1.0 is the whole headroom as before.
    gap = max(p.body, p.body_ceiling) - p.body
    headroom = max(int(gap * w.fixtures.get("tend_share")), 1 if gap > 0 else 0)     # GOODS/2 (W5): the last point of healing rounds UP, so a person one point short of whole can be tended
    whole = p.body + _scaled(headroom, res, ceil=True)

    def perform() -> None:
        p.body = whole
    return Change((Subject.entity("persons", who, fields=("body",), observed=body_observed(who, whole)),), perform)


@effect_for("train")
def _eff_train(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 9 (#453 §9.4; K-20, K-21) -- `train` RAISES ONE CAPABILITY OF THE SUBJECT BY ONE.

    THE CAPABILITY IS THE VOCATION THE ACT CARRIES on the operand `rosters.yaml: vocation_sourced` names
    for its verb (`kind` for `train`), one Candidate per vocation in `VOCATIONS` (the skills the verb table's `capability:` column names)
    (`decision/options.py::opening_set`). ⚠ J-13 ANSWERED (iii) AS THE INTERIM [medium; Jordan to
    correct]: it writes `Person.capability` ONLY WHERE A CASE NAMES A VOCATION -- so the key must be a
    `VOCATIONS` member (K-20's range: Thread Sensitivity has no carrier, H-85, P-08) and the SUBJECT
    need not hold it: a non-holder is minted `{key: 1}` (B05.09, `raised_capability`), his opposition and fight score unchanged until the rank
    passes `pool_default` (`seam/wrappers/pool.py::score`), his social pool one die up (`::faculty`). The ACTOR's own capability is
    NOT read: capability gates nothing (#353 §9.2), here as at formation. ONE whole point, the unit of a
    dice count [ASSUMPTION; medium; Jordan to correct; revert: a swept fixture step].

    DECLINES (`NO_CHANGE` -> `train.refused`): no such subject; a key that is no vocation; a rank at its
    row's ceiling."""
    who = _operand(a, "subject")
    key = _operand(a, VOCATION_SOURCED[a.verb])
    p = w.persons.get(who)
    if p is None or key not in VOCATIONS:
        return NO_CHANGE
    raised = raised_capability(p, key)                  # mints per CORE Edit 9; None at the ceiling
    if raised is None:
        return NO_CHANGE
    # B22.13 (14-VM-B Edit 3): `train` contests `a task` and writes only at Overwhelming and Success (`loop/resolve.py` calls an effect only for a band whose writes are non-empty), so the ONE whole
    # point lands whole where the effect is reached: a Partial lesson emits `training.practised` and a Failure `training.fruitless`, and neither runs this body.

    def perform() -> None:
        p.capability = raised
    return Change((Subject.entity("persons", who, fields=("capability",)),), perform)


# =================================================================================================
# v9 IN-12 step 13 (#453 §9.4, G15 *the person*): `forgive`, THE CLOSER OF WHAT `march` WRITES -- here,
# beside `_eff_march`, the only other runtime writer of `Person.stance`. It shares `march`'s write row and nothing
# else (#453 §9.5): an `own` social act on the actor's own rows, not a contested act on the losers'.
# =================================================================================================

@effect_for("forgive")
def _eff_forgive(w: "World", a: "Act", res: "Resolution | None" = None) -> Change:
    """v9 IN-12 step 13 (#453 §9.4; K-41, K-49) -- `forgive` REMOVES THE ACTOR'S OWN ROWS AGAINST `subject`.

    The rows are `queries/person_q.py::held_against`'s (his own stance rows naming the referent with a
    valence below zero); every other row he holds stays, in order, so `stance_toward(actor, subject)` reads
    0.0 afterwards wherever no positive row names the referent. He writes only his own field (`Person.stance`, by `Subject.entity`; no Tenure is touched, so
    `T-m` is not in play), never another's.

    DECLINES (`NO_CHANGE` -> `forgive.refused`): an actor who is no person; nothing held against the
    referent (#453: *'no negative row -> `NO_CHANGE`'*).

    B28.05 (S1-D §2): THE DRAWN MARK. The act is a `graded_tasks` row, so its band arrives on `res` (a lost draw folds to `forgive.failed` before
    this effect, `loop/resolve.py::_fold`). The band names a FACTOR (`Fixtures.forgive_factor_by_band`): each of his rows against `subject` is kept
    at that factor of its weight (0 removes it, 0.5 halves it), and the FORGIVENESS MARK `(subject, 0.0, 0.0, when, factor, lap)` is appended (`(when, lap)`: the landing order of his newest deed of `subject`), which
    `queries/person_q.py::forgiven_since` reads so the deeds of `subject` he held before it count at the factor (`deeds_judged`, `holds_dispute`,
    `world_q.reception`). Something to forgive is now a row against him OR a wrong (`holds_dispute`, at the World's fixtures, as
    `rosters.yaml: own_stance_declines` reads it), and a band the table names no factor for declines. An act with no band (the arm `off`, a fold
    by hand) forgives whole, at 0 and leaves the mark all the same [ASSUMPTION: whole is the effect before B28.05; revert: decline it]. Every write is his own field."""
    p = w.persons.get(a.actor)
    who = _operand(a, "subject")
    if p is None or who is None:
        return NO_CHANGE
    fx = w.fixtures
    against = held_against(p, who)
    if not holds_against(w, p, who):
        return NO_CHANGE
    factor = 0.0 if res is None else fx.get("forgive_factor_by_band").get(res.degree)
    if factor is None:
        return NO_CHANGE
    kept = [row if row not in against else (row[0], row[1], float(row[2]) * factor, *row[3:])
            for row in p.stance if factor or row not in against]       # in place, so the rows keep their order
    kept.append(forgiveness_mark(p, who, factor, w.tick))      # its reach is the landing order of what he holds now (`person_q.forgiveness_mark`)

    def perform() -> None:
        p.stance = kept
    return Change((Subject.entity("persons", a.actor, fields=("stance",)),), perform)
