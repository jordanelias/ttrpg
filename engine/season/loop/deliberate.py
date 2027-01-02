"""`loop/deliberate.py` -- DELIBERATE -- a MAP, not a barrier. `04 §A.2`: owns **nothing**; calls `sense()`, builds a `View`, calls `choose` per person; reads a frozen `World`, **for `sense` only**; **token: none**.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.deliberate = deliberate`, so `SeasonDriver.deliberate` IS this
function and `inspect.getsource(SeasonDriver.deliberate)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **NO TOKEN, BY SIGNATURE (G2).** `SeasonDriver.season` hands every other step a `Token` minted
by `loop/driver.py::mint_token`; this one is called with none, so there is nothing here that
`World.write` would accept (it raises `NoToken` first). That is `04 §C.1`'s *"a MAP. No token
exists in this scope"*, and `tests/test_g2_token.py` holds it two ways: no `Token(` or
`mint_token(` in this module, and a run-time check that a DELIBERATE call leaves every `World`
store byte-identical -- by ANY route, not only through the gate.

⚠ **WHAT THE BODY DOES BEYOND THE §A.2 ROW** (*"owns nothing; calls `sense()`, builds a `View`, calls
`choose` per person; reads a frozen `World`, **for `sense` only**; token: none."*), recorded here
rather than left for a reader to find under a header that reads like conformance (`ED-IN-0206`):

- it sets `w.step` and `w._in_parallel_map` -- barrier bookkeeping, not a store -- and writes the
  DRIVER's own `self._spent` and each released `a.scene` / `a.id`, all on objects that are not `World`
  stores (the Scenes, with the acts they carry, are this step's RETURN -- `{scene id: Scene}`, `04` §C.1's
  map -- and enter the act store only at RESOLVE, which stores each Scene beside its acts: B09.16).

⚠ **`w._rehome()` AND `questions_for(w, p, since)` ARE NOT CALLED HERE (G2, `ED-IN-0206`).**
`_rehome()` mutates the tenure store during a barrier that owns nothing and holds no token, and
`questions_for` is a `world_q` read that is not `sense`. Read together, `04:115` (AX-4, one write
path), `04:155` (the driver owns the caches' lifetimes), `04:158` (this row), `04:154` (a decision
may read `Question[]`) and `04:976` (PART D row 41: DELIBERATE runs "on a projection built at
barrier 2") put both at the driver rather than licensing them here by amending the `04` row
(layer-conformance B4): the driver rehomes before the freeze -- MATTER is the last barrier before
the freeze, holds a token, and nothing between it and this step can create a Person, so every
Tenure read here is already homed -- and builds the per-person question projection
(`SeasonDriver._questions_at_barrier`), which this step receives as `questions`. See
`World._rehome`.
"""

from __future__ import annotations
from ..decision import standing_of
from ..decision.choose import BRINGS_KEY, at_stake
from ..gaps import InstrumentDefect
from ..state.carriers import Asked, Scene, Sensation, subject_of as _subject_of
from ..state.ids import H, draw_factory

from copy import deepcopy
from dataclasses import replace
from typing import Any, Callable, Optional
from .. import decision
from ..data.matrix import Step
from ..data.rosters import ABSENT_PREDICATE, APPROACH_KINDS, BIRTH_REFUSED, FACTION_BY_PROP, HEAD_SEATS, FOR_BIRTH_KEY, JOURNEY_VERBS, LETTER_ANSWER_KEY, SEASONS_OF_YEAR
from ..data.days import DRAFT, LATER, LETTERS, MET, NO, REPLY, SITTING, SMALL, TALK, WORK, WROTE, YES, after_work_on, season_days, span, stretch_days, take_days, ROAD
from ..data.verbs import DELIVERY_SOURCED, VERB_TABLE, act_key, opportunity_key, refusal_key, seems
from ..decision import aggregate_questions
from ..gaps import Forbidden, Ungraded
from ..queries import world_q
from ..queries.person_q import filed_alike, news_since
from ..seam.wrappers.sigma import believed_odds_query
from ..state.carriers import Act, Person, in_custody, interior_of
from ..state.world import World
from ..trace_log import TRACE
from .resolve import _canonical_order



# -- DELIBERATE -- a MAP, not a barrier (S26) ---------------------------
def deliberation_order(w: World) -> list[Person]:
    """The order DELIBERATE's per-person map visits persons: the store's own. NOTHING MAY DEPEND ON IT
    (`04` PART D row 41a; S51, the map is a WorkerThreadPool in the port), so the order is named once, here,
    for the permutation falsifier to vary (v10 REM-31). No result may hang on it, so `deliberate` asks a host's seated persons ahead of it (v19 MEANWHILE)."""
    return list(w.persons.values())


def deliberate(self, choose: Callable[..., list[Act]], question: Any,
               questions: dict) -> dict:
    w = self.w
    if not w.frozen:
        raise Forbidden("DELIBERATE entered on an unfrozen world", "S26.2",
                        law="S26.2 -- the world is FROZEN from the end of MATTER to the start of RESOLVE. THIS IS WHAT MAKES THE MAP SAFE TO PARALLELISE")
    w.step = Step.DELIBERATE
    TRACE.step("DELIBERATE", "enter")
    # ⚠ `w._rehome()` IS NOT CALLED HERE (G2, ED-IN-0206): `person_side_eligible` and
    # `questions_for` read `p.tenures` DIRECTLY (`budget` reads none since B43.01), so a Tenure added before its subject existed must be
    # homed before any person-side read -- but the repair is a store mutation and this step owns no
    # store (04:158). MATTER runs it before the freeze (04:155). See the module docstring.
    # B09.16 (`04` §C.1: `scenes = deliberate(frozen)` is a MAP): the Scenes released this lap, `{scene id: Scene}` in
    # release order -- RETURNED, and stored nowhere. RESOLVE, which holds the ACTS token, stores each (`ActStore.add_scene`).
    released_scenes: dict = {}
    k_view = w.fixtures.get("view_k")
    # `scene_budget` is the BASE a person's own budget starts from, before `H-70`'s condition/leg
    # modifiers -- `H-10`'s declared `site:`. The number of laps in a season is a different fixture,
    # `season_laps`, read by `driver.py::season`. `written_budget` is the second five (v17 M.C).
    k_budget = w.fixtures.get("scene_budget")
    q_rule = w.fixtures.get("question_aggregation_rule")
    k_written = w.fixtures.get("written_budget")
    k_small = w.fixtures.get("small_meetings")
    first, last = stretch_days(w.fixtures, self.lap)
    end = season_days(w.fixtures)
    letters = world_q.letters_sent(w)
    promised = world_q.booked_days(w)       # v17 M.D3: the days each has given to a meeting not yet held, this season's and the next's
    deciders: dict = {}                     # `{person: (the copy `decision/` was handed, his View)}`: what an answer below is asked of
    departs: set = set()                    # the scenes in which somebody sets out on a road
    spread: dict = {}                       # `{scene id: the days it takes}`
    w._in_parallel_map = True       # S51: WorkerThreadPool over persons. The one that pays.
    # v10 REM-31 (`04` PART D row 41a): `choose` -- and through it a PLAYABLE host's own callback, which may
    # block for its player's person (`harness/play_surface.py`) -- runs INSIDE this map. The map is a map only if
    # what it returns does not depend on the order it visits persons, so the visit order is one named function
    # and the permutation falsifier varies it (`tests/test_rem31_grid_suspension.py`: the `Scene` set and the
    # season hash identical under a shuffle, PLAYABLE on and off; a callback writing shared state reds it).
    def ask_one(p: Person) -> None:
        # v17 M.D6: the sittings he will be at. Those three days are promised; one that opens in this stretch is dated and packed below, on its own day.
        courts = world_q.courts_of(w, p)
        riding = p.under_way is not None and p.under_way.place is None
        sits = [(did, when) for did, when in courts if (w.tick, first) <= when <= (w.tick, last)]
        if riding and not sits:
            return                              # v17 M.D1: he is on the road: he is asked again when it is done, or before, for what he will do at a court he arrives in time for
        if courts:
            promised.setdefault(p.id, set()).update((season, day + n) for _did, (season, day) in courts for n in range(world_q.COURT_DAYS))
            # What sits in this stretch is his day's work from now: a sitting that runs into the next stretch is not given back when that one opens.
            self._busy.setdefault(p.id, set()).update(day + n for _did, (_season, day) in sits for n in range(world_q.COURT_DAYS))
        s = sense(p, w)                         # a Sensation, per S26's signature
        # §F1 / `H-04`. The four question sources are computed at the barrier, from the loop's own
        # output.
        # An explicit `question` still overrides, so a probe can name the q it is testing.
        # ⚠ `U2`: SINCE THIS PERSON LAST DELIBERATED, not since last season. `None` on their first
        # deliberation of the season means `(tick - 1, 0)`, which is the pre-tick reading exactly.
        # ⚠ READ FROM THE PROJECTION, NOT COMPUTED HERE: the driver builds
        # `questions_for(w, p, since)` for every person at barrier 2 (`04:976`, PART D row 41) and
        # passes it in; a decision may read `Question[]` (`04:154`), not the World (`04:158`).
        qs = questions[p.id]
        # `H-54`, DECLARED: `question_sources` is ORDERED, so taking `qs[0]` would silently rule that
        # A DATE ALWAYS BEATS A NEED, which decides what every NPC does first. The rule is data;
        # `first` is the incumbent kept as the sweep's control.
        q_p = question if question is not None else aggregate_questions(qs, q_rule)
        # CR-17: THE BELIEVED-ODDS QUERY on his View (`View.odds`), bound to him (`believed_odds_query(w, p)`):
        # `believed_chance` is read-only and reads only the asker's own record (mode (b) of `odds_of`) beside the
        # act's shape, so the chooser holds a callable answering for its holder and never the store (AX-2), and
        # `choose` keeps its four parameters. Whether it is ASKED is `Fixtures.odds_weighting`'s
        # (`decision/choose.py::odds_weight`); at `none` nothing calls it and the closure costs a lambda.
        # B4, NAMED AT THE SITE (`layer-conformance`): `04` §C.11's "split that holds is on what is shown" decides this
        # symbol in two rows. "what the person holds | `AX-2`, absolutely. The `View` is `ClaimId[]`; nothing is added and
        # no resolver-side Query becomes visible" -- and "why what they hold says what it says | not information about
        # the world. It is the derivation of a value the character already has, and displaying it adds no world truth".
        # §A.2's `loop/deliberate` row adds "frozen `World`, for `sense` only". A believed chance is the arithmetic of
        # the pool and the capability claims he holds (`believed_input`), the second row's case; its act-shape reads
        # (`sides_of`, which reaches `world_q.place_of`: its docstring says it may not be called from `decision/`, and it is
        # called from the host-made query, not from `decision/`'s own code; `person_subject`) and his own-acts `practice`
        # addend are the departure, declared in `sigma.odds_of`.
        # PICKED: the second row governs, as a host-made query on the View bound to its holder. Grade: CONVENTION (no
        # scan sees a callable on a View; `test_season_shape.py`'s AX-2 scans match the token `World` only), columns
        # read: §A.2's `decision/` and `loop/deliberate` may-read cells, §C.11's two rows. The code-side alternative
        # (a per-person projection at barrier 2) would enumerate candidates before the chooser forms them.
        # [ASSUMPTION; medium; revert: `odds_weighting` -> `none`, one re-pin (H-248)]
        # B03.58 (`04` §B.2 row 2, §C.3): WHAT `decision/` IS HANDED OF THE PERSON IS A FROZEN COPY, built once here --
        # `assemble`, `budget` and `choose` get `me`, never the stored `Person`, so a callback (a playable host's
        # own) cannot assign to the interior's own fields or into its mappings and reach the person it decides for;
        # `ledger`, `tenures` and `stance` share the LIVE carriers, so a write THROUGH them lands on the store. `sense`, `believed_odds_query` and the act-actor check
        # below keep `p`: they are the host's, not `decision/`'s.
        me = interior_of(p, w.tick, w.fixtures.claim_decay())
        filed_alike(me.ledger, p.ledger)
        # B38.74 (`30_GO_F` instruction 1): what the surfaces read, computed here beside the odds query (the World half) and handed to `assemble`:
        # the strands his ledger holds, `(year, season_of_year)` (`year = tick // len(SEASONS_OF_YEAR)`, `season_term`'s and `season_spell`'s reading),
        # and the head seats. None is read by `choose`.
        # B38.75: `strand_facts` beside `strands`, what `StoryRow` and the marker read of them that needs the containment tree (concluded as he reads it, a realm rung, a rung's capacity).
        # B4, NAMED AT THE SITE (`layer-conformance`): `04` §C.11 says "The `View` is `ClaimId[]`; nothing is added and no resolver-side Query becomes visible" (`04_CODE_ARCHITECTURE.md:454`, :865),
        # and `strands` and `strand_facts` are added to it, resolver-side readings (`flows_known`, `strand_facts_known`) handed down as plain values. The departure is the same one `odds` declares above.
        # PICKED: `strands` and `strand_facts` ride the View, computed here from his OWN ledger and the containment tree (a realm placement, a rung's capacity; no World reaches `decision/`), beside `odds`.
        # Grade: CONVENTION (no scan sees a plain value on a View; `test_season_shape.py`'s AX-2 scans match the token `World` only), columns read: §A.2's `decision/` and `loop/deliberate` may-read cells, §C.11's
        # two rows. The code-side alternative (a per-person projection at barrier 2) would read the same ledger and tree, and would add a second place a strand is built.
        # [ASSUMPTION; medium; revert: drop the two slots and the surfaces that read them, no re-pin: `choose` reads neither]
        rd = world_q._StrifeReading(w)
        strands = world_q.flows_known(w, p, rd)
        v = decision.assemble(me, q_p, k_view, questions=qs, odds=believed_odds_query(w, p),
                              strands=strands,
                              calendar=(w.tick // len(SEASONS_OF_YEAR), world_q.season_of_year(w)),
                              head_seats=HEAD_SEATS,
                              strand_facts=world_q.strand_facts_known(w, p, strands, rd))
        # S26.3: the PERSON asks their own budget. `choose` receives the QUERY, not the answer.
        # ⚠ `U2`: THE REMAINDER, NOT THE WHOLE. His counts are the SEASON's and the season is several stretches, so what a person has left is what he was given less
        # what he has spent. v17 M.C: beside them, his days -- the first he has free, and where the stretch and the season end (`decision/budget.py::Allowance`).
        # B4, NAMED AT THE SITE (`layer-conformance`): how an act reaches is a World reading (`world_q.reach_query`: who stands where, who is under whom), handed to the person as a
        # query bound to him, `View.odds`' departure and for its reason: `decision/` names no World.
        reach = world_q.reach_query(w, p, letters, sits)
        # v17 M.D3: a meeting put off to a later day is his already: he does not set out for it again, and it holds back one of his five until it is held.
        due = [bk for bk in w.booked if bk["asker"] == p.id]
        # What is written in it is held back the same way, from his written pieces; and a court he called is one of his five meetings (M.D6, X6).
        kept = [Scene("", p.id, bk["acts"]) for bk in due if bk["season"] == w.tick]
        held_back = {MET: sum(sc.met for sc in kept) + world_q.courts_called(w, p.id), TALK: sum(sc.talk for sc in kept), WROTE: sum(sc.wrote for sc in kept)}
        court = None if riding else world_q.leaves_for_court(w, p, courts)
        held = world_q.held_until(w, p)
        for season, day in sorted(promised.get(p.id, ())):          # a day promised in it makes the work that much longer (`loop/calendar.py::work_due`)
            held += bool(held) and season == w.tick and day <= held
        doing = [p.under_way.act] if held else []       # v17 M.D8: what he is in the middle of is an opportunity taken, though nothing has come of it yet
        taken = (self._realised.get(p.id) or set()) | {opportunity_key(a.verb, _subject_of(a), a.payload) for a in (*doing, *(x for bk in due for x in bk["acts"]))}
        closed = _closed_by_refusal(p, self._refused.get(p.id))
        if court is not None:                   # he may have ridden there once already this season
            ridden = {opportunity_key(verb, court, {"subject": court, "to": court}) for verb in JOURNEY_VERBS}
            taken, closed = taken - ridden, {k for k in closed if k[0] not in ridden}
        deciders[p.id] = me, v
        if self._follow is not None and self._follow(p.id) is not None:
            self._minds[p.id] = v.questions          # FIELDWORK: what was on a player's mind as they chose, which is what they may raise on a visit
        # HIS OWN CALENDAR: the days from here to the season's end he has nothing on. What he packs is counted on these alone, as if the days he has promised were not there, so a long
        # thing goes on around a meeting.
        to_their_own = court is not None and any(w.dates[did].get("caller") == p.id for did, _when in courts)       # they set out to a court they called on the first day, whatever they had agreed to since
        gone = self._busy.get(p.id, set()) | (set() if to_their_own else {day for season, day in promised.get(p.id, ()) if season == w.tick})
        open_days = [day for day in range(first, end + 1) if day not in gone]
        free = open_days[0] if open_days else end + 1
        here = sum(1 for day in open_days if day <= last)
        held = free - 1 + sum(1 for day in open_days if day <= held) + max(0, held - end) if held else 0        # the same count of days: along his open ones
        ask_budget = lambda p=p, me=me, v=v, reach=reach, taken=taken, closed=closed, free=free, here=here, held=held, n_open=len(open_days), held_back=held_back, court=court, riding=riding, named=bool(world_q.days_named(w, p.id)): decision.Allowance(
            max(0, decision.budget(me, v, k_budget, w.fixtures) - self._spent.get((p.id, MET), 0) - held_back[MET]),
            wrote=max(0, decision.budget(me, v, k_written, w.fixtures) - self._spent.get((p.id, WROTE), 0) - held_back[WROTE]),
            talks=max(0, decision.budget(me, v, k_small, w.fixtures) - self._spent.get((p.id, TALK), 0) - held_back[TALK]),
            day=free, last=free + here - 1, end=free + n_open - 1, held=held, reach=reach, court=court, away=riding, named=named, done=lambda verb, payload, via: _spent_opportunity(verb, payload, via, taken, closed))
        b = ask_budget()
        # -------------------------------------------------------------------
        # `U2`: EVERYONE IS ASKED TO CHOOSE ONCE A STRETCH, AND NO PLAN IS STORED: what `choose` returns is what he does in it, and the next stretch asks again over what he then
        # reads. Someone with both fives spent and no day free is asked too: an order spends neither.
        # -------------------------------------------------------------------
        scenes: list = []
        produced = choose(me, v, s, ask_budget)
        # `W17`. THE BUDGETED UNIT IS THE SCENE (Jordan, 2026-09-02), so the bound below
        # counts scenes and the interaction bound is a SEPARATE check. A bare `Act` is one
        # scene carrying one interaction -- which is exactly the pre-ruling semantics, so
        # every caller that returns Acts keeps its meaning and the change is additive.
        chosen = as_scenes(produced, p.id, w)
        # ⚠⚠ **BOTH CALLER-CONTRACT CHECKS ARE ON WHAT `choose` RETURNED.** They ask *did `choose` return
        # more than it was given*, which is a question about a RETURN VALUE, so they belong where
        # the return happens. Outside it they would re-examine the QUEUE every lap against a
        # remainder that had since shrunk, and a person holding one unreleased scene with a
        # remainder of 0 would be accused of "returning 1 scene against a budget of 0" -- about
        # a call made three laps earlier that was lawful when made. The release loop below
        # asks only for days.
        #
        # ⚠⚠ **AND THEY READ `chosen`, WHAT `choose` RETURNED, NOT THE FILTERED QUEUE.** A
        # `choose` returning ten scenes against a remainder of three would PASS whenever
        # `_drop_what_was_already_done` happened to drop seven -- the S26.3 guard unable to
        # observe the caller-contract violation it exists to exclude (§0.1 pt 2). The filter
        # rewrites `sc.acts` in place, so an interaction check after it would read two on a scene
        # that carried five, and the `Forbidden` message would misstate what the person returned.
        # The filter runs AFTER both, on a return already judged.
        answered: set = set()
        begun: set = set()
        reached: dict = {}                      # `id(act)` -> how it reaches: what the scene's days are counted from, once the filter below has said which acts are left in it
        for sc in chosen:
            drafted: set = set()                # FORGERY: the papers forged in this scene
            for a in sc.acts:                   # stamped here for every caller, the packer's own included: one reading, no caller's word for it
                r = after_work_on(decision.first_reply(reach(a.verb, a.payload, a.via), _subject_of(a), answered), _subject_of(a), begun)
                if a.verb in DELIVERY_SOURCED and _subject_of(a) in drafted:
                    r = r._replace(form=SMALL, days=0)       # FORGERY: the paper just forged, slipped to someone standing here: no meeting, no day
                if r.form == DRAFT:
                    drafted.add(f"rec:{a.id}")
                a.form, a.sent_to = r.form, r.other if r.form in LETTERS else None
                reached[id(a)] = r
                if r.form == REPLY:
                    answered.add((r.other, _subject_of(a)))
                if r.form == WORK:
                    begun.add(_subject_of(a))
        met, wrote, talk = sum(sc.met for sc in chosen), sum(sc.wrote for sc in chosen), sum(sc.talk for sc in chosen)
        # S26.3: the engine does NOT truncate. Any cap applied here would be AN ENGINE
        # DECIDING A PERSON'S OPTIONS, which is L1. Over-budget is the CALLER'S defect.
        if met > b or wrote > b.wrote or talk > b.talks:
            raise Forbidden(
                f"{p.id} returned {len(chosen)} scenes, {met} of the five, {talk} small meetings and {wrote} written pieces, against a budget of "
                f"{int(b)}, {b.talks} and {b.wrote}", "S26.3",
                needs="`choose` is bounded by budget(person, view) -- the PERSON chooses what to leave undone",
                law="S26.3, re-stated in scenes per Jordan's 2026-09-02 ruling -- at one scene NOBODY EVER CHOOSES WHAT TO LEAVE UNDONE; the budget exists to create triage. An engine that silently discards the tail has made the choice itself")
        # ⚠ A SEPARATE FAILURE, DELIBERATELY. `PLAN.md` `W17` item 3: the two propositions are
        # "a person returned more SCENES than `budget` allows" and "a scene carried more
        # interactions than the swept bound". Folding them into one check would make the
        # ruling's whole distinction unobservable.
        cap = w.fixtures.get("interactions_per_scene")
        # ⚠ THE BOUND COUNTS SLOTS, NOT ACTS (CP-T01-05): an act at effort `e` fills `1 + e` of the
        # scene's interactions (`Scene.slots`), so one effort-2 act plus one more is 4 against a cap of 3.
        # With every effort 0 (the shipped chooser) `slots` is `len(sc.acts)` and this is the check it was.
        for sc in (chosen if cap is not None else ()):
            if sc.slots > cap and not sc.visit:      # ED-FI-0059: a visit holds the town
                # ⚠ `Ungraded`, NOT `Forbidden`. `Forbidden`'s own docstring is "a law
                # forbids what the case requires", and this bound is a SWEPT HARNESS
                # DEFAULT that Jordan explicitly did not rule. Filing it as `Forbidden`
                # put a fixture's refusal in the column `PROBES.md` reports as "raised BY
                # THE SHAPE ITSELF", i.e. charged a harness choice to the design. This
                # file already uses `Ungraded` for exactly that polarity on numbers.
                raise Ungraded(
                    f"scene {sc.id} carries {sc.slots} interactions against a bound "
                    f"of {cap}", "S26.3",
                    needs="a scene carries 1-3 verb applications; the bound is swept, not constant",
                    law="`H-76`, `assumption`. `player_agency_v30.md` §6.3 -- 'A scene contains 1-3 mechanical interactions' -- which is CANONICAL but pre-#337, so under CLAUDE.md §0.05 it is REFERENCE and this is a swept default, not a rule of the design. Jordan ruled the UNIT and the NUMBER of scenes; he did not rule this")
        scenes = _drop_what_was_already_done(chosen, taken, closed)
        for sc in scenes:
            sc.days = decision.days_taken(sc.acts, [reached[id(a)] for a in sc.acts])
        self._deliberated_at[p.id] = (w.tick, self.day)
        # ⚠ THE TRACE IS PER-SCENE, AND THE UNITS MUST NOT BE MIXED: `b` is a SCENE budget, and
        # enumerating the FLATTENED interactions against it would publish `budget_left=-10` for a
        # lawful season. A name is where the next reader learns what a number counts, and so is a
        # unit. `scene_left` is scenes; `interaction` is the position inside the scene.
        # -------------------------------------------------------------------
        # v17 M.C: THE RELEASE. Each scene takes his first free day, in the order he chose them (what is written takes none and is dated that day). One that would begin after
        # this stretch is not kept: he is asked again. One that would run past the season's end is not begun, but for long work, which holds
        # him where he is until it is done; what cannot be done beside it waits (M.D8, `data/days.py::take_days`).
        # -------------------------------------------------------------------
        produced = []
        day, held = b.day, b.held               # counted along `open_days`, whose first is `free`
        away = riding
        walked: set = set()                     # ED-IN-0630: the days a walk inside a town is already dated on
        for n_kept, sc in enumerate(scenes):
            sitting = next((on for a in sc.acts if a.form == SITTING and not reached[id(a)].days and (on := world_q.court_day(w, _subject_of(a), sits)) is not None), None)
            if away and sitting is None:
                continue                        # what is at the far end he does not know yet, but for a court he is called to: nothing else follows a journey in the stretch
            leaves = any(reached[id(a)].leaves for a in sc.acts)
            work = any(a.form == WORK for a in sc.acts)
            walks = any(reached[id(a)].walks for a in sc.acts)
            at, then, holds = take_days(day, held, sc.days, WORK if work else "", all(reached[id(a)].beside for a in sc.acts), walks)
            if (sc.days or walks) and (at > b.last or (not (work or leaves) and at + sc.days - 1 > b.end)):
                continue
            if walks:
                if at in walked:
                    continue                    # two walks of one day would fold in no order of their own: the later waits to be chosen again
                walked.add(at)
            day, held, n = then, holds, at - free
            sc.day = open_days[n] if at <= b.last else last
            if sitting is not None:
                sc.day, sc.days = sitting, world_q.COURT_DAYS        # on the first of the days he had promised it
            if self.lap:
                _qualify_by_day(sc, n_kept, w)
            if sc.days and sitting is None:
                spread[sc.id] = (sc.day,) if work or leaves else tuple(open_days[n:n + sc.days])       # work holds him past its first day and gives none away: those may be asked of him; a road takes its own (`Person.under_way`)
                self._busy.setdefault(p.id, set()).update(spread[sc.id])
            for form, n in sc.spends.items():
                self._spent[p.id, form] = self._spent.get((p.id, form), 0) + n     # `SeasonDriver.season` gives it back where the rules turned the scene away (X2)
            # ⚠ THE RELEASE RECORDS WHAT WAS *ATTEMPTED*; `season()` PROMOTES ONLY WHAT WAS
            # *REALISED*. See `_drop_what_was_already_done` and `SeasonDriver.season` for why a
            # refused attempt must not bar its own retry.
            # ⚠ THE SCENE IS RETURNED AND THE ACT IS STAMPED WITH IT. The fold needs to ask what occasioned an
            # act, and nothing else in the loop knows. Without this the Scene is built, carries its occasion,
            # and is dropped one line later — which is what `N3` measured as *an act never cites its question*.
            # B09.16: THIS STEP STORES NOTHING (it holds no token, `04` §A.2); the map below is what it hands
            # RESOLVE, which keeps each Scene beside the acts it appends (`World.acts.scene_of`).
            released_scenes[sc.id] = sc
            if leaves:
                departs.add(sc.id)
            for n, a in enumerate(sc.acts):
                TRACE.scene_act(p.id, a.verb, int(b), n + 1, len(sc.acts))
                a.scene = sc.id
                a.day = sc.day
                produced.append(a)
            away = away or leaves
        for a in produced:
            # L1 -- THE PERSON IS THE ONLY ACTOR. `Act.actor` is a bare id, so without this check
            # `Act("x", "the_church", "excommunicate")` would reach `resolve` intact and A6's and F3's
            # "'The Church excommunicates' IS NOT SPELLABLE" would be FALSE. It is unspellable only at
            # the cost of this check.
            if a.actor != p.id:
                raise Forbidden(
                    f"an Act returned by {p.id}'s choose() carries actor '{a.actor}'",
                    "S3-L1", needs="a named person, and the person deciding is that person",
                    law="L1 -- NO INSTITUTION ACTS, NO FACTION ACTS, NO THRESHOLD ACTS. An institution acts BY A NAMED PERSON AT A VENUE. Without this check the id is a free string and the law is a convention")

    # v19 MEANWHILE (D11 step 1): THE SEATED ARE ASKED FIRST, AND A HOST MAY HAVE EVERYONE ELSE CHOOSE WHILE ONE OF THEM IS STILL DECIDING (`self.meanwhile`, called from
    # inside their `choose`: `harness/play_surface.py::serve`). The map reads a frozen world and writes each person's own keys, so the order moves nothing; the Scenes are
    # put back in the persons' own order below. `others` is one iterator, so nobody is asked twice.
    order = deliberation_order(w)
    others = iter([p for p in order if p.id not in self.seats])

    def ask_others() -> None:
        for p in others:
            ask_one(p)

    with w.reading():                   # everyone asks the same places, seats, ties and public rooms of a world nobody writes in
        self.meanwhile = ask_others
        for p in order:
            if p.id in self.seats:
                ask_one(p)
        self.meanwhile = None
        ask_others()
    nth = {p.id: n for n, p in enumerate(order)}
    released_scenes = dict(sorted(released_scenes.items(), key=lambda kv: nth[kv[1].actor]))
    w._in_parallel_map = False
    _settle_approaches(self, released_scenes, spread, departs, deciders, promised, last,
                       getattr(choose, "answer", None) or (lambda p, v, act: decision.answer_request(p, v, act, w.fixtures, draw_factory(w.world_seed, lambda: w.tick))),
                       self._for_birth)
    _say_before_they_go(self, released_scenes, departs)
    TRACE.step("DELIBERATE", "leave")
    return released_scenes


def _departures(scenes: dict, departs: set) -> dict:
    """`{person: the first day of this stretch they set out on}`: after it they cannot be met here, and can go to nobody here."""
    leaves: dict = {}
    for sc in scenes.values():
        if sc.id in departs:
            leaves[sc.actor] = min(sc.day, leaves.get(sc.actor, sc.day))
    return leaves


def _changes_places(w, scenes: dict, leaves: dict, sc, day: int):
    """THE TELLER'S OWN SCENE A LATE TELLING MAY CHANGE PLACES WITH, the latest on `day` or before, or `None`: one day each, no meeting somebody gave a day to, no day of its own (a sitting, a
    journey, long work), nothing in either naming the other's act, and nobody it is done to gone by the later day."""
    if sc.days != 1:
        return None
    mine = {a.id for a in sc.acts}
    for other in sorted((s for s in scenes.values() if s.actor == sc.actor and s is not sc and s.days == 1 and s.day <= day and s.asked is None), key=lambda s: (-s.day, s.id)):
        theirs = {a.id for a in other.acts}
        if any(a.form in (SITTING, ROAD, WORK) for a in other.acts) or _names(other.acts, mine) or _names(sc.acts, theirs):
            continue
        if any(leaves.get(v, sc.day) < sc.day for a in other.acts if isinstance(a.payload, dict) for v in a.payload.values() if isinstance(v, str) and v in w.persons):
            continue
        return other
    return None


def _names(acts: list, ids: set) -> bool:
    """Whether any of `acts` names, in its payload, one of the acts `ids` or the paper it makes."""
    return any(isinstance(v, str) and any(v == i or v.endswith(f":{i}") for i in ids) for a in acts if isinstance(a.payload, dict) for v in a.payload.values())


def _say_before_they_go(self, scenes: dict, departs: set) -> None:
    """v19: PEOPLE SPEAK BEFORE SOMEBODY GOES. Where a telling is set for after the day its hearer, who stands with the teller, sets out, it is said on that day instead, or on the teller's own
    last day here where that is sooner; a journey folds after everything else of its day (`_canonical_order`). Only the day changes: not whom, what or whether, and nothing is chosen or drawn.
    A scene of tellings alone is moved: one that takes no day of its own always, one that takes days only where the teller has none of those days taken."""
    w = self.w
    leaves = _departures(scenes, departs)
    for sc in scenes.values():
        if sc.asked is not None or not sc.acts or any(seems(a.verb) != "tell" or not isinstance(a.payload, dict) for a in sc.acts):
            continue
        hearers = [h for a in sc.acts if (h := a.payload.get("to")) in leaves and world_q.place_of(w, h) is not None and world_q.place_of(w, h) == world_q.place_of(w, sc.actor)]
        if not hearers:
            continue
        day = min([leaves[h] for h in hearers] + ([leaves[sc.actor]] if sc.actor in leaves else []))
        if day >= sc.day:
            continue
        if sc.days:
            wanted = set(range(day, day + sc.days))
            if wanted & self._busy.get(sc.actor, set()) - set(range(sc.day, sc.day + sc.days)):
                if (other := _changes_places(w, scenes, leaves, sc, day)) is not None:      # no free day by then: it changes places with their own business of an earlier one
                    for scene, on in ((other, sc.day), (sc, other.day)):
                        scene.day = on
                        for a in scene.acts:
                            a.day = on
                continue                # else it stays, and is refused as it would be
            self._busy[sc.actor] = (self._busy.get(sc.actor, set()) - set(range(sc.day, sc.day + sc.days))) | wanted
        sc.day = day
        for a in sc.acts:
            a.day = day


def _as_heard(self, sc: Any, lead: Act, who: str, decider: tuple) -> Act:
    """WHAT `who` IS TOLD SOMEBODY HAS COME FOR: of all `sc` would do with them, what matters most to them (`choose.at_stake`), else `lead`, the first. A copy: another person's act is not a callback's to write on, a lie comes as news, and a paper of
    terms its maker brings is said to be on those terms (`BRINGS_KEY`)."""
    w = self.w

    def heard(a: Act) -> Act:
        out = replace(deepcopy(a), verb=seems(a.verb))
        if world_q.hands_own_terms(w, a) and (terms := w.records[a.payload["subject"]].subject_matter.get("terms")) is not None:
            out.payload[BRINGS_KEY] = terms
        return out
    return max((heard(a) for a in (lead, *(x for x in sc.acts if x is not lead and world_q.approached(w, x) == who))), key=lambda a: at_stake(*decider, a, w.fixtures)[1])


def _settle_approaches(self, scenes: dict, spread: dict, departs: set, deciders: dict, promised: dict, last: int, answer: Callable, for_birth: Optional[Callable] = None) -> None:
    """v17 M.D3: EVERYONE HAS CHOSEN; NOW EACH PERSON SOMEBODY MEANS TO MEET SAYS WHETHER THEY WILL GIVE THE DAY, on the same frozen world, before anything is folded.

    The approaches are taken in the fold's own order (`_canonical_order`: the day first), which does not depend on the order people are stored in; two callers may want one day, so it
    cannot be settled person by person. `answer(person, view, act)` is the chooser's second entry (`boot/chooser.py`), asked with what that person decided on. What was said is left on
    the Scene (`Scene.asked`) and in the days each has something on (`_busy`); RESOLVE carries it out and decides nothing.
    ⚠ `04` §A.2 gives this step the frozen World "for `sense` only"; who stands with whom and what is booked are read here, as `reach_query` is above (CONVENTION, the same departure)."""
    w = self.w
    leaves = _departures(scenes, departs)
    approach: dict = {}                     # lead act id -> (its Scene, whom it asks)
    for sc in scenes.values():
        if sc.visit:            # ED-FI-0059: each of them is asked, over the first thing that would take a meeting with them; a no, or another day, is theirs alone and the visit goes on
            first: dict = {}
            for a in _canonical_order(w, sc.acts) if sc.id in spread else ():
                who = world_q.approached(w, a)
                if who in deciders and not w.persons[who].is_cohort and first.setdefault(who, a) is a:
                    approach[a.id] = sc, a, who
            continue
        lead = next((a for a in sc.acts if a.form == MET), None)
        forced = any(a.verb in VERB_TABLE and VERB_TABLE[a.verb].how == "force" for a in sc.acts)       # nobody is asked for a day somebody means to take by force
        who = world_q.approached(w, lead) if lead is not None and not forced and sc.id in spread and sc.day <= leaves.get(sc.actor, sc.day) else None
        if who is not None:
            approach[lead.id] = sc, lead, who
    # v19 JOINING: A HOUSE ASKED BY LETTER, OR BY ANY ACT NO MEETING WAS MADE FOR (above: a second act of a scene, or a lead nobody is approached over, as in a scene that takes something by force), ANSWERS AS IT DOES FACE TO FACE, with the same reading (`answer_request`), taken on the day of writing; the news goes by the post.
    # One not choosing this stretch is answered for by the same reading. [ASSUMPTION; medium; Jordan to correct: answered the day it is written, not the day it arrives.]
    # ED-FA-0141: and so does whoever is offered a post by letter, for a post is taken and not put upon anyone.
    for a in _canonical_order(w, [x for sc in scenes.values() for x in sc.acts if x.verb in ("commit", "confer") and x.id not in approach]):
        who = a.payload.get("to") if isinstance(a.payload, dict) else None
        prop = a.payload.get("subject") if who in self.w.persons else None
        if a.verb == "confer":
            if prop not in w.offices or who == a.actor or not world_q.may_sit(w, who):
                continue
        elif prop not in FACTION_BY_PROP or any(t.kind == "commit" and t.live and t.object == prop for t in self.w.persons[a.actor].tenures):
            continue                        # only a joining is asked of them
        asked = replace(deepcopy(a), verb=seems(a.verb))
        said = (answer(*deciders[who], asked) if who in deciders
                else decision.answer_request(interior_of(self.w.persons[who], self.w.tick, self.w.fixtures.claim_decay()), None, asked, self.w.fixtures))
        if said not in (YES, NO, LATER):
            raise InstrumentDefect(f"{who} was written to and the answer was {said!r}, which is none of {(YES, NO, LATER)}")
        if said != YES:
            if said == NO and for_birth is not None and for_birth(deciders[who][0] if who in deciders else interior_of(self.w.persons[who], self.w.tick, self.w.fixtures.claim_decay()), asked):
                a.payload[FOR_BIRTH_KEY] = True
            a.payload[LETTER_ANSWER_KEY] = said        # in place: the log knows a chosen act by this very dict (`harness/interactions.py`)
    if not approach:
        return
    requests, births = [], set()      # those whose no was for the asker's birth (ED-FA-0176)
    for a in _canonical_order(w, [lead for _sc, lead, _who in approach.values()]):
        sc, _lead, who = approach[a.id]
        said = answer(*deciders[who], asked := _as_heard(self, sc, a, who, deciders[who]))
        if said not in (YES, NO, LATER):
            raise InstrumentDefect(f"{who} was asked for a day and the answer was {said!r}, which is none of {(YES, NO, LATER)}")
        if said == NO and for_birth is not None and for_birth(deciders[who][0], asked):
            births.add((sc.id, who))
        if sc.visit and said == YES:
            continue                    # a visitor calls on them where they are, and neither's day is another's [ASSUMPTION; Jordan to correct]
        requests.append(decision.Request((sc.id, who) if sc.visit else sc.id, a.actor, who, spread[sc.id], said, w.persons[who].is_cohort, world_q.callers_heard(w, who)))
    taken = {pid: {(w.tick, day) for day in self._busy.get(pid, ())} | set(promised.get(pid, ()))
             for r in requests for pid in (r.asker, r.asked)}
    sat = {pid: {day for day in self._busy.get(pid, ()) if (w.tick, day) in promised.get(pid, ())} for pid in taken}       # the days of a court that sits in this stretch: his day's work already
    # No meeting is moved past the day one of them sets out.
    after = {pid: {(w.tick, day) for day in range(leaves[pid] + 1, last + 1)} for pid in taken if pid in leaves}
    for pid, days in after.items():
        after[pid] = days - taken[pid]
        taken[pid] |= days
    callers = {(who, (w.tick, day)): n for (who, day), n in self._heard.items()}      # how many each hears already, on a day given or promised
    for b in w.booked:
        for day in span((b["season"], b["day"]), b["days"]):
            if (w.tick, leaves.get(b["asked"], last)) < day <= (w.tick, last):
                continue                    # they will have set out: it is no day for another caller
            callers[b["asked"], day] = callers.get((b["asked"], day), 0) + 1
    settled = decision.settle_requests(requests, taken, w.fixtures, w.tick, last, callers)
    # A day promised is not kept here: it is the booking's (`booked_days`), and there is none where the one asking does not live to ask.
    for r in requests:
        said, when = settled[r.scene]
        if said == LATER:
            for pid in (r.asker, r.asked):
                promised.setdefault(pid, set()).update(span(when, len(r.days)))
        elif said == YES and not r.many:
            for day in r.days if when[1] == r.days[0] else range(when[1], when[1] + len(r.days)):
                self._heard[r.asked, day] = self._heard.get((r.asked, day), 0) + 1
    for pid, days in taken.items():
        booked = {day for day in promised.get(pid, ()) if (pid, day[1]) not in self._heard}        # a day somebody has been given besides is theirs whatever becomes of the promise
        self._busy[pid] = {day for season, day in days - after.get(pid, set()) - booked if season == w.tick} | sat[pid]
    for r in requests:
        said, when = settled[r.scene]
        if r.scene not in scenes:       # one of those a visitor called on: theirs alone is put off, and the rest of the visit goes on
            sc = scenes[r.scene[0]]
            sc.noes[r.asked] = Asked(r.asked, said, when, len(r.days), world_q.gathered(w, world_q.place_of(w, r.asker)),
                                     tuple(a for a in sc.acts if world_q.other_party(w, a.verb, a.payload) == r.asked) if said == LATER else (), (sc.id, r.asked) in births)
            continue
        sc = scenes[r.scene]
        sc.asked = Asked(r.asked, said, when, len(r.days), world_q.gathered(w, world_q.place_of(w, r.asker)), tuple(sc.acts) if said == LATER else (), (sc.id, r.asked) in births)
        if said == YES:
            sc.day = when[1]
        else:                               # nothing has happened but the asking, which took the day
            spent = sc.spends
            sc.acts, sc.days = [next(a for a in sc.acts if a.form == MET)], 1
            for form in {*spent, *sc.spends}:       # what was to be done beside the asking was not done, and without it a scene may be a small meeting again
                self._spent[sc.actor, form] = self._spent.get((sc.actor, form), 0) - spent.get(form, 0) + sc.spends.get(form, 0)
        for a in sc.acts:
            a.day = sc.day


# ---------------------------------------------------------------------------
# ⚠ `sense` AND `as_scenes` LIVE HERE, NOT IN `driver.py`, AND THE REASON IS AN IMPORT CYCLE:
# importing them from `driver` while `driver.py` imports this module to bind the step is a
# `driver <-> deliberate <-> resolve` cycle (`tests/valoria/test_import_cycle_game_state_npe.py`
# counts them) that would work at runtime only by ordering -- the driver's bindings sit at the
# bottom of the file -- not by structure. DELIBERATE is their only caller, so they belong beside
# it, and `04:116`'s *"`sense()` called by the loop, never by the decision"* and `04:158`'s grant
# of the frozen World to `loop/deliberate` *"for `sense` only"* both name THIS step.
# ---------------------------------------------------------------------------



def _closed_by_refusal(p: Person, refused: Optional[dict]) -> set:
    """S-R03.01 (H-952's ruling): THE `refusal_key`s (opportunity key, seat, and for a ruling its paper) `p` WAS REFUSED THIS SEASON ON A PRECONDITION, OR IN ANY BY THE PERSON HE WENT TO (v17 M.D3), AND HAS HEARD NOTHING NEW ABOUT SINCE.
    A refusal is a DELAY while the world can change and a DENIAL while it cannot: the opportunity stays closed to the same person through the same seat
    until a claim about its subject newer than the refusal (no refusal's own claim is one), or about its counterparty of the stretch it was refused in or after (he heard of it only once he had acted; not the refusal's own claim, nor the `absent` claim a refused `with` leaves, which is the reason for the refusal and no news: a refusal can TEACH its actor who the counterparty is, and that is what makes a retry worth trying), lands in his ledger (`person_q.news_since`; the ranking factor's `refusal_memory_claim` applies its strict subject leg, H-456, and not the counterparty leg), and the filter then lets the attempt through again. A refusal event AT a band (a lost contest) is never recorded: the driver's `_refused` holds degree-less refusals of acts that were not hung on another's band. A lost task draw is realised, as before.
    A refusal he met in custody (the entry's sixth cell) is lifted on his release too: what changed is himself, and no claim about its subject says so. A person's no is not: only news lifts it."""
    lifted = []
    for k, (subject, other, tick, day, first, held, *no) in (refused or {}).items():
        row = VERB_TABLE[k[0][0]]
        ignore = (*(row.emits_on_refusal or ()), *APPROACH_KINDS, BIRTH_REFUSED, ABSENT_PREDICATE, *((x for ks in row.emits_by_degree.values() for x in ks) if row.presses else ()))      # FIELDWORK: that a matter was argued is no news of it
        if (news_since(p, subject, tick, day, ignore=ignore, others_only=any(no))       # v19 REFUSALS: being turned away again is no news (`ignore`)
                or (held and not any(no) and not in_custody(p.tenures))
                or (other and news_since(p, other, tick, first, at_or_after=True, ignore=ignore, others_only=any(no)))):
            lifted.append(k)
    for k in lifted:
        del refused[k]          # a lifted bar stays lifted: a claim evicted from a capped ledger must not close it again
    return set(refused or ())


def _spent_opportunity(verb: str, payload: Any, via: Optional[str], taken: set, closed: set) -> bool:
    """Has he DONE this already this season (`taken`), or been refused it on a precondition with nothing new heard since (`closed`)? What the chooser asks as he packs
    (`Allowance.done`); `_drop_what_was_already_done` asks the same two sets of what any chooser returned, and needs to know which of them answered. An act that names nothing is neither."""
    subject = payload.get("subject") if isinstance(payload, dict) else None
    key = opportunity_key(verb, subject, payload)
    return key is not None and (key in taken or refusal_key(verb, subject, payload, via) in closed)


def _drop_what_was_already_done(scenes: list, taken: set, closed: set = frozenset()) -> list:
    """`U2` / `R-03`: A SCENE-ACTION IS SPENT ON A DISTINCT OPPORTUNITY, ONCE PER SEASON.

    ⚠⚠ **THIS IS NOT A NEW RULE — IT IS THE ONE THE ONE-PASS LOOP HAD BY CONSTRUCTION, MADE
    EXPLICIT BECAUSE THE TICK REMOVED THE CONSTRUCTION.** `pack_scenes` consumes a ranking
    POSITIONALLY: chunk 1 is the top three candidates, chunk 2 the next three, chunk 3 the next.
    One call, three scenes, nine distinct opportunities. Re-deliberating every lap restarts at
    the top of a freshly-derived ranking, so the person takes their best three again, and again.

    ⚠ **AND S26.3 IS WHY IT IS A DEFECT RATHER THAN A CURIOSITY.** The budget exists to create
    TRIAGE — *"at one scene NOBODY EVER CHOOSES WHAT TO LEAVE UNDONE"*. A person who may spend
    every scene on their single favourite option has nothing to leave undone either, so the triage
    the ruling asks for is gone in the other direction. `player_agency_v30.md` §6.3's unit is *one
    scene opportunity pursued*, and pursuing the same one five times is one opportunity, not five.

    ⚠ **WHAT IT IS NOT: THE ENGINE TRUNCATING A TAIL (S26.3 / L1).** It removes nothing the person
    has not ALREADY DONE or been REFUSED on a precondition with nothing new since (`closed`, S-R03.01: a
    lap whose chosen scenes are all closed is left unspent and asked again, as one whose scenes are all
    realised is). Their ranking is untouched, their triage is their own, and every
    candidate they have not yet spent a scene on survives — including the ones this season's
    events have just made attractive, which is the whole of what the tick buys. What it refuses is
    a second scene spent on an identical opportunity (`opportunity_key`), which the pre-tick loop
    could not express at all.

    ⚠⚠ **`taken` IS WHAT WAS *REALISED*, NOT WHAT WAS *ATTEMPTED*.** Recording the pair at RELEASE,
    before RESOLVE, would bar an act ATTEMPTED AND REFUSED in lap 0 for the rest of the season --
    including when a later lap's world made its precondition TRUE, the single most natural
    instance of *what occurs after one scene can impact the next scene*: a person who tried to
    release a tenure they did not yet hold could never try again once they did.
    `SeasonDriver.season` promotes a pair into this set only after the fold has run and only
    when the act's Event was not one of its row's `emits_on_refusal` kinds. A failed attempt costs
    its days, and its place among the five where the roll was lost and not where the rules turned it away (X2), and leaves the opportunity open to a retry
    in a later lap, EXCEPT a precondition refusal, which closes it until news of its subject
    reaches the person's ledger (S-R03.01, `closed`).
    ⚠ THIS FILTER READS `_realised` AND `closed` (`_closed_by_refusal`, S-R03.01): the days are spent on the attempt, and the
    retry is barred by the realisation, or by a PRECONDITION refusal until news of its subject reaches the person's ledger (a refusal at a band bars nothing).

    ⚠ AND THE KEY IS `(verb, subject)`, NOT `verb`. A person may write two records about two
    different things in one season; what they may not do is write the same record twice.

    ⚠⚠ **AND, WHERE THE ROW NAMES A COUNTERPARTY, THE KEY INCLUDES IT: `(verb, subject, counterparty)`
    (`data/verbs.py::opportunity_key`, telling workplan `T4b`).** `T4` made one `tell` per known
    present hearer, and the two-part key then dropped a telling of topic C to D for the rest of the
    season because C had been told to B -- though a person can tell several hearers, and a telling
    to a different hearer is a DISTINCT opportunity, which is all this filter promises to spare.
    The key is the general rule for any row that names a counterparty, and `tell` and `issue` (which
    fans `to` over known persons since IN-10) are the rows where it changes anything today (a
    `petition`'s `to` may now differ from its subject -- a held sheet's `head`, IN-45 -- and `give`
    forms no Candidate). A row that names no counterparty keys exactly as before. The writer in `loop/driver.py` calls the same function.

    ⚠⚠ **AN ACT THAT NAMES NOTHING IS NEVER FILTERED.** A subject-less act has no opportunity to be
    the same as -- `(verb, "")` is an absence, not an identity, and two acts sharing it share only
    the absence. `probes.py::Act_` builds acts whose discriminator is in the ID and not in the
    payload (`P2y` returns four scenes of `speak` with no subject). Every COMPUTED act carries a
    subject when its Candidate has one (`_payload_of`'s unconditional `setdefault`), so the corpus
    is unaffected by the carve-out; what it protects is the honest reading of the key."""
    taken = set(taken)          # v17 M.C: and what this very return has already taken: a whole stretch is released at once, so a second try at one opportunity has no later lap to be filtered in
    out = []
    for sc in scenes:
        keep, before_kept, prev_closed = [], True, False
        for a in sc.acts:
            key = opportunity_key(a.verb, _subject_of(a), a.payload)
            shut = key is not None and refusal_key(a.verb, _subject_of(a), a.payload, a.via) in closed
            # an interaction hung on the band of a predecessor CLOSED by its refusal (S-R03.01) reads a band that predecessor will never reach: it is dropped with it
            kept = key is None or (key not in taken and not shut and not (prev_closed and a.after is not None))
            if kept:
                if not before_kept:
                    # B08.04: AN INTERACTION HUNG ON THE BAND OF THE ONE BEFORE (`Act.after`, `pack_scenes`) whose predecessor was
                    # DONE IN AN EARLIER LAP has no band left in this fold to read -- that interaction is not in this scene any
                    # more -- so it is attempted as a lead is (`None`), never read against another interaction's bands.
                    a.after = None
                keep.append(a)
                if key is not None:
                    taken.add(key)
            before_kept, prev_closed = kept, shut or (prev_closed and not kept and a.after is not None)
        if keep:
            sc.acts = keep
            out.append(sc)
    return out


def id_on_day(a: Act, day: int, w: World) -> str:
    """The id of `a` as done on `day`: the one owner of the purpose, for `_qualify_by_day` and for a booked meeting's acts (`loop/calendar.py::fall_due`)."""
    what = act_key(a.verb, _subject_of(a), a.payload) if _subject_of(a) else a.id
    return H(w.world_seed, w.tick, a.actor, f"act:{a.verb}:{what}:d{day}")


def _qualify_by_day(sc: Scene, n: int, w: World) -> None:
    """`U2` / `R-03`: A RE-DELIBERATION MINTS INSIDE THE SAME TICK, SO ITS IDS NEED THE DAY (v17 M.C; the lap before it).

    ⚠ **THIS IS A NECESSITY, NOT A PRECAUTION.** `mint(pid, verb, subj)` derives `H(seed, tick, pid, f"act:{verb}:{subj}")`, and `tick` advances once per SEASON. A person asked again in
    a later stretch who chooses the same verb on the same subject therefore mints THE SAME ACT ID as the one already resolved, and the fold derives each Event id from the act's.

    ⚠ **THE DRIVER DOES IT, AND THE ARGUMENT IS `make_chooser`'s OWN**: the day is part of the clock, not of anybody's interior, so the term that names it is added at the barrier by the
    one object that knows it. The first stretch is untouched: nothing in it can repeat an id, and a season of one stretch mints what its choosers minted.

    ⚠ **RE-DERIVED, NOT RE-HASHED.** The new purpose is the original's plus `:d<day>`, so a reader can see what the id is of; an act that names nothing keeps its own id in the purpose,
    since that is all that tells two of them apart. The scene is derived from `(actor, index, day)`, `pack_scenes`'s own purpose shape with the day added. `04 PART D row 35` allows
    exactly this: `H(seed, tick, subject, purpose)`, *no counter, no service*."""
    renamed = {}
    for a in sc.acts:
        if isinstance(a.payload, dict) and (now := renamed.get(a.payload.get("subject"))) is not None:      # a paper drawn earlier in this scene goes by its maker's new id
            a.payload["subject"] = now      # in place: the payload is the handle the instruments trace an act by
        was, a.id = a.id, id_on_day(a, sc.day, w)
        renamed[f"rec:{was}"] = f"rec:{a.id}"
    sc.id = H(w.world_seed, w.tick, sc.actor, f"scene:{n}:d{sc.day}")


def sense(p: Person, w: World) -> Sensation:
    """S18.2 / S26 -- the ONE non-decision function permitted a World, and the only bridge from
    world truth into `choose`.

    It RETURNS a Sensation, so `choose : (Person, View, Sensation) -> Act[]` is the
    signature actually exercised. Reading `.standing` raises where the design fails to supply
    it. `standing_of` computes it person-side (`H-29`); REM-44 deleted the other scalar, `subsistence`."""
    TRACE.query("sense", "bridge")
    return Sensation(standing_of(p, w.fixtures, w.tick))


def as_scenes(produced: list, actor: str, w: "World") -> list:
    """Normalise what `choose` returned into Scenes. `W17`.

    ⚠ A BARE `Act` IS ONE SCENE CARRYING ONE INTERACTION, and that equivalence is what makes the
    scene ADDITIVE rather than a rewrite: every caller written before the 2026-09-02
    ruling keeps its exact meaning, because one act per scene IS the pre-ruling accounting. A
    caller that wants the ruling's new freedom -- several interactions inside one budgeted scene
    -- returns Scenes instead. Mixing the two in one list is allowed and means what it looks
    like."""
    out = []
    for item in produced:
        if isinstance(item, Scene):
            out.append(item)
        elif isinstance(item, Act):
            out.append(Scene(H(w.world_seed, w.tick, actor, f"scene:{item.id}"), actor, [item]))
        else:
            raise InstrumentDefect(
                f"choose() returned a {type(item).__name__}; it must return Act or Scene "
                "objects. A bare Act is treated as a one-interaction scene (W17).")
    return out
