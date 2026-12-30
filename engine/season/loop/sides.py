"""`loop/sides.py` -- WHO CONTESTS, WHEN THE PRIZE BELONGS TO `mass_battle` RATHER THAN A
PERSON-TO-PERSON SUBSYSTEM (M4, `ED-IN-0279` clause (a)).

`_target = payload[row.opponent_operand()]` (`data/verbs.py::VerbRow`) names a PERSON for `kill / wound`'s victim
(`subject`) and `tell`'s addressee (`to`, its counterparty), and the fold's own `_parties =
[a.actor, _target]` was never wrong for that shape.
`march`'s subject names the settlement being marched on, and putting a Rung id into a
PERSONS-ALWAYS claimant list (`seam/contest.py`'s S39.1) would be exactly the violation that
invariant exists to catch.

⚠ **DISPATCHING ON THE SHAPE OF `target` (person vs. rung) IS UNSAFE.** `ARC-40`'s `tell` binds a
Candidate subject to `r_realm`, the campaign root RUNG -- news can be ABOUT a place -- and a
shape-based dispatch routes it into the army-muster branch, which finds no seat (`tell`'s
eligibility is `own`, never `remit:`) and returns `claimants=[]`, tripping `seam/contest.py`'s own
`Forbidden("contest with no claimants")`. A person-shaped subject and a rung-shaped subject are NOT
one-to-one with which sides a contest needs; `tell` proves it.

THE ACTUAL DISCRIMINANT IS THE PRIZE'S OWN SUBSYSTEM, read the same way `contest_subsystem`
already reads it (`ED-SC-0033` clause (1): *"the seam dispatches by manifest ROW rather than the
hardcoded personal_combat literal"*) -- never the verb's name, and never the accident of what a
candidate's subject happens to resolve to. A prize routed to `mass_battle` needs an ARMY on each
side; every other prize needs the two-person shape every contested verb has used since `kill /
wound`. `sides_of` takes the PRIZE, not the target's type, as what it branches on."""

from __future__ import annotations

from typing import Optional

from .. import manifest
from ..data.verbs import VERB_TABLE, VerbRow
from ..manifest.registry import OPPOSED_BY_HOLDER, OPPOSED_BY_KEEPER
from ..queries.world_q import (
    ancestry, at_drill, field_defender, governing_hold, hold_force, is_field_kind, march_origin, marching, marching_host, may_march, held_in_place, place_of,
)
from .predicates import office_named_by
from ..state.carriers import Act, Event
from ..state.gate import seat_faction
from ..state.world import World
from ..trace_log import TRACE


def _contests_of(a: Act, row: "VerbRow | None") -> list:
    """Which prize (if any) `a` contests: `a.contests` if the act itself names one, else the
    verb row's own `contests:` cell: one owner (§8) for `resolve()`'s own loop and
    `loop/encounter.py::encounter`. No `self`: a pure
    function of the act and its row, not of driver state. It lives here, not in `loop/resolve.py`:
    `seam/wrappers/sigma.py::odds_of` derives the fold's own contest arguments through it, and a
    function-local import of `loop.resolve` from `seam/` closes an import cycle the census counts
    (`tests/valoria/test_import_cycle_game_state_npe.py`); this module imports nothing that imports
    `seam`."""
    return list(a.contests or ()) or ([row.contests] if row and row.contests else [])


def seat_named_by(w: World, a: Act, prize: str) -> Optional[str]:
    """THE SEAT AN ACT NAMES, where its prize is one that says so (B21.61; B21.14's reading, shared): the prize row's `opposed_by: holder`
    (`a seat`'s) marks a prize whose act names a seat (`office_named_by`: `office`, else `subject`; the reader `_req_*` and `_eff_*` share),
    and the answer is that seat's id where the world holds it, else `None` -- an act naming no seat (`establish`'s holding), or a prize
    whose row says nothing of one. Read off the prize row, never the verb. ONE OWNER of the reading, for `sides_of` (the live holder who
    stands opposite) and the roll's `cross_chain` term (`seam/wrappers/sigma.py`, through `loop/resolve.py` and `odds_of`)."""
    row = manifest.resolve("contest", prize)
    seat = office_named_by(a) if row is not None and row.get("opposed_by") == OPPOSED_BY_HOLDER else None
    return seat if isinstance(seat, str) and seat in w.offices else None


def keeper_opposed(prize: str) -> bool:
    """REFUSE/4: DOES THE PRIZE'S ROW SAY THE KEEPER OF A PLACE STANDS OPPOSITE (`opposed_by: keeper`)? Read off the prize row, never the verb."""
    row = manifest.resolve("contest", prize)
    return row is not None and row.get("opposed_by") == OPPOSED_BY_KEEPER


def strikes_a_bargain(verb: str) -> bool:
    """IS AN ACT OF `verb` A BARGAIN WITH THE KEEPER OF A STORE (REFUSE/4)? Read off its prize's row (`keeper_opposed`), never a verb's name."""
    row = VERB_TABLE.get(verb)
    return row is not None and bool(row.contests) and keeper_opposed(row.contests)


def keeper_of(w: World, place: Optional[str], e: Optional[Event] = None) -> Optional[str]:
    """REFUSE/4: THE PERSON WHO HOLDS `place` -- the subject of the hold that governs it (`governing_hold`, its own or the nearest above) -- or `None` where nobody does or it is no rung.
    A person's own rung is his (`Person` and its rung share an id): he answers for it, not the lord of the ground he stands on. ONE OWNER, for `sides_of` (who stands opposite) and `bargained_with` (who hears of it).
    `e`: as the hold stood when that Event's day ended (`World.keys_on`, v17 M.C): a place taken on a later day does not make its new lord the man who answered, nor does its razing unmake him; one taken
    later the same day does (a stated limit, `keep_holders`')."""
    if place in w.persons:
        return place
    then = w.keys_on(e) if e is not None and place is not None else None
    if then is None and place not in w.rungs:
        return None
    if then is not None:
        who = next((then.holder[r] for r in ancestry(w, place) if r in then.holder), None)
    else:
        held = governing_hold(w, place)
        who = held.subject if held is not None else None
    return who if who in w.persons else None


def bargained_with(w: World, a: Optional[Act], e: Optional[Event] = None) -> Optional[str]:
    """REFUSE/4: THE KEEPER `a` BARGAINS WITH (`keeper_of` the place its row's opponent operand names), or `None` for no act and for any act that is no bargain. WITNESS asks it (he hears
    the answer he gave, `e` its Event), the post (what was written to the place goes to him) and `notice.notice` (he is a party to it, never a bystander)."""
    return keeper_of(w, (a.payload or {}).get(VERB_TABLE[a.verb].opponent_operand()), e) if a is not None and strikes_a_bargain(a.verb) else None


def sides_of(w: World, a: Act, target: Optional[str],
             prize: str) -> tuple[list[str], Optional[str], Optional[str]]:
    """`(claimants, subject, rung)` for `contest()`, given `target` -- the act's
    `payload[row.opponent_operand()]`, its opponent -- and the PRIZE its verb row contests.

    TWO SHAPES, dispatched on `manifest.resolve("contest", prize)["module"]` (and, within the first, two prize rows that say who stands opposite: `opposed_by: holder`, a seat's
    holder; `opposed_by: keeper`, the man who holds the place `target` names, and no claimants where there is nobody to answer, REFUSE/4):

    - NOT `mass_battle` (`the body`, `a standing`, `a proposition`, `a matter`): the pre-M4 fold's
      `claimants = [a.actor, target]` (or `[a.actor]` alone when `target` is absent or IS the
      actor) and `subject = target`; `rung` = the ACTOR'S PLACE, `world_q.place_of(w, a.actor)`
      (v9 SC-01 step 13, C-8; it was the placeholder `"R"`), `None` for a placeless actor.

    - `mass_battle` (`a field`, `march`'s prize): `claimants` is the MUSTERED ARMY at the actor's
      own nearest settlement, under the FACTION OF THE OFFICE THE ACT WAS EXERCISED THROUGH --
      `a.via`, `seat_of`'s own field (`decision/options.py`), read here rather than
      re-derived (at a settlement the army is the seat's PEOPLE, `world_q.seat_people_at`: that faction's members and the
      seat's sworn men present, B21.79), because the chooser already computed which seat granted the act and the fold
      trusts the same value everywhere else it appears (`_eligible`'s `remit:` branch,
      `loop/resolve.py`). `subject` is the DEFENDING faction -- `world_q.field_defender(w, a.via, target)`, the one owner
      (B22.29): the holder of the nearest HELD rung when it is another faction's (`holder_faction_of`), else a faction at war with
      the marcher mustered there.
      ⚠ SINCE v9 IN-13 (#453 §9.6): `subject` is `None` when no one defends -- no opposing side, which the provider answers `Unopposed` and
      the effect answers with the army's arrival -- and a target outside `MARCH_TARGET_KINDS` (`world_q.is_field_kind`)
      musters `claimants = []` (H-149's refusal, moved off `subject`).
      `rung` is `target` itself: the place a field battle scopes its defence to
      (`world_q.mustered`, called by the provider). `target` is TRUSTED to be a Rung here --
      `march`'s own `requires: existence of: subject kind: Rung` is what makes that true, not
      this function re-checking it.

      ⚠ `Office.faction` IS A DISPLAY VALUE (`'Valorsmark'`), NOT A PROPOSITION ID (`'fac_valorsmark'`) --
      `Proposition.value`, not `.id`. `mustered`/`members` key on the id, via `commit`'s own
      `t.object`. `faction_prop_id`, `data/rosters.py`'s *"ONE OWNER OF THE FACTION-ID
      RELATION"*, converts one to the other -- its own docstring names the exact failure of
      skipping this step: *"a silently empty query"*.

    ⚠ AN ACTOR WITH NO SEAT, NO HOME, OR NO SETTLEMENT ABOVE THEM MUSTERS AN EMPTY ARMY, NOT A
    RAISE. `contest()`'s own PARTY-GAP discipline is the caller's to apply -- `claimants=[]`
    reaches `combat.py`/`sigma.py`/`mass_battle.py` exactly as an empty list from any other route
    would, and each already refuses it by name. Manufacturing a refusal here would be a second
    copy of a rule `seam/wrappers/*` already owns (§8)."""
    prize_row = manifest.resolve("contest", prize)
    if prize_row is not None and prize_row.get("module") == "mass_battle":
        # H-149 (`march_target_kinds`) IS ENFORCED HERE, NOT LEFT DECLARED-AND-UNREAD, through `world_q.is_field_kind`, the one reading of the roster (B22.29). A target outside it
        # (`requires_typed` only answers *does a Rung of this id exist*) REFUSES ON AN EMPTY ARMY, NOT `subject = None`: `_contest`'s empty-`_parties` PARTY-GAP refusal
        # (`loop/resolve.py`, before the provider) answers it as `march.refused`, and `subject = None` comes to mean ONE thing only: no opposing holder.
        if not is_field_kind(w, target):
            # REM-14: the refusal's clause, in the trace. `march.refused` is emitted LATER, by the
            # fold's empty-`_parties` check, which cannot say why the army is empty; this branch can.
            TRACE.decision(f"a march at a target that is not a rung of a marchable kind -> "
                           f"{a.actor} on {target!r}", "E2/S27.1", chose="refuse",
                           alternatives=["muster the army anyway (H-149's target kinds bound "
                                         "nothing)"])
            return ([], None, target or "R")
        faction = seat_faction(w, a.via)
        if at_drill(w, faction):      # `ED-IN-0627`: men at drill do not march this season; the row's empty-army refusal answers it
            return ([], None, target)
        # v17 M.D7: AN ARMY THAT HAS COME UP IS WHO SET OUT WITH IT, and nobody who came to its old station since.
        host = [p.id for p in w.persons.values() if (on := marching(p)) is not None and on.id == a.id]
        if host:
            # WAR/4 asked again the day the army comes up: its commander may have died on the road, and names alone take nothing
            up = sorted(p for p in host if not held_in_place(w, p))
            return (up if may_march(w, faction, up) else [], field_defender(w, a.via, target), target)
        # ED-IN-0306 phase 5: the origin is the nearest place a march can reach in the actor's home chain -- a
        # settlement for anyone housed in one, the territory itself for an army that has arrived at it and so lives
        # there (`world_q.march_origin`, the one owner since CP-T04-02). A
        # settlement is mustered by subtree (its people stand in buildings beneath it), a territory by who is
        # standing AT it, so a parked army can march on and a territory does not muster its whole realm.
        # B21.79 (CP-T09-07 (b)): THE SEAT'S PEOPLE AT A SETTLEMENT are its faction's members AND the seat's sworn men present
        # (`world_q.seat_people_at`), retainers fighting beside the faction. A TERRITORY ORIGIN IS NOT WIDENED: it keeps
        # `standing_at`'s faction-only reading, so an army that has arrived at one carries its members on and leaves its
        # sworn men behind -- named, not settled (the item's WHERE is the settlement union).
        claimants = marching_host(w, a.actor, a.via)
        # v9 SC-03a (#453 §10.4 step 3, K-53): A PRISONER IS NOT IN THE ARMY: every claimant holding a live `detain` is excluded (`world_q.restrained`, the custody's one read), order
        # kept, as the readings above and the defenders' `mustered` (B22.35) leave him out.
        claimants = [p for p in claimants if not held_in_place(w, p)]
        # WAR/4: A MARCH NEEDS MEN. A host of people of name alone is nobody: the row's empty-army refusal answers it
        if not may_march(w, faction, claimants):
            claimants = []
        # THE STAKE IS DERIVED AT THE DESTINATION, NEVER DECLARED (#453 §9.6 code edit (i), H-151's
        # reverted fix restored): `holder == mine` -- a relocation (or, if an enemy march follows, a
        # defence) -- and `holder is None` -- arrival at unheld land, no title write (H-166) -- both
        # name NO opposing side, and the wrapper answers `subject = None` with its `Unopposed` shape.
        # Only another holder is a capture attempt: opposed if its people are mustered there,
        # unopposed if not (the wrapper's `mustered` read decides which; this function does not
        # call it a second time). So a same-faction target no longer musters the actor's own people
        # as "defenders" (H-151), and its EMPTY case stays `Unopposed` as it always resolved.
        # B22.29: `field_defender`, the one owner of who defends this ground, adds the relief (a faction at war with the marcher mustered on ground he holds or nobody does).
        return (claimants, field_defender(w, a.via, target), target)
    # EVERY OTHER PRIZE: the pre-M4 fold's claimants and subject. The RUNG is the place the act is
    # made -- the actor's (v9 SC-01 step 13, C-8: *a contested `speak` at a settlement dispatches at
    # the settlement*), read through `world_q.place_of`, the one owner of "where is this thing"; there
    # is no `Scene.place` field. It replaced the placeholder `"R"` (or a bare-string payload), which
    # named the realm root for every act. A placeless actor gives `None`: absence, never a guess
    # (`place_of`'s own floor). The `combat` provider accepts it and reads it not; the `social_contest`
    # provider reads it as the room whose bench hears the speaker, when the prize row says `heard_by:
    # bench` (v9 SC-02 `22a`): the SPEAKER'S place, where `determine`'s quorum reads the PARTY's
    # (`world_q`'s `bench.size` stem) -- a recorded difference (`hole_register.yaml` H-215), not a ruling.
    # B21.14 (BIND_C commit C3): A PRIZE WHOSE ROW SAYS WHO STANDS OPPOSITE (`opposed_by: holder`, `a seat`'s) -- where the act names a
    # seat (`office_named_by`: `office`, else `subject`; the reader `_req_*` and `_eff_*` share), the opponent is that seat's LIVE
    # HOLDER (`hold_force`), and nobody where it is vacant: `revoke` is opposed by the man it would unseat, a `confer` by the man it
    # would displace and by nobody on a vacancy, a claim (`succeed`, a vacant seat by `requires`) by nobody. Read off the prize row,
    # never the verb; an act naming no seat (`establish`'s holding) keeps its own opponent operand, as before. The act's operands are
    # untouched: the effect still reads the seat and the conferee off the payload. [ASSUMPTION; medium; Jordan to correct; revert:
    # drop the cell and this block -- `confer` is then opposed by its conferee, `revoke` by no person (a seat id is no claimant)]
    if keeper_opposed(prize):
        # v17 REFUSE/4: THE OTHER SIDE OF THE BARGAIN IS THE MAN WHO HOLDS THE PLACE `target` NAMES. A place nobody holds, or the actor's own, has nobody to bargain with: no claimants, which
        # `_contest` answers with the row's `counterparty` refusal. [ASSUMPTION; medium; Jordan to correct; revert: drop the cell and this branch]
        keeper = keeper_of(w, target)
        return ([] if keeper is None or keeper == a.actor else [a.actor, keeper]), keeper, place_of(w, a.actor)
    seat = seat_named_by(w, a, prize)
    if seat is not None:
        held = hold_force(w, seat)
        target = held.subject if held is not None else None
    return ([a.actor] + ([target] if target and target != a.actor else []), target,
            place_of(w, a.actor))
