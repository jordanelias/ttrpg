# Workplan v15: does it produce the game named?

Subject: `/home/user/ttrpg/workplans/valoria_workplan_v15.md` (660 lines, read in full).
Question: if every slice closed exactly as written, would the result be a videogame that combines
emergent narrative, procedural generation, simulation, RPG, city building and strategy?

Evidence marks: **(mine)** = I opened the file or ran the command in this pass. **(reader, S-Rnn)** =
the Sonnet premise-check report's own evidence, not re-run by me. Plan lines are cited as `:NNN`.
Threadwork is out of scope per Jordan's ruling ("Let's leave threadwork dead for now"); its absence
is not counted against the plan, only its consequences for the plan's text.

## A. Verdict

**No. If every slice closed exactly as written, v15 would yield a better-instrumented, seeded
political simulation of 86 authored people on one authored map, read through a text transcript, in
which each scale of play has at best fired once in two of three seeds; it would not yield a game
that combines the six pillars, and for two of them (procedural generation, city building) no
position in the plan carries the pillar at all.**

Grade, in my words: a sound repair plan for an engine, labelled as a plan for a game. It is the right
kind of plan for what last month showed (mechanisms built and never invoked), and it is honest about
its own grade (`:5`, "paper"; `:660`, "No falsifier here has been run; every count is a count above
zero, not a balance claim"). The gap is between what its stop conditions can show (an event kind
occurred) and what the pillars need (a player can do a thing, see why it mattered, and want to do the
next thing).

Confidence: high that the result is not the game named; [CONFIDENCE: medium] on what it would be
instead, because nothing in the plan has been run.

Five reasons, expanded below:

1. **The stop condition is existence, and a slice may close without its mechanism.** A realm line is
   "a count above 0 in at least 2 of 3 seeds" (`:25`). `:37` adds that a mechanism reading 0 after one
   repair round "is reverted or deleted at the close" and the slice still closes. So "every slice
   closed" does not imply "every Outcome sentence is true".
2. **Several falsifiers cannot see what they test, and at least two would delete working code** (C).
3. **The parallel design has merge-order cycles on paper** (D).
4. **Two pillars have no carrier.** Procedural generation: 25 of B39's rows deferred (`:598`), 27
   scenario rows deferred (`:599`). The settlement economy: 51 of B33's 53 rows deferred (`:593`).
5. **THE NINE describes an engine's properties, not a player's experience.** No requirement, and no
   v15 position, names a readable account in prose, pacing, onboarding, saving or an end of a run (F).

Where the plan is sound, and what I checked. The arithmetic of the dispositions holds (329 placed,
255 deferred, 73 cut, none placed twice; reader, XCHECK). The control arms that are settings are
reproducible from the shipped fixtures (reader, XCHECK). Four devices each answer an observed failure
of the previous month (`evidence/2026-12-14-state-of-the-union/fable_rewrite.md`, mine, read: two
thirds of moved code did not reach a realm; verbs executed 29 before and 29 after): the trunk first
(T0), the realm line beside a named control, the verb ledger as a per-row test, and the rule that
nothing ships at control (`:32-40`). Cut any of the four and that failure recurs. They stand.

## B. The six pillars, one at a time

### B.1 Emergent narrative

- **Carried by:** R-01, R-02, R-06, R-07. This is the pillar the plan serves best.
- **At the stop conditions:** a log in which each act names its subject, a chronicle that can start
  from a close, a per-person journal, and a story count above 0. Still structured rows:
  `survey_gameplay.md` (mine, read) records "A run is an audit trail of rolls, not a story: no prose
  layer exists" and lists the narrative-text layer as carried by no plan. v15 does not add one.
- **Broken at the first link today:** the chronicle omits what an act was about; petitions are 1 of
  1,139 acts at 2 seasons (reader, S-R01). Mine, from the 4-season baseline: 1,867 / 1,889 / 1,879
  acts at seeds 0 / 1 / 2, and 170 / 179 / 179 of 263 declared event kinds never emitted. At all three
  the never-emitted list includes `case.opened`, `matter.determined`, `person.died`, `stance.moved`,
  `transfer.made`, `succession.claimed`, `field.won` and `petition.carried`.
- **Owned by no position** (reader, S-R01, S-R02, S-R06, S-R07): hunger becoming a petition; anything
  that raises the number of strands that conclude (B38.60 lowers it); "a person continues his own
  line" (asserted at `:328`, no owner); a recorded reason for a pick (`Candidate` has no `why`); a
  named teller for hearsay (99.8% has none; B44.09 is design only).
- **Threadwork dead:** all fifteen foundations P-01..P-15 (`canon/02_canon_constraints.md:42-56`,
  mine) are thread constraints. With threadwork out, what emerges is court politics with none of the
  setting's metaphysics in it. Not a plan defect; a consequence Jordan should see stated.

### B.2 Procedural generation

- **Carried by:** no requirement of THE NINE, and no slice.
- **What exists today (mine, run):** `build_realm(seed)` for seeds 0, 1, 2 gives the same 86 person
  ids, names, pursuits, convictions, stance and capability, the same 417 rungs, 34 offices and 291
  sites. The seed changes every person's `attributes` (86 of 86), ledger entries (80 of 86) and two
  persons' tenures. So the seed rolls statistics onto an authored cast on an authored map; a second
  run starts from the same people in the same places.
- **In the plan:** B39 (procgen, prologue, cards, births, majority, abandonment) has 25 rows deferred,
  to "re-enter if a slice's realm line needs a generated world" (`:598`). None does: every realm line
  runs on the shipped realm (`:25`). B40's 27 scenario rows are deferred (`:599`).
- **At the stop conditions:** unchanged from today; variety comes from draws during play. Scope, not
  a defect. The plan is faithful to THE NINE; THE NINE does not ask for it (G.3).

### B.3 Simulation

- **Carried by:** R-03, R-09, R-01, parts of R-04. The strongest pillar; T0 protects it.
- **Sound today, checked:** runs are deterministic per seed and the built world's hash differs by
  seed (mine); the default-pool control separates actors (0 of 22 verbs differ at control against 13
  of 20 with real pools; reader, S-R09).
- **At the stop conditions:** a population that can die, bodies that mend, hunger that thins, one war
  fought; each as "above 0".
- **Broken at the first link today:** deaths are 0 at every seed and horizon in the baseline (mine);
  named persons never mend, because the mend loop runs over ration-drawing cohort rows
  (`engine/season/loop/matter.py:826-846`, mine; the on/off hash equality is the reader's, S-R04d);
  `dearth` has no emitter (reader, S-R01); `coherence.changed` has no emitter (mine: only
  `engine/season/write_matrix.yaml:222`).
- **No owner:** the season-scale probabilistic chain, and S-R09 has no realm falsifier at all (reader,
  S-R09); births and majority sit in deferred B39, so the 86 can only shrink.
- With no campaign-level balance instrument (CLAUDE.md §7; `:660`), a close can say it runs, not that
  it is tuned.

### B.4 RPG

- **Carried by:** R-06, R-07, R-04.c1 (the seat), R-04.c5 (personal combat). The requirements header
  lists "character creation/development/chronicling" first among Jordan's six scales (mine).
- **At the stop conditions:** a player sits at a seat (any seated person, `:616`), sees candidates
  with a reason attached, can be challenged and fight, and can read a journal.
- **In no position:** character creation (the cast is authored; the player picks a seat); growth over
  a run beyond the existing `train` verb [CONFIDENCE: medium; I searched the cards, not every v14
  row]; loadouts (B31, 20 rows deferred, `:595`); the grid half of personal combat (R-04.c5 expects
  "the grid green", `requirements.yaml:604`; `test_squad_field.py` does not exist, mine; B30, 10 rows
  deferred, `:592`).
- **Broken at the first link (reader, S-R04d, S-R06):** `accept` formed 1, attempted 0; a duel does
  not close its dispute (one pair fought four times in three seasons); refusing a challenge costs
  nothing; 20 of 46 cast "stand for nothing"; `ambition` and `goal` are one carrier;
  `Person.conviction` is five religious affiliations; with the scruple rule armed, 46 of 46 cast
  refuse `forge`, so B98.88's own rule ships nothing, against the rule at `:32-40`.
- **Net:** the plan carries "characters with inner life" and not "my character, built and grown by
  me". The second is scope (Jordan's); the dark links in the first are plan defects.

### B.5 City building

- **Carried by:** R-04.c6 only, one of ten S-R04 tracks.
- **At the stop conditions:** `found`, `build` or `work` executed above 0; grain moved once; hunger
  deaths above 0 with `famine_loss` on.
- **Broken at the first link (reader, S-R04d):** `transfer.made` is 0 in 102 scarce runs; the valley
  fixture ends `emptied` under all three steward policies while R-04.c6's `valley` argv passes its 7
  tests; `starving` prints over a town holding 177 grain; the hunger-death falsifier is inverted on
  the fixture (`famine_loss` off kills the whole cohort; on gives thinning and 0 deaths).
- **Mine:** `management_orders` is an empty list under a `[BLOCKED: CONTENT]` note at
  `engine/season/rosters.yaml:1761-1769`; `transfer.made`, `site.built` and `rung.founded` are never
  emitted at any of the three seeds over 4 seasons.
- **Not in the plan:** an economy. B33 (money, institutions, levy, hands) has 51 rows deferred with
  the note "none names a conjunct" (`:593`). That note is the finding: the requirement's conjuncts do
  not ask for an economy, so the plan correctly builds none, and city building reduces to three verbs
  firing once.
- **Net:** the thinnest pillar. A player could not plan a settlement: no production chain, no
  building choice with a trade-off, no order menu. Scope for Jordan (G.3); the inverted falsifier and
  the test that passes while the valley empties are plan defects (G.1).

### B.6 Strategy

- **Carried by:** R-04 (c1 seat, c2 politics, c4 war), R-08 (bounded choice).
- **At the stop conditions:** a seat whose acts change others' later seasons; an heir claims; one
  war; a slate no longer swamped by `oblige`.
- **Broken at the first link:** 5 of 9 seat verbs read 0 through a seat (reader, S-R04a); 0 army
  Records after 4 seasons, the army verbs withheld (reader, S-R04c); fought fields 1 / 0 / 0 at seeds
  0 / 1 / 2 over 2 seasons and again over 4, with no `field.won` anywhere (mine);
  `oblige` is 48% to 60% of acts (reader, S-R08).
- **No owner:** the beaten side leaving (the plan cites "the retreat built in B22.29"; B22.29's text
  at `81e389745` has no retreat, mine); and a win. Canon's sole victory condition is control of all 15
  territories (`canon/04_game_design_constraints.md:27`, mine); the plan's only route to a territory
  hold is S-R04.c2.03, design first. Mandatory threat response and revolt-to-faction (GD-2, GD-3,
  same file) have no v15 position that I found [CONFIDENCE: medium].
- **Instrument limit:** c1's two-policy falsifier cannot separate a seat's power from any person's
  choice (reader, S-R04a). A strategy game needs the player's seat to matter more than a bystander's;
  the plan cannot at present show that it does.

## C. Do the stop conditions test the game or the plumbing?

Mostly the plumbing.

**C.1 The general form.** "Above 0 in 2 of 3 seeds at 4 seasons" (`:25`, `:37`) passes on one event
in about 1,900 acts. `petition.filed` reads 3 / 2 / 1 at seeds 0 / 1 / 2 (mine); under
the rule one filing per run passes. A count above zero shows a wire is connected. It does not
show a frequency a player would notice, a chain (A caused B), or a choice (the player could have done
otherwise and got a different result). The plan says so (`:660`), and tags its own noise band
`[ASSUMPTION]` (`:26`) because no parent-against-parent spread has been measured.

**C.2 The escape clause.** `:37` reverts or deletes a mechanism at 0 and closes the slice. Against
inert code that is right (CLAUDE.md §0.2). As a definition of "closed" it lets a card's Outcome be
false at its close, and with C.3 it lets a blind instrument delete a working mechanism.

**C.3 The three weakest stop conditions.**

1. **S-R07, "`stance.moved` above 0".** `stance.moved` is declared by one verb row, `forgive`
   (`engine/season/verb_table.yaml:794`, mine). None of the card's mechanisms (the beaten rival's
   grudge, the unmet due, the sentence) emits it. The second falsifier counts `Receipt` rows with
   `field == "stance"` on fought-field events (`engine/season/harness/aperture.py:599-602`, mine),
   while the loser's receipt is labelled `body` (reader, S-R07; I confirmed the winners' labelling in
   `effects_combat.py`, not the loser's line). Regard already moves in 769 of 7,310 pairs (reader),
   so the card's premise "fixed at build" (`:486`) is wrong too. As written: the mechanisms work, the
   counter reads 0, `:37` reverts them.
2. **S-R04.c4 and c4w, the war and the retreat.** `war.declared` already reads 2 / 1 / 2 at 2 seasons
   and 2 / 1 / 2 at 4 seasons with no drafted hostility (mine), so the war clause is true before any work
   and its control ("0 wars, as today") cannot read 0. The retreat falsifiers need a won field; none
   has occurred (mine), so they cannot tell "no retreat" from "no victory". The cited builder has no
   retreat (mine). S-R04.c4.02's dated test would then delete `field_aftermath` and `_withdrawal`
   (reader, S-R04c). As written: the easy clause passes for free and the hard clause deletes the code
   it was meant to light.
3. **S-R04.c6, settlement.** The requirement's test passes while the valley empties under every
   policy, and the hunger-death line reads the wrong direction (reader, S-R04d). It is the only stop
   condition the city-building pillar has.

Others of the same kind, briefly. Reader's: S-R01's story count can pass on three shapes present at
control and has no T0 base to be "above"; R-04.c7's two test files pass 17 of 17 before any work,
because the three observers of an ending were deleted; S-R08's temperature rule reads a two-candidate
set without `oblige`, so it goes green with no slate repair; S-R09 has no realm line; B36.09 reads 0
by construction. Mine: S-R02's falsifier cannot read "scar", which is not a term of the choice
(`engine/season/decision/choose.py:1099`: `pursuit, stance, fit, aim, risk, duty, occasion`);
B19.68's control varies `unit._friction`, which is written and never read (only
`orchestration.py:826-837` and `battle_loop.py:101,121-124`).

**C.4 Where they are sound.** The verb ledger's per-row test (execute or be deleted, `:192-246`) is
the right test for R-05, and the control-arm requirement is right in form. The failures above are of
particular instruments, not of the idea. One caution: the ledger's LIVE set is seed 0's snapshot (at
seed 1 five LIVE rows read 0 and four others execute; reader, S-R05). My read agrees in kind: built
out 20 / 18 / 23 of 72 over 2 seasons, 23 / 19 / 24 over 4 (mine).

## D. Interactions between slices

**D.1 Chains that cross slices and are broken on paper.**

| chain a player would follow | needs | state on paper |
|---|---|---|
| wrong, case, verdict, hearers' regard moves | R04.c3 before R07 | no sentence is pronounced today, so B98.48 is inert in a realm (reader, S-R07); `open_case` formed 8, refused 2 of 2 on scope; 0 `concluded:` claims (reader, S-R04b) |
| holder dies, heir claims, loser holds a grudge | c2d, c2, R07.ch | `person.died` never emitted (mine); `succession.claimed` rests on one authored king dying (reader, S-R04a); R07.ch and c2 cycle (D.2) |
| hunger, petition, grain transferred | R01.motion, c6, c3 | hunger to petition unowned (reader, S-R01); `transfer.made` 0 (reader; mine at 4 seasons) |
| seat acts, journal shows the effect | c1 needs R01.readers | `journal` does not exist yet (reader, S-R04a) |
| contract freeze, then the Godot seat | B41.13 needs B41.02 to .12; B41.06 is in THE COUNT (`:555`) | the freeze sits behind the final integration read (mine, from v14's `DEPENDS ON` lines at `81e389745`) |

**D.2 Cycles.** XCHECK found track-level merge-order cycles: R04.c2 with R04.c3; R01.motion with
R01.readers; R04.c1 with THE COUNT; R04.c3 with R01.motion; R07.ch with R04.c2; and a longer loop
through c4, c4w, R07.ch, c2, c3, R01.motion and c6. Its sentence: "As written (§1.4.3's train, one PR
per track) no merge order satisfies them." I confirmed the edges for three pairs at `81e389745`:
B28.03 on B28.02 and B98.58 on B28.03 (c2, c3); B37p.03 on B37p.01 and B32.33 on B32.14 (R07.ch, c2);
B41.07 and B41.13 on B41.06 (c1, THE COUNT). [CONFIDENCE: medium] on whether each edge is hard (cannot
be built without) or soft (cannot be verified without); the edges are `DEPENDS ON` text and I did not
judge each. Also from XCHECK: 26 cross-track edges no rule enforces, and 40 edges whose target was
open in v14 and is unplaced in v15.

**D.3 What this means for "nine slices, nine live tracks, one PR per track".**

- In a two-track cycle with one PR each, one track merges with a dependency unmet. Under `:37` its
  realm line then reads 0 for a reason outside its diff and its mechanism is reverted. The cycle
  turns an ordering problem into deleted work.
- "Every non-trunk track may start on day one" (`:64`, `:294`) is true of starting, not of finishing.
  `:107` already serialises five groups by file. The honest shape is a partial order with a few wide
  stages.
- The slices are not equal: S-R04 holds 10 of the tracks and, by my count from §6, 183 of the 329
  placed rows [CONFIDENCE: medium on the exact count]. "Nine parallel slices" is one large slice and
  eight small ones, and the large one holds most of the cycles.
- Closers re-record the pin union (`:42-48`). With nine tracks live, a closer's re-record captures
  whatever other slices' half-merged tracks moved. The plan attributes the movers by rule; it cannot
  make the pinned state a meaningful one.
- `fixtures.py` is in 20 write sets (`:121-147`); `_eff_march`, `_eff_succeed` and `_eff_give` are each
  edited by two or three tracks (reader, XCHECK, heuristic).
- The design the plan cites as its source ordered the work differently: `fable_rewrite.md:181`, "0
  alone. Then 1 and 2 together ... Then 3, 4 and 6, lane-disjoint, at most three in flight. Then 5".
  v15 re-cut those outcome-ordered slices by requirement and lifted the cap to nine. The cap is
  already before Jordan (`:630`, item 7); this is evidence for that ruling, not a new question.

**D.4 Why the by-requirement cut strains.** The nine requirements are properties of one loop (it
propagates, remembers, is imperfect, is probabilistic). A chain a player follows (wrong to verdict to
regard) passes through R-04, R-07 and R-01. Cutting work by requirement cuts each chain into tracks
owned by different closers, each reading only its own part. The unowned links in B sit at those
joints.

## E. NERS read of the plan (N, R, S, then E last)

Method per `skills/ners/SKILL.md` (mine, read): propose the cut and name what dies; a pass needs a
named failed attack; a fix that adds a system has failed; E is scored last, as a ratio.

**N.** Cut the realm line beside a control, the verb ledger, or T0: in each case last month's failure
returns or R-05 loses its test. Three attacks failed; those are necessary. Cut the one-to-one mapping
of slices to requirements: what dies is the bookkeeping of which closer flips which conjunct; no
behaviour dies, and the mapping is the source of D.4's joints. That N-line holds top-down (from the
register) and fails laterally (across slices) and bottom-up (from a chain); by §0.06 it is narrowed,
not passing. Cut the nine-wide concurrency: nothing in the game dies; calendar time is what is
bought, and D.2 puts that in doubt.

**R.** Fails at its extremes: cycles with no satisfying order (D.2); falsifiers that delete working
code (C.3); a LIVE set from one seed (C.4); two of the plan's own rules colliding on B98.88 (B.4).
Six settings the cards name do not exist under those names (`scruple_temper`, `dues_valence`,
`held_reading`, `window_responses`, `crossing_step`; `management_orders` as content) and three harness
flags (`--pick`, `--focus`, `--threads`) are unbuilt (reader, XCHECK). Each is small; together they
show the cards were not run against the tree. R's no-player half (the world makes drama unwatched) is
what R-01's motion items serve, and they are among the least owned (B.1).

**S.** Two ladders for one quantity: more than one story counter and no T0 base (reader, S-R01);
closes read at 4 seasons while B98.29 and .31 quote a retired 8-season horizon (reader, S-R04d);
position texts say "dial at control" where the card says "built on" (reader, S-R01). The handoffs
between slices are D.2's unenforced edges. On "pauses correctly" and zoom across scales, the
requirements header says of the scale transitions (three modes, zoom in and out, eight handoff
rules): "The loop implements none of them" (mine). I found no v15 position that makes the season
pause for the player at a duel or an inquiry and resume [CONFIDENCE: medium].

**E, last, as a ratio against N and R.** N found three necessary devices and one narrowed one. R found
that most first breaks are one edit at an existing owner. Against that the plan spends about 105
lines on parallel-work rules (`:42-147`) and adds new files and a module. Where an edit to the owner
would serve:

| break | owner to edit | what the plan does |
|---|---|---|
| regard movement goes uncounted | `engine/season/verb_table.yaml:794` (which rows declare `stance.moved`); `engine/season/harness/aperture.py:601` (which receipt field is counted) | three mechanisms in three tracks, read by a counter that cannot see them |
| named persons never mend | `engine/season/loop/matter.py:826-846` (the loop's row set) | a new module, `modules/bodies/` (`:132`, `:371`) |
| `oblige` swamps the slate | `occasion_answers`, `engine/season/rosters.yaml:5214-5226` (mine), and the slate builder | five positions, one failing its own falsifier in 1 of 8 worlds (reader, S-R08) |
| no menu of management orders | `engine/season/rosters.yaml:1761-1769` (`orders: []`) | a setting whose meaning B98.32 reverses, with no realm line (reader, S-R04a) |

Ratio: the apparatus for running nine tracks is larger than the repairs the tracks carry, and it is
where the cycles live. By the skill's meta-rule the parallel rules have not yet earned their size.
[CONFIDENCE: medium]: I read the plan's descriptions of `modules/bodies/` and the other new files
(`instruments.yaml`, `telling.yaml`, `oracle_pins`; `:130-133`), not designs for them.

## F. What is missing from THE NINE for such a game

THE NINE (statements at `engine/season/requirements.yaml`, mine): decisions propagate; affect later
decisions; seasons tick scene by scene; actions at differing scales; all verbs built out; robust
characters; memory, feeling and imperfect knowledge; bounded rationality; probabilistic chains. All
nine are properties of the engine. None is a property of a session of play.

| absent | evidence | whose |
|---|---|---|
| a readable account in prose | `survey_gameplay.md`: no prose layer, carried by no plan; v15 adds subjects and a journal, still rows | Jordan (scope) |
| pacing and volume | 95% of the log is witness bookkeeping (`00_ADDRESS.md`); median 294 `account` rows per person (reader, S-R01); 820 `duty.refused` events against 1,867 acts at seed 0 (mine) | Jordan (scope); the `oblige` share is S-R08's |
| pause and zoom between scales | requirements header: "The loop implements none of them" | Jordan (scope) |
| generation of world, cast or opening | B.2 | Jordan (scope) |
| an economy for settlements | B.5; `:593` | Jordan (scope) |
| character creation and growth | B.4 | Jordan (scope) |
| an end of a run, or a win | canon's sole victory is unreachable and its route is design first (B.6); `fable_rewrite.md` §E: "an ending never does" | Jordan (scope) |
| saving and loading | the plan names none (mine: no hit for save, onboarding, tutorial or pacing). [GAP] whether the engine can restore a world is not established; a comment at `engine/season/state/world.py:666` says a World does not pickle | Jordan (scope) |
| onboarding | the plan names none | Jordan (scope); late by nature |
| threadwork and P-01..P-15 | ruled dead for now | settled; see G.4 |

Plan defects, not scope (the requirement already asks and no position owns the link): hunger to
petition; strand conclusions; "his own line"; the beaten side leaving; the grid half of R-04.c5; named
persons mending; a refusal that leaves a record (S-R06's scruple falsifier has no event to count); the
season-scale probabilistic chain; R-06.e, marked as holding and reading 83 of 86 (reader, S-R06);
R-03.c, marked as holding while `test_scene_sequence.py` has one failure at HEAD (reader,
S-R02_S-R03).

The plain statement for Jordan: THE NINE, fully met, gives an engine in which a game of this kind
could be built. It is not the list of things that make it that game. Whether that is intended (the
nine as a foundation, the game after) is his to say; v15 is silent on it.

## G. Recommendations, ranked by consequence

Each says what changes for the game and what dies. These are recommendations only. **(Jordan)** marks
what needs his ruling; the rest are corrections the plan's own rules already require.

1. **Correct the falsifiers that cannot see their subject before any slice closes on them:** S-R07's
   two regard counters; S-R04.c4's war clause and c4w's retreat; S-R04.c6's valley test and
   hunger-death direction; c7's 17 tests; S-R08's temperature rule; S-R02's "scar". *Changes:* a close
   means the Outcome sentence is true. *Dies:* closing seven cards on a number that was already true
   or could never move. *Evidence:* C.3. Without this, `:37` deletes working mechanisms (regard
   movement, field aftermath).
2. **Break the track cycles in the plan's text before the tracks open: merge a cycling pair into one
   track, or split a track at the cycling row.** Candidates: c2 with c3; R01.readers with R01.motion;
   B41.06 out of THE COUNT, or B41.07 and .13 into it. *Changes:* a merge order exists. *Dies:* "one
   PR per track, all from day one" as literally written. *Evidence:* D.2. **(Jordan, with §7 item 7.)**
3. **Rule on whether procedural generation, a settlement economy, and character creation and growth
   are inside the game v15 is for.** If yes, each needs a requirement (a tenth, or conjuncts under
   R-04 and R-06) so B39, B33 and B31 can name a conjunct and leave the deferred list. If no, the plan
   should say it delivers the foundations of four pillars. *Changes:* the plan and the description of
   the game agree. *Dies:* either 96 rows' deferral, or two words of the description. *Evidence:* B.2,
   B.4, B.5; `:593`, `:595`, `:598`. **(Jordan.)**
4. **Re-scope S-R05 for dead threadwork.** Strike "threadwork reaches a season" (`:445`) and the
   thread falsifier (`:446`); put R05.thread's 29 positions (`:590`) and the ledger rows for `knot`,
   `tie`, `thread_read` and the new thread verbs (`:220`, `:239`, `:244`) under a named hold, so the
   ledger's "execute or be deleted" rule does not delete them at S-R05's close. Two collisions then
   need a decision: S-R05.05 reverts the `tie`/`knot` split B35 depends on, and S-R05.01 deletes
   `confidence.broken`, which B35.02 relies on (reader, S-R05). *Changes:* S-R05 closes on the ledger
   less the thread rows; one fewer track. *Dies, for now:* every foundation P-01..P-15 as something
   the game expresses. **(Jordan: hold or delete for the thread rows.)**
5. **Name an owner for each unowned first break, or cut the clause from the card's Outcome** (the list
   under F). *Changes:* every clause of an Outcome has a position behind it. *Dies:* clauses that read
   well and nothing builds ("continues his own line", "the beaten side leaves", "wrongs and hunger
   become petitions"). *Evidence:* B.1, B.6.
6. **Where an Outcome claims a chain, have the close read the chain, not a count.** Three chains cover
   most of the promise: wrong to verdict to regard; death to claim to grudge; hunger to petition to
   transfer. One seed's chain followed by hand in the close record says more than three counts above
   zero. This re-scopes existing falsifiers; it is not a new instrument. *Changes:* a close shows a
   story a player could follow. *Dies:* closing R-01 and R-07 on counters alone. *Evidence:* C.1, D.1.
   **(Jordan: it raises the bar the plan set.)**
7. **Say in the plan's head what THE NINE is and is not** (F's closing statement). *Changes:* nobody
   reads THE COUNT as "the game is done". *Dies:* nothing. **(Jordan: whether any of F's absences
   becomes a requirement.)**
8. **Correct the cards' stale readings in the same edit as G.1:** R-06.e and R-03.c marked as holding
   (reader); S-R07's "fixed at build"; S-R08's "worth of 0.03", which is the candidate median, while
   picked `oblige` has median 0.47 and is top-scored 81% of the time (reader, S-R08); the six setting
   names; S-R06.01's file name. Also check whether the H-943 question (delay against denial), which
   the reader finds held for Jordan and absent from §7, belongs there [CONFIDENCE: low; I read §7
   once and did not search it for H-943]. *Changes:* a track's author starts from a true base. *Dies:*
   nothing.

## Re-checks I ran, and what I could not do

Re-checked (read-only; `PYTHONHASHSEED=0` where Python ran). **Confirmed:** (1) `war.declared` fires
without drafted hostility, 2 / 1 / 2 at both horizons; (2) `stance.moved` has one emitter and the field
counter reads `field == "stance"`; (3) `unit._friction` is written and never read; (4) "scar" is not a
term of the choice; (5) `coherence.changed` has no emitter; (6) `test_squad_field.py` is absent while
R-04.c5 expects the grid green; (7) the mend loop runs over ration rows (by reading; the on/off hash
equality not re-run); (8) the cycle edges for c2/c3, R07.ch/c2 and c1/COUNT exist as `DEPENDS ON` text
(hardness unjudged); (9) B22.29 contains no retreat; (10) `management_orders` is empty; (11) the plan
names no saving, onboarding or pacing position. **New observation:** (12) what a seed generates at
build (B.2): identities and the map are fixed, attributes and most ledgers are rolled. No re-check
overturned a report; (2) and S-R07 together show the card's own premise ("fixed at build") is wrong.

Could not do:

- The 4-season baseline (`/tmp/claude-0/s/289966943522/scratchpad/baseline/aperture_4seasons_seeds012.txt`)
  finished during my pass (2,721 lines, file time 00:23 UTC). I re-read its three realm blocks for the
  figures above; of the three spine blocks I read only the headlines (0 of 72 built out in each).
- I ran no realm season and no pytest file, by instruction.
- `jordanelias/valoria-game` is not visible from this checkout; nothing here speaks to the Godot side.
- Reader's evidence only, not re-run: the verb-table loader refusal for S-R03.02; B43.11's 1 of 8;
  46 of 46 refusals of `forge`; the 102 scarce runs; the `test_scene_sequence.py` failure; R-06.e at
  83 of 86; the 769 of 7,310 regard pairs; the 82 of 86 scar count.
- I judged the plan from its cards and the v14 rows I opened; I did not open all 329 placed rows.
