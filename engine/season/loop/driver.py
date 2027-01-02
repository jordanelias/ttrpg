"""`season.loop.driver` -- `SeasonDriver` and `season()`.

`04_CODE_ARCHITECTURE.md` §A.2:134 -- *"loop/  driver + six steps. The driver is the ONLY constructor
of write tokens."* (AMENDED 2026-09-28, `ED-IN-0279` clause (a), to SEVEN.) This module is the DRIVER
half. The seven steps are `loop/{calendar,matter,deliberate,resolve,encounter,witness,census}.py`; each
is **bound onto the class at the foot of this file**, not delegated to -- `SeasonDriver.witness` IS
`witness.witness`, so `inspect.getsource` reaches the real body, which the tests that read a step's
source rely on.

The driver mints the write tokens (`mint_token`, one per barrier, handed to the step and never kept),
binds the seven steps onto `SeasonDriver` and owns `resolvable_verbs`.
"""
from __future__ import annotations

import gc
from contextlib import contextmanager
from copy import deepcopy
from typing import Any, Callable, Optional

from ..data import load_all
from ..data.matrix import WriteClass
from ..data.days import LATER, MET, NO, ROAD, YES, season_days, stretch_days
from ..data.rosters import APPROACH_KINDS, APPROACH_REFUSED, FOLD_INELIGIBLE, FOLD_REFUSED, is_warrant
from ..data.verbs import ASKED_KIND, KIND_VERB, TOPIC_OPERAND, VERB_TABLE, WRITE_OPTIONAL, counterparty_of, opportunity_key, refusal_key
from ..gaps import Forbidden, Unspecified
from ..state.attribution import a_stage_unmatured, causing_act
from ..state.carriers import DETAIN_KIND, Act, Asked, Event, Scene, put_off, subject_of
from ..state.containment import file_edges, home_map
from ..state.gate import WARRANT_ACT, Token, may_warrant, warrant_reaches
from ..state.world import World
from ..queries import cache, world_q
from ..queries.states_q import season_reading
from ..queries.person_q import ABOUT_KEYS, COMPLIANCE_GIVEN, addressees_of
from ..state.ids import H, draw_factory
from ..queries.world_q import held_in_place, questions_for, restrained
# `EFFECTS` and `REQUIRES_PREDICATES` are read below; importing these two modules is also what
# registers the `@effect_for` bodies and the `@requires_predicate` entries.
from ..loop.effects import EFFECTS
from ..loop import effects_combat
from ..queries.world_q import last_known, looked_in_vain
from ..loop.effects_migration import MOVED
from ..loop.predicates import REQUIRES_PREDICATES
from .. import seam  # noqa: F401  -- registers the providers: importing `seam.wrappers` is what does it
from ..seam.wrappers import sigma
from .. import decision
from ..decision.choose import answer_request, lets_in, refused_for_birth
from ..trace_log import TRACE


def mint_token(w: World, wclass: WriteClass) -> Token:
    """`G2` / `04:199` -- **THE ONE CONSTRUCTOR OF A WRITE TOKEN.** *"`Token := (write_class, tick)`
    -- constructed by loop/driver and NOWHERE ELSE."* `04:206` grades that MECHANICAL -- *"a test
    asserts `Token(` appears in `loop/driver` only"* -- and `tests/test_g2_token.py` is that test.

    `SeasonDriver.season` calls this once per barrier and hands the result to the step as a
    parameter, which is `04 §C.1` line for line: `cal = Token(CALENDAR,t); calendar(w,cal); drop`.
    DELIBERATE is called with none.

    ⚠ IT IS A MODULE FUNCTION, NOT A `SeasonDriver` METHOD, AND THAT IS DELIBERATE. The seven steps
    are BOUND onto `SeasonDriver` (foot of this file), so a method here would be one `self.` away from
    `deliberate`'s body. A module function is reachable only by importing it, and the same scan
    refuses any game module under `engine/season/` other than this one that calls it.

    ⚠ APPARATUS CALLS IT TOO, AND SAYS SO. `harness/probes.py` and the tests stand in for the driver
    at a synthetic barrier -- `w.step = Step.RESOLVE` by hand, then a write -- and they mint here
    rather than constructing a `Token` themselves, so the construction stays in this file. The scan
    allows `harness/` and `tests/` to CALL this and nothing outside this file to CONSTRUCT one."""
    return Token(wclass, w.tick)


def resolvable_verbs() -> frozenset:
    """The verbs the fold can actually carry through RESOLVE: a precondition the fold can evaluate
    (`VerbRow.precondition_evaluable`: none, a typed cell, or a `REQUIRES_PREDICATES` entry).

    COMPUTED, NEVER LISTED. A caller narrowing an option set to these is not authoring a roster --
    it is asking the fold what it can execute, and the answer moves when `verb_table.yaml` or the
    predicate registry moves.

    THREE GATES: a precondition the fold can evaluate, an effect for whatever it writes, and, for
    a verb that contests, a prize whose row names a provider and a typed row (the comment below)."""
    out = set()
    for v, row in VERB_TABLE.items():
        # BOTH GATES, NOT JUST THE PRECONDITION: `create_record` has no precondition and no EFFECT,
        # so checking `requires:` alone would count it, and the fold would then raise `Unspecified`.
        # `precondition_evaluable` is the question `_fold` asks, answered by one owner on `VerbRow`
        # (§8): a row it drops reaches this gate only if its `verb_table.yaml` row carries a
        # `requires_decline_note:`; `manifest.check_preconditions()` refuses every other such row at
        # `SeasonDriver` construction, naming it (plan position IN-41, `SM-11`).
        gated = row.precondition_evaluable(REQUIRES_PREDICATES)
        effected = row.effect_carried(EFFECTS)
        # A writing row with no effect reaches the exclusion above only if its `verb_table.yaml` row
        # carries an `effect_decline_note:`; `manifest.check_effects()` refuses every other such row
        # at `SeasonDriver` construction, naming it (refusal (a)) -- a CONTESTED row included,
        # because `loop/resolve.py::_contest` folds the seam's result through `EFFECTS`.
        # The third gate: a verb that contests ROUTES TO THE SEAM FIRST and folds what it returns
        # (`ARCHITECTURE_V2.md:394`, *"`contests: <prize>` -- if set, ROUTES TO THE SEAM at RESOLVE
        # (§39)"*), so it is executable only if the seam can return. Jordan, 2026-09-02: *"you can't
        # just kill or wound imo."*
        #
        # THE CLAUSES:
        #   * the prize's row names a provider -- `manifest.resolve("contest", prize)`'s `provider:`.
        #     There is no `manifest.has(role, module)` clause here: `manifest.check_contest_prizes()`
        #     refuses an unregistered provider at `SeasonDriver` construction, naming the prize, so
        #     such a clause could never be false. `tests/valoria/test_season_providers_are_registered.py`
        #     watches the refusal.
        #   * the verb is typed: a contested act needs a `subject` operand to name the second
        #     claimant, and `operands_for` returns `{}` for an UNTYPED verb (`H-80`, `H-94`). A
        #     computed `kill / wound` (`requires` is `—`, so untyped) would reach the seam with ONE
        #     claimant, `combat_seam` would return `PARTY-GAP`, and every case producing one would
        #     become a whole-case DESIGN-GAP. Admitting it is `H-80`'s item.
        #   * ⚠ v10 IN-12 step 5 (H-226 route (a) [ASSUMPTION; medium; Jordan to correct; revert:
        #     `row.requires_typed is not None` alone]): **OR the untyped row names `counterparty:
        #     subject`.** `decision/options.py::_operands` carries the referent on `subject` when the
        #     row names it as its counterparty, so the seam has its second claimant. NARROWED TO A
        #     ROW DECLARING A REGISTERED PREDICATE, because an untyped row with a precondition
        #     reaches here only through `REQUIRES_PREDICATES` (the first gate) and one with none
        #     would contest with no custody or party read at all.
        #   * B21.09 (VB-A commit A3): an untyped row naming NO counterparty whose prize's row names a room that hears it (`heard_by:`) --
        #     `establish` (`a seat`) alone -- has no second claimant to miss (the actor alone claims, the room is what stands opposite,
        #     `seam/wrappers/sigma.py::audience_of`). Its prize also names `opposed_by:`, so the arm below admits it and the clause is
        #     not written separately: dropped at B21 close, the resolvable set on the shipped table unchanged.
        #   * B21.14 (VB-C commit C3) [ASSUMPTION; medium; Jordan to correct; revert: the clauses above alone, under which a
        #     drawn `confer` leaves the chooser's verb set]: **OR the prize's row names who stands opposite (`opposed_by:`).** The
        #     opponent is then read off the world by the prize (`loop/sides.py::sides_of`: the named seat's live holder), not off an
        #     operand the act must carry, so `confer` (whose `counterparty: to` is the conferee, not the opponent) has nothing to
        #     miss. Narrowed to a registered predicate, as above. Today: `a seat`'s rows -- `confer`, `revoke`, `succeed`, `establish`.
        contested = bool(row.contests)
        resolvable_contest = False
        if contested:
            # THROUGH `manifest.resolve`, NOT BY RE-READING THE ROSTER: `registry.py` forbids a
            # literal role name here -- *"THE ROLE NAMES ARE DATA, NOT A LITERAL HERE ... the map
            # exists so `resolve` does not branch on a role's name."* Two readings of one row's
            # `provider:` is how a new role or row shape silently stops reaching the verb set.
            from ..manifest import resolve as _resolve_row
            _prize = _resolve_row("contest", row.contests) or {}
            _mod = _prize.get("provider")
            resolvable_contest = bool(_mod) and (
                row.requires_typed is not None
                or (v in REQUIRES_PREDICATES and (row.counterparty == "subject" or bool(_prize.get("opposed_by")))))
        if gated and effected and (not contested or resolvable_contest):
            out.add(v)
    return frozenset(out)


# ===========================================================================
# PART III -- THE SEASON LOOP
# ===========================================================================


def _other_of(a) -> Optional[str]:
    """The operand an act's precondition reads besides its subject, for `_refused`: the row's counterparty, unless it IS the subject or the actor
    (`oblige`, `determine`; `confer`'s `counterparty_may_be_self`), whose own claims a refusal always leaves in the actor's ledger."""
    other = counterparty_of(a.verb, a.payload)
    return None if other in (subject_of(a), a.actor) else other


def _refusals(verb: str) -> tuple:
    """The Event kinds that say an act of `verb` was turned away: its row's own, the fold's two, and (v17 M.D3) that whoever he went to said no, or another day."""
    row = VERB_TABLE.get(verb)
    return (*(row.emits_on_refusal or () if row is not None else ()), FOLD_INELIGIBLE, FOLD_REFUSED, *APPROACH_KINDS)


def _may_recur(w: World, a) -> bool:
    """v19 COURT: AN ACT THAT IS NOT SPENT FOR THE SEASON BY BEING DONE -- calling a court, which may be called as often as something waits there (`_req_convene`, `_eff_convene`), and a speech or ruling on a
    matter still on the docket after it (held over, or heard and not ruled), which its next court hears."""
    row = VERB_TABLE.get(a.verb)
    return row is not None and (world_q.SITS in row.writes or (row.how == "sitting" and bool(world_q.docketed(w, subject_of(a)))))


@contextmanager
def _unswept():
    """A stretch in which Python does not go looking for dead loops of objects. Each sweep reads over everything the world holds and a season sets off thousands, while nearly all it lets go is freed
    without one. Nothing in the game reads when memory is freed."""
    was = gc.isenabled()
    gc.disable()
    try:
        yield
    finally:
        if was:
            gc.enable()


class SeasonDriver:
    """S23. Six steps, four barriers. DELIBERATE is a MAP, not a barrier; CENSUS SHARES
    WITNESS'S JOIN. S40.3/S44.3: NO RUNG GETS A CLOCK -- there is exactly one `season()`."""

    def __init__(self, w: World):
        self._served_once: set = set()          # v19 ARREST: what an officer has already met in serving a warrant
        self._reply: Optional[Callable] = None    # FIELDWORK: how a played person answers a question put to them, this season's
        self._minds: dict = {}
        self._follow: Optional[Callable] = None   # FIELDWORK: a played person's own hand for what they ask next, by person id, this season's
        self._answer: Optional[Callable] = None   # the chooser's second entry, this season's
        self._born = lambda person, a: refused_for_birth(person, a, self.w.fixtures, draw_factory(self.w.world_seed, lambda: self.w.tick))
        self._for_birth: Optional[Callable] = self._born      # and its third, whether a no was for the asker's birth (ED-FA-0176); `None` where the chooser answers and gives no reason
        self.w = w
        # THE `data/` LOADERS BEHIND ONE ENTRY (`04:131`, *"the ONE loader"*). Every run constructs
        # a driver, so a loader's refusal (a `SystemExit` naming its row, or `Unspecified` for a lazy
        # file that is gone) fires here, first, rather than at the first world to read that file.
        # Idempotent; `data/__init__.py::load_all` has the rest.
        load_all()
        # THE MANIFEST'S ROWS ARE VALIDATED HERE, THE ONE PLACE EVERY RUN PASSES. `04 PART E
        # step 10`: *"a misspelled manifest row fails at boot naming the row"*. `check_rows()` and not
        # `check_roles()`: `check_roles` needs `w.manifest`, which is EMPTY in every real run, and
        # would raise `NoProducer` on every season. `check_rows` validates the REGISTRY and needs no
        # manifest; the roles half stays on `World.boot()` for callers that have one.
        #
        # PLAN POSITION `30` (A-25): THE REGISTRAR RUNS FIRST, THEN THE REFUSALS, EACH NAMING ITS
        # ROW. The registrar records every composition row carrying `entry:` in
        # `manifest.MODULE_ENTRIES`, resolving by string (never at import), and refuses (b) a
        # `verb:` naming no verb row and (d) an entry registered twice; it is idempotent. Then (c)
        # the contest roster, all three halves, and (a) a writing row with no effect and no
        # `effect_decline_note:` (and its converse), and -- plan position IN-41, `SM-11` -- (a)'s
        # precondition twin: a precondition nothing evaluates and no `requires_decline_note:` (and
        # its converse). `manifest/registrar.py` and `manifest/registry.py` hold the rules.
        from ..manifest import (
            check_contest_prizes, check_effects, check_graded_tasks, check_inquiry_modules,
            check_preconditions, check_provider_list, check_rows, register_module_entries,
            require_entries,
        )
        register_module_entries(VERB_TABLE)
        # v9 IN-07: the host's declared needs, held against the table just filled -- the refusal a
        # deleted role-less row (a `query` or `step_call` no role roster names) meets in a fresh
        # process. The `query` entries `world_q` declares (E1, E4-E6, IN-52's `provision`), and the
        # step_calls MATTER calls (E2, E3).
        require_entries(world_q.QUERY_ENTRIES + sigma.QUERY_ENTRIES + effects_combat.QUERY_ENTRIES + MATTER_STEP_CALLS)
        check_rows()
        check_contest_prizes(VERB_TABLE)
        check_graded_tasks(VERB_TABLE)
        # v9 FI-02 + FI-03 (`SM-3`, `ED-FI-0002`): the `inquiry` role's rows -- provider registered, entry
        # agreeing with its composition row; the declaration that `fieldwork.find`'s row must exist.
        check_inquiry_modules(VERB_TABLE)
        # GO-12 F2 (B41.02): `PROVIDERS` held to the exported provider list, both ways, after the per-role refusals above.
        check_provider_list()
        check_effects(VERB_TABLE, EFFECTS)
        check_preconditions(VERB_TABLE, REQUIRES_PREDICATES)
        # `U5a_CORE_owed_edits` §B row 18: a season with no lap is not a season. The fixture's own refusal,
        # at construction (a boot refusal, never a raise in play), naming the fixture.
        if int(w.fixtures.get("season_laps")) < 1:
            raise Forbidden(
                f"season_laps is {w.fixtures.get('season_laps')}, under one: a season with no lap deposits nothing",
                "loop/driver.py::SeasonDriver.__init__",
                needs="a `season_laps` of at least one",
                law="a season with no lap is not a season (a loader-family refusal, at boot)")
        # OBSERVATION ONLY: the fold appends here and nothing inside it reads the list. It is a
        # thing to WATCH, not to DECIDE; giving it back as a resolver parameter is how a second
        # resolver returns.
        self.resolved: list[Act] = []
        # COMPANION SET, `ActStore._by_id`'s OWN SHAPE. `_fold` dedupes `resolved` by id -- a march
        # act reaches it once from RESOLVE's Declared fold and once more from ENCOUNTER's real fold --
        # and `resolved` is NEVER RESET across a campaign's `season()` calls, so a per-call scan would
        # make every act's fold O(N) over the run's total act count. `_resolved_ids` is maintained
        # alongside `resolved`, never read on its own, so the dedup check in `loop/resolve.py::_fold`
        # is a set membership test.
        self._resolved_ids: set = set()
        # H-465 (B10.06): `Fixtures scar_season_cap`'s tally, the (observer, element) pairs or observers `loop/resolve.py::_scar_witnesses` has
        # counted this tick. Driver scratch, not world state (never hashed); `season()` clears it where it resets `w.draw`. Unread at the control.
        self._scar_tally: set = set()
        # B09.16: THE DRIVER HOLDS NO SCENES. The Scene (the budgeted unit, carrying the `occasion`) is kept beside its
        # acts in `World.acts` (`ActStore.scene_of`), cumulative across seasons as R3 needs and surviving the driver.
        # Event id -> the Act that emitted it. See the note at the `_fold` call site.
        self.act_of: dict = {}
        # v9 FI-03 (`ED-FI-0002`): finding Event id -> `((trail event id, terms shown), ...)`, what the
        # `inquiry` role uncovered at RESOLVE (`loop/resolve.py`'s per-act bookkeeping, `seam.find_trail`);
        # WITNESS pops each entry when it deposits the find (`loop/witness.py`). `act_of`'s shape:
        # event-keyed, driver-owned, resolver-side, and read by no person-side Query. Unlike `act_of` it
        # does not accumulate: an entry lives from its lap's RESOLVE to that lap's WITNESS.
        self.findings: dict = {}
        # v17 M.D3: `{approach Event id: whom it asked}`, `findings`' shape and life: written where the Event is made, taken by WITNESS, which tells the two of them.
        self._asked: dict = {}
        # ---------------------------------------------------------------------
        # `U2` / `R-03` -- THE SCENE TICK'S OWN STATE, AND ALL OF IT LIVES HERE.
        #
        # `D-21`: THE LAP INDEX IS A DRIVER LOCAL, NEVER A CARRIER FIELD. `Claim.lap` is the
        # single exception, a fact about WHEN a claim landed, which a later deliberation reads.
        # Everything below is a fact about where the LOOP is; a `lap` on `Act`, `Event` or `World`
        # would make it world state and put a fourth clock in the model (U2's falsifier (d) is the
        # AST scan that holds this).
        #
        # SEASON-LOCAL, UNLIKE `resolved` / `act_of` ABOVE (and the Scene store in `World.acts`): those are the fold's
        # cumulative record and R3 depends on them crossing seasons, while a scene budget and a
        # "when did this person last deliberate" stamp reset at the season boundary by definition.
        # `season()` clears them, and reads the noes of `_refused` back from the log (v17 M.D3).
        # ---------------------------------------------------------------------
        self.lap: int = 0
        # v19 MEANWHILE: whom DELIBERATE asks first, and while it does, the call that has everyone else choose (`loop/deliberate.py`). Order only; never world state.
        self.seats: frozenset = frozenset()
        self.meanwhile: Optional[Callable[[], None]] = None
        self.day = 0
        # `{(person, form): n}`: what each has spent this season of each of his counts (`Scene.spends`), against `budget(p, v, ...)`.
        self._spent: dict = {}
        # v17 M.C: who came to hold what on each day folded and not yet witnessed (`loop/witness.py::keep_holders`).
        self._holders: dict = {}
        # v17 M.C: `{person: {day, ...}}`, the days of this season each has something on (v17 M.D3: a day given to somebody who came to them among them).
        self._busy: dict = {}
        self._host: Optional[Any] = None        # who plays whom, this season's
        # v17 M.D4: `{(person, day): how many callers they hear on it}`, of the days of this season in `_busy` they have given to others: such a day may still have room for another.
        self._heard: dict = {}
        # v17 M.D8: `{person: days}` he gives to others from the day being folded: what long work begun today is lengthened by (`loop/resolve.py::_hold_to`).
        self._given: dict = {}
        self._lent: dict = {}       # `{person: {day, ...}}`, the days of this season he has given while at work, so that no day lengthens it twice
        self._why: dict = {}        # `{act id: the Events that occasioned it}` of long work that has ended (`Underway.why`, `loop/resolve.py::_occasion_ids`)
        # `(tick, day)` (the first day of the stretch he chose in) of each person's last deliberation — `questions_for`'s `since`.
        self._deliberated_at: dict = {}
        # WHAT `_drop_what_was_already_done` READS: the REALISED set, not the ATTEMPTED one. An
        # opportunity KEY (`data/verbs.py::opportunity_key`: `(verb, subject)`, plus the row's
        # counterparty, `T4b`) enters here only after the fold has run and only when the act's
        # Event was not one of its row's `emits_on_refusal` kinds. Recording the ATTEMPT would bar a
        # refused act from ever being retried, including in a later lap whose world had made its
        # precondition true -- the channel R-03 exists to open. What the budget was spent on and what
        # may be retried are different sets; only the second is kept. (S-R03.01 narrows the retry: `_refused`, below.)
        self._realised: dict = {}
        # S-R03.01: a PRECONDITION refusal (a refusal event with no degree) closes its opportunity to the same actor through the same
        # seat until news of its subject or its counterparty reaches his ledger, within the season; and so does a no from the person he went to, however many seasons on (v17 M.D3), the last element saying which: `{actor: {`refusal_key`: (subject, counterparty, tick, day, the first day of its stretch, was he in custody this season, was it a person)}}`.
        # `loop/deliberate.py::_closed_by_refusal` reads it; a refusal event AT a band (a lost contest whose Failure band emits a refusal kind) closes nothing. (A lost task DRAW is `<verb>.failed`, which is realised, as before.)
        self._refused: dict = {}

    @property
    def day(self) -> int:
        """v17 M.C: THE CURRENT DAY (`data/days.py`), held by no carrier: `stamp_day` writes it on what happened, and the folds read it off the World it is lent to (`World.today`)."""
        return self.w.today

    @day.setter
    def day(self, day: int) -> None:
        self.w.today = day

    def stamp_day(self, since: int, day: int) -> None:
        """v17 M.C: every Event logged from position `since` that has no day yet happened on `day`. The World's own emissions are minted inside its gate, which
        knows the season and not the day; the driver holds the day, so it writes it here, before anything reads the Event."""
        for e in self.w.log[since:]:
            if not e.day:
                e.day = day

    def happen(self, events: list) -> list:
        """`events`, logged as of the day being folded."""
        _mark = len(self.w.log)
        for e in events:
            self.w.log.append(e)              # S19.5 -- ONE LOG, NOT TWO
            TRACE.event(e.id, e.kind, e.causes)
        self.stamp_day(_mark, self.day)
        return events

    def keep_day(self, day: int) -> None:
        """v17 M.C: where everyone stands, and who holds and is knotted to what, as `day` ends: WITNESS runs once a stretch and asks both of an Event's own day."""
        w = self.w
        # v17 M.D1: one who set out today was here today; from the next day until he arrives he is written down as nowhere, which is not the same as having no place (`epistemic.py::_location_closed`).
        riding = {p.id: p.under_way.origin if p.under_way.begun == (w.tick, day) else None for p in w.persons.values() if p.under_way is not None and p.under_way.place is None}
        # M.D2: and where the day left them, for a day after it on which nothing was folded; and who was on what road, for whoever wrote to him.
        homes, roads = home_map(w), {pid: w.persons[pid].under_way for pid in riding}
        w._kept_days[day] = {**homes, **riding}, cache.build_tenure_index(w), homes, roads

    def _noes(self) -> dict:
        """v17 M.D3: `_refused`'s entries for every meeting a person has said no to, `{the one refused: {refusal_key: (...)}}`, the latest no on a matter standing. Which of them news has
        lifted since is `loop/deliberate.py::_closed_by_refusal`'s to say, from the ledger."""
        w, noes = self.w, {}
        for e in w.log:
            a = causing_act(w, e) if e.kind == APPROACH_REFUSED else None
            if a is None or a.after is not None or (key := refusal_key(a.verb, subject_of(a), a.payload, a.via)) is None:
                continue
            first = next(f for f, last in (stretch_days(w.fixtures, n) for n in range(int(w.fixtures.get("season_laps")))) if a.day <= last)
            noes.setdefault(a.actor, {})[key] = (subject_of(a), _other_of(a), e.emitted_at, a.day, first, False, True)
        return noes

    def _give_back(self, sc) -> None:
        """What `sc` spent of its actor's counts is his again: it did not happen, or the rules turned it away."""
        for form, n in sc.spends.items():
            self._spent[sc.actor, form] -= n

    def _days_folded(self, by_day: dict, first: int, last: int):
        """The days of a stretch to fold, in order: those that hold an act and those on which something falls due (`due_days`), asked again after each, since a visit moves the end of a work
        (v17 M.D8); the first alone where there is none."""
        day = first - 1
        while True:
            due = min((d for d in {*by_day, *due_days(self.w, first, last)} if d > day), default=None)
            if due is None and day >= first:
                return
            day = first if due is None else due
            yield day

    # -- one act between seasons -------------------------------------------
    def fold_between(self, act: Act) -> list:
        """One hand-built act through RESOLVE, its Events appended to the log as the season loop appends a round's; returns their kinds. The world's step and freeze
        are put back, since this runs between seasons and not inside one. THE DRIVER MINTS THE TOKEN (G2): game code outside it hands an Act in."""
        w = self.w
        step, frozen = w.step, w.frozen
        try:
            ev = self.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
            w.log.extend(ev)
        finally:
            w.step, w.frozen = step, frozen
        return [e.kind for e in ev]

    # -- a warrant obeyed -------------------------------------------------
    def serve_warrants(self, events: list, depth: Optional[int]) -> list:
        """v19 ARREST: OBEYING A WARRANT IS GOING AFTER THE PERSON AND ARRESTING THEM. For each of `events` by which an officer's `comply` on a warrant, or a journey made in serving it
        (`payload.serving`), has put them in a town, the warrant is served there (`_serve`). They are not asked again. [ASSUMPTION; Jordan to correct: the arrest costs no day beyond the road.]"""
        out: list = []
        for e in events:
            a = self.act_of.get(e.id)
            if a is None or e.kind not in (*WRITE_OPTIONAL["comply"], MOVED):
                continue
            writ = subject_of(a) if a.verb == "comply" else a.payload.get("serving") if a.verb == "move" else None
            out.extend(self._serve(a.actor, writ, e.id, depth, arriving=True))
        return out

    def call_on_them(self, rode_in: list, taken: set) -> list:
        """FIELDWORK, TRAVELLING TO SOMEBODY: THE VISIT OF EACH PERSON OF `rode_in` (`(the act that brought them, the Event of their coming in)`) who has cause to call on somebody in the town they have come to (`world_q.calls_on_arrival`), today if they have nothing else on (`taken`: who has)
        and a meeting left of their five; else they keep for another day of this stretch. One day and one of their five, like any visit, with its one press. They are not asked again whether to call, as an officer come in on a warrant is not; whoever
        they call on may turn them away, as anybody may, or put them off, and then nothing comes of it. A played person chooses whom to call on for themselves. Those dealt with are taken out of `rode_in`."""
        w, out = self.w, []
        for a, came in list(rode_in):
            p = w.persons.get(a.actor)
            if p is None or "serving" in a.payload or p.under_way is not None or held_in_place(w, p.id) or (self._follow is not None and self._follow(p.id) is not None):
                rode_in.remove((a, came))
                continue
            if p.id in taken or self.day in self._busy.get(p.id, ()):
                continue
            rode_in.remove((a, came))
            me = deepcopy(p)
            left = decision.budget(me, decision.assemble(me, None, w.fixtures.get("view_k")), w.fixtures.get("scene_budget"), w.fixtures) - self._spent.get((p.id, MET), 0)
            if left - sum(b["asker"] == p.id for b in w.booked) - world_q.courts_called(w, p.id) <= 0 or (found := world_q.calls_on_arrival(w, p)) is None:
                continue
            q, calls = found
            sc = Scene(H(w.world_seed, w.tick, p.id, f"scene:rode:{a.id}"), p.id, [], occasion=q, day=self.day, days=1, visit=True)
            for who, on in calls.items():
                x = Act(H(w.world_seed, w.tick, p.id, f"calls_on:{a.id}:{who}"), p.id, KIND_VERB[ASKED_KIND], payload={"subject": who, TOPIC_OPERAND: on}, day=self.day, form=MET, scene=sc.id, prompt=a.id)      # it was chosen when they chose to ride
                said = self._asks(x, rode=True) if who in w.persons and world_q.in_the_same_town(w, p.id, who) else YES      # one who is not there says nothing, and the fold finds it out
                if said == LATER:
                    continue
                if said != YES:
                    sc.noes[who] = Asked(who, NO, None, 1, world_q.gathered(w, world_q.place_of(w, p.id)))
                sc.acts.append(x)
                self._why[x.id] = [came]
            if not sc.acts:
                continue
            out.append(sc)
            for form, n in sc.spends.items():
                self._spent[p.id, form] = self._spent.get((p.id, form), 0) + n
            self._busy.setdefault(p.id, set()).add(self.day)
        return out

    def pursue_warrants(self, depth: Optional[int]) -> list:
        """v19 ARREST: A WARRANT IS FOR A PERSON, NOT A TOWN. Until it ends (a stage still to ripen), an officer who obeyed it goes where their own ledger last puts the person, whenever
        that is somewhere else; where they stand there already they arrest them if present, and otherwise wait to hear."""
        w, out = self.w, []
        for rid, rec in list(w.records.items()):
            if not is_warrant(rec.kind, rec.subject_matter) or (rec.stages and not a_stage_unmatured(w, rec)):
                continue
            for who in addressees_of(rec.subject_matter):
                p = w.persons.get(who)
                if p is not None and any(c.subject == rid and c.predicate == COMPLIANCE_GIVEN and c.doer == who for c in p.ledger) and (who, rid, (w.tick, self.day)) not in self._served_once:
                    out.extend(self._serve(who, rid, None, depth, arriving=False))
        return out

    def _once(self, officer: str, writ: str, what) -> bool:
        """`True` the first time this officer meets `what` in serving `writ` (held by the driver for the run, not saved with the world)."""
        key = (officer, writ, what)
        if key in self._served_once:
            return False
        self._served_once.add(key)
        return True

    def _goes_quietly(self, officer: str, wanted: str, payload: dict) -> bool:
        """THE ONE WANTED IS ASKED, as anybody come to is (`choose.answer`: a player's own callback answers for them): `YES` goes with the officer, anything else resists. Nobody rolls to choose it."""
        w = self.w
        act = Act(H(w.world_seed, w.tick, officer, f"serve:asks:{wanted}:{self.day}"), officer, "arrest", payload={**payload, "company": world_q.company_counts(w, officer, wanted)}, day=self.day)
        return self._asks(act) == YES

    def _asks(self, act: Act, rode: bool = False) -> str:
        """WHAT WHOEVER `act` IS DONE TO SAYS TO IT THERE AND THEN, a player by their own callback. `rode`: whoever does it has come in from the road to speak to them (`choose.lets_in`)."""
        me = deepcopy(self.w.persons[subject_of(act)])
        if rode and me.id not in self.seats:
            return lets_in(me, act.actor, self.w.fixtures)
        answer = self._answer or (lambda person, view, a: answer_request(person, view, a, self.w.fixtures))
        return answer(me, decision.assemble(me, None, self.w.fixtures.get("view_k")), act)

    def _serve(self, officer: str, writ, cause: Optional[str], depth: Optional[int], arriving: bool) -> list:
        """ONE OFFICER ON ONE WARRANT. In the town their knowledge points to (or, on arriving, the town they came to): a `move` to the person within it, which a shut door refuses, and an
        `arrest`, each folded as any such act is, with its own preconditions, draw and refusals. A person who is not in the town is refused at `presence`, and the issuer hears of that as of
        an arrest (`loop/witness.py`, `loop/post.py`). Between stretches, a person heard of elsewhere is followed there instead."""
        w, out = self.w, []
        rec = w.records.get(writ) if isinstance(writ, str) else None
        p = w.persons.get(officer)
        if (rec is None or not is_warrant(rec.kind, rec.subject_matter) or p is None or (p.under_way is not None and p.under_way.place is None)      # on the road; long work in a town is no bar
                or held_in_place(w, officer)):
            return out
        wanted = rec.subject_matter.get(ABOUT_KEYS[rec.kind])
        if wanted not in w.persons:
            return out
        issuer, court = world_q.issuer_of(w, writ), world_q.issuing_seat(w, writ)
        arrests = [t for t in w.seat_holds(officer) if WARRANT_ACT in t.granted_acts]
        here = world_q.settlement_at(w, world_q.ground_of(w, officer))
        where = world_q.place_of(w, wanted)
        near = here is not None and where is not None and world_q.settlement_at(w, where) == here
        held = next((t.object for t in w.tenures if t.kind == DETAIN_KIND and t.subject == wanted and t.live), None)
        payload = {"subject": wanted, "serving": writ}
        done = []
        if held is not None:                # met where the holder serves the same lord; else the issuer is told, once
            lords = {t.object for t in w.seat_holds(issuer)} if issuer in w.persons else set()
            if held in lords or world_q.seat_faction(w, held) in {world_q.seat_faction(w, s) for s in lords} - {None} or not self._once(officer, writ, held):
                return out
        elif not arriving:
            town = last_known(w, officer, wanted)
            if town is not None and town != here:
                if looked_in_vain(w, officer, wanted):        # with two people to find, they do not ride to and fro between the two homes
                    return out
                if arrests and not any(warrant_reaches(w, t.object, town) for t in arrests):
                    if not self._once(officer, writ, town):           # out of their seat's reach: they do not follow, and the issuer hears it once
                        return out
                else:
                    done = [("move", {"to": town, "serving": writ}, None)]
            elif not near:
                return out            # they have looked where they last heard of them: nothing to do until they hear more
        if not done:
            # through the seat that may take them, and failing that any seat of theirs: a person gone elsewhere is then refused as not there, not as beyond the officer's authority
            seats = {t.object: t.granted_acts for t in w.seat_holds(officer)}
            seat = min(seats, key=lambda s: (not may_warrant(w, officer, s, wanted, court), WARRANT_ACT not in seats[s], s), default=None)
            if near and held is None and where != world_q.place_of(w, officer):
                done.append(("move", {"to": where}, None))
            done.append(("arrest", payload, seat))
            if near and held is None:
                self._once(officer, writ, (w.tick, self.day))      # tried in the person's town today: `pursue_warrants` does not try again this day
        for verb, payload, via in done:
            act = Act(H(w.world_seed, w.tick, officer, f"serve:{verb}:{writ}:{self.day}:{cause}"), officer, verb, payload=payload, via=via, day=self.day)
            self._why[act.id] = [cause] if cause else []          # what it answers: the obedience, or the arrival
            mark = len(w.log)
            out.extend(self.resolve(mint_token(w, WriteClass.ACTS), [act], depth))
            self.stamp_day(mark, self.day)
            if (key := opportunity_key(verb, subject_of(act), payload)) is not None:
                self._realised.setdefault(officer, set()).add(key)
        return out

    # -- the question projection, built at barrier 2 -----------------------
    def _questions_at_barrier(self) -> dict:
        """`{person id: Question[]}` -- the per-person projection `04:976` (PART D row 41) says is
        built at barrier 2, and which DELIBERATE receives rather than reads off the World
        (`04:158`: it reads a frozen World "for `sense` only"; `04:154`: a decision may read
        `Question[]`). `since` is SINCE THIS PERSON LAST DELIBERATED (`U2`), exactly the argument
        DELIBERATE passed when it made this call itself."""
        w = self.w
        world_q.practice_index(w)       # built here, before the choosing: DELIBERATE owns nothing, and nothing inside its map may build it
        world_q.sat_through(w)          # likewise
        file_edges(w)                   # likewise
        world_q.lend_common(w)          # likewise: what each town is taken to know, lent to whoever lives there now
        with w.reading():       # v19 PAGE: everybody is asked the same places, seats and ties, and nothing is written between
            return {p.id: questions_for(w, p, self._deliberated_at.get(p.id))
                    for p in w.persons.values()}

    # -- one season --------------------------------------------------------
    @_unswept()
    def season(self, choose, question,
               actorless: Optional[list[Event]] = None,
               contest_max_depth: Optional[int] = None,
               host: Optional[Any] = None) -> dict:
        """v17 M.C (Jordan, R9, R14, R23): **A SEASON IS NINETY DAYS, RUN IN `season_laps` STRETCHES OF CONSECUTIVE DAYS** (a stretch is what `lap` counts).

        Each stretch: CALENDAR fires the dates whose day falls in it; everyone chooses ONCE; then, for each day that holds acts, in order, those acts are resolved, their fights
        fought and their Events logged; then WITNESS runs once. So what happens in one stretch reaches a later one of the same season (R-03), and what happens on day 3 stands in the
        log that day 15 is folded against, though nobody has heard of it yet.

        ⚠ **MATTER, CENSUS AND THE TICK STAY ONCE PER SEASON, AND THAT IS A LAYER-1 CONSTRAINT**: `01_AXIOMS.md` names AX-5's motions as seasonal. A day is a position in the
        season and not a clock (`04` Part D row 17, as amended): nothing grows or fades because one passed. The driver holds the current one (`self.day`), and a carrier only the day
        something happened or is due.

        ⚠ **`w.tick` ADVANCES ONCE (D-45), AND `w.draw` RESETS ONCE.** Ids stay derived from `(seed, tick, subject, purpose)`, and the day enters through `purpose`.

        ⚠ **THE FREEZE IS PER STRETCH.** S26.2 freezes the world from the end of MATTER to the start of RESOLVE, and RESOLVE thaws it.

        ⚠ **MATTER'S EVENTS ARE WITNESSED ONCE**, in the first stretch, and fall on the season's first day; CALENDAR's in the stretch it opened.

        ⚠ **THE CONTROL IS `season_laps` 1**: one stretch of the whole season.

        ⚠ `host` (v10 REM-31, IN-46: the grid mode's suspension) IS THE PLAYABLE MODE'S ONE ARGUMENT
        (`queries/inputs.py::PlayHost`). It reaches ENCOUNTER, and RESOLVE where an act opens a talk
        (`loop/resolve.py::_contest`, `_sitting`, `_debated`, off `_host`), each inside one provider call for one act. `None` is
        AUTOMATED, every fight engine-decided. The suspension is a CALL-OUT: the lap's `acts`, `events`
        and `pending_matter` stay in this frame, and ENCOUNTER's token is minted ONCE, in the argument
        expression below, never kept, never re-minted on resume -- there is no resume but the decider's
        return. The draw ordinal resets once per tick (above) and the decider is handed no `World`, so by convention it
        consumes none (`test_rem31_grid_suspension.py::test_no_draw_and_no_mint_while_suspended`; its planted drawing decider is retired). `choose` -- a host's own callback included (`harness/play_surface.py`) -- runs inside
        DELIBERATE's per-person map, which must not depend on the order it visits persons
        (`loop/deliberate.py::deliberation_order`)."""
        self._answer = getattr(choose, "answer", None)
        self._for_birth = self._born if self._answer is None else getattr(choose, "for_birth", None)
        self._reply = getattr(choose, "reply", None)
        self._follow = getattr(choose, "follow", None)
        self._host = host
        w = self.w
        # ⚠⚠ **THE DEPTH CAP IS THE CALLER'S AND THE DRIVER MUST NOT FILL IT IN.** `H-87`'s
        # `owner:` is *"the harness (the caller of `resolve`), per S39.3"* and its `site:` is
        # *"Fixtures contest_max_depth — read by `headless.run` AND PASSED TO `SeasonDriver.season`
        # for every RESOLVE"*: the row names the call site as the reading place and the driver as
        # the receiver, so a driver that reads it relocates the row. S39.3's refusal is about a
        # DECIDER, not only a number (`H-87`'s cite: *"what was missing is a caller who decided"*);
        # a fallback here means no caller decides again and the refusal becomes unreachable
        # (`test_d9c_max_depth_has_no_default_anywhere`). §8 does not apply: reading one registry
        # row from several call sites is not re-implementing a rule. Every caller whose world can
        # reach a contest passes `contest_max_depth=<world>.fixtures.get("contest_max_depth")`.
        if not w.readings:         # the Chronicle: how every state stood before the first season
            w.readings.append({**season_reading(w), "season": w.tick - 1})
            w.discard_caches()
        w.draw = 0                 # S33: the draw ordinal is per-TICK, so replay is exact
        w._departed.clear()        # H-206: per-tick scratch (`departed_from` answers only for its own tick)
        w._faith_moved.clear()     # v19 HOLY PLACES: which towns a sermon has moved this season
        w._kept_days.clear()       # v17 M.C: the same, for `places_on` and `keys_on`
        self._scar_tally.clear()   # H-465: the season's scar counts already taken (`_scar_witnesses`), per-tick scratch like the line above
        # `U2`: season-local. See `__init__` for why these reset and the three above it do not.
        self.lap = 0
        self._spent, self._deliberated_at, self._realised, self._busy, self._heard = {}, {}, {}, {}, {}
        self._lent = {}
        # v17 M.D3: A PERSON'S NO IS KEPT ACROSS SEASONS: it stands until news of the matter reaches the one refused, and a season's end is no news. A rule's refusal is let go with the
        # season, as it was, since a rule may count by the season (`march`'s cap) and nobody makes news of the count starting again.
        # It is read back from the log, so a season opened on a saved world remembers what the unbroken run does.
        self._refused = self._noes()
        # G2 / `04 §C.1`: ONE TOKEN PER BARRIER, MINTED HERE, PASSED IN, NEVER KEPT. Each is built
        # inline in the call so no local outlives its step -- the pseudocode's `drop` is the end of
        # the expression. DELIBERATE, below, is the one step called with none.
        calendar_events = self.calendar(mint_token(w, WriteClass.CALENDAR))
        self.day, _ = stretch_days(w.fixtures, 0)
        _mark = len(w.log)
        matter_events = self.matter(mint_token(w, WriteClass.MATTER), actorless)
        self.stamp_day(_mark, self.day)             # the accounts fall on the season's first day
        for e in matter_events:                     # an Event a caller handed in (`actorless`) may not be in the log
            e.day = e.day or self.day
        self.keep_holders(matter_events)            # who held each seat that day, before the first stretch moves it
        laps = int(w.fixtures.get("season_laps"))
        n_acts, n_events, deposits = 0, len(matter_events), 0
        # IN-29: CALENDAR's own Events (`date.fired`) are seasonal like MATTER's and ride the same
        # first-lap fan-out, in barrier order. `n_events` does not count them (it counts MATTER's
        # and each lap's); the log already holds these.
        pending_matter = calendar_events + matter_events
        for r in range(laps):
            self.lap = r
            first, last = stretch_days(w.fixtures, r)
            self.day = first
            if r:                                   # v17 M.C: CALENDAR opens each later stretch too (`04` §C.1 as amended): what falls due in it is witnessed in it
                pending_matter = self.calendar(mint_token(w, WriteClass.CALENDAR), r)
            # S26.2 again, not a second rule: RESOLVE thaws, so each lap re-freezes before its
            # own DELIBERATE. MATTER did the first one.
            # Barrier 2 (04:509): the tenure store is made whole BEFORE the freeze, by the driver --
            # the owner of barrier lifetimes (04:155). DELIBERATE owns nothing (04:158). `_rehome`
            # exists so a Tenure added before its subject Person existed still reaches its owner;
            # `person_side_eligible` and `questions_for` read `p.tenures` directly (`budget` reads none since B43.01).
            happened: list = self.happen(self.arrivals(mint_token(w, WriteClass.ACTS)))      # v17 M.D1: who arrives on the stretch's first day is there to be asked
            rode_in = [(a, e.id) for e in happened if e.kind == MOVED and (a := self.act_of.get(e.id)) is not None and a.verb == "move"]
            happened.extend(self.happen(self.serve_warrants(list(happened), contest_max_depth)))
            happened.extend(self.happen(self.pursue_warrants(contest_max_depth)))
            w._rehome()
            w.frozen = True
            scenes = self.deliberate(choose, question,
                                     self._questions_at_barrier())      # a MAP: no token; returns {scene id: Scene}
            # v17 M.C: THE STRETCH IS FOLDED DAY BY DAY (`04` §C.1 as amended): for each day that holds acts, in order, those acts are resolved, their fights fought and
            # their Events logged, so a battle on day 3 stands in the log a letter of day 15 is folded against. A scene's acts are all of its first day. A stretch nobody
            # acts in is still folded once, on its first day: RESOLVE is what thaws the world.
            self.keep_day(first)                   # where everyone stands as the stretch opens; each day that holds acts then keeps its own
            by_day: dict = {}
            for sc in scenes.values():                                      # release order, as the map was built
                by_day.setdefault(sc.day, {})[sc.id] = sc
            for self.day in self._days_folded(by_day, first, last):
                came = self.happen(self.arrivals(mint_token(w, WriteClass.ACTS)))      # v17 M.D1: whoever arrives today is there before the day's business
                happened.extend(came)
                happened.extend(self.happen(self.serve_warrants(came, contest_max_depth)))
                todays, _mark = by_day.get(self.day, {}), len(w.log)
                # v17 M.D3: WHAT HAD BEEN SET FOR THIS DAY COMES FIRST: a meeting put off to it joins the day's scenes and is one of its asker's five from here.
                fallen, held = self.fall_due(mint_token(w, WriteClass.ACTS), self.day)
                for sc in held:
                    todays[sc.id] = sc
                    for form, n in sc.spends.items():
                        self._spent[sc.actor, form] = self._spent.get((sc.actor, form), 0) + n
                    for given in range(self.day, self.day + sc.days):
                        self._heard[sc.asked.who, given] = self._heard.get((sc.asked.who, given), 0) + 1
                    for pid in (sc.actor, *((sc.asked.who,) if sc.asked is not None else ())):     # v19 MOTION: a count asks nobody
                        self._busy.setdefault(pid, set()).update(range(self.day, self.day + sc.days))
                rode_in.extend((a, e.id) for e in came if e.kind == MOVED and (a := self.act_of.get(e.id)) is not None and a.verb == "move")
                for sc in self.call_on_them(rode_in, {sc.actor for sc in todays.values()}):      # FIELDWORK: and whoever rode here to see somebody calls on them, the first day they can
                    todays[sc.id] = sc
                planned = todays
                todays, ended, self._given = work_due(w, mint_token(w, WriteClass.ACTS), self.day, planned, self._lent)     # v17 M.D8: long work that ends today is folded today
                for sid in planned.keys() - todays.keys():
                    self._give_back(planned[sid])
                acts = ended + [a for sc in todays.values() for a in sc.acts]
                setting_out = [a for a in acts if a.form == ROAD]
                marched_off = {a.id for a in acts if a.actor in w.persons and world_q.on_road(w.persons[a.actor], a)}      # read before an army that comes up today is off the road
                events = self.resolve(mint_token(w, WriteClass.ACTS), acts, contest_max_depth, scenes=todays)
                # M4 (`ED-IN-0279` clause (a), `04 §A.2:134` as amended 2026-09-28): the SEVENTH
                # step, sharing barrier 3 -- no `TRACE.barrier(...)` call, so "four barriers" stays
                # true. Fights whatever RESOLVE just declared and deferred; appended onto the SAME
                # `events` list, before the bookkeeping below, so a field battle's own outcome
                # counts toward `_realised` and reaches the log/WITNESS fan-out exactly as any other
                # verb's events do -- ENCOUNTER is not a second, parallel accounting.
                # v10 REM-31: the one step a PLAYABLE fight suspends at.
                events = fallen + events + self.encounter(mint_token(w, WriteClass.ACTS), events,
                                                          contest_max_depth, host)
                # ⚠⚠ **WHAT WAS REALISED, AS OPPOSED TO WHAT WAS ATTEMPTED -- KNOWABLE ONLY HERE,
                # AFTER THE FOLD.** `deliberate` records an attempt at RELEASE, when the scene-action is
                # spent. Whether the act DID anything is the fold's answer, and
                # `_drop_what_was_already_done` must read that: an act attempted and REFUSED in lap 0
                # must be retryable in lap 3, because a later lap's world may have made its
                # precondition true (R-03's own channel) -- once news of what it asked about has reached the
                # person's ledger (S-R03.01, `_refused`); a refusal at a band (a lost contest) is retryable at once.
                # ⚠ A REFUSAL IS THE ROW'S OWN `emits_on_refusal` KIND OR ONE OF THE FOLD'S TWO (`_refusals`), WHICH ARE THE ONLY DECLARATIONS
                # OF WHAT A REFUSAL LOOKS LIKE (§E2: *failure emits, never raises*). An act that emitted
                # nothing at all — eligibility declined before the fold reached the table — is not
                # promoted either, for the same reason: nothing happened.
                _refused_acts = set()
                _barred_acts = set()
                _no = set()                 # v17 M.D3: of those, the ones a person turned away and not a rule
                _acted = set()
                _turned = set()
                for e in events:
                    a = self.act_of.get(e.id)
                    if a is None:
                        continue
                    if e.kind in _refusals(a.verb):
                        _refused_acts.add(a.id)
                        if e.degree is None:
                            _turned.add(a.id)
                        if e.degree is None and a.after is None and (e.kind == APPROACH_REFUSED or e.kind not in APPROACH_KINDS):     # another day is no refusal, nor is someone gone, and a refusal kind AT a band (`Failure`) is a lost contest; an act hung on another's band (`after`) may be only SKIPPED by the sequence clause: neither is a precondition refusal of its own
                            if e.kind == FOLD_INELIGIBLE and (a.id in marched_off or a.actor in w.persons and world_q.on_road(w.persons[a.actor], a)):
                                continue                    # he was marched off before the day came, and nobody refused him
                            _barred_acts.add(a.id)
                            if e.kind == APPROACH_REFUSED:
                                _no.add(a.id)
                    else:
                        _acted.add(a.id)
                ids = {a.id for a in acts}
                for a in (*acts, *(x for sc in todays.values() for x in sc.acts if x.id in _no and x.id not in ids)):      # those asked on the way round a town, too
                    if a.id in _acted and a.id not in _refused_acts and not put_off(a.payload) and not _may_recur(w, a):       # v17 M.D5: an order put off is still to be answered
                        done = w.acts.get(a.id) or a      # ED-IN-0609: a march from beyond the border is stored as the march on the pass, so the town aimed at is still to be marched on
                        _key = opportunity_key(done.verb, subject_of(done), done.payload)
                        if _key is not None:        # an act that names nothing is never recorded
                            self._realised.setdefault(a.actor, set()).add(_key)
                        # FIELDWORK: WHAT TWO PEOPLE HAVE ARGUED OUT RESTS, for the one argued with as for the one who argued, until they hear something new of it (`_closed_by_refusal`).
                        _row, _with = VERB_TABLE[a.verb], _other_of(a)
                        if _row.presses and a.via is None and _with in w.persons and not w.persons[_with].is_cohort:
                            self._refused.setdefault(_with, {})[refusal_key(a.verb, subject_of(a), {_row.counterparty: a.actor}, None)] = (subject_of(a), None, w.tick, a.day, first, False, True)
                    elif a.id in _barred_acts and (_rk := refusal_key(a.verb, subject_of(a), a.payload, a.via)) is not None:
                        self._refused.setdefault(a.actor, {})[_rk] = (subject_of(a), _other_of(a), w.tick, a.day, first,
                                                                          a.actor in w.persons and any(t.kind == DETAIN_KIND and t.until in (None, w.tick) for t in w.persons[a.actor].tenures), a.id in _no)
                # v17 M.C (X2): AN ACT THE RULES TURNED AWAY IS NO MEETING AND NO WRITTEN PIECE. Its days are gone; the count comes back. A lost roll is a meeting held:
                # its Event stands at a band. A scene comes back only where nothing in it was let through.
                # A battle is let through when it is declared and may still be turned away when it is fought, so one refusal at no band settles it; one whose army had a road to go is turned away on a later day, and its count is spent (M.D7).
                let_through = (_acted | _refused_acts) - _turned | {p.under_way.act.id for p in w.persons.values() if p.under_way is not None}      # what began today was let through
                for sc in todays.values():
                    if not any(a.id in let_through for a in sc.acts):
                        self._give_back(sc)
                        for a in sc.acts:       # kept on the act, which is saved with the world: what never reached anyone was no meeting and no letter (`world_q.letters_sent`)
                            a.form = ""
                bungled = {a.id for e in events if (a := self.act_of.get(e.id)) is not None and e.kind in VERB_TABLE[a.verb].draw_kinds}
                for a in setting_out:               # v17 M.D1: a journey that could not start costs nothing (X19); one who bungled an order to go somewhere has spent the day
                    if a.actor in w.persons and w.persons[a.actor].under_way is None and a.id not in bungled:
                        self._busy.get(a.actor, set()).discard(a.day)
                happened.extend(self.happen(events))
                came = self.happen(self.arrivals(mint_token(w, WriteClass.ACTS)))
                happened.extend(came)
                happened.extend(self.happen(self.serve_warrants(events + came, contest_max_depth)))
                self.stamp_day(_mark, self.day)
                self.keep_day(self.day)
                self.keep_holders(events)
                n_acts += len(acts) - len(ended)            # counted on the day it began
            # MATTER's events are seasonal and join the FIRST stretch's fan-out only: the alternative deposits one wear once per stretch. CALENDAR's join their own stretch's.
            _mark = len(w.log)
            happened.extend(self.tell_strife(mint_token(w, WriteClass.CALENDAR)))      # the Chronicle: a trouble past its line is made known as the stretch ends
            self.stamp_day(_mark, self.day)
            _mark = len(w.log)
            deposits += self.witness(mint_token(w, WriteClass.INTERIOR), pending_matter + happened)
            settled_in(w, mint_token(w, WriteClass.INTERIOR), last == season_days(w.fixtures))
            self.stamp_day(_mark, last)             # what WITNESS logged (its deposits), at the stretch's end
            pending_matter = []
            n_events += len(happened)
        _mark = len(w.log)
        self.census(mint_token(w, WriteClass.MATTER))
        self.stamp_day(_mark, season_days(w.fixtures))
        # v9 IN-27 (H-176; #457 D6): THE ENDING STEP IS A READ THE SEASON REPORTS -- never an actor. No
        # token, no Event, no write, and the run does not halt on it; `world_q.endings_reached` says
        # what an ending is and why the realm as built reaches none.
        endings = world_q.endings_reached(w)
        w.readings.append(season_reading(w))      # the Chronicle: how every state stood at this close; kept, and never read in play
        w.discard_caches()
        near = world_q.endings_near(w)        # v17 S8: each ending not reached, with who holds what and the troubles in the way; a read like `endings`
        w.tick += 1
        # `rounds` (the lap count; the output key keeps its string) IS REPORTED because the tick is otherwise invisible in the artifacts: the
        # summary's `acts/events/deposits` are also what a one-pass season produces. It is a
        # SEASON-LEVEL FIGURE and no Event carries a lap (`D-21`: the lap index is a driver
        # local; `Claim.lap` is the one carrier field, because `questions_for`'s `since` reads it).
        return dict(acts=n_acts, events=n_events, rounds=laps,
                    deposits=deposits, endings=endings, near=near)

# ---------------------------------------------------------------------------
# THE SEVEN STEPS, BOUND BACK ONTO THE CLASS (unit L5, ED-IN-0206; the seventh, `encounter`,
# `ED-IN-0279` clause (a)).
#
# `04_CODE_ARCHITECTURE.md` §A.2:134 -- *"loop/  driver + six steps. The driver is the ONLY
# constructor of write tokens."* (AMENDED 2026-09-28 to seven). The §A.2 table gives each step its
# own owned state, its own `emits`, and its own token; each body lives in its own module and is
# BOUND HERE.
#
# ⚠ **BOUND, NOT DELEGATED, AND THE DIFFERENCE IS LOAD-BEARING.** `SeasonDriver.witness` IS
# `witness.witness` after this line runs, so `inspect.getsource(SeasonDriver.witness)` returns the
# MOVED BODY. Tests read a step's source that way (`test_d9b` checks that `witness` calls
# `forget(`); a delegating stub would fail them and SILENTLY VACATE any negative
# assertion over the step's source.
#
# ⚠ `season()` CALLS ALL SEVEN THROUGH `self`, so the binding is what keeps those calls resolving.
# Six of them take the barrier's `Token` as their first argument after `self` -- `04 §C.1`'s
# `calendar(w,cal)`, `matter(w,mat)`, `resolve(w,act,scenes)`, `witness(w,intr,cache)`,
# `census(w,mat2)`, and `encounter` -- and `deliberate` takes none.
# ---------------------------------------------------------------------------
from .calendar import arrivals, calendar, due_days, fall_due, work_due               # noqa: E402
from .census import census                                                # noqa: E402
from .deliberate import deliberate                                        # noqa: E402
from .encounter import encounter                                         # noqa: E402
from .matter import STEP_CALLS as MATTER_STEP_CALLS, matter              # noqa: E402
from .resolve import (_admits, _apply_write, _contest, _eligible, _fold,  # noqa: E402
                       _grade, _occasion_ids, _survives, resolve)
from .strife_cards import tell_strife                                     # noqa: E402
from .witness import keep_holders, settled_in, witness                                              # noqa: E402

SeasonDriver.calendar = calendar
SeasonDriver.arrivals, SeasonDriver.fall_due = arrivals, fall_due
SeasonDriver.matter = matter
SeasonDriver.deliberate = deliberate
SeasonDriver.resolve = resolve
# `SeasonDriver.encounter` IS `encounter.encounter` after this line, not a delegating stub.
SeasonDriver.encounter = encounter
SeasonDriver.tell_strife = tell_strife
SeasonDriver.witness = witness
SeasonDriver.keep_holders = keep_holders
SeasonDriver.census = census
# RESOLVE's own machinery, bound for the same reason: `_fold` reaches all three through `self`, and
# two source-scanning guards read `_apply_write`'s and `_fold`'s spans by name.
SeasonDriver._eligible = _eligible
# §E2's eligibility + `requires`, the ONE owner both the fold and the contest branch read.
SeasonDriver._admits = _admits
SeasonDriver._occasion_ids = _occasion_ids
SeasonDriver._fold = _fold
SeasonDriver._apply_write = _apply_write
# Extracted from `resolve()`'s own loop so `loop/encounter.py` shares both (§8) -- see their own
# docstrings in `resolve.py` for what each does and does not re-check.
SeasonDriver._survives = _survives
SeasonDriver._contest = _contest
# v9 FI-01 (`ED-FI-0009`): an inquiry's routed roll, the branch beside `_contest` in `resolve()`.
SeasonDriver._grade = _grade
