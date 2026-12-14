# Should Valoria move to Godot/GDScript now? Decision record

Read-only adjudication, 2026-12-14, for Jordan. Trees: `/home/user/ttrpg` at HEAD (main-era checkout), `/home/user/valoria-game` at `6b0df3d` (shallow, 2026-08-19). Reference only (CLAUDE.md §0.05): nothing here is applied. **(run)** means I measured it this session; **(audit)** means a figure from `evidence/2026-12-14-state-of-the-union/` or Fable's rewrite that I did not re-run; **(web)** means checked against current Godot documentation or release pages.

## Decision

**Option B, amended. Do not port the game to GDScript now, and do not retire the Python model.** Python stays the place the game is designed, built and measured until the realm runs. There are three amendments, because B as v14 states it never puts anything into Godot before the end:

1. **Retire what is in `valoria-game` now.** Its 19,516 lines implement a design that has since been retired, and none of it can be carried forward.
2. **Port the parity kernel now,** as a small feasibility probe run in headless Godot. The kernel is the keyed draw, the float rules and the dice-and-σ resolver: about 500 logical lines.
3. **Build the player's seat in Godot early,** as a client of the B41 contract that drives the Python engine over a pipe. The engine port proper becomes a tenth slice after Fable's slice 8, taken layer by layer, each layer proven hash-equal to the Python model on named seeds.

Three reasons carry it:

1. **There is nothing stable to port.** Game code changed by +72,094 / −30,109 lines in the month, against a core of about 38,000 logical lines **(run)**. THE NINE has not moved in eighteen days **(audit)**. In all nine subsystems the mechanism exists but the world never invokes it **(audit)**. Porting now would mean porting the game several times over.
2. **Option A destroys the instruments that can see what is wrong.** Those are the 5,716 tests, aperture, chronicle, storybar, arc, the register and the realm hash. Every diagnosis of the month was made with them, including Fable's "spinning wheels" finding. GDScript has no counterpart an agent can run in this container (no Godot binary here **(run)**), no exceptions, and no module system for the import-discipline guards.
3. **The existing Godot tree is not a head start.** It is built on the Key substrate (a `KeyStore` autoload, 230 references), which ED-IN-0232 retired. It uses integer pools from before the d+σ model, carries 84 compile errors under a ratchet, cannot run its tests (gdUnit4 is not vendored), and pins Godot 4.3 against ED-GO-0002's 4.7 **(run)**. Option A would be a new second implementation of roughly 38,000 lines, started from zero, with no oracle left to check it.

[CONFIDENCE: high on the verdict. Medium on the size and timing of the eventual port.]

## 1. Where things stand (the facts the decision rests on)

**The Python tree** (`ttrpg`). I counted logical lines: code lines, with comments, blank lines and docstrings excluded, by `tokenize` and `ast` **(run)**.

| layer | files | logical lines | port as |
|---|---|---|---|
| `engine/season` core (boot 1,169; data 6,693; decision 1,955; loop 4,770; queries 6,044; seam 2,405; state 2,371; manifest 458) | 78 | 25,865 | logic |
| `engine/season` root (epistemic, gaps, trace) | 4 | 514 | logic |
| `engine/dice_engine` + `engine/substrate` | 13 | 514 | logic, the **kernel** |
| `modules/combat` | 16 | 2,893 | logic |
| `modules/mass_battle` (about 7,000 of it is the generated `contact_table_data.py`) | 35 | 13,970 | about 7,000 logic + data |
| `modules/social_contest`, `settlements`, `fieldwork` | 15 | 1,263 | logic |
| **logic to port** | | **about 38,000** | |
| `engine/season/harness` (instruments) | 38 | 11,229 | **not ported**: stays Python |
| season YAML (24,151 physical lines, of which `hole_register.yaml` is 9,469 and is process data) | 15 | n/a | data: JSON/`Resource`, nearly free |
| `engine/engine_params/*.json` (about 93,000 lines, generated, 12 files behind `--check`) | 13 | n/a | data: read as-is |
| tests (`engine/season/tests` 96k, `tests/valoria` 23.5k, `engine/tests` 1.5k physical) | 411 | n/a | not portable as written |

Physical-line figures ("about 100,000 lines") overstate the logic about threefold, because the core is heavily commented: `fixtures.py` has 1,617 comment lines out of 2,308 **(audit)**. One season of the seed-0 realm (86 people) takes **22 s of CPU** in CPython 3.13 **(run)**.

**The Godot tree** (`valoria-game`), all **(run)**:

- 228 files, 19,516 physical lines of GDScript.
- Autoloads `Meta`, `EventBus`, `KeyStore`, `SceneTimer`, `GameStateMachine`, `GameDirector`. A `Meta` game-state autoload is what §C.12 rejection 1 forbids, and the Key substrate is retired.
- `CoreResolver.gd` rolls integer pools through `RandomNumberGenerator.randi_range`. There is no σ-leverage, no fractional pool and no keyed draw.
- Nothing mirrors `engine/season`: no tenure, verb table, rosters, write gate or `content_hash`. The only file it reads from the oracle is a hand-copied `game_constants.json` (7 keys).
- CI does a headless open of the project with a compile-error ratchet (baseline 84), a constants-parity script, and naming greps.
- The 13 test suites extend `GdUnitTestSuite`, which is absent, so CI excludes them.
- The README says 4.6, `project.godot` says 4.3, CI fetches 4.3, and ED-GO-0002 rules 4.7.
- Last commit 2026-08-19. `assets/` is 28 KB.

**What has already been done for an eventual port** (why B is cheap to keep):

- The draw is a pure function of a key: `H(seed, tick, subject, purpose)` is BLAKE2b, 8 bytes (`state/ids.py:14`), re-mixed per ordinal (`dice_engine/draw.py`), with no generator object (§C.12 rejection 4, amended 2026-11-12, A-30).
- Float sums and transcendentals have one owner each, with ulp-bounded vectors (`fmath.py`, `engine/tests/test_fmath.py`). Twelve bit-exact draw vectors include keys ≥ 2^63 (`engine/tests/test_draw.py:111`), and there is a σ-leverage parity golden (`engine/tests/goldens/sigma_leverage_parity.json`).
- Ten typed exports sit behind `--check` (nine green, `mb_contact` red **(audit)**). §C.12 gives the Godot mapping and five idioms to reject; B03g landed the four early port checks, including `references/engine_series.yaml` ("4.7"). The two-process `test_go07` gates hash order **(audit)**.

**What has not been done:** B41 is open. No `port_oracle` harness exists (B41.06 builds it). The loop has no entry point of its own (`boot/realm.py`, `decision/sheet.py` are reached only from the harness and tests) **(audit)**. No GDScript of the current model exists anywhere.

**Rulings in force** (checked in the ledgers):

- **ED-GO-0001** (2026-08-14): the GO lane is active.
- **ED-GO-0002** (2026-10-09, Jordan): the engine is the 4.7 series. `valoria-game`'s `project.godot` and CI pin are "owed a move to this series".
- **ED-GO-0003 to 0006** were never allocated: the lane's `next_free` is 10, and the ids appear nowhere.
- **ED-GO-0007 to 0009** are reserved for B41 (`v14:459`), not written.
- **ED-1050** (resolved 2026-06-30): a port never corrects its oracle in place.
- **CLAUDE.md §5, §6, §7** and **§0.05** (prose is reference; code is the mechanism).
- **§C.12** (RATIFIED under ED-IN-0204).
- **ED-IN-0232**: anything key-based is retired.
- The 2026-12-14 rulings: nothing ships inert or off; re-pin only after a group of batches; run the lane, not the whole suite; delete tools whose subject has died.

**Godot facts** **(web)**: 4.7.2 (2026-08-18) is the latest 4.7 patch (4.8 stable reported 2026-12-10 by secondary sites only [UNVERIFIED]). `HashingContext` offers MD5, SHA-1 and SHA-256 only: **no BLAKE2b**. `Dictionary` preserves insertion order; typed dictionaries exist. `OS.execute_with_pipe` gives read/write stdio to a child process. gdUnit4 has a command-line runner and a GitHub Action (v6 needs ≥ 4.5). GDScript throughput is in CPython's class, on secondary and dated evidence [CONFIDENCE: low]. No `try/catch`; `assert` is compiled out of release builds (§C.12 already records both).

## 2. The options

- **A. Port everything now, work in GDScript, retire the Python model.**
- **B. Keep Python as the working oracle; port behind the gate (v14 as written).**
- **C. Hybrid: port selected layers earlier.**
- **D1. Godot front end over the Python engine as a sidecar process, for development only.**
- **D2. The same sidecar as the shipping architecture,** never porting the engine. GDExtension/C# are variants of A, with a compiled language in place of GDScript.

**The decision is B, plus the parts of C and D1 that pay:** C for the kernel only, and D1 as a development scaffold for the seat. D2 stays open as a fallback at no cost, because the contract the seat is built against is the same one a GDScript engine would sit behind.

## 3. Decision criteria and the evidence on each

| criterion | A: port all now | B as v14 | **B amended (chosen)** | D2: sidecar forever |
|---|---|---|---|---|
| **1. Moves THE NINE and the realm soonest** | Stops design for the length of the port, then resumes in a weaker toolset. Every slice of Fable's plan waits. | Fable's slices proceed. | Same as B. The GO lane works in another repo, so it is lane-disjoint and costs the slices nothing. | Same as B. |
| **2. Agent productivity** (Jordan directs; agents write) | Loses pytest, `ast` guards, the harness and 22 s seasons. Gains a headless binary to fetch in every session (none here), gdUnit4 and weaker refactoring and lint tools [UNVERIFIED for 4.7 syntax]. No exceptions, so every refusal is a hand-written `Result`. | Full Python tooling. | Full Python tooling for the game. GDScript only where it is small and has fixed vectors. | Full Python tooling. |
| **3. Determinism and verification** | The keyed draw must be re-proven with no oracle. Hash pins restart from nothing, and there is no second reading to compare. | Realm hash, two-process test, vectors. | The same, plus a GDScript kernel proven bit-exact on the same vectors, which is the riskiest port assumption tested at about 1% of the cost. | Single implementation, so there is nothing to drift. |
| **4. Size and risk of the port** | About 38,000 logical lines, likely 50,000 to 65,000 GDScript lines [CONFIDENCE: low on the ratio]. Done against a target that turned over about 100,000 lines in a month. The 121,000 test lines are re-ported or lost. | Port once, late, against a frozen contract and pins. Drift risk lives in the interval. | As B. The interval's drift is bounded by the kernel probe and the contract freeze (GO-15a). | No port. The cost moves to packaging. |
| **5. Player's seat and legibility** | A real UI, but only after the port: the seat arrives last. | Text transcript until the end (Fable: "no playable loop before the end"). | **A Godot seat from slice 7's opening, on the live Python engine.** Godot is used for what has no Python counterpart (scene tree, UI, signals), which is the one place it is not a second implementation. | The same seat, permanently. |
| **6. Reversibility** | Low: the oracle, its tests and its instruments are retired. | High. | High: each step deletes only what has died. D2 or a GDScript engine stays choosable at slice 9's opening; retiring the oracle (A) at step 12. | High until shipping. |
| **7. Fits the rulings** | Contradicts §5 (exporters lose their consumer), §7 ("the Python model is the oracle the port validates against") and ED-1050's premise. Needs §C.12 re-read and CLAUDE.md §3/§6/§7 rewritten. | Fits. | Fits. Amends one §6 sentence and the HANDOFF_GO pointer (agent-revisable). Needs Jordan's go-ahead only for a wholesale delete in his other repo. | Would overwrite §C.12's GDScript mapping and §6. Reserved, not chosen. |
| **8. Shipping** | Native Godot export everywhere. | Same, eventually. | Same, eventually. | Desktop only. Ships a Python runtime beside the game; no web, mobile or console [CONFIDENCE: medium]. |

## 4. The reasons, by consequence

**For the game.** Today's problem is mechanisms that exist and are never started in a realm **(audit)**. Fable's slices 0 to 8 are the cure, and each is read by Python instruments (`aperture`, the L and D legibility tables over `storybar`, `arc` and `chronicle`, `register --requirements`). A port would spend months reproducing a world that is static today (no deaths in four seasons, 95% witness bookkeeping), then resume the real work without the instruments. THE NINE, narrative and arcs are design problems, not language problems; none is blocked by Python. What is missing is a seat a player can sit in, which the amended plan builds in Godot early.

**For Jordan's way of working.** Jordan directs and agents write, so the deciding factor is what an agent can verify by running, not what a human would enjoy writing. In Python, an agent in this container runs the lane suite in seconds to minutes, a season in 22 s, and the `ast` import and token guards that hold Layer 1. In GDScript, an agent must first fetch a Godot binary (none is installed here). It then works without exceptions (`assert` vanishes in release, so refusals are hand-threaded `Result`s), without a module system (the "`engine/` imports no subsystem" proof becomes a path scan), and with gdUnit4 in place of pytest. Agents are, by my judgment, less fluent in GDScript [CONFIDENCE: medium; not measured]. The month's diagnosis was "process outweighs code" **(audit)**: a language switch keeps the ceremony and loses the instruments. Fable's slices cure the ceremony in either language.

**Determinism and replay.** The oracle has already paid most of the parity tax (keyed draw, `fmath`, gated two-process hash equality). The remaining port hazards are few and known: **BLAKE2b**, which Godot lacks (write it in GDScript with masked 64-bit shifts, or move the oracle's mix to SHA-256 as one re-pin at a slice boundary); **`Fraction`** in 8 files (fixed point, as §C directs); **set iteration** at 343 `frozenset(` sites (sort wherever order matters; the two-process test shows seed 0, one season, is order-independent); **float32 `Vector2`** (never for game quantities). Each has a vector or test to prove it against. Under A, none would.

**The cost of the oracle discipline against the cost of drift.** Its three costs (exporters with `--check`, a contract freeze, behaviour pins re-recorded when behaviour moves) already exist or are scheduled in B41. Drift needs both sides changing; the amended plan holds the engine port until after slice 8, and the two early GDScript pieces either change rarely (the kernel, stable since B06) or have no Python twin (the view). ED-1050's rule ("fix canon via the ledger and re-export") stays the drift procedure.

**What option A loses:** 5,716 tests (about 121,000 lines; in GDScript, another implementation larger than the game); the harness (11,229 logical lines, including `m1_acceptance` and `register --requirements`); the exporters and `--check`s (with one implementation these become unnecessary, A's one real simplification); the hole register; the lane suites and ratchet. Rebuilding the instruments alone is of the order of a quarter of the port, and without them no realm falsifier exists.

**Size and order of the eventual port.** Measured above: about 38,000 logical lines of logic, while the data (24,000 lines of YAML and about 93,000 of generated JSON) loads as JSON almost free. The order follows the dependency graph `04` §A.2 describes, and each layer has a falsifier that already exists or that B41 builds:

1. kernel
2. data loaders on the exported registries (boot invariants)
3. state + boot (realm build hash)
4. queries + decision (offer digests)
5. loop + seam + manifest (one-season realm hash)
6. modules, each pinned at its own entry (B41.08): combat, social contest, settlements, fieldwork, then mass battle

**Risk.** Under A: a second implementation of about 38,000 lines with no reference, whose own tests encode the porter's model of it (§0.1: "targeted-green is not validation"). Under B: drift, and an oracle that is never ported. The amended plan bounds both: the kernel probe tests feasibility early, the seat makes Godot real from slice 7, and slice 9 stops on hash equality per layer at seeds 0, 1 and 2.

**Performance** [CONFIDENCE: low]. At 22 s per season in CPython, a GDScript engine of similar speed gives a tolerable but not good season-end wait. GDExtension (C++) for hot queries is the escape, measured at slice 9. It does not change today's decision.

## 5. The counter-cases, stated fairly

**For A (port everything now)**, with the answer to each:

1. *One implementation: no exporters, no parity tax, no drift.* Holds only once a GDScript engine exists, and none does: `valoria-game` implements a retired design. So A means writing the second implementation now, discarding the first and its tests, and changing the new one at about 100,000 lines a month.
2. *The game ships in Godot, so all Python is scaffolding.* True of the end state, wrong about timing.
3. *Python work can drift into shapes GDScript cannot express.* Already constrained (keyed draw, `fmath`, typed refusals, §C.12), and the kernel probe tests it.
4. *Jordan can judge gameplay only by playing it.* Met sooner by the Godot seat over the Python engine than by a port.
5. *The oracle apparatus is part of the month's process mass.* True, but the remedy is Fable's slices, which work in either language.

**For D2 (ship the Python engine as a sidecar, never port).** The cheapest route to a shipped desktop game, with precedents among strategy games that embed Python [CONFIDENCE: medium, not re-checked]. Rejected for now, not killed: it overwrites §C.12 and §6, gives up non-desktop platforms and adds a runtime to package. Because the seat is built against the same contract either way, choosing D2 at slice 9's opening wastes nothing spent before then.

**For C taken further** (port the decision layer or loop early). These are the layers Fable's slices 1 to 5 rewrite, so porting them now is A's error in miniature. Only the kernel is stable enough.

## 6. Fit with Fable's rewrite (v15's nine slices)

The decision fits Fable's rewrite and adds to it in three places; it supersedes nothing Fable decided:

- **(a) GO-lane steps parallel with slice 0** (retire the stale tree; port the kernel). Fable could not see the Godot side.
- **(b) Slice 7 gains a Godot client** over the B41 contract half Fable already opens after slice 0. Slice 7's two-policy falsifier is read through the Godot seat as well as the Python one.
- **(c) A tenth slice, "9. The port"**, after slice 8, because the behaviour pins are only worth porting against once THE NINE has been read on a running world.

Fable's critical path (0, 1, 4, 5, 7, 8) is unchanged.

## 7. Sequenced plan (amendments to v14 / Fable's v15)

| # | what | lane, repo | falsifier (run, named seeds) | gate | deleted when |
|---|---|---|---|---|---|
| 1 | **Record the decision**: ledger row `ED-GO-0010` (next_free 10 → 11), `HANDOFF_GO.md` Open rows, CLAUDE.md §6 sentence (edits in §8) | GO, ttrpg | none (process) | `validate_ed_citations` green | — |
| 2 | **Retire `valoria-game`'s tree.** Delete `autoload/`, `systems/`, `scenes/`, `resources/data_types/`, `tests/`, `docs/`, `tools/check_constants_parity.py`, `.godot-compile-baseline`. Keep `assets/` (28 KB) and the naming job. New `project.godot` on the 4.7 series (ED-GO-0002); CI fetches 4.7.x headless; gdUnit4 vendored; the compile job is zero-tolerance | GO, valoria-game | headless `--editor --quit` reports 0 parse or compile errors; an empty gdUnit run exits 0 | CI green on 4.7 | at once: the subject (Key substrate, pre-d+σ resolver) died by ED-IN-0232; the git history is the record |
| 3 | **Export the kernel vectors as data.** The twelve `U_VECTORS`, `SAMPLER_VECTORS` and the `fmath` vectors move from test literals to a JSON under `engine/engine_params/` behind an exporter with `--check` (§5); the tests read it | GO, ttrpg | `--check` OK; `PYTHONHASHSEED=1 … --check` OK; `engine/tests/test_draw.py` and `test_fmath.py` pass reading the JSON | lane `-m engine` | nothing |
| 4 | **Port the kernel**: `H`, `H2`, `Draw.u` and the samplers, `fmath`, `degree_from_net`, `sigma_leverage` (about 500 logical lines + BLAKE2b). §C.12 shapes: plain functions, no `Node`, no global RNG | GO, valoria-game | headless gdUnit: all draw vectors **bit-exact**, including keys ≥ 2^63; `fmath` within the stated ulp bound; `sigma_leverage_parity.json` reproduced. Control: one flipped key bit changes the word | CI green | if BLAKE2b proves impractical: the oracle's mix moves to SHA-256 at the next slice boundary (one named re-pin under the 2026-12-14 group rule), and step 4 re-runs |
| 5 | **Fable's slices 0 to 6, as written**, in Python | per slice | per Fable | per slice | per Fable |
| 6 | **B41 contract half** (B41.02 to .05, .07, .11 to .13), after slice 0, as Fable already places it; GO-15a freezes the contract | GO + IN, ttrpg | B41's own gates (hash EQUAL; `export_oracle_pins --check`) | B41.13's freeze row (`ED-GO-0007`) | nothing |
| 7 | **An entry point for the loop** that speaks the frozen contract as JSON lines on stdio (one `Situation`/`Offer` out, one pick in), composed on `play_surface.dispatching_chooser` and B41.04's `canonical`. This is the entry point the audit says the port must supply; it starts in Python | IN, ttrpg | a scripted client at the seat over the pipe produces the same realm hash at seeds 0 to 2 as `take_ranked` in-process. Control: a different pick policy gives a different hash | lane `in_season` | — |
| 8 | **The Godot seat (slice 7)**: `game/` scenes render `Situation`, `Offer`, journal and recap, and send the pick through `OS.execute_with_pipe`. View layer only; no game rule in GDScript | GO, valoria-game | headless Godot drives two seasons at seed 0 through the pipe; the Python realm hash equals step 7's for the same pick list; slice 7's two-policy falsifier read through it | CI green; Jordan plays one season | the sidecar client is replaced at step 11, not deleted before |
| 9 | **Fable's slice 8 (the count)**, plus B41's behaviour pins (B41.06, .08 to .10, .14) re-recorded on the slice-8 tree | full gates, once | THE NINE by each conjunct's argv | slice 8's stop | — |
| 10 | **Slice 9, the port, by layer**: (a) data loaders on `season_registries.json` / `sim_params.json`, twelve boot invariants abort on failure; (b) state + boot: `build_realm(s).content_hash()` equal at s = 0, 1, 2; (c) queries + decision: B41.05's offer digests equal per deliberation; (d) loop + seam + manifest: the one-season realm hash equal; (e) modules at their own entries (B41.08): combat, social contest, settlements, fieldwork, mass battle (the contact table as JSON), then the realm hash at four seasons | GO (producers in worktrees), valoria-game | each layer: hash or digest **equal to the oracle pins** on seeds 0, 1, 2; a red is fixed in the port, or in canon via the ledger and re-exported (ED-1050), never hand-edited | per layer | — |
| 11 | **Swap the seat's back end**: the Godot seat calls the GDScript engine directly; the pipe client is deleted | GO, valoria-game | step 8's two-season run gives the same hashes with no Python process. Timing recorded; GDExtension for hot queries only if a season exceeds a ceiling Jordan names | CI green | the stdio client and step 7's entry point (if nothing else reads it) |
| 12 | **Decide the oracle's future (retire it, i.e. A, or keep it)**, on two readings: game-code churn per month as a share of logical lines (today about 100% **(run)**), and whether THE NINE holds on the ported engine. Until then the Python model stays the oracle and the design bench; the harness keeps reading it | Jordan, on a one-page reading | — | Jordan's word | if A: exporters and parity tests retire with `FORK:` rows; harness instruments re-pointed or retired |

## 8. Exact edits this decision requires (listed, not applied)

1. **`registers/editorial_ledger_go.jsonl`**: append `ED-GO-0010` recording this decision (Python stays oracle and working tree; `valoria-game`'s Key-based, pre-d+σ tree retired under ED-IN-0232; kernel ported early on exported vectors; seat in Godot over a stdio contract; engine port is slice 9), citing ED-GO-0002, ED-1050 and CLAUDE.md §5/§6/§7. `references/id_reservations.yaml`: GO `next_free` 10 → 11.
2. **CLAUDE.md preamble**: delete the clause "and `project.godot` and the CI pin in that repo are owed a move to it" once step 2 lands. The ED-GO-0002 pointer stays. Net −1 line against the 645 cap.
3. **CLAUDE.md §6**: replace "porting beyond the combat slice waits on the port gate (batch `B41-go-port-gate` …)" with "porting the engine waits on the port gate (the active plan names it); the parity kernel and the view client, which have fixed vectors or no Python counterpart, are exempt". No line added. Agent-revisable: §6 carries no RULED mark.
4. **`registers/handoffs/HANDOFF_GO.md`**:
   - Open rows for steps 2, 3, 4, 7 and 8, each pointing at `ED-GO-0010`.
   - A standing order: "do not port engine layers before slice 8 closes".
   - Re-point the port-gate row from `v12_part2`/`part29` to the active plan.
5. **The plan (v15 if Jordan adopts Fable's rewrite; otherwise v14 §8.1, the GO row)**:
   - Add the GO-lane steps 2 to 4 beside slice 0.
   - Add steps 7 and 8 to slice 7's "absorbs" and falsifier.
   - Add slice 9 with step 10's five layers and their falsifiers.
   - Add step 12's decision reading.
   - B41.14's exit lines name step 10's pins as their consumer.
6. **`CURRENT.md` "Godot conversion" row**: name `ED-GO-0010` beside ED-GO-0001/0002, and drop "`godot_conversion_strategy_v1.md` — PROPOSED, intent only" if item 7 is taken.
7. **`godot/godot_conversion_strategy_v1.md`** (PROPOSED, never adopted; its Gate-0 premise, the Key spine, is dead): retire with an exact-file `FORK:` row in `references/restructure_ledger.md` when item 5's plan is adopted (§2: adoption retires what it supersedes). The six other `godot/*.md` keep their STALE banners; out of scope.
8. **`valoria-game`**: step 2's deletions and `project.godot`/CI on 4.7. Its README's "Godot 4.6" and "Phase 0/1 complete" are rewritten to point at ttrpg's `CURRENT.md`.

**Rulings this decision overrules:** none. ED-1050, §5, §6's rule, §7, §C.12, ED-GO-0002 and the 2026-12-14 rulings all stand. Option A would have overruled §7 and the premise of ED-1050 and §5, and needed §C.12 re-read. That is a further reason it needs more than a preference.

## 9. The §0 ladder: what survives for Jordan

- **A versus B:** answered by the architecture (rung 5) and by §7's ruled text (rung 3). Not escalated.
- **Retiring `valoria-game`'s code:** irrelevant by rung 2, since its subject was retired by ED-IN-0232. But it is a wholesale delete in a separate repository whose history is Jordan's. **Needs his go-ahead to execute, not a design ruling.**
- **D2 against an eventual GDScript engine:** a real fork, because it decides platforms and the shipped architecture. **Deferred by construction to slice 9's opening** (step 10), where it can be decided on evidence (THE NINE read, the kernel proven, the seat played). My recommendation is a GDScript engine, because §C.12 is ratified and native export reaches every platform.
- **If Jordan wants to play something sooner than slice 7:** the seat (steps 7 and 8) can open right after slice 0 and B41's contract half. That reorders only the GO lane and costs nothing on the critical path. Say so if wanted.

Nothing else survives. The decision overwrites no ratified canon.

## 10. What I could not verify

- Godot 4.8 stable on 2026-12-10: secondary sites only [UNVERIFIED]; ED-GO-0002 rules 4.7 either way.
- BLAKE2b in GDScript: integer overflow semantics on 4.7 not checked [UNVERIFIED]; step 4 answers it, with the SHA-256 fallback named.
- GDScript speed against CPython here; gdtoolkit maturity for 4.7 syntax; `OS.execute_with_pipe` in 4.7 (documented for 4.8) [all UNVERIFIED].
- The 1.3 to 1.8× GDScript line ratio and agents' relative fluency are judgment, not measurement.
- `valoria-game` CI results were not read (CLAUDE.md §11); the clone is shallow at one commit.
- The 22 s season is one run at seed 0, one season, on this container.

[CONFIDENCE summary: verdict high; the reasons high; port size medium; GDScript performance low; timing of slice 9 low, since no slice has run.]
