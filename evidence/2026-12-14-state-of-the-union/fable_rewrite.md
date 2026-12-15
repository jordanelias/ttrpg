# The workplan against THE NINE, narrative, arcs and gameplay: adjudication and rewrite plan

Read-only, 2026-12-14, tree `63249c2dc`. Reference only (CLAUDE.md §0.05); nothing here is applied. **(run)** = an instrument I ran this session; **(audit)** = a figure from `evidence/2026-12-14-state-of-the-union/`, not re-run. Scratch: `/tmp/claude-0/s/743960779744/scratchpad/fable/` (`ap_t0_s0.txt`, `legib.py`, `legib_0_2.txt`, `legib_1_2.txt`, `chron_s0_2.txt`, `commits_cat.json`, `positions.json`). Seeds are 0 and 1 at two seasons unless stated; every count is a count, not a balance claim (CLAUDE.md §7).

## Verdict

**Jordan's diagnosis holds.** In thirty days the tree took 166 commits and about 107,000 changed lines of game code, and a seeded realm does no more than it did on 12 November: the same number of verbs execute (29), fewer are attempted (46 to 36), total acts fell by 38%, and half of what remains is one near-worthless verb **(run)**. THE NINE's rows have not moved; five conjuncts moved, all before 26 November, none since. The reconciled plan repairs the cause it names (gates that certify hand-built worlds) and should be kept for that, but it leaves the shape that produced the month: horizontal lane batches, mechanisms built before the instrument that can read them, and narrative, death, the player's seat and the re-take all at the end. Executed as written it has a step that can flip **5 of the 17 unmet conjuncts**, moves 4 more without being able to flip them, and never touches 8, three of which already hold today and are waiting for the last batch to be read. The rewrite below is **nine vertical slices** in one file, each closed on a realm reading, and would put a flip-capable step on 16 of the 17.

## A. Spinning wheels: measured

**Classification of the 166 non-merge commits** (14 Nov to 13 Dec; path volumes from `git log --numstat`, class by each batch's own close reading or the audit's card; added plus removed lines; generated `engine_params` and the 942k evidence lines excluded):

| class | commits | game + harness lines | test lines | plan + proposal lines |
|---|---|---|---|---|
| (i) behaviour a realm now exhibits | 25 | 35,700 | 44,200 | 18,800 |
| (ii) built, not reaching a realm (inert, off, hand-fed) | 55 | 41,700 | 23,500 | 10,000 |
| restructure, hash-equal by design (B03, B03a/c/g, B04, B06, B13, B16L/M) | 7 | 29,000 | 8,200 | 4,200 |
| (iii) pin, golden and test repair after a merge | 21 | 900 | 900 | 300 |
| (iv) plan authoring and rewriting, ledgers, closes, boundaries | 49 | 400 | 1,100 | 97,200 |
| (v) process, skill, lane, CI | 9 | 100 | 18,300 | 100 |

One third of the code that moved reached a realm; two thirds did not. Plan and proposal text moved 130,600 lines against 107,800 of game code. Seventy commits (42%) were repair or paper. The unit is uneven (a squash PR and a B12c item commit each count one), so the line columns are the better measure. [CONFIDENCE: medium on class boundaries; a mixed batch is classed by its headline behaviour.]

**The control that matters (run).** `aperture 2 0` on the month-opening tree (`e8e283ca1`, 12 Nov, extracted with `git archive`) against HEAD, seed 0, two seasons:

| | 12 Nov | HEAD |
|---|---|---|
| verb rows | 67 | 72 |
| verbs attempted / executed | 46 / 29 | 36 / 29 |
| acts attempted | 1,703 | 1,063 |
| `oblige` share of acts | 1.5% (26) | 48% (513) |
| declared Event kinds / emitted | 174 / 72 (41%) | 263 / 79 (30%) |
| acts in the 13-seat spine world | 186 | 0 |
| deaths | 0 | 0 |

Ten verbs that executed then read 0 now (`carry, dispatch, give, migrate, open_case, research, speak, tend, thread_read, transfer`); ten others took their place (`challenge, comply, confer, conspire, covenant, declare, evade / defy, examine, release, train`). The register agrees for one batch: six verbs executed at B25's open and read 0 at its close, "NOT ATTRIBUTED … which no batch here owns" (`hole_register.yaml:9289`). The fair reading: the month made what happens better founded (every outcome drawn, formation narrowed to occasions, one keyed draw), and it traded away as much realm behaviour as it added. One seed, and "executed" is the aperture's own column on both trees. [CONFIDENCE: medium]

**THE NINE over the window** (`requirements.yaml` at each commit that touched it): rows 3 met, 5 partial, 1 not met throughout. Conjuncts held: 15 at authoring (14 Nov), 20 by 26 Nov (R-09.c B05, R-09.e B06, R-09.d B07, R-03.c B08, R-04.c3 B24), 20 today. The last eighteen days, and the 130 commits merged in them, held none. The pre-B48 control **(audit)** shows B48/B49 did move five governance verbs from 0 attempts, at the cost of acts falling 1,352 to 1,063 and `oblige` doubling.

**What in the process produces it:**

1. **Gates certify the hand-built depth.** Of 548 open build positions, 81 (15%) name any realm instrument in their gate or falsifier line, and 127 (23%) name a conjunct of THE NINE (scripted read of the 52 plan files, `positions.json`). The reconciled plan's S0 fixes this for *starting* positions only.
2. **Built off, flipped last.** 336 of the 610 open positions with a hash label are EQUAL. B98 (97 positions) holds the flips at wave 23 of 24.
3. **Nothing reads realm regressions between batches.** Stored realm pins are deferred to B99 (P15), each batch measured on a private base, and the union was never read; ten executing verbs disappeared with no owner.
4. **THE NINE cannot move by rule.** `status:` is edited only by B99 (A-114). Three "unread" conjuncts meet their own `expects` at HEAD and nobody is permitted, or reminded, to say so: R-07.d (`pytest test_realm_requirements.py -k r07`: 1 passed) and R-06.c (`conviction_spread` exits 0) **(run)**; R-09.b reads "two actors at different pools: yes" on twelve non-combat verbs and lacks one control line.
5. **Close ceremony outweighs the build.** B29: three build items, thirteen commits. B12c: 45 commits, nine WIP checkpoints, its headline verbs 0/0/0 in the realm.
6. **The plan was rewritten four times while being built** (v12 14 Nov, v13 5 Dec, v14 6 Dec, B51 12 Dec, the reconciliation 14 Dec), and is 52 files, 3.8 MB, about 5.8 KB of text per open position, 72 positions carrying instructions copied from proposals.
7. **The instrument is scheduled after the thing it reads.** B36.14's own line: "the story count every later enablement batch is read on", at wave 19.

## B. THE NINE against the reconciled plan

Falsifier depth: **FIRES** = reads the shipped realm; **HAND** = a hand-built world or case corpus.

| conjunct | reconciled step, group | falsifier | outcome as written |
|---|---|---|---|
| R-04.a nine seat verbs execute through a seat | S2 `requisition` (G1); S3 `determine`, `open_case` (G3) | FIRES | **moves, cannot flip**: `dispatch` only "rides B43.04's reading"; `revoke` (4 of 4 refused for authority) has no step |
| R-04.c1 creation, development, chronicling | B36 (G4); `train` already executes | FIRES (`chronicle`) | can flip, at G4 |
| R-04.c2 governance loop closes | B43.11 (G1), S8 deaths (G3) | FIRES (`governance_spine play`) | can flip; `responded` is 0 today and rests on a dated fallback [CONFIDENCE: low] |
| R-04.c4 a fought field | S5, S6 (G3) | FIRES at four seasons, 2 of 3 seeds | **moves, cannot flip**: the conjunct's argv is `aperture 1 s`, one season, all three seeds |
| R-04.c5 duel, cell field, orders | S4 (G3), c4, B20's flips (G2) | FIRES for (i) | moves; hangs on c4 |
| R-04.c6 found, build, work | S2 (G1) | FIRES | can flip, at G1 |
| R-04.c7 investigations | none named (v14 names B44.02, not in any group) | HAND (two pytest files) | **never moved** |
| R-05.a, .b, .c whole table built out | none; v14 §8.5 "cannot reach `yes`" | — | **never moved**; the plan's steps name about 25 more verbs, so perhaps 45 to 50 of 72 |
| R-06.a, R-08.a conviction cells, ties | B45.01 (in B45, G1 by implication) | HAND (`corpus_run`, which timed out at 900 s in the audit) | can flip if the instrument completes |
| R-06.b | declared non-counting | — | never moved; should leave the table |
| R-06.c, R-07.d, R-09.b | none | — | **hold today**, read only at B99 |
| R-07.c losers' stance after a field | S5, S6 (G3) | as c4 | moves, cannot flip (one-season argv) |

The three met rows keep holding only if someone re-reads them: R-01.a and R-04.c3 rest on readings taken on trees from November, and the reconciled plan schedules no re-read before B99.

**Arithmetic.** Flip-capable by a build step: 5. Moved but not flippable as worded: 4. Never moved: 8. If every step works, B99 would read about 27 or 28 of 37 held and six rows met (R-01, R-02, R-03, R-06, R-08, R-09), with R-04, R-05 and R-07 short. Because of A-114 the visible count stays 20 of 37 until the final group, G5. [CONFIDENCE: medium]

## C. Emergent narrative: legibility and depth

**What a reader can retell today (run).** Two seasons produce 30,594 events at seed 0, of which 1,756 (5.7%) are not witness bookkeeping. The deepest chain the chronicle renders is three links: a guard obliges, a man founds an office, a village obliges him. Of the 50 chain ends at depth two or more, 44 (88%) end on a `duty.*` event. Nothing in it is about what a person cared for; each line prints a roll.

Two measures, with baselines (seed 0 / seed 1, two seasons; `legib.py`, reading `storybar.read`, `arc.read_arcs` and the chooser's `watch` hook, no new instrument in the tree):

**LEGIBILITY: can the log be turned into an account?**

| reading | seed 0 | seed 1 |
|---|---|---|
| L1 acts with a person or world antecedent | 31% | 31% |
| of which a world antecedent (weather, hunger, calendar) | 1.0% | 1.8% |
| L2 chain ends at cross-person depth 3 or more (max depth) | 54 (4) | 7 (3) |
| L3 share of those that are one verb sequence | 67% (`oblige, establish, oblige`) | 14% |
| L4 closings: deaths, verdicts, fields fought, strands concluded | 0, 0, 1, 0 | 0, 0, 0, 0 |
| L5 persons recurring in three or more such chains | 9 | 5 |
| L6 chains touching three subject kinds (person, office, place, idea) | 1 of 54 | 1 of 7 |

**DEPTH: pressure, choice, consequence, memory.**

| layer | reading | seed 0 | seed 1 |
|---|---|---|---|
| pressure to choice | L1 above | 31% | 31% |
| choice to a consequence another answers | acts at depth 3+ | 5.1% | 0.6% |
| consequence to memory written | `scar.taken`, `pursuit.moved`, `stance.moved`, `conviction.moved` | 222, 62, 0, 0 | 169, 52, 0, 0 |
| memory read by a later choice | largest term of the first pick: stance, pursuit, occasion, aim, risk | 80%, 13%, 4%, 0, 0 | 82%, 12%, 2%, 0, 0 |
| a person continues his own line | acts answering the actor's own earlier act | 2.6% (11 persons) | 2.3% (9) |

Read together: four in five choices are led by regard, and regard does not move (`stance.moved` 0), so what decides a person's season was fixed at build. Scars are written by the hundred and read by nothing. The story has no endings because nobody dies, no judge rules and no strand concludes.

**Does any position build the legibility instrument?** Yes, and the audit's "no batch carries a narrative-text layer" needs correcting **(verified by grep)**. B36.06 makes the chronicle say what each act was about, start from a close and take a focalizer; B36.08 builds `journal(p, since)`, a person's own account from what he knows; B36.14 builds the story count (opening, turn, close, cost, window); B38.74 to .77 build the era marker, stories, portents, recap and end reveal (A-48's slate is there); B41.11 authors display words for every verb and Event kind. All are hash-equal, all sit at waves 17 to 20, and none is the gate of anything. "Portrait" has zero hits in any plan file: Portrait retirement is carried by nothing.

**Payoff against cost.**

| batch | positions | what it buys the log | judgment |
|---|---|---|---|
| B37 deaths, enmity, capture | 20 | endings; succession; the only route to own-motive violence | highest payoff per position; its batch gates are all closed (only lane order, IN after B45 and B47, holds it); B37.13 to .15 ship at control and must ship on |
| B37p kin, estate, mending | 6 | harm to kin weighs on a man; estates pass; wounds mend | high; all six are movers; small |
| B36 story readers | 18 | makes L and D readable | high and nearly free (16 hash-equal); wrongly last |
| B51 grievance to petition, gathering, defiance | 22 | the first path from hunger and wrongs to collective trouble | high payoff, but every dial is at control and it waits behind B38 |
| B38 regimes | 65 | era, strands that conclude, cohort risings, the story surface | mixed: about 30 positions feed B51 and the surface; about 30 are "shipped 0", "switch off" or "a reading with no consumer" (opinion axes, accord, sway, caste tiers, LOOP rows), which Jordan's ruling no longer permits as built |
| B35 thread | 31 | threadwork reaches a season at all; coherence, the practitioner's arc in canon (P-10, P-12, P-15) | needed for the game's subject; its gate on B32 cites symbols already in the tree (`graded_tasks`, the `knot` row) [CONFIDENCE: medium, two DEPENDS lines read] |
| strife master | (design) | names the forty moves the instrument counts: 4 observed, 0 strands concluded | sound as the frame; it adds no producer of its own |

**After G3 and G4 as the reconciled plan orders them.** After G3 the log should hold a verdict, a duel, a field and deaths, so chains can end, but they are read only by HZ-B's counts; the chronicle still renders the rarest-depth chain as rolls. After G4 the chronicle names subjects, the journal exists and grievance can gather. That is the first point at which anyone could judge whether G1 to G3 produced stories, which is too late to steer them.

## D. Character arcs

**No.** A person has a want (86 of 86 carry a pursuit vector; 19 hold an ambition at four seasons **(audit)**) and meets obstacles (contested draws). The change is missing. Twelve of 86 persons (seed 0) and eleven (seed 1) complete want, act and a write on both self and world; **one** in each realm then does anything that cites it **(run)**.

| what changes a person | written in a realm | read by a later choice |
|---|---|---|
| scar | 222 in two seasons; 82 of 86 hold three or more **(audit)** | no: `scar_weight_shift` 0, and the count saturates |
| strain, danger, aim | n/a | no: `confliction_weight`, `risk_gain`, `aim_gain` 0 |
| conviction | 0 moves | yes through doctrine scaling, never exercised |
| regard and grudge | 0 moves | yes, and it leads 80% of picks from its build value |
| pursuit | 62 moves (`argue`) | yes: the one live loop |
| refusal memory | yes | yes |
| body | wounds never heal; nobody dies | n/a |

**Which steps give a followable arc:** the scar, danger and strain flips (reconciled G2); B37 and B37p (an arc can end; kin harm weighs); B42.13 and B32.33 (a survivor's and a beaten rival's grudge: the regard writers); B51.04 (a person's own grievance is his trigger). **Which do not:** the slate repairs (they widen choice, not change); B38's opinion axes at control; the story readers themselves.

**Smallest additions and re-orderings:** (1) regard must move in a realm, so the regard writers already planned (B32.33, B42.13, B38.07 and .09's dues at "a valence shipped 0") ship on in the slice that builds them; (2) scars need their outflow bound (B98.08's `scar_season_cap`) in the same commit as the shift, or everyone is in crisis and nobody differs; (3) the fourth link (a later act of the same person citing his arc act) becomes a line of `arc.py`'s reading when B36.16 gives it an entry: an edit to a planned position, not a new tool.

**The player's seat.** Today `play_surface` prints a Situation and an Offer of about sixty ranked options and a scripted `take_ranked` picks; a callback (`dispatching_chooser`) can take the seat. B34 closed with two gate arms unmet. Before B99 the plan builds the offer's digest pins (B41.05), the surface block (B41.07), the View (B38.74 to .77) and a scripted player proxy (B39). Nothing tests that the seat matters. `storybar --remove` already measures that removing one person changes others' acts (R-01.c); the same instrument pointed at the seat, with two policies, is the test of "players impact the world", and no position asks for it.

## E. Gameplay

**Today** a player is shown what his person knows and holds, is offered about sixty acts, half of them `oblige`, takes up to five scenes, sees rolls, and the season ends "unfinished". There is no account of what his choices caused and no way to win: H-176 records that no verb opens a hold on a territory, so GD-1's sole victory condition is unreachable by construction, and no plan file cites H-176 **(grep)**.

**After each reconciled group:** G0 nothing; G1 a more varied offer, a challenge can be answered, works built; G2 fear and scars weigh; G3 courts, duels, armies, a war, deaths; G4 the journal, recap and era; G5 the re-take. **There is no playable loop before the end**: the seat's own account lands in G4 and an ending never does.

**The port.** B41's gates are all closed and v14 schedules it at wave 1; the reconciled plan names it in no group, so it falls to G5. It should be split. The contract half (provider list, typed refusals, the offer and surface digests, display words: B41.02 to .05, .07, .11 to .13) is hash-equal and is what a client builds against, so it belongs early. The behaviour pins (B41.06, .08 to .10, .14) belong last, since every slice moves behaviour. **`jordanelias/valoria-game` is not attached to this session; I cannot say what the Godot side has or needs, and the engine version is ED-GO-0002's.** The audit found the loop has no entry point of its own, which the port must supply.

## F. Adjudication of the workplan

**Efficiency: poor.** Roughly 800 to 900 positions left the plan in the month for five conjuncts and no net executing verb. 657 positions remain. Each close runs a four-phase review, a critic and (until P15) a re-pin. Fourteen tests and a blocking CI job are red with no owner. Checked and sound: the lane ratchet, the exporter round-trips, determinism (the two-process test passes), and the architecture's import discipline **(audit)**.

**Sequencing: wrong at four places.**
- **Last that should be first:** B36's readers (wave 19); the three conjunct re-reads (B99); deaths (IN lane position 5 of 9, behind two plan-repair batches); the flips (B98, wave 23); any test of the player's seat (none).
- **Serial that need not be:** B37 behind B45 and B47 by lane order only; B35 behind B32 on landed symbols; B51 behind all 65 positions of B38 when its own head says the J-1 half needs only B38.57.
- **Edges that are not true:** B38 gates on nine batches; B36 gates on B35 for one item (B36.10) and on B27 for one (B36.07).
- **Right as it stands:** B52 first; the slate before any flip is read (R1); armies before a field.

**Effectiveness: a batch's gate mostly does not observe the realm** (15% of build positions). The reconciled plan's realm line is the right repair and is kept.

**Cut, merge, defer, add** (by batch; the per-position split is the rewrite's first reading pass, [CONFIDENCE: low] on counts):
- **CUT (about 80 positions).** B98 as a batch: its flips move to the slice that builds each mechanism, its BLOCKED rows with no reader are deleted under Opus's Decision 2, HZ-C becomes the last slice's reading. B47's plan-text repairs: their subject dies with v14's text. B43.04 as a standalone reading.
- **DEFER (about 270).** B33 (53 positions, none names a conjunct), B40 (28), B39's procgen (35), B31 (21), B30 (11), and the half of B38, B32, B28, B23 and B26 that no slice outcome needs. Deferred, not deleted: they are ratified designs; they re-enter only by naming a slice outcome.
- **MERGE (about 300)** into the slices below.
- **ADD, only where nothing owns it:** (1) the seat-impact reading (two policies at the seat, others' later acts differ); (2) a route to GD-1's ending, design-first (default by architecture: a territory's holder is derived from who holds its settlements, no new verb); (3) an occasion for `dispatch` and the authority path for `revoke`, or R-04.a cannot flip; (4) Portrait retirement is named as unowned and left for Jordan's word, not built.

## G. The rewrite

**Structure.** One file, `workplans/valoria_workplan_v15.md`: a head of rules (under 150 lines) and nine slice cards. A position is one table row (handle, one line, owner file, source pointer); instruction text stays in its proposal and is not copied. A closed slice is deleted from the file; its commit is the record.

| slice | player-visible outcome | realm falsifier (seeds 0, 1, 2; control) | NINE conjuncts | absorbs | lane |
|---|---|---|---|---|---|
| **0. A base that reads true** | nothing new happens; the log can be read as an account | the L and D tables above recorded at 4 seasons × 3 seeds; B36.14's planted stories read above 0 and the edge null reads 0; no red test but the named `test_cr17` clause | R-06.c, R-07.d, R-09.b (re-read, `holds` flipped); R-04.c1 | B52 (less .07); B36.01 to .06, .08, .11, .14 to .17; B51.13, .14; Opus's deletions; B19.71 | `in_season`, `wr_season`, `mass_battle` |
| **1. People spend the season on what matters** | a challenged man answers; a holder builds; a ruler levies; a writ is obeyed or refused, not both; fear and scars weigh | `oblige` at or below 24% of acts; distinct verbs attempted above 36; no verb above half of chain ends (88% today); each new verb attempted and executed above 0 in 2 of 3 (control: `occasion_steps` 0, and the parent sha) | R-04.c6, R-06.a, R-08.a; part of R-04.a | reconciled G1 whole (S1, S2, B43.11, B45, B51.17, the temperature); the character flips B98.07, .08, .14, .15 with the scar bound | `in_season`, `ch_season`, `se_season`, `fa_season` |
| **2. People die, heirs claim, the wounded mend** | a death; a claim on the seat; a rival's grudge; kin harm weighs | `person.died` above 0 over 4 seasons (control `illness_rate` 0); `succession.claimed` above 0 after a holder's death; `stance.moved` above 0; a `--pick close` chronicle ends on a death at one seed or more | R-04.c2; R-04.a (`revoke`) | B37 (.13 to .15 on, in B98.50's band); B37p; B32.14, .33; B42.13 | `in_season`, `wr_season`, `pc_season` |
| **3. A wrong becomes a case; a challenge becomes a duel** | a petition reaches a judge who rules; a duel ends in a wound or a yielding | `petition.carried`, `case.opened`, `matter.determined` above 0 in 2 of 3; `accept.declared` then a duel ending; one chain crosses person, office and verdict (control: slice-open sha) | R-04.a (`determine`, `open_case`), R-04.c5 (i), R-04.c7 | S3, S4, S10; B27's held positions; B28.02, .04, .05, .07, .09, .31, .34, .36; B50; B26's inquiry items; B36.07; B44f; Opus's warrant and self-case rows; B37.11, .12 | `sc_season`, `fi_season`, `pc_season`, `combat` |
| **4. Lords raise armies; a war is fought; towns are fed or starve** | armies form, a field is fought, the beaten side leaves; grain moves to a short town or people thin | `war.declared`, `field.won + field.lost` above 0 in 2 of 3 at 4 seasons; one defender re-homes; `transfer.made` above 0; hunger deaths above 0 with `famine_loss` on (control off); losers' stance receipts above 0 | R-04.c4, R-07.c, R-04.c5 (ii, iii), R-04.a (`dispatch`) | S5, S6, S7; B22; B20's remainder; B11F1; B12c's three; B23.04, .12 to .14; B43.08; B98.28 to .31; the GD-1 route | `mb_season`, `mass_battle`, `se_season`, `fa_season` |
| **5. Grievance gathers and an era turns** | hunger and wrongs become petitions, a gathering, defiance; a strand concludes | strands concluded above 0 (0 today); world-antecedent share above its slice-0 value in 3 of 3; a hunger season precedes a gathering in one chain (control: the `dearth` row off) | none new; R-01, R-02 re-read | B51 at drafted values, on; B38.04, .05, .07 to .13, .57 to .64, .82 to .84, .88; B21s; B11F2; B98.42 | `wr_season`, `fa_season` |
| **6. Thread** | a practitioner reads another, works a site, and pays in coherence | `thread_read` formed, attempted, executed in 2 of 3 (B35.07's own gate); `coherence.changed` above 0 | R-05 rows | B35; B36.10 | `threadwork`, `wr_season` |
| **7. The seat** | a player's turn changes other people's later seasons, and he can read how | two policies at one seat: others' acts differ in a later season in 2 of 3 (control: same policy twice, 0); the seat's journal names a subject on every line; the recap lists a strand he moved | R-04.c1 kept | B41 (contract half opens after slice 0; pins at close); B38.74 to .77; B34's two unmet arms; B39's proxy item; B39a | `go` lane files, `in_season` |
| **8. The count** | THE NINE read on a world that runs | every conjunct's own argv; every verb row started or deleted; 8 seasons × 3 seeds all-on against the slice-0 base | R-05.a, .b, .c; all | B99; HZ-C; the verb ledger | the full gates, once |

**Order.** 0 alone. Then 1 and 2 together (decision files against bodies and MATTER files), each re-read on the merged tree. Then 3, 4 and 6, lane-disjoint, at most three in flight. Then 5, which reads deaths, verdicts and hunger. 7's contract half runs beside everything from slice 0; its close and 8 are last. Critical path: 0, 1, 4, 5, 7, 8.

**Each slice's pin group is the slice.** One re-record at its close, naming every mover. **Stop condition:** the falsifier met in 2 of 3 seeds, the L and D tables not below the previous close, the named conjuncts re-read. A mechanism whose realm line reads 0 after one repair round is reverted or deleted in that close (nothing ships inert) and reported; the slice still closes.

**Process changes.**
- Close economy: one `methodology-close` per slice, the lane the slice names, no per-item ledger commit, no `.99` ceremony commit.
- Gate rule: the slice's realm line; an item's hand-built test is the author's inner loop and is kept only if it observes game state (§0.1 pt 3).
- Flips land with their mechanism; no "DIALS AT CONTROL" line exists.
- Every slice opens on `main`'s tip and is re-read after merge before the next opens.
- A verb ledger in the plan head: each of the 72 rows names the slice that starts it or the date it is deleted.

**What this supersedes in the reconciled plan and Opus's decisions, and why.** Kept: Decisions 1 to 5, 7, 9, the realm line (R5), the temperature at the slate's close (R1), the retreat's dated test (R3), amended holders (R4), flee's default. Superseded: (a) **G2 as a separate group and the B98a split** (Decision 6's first row): a flip is read with its mechanism's slice, which is R5's own logic carried through; (b) **G4's order** (story last): the readers move to slice 0 and deaths to slice 2, because nothing can be steered by an instrument that arrives after it; (c) **Opus's pin groups G0 to G4** become the slice boundaries; (d) **v14's lanes and waves** give way to slices, so "one open batch per lane" no longer orders work.

**Rules the rewrite would amend. Each needs Jordan's word; none is assumed.**

| rule | where | change | whose |
|---|---|---|---|
| THE NINE's `status:` edited only by B99 | A-114; v14 line 5, §8.5 | `holds` flipped and `status` re-derived at each slice close | **Jordan's ruling** |
| Stored goldens re-recorded once, at B99; 13 `shipped_pin` tests deselected | P15 (Jordan, 2026-11-26) | re-record at every slice boundary and re-select the 13 tests, so realm drift is watched | **Jordan's ruling**; his 2026-12-14 ruling already lets a plan written after v14 name its groups |
| One active plan per lane; adoption retires the superseded | CLAUDE.md §2 (RULED) | no amendment: v15 is adopted and v14's 52 files retire with `FORK:` rows in the same commit | **Jordan's adoption** |
| A row leaves the verb table only by a ruling | R-05.b's text | confirm ED-IN-0409 (5) is that ruling for a row still at 0 at slice 8 | **Jordan's** |
| R-04.c4 and R-07.c read at one season, all three seeds | `requirements.yaml` (mechanism; conjunct text `[ASSUMPTION; Jordan to correct]`) | four seasons, 2 of 3 seeds | Jordan's to correct |
| R-06.b | `requirements.yaml` | removed as non-counting | Jordan's to correct |
| No item gate past two seasons | P10 (Jordan's words) | none needed: a slice close is P10 exception (3)'s horizon reading | n/a |
| CLAUDE.md §6 names batch `B41-go-port-gate` | CLAUDE.md §6 | the pointer names slice 7; no line added (cap 645 holds) | agent-revisable |

**Expected count.** Flip-capable steps on 16 of 17 (R-06.b leaves). Honest expectation at slice 8: about 30 to 33 of 36 held and seven or eight rows met, R-05 depending on how many rows are started against deleted. [CONFIDENCE: low to medium; no slice has been run.]

## H. What survives for Jordan

1. **Flee** (unchanged from the reconciled plan). Recommendation: leave unbuilt, design-first line in slice 3.
2. **Authorise the rewrite's two rule changes:** A-114 (count THE NINE at each slice close) and P15 (re-record stored pins at each slice close). Recommendation: yes to both; they are why a month's regressions and three already-held conjuncts went unseen.
3. **Is the player's character a Thread practitioner?** Canon gives the practitioner the game's arc (coherence, P-10 and P-15); the engine seats the player as any office-holder and no verb reaches threadwork. If yes, slice 6 moves beside slice 1 and the seat (slice 7) is built on it; if the player is any seated person, slice 6 can run late. These are different games. Recommendation: the seat is any person, and thread is one tradition among others (the PC tradition suite of 13 Dec points that way), so slice 6 stays where it is; say if that is wrong.
4. **Adopt v15 and retire v14** (the act §2 reserves to him), and confirm the horizon correction to R-04.c4 and R-07.c.

Drafted for his correction, not forks: which factions start hostile to which neighbour (slice 4), mortality rates (slice 2), the occasion rows' worth (slice 1).

## Not verified

- One seed for the month-open control; two seeds, two seasons for L and D; nothing here is a rate.
- The commit classes rest on the audit's batch cards; I opened the cards, not each diff.
- The position census is a regex over plan headings and gate lines; inserted positions with other heading forms are missed, and "about 300 / 270 / 80" is by batch.
- B35's edge on B32 was read at two DEPENDS lines; B38's nine gates were not opened item by item.
- No slice's falsifier has been run; R-04.c2's `responded` stage and R-05's reach are the weakest expectations.
- `valoria-game` was not visible; CI results on `main` were not read (CLAUDE.md §11).
- Whether `holds` may be flipped outside a batch's `.99` is my reading of IS-A-12 and A-114, not a ruling I opened.
