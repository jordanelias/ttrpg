"""`seam/contest.py` -- `04_CODE_ARCHITECTURE.md` §A.2's `seam/contest` row: *"Dispatches;
enforces `max_depth`; returns Events + degree, or a typed refusal."*

`contest()` itself, the manifest-shaped provider lookup `contest_subsystem()`, the typed
`ContestError` and `ContestRefused`, and `Resolution` -- what the seam returned as the fold sees it.

The degree side lives in `seam/ladder.py` and this module calls into it; the dependency is
one-directional by construction, because §A.2 gives the ladder its own row (*"nothing.
`degree(margin, veto?) -> Degree`"*) and a seam that graded its own result would be the second
resolver `S27.2` names as its highest-value refusal. `seam/` is a directory on §A.2's nine-module
list (`04:135`, ED-IN-0206).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Optional
from ..data.verbs import DELIVERY_SOURCED, VERB_TABLE, VOCATION_SOURCED
from ..gaps import Forbidden, Unspecified
from ..manifest import resolve as manifest_resolve
from ..manifest.registry import OPPOSED_BY_KEEPER
from ..queries.world_q import hearing_terms, proceeding_row
from ..state.world import World
from ..trace_log import TRACE


class ContestError:
    """S39.3/S53 -- GDScript HAS NO EXCEPTIONS and exceeding recursion depth is a CRASH, so the
    cap must produce a TYPED ERROR RESULT, CHECKED BY THE CALLER. A bare `[]` is
    indistinguishable from a lawful no-event contest; this type is distinguishable."""

    def __init__(self, reason: str, depth: int, max_depth: int):
        self.reason, self.depth, self.max_depth = reason, depth, max_depth

    def __repr__(self) -> str:
        return f"ContestError({self.reason!r}, depth={self.depth}, max_depth={self.max_depth})"


# The provider statuses that are a GAME refusal -- the act is refused and the season spent, never
# aborted: `PARTY-GAP` (every wrapper's word for a missing party), `REFUSED` (`sigma.py`'s S27.4,
# `Ob > 2 x Pool`) and `SCALE-GAP` (B17.04: `mass_battle`'s refusal of a unit past the module's ceiling, a shape the
# cell engine cannot hold). Any other non-`RESOLVED` status (`ENGINE-UNAVAILABLE`, an unknown one) is a
# software defect and still raises.
REFUSAL_STATUSES = frozenset({"PARTY-GAP", "REFUSED", "SCALE-GAP"})


class ContestRefused:
    """`04 §A.2`'s *"or a typed refusal"*: a provider declined to resolve the contest for a reason
    the game refuses on (`REFUSAL_STATUSES`). Returned, never raised, as `ContestError` is, so the
    caller branches on the TYPE (`loop/resolve.py::_contest` folds it as the verb's refusal) rather
    than matching a status string carried on an exception."""

    def __init__(self, status: str, why: Any):
        self.status, self.why = status, why

    def __repr__(self) -> str:
        return f"ContestRefused({self.status!r}, {self.why!r})"




# ===========================================================================
# S39 -- THE SEAM
# ===========================================================================

def contest_subsystem(prize: Any) -> Optional[dict]:
    """Which subsystem owns a contest for this prize.

    ⚠ **THE CROSSING IS `manifest/`'s (ED-IN-0206) AND THIS IS THE SEAM ASKING IT.** `04 §C.5`'s
    pseudocode spells the call the seam makes as
    `provider = manifest.resolve("contest", prizes[prize])`, and §A.2:136 gives role->provider rows
    their own module. `None` for a prize no roster row claims -- a real answer, not a failure, leaving
    the generic refusal below intact -- and a raise for a row naming a module no contract declares.

    The wrapper is kept rather than inlined at the call sites because the seam's own vocabulary is
    *"which subsystem owns a contest for this prize"*, and `resolve`'s is *"role, key"*."""
    return manifest_resolve("contest", prize)


@dataclass
class Resolution:
    """WHAT THE SEAM RETURNED, AS THE FOLD SEES IT. `None` for an uncontested verb, and that is
    the whole of the uncontested path's change: `writes_at(None)`/`emits_at(None)` on a verb with
    no degree map return the flat tuples.

    Two fields and no third. `degree` is the token `verb_table.yaml` keys on; `result` is the
    subsystem's own return, kept whole so an effect can read a quantity the SCENE computed rather
    than one this file made up."""
    degree: str
    result: dict


def _returned(out: dict, what: str, called: str):
    """WHAT A PROVIDER RETURNED, AS THE SEAM HANDS IT BACK -- the one reading of a provider's status,
    shared by `contest()` and `grade()` (v9 FI-01) so the two cannot disagree on what is a refusal.
    `what` names the call in a raise, `called` in the trace.
    `RESOLVED` returns the result whole; a `REFUSAL_STATUSES` member is a `ContestRefused`; anything
    else is a gap in the call, raised and named, never a missing design."""
    if out.get("status") == "RESOLVED":
        TRACE.decision(f"{called} dispatched", "S39",
                       chose=f"called {out['module']} (resolver {out['resolver']})",
                       alternatives=["invent a degree ladder in the seam (S27.2: the "
                                     "second resolver)"])
        return out
    if out.get("status") in REFUSAL_STATUSES:
        return ContestRefused(out["status"], out.get("why"))
    # A gap in the CALL is named as a gap in the call, never as a missing design.
    raise Unspecified(
        f"{what} routes to `{out['module']}` and the call did not "
        f"complete: {out.get('why')}", "S39",
        needs=out.get("status"),
        law="the seam DISPATCHES (Jordan 2026-09-02). A party the seam cannot derive is "
            "a gap in the derivation, not a hole in the subsystem, and `combat_bridge` "
            "sets the rule: return the gap, never fabricate a side")


def grade(w: World, claimants: list[str], causes: list[str], route: dict, *,
          verb: str, subject: Optional[str] = None, rng: Optional[Any] = None, effort: int = 0, act: Optional[Any] = None):
    """v9 FI-01 (`ED-FI-0009`, J-22 option (A)): AN INQUIRY'S ROLL, ROUTED WITHOUT A PRIZE.

    `route` is the verb's `graded_tasks` row (`rosters.yaml`): the provider registered under
    `@provider("contest", …)` and the module entry it calls. Not `contest()`: an inquiry is not a
    contest (`rosters.yaml`'s ruling -- a prize here is scripting drift), so no prize is resolved, no
    depth is spent and no sides are derived; the actor is the one claimant and the inquiry's object
    the subject. What it shares with `contest()` is everything that makes the roll one owner's: the
    provider (`seam/wrappers/sigma.py::resolve`, the host input builder and adapter), the module entry
    (`modules/social_contest/roll.py`, reached by its composition row) and the status reading
    (`_returned`). The degree is `seam/ladder.py::degree_of`'s, read by the caller as for a contest.
    `manifest/registry.py::check_graded_tasks` refuses construction unless the route's pair is one
    a prize row already binds, so a route cannot name a roll no contest makes."""
    from ..manifest import call as _provider_for
    _run = _provider_for("contest", route.get("provider"))
    if _run is None:
        raise Unspecified(
            f"the inquiry {verb!r} routes to provider {route.get('provider')!r}, which nobody "
            f"registered", "S43",
            needs="the `graded_tasks` row's `provider:` naming a registered provider",
            law="S43 -- a missing provider is a STARTUP FAILURE WITH A NAME IN IT; "
                "`check_graded_tasks` refuses it at driver construction")
    out = _run(w, claimants, causes, None, verb=verb, subject=subject, rng=rng,
               module_entry=route.get("module_entry"), effort=effort, via=getattr(act, "via", None), act=act)      # the seat acted through: the odds shown read it
    return _returned(out, f"the inquiry {verb!r}", f"inquiry {verb!r}")


def sit(w: World, act: Any, route: dict, *, rng: Any, topic: Optional[str], effort: int = 0,
        parties: Optional[tuple] = None, proceeds: Optional[tuple] = None, house: Optional[tuple] = None) -> Optional[dict]:
    """B28.13 (`IS-B2-SC-05` steps 2, 3): THE SITTING A DRAWN TASK OPENS AFTER ITS DRAW -- the provider's result for the proceeding the act's `proceeds:` cell names
    (`world_q.proceeding_row`), or `None` where the provider refused the room (`refused[<key>]`: a party gone, a row unlawful under the constitution in force): the act
    then stands on its draw alone (also for a `PARTY-GAP`). The two sides are the maker (the bearer) and the person on the row's counterparty operand (`VerbRow.opponent_operand`); the matter
    is `topic`. `route` is the act's `graded_tasks` row, whose `provider:` runs the sitting by the same keyword `contest()` hands it (`proceeds=`), so the sitting is
    built, called and read by the one owner (`sigma._resolve_proceeding`) and no verb is named here. The caller decides WHETHER to sit (`loop/resolve.py::_sat`);
    `rng` is the act's own `sitting:<act id>` stream, so the draw it follows does not move.
    v19 DEBATE: a sitting no `proceeds:` cell and no counterparty operand names (a question argued before it is counted) is given its own `parties`, `proceeds` and `house`
    (`sigma.proceeding_input`) by its caller."""
    from ..manifest import call as _provider_for
    _run = _provider_for("contest", route.get("provider"))
    if _run is None:
        raise Unspecified(f"the sitting of {act.verb!r} routes to provider {route.get('provider')!r}, which nobody registered", "S43",
                          needs="the `graded_tasks` row's `provider:` naming a registered provider", law="S43 -- a missing provider is a startup failure with a name in it")
    row = VERB_TABLE[act.verb]
    payload = act.payload if isinstance(act.payload, dict) else {}
    first_heard, cited, over = hearing_terms(w, act)
    out = _run(w, list(parties or (act.actor, payload.get(row.opponent_operand()))), [act.id], None, verb=act.verb, subject=payload.get("subject"), rng=rng,
               effort=effort, proceeds=proceeds or proceeding_row(w, act), topic=topic, first_heard=first_heard, cited=cited, answered_over=over, act=act, house=house)
    return out if out.get("status") in ("RESOLVED", "IMPASSE") else None      # a sitting held (an accept, a withdrawal, or nobody accepted); any other status held none


def find_trail(w: World, a: Any, e: Any) -> tuple:
    """v9 FI-02 + FI-03 (`SM-3`, `ED-FI-0002`): WHAT AN EVENT AN ACT PRODUCED UNCOVERS, through the
    `inquiry` role -- `((trail event id, terms shown), ...)`, or `()`.

    `grade()`'s sibling, one role over: the role's row is keyed by the Event's KIND
    (`rosters.yaml: inquiry_modules`), so `manifest.resolve("inquiry", e.kind)` is the whole dispatch --
    `None` for every kind no row claims (a real answer: nothing is found), and the row's provider
    otherwise (`seam/wrappers/fieldwork.py::find`, `manifest.call`, never a path literal: ED-SC-0033
    clause (1), S43). NOTHING HERE BRANCHES ON A KIND, A BAND OR A VERB: a failing inquiry emits a kind no
    row claims, and an ungraded finding carries no degree, for which `finding_terms` keys nothing -- the
    data decides at both points. Called by `loop/resolve.py`'s per-act bookkeeping for every Event an act
    produced; `manifest/registry.py::check_inquiry_modules` refuses construction unless every row's
    provider is registered and its entry agrees with its composition row."""
    row = manifest_resolve("inquiry", e.kind)
    if row is None:
        return ()
    from ..manifest import call as _provider_for
    _run = _provider_for("inquiry", row.get("provider"))
    if _run is None:
        raise Unspecified(
            f"the finding {e.kind!r} routes to provider {row.get('provider')!r}, which nobody registered",
            "S43", needs="the `inquiry_modules` row's `provider:` naming a registered provider",
            law="S43 -- a missing provider is a STARTUP FAILURE WITH A NAME IN IT; "
                "`check_inquiry_modules` refuses it at driver construction")
    out = _run(w, a, e, module_entry=row.get("module_entry"))
    if isinstance(out, dict):
        # The provider's typed refusal (`ENGINE-UNAVAILABLE`): a gap in the call, raised and named by
        # the one reading of a provider's status. No finding status is a game refusal, so a status
        # `_returned` would hand back is refused below rather than read as nothing found.
        _returned(out, f"the finding {e.kind!r}", f"finding {e.kind!r}")
        raise Unspecified(f"the finding {e.kind!r}'s provider returned status {out.get('status')!r}",
                          "S39", needs="`Findings`, or the typed `ENGINE-UNAVAILABLE` refusal",
                          law="a finding is found or not; it is never refused as a contest is")
    return tuple(out.found)


def nested_entry(role: str, depth: int, fx: Any) -> Callable:
    """A-4 / A-72: ONE FUNCTION HANDS A MODULE A NESTED ENTRY, under the one depth cap.

    Resolves the composition role (`engine.substrate.composition.require`) and returns a callable
    `(typed input, rng) -> typed outcome`. When `depth >= fx.get("contest_max_depth")` -- the same test `contest()` makes -- the callable
    returns the typed refusal `ContestError("max_depth reached", depth, fx.get("contest_max_depth"))` and resolves nothing, draws nothing: a
    typed result the caller checks with `isinstance`, never a raise (GDScript has no exceptions, S39.3). `depth` and the cap are explicit
    at every call, no default (D-19). A provider's contest is depth 0, one duel round nested in a field is depth 1, depth 2 is refused,
    so `contest_max_depth` 2 is A-4's "cap 1". This holds nothing and decides nothing (04 §44.3)."""
    cap = fx.get("contest_max_depth")
    if depth >= cap:
        TRACE.decision("nested entry depth cap reached", "S39.3",
                       chose="typed error result returned to the caller",
                       alternatives=["run the nested round (A-72: a duel round calls nothing)"])
        return lambda *_args, **_kw: ContestError("max_depth reached", depth, cap)
    from engine.substrate import composition
    return composition.require(role)


def contest(w: World, rung: Optional[str], prize: Any, claimants: list[str],
            depth: int, max_depth: int, causes: list[str],
            *, verb: str = "", subject: Optional[str] = None,
            rng: Optional[Any] = None, effort: int = 0, host: Optional[Any] = None, via: Optional[str] = None,
            act: Optional[Any] = None, topic: Optional[str] = None, arranger: Optional[str] = None, rig: float = 0.0, seat: Optional[str] = None):
    """S39. EVERY ARGUMENT IS LOAD-BEARING.

    `seat` (B21.61) is the seat the act names, where its prize says an act names one (`loop/sides.py::seat_named_by`), passed to the
    provider as `via` is: the social roll's `cross_chain` term compares its faction with the exercised seat's; the other providers accept
    and ignore it.
    `arranger` and `rig` (B24p.24) are the arrangement the docket gave the sitting (V2 p2 §H), passed to the provider with `proceeds=` and read on that path alone.
    `act` and `topic` (B24p.19) are the act the verb row's `proceeds:` cell is read for, and the matter it is about. WHERE THE ACT'S VERB ROW CARRIES
    `proceeds:`, the seam resolves `world_q.proceeding_row(w, act)` and hands the provider `proceeds=` and `topic=`, and the provider runs the
    proceeding entry whatever the prize row's `module_entry`: no verb is named, the branch is the row's cell. Every other act is called as before
    and the provider never sees either keyword. `first_heard` (B24.26) rides with them: `world_q.hearing_terms(w, act)`, whether the act answers an item the room heard first, and `cited` (B24.35), `world_q.hearing_terms(w, act)`, the proof kinds it cites, and `answered_over` (B24.43), `world_q.hearing_terms(w, act)`, the weight the item it answers holds over its answer. A row with no proceeding to open (a matter on no docket under a row) is a game refusal, typed.

    `via` (B05.20) is the seat the act is exercised through (`Act.via`), passed to the provider as `effort` is: the social roll's
    `office` source reads that seat's `modifier` (`rosters.yaml: advantage_sources`); the other providers accept and ignore it.

    `host` (v10 REM-31, IN-46) is the PLAYABLE host (`queries/inputs.py::PlayHost`), passed by ENCOUNTER alone
    (`loop/encounter.py`, `loop/resolve.py::_contest`) and handed to the provider with `effort`; the
    personal-combat provider reads it (its party test), the others accept and ignore it, as `rung`.

    `effort` (CP-T01-05) is the act's own, read off its payload by the caller (`state/carriers.py::
    effort_of`) and passed to the provider with `verb` and `subject`; the social roll turns it into named
    levels (`rosters.yaml: advantage_sources`), the other providers accept and ignore it, as `rung`.

    Every argument attaches at EXACTLY ONE PLACE -- RESOLVE.

    ⚠ `verb`, `subject` AND `rng` ARE KEYWORD-ONLY AND DEFAULT. `verb` and `subject`
    are what a provider needs to derive a pool and an obstacle from the act rather than from the
    prize; `rng` is the generator `04 §C.12`'s rejection 4 requires the DRIVER to construct — *"its
    generator must be constructed by the driver from the run seed and passed down exactly as
    `World` is"*. A caller that does not contest passes nothing.

    S39.4's ladder reads off the MARGIN and no in-chain document supplies a margin
    model, so a contest that no provider claims REFUSES (S42.2.1) rather than inventing a band
    (S27.2's second resolver)."""
    if not claimants:
        raise Forbidden("contest with no claimants", "S39.1",
                        law="S39.1 -- claimant[] is PERSONS, ALWAYS. Not factions, not units, not sides")
    if prize is None:
        raise Forbidden("contest with no prize", "S39.1",
                        law="S39.1 -- A CONTEST WITH NO PRIZE IS A FIGHT SCENE, AND THIS ENGINE HAS NO USE FOR ONE")
    if not causes:
        raise Forbidden("contest called with causes=[]", "S39.2",
                        law="S39.2 line 2 -- Events, into the same log, WITH causes[] NAMING THE ACTS")
    # ⚠ A CONTEST IS A DISPATCH TO A SUBSYSTEM, NOT A GENERIC ROLL. Jordan, 2026-09-02: *"a
    # contest seems like it can be a call for a different subsystem like personal combat, mass
    # battle or social contest."* `references/module_contracts.yaml` gives
    # each a doc, a sim module and a declared resolver (`d_sigma` for
    # all three). The seam invents no degree ladder; it CALLS the engine that owns the prize.
    # `contest` dispatches a prize to the subsystem `contest_subsystem(prize)` names; the provider is
    # resolved from that manifest row below (`manifest.call`), never by a literal here.
    if depth >= max_depth:
        TRACE.decision("contest depth cap reached", "S39.3",
                       chose="typed error result returned to the caller",
                       alternatives=["recurse (a CRASH in GDScript, not a catchable error)"])
        return ContestError("max_depth reached", depth, max_depth)
    # ⚠ THE DISPATCH RUNS **AFTER** THE DEPTH CHECK: raising first would make
    # `ContestError("max_depth reached")` UNREACHABLE for every prize the roster claims, and
    # `H-87`'s registered cap a number no branch could read.
    _sub = contest_subsystem(prize)
    if _sub is not None:
        # ⚠ THE SEAM CALLS. Jordan, 2026-09-02: *"kill / wound points towards a seam that
        # should be calling in the personal combat system."* The wrappers are the IN-side, built on
        # `engine/cross_scale/combat_bridge.py`'s precedent rather than a new pattern.
        #
        # ⚠⚠ **ED-SC-0033 RULES**: *"(1) the seam dispatches by manifest ROW rather than the
        # hardcoded personal_combat literal"*. A literal here is a SECOND REGISTRY, and it disagrees
        # with the first the day a row moves — the failure `04:1031`'s *"a misspelled manifest row
        # fails at boot naming the row"* exists to make impossible. `manifest.call` returns the
        # provider a module registered with `@provider(role, module)`, or `None`.
        # ⚠ **`None` IS A REAL ANSWER**: the seam names the subsystem and its
        # resolver rather than reporting one undifferentiated hole.
        from ..manifest import call as _provider_for
        # ⚠ THE `provider:` FIELD, NOT THE `module:`. A prize names WHOSE contest it is and,
        # separately, WHAT RUNS IT; reading `provider:` makes repointing a prize a ROW change.
        _run = _provider_for("contest", _sub.get("provider"))
        if _run is not None:
            # `rung` is threaded to the provider for
            # the same reason `verb`/`subject`/`rng` are: the seam's call is uniform, and which
            # keyword a provider actually reads is the provider's business (`ED-IN-0279` clause (a)).
            # `mass_battle` reads it to scope a derived defending side to presence at a place;
            # `social_contest` reads it as the room whose bench hears the speaker, for a prize
            # row saying `heard_by: bench`; every other provider accepts and ignores it (`combat.py`'s own
            # note on `rng` is the precedent).
            proceeds = {}
            if act is not None and getattr(VERB_TABLE.get(act.verb), "proceeds", ()):
                try:
                    row = proceeding_row(w, act)
                    first_heard, cited, over = hearing_terms(w, act)
                    proceeds = dict(proceeds=row, topic=topic, arranger=arranger, rig=rig, first_heard=first_heard, cited=cited, answered_over=over, act=act)
                except Unspecified as no_row:
                    if no_row.where != "world_q.proceeding_row":
                        raise
                    return ContestRefused("REFUSED", no_row.what)
            if act is not None and (act.verb in VOCATION_SOURCED or act.verb in DELIVERY_SOURCED or _sub.get("opposed_by") == OPPOSED_BY_KEEPER):  # REFUSE/4: a bargain's roll reads the price off the act.         # B22.13 (the roll reads the skill the act carries, `sigma.py::_skill_carried`) and a tender's roll (reads the record it tenders, `sigma._unwelcome_of`): the act rides to the provider that reads it
                proceeds = dict(proceeds, act=act)
            out = _run(w, claimants, causes, prize, verb=verb, subject=subject, rng=rng, rung=rung,
                       effort=effort, host=host, via=via, seat=seat, **proceeds)
            return _returned(out, f"a contest for {prize!r}", f"contest for {prize!r}")
        raise Unspecified(
            f"a contest for {prize!r} belongs to the `{_sub['module']}` subsystem "
            f"(resolver: {_sub['resolver']}), and nothing connects the seam to it", "S39",
            needs=f"the seam to call {_sub['module']} ({_sub['doc']})",
            law="Jordan 2026-09-02 -- a contest is a call for a different subsystem. The three "
                "are declared in references/module_contracts.yaml WITH resolvers, so the seam's "
                "job is to DISPATCH; inventing a degree ladder here would be a second resolver, "
                "which S27.2 names as its highest-value refusal. As of ED-IN-0279 (M3) every "
                "prize row has a registered provider; this branch fires only for a row naming a "
                "module that HAS no provider row, which none does today -- kept live rather than "
                "deleted, since a new prize could still land in that state")
    raise Unspecified(
        "the degree ladder's margin model",
        "S39.4",
        needs="a margin -- pool, obstacle, and the four band edges read off it",
        law="S39.4 -- ONE degree ladder for every scale, FOUR BANDS READ OFF THE MARGIN, never off the obstacle's size. No in-chain document supplies the margin model, and S27.2 refuses a second resolver, an auto-resolve formula and a fast path -- so a band computed here without a margin IS the second resolver",
    )
