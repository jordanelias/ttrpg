# Strife triggers, and era, regime and strife as inputs to seats, offices and factions

## Status: PROPOSED (design only; resolves nothing at runtime, CLAUDE.md §0.05). Nothing here is ratified by merging; each ruling below is Jordan's, stated in session 2026-12-07 and not yet written to a ledger row (one ED-WR row is owed before any position cites it, minted from `references/id_reservations.yaml` `next_free` at filing).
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

A-84's held list (v14 §11.2: "five sentences of the strife master") gains R6, "No timer retires a flow", "none of it triggered" and "Flows never write a faction's goal rows" (written into v14 §8.6 by this reconciliation). The master's text is not edited here: it is a ratified design document whose rewording is held for Jordan (A-97).

## 2. The trigger (J-4, J-5), as reconciled

**The law it keeps.** `T-b`: "a threshold may change what can be chosen; it may never produce an outcome." AX-1: no threshold is the subject of a decision. `T-a`: an aggregate is a function, never a field. So a trigger does one thing: **it forces an occasion.** Where a reading crosses its band at a rung, each person whose home lies under that rung has the rung's referents stamped on his first question with the `mandatory` mark (`Question.mandatory`, B10.71; passed to `_stamped` as B38.61 does for a vacant head seat; A-47: "a threshold may open a mandatory scene, never decide it"). Which verbs form on those referents, and whether any is chosen, stays the person's: the event exists only if someone acts.

**Cut in reconciliation: the `hazard` mode.** The first draft let SH and DN be "hazards whose rate rises with the reading". A natural shock or a death whose rate rises with grievances is a held-state reading driving matter or bodies, which AX-5 lists as moving by themselves; and those motions already have one owner each (B21s.01 reads SH off the season draw and the larder; B37.10 wires illness into `body_hazard`). A trigger family that also drew hazards would be a second owner (CLAUDE.md §8). SH and DN reach strands through those producers; a trigger may then force an occasion on what they leave (a dearth, a vacant seat).

**Cut in reconciliation: the occasion's name.** Naming the forced occasion on `Question.occasions`, so the seventh score term values it, is a producer that reads the store rather than the person's own ledger: v14 `D-6` refuses to roster such a producer, and the question is v14's held Layer-1 reading **L1-R1** (`04` §C.11, PART D row 2; ED-IN-0292, H-207). The trigger therefore stamps classed referents with the `mandatory` mark only (B11F2.07's unnamed world-side stamp is the precedent; `ED-IN-0352` (4): the World-first `questions_for` route needs no Layer-1 hunk). If Jordan rules L1-R1 open, the name is one more `occasion_answers` row per trigger, nothing else.

**The row.** One `strife_triggers:` row per move code, data with no per-code code (scripting drift otherwise):

| key | meaning |
|---|---|
| `code` | a move code of `harness/strife_moves.yaml`, checked by a harness test (the loop never reads that file) |
| `reading` | a key of one `world_q.TRIGGER_READINGS` table: a named function over persons' held states at a rung (grievances, dues unmet, claims held, a vacancy believed), returning a number; never a decision, never a strand's existence (that is CR-100's within-stamp, B11F2.07) |
| `rung_kind` | the rung kind it is read at; read per rung, so a crossing at a settlement is that settlement's |
| `side` | optional, a member of `world_q.SIDES` |
| `weight` | by rung kind and seat, never by a named person (`ED-IN-0352` (5)) |
| `band` | the threshold. **Content, Jordan's** (P11); ships `null`, and a `null` band reads nothing |

**Where it lives (superseded the first draft by precedent).** Not a new file with its own loader and exporter: a `strife_triggers:` block in `engine/season/rosters.yaml` beside `strife_kinds:`, loaded by `data/rosters.py`, exported and round-tripped by `tools/export_season_registries.py --check`. Precedent: v11 CR-75 moved the loop-read kind list and the foreign-faction list into `rosters.yaml` blocks for exactly this reason (the harness registry is never read by the loop).

**Gates are context.** The rung (`rung_kind`), the side (`side`), the office (the answering verb's own formation and remit) and the constitution (the admission conjunct of §3) gate who acts. The study's categories are not a gate.

**Cost.** Readings are computed once per lap at the barrier the driver already builds for `questions_for` (B11F2.07's `_questions_at_barrier`), only when some band is not `null`; `queries/cache.py` is not used (`T-a`).

## 3. Constitution and decree as availability (J-1)

- **State.** A constitution is a carried fact. One reader, `world_q.constitution_in_force(w)`, returns the row of `arrangements.yaml: context` that holds: the newest live Record of form `constitution` (B32's instruments, `in_force`, B32.04) or, with none, the authored default row. It replaces `seam/wrappers/sigma.py`'s `REGIME` constant. **Fixed at build and changed by a Record are both kept**: the default is authored, a later Record changes it. [ASSUMPTION; medium; Jordan to correct; revert: the authored default only, no Record read.]
- **The word.** The table's key `regimes:` names a form of rule (crown, theocracy, commune). The strife master's R13 rules that a regime "is not a political regime"; v14 §4 keeps *regime* as Jordan's word for a camp of shared opinion (A-82, A-83), and its code name is `creed_bodies` (B38.17). J-1 supplies the word for the form of rule: **constitution**. So the key becomes `constitutions:`. Taken by ladder steps 3 and 4, listed for overrule.
- **Availability, one owner.** `world_q.lawful(w, actor, verb, row)` decides: refused `unlawful` where the constitution in force, or a statute or decree in force under it, names the verb or row unlawful; it sits beside B24a.01's licence (`world_q.consented`, the `licence` conjunct) and never re-tests it. `_lawful` (`sigma.py`, proceedings) becomes a caller. **Precedence:** constitution, then statute (a parliamentary decree), then decree, then a seat's own grant; a lower instrument may narrow what a higher one allows and never widen it. [ASSUMPTION; medium; precedent: rank and `appeal`; Jordan to correct.]
- **A decree orders something.** B32.05's entry check owns whether a complied writ performs its form (v14 `D-27`); B51 reads the same Records as availability and builds no second order reader.
- **Parliamentary licence in play.** B24a.01 (merged, `74fc1c0`) licenses `give` and `requisition` by a council's count (`world_q.consented`, the one owner), but no act mints the `resolution`. **That route is Batch B50-sc-licence-route** (v14 part 3, lane SC, Jordan's ask of 2026-12-07); this design points to it and builds none of it. A decree that makes an act available is that licence; `lawful` only bounds it (refusing first what the constitution forbids).
- **Court strife and era.** The court table's strife and era deltas (`turns`, `unrest`, `standard`, `gravity`) act on a proceeding's difficulty. `ED-IN-0352` (3) bars a flow reading there "except where Jordan rules that a draw reads a strife level". Only Jordan can rule that exception, so the two carriers are one BLOCKED position (B51.06). The court table's `eras:` (faith, trade) is a third sense of *era*, not the period of rule `world_q.Era` reads: its carrier is part of the same call.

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
| court context | — (BLOCKED) | the constitution's `power` per authority, `unlawful` | — (BLOCKED) | **B51.01** to **B51.03**; B51.06 |

**One quantity, one reader.** Channels 3 and 5 already share one vector (`deliberation_memo`'s `_AXIS_W`, B38.23); channel 4 reads `commensurate` or `accord` behind one switch (B38.22): two ladders for one quantity are not built. The constitution reaches the court through one reader (B51.01). The dose of each channel is read once per channel (B51.07), a reading and not a standing instrument. `decision/` reads nothing new (AX-2): every input arrives as a stamp, a mark, a View slot B38 already adds, or an admission refusal.

## 5. Strand lapse (J-2)

A strand **lapses** when it is dormant (no living person holds it: B38.64's reading, memory, AX-5's fading) **and** has had no move for `strand_lapse` seasons. Both conditions: memory alone ends a strand one person remembers badly; a clock alone ends a live matter. The count is `T-c`-compliant: it was wound by a nameable act (the last move, by a person) and a new move resets it. A live restraint or war stays a fact. A new move on a lapsed strand revives it, and the strife instrument reads that revival as XP (the study's "trouble persists", today a gap). `strand_lapse` ships `null` (precedent `docket_lapse`, CR-55).

**One predicate.** A strand has ended when it concluded or lapsed; every reader of a strand's openness (`era_turns`' `troubled` condition, B11F2.07's within-stamp, the trigger readings, the instrument) reads that one predicate. So the era's `troubled` condition can close by lapse; the era itself still ends only by a turn in rule (B38.57). [ASSUMPTION; medium; Jordan to correct; revert: lapse read by the instrument only.] For this, `held_by_anyone` and `strand_state` are owned by `world_q`, not the harness (B38.64 amended in place).

## 6. Reconciliation: overlaps and conflicts, decided by the ladder (CLAUDE.md §0)

| found | decision | ladder step |
|---|---|---|
| A new loop-read trigger file with its own loader and exporter (the first draft) | a `rosters.yaml` block, the existing loader and `export_season_registries --check` | 4, precedent (v11 CR-75) |
| The trigger's `hazard` mode against B21s.01 (SH) and B37.10 (DN) | cut; those producers own the motions | 5, architecture (AX-5; one owner, §8) |
| The trigger naming its occasion (worth through the seventh term) against v14 `D-6` | stamp with the `mandatory` mark only; the name waits on L1-R1 | 1, superseded by v14 `D-6`; L1-R1 stays Jordan's |
| The trigger "forcing" by worth against B38.61's mandatory shape | B38.61's shape (A-47) | 4, precedent |
| "Strand held" as a trigger reading against B11F2.07's within-stamp (CR-100) | refused as a reading; strand existence is CR-100's | 5, one owner |
| B38.64 puts `held_by_anyone` and `strand_state` in the harness, and lapse needs them in the loop's reading | B38.64 amended in place: owned by `world_q`, imported by the harness | 4, precedent (B38.62: `LINK_WINDOW = world_q.STRAND_RECENT`) |
| "The era is not affected by lapse" against `era_turns` reading strand openness | the condition closes by lapse; the era turns only by rule | 5, one predicate |
| `world_q.regimes` (the first draft) | no such reader: B38.17 builds `creed_bodies`; the channels read `accord`, `commensurate` and `_AXIS_W` as B38.21 to B38.23 build them | 1, superseded by B38.17 |
| "`30_WR_G` commit 2 INCOMPLETE" | completed by `31_WR_A` §4 (B38.20) | 1, superseded |
| Two names for "regime" | *regime* = a camp of shared opinion (R13, A-82, A-83; code `creed_bodies`); the form of rule = *constitution* (J-1's word); the key renamed | 3 and 4; listed for overrule |
| A second licence reader beside B24a.01's, and J-1's "parliamentary licence in play" rebuilt here | `lawful` refuses only what is forbidden; the licence stays `consented`'s and its computed route is Batch B50-sc-licence-route (lane SC), pointed to, not rebuilt | 1, superseded by B50-sc (Jordan's ask, 2026-12-07); 5, one owner |
| B32.05's "what a writ orders" against J-1's decree | B32.05 owns the order; B51 owns availability only | 4, precedent (v14 `D-27`) |
| Fixed at build against changed by a Record | both: an authored default, changed by a later Record | 5, architecture (no build-hash move; `T-c`: a change has a nameable act) |
| A faction's goal rows written by a flow (J-3's reversed sentence) | through holders only | 5, AX-1 and AX-4; listed for overrule |
| Court strife and era deltas | BLOCKED for Jordan | survives: `ED-IN-0352` (3) reserves the exception to him |

## 7. Controls and falsifiers

Each is a hand-built world at one season (P9, P10): a reading just below the band stamps nothing, one above stamps the mandatory mark, and the same world with the band `null` reproduces the base hash; a planted crossing leaves the log unchanged until a person's chosen act writes it (`T-b`); the strife guard pooled with a test band on and off, no code lost and none above the off arm's per-seed spread (a trigger that cuts codes has become steering); the same act refused under one constitution and admitted under another, the second set by a Record; one move then silence for `strand_lapse` seasons, then a new move reads revived (a hand-built log: the two-season cap cannot observe a lapse in a realm run). The positions carry them: `workplans/valoria_master_workplan_v14_part4.md`.

## 8. Not decided, and not verified

- **For Jordan (survived the ladder):** the bands and `strand_lapse` (content, P11); the court strife and era carriers (`ED-IN-0352` (3)); L1-R1, the occasion's name for a store-reading producer (already held by v14 §8.6).
- **Taken, listed for overrule:** both constitution sources; the precedence order; the key `constitutions:`; lapse closing `troubled`; J-3 met through holders.
- Executed: `python -m engine.season.harness.strife 1 0` before reconciliation (one season, seed 0: observed 1, unobserved 11, kind-only 25, gap 3; DN no route). Nothing was run for the reconciliation; every "built" or "not built" above was read from the plan's text or a grep at `982b2ea`.
