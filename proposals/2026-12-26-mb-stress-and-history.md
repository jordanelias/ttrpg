# Mass battle: stress test and historical cases

## Status: PROPOSED (2026-12-26, lane MB). A test plan and, below section 6, its results. Reference only: it resolves nothing at runtime and changes no game behaviour.

## 0. The request (Jordan, 2026-12-26)

> Please stress test mass battle across many scenarios while ensuring robust army unit and troop counts. Diagram every tick for visual analysis, and transcribe within each diagram what changed for provenance. Use historical battle analyses as case studies to simulate and test. Use Opus as required, and plan how to execute this properly

Added by Jordan the same day, while the run was under way (before any case or combined-arms army was fought):

> refer to diagrams from actual military conflicts, from war board games and from total war videogames for references on how to compose army

So every historical order of battle cites its battle diagrams, board-game set-ups and Total War counterparts, and
the combined-arms stress armies are sourced templates (`cases/compositions.json`), not a mix chosen by the author.
Where a game and the history differ, the history is followed and the difference noted.

What changes in `engine/season/`: nothing.

## 1. What is under test

`modules/mass_battle/` as merged on `main`, entered through `massbattle.resolve_field`, the one path the season
reaches. The baseline commit is stamped on every diagram.

The measured tree rolls each cell in contact on its own (`ED-MB-0167`, built 2026-12-26 in
`core/contact_draw.py`; the ledger row still reads `open`).

## 2. Rules fixed before anything runs

1. **Expectations first.** Each historical case states what history says should happen, with its source, as
   machine-checkable predicates in `systems/mass_battle/sim/cases/`, committed before that case is fought. A
   failed predicate is a result. Deployments and predicates are not tuned afterwards; a set-up error that is
   found and corrected is listed in section 6 with the old and new values.
2. **Every case has a control arm** that differs in the one thing the case is about (Cannae with the wings never
   released). A predicate that passes in the control too shows nothing.
3. **Rates need seeds.** A predicate is read over at least 20 seeded fields per arm. One field is an illustration.
4. **Counts are checked on every tick of every run**, diagrammed or not.
5. **No engine change for fit or balance.** A defect that breaks a troop or unit count is fixed, with a test that
   fails without the fix, because robust counts are the request. Everything else is reported.

6. **How a predicate is scored** (set after the case author attacked the first draft, before any case was fought).
   *Holds*: the history arm meets it (`usually`: at least 80% of fields; `rarely`: at most 20%), printed with its
   Wilson 95% interval. *Discriminates*: it holds and the control arm does not meet it; only these say anything
   about the case's cause. A predicate marked `order_check` tests that a standing order was carried out and counts
   for neither. `struck_on` uses the engine's own reading of the arc a unit is struck on
   (`orchestration._arc_of`). `gives_ground` follows the cells alive in both of two frames, so losses at the front
   do not read as a retreat.
7. **Limits known in advance.** One tenth scale leaves many units 1 to 4 cells. `wins` needs the enemy routed or
   conceded, so a field that runs out of bouts passes any "rarely wins". `breaks_before` passes when the second
   unit never breaks. `loss_ratio_at_least` compares shares of each army, not men. "Usually" asks a model to
   reproduce events that happened once. The case author had seen the earlier Cannae probe and knows the engine's
   rules, so the cases are not blind.

## 3. The count ledger (checked on every tick)

| id | invariant |
|---|---|
| C1 | at deployment, each unit holds the troops its order of battle names, and the army their sum |
| C2 | an army's `hp` equals the sum of its units' cell troops |
| C3 | the fall in an army's `hp` over a tick equals the losses attributed to it that tick (melee, volley, pursuit) |
| C4 | no unit gains men; no cell is negative |
| C5 | no cell holds more than its troop type's cap |
| C6 | the number and names of units never change |
| C7 | a unit with no men is routed; a routed flag is cleared only by a rally |
| C8 | the returned outcome agrees with the final state: each share is `hp / hp_max`; each part's `fight_loss` and `pursuit_loss` lie in [0, 1]; captured never exceeds pursuit losses |
| C9 | the same seed gives the same outcome and the same per-tick state, across processes and hash seeds |
| C10 | every cell lies on the field; no cell moves farther in a tick than its pace allows; opposing cells do not interpenetrate at tick's end |

## 4. Scenarios

**Stress (synthetic).**

- Size ladder: mirrored armies at about 200, 1,000, 5,000, 20,000, 50,000 and 100,000 a side.
- Boundaries: each side of the cell floor, the unit rout floor, the four-cell minimum, the unit ceiling and the
  unit cap; fractional headcounts; a one-man unit; an empty side.
- Asymmetry: 3 to 1, 10 to 1, 100 to 1.
- Every troop type against heavy infantry, both seats; mirrored fields with seats swapped.
- Terrain: open, uphill, river crossing, walls.
- Long fields (many bouts), pursuit, rally, capture, missile exhaustion.
- The headcount path (no order of battle), which is what the season runs today.

**Historical.** Cannae (216 BC), Agincourt (1415), Hastings (1066), Zama (202 BC), Pharsalus (48 BC), the Golden
Spurs (1302), Leuctra (371 BC) and Carrhae (53 BC), at one tenth of the sources' numbers, with Cannae also at
full strength. A case is dropped, and said so, if the engine's vocabulary cannot express its deployment.

## 5. Execution

| step | who | output |
|---|---|---|
| 1. Cases and predicates, from sources | one Opus researcher, which does not run the engine | case files and a source note |
| 2. Recorder, ledger, diagrams | main session | tools under `systems/mass_battle/sim/` |
| 3. Stress matrix | main session | ledger violations and anomalies |
| 4. Historical cases, arms and seeds | main session | predicate rates |
| 5. Visual review | Sonnet readers over contact sheets; main session | observations, each naming a tick |
| 6. One adversarial pass | Opus critic over the findings, not over my reasoning | findings that survive |

**Diagrams.** Every tick of one seeded field of each historical arm and each stress scenario. Each frame carries
the map (cells with strength, facing, contacts, broken units), a per-unit table, and the transcript of what
changed since the frame before, each line naming the event or state it came from. Seed sweeps are not drawn; a run
that violates the ledger is. Frames are derived output: they are regenerated by the tools, not committed.

**Looking at them.** The ledger and the anomaly detectors read every tick. Eyes (a model's) read contact sheets
of the historical cases and the ticks the detectors flag, not every frame of every stress run.

## 6. Results
