# Strife triggers, and era, regime and strife as inputs to seats, offices and factions

## Status: PROPOSED (design only; resolves nothing at runtime, CLAUDE.md §0.05). Nothing here is ratified by merging; each ruling below is Jordan's, stated in session 2026-12-07 and not yet written to a ledger row.
## Lane: WR (registry and readers), with IN for the carrier; no ids allocated.

**What this is.** The rulings of one session and the design they imply, written once so the next session does not re-derive it. It adds no code. It reads against workplan v14, `audits/30_ERAS_REGIMES_STRIFE_AND_MOMENTUM.md` and its proposals `30_WR_A` to `30_GO_F`, `proposals/2026-11-04-strife-flows/00_MASTER.md`, `architecture/meta/01_AXIOMS.md` and `ED-IN-0352`.

## 1. Rulings (Jordan, 2026-12-07, as stated; wording is the session's)

| # | ruling | what it supersedes or amends |
|---|---|---|
| J-1 | A constitution, an institutional decree or a parliamentary decree may make acts available or unavailable. | v14 Will-not-fix (5), "courts blind to era and regime" and "a decree orders nothing". `ED-IN-0352` (3) is not touched: it bars a flow reading from obstacles, pools and draws, and a constitution or decree is a carried fact, not a reading. |
| J-2 | A strand may end by lapse as well as by terminal move. | The strife master §1, §4 ("No timer retires a flow") and R6; `30_WR_C`'s "no timer retires one". |
| J-3 | Factions, offices and seats receive inputs from era, regime and strife, and the six chooser channels and the court context are all affected. | The master's sentence "Flows never write a faction's goal rows". |
| J-4 | A threshold on weighted, aggregated state may trigger a strife code as an organizing event, so that the context justifies it and carries the content procedural generation needs. | The master §1, "none of it triggered"; audit 30 §5.3's refusal of a director (that refusal was of a pacing director, which this is not). |
| J-5 | The aggregate is over characters' held states, not their decisions, and the gate is context (rung, side, office, constitution), not the study's categories. | none |

The five master sentences A-84 already holds for Jordan's amendment gain these three: R6, "No timer retires a flow", and "none of it triggered". [ASSUMPTION; medium: that A-84's list is the right place; the file's own count of the held sentences was not re-read.]

## 2. The trigger (J-4, J-5)

**The law it must keep.** `T-b`: "a threshold may change what can be chosen; it may never produce an outcome." AX-1: no threshold is ever the subject of a decision. `T-a`: an aggregate is a function, never a field. AX-5: the world moves by itself only as matter, bodies and the fading of memory. So a trigger can do exactly two things:

1. **Force an occasion.** Where a reading crosses its band at a rung, each person for whom a verb of the code is formable there has the occasion stamped as pressing, on `Question.occasions` (B48's carrier; `occasion_steps` ships 0.0, valued by B49). Precedent: `vacancies`, mandatory for one who may claim. A named person then decides; the event exists only if someone acts.
2. **Raise a hazard** for the exogenous codes only (SH; DN once `age_step` and `illness_rate` are on). A drawn motion of matter or bodies whose rate rises with the reading. This is not a threshold producing an outcome.

**The row.** One `trigger:` per move code, data and no per-code code (scripting drift otherwise, CLAUDE.md §0):

| key | meaning |
|---|---|
| `code` | a move code of `strife_moves.yaml` |
| `reading` | a named `queries/world_q.py` function over held states at a rung (grievances and dues unmet, regard, claims held, a strand held, a vacancy, a restraint), returning a number or a set; never a decision |
| `rung_kind` | the rung kind it is read at; the crossing is local and zooms up (a rising at a settlement is read on that settlement's persons) |
| `band` | the threshold. **Content, Jordan's** (P11); ships at control `None` |
| `mode` | `occasion` or `hazard` (hazard only where AX-5 allows) |
| `weight` | by rung and seat, never by a named person (`ED-IN-0352` (5)) |

**Gates are context.** The verbs a code opens and the persons it reaches come from the code's own row (`verbs`, `kinds`, `needs: [side, office, context]`), the rung, and the constitution in force (§3). The study's categories are not a gate: its own tests find no category differs beyond the A and B labels, and several hold four to eight cases.

**Where it lives.** Not in `engine/season/harness/strife_moves.yaml`: `strife_data.py` says that file is read by the harness only and "no step of the loop reads it" (the port gate exports `data/` files). The `trigger:` family belongs in a loop-read registry under `engine/season/` with a typed loader in `data/` and an exporter with a blocking `--check` (CLAUDE.md §5). [ASSUMPTION; medium: the file name and loader are not chosen.]

**Cost.** Each band is a hash mover, shipped at control. The reading is computed per rung and read when needed, never stored. `held_by_anyone` already notes the cost of calling `flows_known` for every person, and v14 lists the cost curve as profiled, not repaired (Will-not-fix (7)).

## 3. Constitution and decree as availability (J-1)

- **State.** A constitution is a carried fact (a Record or Tenure written by a person's act), not a constant. `seam/wrappers/sigma.py:1683` (`ERA, REGIME, STRIFE = "plain", "crown", "peace"`) is replaced by a world reader; `sigma.py:1756` `_lawful` and the `context:` table in `arrangements.yaml` are then fed from it. [ASSUMPTION; medium: authored at build, then changed by a Record; Jordan to correct.]
- **Precedence** (taken by precedent from rank and `appeal`; Jordan to correct): constitution, then statute (a parliamentary decree), then decree, then a seat's own grant. A lower instrument may narrow what a higher one allows and never widen it.
- **A decree orders something.** B32.05 gives a writ a form. Its entry check decides whether a complied writ performs the form; if not, one design-first position is owed (what a complied writ performs). `rosters.yaml`'s `record:decree` disposal already writes a Record; nothing reads it as availability yet.
- **Parliamentary licence in play.** PR #666's B24a.01 licenses `give` and `requisition` by a council's count, but no act mints the `resolution`, so both refuse as `unlicensed` in computed play.
- **Open call.** The court table's strife and era deltas (`turns`, `unrest`, `standard`) act on a proceeding's difficulty. They are flow-derived, so `ED-IN-0352` (3) bars them as written. Whether they stay barred is Jordan's.

## 4. Receivers (J-3)

AX-1: a faction, office or seat receives an input through the persons who hold it, or through the seat's own carried state (remit, grant, `power`). The master already takes this route.

| route | seat or office | faction | state today |
|---|---|---|---|
| 1 on the table (stamps) | `vacancies`; a strand naming the office stamps its holder | own-side creed | built; CR-100's within-stakes and `era_known` are not |
| 2 order (`attention_key`) | holder's ranking | via its leader | `flow_capacity` (CR-101) not built |
| 3 toward whom (`regard`) | occupant's regard | `opinion_of_faction`, `faction_power` | built for dues and waiting; regime accord (`30_WR_B`, `30_WR_G`) not |
| 4 whose word (`_credit`) | seat claims | same | `commensurate` built; `accord` not |
| 5 manner (`projected_axes`, custom lean) | holder | a house's core and fringe | `30_WR_G` not built; its commit 2 is INCOMPLETE |
| 6 odds (`View.odds`, `refused_before`) | holder | none | no era, regime or strife input is designed; a believed-odds input is a belief, not a probability, so `ED-IN-0352` (3) does not bar it |
| court context | constitution row | a regime's `power` per authority | built, fixed at the constants (§3) |

**Two defects to hold the build to.** (a) One quantity through one reader: a regime reaches a person through channels 3, 4, 5 and the court row, so each channel reads `world_q.regimes` once and its dose is reported per channel (two ladders for one quantity is an S defect, CLAUDE.md §0.06). (b) World-derived numbers go in `queries/` and `questions_for` stamps; `decision/` is an island (AX-2), and a weight inside `choose` needs a Layer-1 hunk (the CR-105 case).

**Naming.** Two senses of "regime" collide: the glossary's (a body of persons who stand for the same affiliations) and `arrangements.yaml`'s (crown, theocracy, commune, a form of rule). `01_AXIOMS.md` §4 refuses a third. The two live senses need two names before anything is wired. [Naming is Jordan's.]

## 5. Strand lapse (J-2)

Add the state `lapsed` beside `open` and `concluded`. A strand lapses when it has had no move for `strand_lapse` seasons and no living person holds it (`30_WR_C`'s `dormant` test). Both conditions: memory alone ends a strand one person remembers badly; a clock alone ends a live matter (a prisoner still held, a war still on). A restraint or war that is still live stays a fact. A new move on a lapsed strand revives it and reads as XP. `strand_lapse` ships `None` (precedent: `docket_lapse`, CR-55), so the hash is unchanged until a value is chosen. The era is not affected: audit 30 ends an era by a turn in rule. [ASSUMPTION; medium: the era is untouched.]

## 6. Controls and falsifiers

- A hand-built world per trigger: a reading just below the band stamps nothing, one above stamps the occasion, and the same world with the band at `None` reproduces today's hash (the control).
- A planted world in which a threshold produces an act directly must fail (T-b).
- The strife guard (`python -m engine.season.harness.strife`) pooled with each trigger on and off: no code lost, none outside the off arm's per-seed range. A trigger that cuts the codes reached has become steering.
- A constitution test: the same act refused under one constitution and admitted under another, with the constitution changed by a Record and not a constant.
- A lapse test: one move followed by silence for `strand_lapse` seasons, then a new move reads `revived`. The two-season probe cap (P10, A-114) cannot observe a lapse of two seasons or more in a realm run, so this is a hand-built world.

## 7. Not decided, and not verified

- The bands, `strand_lapse`, and every authored cell are Jordan's content.
- Whether the strife and era court deltas stay barred (§3).
- Fixed-at-build against Record-changed for the constitution (§3), and the precedence order.
- Two names for the two senses of "regime" (§4).
- Not read: B38's item text, the `30_WR_A` and `30_WR_G` item text, `04_CODE_ARCHITECTURE.md`'s rows for `queries/` and the carrier. Every "not built" above was read from the audit or a grep, not run.
- Nothing was executed except `python -m engine.season.harness.strife 1 0` (one season, seed 0: observed 1, unobserved 11, kind-only 25, gap 3, DN no route).
