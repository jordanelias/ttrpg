# Era, regime and strife: the ruled design, part 1 (sections 1 to 7: adjudication, state, charter, gaps, transition)


## Status: RATIFIED by the merge of PR #668 (ED-1094; Jordan, 2026-12-14: "ratify the design and merge entirety"); design only, resolves nothing at runtime (CLAUDE.md §0.05). Rulings R-1 to R-27 and R-15b were made on Jordan's delegation and stay his to overrule; the three calls held back at landing were ruled at ED-WR-0025. Ledger rows: ED-WR-0024, ED-WR-0025, ED-IN-0408.
## Lane: WR (Batch B51); the Layer-1 exception (R-15) is IN's (ED-IN-0408). Sequential parts, in reading order: `10_design_ruled_part1.md` to `_part4.md`. The plan text is `workplans/valoria_master_workplan_v14_part4.md`; the head and Jordan's rulings J-1 to J-6 are `00_head.md`.
## Evidence note: the measurements cited as `fable_work`, `opus_plan_work`, `parity_work` and `bias_work` were run in a session scratchpad and are not kept (CLAUDE.md §0.1 pt 3: the record is the number and the command in the text). Read counts as of the tree at `4091a14`, four seasons, seeds 0 and 1 unless stated.

---

**Verdict.** The assemblage as shipped does not do what the goal needs: era, constitution and strife are three readings that no step of the season loop consumes (the era is read by nothing, the court's constitution is a constant, no person holds a strand), and Batch B51 as written would not change that, because its trigger stamps a Rung on everyone under it (which forms journeys, not strife), its `mandatory` mark has no reader, and its `held_clock` breaks `holonic` §22.4 clause 2. **[REVISED in the remedy round, section 13: one Layer-1 exception is now adopted (R-15), a head seat changes hands through `occasion_steps` and not the mandatory mark (R-25), and the first dial is `occasion_steps`; read section 13's head first.]** The first round's smallest set of changes was five edits to existing owners and no Layer-1 amendment: (1) the trigger becomes each person's own grievance, read person-side, answered by the strife verbs that take a person or a seat; (2) the cross-person count becomes the Query Layer 1 already specifies and nobody built (the share of persons under a rung with a live commitment against its holder, `09_WORKED_EXAMPLES` §2), gating collective acts at the fold; (3) the constitution in force is one world reader that replaces the `REGIME` constant and declines unlawful acts at formation; (4) grievance fades through the one owner of fading, so strife can end; (5) B38's era and strand positions land first, and the one switch that lets a head seat change hands goes live, so an era can turn.

Read-only on the repository. Everything below is from files opened at the line cited, from the runner and audit reports (cited by name), or from three measurements of my own in `fable_work/` (`griev.py`, `share.py`, `plots.py`; four seasons, seeds 0 and 1; the realm hashes after four seasons equal runner R2's, `49883d71d0996916887caa02c78c84a6` and `a0f4e2b363bfe8f57fa23734da5431e1`, so the instruments did not perturb the run). No sub-agent was used. Where I did not verify something, the row says so.

**Limits of this report, stated once.** I did not re-run audit 2's four-season emulation of the B51.04 stamp; I read the mechanism it describes (`world_q.py:5929-5950`, `:6481-6548`) and rely on its counts. I did not open `proposed_held_share.py`; the brief says to treat it as false, and nothing below uses it. I did not read `30_GO_F`, the strife master `00_MASTER.md` or the two uploaded study files in this pass beyond what the 2026-12-07 proposal head and the plan copy from them. I read B38's index and positions .51, .57, .58, .59, .61, .84 only. Rulings that lean on unread text say which.

---

## 1. Adjudication: where the inputs disagree, and what the tree says

| # | the disagreement | checked at | decided |
|---|---|---|---|
| A1 | `Question.mandatory` on the trigger: audit 1 "sound" (AX-2 and T-b form); audit 2 "no reader" | `world_q.py:6379` sorts on `mandatory`; `:6544` sets it afterwards, on `out[:1]`; no reader in `decision/`, `loop/`, `seam/`, `harness/`, `boot/` (grep, earlier in this pass); the one effective use is the pre-sort mark at `:6340` | **Audit 2 is right.** The mark is lawful in form and does nothing. Audit 1's verdict holds only as a statement about axioms |
| A2 | B51.04's stamp: the plan presents it as the strife trigger; audit 2 says it forms only Rung-class verbs | `_stamped` routes a referent by class (`world_q.py:5929-5950`); the Rung rows are `convene, march, marshal, migrate, move, requisition, surrender`; `petition`, `arrest`, `conspire`, `evade / defy`, `seize`, `declare` take a person, a seat, a Record or a Proposition (`verb_table.yaml`, rows read) | **Audit 2 is right** (mechanism confirmed by reading; its counts, 86/86 forming `migrate`/`move`, are not re-run) |
| A3 | `held_clock` and §22.4: the plan checks clause 1 and passes; audit 1 says clause 2 fails | `holonic_ARCHITECTURE.md` §22.4 clause 2, read: "No resolver-side Query may aggregate per-person tallies across holders"; `held_clock` is a sum of `single_holder_counter` tallies | **Audit 1 is right.** STRUCTURAL conflict; a defect in the input, not a bypass anyone proposed |
| A4 | audit 1's replacement (`held_share`: count persons whose own reading passes) | audit 1 itself: passes clause 2's letter, fails §20 and `04` §B.2 without a Layer-1 hunk | **Not adopted.** R-2 takes the Query Layer 1 already licenses; the hunk is recorded in §8 as the rejected bypass and the revert |
| A5 | `refusal_memory` at control: the plan and the earlier Sonnet answer say 0.0; audit 2 says 0.5 | `data/fixtures.py:1506` (opened earlier in this pass) | **Audit 2 is right**: 0.5 ships. Any B51 position that calls a refusal "inert at control" is wrong |
| A6 | a claim-kind predicate as the held state (`held.kinds` from the strife kinds) | audit 1: 85/86 persons hold a strife-kind claim after one season | **Audit 1 is right**: saturated, and a positive-feedback loop. Not used |
| A7 | θ on `grievance_against(...).total` above `BUILD_TIME_GRIEVANCE` 2.0 (audit 1) | my run: after four seasons one person of 86 is past 2.0 toward any governor (seed 0), none (seed 1); `.deeds` is 0 at build by construction (`person_q.py:253`) | **Decided differently**: the threshold reads `.deeds`, which no build-time state can trip, at a lower value (R-3) |
| A8 | camp opposition (`commensurate` −1) as the held state | my `share.py`: at build, the share of a settlement's residents whose affiliations strain against its governing holder's has median 0.00, q75 0.50, q90 0.80, max 0.89, identical at seeds 0 and 1 | **Rejected as a trigger** (it is authored content, standing at tick 0); **kept as the side gate** |
| A9 | "strife reaches persons" (`stamp_flow_stakes=True` ships) against R3 and R4 | R3: `flow_stakes` reaches 0 persons in 2 seeds × 4 seasons; R4: `flows_known` empty 86/86; my runs end with 2 strands and 1 strand, one era each, open | **R3 and R4 are right** |
| A10 | R4's causal "depth" figure | R4's own control: a shuffled-cause null reads deeper than the real log | **Overstated by construction**; depth is dropped as a measure. The citation share (F19) stands |
| A11 | R2's "obligation direction reversed" | R2 itself: a wording gap against the premise sentence, not a behaviour defect (ARCH F.18) | **Wording only**; no change |

---

## 2. Current state (the baseline)

| element | what the shipped engine does | evidence | what reads it |
|---|---|---|---|
| era (the period) | `world_q._eras` cuts the log into `Era(id, moves, strands, concluded)`; one era opens at tick 0 and has not ended after four seasons; it has no name, no rule, no conditions, no Event | R3 (4), (5); my runs: `eras [(120, False)]`, `[(253, False)]` | the harness only; 0 loop calls to `flows_in`, `_eras`, `open_era` (R3) |
| era (the court's sense) | `sigma.py:1683` `ERA = "plain"`, a constant; `arrangements.yaml: context.eras` has three rows, two with no emitter | opened | `_rite_of` and the proceeding wrapper, `sigma.py:1959` |
| constitution | `REGIME = "crown"`, a constant; `_lawful` is called and cannot refuse under `crown` (`unlawful: []`) | `sigma.py:1683`, `:1756`, `:1971`; R3: 717 calls, 0 refusals possible | the court only |
| regime (camp of shared opinion) | `commensurate` grades two persons' held affiliations; `_credit` (`regime_gain` 0.5) uses it when a telling is weighed; in play it only lowers credit | `world_q.py:7604`; R3: 38 firings, {−1: 34, 0: 4, +1: 0}; R4: −1 for 1029 pairs, +1 for 6 | WITNESS, channel 4 |
| strife strands | `strife_kinds` roster and the strand grammar (`_attach`, `_links`, `_concluded`); a content opener (petitions about the king) makes a realm-wide strand; a household-scale arrest opens the realm era | R3 (1), (4) | the harness; `flow_stakes` |
| strife to a person | `flows_known` reads only `opens` kinds; `flow_stakes` stamps nobody | R4 (4); `world_q.py:7690-7843` | `questions_for` splice, `:6481-6508` |
| trigger family | B21d.06 clocks, bands and `believed_bands`; B12b.13 `tally_axes`; every switch off; `band_stance` and `band_pursuit_gain` reach `choose` | `world_q.py:4508`, `:4523`; `choose.py:560-615` | `choose`, at 0 |
| occasion carrier | B48 landed: `Question.occasions`, `occasion_answers`, `occasion_term`; `occasion_steps` 0.0; B49's movers not landed | `world_q.py:5916-5950`; `rosters.yaml:4799-4805` | `choose`, at 0 |
| grievance | `grievance_against` (deeds, stance, creed); 0 at build; after four seasons 38 and 32 of 86 persons hold some toward a governor of their settlement, q90 0.99 and 1.00, max 2.20 and 1.82; it rises and almost never falls (seed 0: rose 16, 18, 8 against fell 0, 1, 2) because `_deed_grievance` reads stored confidence | my `griev.py`; `person_q.py:185-270` | `options.py` betrayal decline only |
| plots | `conspire` mints an OUGHT Proposition `plot:<seat>` with commit edges; 5, 17, 26 live edges after seasons 1 to 3 (seed 0), 18 distinct plotters; 1 plotter is also aggrieved | my `plots.py`; `effects_information.py:1555-1601`; `gate.py:327-334` | `plot_held`, `plot_targets` |
| choice | seven terms, three live (pursuit, stance, duty); 74% of choices are a draw; arcs are repeats | R4 (2); R1 (8) | — |
| record | 68% of act-caused events cite no Event; `Act.reads` is empty 2034/2034; `Scene.decided` is not in the log | R4 (1); `loop/resolve.py:360-400` | chronicle |
| seats | no seat changes hands without a hand: 0 of 34 in 2 seeds × 4 seasons; a spine vacancy stays unfilled | R2 (4) | — |
| body | a wound changes how many scenes a person gets (budget 5 to 2), never which acts he is offered | R1 (1); `decision/budget.py:77` | `pack_scenes` |
| faction standing | `faction_q.standing` composes footprint, density and sovereignty; a member's deed does not move it | R2 (3); `faction_q.py:120` | hosts |

---

## 3. Desired state: the directorial charter

Derived from Jordan's words in the brief (the goal sentence and J-1 to J-5) and from the premises, not from the plan's text.

**What each of the three effects, and at which level.**

| | level | what it is | what it effects, top-down | what moves it, bottom-up |
|---|---|---|---|---|
| **Era** | the realm | the named period: who rules, and which troubles stand | it fixes which constitution is in force (through the ruler), it names the conditions the court weighs and a person believes, and it is the chapter heading of the record | it turns only on Events: a head seat opening or closing, a trouble opening or its last one closing. It is a function of the log, never a field (T-a), and it never acts (AX-1) |
| **Constitution** (the form of rule; the court's sense of "regime") | the realm and its seats | the law in force | **availability, by rule** (J-1, J-5): which acts and which rites may be formed at all, and how the court weighs authorities | a change of ruler, which persons bring about |
| **Regime** (Jordan's sense: a camp of shared opinion) | person to person | who stands with whom | **a bias, never a gate**: whose word a person credits, whom he regards, which side of a strife he is on | a person's convictions and commitments, which his own experience moves |
| **Strife** | a rung and those under its holder | the organised conflict: it opens, grows, joins, concludes or lapses (J-2) | it makes collective acts formable when enough persons stand together (J-4: an occasion, never an outcome), it puts stakes on the table of those within it, and it is the trouble an era is named for | one person's grievance, then his commitment, then the count of commitments |

**What must hold bottom-up.**

- **C1, character consistency.** Every act is one person's, formed from his own ledger, convictions, body and edges. A context input may do exactly three things to him: remove or add an option by rule; put an occasion on his table with a named answer; bias his draw through the existing terms. It never selects his act, and nothing reads his ledger but his own reading of it.
- **C2, worldly churn integrity.** With nobody watching, matter, bodies and memory keep moving: grievances fade, strands end, seats fall vacant and are filled, eras turn. Nothing ratchets and nothing is frozen at its build value.
- **C3, a record a reader can follow.** A strife act cites the Events that occasioned it. An era has a name, an opening Event and a closing Event. A collective act names the commitments that made it formable.
- **C4, the determinism split (J-5).** Availability is decided by rule. Everything else biases a draw.

---

## 4. The gap, element by element

| element | desired (charter) | shipped | finding that shows it | closes at |
|---|---|---|---|---|
| era has a name and turns | a period with rule, conditions, opening and closing Events | unnamed, opens at tick 0, never ends | R3 (4), (5) | Stage 0 (B38.57 to .59) and Stage 5 (R-11) |
| era reaches a person | he believes an era and it biases his draw | read by nothing | R3 (2) | Stage 0 (B38.58) and Stage 4 (R-9) |
| the constitution is in force | availability by rule; changes with the ruler | `REGIME` constant; 0 refusals possible | R3 (3) | Stage 1 (R-5, R-6) |
| "era" and "regime" each mean one thing | one word, one meaning | two senses each | R3 (5) | Stage 1 (R-7) |
| a person holds a strand | those within a strife find its stakes on the table | `flows_known` empty 86/86; `flow_stakes` 0 persons | R4 (4); R3 (2) | Stage 3 (R-2) |
| strife opens from grievance | the aggrieved act against the one who wronged them | petitioners are less aggrieved than non-petitioners (7/51 against 17/34); grievance planted on 6 of 8 residents for four seasons gives 0 strife strands | R3 (1), (7) | Stage 2 (R-1, R-3) |
| the trigger forms strife | a threshold makes a strife code available | B51.04 forms journeys; `mandatory` unread; `held_clock` unlawful | audit 2; audit 1; A1 to A3 | Stage 2 and Stage 3 (R-1, R-2), B51.04 rewritten |
| J-5's aggregate is lawful | a count the architecture licenses | the plan's sum of tallies breaks §22.4 clause 2 | audit 1 | Stage 3 (R-2), no bypass |
| strife can end | grievance fades, strands lapse | grievance rises and does not fall; a settled strand does not end the era | my `griev.py`; R3 (4), (7) | Stage 2 (R-4) and Stage 5 (B51.05) |
| the court receives strife | J-3 names the court | `STRIFE` constant; B51.06 BLOCKED | R3 (3) | Stage 4 (R-8) |
| regime moves both ways | shared opinion raises credit as well as lowering it | credit only lowers (34 of 38) | R3 | Stage 0 (B38.21 to .23) |
| the record explains | acts cite what occasioned them | 68% cite nothing; 74% of choices are a draw | R4 (1), (2) | Stage 2 (R-10) for strife acts; the draw share is B49's and B98's |
| seats change hands | churn without a hand | 0 of 34 | R2 (4) | Stage 5 (R-11) |
| a wound changes what a person is offered | body consistency | scene count only | R1 (1) | Stage 5 (R-12) |
| a member's act moves his faction's standing | bottom-up into the faction | not moved | R2 (3) | not built: R-13 (accepted, with reason) |

---

## 5. Three facts found in this pass that change the design

These are observations, not findings padded onto the runners'. Each was read or measured as cited, and each removes work.

1. **The engine already has the weighted aggregate of the common people: the cohort.** A cohort is a Person at weight above 1 (`state/carriers.py:973`, S9's sentence); 40 of the 86 persons are cohorts (39 at weight 2, one at weight 4; `share.py`). Its ledger is the held state of the people it stands for and its weight is their count. `conspire` and `retain` are the only rows that mention a cohort, and they exclude it; **no row in `verb_table.yaml` requires co-committed persons to be present** (script over every row's `requires`). So the Query that `09` §2 licenses (the share of live commitments against a holder) would have no consumer today.
2. **The person-side grievance occasion already exists in three class-specific forms.** `disputes_held` stamps a `Disputant` for `challenge` (`world_q.py:5807`); `plot_targets` stamps a `Target` for `conspire`, for "each man his own ledger names as holding a seat and whom he reads below 0" (`world_q.py:5875`); `grievance_creeds` stamps a rival creed for `declare`, `commit` and `argue` (`world_q.py:4217`). What is missing is not a producer but (a) a threshold on wrongs done to him by the one who governs him, (b) the strife answers that the common people can form, and (c) fading.
3. **Strife openers are acts of force a person can already take; plots are not strife at all.** `strife_kinds.opens` is `field.won, field.lost, rung.seized, rung.razed, record.seized, arrest.made, compliance.withheld, requisition.taken, site.damaged` (roster read by script). `plot.laid` and `plot.joined` are in no list. After four seasons there are 32 and 26 live plot commitments by 20 and 18 plotters, and exactly one plotter in each seed is past the grievance threshold toward a seat that governs him (`plots.py`): plots are drawn, not grieved, which is R4's "arcs are repeats" seen from the other side.

---

## 6. Findings reconciled and resolved

Marks: **C** confirmed (opened or re-measured by me, or the mechanism read); **D** disputed between inputs and decided (§1); **O** overstated; **U** not reproduced by me, relied on as reported. Lens A and Lens B are stated only where a resolution adds or moves something; "none" means an edit inside an existing owner with no Layer-1 row engaged.

| # | finding | mark | resolution | lands | cost | falsifier | conformance |
|---|---|---|---|---|---|---|---|
| F1 | era read by nothing; unnamed; never ends (R3 2, 4, 5) | C | B38.57 to .59 as written (rule, conditions, the turn rule, `era_known`); nothing new | Stage 0 | none beyond B38 | B38.57's own (two adjacent eras with the same rule and no conditions) | Lens B: a reading, T-a; no conflict |
| F2 | `REGIME` constant; `_lawful` cannot refuse (R3 3) | C | R-5: one world reader replaces the constant | Stage 1, B51.01 | edit | planted world: move the head seat's hold to a theocracy's faction and a `debate` row is refused; rename falsifier | Lens A: value in a roster the loop opens; Lens B: `seam/wrappers/` reads a world Query, `04` §A.2 seam row; no conflict |
| F3 | `lawful` as a world-only stem never declines at formation; `<verb>.unlawful` absent from `emits_on_refusal` (audit 2) | C (`requires.py:880-917` read earlier) | R-6: decline at formation; the fold refusal stays as the backstop | Stage 1, B51.02 | edit | a person under a planted theocracy is not offered an unlawful row; with the formation decline stubbed out the fold emits `<verb>.unlawful` | AX-7 scope clause: a permission is held with certainty, so `decision/` receives it as a slot, not a World read (AX-2 holds) |
| F4 | "era" and "regime" each name two things (R3 5) | C | R-7: two key renames, one commit | Stage 1 | pure rename | hash equal; the anti-fabrication gate run in CI's mode | Lens A: word rule, ED-IN-0179 |
| F5 | B51.04's stamp forms journeys (audit 2) | D (A2) | R-1: the Rung stamp is dropped | Stage 2 | deletion from the plan | — | — |
| F6 | `Question.mandatory` post-sort has no reader (audit 2) | D (A1) | R-1: B51.04 no longer uses it; the write at `world_q.py:6544` is deleted in the same commit (no engine reader in five packages, by grep; `test_cr89_clocks.py:369`, A-47's test of the vassal trigger, asserts it and is edited to assert the stamp instead) | Stage 2 | one line | hash equal | valoria-simplify rung 1 |
| F7 | `held_clock` breaks §22.4 clause 2 (audit 1) | D (A3) | R-2: not built | Stage 2 | deletion from the plan | — | STRUCTURAL conflict removed, not bypassed |
| F8 | trigger row's `verbs:` read by nothing; a `held` row would be folded by five Event-fold readers (audit 1, audit 2) | U | moot under R-1: no clock row is added | — | — | — | — |
| F9 | threshold defects: confidence applied twice, unsigned stake, second owner of the noisy-OR and of grievance, `n0`, coarse k-of-n, cohort amplification, inert hop discount (audit 1) | U | moot under R-1 and R-3: the one owner `grievance_against` is read, once, per holder; no share is formed | — | — | audit 1's population-clone test now holds trivially: adding unaggrieved neighbours changes nothing for the aggrieved | one owner (CLAUDE.md §8) |
| F10 | grievance never falls; lock-on (audit 1; my run) | C | R-4: `_deed_grievance` reads `present_confidence` | Stage 2, new B51.08 | edit, behind a switch | a person whose wronging claims are all older than confidence over decay seasons reads 0 and loses the occasion | `state/ledgers.py:16` is "THE SINGLE OWNER of how a claim fades"; routing a reader through it is §8 |
| F11 | faded memory at confidence 0 still rules an act out (R1 2) | U | the same defect at a second site (`person_q.py:2761`, per R1): route it through `present_confidence` in B51.08's commit | Stage 2 | edit | R1's own case | same owner |
| F12 | petition flood read as a realm movement; petitioners less aggrieved (R3 1) | C | B38.57 already keeps content openers out of `troubled`; B38.62 and .63 bound the link rule. Order them before any B51 mover (they are) | Stage 0 | none | B38.57's `test_two_petitions_do_not_trouble_the_realm` | — |
| F13 | grievance planted on 6 of 8 gives 0 strife (R3 7) | C | R-1, R-3 | Stage 2 | edit | R3's planted world, re-run with the switch on, forms at least one answer on the new class | see R-1 |
| F14 | no person holds a strand; `flow_stakes` reaches nobody (R4 4, R3 2) | C | follows from R-1: the answers emit `opens` kinds (`compliance.withheld`; `riot.made` when B38.84 lands it as an opener), which WITNESS already carries and `flows_known` already reads [REVISED, R-23: WITNESS does not carry them to the settlement; one reach row is needed] | Stage 3 | one roster member | four seasons, seeds 0 and 1, the switch on: `flow_stakes` non-empty for at least one person | registry row; no conflict |
| F15 | household arrest opens the realm era; a settled strand does not end it (R3 4) | C | B38.57's turn rule (`troubled` needs a realm-rung strand, non-content opening) | Stage 0 | none | B38.57's | — |
| F16 | no intensity order among strands (R3 6) | C | R-9: the Turmoil clock's bands are the intensity order, and already exist | Stage 4 | none | — | no second ladder |
| F17 | court `STRIFE` constant, B51.06 blocked (R3 3) | C | R-8 | Stage 4, B51.06 | edit, behind a switch | planted `civil_war` condition: the rite's `turns` reads the `war` row | overwrites ED-IN-0352 (3)'s reading; see §9 |
| F18 | credit only lowers (R3) | U | B38.21 to .23 as written | Stage 0 | none | B38.22's | — |
| F19 | 68% of act-caused events cite nothing; `Act.reads` empty (R4 1) | U | R-10 for acts formed on the grievance occasion; the rest is not this plan's (H-343) | Stage 2, inside B51.04 | one roster member; the log gains ids, so the hash moves **only when the switch of Stage 2 is on** | every act formed on the class cites one deed Event about its referent that exists in the log before it | `04` §C.11 explanation contract |
| F20 | 74% of choices are a draw; arcs are repeats (R4 2; R1 8) | U | resolved in the remedy round by R-17 and R-18 (13.2); first-round text: B49's movers and B98's dials own the draw share. R-1 changes which occasions exist, not the temperature | — | — | — | — |
| F21 | no seat changes hands unattended (R2 4) | U | R-11 | Stage 5 | one dial | four seasons, two seeds: at least one `tenure.opened` on a vacant head seat by a claimant, and B38.57 reads a second era | T-b and A-47: a threshold opens a question, never decides it |
| F22 | a wound changes scene count, not offers (R1 1) | U | R-12 | Stage 5 | edit, behind a switch | R1's 65 candidates at 7 body levels differ at the lowest band | availability by rule (C4) |
| F23 | faction standing ignores members' deeds (R2 3) | U | R-13: accepted as it is | — | — | — | T-h |
| F24 | `refusal_memory` ships 0.5; off-control dials (audit 2) | D (A5) | every "equal at control" line in B51 names the shipped value, not 0.0 | plan text | none | — | — |
| F25 | B38 items B51 leans on are unbuilt (audit 2) | C | Stage 0 is a gate, as the plan already says | — | — | — | — |
| F26 | Turmoil and Church Influence believed bands already reach `choose` (audit 2, "a seventh route") | C | R-9: this is the route; no new one is added | Stage 4 | none | — | — |
| F27 | `dispensation.ignored` is the Failure band of `issue`; `oblige` binds the doer; generic `tenure.opened/closed` (R4 6, R2 7) | U | names only; not this plan's. One line: correct at the verb rows' next edit | — | — | — | — |
| F28 | `transfer` open to any person over any rung's stores (R2 lead) | U | out of scope by the brief; one line: it is a treasury defect, owned by the lane that owns `effects_economy.py` | — | — | — | — |
| F29 | natural news reaches one person in 144 of 147; `event_place` of a death is None; `stores.changed` has no amount; ageing and illness ship 0 (R1 4 to 7) | U | not resolved here; none touches era, constitution, regime or strife except through reach, which R-1 does not depend on (a grievance is over a person's own ledger) | — | — | — | — |
| F30 | holder's upkeep duty offered to no one; `oblige` flood (R2 5, 6) | U | not resolved here (H-158, H-493) | — | — | — | — |
| F31 | governors histogram: four persons govern 30 or more of 38 settlements (audit 2) | C (my run: `p_npc_020` is the most-aggrieved-against in both seeds, 13 persons at season 4, seed 0) | accepted: a king who wrongs many is aggrieved against by many; R-3's threshold is per holder, so there is no fan-in to cap | — | — | — | — |
| F32 | ED-IN-0352 (5), weighting upward influence by office rung (audit 2) | U | R-2: nothing to apply it to | — | — | — | — |
| F33 | R4's depth measure | O (A10) | dropped | — | — | — | — |
| F34 | R2's obligation direction | O (A11) | wording | — | — | — | — |

Thirty-four findings: 14 confirmed, 4 disputed and decided, 2 overstated, 14 relied on as reported.

---

## 7. The transition: six stages, each a playable state

Every ruling carries `[RULED-BY-FABLE on Jordan's delegation; overrulable]`; the tag is not repeated. A content value is a draft tagged `[ASSUMPTION; medium; Jordan to correct; revert: …]` with the measurement it came from. Ledger ids are written `ED-WR-<next_free>` because `references/id_reservations.yaml` allocates at landing (CLAUDE.md §4); I did not allocate.

### Stage 0 — B38 lands as planned (no change to its text but one)

**Extends:** `_eras` (rule, conditions, the turn rule: B38.57), `believed_holder` and `era_known` (B38.04, .05, .58), the bounded link rule and strand state (B38.62 to .64), accord and the lean (B38.21 to .23), dues and waiting (B38.07, .09), the cohort's moves and `riot` (B38.82 to .84). **Replaces:** the rule that any strife move under the realm opens the era. **Retires:** nothing.
**The one change:** B38.84's `riot.made` joins `strife_kinds.opens` and the `turmoil` feeders in the commit that lands the row (F14, R-9); B38.51's design says so. If B38.51 ends STOPPED, Stage 3 carries it.
**In play against the baseline:** the era has a name and a holder, petitions no longer trouble the realm, and a person can believe an era. No choice changes at control.
**Hash:** as B38 states per position. **Falsifier and control:** B38's own.

### Stage 1 — the law in force (B51.01, B51.02 rewritten)

**R-5 | Which constitution is in force, and who owns the answer? | (a) keep `REGIME = "crown"`; (b) a stored field on the realm rung; (c) a content map faction to constitution; (d) derive it from data already in the tree | RULING: (d). `world_q.constitution_in_force(w) -> str` returns the `context.constitutions` row whose single top `power` authority equals `AUTHORITY_BY_FACTION[faction of the realm head seat's holder]` (`realm_head_seat`, B38.57 step 3). Where the seat is vacant it reads the last holder's, found from the log, never stored `[ASSUMPTION; medium; Jordan to correct; revert: a vacancy reads the first row]`. Where no row's top authority matches, the first row. `sigma.py` calls it in place of `REGIME`. | Derivation: `_lawful` already computes a row's own authority this way (`sigma.py:1759-1760`); `_power` already reads `AUTHORITY_BY_FACTION` (`:1754`); the three rows' top authorities are distinct (`polity`, `church`, `guild`; rows read). Charter: the era fixes the constitution through the ruler. T-a: a function. | Reverses if wrong: one function body; the constant returns. |**
- Ledger row: `{"id":"ED-WR-<next_free>","status":"RULED-BY-FABLE","needs_jordan":false,"text":"The constitution in force is a Query: the context.constitutions row whose top power authority is the authority of the realm head seat holder's faction; no stored field, no faction-to-constitution map."}`
- Plan edit: B51.01's INSTRUCTION step 1 becomes the sentence above; its content map, if it names one, is struck.

**R-6 | Where is an unlawful act declined? | (a) at the fold only (the plan: `lawful` as a world-only stem); (b) at formation only; (c) at formation, with the fold refusal kept | RULING: (c). `questions_for` puts the constitution in force on the person's `View` as it puts his remits; `options.py`'s person-side eligibility declines a row the constitution names `unlawful`; the fold keeps the refusal and each affected row gains `<verb>.unlawful` under `emits_on_refusal`. | Derivation: audit 2 (a world-only stem returns UNKNOWN person-side, `requires.py:880-882`, so the act is formed, refused at the fold, and `refusal_memory` 0.5 then weighs on the next choice); AX-7's scope clause (what is permitted is held with certainty; the H-71 ruling). Charter C4: availability by rule. | Reverses if wrong: drop the View slot; the fold refusal alone remains. |**
- Plan edit: B51.02 gains the View slot and the formation decline; its TESTS gain "not offered", and its HASH line names `refusal_memory` 0.5, not 0.0.

**R-7 | The two senses of "era" and "regime" | (a) leave; (b) rename the court's keys | RULING: (b). `arrangements.yaml: context.regimes` becomes `context.constitutions` (the plan already says so) and `context.eras` becomes `context.ages`; `sigma.py`'s `ERA` constant is renamed `AGE` and stays `"plain"`, a constant, because no emitter exists for `age_of_faith` or `mercantile`. | Derivation: R3 (5); B51.06's own text ("a third sense of era"); ED-IN-0179. | Reverses if wrong: a rename. |**

**In play against the baseline (stated plainly):** at the shipped realm nothing differs, because Valorsmark holds the head seat for all four seasons at both seeds and `crown` names nothing unlawful. The stage is visible only in a realm built or played into another constitution: under a Church head, `debate`, `parliamentary_debate` and `council_of_state` are not offered and cannot be held; under a guild head, the three inquisition rows are not. Stage 1 is the law waiting for a change of ruler, which Stage 5 supplies.
**Hash:** EQUAL (the reader returns `crown`; a pure rename). **Falsifier:** F2's and F3's. **Control:** the shipped realm at seeds 0 and 1, one and two seasons, equal to the parent. **Tier:** `sonnet`, `high`.

### Stage 2 — a person's own grievance is the trigger (B51.04 rewritten; B51.08 new)

**R-1 | What is J-4's threshold read on, and who is stamped? | (a) the plan: a `held_clock` per rung, a Rung stamped on everyone under it, a `mandatory` mark; (b) audit 1: a resolver count of persons whose own reading passes, with a Layer-1 hunk; (c) each holder's own grievance, person-side, stamping the holder he is aggrieved against | RULING: (c). One splice term in `questions_for`, beside `grievance_creed`: `aggrieved_at(w, p)` returns the persons `p`'s own ledger names as holding a seat (`holders_named`, the source `plot_targets` reads) whose seat reaches his home, and toward whom `grievance_against(p, H, fx).deeds` is at or above the threshold (R-3). Each is stamped in a class of its own, `Aggrieved` (`Disputant`'s precedent: no other row forms on it by accident). `rosters.occasion_answers` names what answers it: `conspire` (which today forms on `plot_targets`), `evade / defy` (where an order of his stands, as the row requires), `petition`, and `riot` for a cohort once B38.84 lands. D-8 applies: the occasion carries a sign; its weight is `occasion_steps`, B49's dial. Dropped from B51.04: `held_clock`, the trigger row and its `verbs:`, the Rung stamp, the `mandatory` mark; the write at `world_q.py:6544` is deleted, with `test_cr89_clocks.py:369` edited to assert the stamp. | Derivation: A1 to A3; §5 facts 1 to 3; D-6 (a producer over the person's own ledger is rostered; no store reader, so L1-R1 is not engaged); `09` §2 ("There is no ambient anger"; "the mayor does not know how bad it is": the holder is not stamped). Charter C1. | Reverses if wrong: remove one splice term and the roster rows. |**

**[REVERSED by R-15, 13.1] R-2 | Is a cross-holder aggregate built, and does it need a Layer-1 amendment? | (a) audit 1's hunk to §22.4 clause 2, §20 and `04` §B.2; (b) the Query `09` §2 already licenses, over live commitments; (c) none now | RULING: (c), with (b) named as the only lawful form when a consumer exists. J-4's "weighted aggregated held states" is met inside the holder: grievance aggregates over distinct deeds and firms over distinct origins (`_deed_grievance`), and the cohort is the weighted holder of the common people (§5 fact 1). No resolver sums or counts anything read from a ledger. | Derivation: no verb requires co-committed persons (§5 fact 1), so (b) has no reader (CLAUDE.md §0: refine before you build); my `plots.py`: the share of a settlement holding a live plot against a seat that governs it peaks at 3 of 12, 2 of 9 and 2 of 5, and one plotter per seed is aggrieved, so (b) built today would count drawn plots. (a) is rejected because an alternative meets the goal (§8). | Reverses if wrong: this is the ruling with the highest reversal cost. If Jordan means a count across holders, (b) lands as `world_q.standing_against(w, rung) -> (weight committed against the holder, weight under the rung)` in `density`'s shape, read by one world-only `requires` stem on the rows that need it; draft band: at least 3 persons and a share of one third `[ASSUMPTION; medium; Jordan to correct; revert: no band]`, which is above the null run's maximum at three or more persons (3 of 12) and below what the one concentrated settlement would read if its aggrieved committed (5 of 9). (a) stays rejected. |**

**R-3 | The threshold's reading and value | (a) `.total` above 2.0 (audit 1); (b) `.deeds` at a null-run quantile | RULING: (b). `Fixtures aggrieved_threshold=None` (control, shipped); the mover reads **1.0** `[ASSUMPTION; medium; Jordan to correct; revert: None]`. For a holder whose faction `p` shares by seat, the existing `betrayal_band` (2.0, `fixtures.py:2042`) is the threshold instead: the side gate, with its one owner. | Derivation: `.deeds` is 0 at build by construction; at four seasons the q90 of the per-person maximum toward a governor is 0.99 (seed 0) and 1.00 (seed 1); at 1.0, 8 and 9 persons of 86 are past it (that count was on `.total`; on `.deeds`, person-side, it is 6, 6, 6 and 9 over four seeds: 13.7), in 2 and 3 of 38 settlements, 6 of them in one settlement of 9 in both seeds (`griev.py`). At 2.0, 1 and 0. The measure asked the world who governs (`governors_of`); the mechanism asks the person's own ledger (`holders_named`), so in play the count is at most this, and B51.04 re-counts at its open. | Reverses if wrong: one number. I did not measure `legitimacy`, the reader `plot_targets` uses; if it is the better reading the swap is one name. |**

**R-4 | Does grievance fade? | (a) no (shipped); (b) through the owner of fading | RULING: (b). `_deed_grievance`'s reader divides `present_confidence(c.confidence, c.when, tick, decay)` by `confidence_default`, not the stored value; `Fixtures grievance_fades=False` is the control. The same route is applied at `belief_contradicts` (R1 2). | Derivation: per-season movement of the reading, seed 0: rose 16, 18, 8 against fell 0, 1, 2; seed 1: rose 9, 5, 4 against fell 1, 2, 1. `state/ledgers.py:16` names itself the single owner and lists its readers; `_deed_grievance` is not among them and says "The STORED confidence, never" in its own docstring, so this reverses a recorded plan choice (B21d.05, CR-88 (2): "no fade is decided here (CR-83's measurement)"), listed in §9; ED-IN-0322's ruling (distinct origins corroborate) is unchanged. Charter C2. | Reverses if wrong: the switch. |**

**R-10 | What does an act formed on this occasion cite? | (a) nothing (today's `[ROOT]` for a classed referent with no roster row); (b) the Event behind the grievance | RULING: (b), by the roster that already does this. `rosters.yaml: standing_occasion_opened_by` gains `Aggrieved: [<the deed kinds `grievance_against` scores, `world_q.DEED_KINDS`' members that a verb row emits>]`; `loop/resolve.py::_occasion_ids` then names the latest written Event of those kinds about the holder, one id, as it does for a vacancy or a wound (`standing_occasion_cause` ships True, `fixtures.py:1526`). | Derivation: R4 (1); `rosters.yaml:4723-4737`; `resolve.py:375-398`. Charter C3. Limit, stated: the id is the latest such Event in the log about the holder, found resolver-side; it is not checked to be one the actor holds a claim of. | Reverses if wrong: drop the roster member. |**

**In play against Stage 1:** with the two switches on, the 6 to 9 persons wronged past the threshold find the one who wronged them on their table with a strife answer, and what they do cites the wrong. A person or cohort that has been requisitioned or seen its people arrested can refuse the next order where one stands (`compliance.withheld`, a strife opener; the row requires an order; tested in the remedy round, 13.6: it fires where an order stands, with or without the stamp, and the stamp added no opener of its own), so a strand opens **at the settlement where the wrong was done**, not at the realm from a queue of petitions. A wrong that is not repeated fades and the occasion leaves.
**Hash:** EQUAL at control (`aggrieved_threshold=None`, `grievance_fades=False`); each flip is a declared MOVER(behaviour).
**Falsifiers:** (i) sign: among those who form an answer on the class, every one is past the threshold toward its referent (by construction, so the test that can fail is the next); (ii) dose: the share of `conspire` formers who are aggrieved toward their target rises above the null's 1 of 5 and 1 of 8; (iii) fade: F10's; (iv) the holder is never stamped by another's grievance: a planted holder with ten aggrieved subjects has an unchanged question; (v) rename. **Control:** R3's planted world (6 of 8 aggrieved) at the control dials reproduces its 0 strands; the shipped realm reproduces the parent hash.
**Tier:** `sonnet`, `high` for .08; `opus`, `high` for .04 (it deletes a mechanism and reads D-6 and D-8).

### Stage 3 — the strife a person started reaches the others

**REVISED (R-23, 13.6): one `event_reach` row behind `strife_reach`; WITNESS does not carry `compliance.withheld` or `site.damaged` to the settlement today.** **Extends:** `strife_kinds.opens` and the `turmoil` feeders by `riot.made` if Stage 0 did not; **uses:** WITNESS's `reach` channel (`event_reach`, `from_unrest: settlement`), `flows_known`, `flow_stakes` (`stamp_flow_stakes` already True), `stability`.
**In play against Stage 2:** those in the settlement where an order was defied or a riot made hold the move, so `flow_stakes` puts the strand on their table (it has reached nobody until now), and their own grievance toward the same holder is firmed by a new origin. That is the cross-holder aggregation, carried by tellings, and it is why R-2 builds no count.
**Hash:** EQUAL at control. **Falsifier:** F14's (four seasons, both seeds, switches on: at least one person with a non-empty `flow_stakes`; if none, the gap is `flows_known` not reading the kinds Stage 2 emits, and the fix is the roster, not a new reader). **Control:** switches off, `flow_stakes` reaches 0, as R3 and R4 measured. **Tier:** `sonnet`, `medium`.

### Stage 4 — era and strife reach the court and the draw

**R-8 | May the court read strife? | (a) `STRIFE` stays a constant (B51.06 BLOCKED); (b) the court reads the era's standing conditions | RULING: (b). J-3 names the court, and ED-IN-0352 (3) reserves exactly this ("except where Jordan rules that a draw reads a strife level"): J-3 is that ruling, so the block closes at test 1 of CLAUDE.md §0's five. `sigma.py` reads `STRIFE` from the current era's conditions (B38.59) through one map in `arrangements.yaml`: `civil_war` and `foreign_war` to `war`, `dearth` to `famine`, `schism` to `schism`, none to `peace`; where several stand, the row with the highest `unrest` cell `[ASSUMPTION; medium; Jordan to correct; revert: the first standing]`. Behind `Fixtures court_reads_strife=False`. | Derivation: J-3; the rows exist and are read (`_rite_of`, `sigma.py:1763`). | Reverses if wrong: the switch. |**

**R-9 | How do era and strife reach a person's draw? | (a) a new score term; (b) the slot that exists | RULING: (b). The `turmoil` clock's believed bands (`believed_bands`, `Question.bands`, `band_stance`, `band_pursuit_gain`) are the route and the intensity order; nothing is added to `choose`. `era_known` (B38.58) supplies the name for the record and for the surfaces. Channel 6 (believed odds) stays DESIGN-FIRST as B51.51; `odds_weighting` stays `"believed"`. | Derivation: audit 2 ("a seventh route" that already reaches `choose`); the `turmoil` feeders are the strife openers (`rosters.yaml:6082-6099`); R3 (6). An era condition as a second band ladder would be two ladders for one quantity (NERS S). | Reverses if wrong: nothing was built. |**

**In play against Stage 3:** in a realm at war a hearing is a turn shorter and weighs graver; a person who has seen enough seizures and fields believes the realm in `tension` or `crisis`, and his stance leans as the band rows say (their switches are B98's).
**Hash:** EQUAL at control. **Falsifier:** F17's. **Control:** no condition standing reads `peace` and the parent hash. **Tier:** `sonnet`, `high`.

### Stage 5 — things end, and seats change hands

**B51.05 (strand lapse) is kept as written** (J-2; R-14: no change). `strand_lapse` draft stays the plan's sweep; I have no measurement to improve it, because a lapse of two seasons or more cannot be seen in a four-season run that never concludes a strand.

**[REVERSED by R-25, 13.8: the mark has no effect; `occasion_steps` does the work] R-11 | How does a head seat change hands with nobody steering? | (a) leave B38.61's switch off; (b) flip it | RULING: (b), as a B98 dial flipped at this stage: `era_mandatory_vacancy=True`. | Derivation: R2 (4), 0 of 34; without a change of holder an era cannot turn by rule and Stage 1 never shows. B38.61 marks before the sort (the effective place, A1). T-b and A-47 hold: the question is opened, the claim is still a draw. | Reverses if wrong: the dial. |**

**R-12 | Does a wound change what a person is offered? | (a) no; (b) at the lowest body band, yes | RULING: (b). `options.py::opening_set` drops rows whose contest the actor initiates for a person whose body is at or under `band_floors.body.withdrawal_only` (the label `loop/matter.py:788` already reads), behind a switch at control. It lands in the lane that owns `decision/options.py`, not in B51. | Derivation: R1 (1). Charter C1, C4. No batch owns it; it is placed as B51.10 (R-27, 13.10). | Reverses if wrong: the switch. |**

**R-13 | Should a member's deed move his faction's standing? | (a) add a term; (b) no | RULING: (b). A faction is a Proposition and its commit edges (T-h); `standing` is a function of footprint and edges. A deed reaches the faction by moving regard for the doer (and, after B38.07, for the believed holder) and by moving an edge. | Derivation: T-h; `faction_q.py:120`. `opinion_of` was read in the remedy round and supports this ruling (R-21, 13.4). | Reverses if wrong: a term in `standing`. |**

**In play against Stage 4:** a vacant head seat is claimed, an era closes with a name and opens another, and where the new holder's faction answers to another authority the law changes with him (Stage 1 becomes visible). Strands nobody remembers pass out of use.
**Hash:** EQUAL at control; the flips are MOVERs. **Falsifier:** F21's. **Control:** the dial off reproduces 0 of 34. **Tier:** `sonnet`, `high`.

### Stage 6 — dials and the reading (B98, B51.07, B99)

**REVISED: the order and the dial set are R-22's (13.5), read by R-20's instrument (13.3); `era_mandatory_vacancy` is struck (R-25).** First-round text: One flip at a time, each with a four-season reading at seeds 0 and 1 against its parent: `grievance_fades`; `aggrieved_threshold` 1.0 (needs B49's `occasion_steps` above 0); `era_mandatory_vacancy`; `court_reads_strife`; `strand_lapse`. B51.07's dose reading is rewritten to read these five, and its "strife guard with a trigger on" becomes falsifier (ii) of Stage 2.

---
