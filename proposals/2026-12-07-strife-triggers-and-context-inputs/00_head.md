# Strife triggers, and era, regime and strife as inputs to seats, offices and factions

## Status: RATIFIED by the merge of PR #668 (ED-1094, Jordan, 2026-12-14: "ratify the design and merge entirety"); design only, resolves nothing at runtime (CLAUDE.md §0.05). Rulings J-1 to J-6 are Jordan's; the design below is SUPERSEDED IN PART by the ruled design in `10_design_ruled_part1.md` to `_part4.md` (Fable's rulings R-1 to R-27 and R-15b on Jordan's delegation, then the Stage 0b and parity rounds): where they disagree, the ruled design governs, and §2's held clock, Rung stamp and `mandatory` mark are RETIRED by R-1, R-2 and R-25. The three calls held back at landing (the requisition licence, the `aggrieved` row's `steps` value, `turmoil_vassal_war_on`) were ruled at ED-WR-0025 on Jordan's delegation. Ledger rows: ED-WR-0024, ED-WR-0025, ED-IN-0408.
## Lane: WR (one batch, `B51-wr-context-inputs`); the carrier it stamps through is IN's (B38.61's `mandatory` mark on `world_q._stamped`, B11F2.07's barrier).
## Reconciled 2026-12-07 against workplan v14 (head chapter 16, §8; v12 parts 32_cont, 34, 35_cont, 40 to 41_cont), PR bodies #664, #665, #666, and the tree at `982b2ea`. The plan text is `workplans/valoria_master_workplan_v14_part4.md`; this file holds the design and the reasoning, not the positions.

**What this is.** The rulings of one session, the design they imply, and how that design was reconciled with what v14 already schedules, written once so the next session does not re-derive it. It adds no code.

## 1. Rulings (Jordan, 2026-12-07, as stated; wording is the session's)

| # | ruling | what it supersedes or amends |
|---|---|---|
| J-1 | A constitution, an institutional decree or a parliamentary decree may make acts available or unavailable. | v14 Will-not-fix (5), "courts blind to era and regime" and "a decree orders nothing". `ED-IN-0352` (3) is not touched: it bars a flow reading from obstacles, pools and draws, and a constitution or decree is a carried fact, not a reading. |
| J-2 | A strand may end by lapse as well as by terminal move. | The strife master §1, §4 ("No timer retires a flow") and R6; `30_WR_C`'s "no timer retires one". |
| J-3 | Factions, offices and seats receive inputs from era, regime and strife, and the six chooser channels and the court context are all affected. | The master's sentence "Flows never write a faction's goal rows". |
| J-4 | A threshold on weighted, aggregated state may trigger a strife code as an organizing event, so that the context justifies it and carries the content procedural generation needs. | The master §1, "none of it triggered"; audit 30 §5.3's refusal of a director (that refusal was of a pacing director, which this is not). |
| J-5 | The aggregate is over characters' held states, not their decisions, and the gate is context (rung, side, office, constitution), not the study's categories. | none |
| J-6 | Revolt and uprising are possible and never favoured: "M2: ensure that there isn't a specific bias for revolt and uprising, just that it's possible" (Jordan, 2026-12-10). | Meets: no private term for `riot` or `evade / defy`; one `riot` subject per (cohort, place); the `aggrieved` occasion answered by `petition` alone; the `turmoil` clock counting every outcome of a contest of force; the holder's own `defiance` occasion answered by concession or force alike; a landing falsifier paired by seed against a placebo (ED-WR-0024; part 4). |

A-84's held list (v14 §11.2: "five sentences of the strife master") gains R6, "No timer retires a flow", "none of it triggered" and "Flows never write a faction's goal rows" (written into v14 §8.6 by this reconciliation). The master's text is not edited here: it is a ratified design document whose rewording is held for Jordan (A-97).

## 2. The trigger (J-4, J-5), as reconciled

**[SUPERSEDED IN PART, ED-WR-0024]** by `10_design_ruled_part1.md`: the trigger is each holder's own grievance read person-side (R-1), the one cross-person reading is the gathering behind the Layer-1 exception at ED-IN-0408 (R-15), and the held clock below is not built. The text below is kept as the reconciliation's record.

**The law it keeps.** `T-b`: "a threshold may change what can be chosen; it may never produce an outcome." AX-1: no threshold is the subject of a decision. `T-a`: an aggregate is a function, never a field. So a trigger does one thing: **it forces an occasion.** Where a reading crosses its band at a rung, each person whose home lies under that rung has the rung's referents stamped on his first question with the `mandatory` mark (`Question.mandatory`, B10.71; passed to `_stamped` as B38.61 does for a vacant head seat; A-47: "a threshold may open a mandatory scene, never decide it"). Which verbs form on those referents, and whether any is chosen, stays the person's: the event exists only if someone acts.

**Cut in reconciliation: the `hazard` mode.** The first draft let SH and DN be "hazards whose rate rises with the reading". A natural shock or a death whose rate rises with grievances is a held-state reading driving matter or bodies, which AX-5 lists as moving by themselves; and those motions already have one owner each (B21s.01 reads SH off the season draw and the larder; B37.10 wires illness into `body_hazard`). A trigger family that also drew hazards would be a second owner (CLAUDE.md §8). SH and DN reach strands through those producers; a trigger may then force an occasion on what they leave (a dearth, a vacant seat).

**The stamp is a named term, not a rostered worth.** Every splice term of `questions_for` is a named member of `OCCASION_TERMS` appended at the end (v14 B48.01; head §8.4 (2)), and `_stamped` refuses a name the tuple does not list; so the trigger's stamp is the term `strife_trigger`, appended there, marking the question `mandatory` as `reached` (B12b.13) and `occasion` (B21d.06) already do. What v14 `D-6` refuses is an `occasion_answers` row (a rostered worth through the seventh term) for a producer that reads the store rather than the person's own ledger; the trigger gets no such row. Whether one may ever attach is v14's held Layer-1 reading **L1-R1** (`04` §C.11, PART D row 2; ED-IN-0292, H-207). `ED-IN-0352` (4): the World-first `questions_for` route needs no Layer-1 hunk.

**The trigger family it composes on (precedent, ladder step 4).** B21d.06 (CR-89 (3)) already owns a threshold family: `rosters.yaml: tables.clocks` rows with named bands (`bands: [{name, at: <Fixtures key>}]`), `tables.clocks.triggers` rows (`<switch>: {bands: [[clock, band]], verbs: […]}`), `data/rosters.py::_load_triggers`, `band_reached`, `check_clock_bands`, and `world_q.declare_occasion` with the mandatory mark. B12b.13 owns the other shape, a tally (`tally_axes`, `tally_reached`), but a tally is one holder's own count, never summed across holders, and J-5's aggregate is across the holders under a rung. So a strife trigger is:

| piece | where |
|---|---|
| a **held clock**: a `tables.clocks` row whose source is `held: {kinds, rung_kind}` in place of `feeders`, its value `world_q.held_clock(w, clock, rung)`, the live claims of those kinds held by the living persons under the rung, computed when read and never stored (`T-a`), by rung, never by a named person (`ED-IN-0352` (5)) | `rosters.yaml: tables.clocks`; the clock row loader gains one key |
| its **bands**, named, `at:` a `Fixtures` threshold: **content, Jordan's** (P11), drafted | `data/fixtures.py`; `check_clock_bands` refuses an unregistered key |
| a **trigger row** over that clock's band, its switch a `Fixtures` boolean shipped off, its `verbs` the lean | `rosters.yaml: tables.clocks.triggers` |
| the **code** it belongs to | `harness/strife_moves.yaml` (`trigger:`), checked by a harness test; the loop never reads that file |

A second table (`strife_triggers:` with its own raw-number `band`) would be two ladders for one quantity (CLAUDE.md §0.06) and is dropped, as are the first draft's `side` and `weight` keys (no loop reader would read them).

**Gates are context.** The rung (`rung_kind`), the office (the answering verb's own formation and remit) and the constitution (the admission conjunct of §3) gate who acts. The study's categories are not a gate.

**Cost.** Readings are computed once per lap at the barrier the driver already builds for `questions_for` (B11F2.07's `_questions_at_barrier`), only while some strife switch is on; `queries/cache.py` is not used (`T-a`).

## 3. Constitution and decree as availability (J-1)

- **State.** A constitution is a carried fact. One reader, `world_q.constitution_in_force(w)`, returns the key of `arrangements.yaml: context.constitutions` that holds; it replaces `seam/wrappers/sigma.py`'s `REGIME` constant and ships reading the authored default (`default_constitution`, `crown`, today's constant: HASH EQUAL). **A constitution changed by a Record is designed first (B51.52)**, not built: no form row can be written whole yet (B32.01's schema needs a `made_by`, a `grantor_act` and a seat no ruling gives, and a new `issue` form widens `issue`'s fan, a mover, B32.05), and B32.04's `in_force` reads formed instruments, not a rung scope. [ASSUMPTION; medium; Jordan to correct; revert: none needed until B51.52 lands.]
- **The word.** The table's key `regimes:` names a form of rule (crown, theocracy, commune). The strife master's R13 rules that a regime "is not a political regime"; v14 §4 keeps *regime* as Jordan's word for a camp of shared opinion (A-82, A-83), and its code name is `creed_bodies` (B38.17). J-1 supplies the word for the form of rule: **constitution**. So the key becomes `constitutions:`. Taken by ladder steps 3 and 4, listed for overrule.
- **Availability, one owner.** `world_q.lawful(w, verb, row=None)` decides: refused `unlawful` where the constitution in force names the row (its `unlawful`, the rule `_lawful` holds today, moved whole) or the verb (a new `unlawful_verbs` list, shipped empty); it is a world-only stem in `data/requires.py` beside `consent`, a conjunct of the licence's admission and never a re-test of it (`world_q.consented`). `_lawful` (`sigma.py`, proceedings) becomes a caller. **A statute or institutional decree that forbids is designed first (B51.52)**: no `record_kinds.decree` exists; `record:decree` mints a `resolution`, the same kind the licence reads, and record kinds' keys are exact, so a forbidding clause needs every mint site named; `issue`'s `dispensation` is the institutional decree, and B32's `forbears` is a breach, not a refusal. **Precedence** (B51.52's starting position): constitution, then statute, then institutional decree, then a seat's own grant; a lower instrument may narrow what a higher one allows and never widen it. [ASSUMPTION; medium; precedent: rank and `appeal`; Jordan to correct.]
- **A decree orders something.** B32.05's entry check owns whether a complied writ performs its form (v14 `D-27`); B51 reads the same Records as availability and builds no second order reader.
- **Parliamentary licence in play.** B24a.01 (merged, `74fc1c0`) licenses `give` and `requisition` by a council's count (`world_q.consented`, the one owner), but no act mints the `resolution`. **That route is Batch B50-sc-licence-route** (v14 part 3, lane SC, Jordan's ask of 2026-12-07); this design points to it and builds none of it. A decree that makes an act available is that licence; `lawful` only bounds it (refusing first what the constitution forbids).
- **Court strife and era.** The court table's strife and era deltas (`turns`, `unrest`, `standard`, `gravity`) act on a proceeding's difficulty. `ED-IN-0352` (3) bars a flow reading there "except where Jordan rules that a draw reads a strife level". Only Jordan can rule that exception, so the strife carrier is one BLOCKED position (B51.06). The court table's `eras:` (faith, trade) is not a flow reading, so the bar does not reach it; it is a third sense of *era*, not the period of rule `world_q.Era` reads, and no tree field names an era of faith or trade (the `[HOOK]` above `ERA, REGIME, STRIFE`). Closed by ladder steps 2 and 5: nothing exists for it to read, and a carrier invented here would be content no source gives (P11); `ERA` stays a constant.

## 4. Receivers (J-3)

AX-1: a faction, office or seat receives an input through the persons who hold it, or through the seat's own carried state (remit, grant, `power`). No position writes a faction's goal rows: J-3 is met through holders, and a flow writing authored goal data would be a world-derived write of a value with another owner (AX-4). [ASSUMPTION; medium; Jordan to correct.]

| channel | era | regime (a camp of shared opinion) | strife | owner, v14 |
|---|---|---|---|---|
| 1 on the table (stamps) | a vacant head seat, mandatory for one who may claim | own-side creed | the trigger; the within-stamp | B38.61; B38.53; **B51.04**; B11F2.07 (CR-100) |
| 2 order (`attention_key`) | the `mandatory` mark sorts first | — | the same mark | B38.61; **B51.04** |
| 3 toward whom (`regard`) | — | the custom lean through `axis_w` | dues unmet, waiting | B38.23; B38.07, B38.09 |
| 4 whose word (`_credit`) | — | `commensurate` or `accord`, one switch `credit_form` | — | built (`regime_gain`); B38.22 |
| 5 manner (`projected_axes`) | — | the custom lean, the same vector as channel 3 | — | B38.23 (`30_WR_G` commit 2 was completed by `31_WR_A`: B38.20) |
| 6 odds (`View.odds`, `refused_before`) | not designed | not designed | not designed | **B51.51**, DESIGN-FIRST |
| court context | — (a constant, by the ladder) | the constitution's `power` per authority, `unlawful` | — (BLOCKED) | **B51.01**, **B51.02**; **B51.52** (Records); B51.06 |

**One quantity, one reader.** Channels 3 and 5 already share one vector (`deliberation_memo`'s `_AXIS_W`, B38.23); channel 4 reads `commensurate` or `accord` behind one switch (B38.22): two ladders for one quantity are not built. The constitution reaches the court through one reader (B51.01). The dose of each channel is read once per channel (B51.07), a reading and not a standing instrument. `decision/` reads nothing new (AX-2): every input arrives as a stamp, a mark, a View slot B38 already adds, or an admission refusal.

## 5. Strand lapse (J-2)

A strand **lapses** when three things hold: it is dormant (no living person holds it: B38.64's reading, memory, AX-5's fading); **no open referent** (no live restraint, no war between its parties, no docketed matter: the test `world_q._concluded` already applies, called, not copied); and it has had no move for `strand_lapse` seasons. Memory alone ends a strand one person remembers badly; a clock alone ends a live matter; and a strand whose restraint is still live is dormant in memory but not over (B38.64's own test plants that world). The count is `T-c`-compliant: it was wound by a nameable act (the last move, by a person) and a new move resets it. A new move on a lapsed strand revives it: `storybar --strands-life`'s season snapshot (B38.64's mechanism for `revived`) counts it, and the strife instrument reads that count as XP (the study's "trouble persists", today a gap). `strand_lapse` ships `None`, swept `None` (control) / 2 / 4 / 8: the form of `docket_lapse`, which ships 4 with `None` as its control (H-356).

**One predicate, present tense only.** A strand has ended when it concluded or lapsed (`world_q.strand_ended`); the present-tense readers of a strand's openness (B11F2.07's within-stamp, `presented`, a held clock whose kinds count strand claims) read that one predicate. **`era_turns` is not one of them**: it replays the log by index (B38.57), and who remembered a strand at a past index has no carrier, so the era is untouched by lapse (ladder step 5). [ASSUMPTION; medium; Jordan to correct.] For this, `held_by_anyone` and `strand_state` are owned by `world_q`, not the harness (B38.64 amended in place).

## 6. Reconciliation: overlaps and conflicts, decided by the ladder (CLAUDE.md §0)

| found | decision | ladder step |
|---|---|---|
| A new loop-read trigger file with its own loader and exporter (the first draft) | rows in `rosters.yaml`, the existing loader and `export_season_registries --check` | 4, precedent (v11 CR-75) |
| A `strife_triggers:` table with a raw-number band (the second draft) against B21d.06's trigger family | a held clock and a `tables.clocks.triggers` row over its named band (`band_reached`); one band ladder | 4, precedent (B21d.06, CR-89 (3)); S, one ladder per quantity |
| A tally row for the aggregate against B12b.13's `tally_axes` | refused: a tally is one holder's count, never summed; J-5 is across holders | 4, precedent read for its limit (B12b.13; L3 clause 1) |
| The trigger's `hazard` mode against B21s.01 (SH) and B37.10 (DN) | cut; those producers own the motions | 5, architecture (AX-5; one owner, §8) |
| The trigger naming its occasion (worth through the seventh term) against v14 `D-6` | a named `OCCASION_TERMS` term, `strife_trigger`, appended at the end, with the `mandatory` mark and no `occasion_answers` row (`D-6` refuses the roster row, not the name); a rostered worth waits on L1-R1 | 1, superseded by v14 `D-6` and B48.01; L1-R1 stays Jordan's |
| The trigger "forcing" by worth against B38.61's mandatory shape | B38.61's shape (A-47) | 4, precedent |
| "Strand held" as a trigger reading against B11F2.07's within-stamp (CR-100) | refused as a reading; strand existence is CR-100's | 5, one owner |
| B38.64 puts `held_by_anyone` and `strand_state` in the harness, and lapse needs them in the loop's reading | B38.64 amended in place: owned by `world_q`, imported by the harness | 4, precedent (B38.62: `LINK_WINDOW = world_q.STRAND_RECENT`) |
| "The era is not affected by lapse" against `era_turns` reading strand openness | the era is untouched: `era_turns` replays by index and memory at a past index has no carrier; lapse is read by present-tense readers only | 5, architecture |
| A lapse by memory and clock alone against a live restraint (B38.64's planted `detain`) | a third conjunct: no open referent (`_concluded`'s test, called) | 4, precedent (`_concluded`; B38.64's test) |
| `world_q.regimes` (the first draft) | no such reader: B38.17 builds `creed_bodies`; the channels read `accord`, `commensurate` and `_AXIS_W` as B38.21 to B38.23 build them | 1, superseded by B38.17 |
| "`30_WR_G` commit 2 INCOMPLETE" | completed by `31_WR_A` §4 (B38.20) | 1, superseded |
| Two names for "regime" | *regime* = a camp of shared opinion (R13, A-82, A-83; code `creed_bodies`); the form of rule = *constitution* (J-1's word); the key renamed | 3 and 4; listed for overrule |
| A second licence reader beside B24a.01's, and J-1's "parliamentary licence in play" rebuilt here | `lawful` refuses only what is forbidden; the licence stays `consented`'s and its computed route is Batch B50-sc-licence-route (lane SC), pointed to, not rebuilt | 1, superseded by B50-sc (Jordan's ask, 2026-12-07); 5, one owner |
| B32.05's "what a writ orders" against J-1's decree | B32.05 owns the order; B51 owns availability only | 4, precedent (v14 `D-27`) |
| Fixed at build against changed by a Record | an authored default now; the Record source designed first (B51.52), since its form, act and seat are not given | 5, architecture (B32.01's schema cannot be filled; a new `issue` form is a mover) |
| Statutes and decrees that narrow (the first draft's B51.03, keyed on a `record_kinds.decree`) | folded into B51.52: no such kind exists, `resolution` is the licence's kind, keys are exact | 5, architecture (one owner per Record kind) |
| A faction's goal rows written by a flow (J-3's reversed sentence) | through holders only | 5, AX-1 and AX-4; listed for overrule |
| Court strife deltas | BLOCKED for Jordan | survives: `ED-IN-0352` (3) reserves the exception to him |
| Court era deltas (faith, trade) | a constant: not a flow reading, and no carrier exists | 2 and 5 (nothing to read; no source gives the content) |

## 7. Controls and falsifiers

Each is a hand-built world at one season (P9, P10): a held clock just below its band stamps nothing, at it stamps the `strife_trigger` term with the mandatory mark, and the same world with the switch off reproduces the base hash and never computes the clock; renaming every id moves no stamp; a planted crossing leaves the log unchanged until a person's chosen act writes it (`T-b`); the strife guard pooled with a test band on and off, no code lost and none above the off arm's per-seed spread (a trigger that cuts codes has become steering); the same act refused under one constitution and admitted under another (the setting swept; the Record-set case is B51.52's falsifier, a live resolution never bypassing `lawful`); one move then silence for `strand_lapse` seasons, then a new move reads revived, and the same silence with a living holder or a live restraint never lapses (a hand-built log: the two-season cap cannot observe a lapse in a realm run). The positions carry them: `workplans/valoria_master_workplan_v14_part4.md`.

## 8. Not decided, and not verified

- **Resolved since (ED-WR-0024, ED-WR-0025):** the trigger switches, band thresholds and `strand_lapse` are drafted per D-19 (R-3, R-16, R-22) and ship as drafted; the court strife carrier is R-8 under J-3. **Still conditional:** the seat and act that may change a constitution, only if B51.52 ends STOPPED (R-26 fixes the order otherwise). **Not B51's:** L1-R1 (held by v14 §8.6).
- **Taken, listed for overrule:** the authored default constitution, its Record source designed first; the precedence order; the key `constitutions:`; the era untouched by lapse; the court's era a constant; J-3 met through holders.
- Executed: `python -m engine.season.harness.strife 1 0` before reconciliation (one season, seed 0: observed 1, unobserved 11, kind-only 25, gap 3; DN no route). Nothing was run for the reconciliation; every "built" or "not built" above was read from the plan's text or a grep at `982b2ea`.
