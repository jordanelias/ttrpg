# S-R04b — premise check, slice S-R04 (R-04, tracks c3 courts + c7 inquiry), reader 2 of 4

## Verdict
**"A wrong becomes a case a judge rules on" holds to link A3 (the wrong is held and a seat-holder is offered the case), breaks at A4 in the seeded realm (FIRES: 0 `case.opened`, `open_case` refused 2 of 2 at seeds 0 and 1) and executes only in a hand-built hearing; "an inquiry ends" holds only as a calendar timeout at four seasons and never as a solved inquiry (0 `concluded:` claims against 63 `conclusion.reached` in 20 seeded inquiry runs). v15's c3 and c7 cards reach the first break of the court chain in part (c3.01 is design-first and names neither the scope refusal nor `decision/options.py`), and reach the inquiry break not at all as written: B44.02's gate reads `{None: 20}` on today's tree and nothing in the plan orders it after c3.01.**

(Sections below were filled in the brief's order: Frame and O first, written before the card, any evidence file, HANDOFF, hole-register row or code was opened.)

## Frame (STEP 0)

PREMISES (verbatim from the prompt; source: Jordan for the requirement, the plan's Outcome for the clauses)
- R-04, Jordan: "strategic and management actions must be possible, ie decisions at differing scales"; the two scales he ruled
  as his own: "social contests/debates" and "investigations/detective/interactive fiction".
- P-A (plan Outcome clause): "a wrong becomes a case a judge rules on".
- P-B (plan Outcome clause): "an inquiry ends".

SCOPE: SLICE (the user named it): entry link = a wrong happens; exit link = a judge's ruling shows in the world (P-A);
entry = an inquiry opens; exit = it ends (P-B); plus the requirement's own claim that actors make DECISIONS at these two scales.
Element head: not yet resolved (names only, by the brief's order; resolved after O).

## Link chains (STEP 1), written from the sentences alone

P-A "a wrong becomes a case a judge rules on"
- A1 STATE+ACT: a wrong happens: some actor does a thing the realm counts as a wrong (theft, assault, breach of oath, trespass).
- A2 STATE: the wrong is a KIND the realm's law/custom names (a wrong against which something can be done), and it is attributable to someone.
- A3 STANDING: someone has standing to raise it: the wronged party, or an officer who takes it up. Not just anyone, not the wrongdoer alone.
- A4 ACT: a complaint or accusation is lodged; this creates a CASE, a thing with parties (complainant, accused), a charge, a time, an author.
  "Becomes" means the wrong turns into the case without an outside hand: the engine does it.
- A5 SCOPE: the case reaches "a judge": one definite person holding judicial standing over these parties/this place. (E1, E3)
- A6 ACT: the judge hears it: both sides are admitted; evidence is weighed. This is the social-contest/debate scale.
- A7 ACT: the judge RULES: one event, one author, one time, a finding (for/against; guilty/not; or a remedy named).
- A8 EFFECT+RESPONSE: the ruling does something (penalty, restitution, acquittal, removal), and the parties may comply, defy or appeal (E4, E5).
- A9 WORLD SHOWS IT: the case closes; the record is visible; the wronged and the accused are changed as the finding says (E10).
Dependencies (provisional): A1 -> A2 -> A3 -> A4 -> A5 -> A6 -> A7 -> A8 -> A9. Independent branches: A3 (who may complain) against A5 (who may judge);
the wrong's discovery (can anybody learn of it) against the judge's jurisdiction.

P-B "an inquiry ends"
- B1 STATE+ACT: an inquiry is OPENED: a question exists (who did it / what happened), an inquirer, a subject. Not a free-floating flag.
- B2 ACT: the inquirer takes steps (look, ask, examine, follow), each at a cost of time or effort.
- B3 STATE: steps yield findings that accumulate toward an answer; some steps yield nothing.
- B4 ACT: a conclusion is reached: the question answered (correctly, wrongly or "not found").
- B5 TERMINAL: the inquiry CLOSES: a closed inquiry takes no more steps and costs the inquirer nothing more. (the premise's own verb)
- B6 EFFECT: the conclusion goes somewhere: a finding is recorded, an accusation may be lodged (this is the join with P-A: A4).
- B7 BOUNDS: an inquiry that has no answer to find still ends (abandoned, timed out, ruled out); an inquiry cannot run forever.
Dependencies: B1 -> B2 -> B3 -> B4 -> B5 -> B6; B7 branches off B2/B3 (the exit with no conclusion). B6 -> A4 is the cross-track join.

R-04 as a premise ("decisions at differing scales")
- D1 at the debate scale: an actor in a contest chooses among real alternatives (argue, concede, appeal to X, call witness), and the choice moves the outcome.
- D2 at the investigation scale: an actor chooses among real alternatives (which lead, whom to question, when to stop), and the choice moves what is learned.
- D3 at the strategic/management scale: the same actor (or the realm's holder) chooses whether to open a case/inquiry, whom to appoint as judge/inquirer, what to spend.
- D4 the scales connect: a choice at one scale changes what is available at the next (inquiry finding -> charge; ruling -> standing/territory/faction state).
- D5 with no GM, each of these is OFFERED by the decision layer to an actor who would take it, not only executable if hand-built.

## O — the ordinary account (written before reading any note or code)

| link | class | what a strategy/RPG player would expect |
|---|---|---|
| A1 | E2, E12 | A wrong is an event in the log with an author, a victim, a place and a time. If the world never produces a wrong with no one watching, the premise has no entry (E12 dead). Across a seeded season some wrongs occur. |
| A2 | E9, E11 | Wrongs come in kinds (theft vs assault vs treason) and the kind matters to who judges and what is owed. Two kinds with no difference are decoration. [GENRE: the severity ordering means heavier kinds draw heavier penalties.] |
| A3 | E1, E3 | The wronged party, or an officer of the realm, may raise it. A stranger with no stake, the wrongdoer's own ally against the victim, and a dead party are refused, and the refusal shows. |
| A4 | E2, E10 | Lodging produces ONE record: a case with named parties and a charge, linked by `causes[]` to the wrong. The wrong "becomes" the case with no player prompt (R-half with no player in it). A wrong never lodged is possible (concealment, fear), and that is a choice, not a gap. |
| A5 | E1, E3, E9 | There is a definite judge: an office-holder with jurisdiction over place or parties. Where no judge holds the seat (vacant), the case waits visibly or goes up a rung; it does not vanish. A judge who is party to the case is refused or recused. [GENRE] |
| A6 | E5, E3 | Both sides can speak before the ruling; evidence available (from an inquiry) changes the weight. The accused can plead, defy, flee. A hearing that ignores what the parties did is a script. |
| A7 | E2, E4, E10 | One ruling event, author = the judge, time = a season; the finding names which way it went. Better evidence should make a finding for the complainant more likely (proportion). No case, no ruling (zero). Same facts + same seed = same ruling (E12). |
| A8 | E4, E5, E8 | A guilty finding costs the accused something (fine, loss of standing, exile, a held asset moves to the victim: conservation E8). An acquittal costs the accuser (or at least the accused is cleared). Defying the ruling has a consequence visible to the judge. |
| A9 | E6, E7, E10 | The case is closed and cannot be ruled twice; the world shows the changed standing, and the log says why. A new ruling after the judge dies or leaves office: the old one stands (E7). |
| B1 | E1, E2 | Opening an inquiry is an act by a person with the standing to ask (a magistrate, an interested party, a detective); one event with an author; it names a SUBJECT. |
| B2 | E2, E8 | Each step takes time or effort; the investigator is busy while investigating; steps differ in what they can find (E11: looking at a place is not questioning a person). |
| B3 | E4, E9 | Better steps (skill, more steps) find more; zero steps find nothing; leads can be false. Findings are RECORDED to someone, who can later act on them. |
| B4 | E4, E10 | A conclusion names an answer; it can be right or wrong (a wrong conclusion is possible; a certainty that never errs is a script). |
| B5 | E6, E7, E9, E12 | When it ends it STAYS ended; a closed inquiry takes no further steps; the investigator is freed to do something else; the log says "closed", and why (solved, dropped, timed out). An inquiry with no exit is E12 (a state with no exit); one that ends instantly with nothing found is decoration. |
| B6 | E10, E11 | The conclusion is usable: a charge can be lodged on it (joins A4); a rival could challenge it; the finding differs by what was found. |
| B7 | E9, E6 | Bound on length: an inquiry that cannot be solved ends by timeout or abandonment, and is counted differently from a solved one. |
| D1 | E5, E11 | At a debate/contest the actor has more than one live option and the options differ in cost, odds and consequence; a dominant option is a defect. |
| D2 | E11 | At investigation the actor chooses leads; different choices learn different things. |
| D3 | E1, E4 | Opening, appointing and funding are choices a ruler/lord makes; refusing to open one is allowed and visible. |
| D4 | E10 | Output at one scale is input at the next, by the engine, with `causes[]` connecting them. |
| D5 | E12 | Nothing is hand-built: in a seeded season with no hand in it, at least one actor is offered each option at both scales, and some take it (FORMS then FIRES). An option executable only when hand-built is half-true. |

Predicted failure modes a player would not forgive (E12): a case that opens and never closes; a ruling with no effect; an inquiry that
never concludes; a judge nobody is ever offered; a wrong that cannot be raised by anyone; a finding that does not depend on the evidence.

(End of O. Everything below was written after reading the card, evidence and code.)

## N — the notes, in short (read after O)
- Card: `workplans/valoria_workplan_v15.md:359-441` (S-R04), c3 rows `:405-416`, c7 rows `:436-441`, falsifiers `:382, :386`.
- `evidence/2026-12-14-state-of-the-union/premise_socialcontest.md`: the premise holds at EXECUTES, then INERT at FORMS: `speak` and `determine` formed by 0 of 86; a hand-given matter is ruled on and binds only by an `oblige` edge; findings 1 (H-944, no holder).
- `.../premise_fieldwork.md`: inquiry links 1-5 follow; Overwhelming == Success; "a bad look finds nothing, never something false" is ruled (D-45).
- `decisions.md` D3: H-944's second row ("determine never forms") is "a supply problem. Nothing dockets a matter for a judge, and `open_case` is refused as `case.unauthorized`", owner B28, DESIGN-FIRST. v15 moves it to S-R04.c3.01.
- `registers/handoffs/HANDOFF_FI.md` (the H-497 row): the inquiry's four endings are unreachable at two seasons; four candidate repairs, none chosen.
- `engine/season/hole_register.yaml:7290` (H-497), `:9404` (H-944, determine), `:9326` (H-944, the deed done to the judge; the id is used twice, `premise_socialcontest.md` finding 5).
- `engine/season/requirements.yaml:538-563` (R-04.c3, `holds: yes`, "same hash twice"), `:644-662` (R-04.c7, `unread`, recorded as "3 failed, 17 passed", tree `0160d6ff1`).
- Plan's own source (`FORK:81e389745:workplans/valoria_master_workplan_v13_part4.md` line 12 and B44.02): the c7 `argv` went green because commit `70b3b61` deleted the three observers of an ending; B44.02 was to add one green observer.
- N says: courts reach a ruling in a hand-built hearing; the realm never docket a matter; inquiries run, end by none of their predicates at two seasons. Known limits confirmed, not discoveries.

## Link table, Layer A (season scale; one realm seed unless noted; depth in the verdict column)
`bears on` uses CLAUDE.md 0.06's own words. [R] = run by me; [read] = read from code or the shared baseline.

### P-A "a wrong becomes a case a judge rules on"
| # | link | O predicted | C observed | verdict · cause | file:line / command | bears on |
|---|---|---|---|---|---|---|
| A1 | a wrong happens | wrongs occur with nobody watching | [R] `build_realm(0)`: 0 persons hold a dispute at build; after 2 seasons 44 persons hold one, 302 (holder, accused) pairs (`world_q.accusables_held`) | FOLLOWS at FIRES (1 seed) | `/tmp/.../scratch/r04b/realm_s0.py 0 2` | none (holds) |
| A2 | a wrong is of a kind the realm names | kinds differ in what follows | a "wrong" is a deed the holder's own ledger scores against the doer (`person_q.holds_dispute` `:213`); no kind of wrong (theft, assault) selects a different case or judge: one `Accusable` class | FOLLOWS (as defined); [GENRE] kinds do not differ | `queries/person_q.py:213`, `world_q.py:6410` | R (variety in resolution): one class for every wrong |
| A3 | someone with standing may raise it | holder or officer; strangers refused visibly | [R] 8 persons hold a `remit:determine` seat; `open_case` formed 8, offered 8 (baseline s0, s1); no-seat holder: `case.unauthorized` | FOLLOWS at FORMS | baseline `open_case R elig 8/0 formed 8` | none |
| A4 | lodging makes ONE case record, caused by the wrong | `case.opened` with `causes[]` to the deed | [R] attempted 2, executed 0, refused 2 as `case.unauthorized`, observed `scope:off_skald_chief=False` and `scope:off_senior_jarl_west=False`, both naming the accused `p_npc_052`; baseline seed 1 reads the same (att 2, ref 2); `case.opened` 0; docket 1 item with `matter` None (a slot from 2 `convene`) | **INERT at FORMS-to-FIRES: formed, then refused by the fold, every time** · BEHAVIOUR (formation does not ask the fold's `scope` read). TWO CAUSES: (a) the two openers who tried (`p_npc_073`, `p_npc_074`) hold 0 of 4 and 0 of 6 accusables inside any of their seats' scope [R proxy, below]; (b) the other six openers hold 30 in-scope pairs of the 56 and attempted 0 (the chooser never takes `open_case`) | `verb_table.yaml:1619-1641` (`basis: scope, conjunct: authority`); `world_q.py:7805` (`scope_reaches`); baseline lines 135, 314 | N (a wrong never becomes a case without a hand), R (narrative without player involvement) |
| A4' | the same, hand-built | case opened | [R] `headless --world hearing --seed 0 --auto`: `case.opened` 10 of 10 seeds, the fixture's own `open_case` act (`governance_spine.py:810`) | EXECUTES (fixture, not canon) | `scratch/r04b/hearing.py` | — |
| A5 | the case reaches one definite judge with standing | a judge in seat; a vacant seat shows | `determine` eligible 8, formed 0, offered 0 (seeds 0, 1); `matter` never docketed so no judge is asked | UNREACHED behind A4 for the main route; also no docket supply on any route (H-944) | baseline `determine R elig 8/0 formed 0`; `hole_register.yaml:9404` | N, R |
| A5b | other route: a petition carried to a room | a petition becomes a docketed matter | `petition` formed 11/14, attempted 1, executed 1 (`petition.filed` 1); `carry` formed 1, attempted 0; `petition.carried` 0 | INERT at FORMS-to-FIRES (a carrier is offered, nobody takes it) | baseline `carry R ... formed 1 att 0` | R |
| A6 | the judge hears both sides and evidence | parties speak | realm: `speak` formed 0 (both seeds). Fixture: the sitting runs, 10 of 10 seeds end (8 `dismissed`, 2 `carried`); evidence weight orders the odds (read from `premise_socialcontest.md` rows 6, M4; not re-run) | UNREACHED at FIRES; EXECUTES at the fixture | `scratch/r04b/hearing.py` | S (pauses/transitions between scales) |
| A7 | one ruling event by the judge | `matter.determined` | fixture: `matter.determined` 2 of 10, `matter.dismissed` 8 of 10 | EXECUTES (fixture); UNREACHED in realm | same | — |
| A8 | the ruling has an effect; parties may comply, defy, appeal | penalty in the finding's direction | fixture: a live imposed `oblige` edge on `lp_accused`, degree `Success`, at seed 2; nothing else reads it (read, `premise_socialcontest.md` row 11); defiance/appeal path: none (`reverse` row absent) | EXECUTES thin · COMPOSITION; [GENRE]: the premise's words stop at "rules on" | `effects_information.py:611` | R (impact on the world) |
| A9 | the world shows it, closed | case closes, record, `causes[]` to the wrong | `matter.*` Events exist in the fixture; their `causes` name the act only (B27.34 would add the occasioning Events) | EXECUTES thin | `v12_part31_cont.md` B27.34 | E10 legibility |

### P-B "an inquiry ends"
| # | link | O predicted | C observed | verdict · cause | file:line / command | bears on |
|---|---|---|---|---|---|---|
| B1 | an inquiry is opened | a person with a question and a subject | in the realm an inquiry is a held goal (no inquiry record); the verbs `examine`, `interview`, `reconstruct`, `surveil` are formed for 33-86 persons | FOLLOWS at FORMS (no object to "open"; [GENRE]) | baseline lines 117-153 | S (no scale boundary: the inquiry has no start event) |
| B2 | steps take time and differ | different steps find different things | [R/baseline] seed 0/1 attempted-executed: `reconstruct` 26-25 / 30-29; `examine` 4-4 / 2-2; `interview` 6-2 / 5-2; `surveil` 8-1 / 7-0; `research` 0-0 / 2-2 | FOLLOWS at FIRES except `surveil` (BEHAVIOUR: formed, then refused for presence, 7 of 8) | baseline | R |
| B3 | findings accumulate | some steps find nothing | seed 0: `finding.made` 1, `finding.none` 20; inquiry world 20 seeds: 29 made, 165 none | FOLLOWS | `scratch/r04b/inq_ends.py 2 0 20` | R |
| B4 | a conclusion is reached | answer named | `conclusion.reached`: 9 (realm s0), 63 (inquiry world, 20 seeds, 2 seasons) | FOLLOWS as an Event | same | — |
| B4' | the conclusion is held by the inquirer | his ledger says so | **0 `concluded:` claims** in the realm (all persons) and 0 in 20 inquiry runs, against 63 `conclusion.reached`: the Event says "reached", no state says so. The planted deed is `record.forged`, not a kind `person_q._concluded` can conclude (`:728-745`) | **INERT · BEHAVIOUR (a label that claims what the state does not hold, E10)** | `scenarios.py:427` `concluded`; `person_q.py:728`; H-497 | N, E10 |
| B5 | it CLOSES and stays closed | terminal state; the inquirer freed | no terminal state exists for an inquiry; the investigator ran `reconstruct` 166 times over 20 seeds (8 a run) with `conclusion.reached` already printed | ASSERTED (nothing owns "closed") | `scenarios.py:435 inquiry_ending` is a reader of the world, not a state | N, S |
| B5a | ends by a bench's ruling (`determined`) | a judge rules on the accused | 0 of 20 at 2 seasons; adding `determine` to the verb set: still `{None: 20}`, `determine` acts 0 (control: adding `interview` shows 39 `interview` acts, so the set edit takes effect); `open_case` acts 0, `petition` 0 | UNREACHED behind the docket (H-944); `determine` forms only on a docketed matter (B27.31) | `scratch/r04b/inq_join.py 2 20 determine`, `... determine interview` | N |
| B5b | ends by the inquirer resting (`rests`) | a `concluded:` claim | 0 (see B4') | INERT, see B4' | H-497 arm 2 | N |
| B5c | ends by the forger leaving reach (`fled`) | | 0; every place is in reach (H-497) | INERT (world design) | H-497 | R |
| B5d | ends by timeout (`cold`) | a long inquiry stops | [R] 4 seasons seeds 0-5: `('cold','drawn')` 6 of 6; 2 seasons: none, by design (`COLD_SEASONS = 4`, `scenarios.py:411`) | EXECUTES at 4 seasons (a calendar, not a result) | `inq_ends.py 4 0 6` | S (pauses correctly) |
| B6 | the conclusion is usable: a charge | feeds a case | 0 `open_case`, 0 `petition` in 20 inquiry runs though both verbs are in `CUT_A_VERBS` (`scenarios.py:413`); the hand test `test_a_held_conclusion_forms_an_accusation` passes (17 passed, [R]) | EXECUTES hand-built; UNREACHED seeded; cross-track join to A4 | `pytest` ran 17 passed | S (scale join), N |
| B7 | a hopeless inquiry still ends | timeout / abandon | same as B5d | EXECUTES at 4 seasons only | — | S |

### R-04 as a premise (decisions at differing scales), forming
| scale | what a seated person is offered, seed 0 and 1 (baseline) | verdict |
|---|---|---|
| debate (`argue`, `tell`) | argue fires (seed 0: 86 `argument.*`, mine); the formal sitting: `speak` formed 0, `determine` formed 0 | FORMS and FIRES for informal debate; formal contest INERT at FORMS |
| investigation (`reconstruct`, `examine`, `interview`, `research`, `surveil`) | formed for 5-86 persons, executed on 4 of 5 verbs | FORMS and FIRES; ending missing |
| strategic/management (`open_case`, `petition`, `convene`, `determine`) | `convene` executed 2; `open_case` formed 8 refused 2; `petition` executed 1; `determine` 0 | partial: the act is offered and refused by the world it was not told about |

## Reach table (B1): which plan position owns each first break
| first break | owner position | reaches? |
|---|---|---|
| A4: `open_case` formed, refused on `scope` (2 of 2, seeds 0, 1) | **S-R04.c3.01** (design-first; "a seeded season dockets a matter for a judge who may decide it") is the nearest; owner files named `loop/matter.py`, `queries/world_q.py`. The refusal is the fold's `scope` read (`world_q.py:7805`) against a formation that does not ask it (`decision/options.py`, which c3.01 does not name; `S-R04.c3.03, .04` and `B28.36` do) | (a) partly: the design item can choose it; the card never says the scope refusal is its subject. (b) **B28.36** (`open_case` against the effort acts, `decision/choose.py`) is the nearest owner, but its DEPENDS is B28.31, a reading that waits on c3.01, and it is `after S-R08` |
| A5/A6/A7: nobody is offered `determine` or `speak` | S-R04.c3.01 (gate: `determine` formed above 0 at one seed or more); B32.24 (`determine` forms only on a party before the bench) | reaches (design-first, so not yet shaped) |
| A5b: carrier never taken | B28.04 (petition carried to a room by a draw), B28.02 (`give`) | reaches on paper |
| A8/A9 (aftermath) | B27.26 (a test that reads the oblige consequences; no behaviour change), B27.13 (appeal), B27.34, B36.07 | thin by design; [GENRE] for the premise's words |
| B4'/B5 (no `concluded:` claim; no closed state) | **NO POSITION OWNS IT**. H-497 arms 2-3 (a concludable deed; `_concluded` naming a forging's doer; the forger outside reach) are named by no v15 row (`grep H-497 workplans/valoria_workplan_v15.md`: 0 hits) | does not reach |
| B5a (`determined` ending) | B44.02 `determine` joins `CUT_A_VERBS`, but its measured effect (4 of 20 `determined`, written at v13) reads 0 of 20 on this tree, and no plan edge orders it after S-R04.c3.01 | does not reach as written |
| B5d (`cold`) | none needed at four seasons; the plan's close horizon is four (§1.2 pt 4) | holds, but no named reader of it |
| B6 (conclusion to charge, cross-track) | none names the join; c7 and c3 are each "merge: any" | NO POSITION OWNS IT |
| R-04 D5 "formed but refused": `surveil` 7 of 8 | S-R04.c7.04 | reaches |

Idle for this premise (their subject is on no broken link of P-A or P-B; they may serve R-04.a, R-05 or R-07): S-R04.c3.02 (warrant row, arrest custody; serves detention, not a ruling), S-R04.c3.03 (self-case: **already true**, see B4), S-R04.c3.04 (confession), S-R04.c3.05 (orphans, owner `[ENTRY]`), B45.04, B50.01-.03 (licence route for rung petitions), B51.20, B51.21, B37.11, B37.12, B32.01-.05 and B28.09, B28.05 (documents, covenant, forgiveness), B32.25, B32.26 (`pardon`), B98.02, B98.58, B98.93 (dials), S-R04.c7.01 (Overwhelming band: proportion, not ending), c7.02 (orphans), c7.03 (`interrogate` dated test), B26.01, .06, .10-.12, .14 (verbs built out), B44.06, B44.R1, B98.06. None is wrong to carry; they are not what makes a wrong a case or an inquiry end.

## Falsifier check (B2)
| falsifier on the card | (i) exists and prints what the plan says | (ii) can it see the failure; is the control real | (iii) "today" number |
|---|---|---|---|
| c3 `petition.carried`, `case.opened`, `matter.determined` above 0 in 2 of 3 (control: parent) | `aperture 2 --seeds 0 1 2` prints per-verb and Event-kind counts (baseline lines 346, 387): yes | sees the three counts; **cannot tell a case opened on a wrong from any other case** (no read of `causes[]` to a deed). Control is the parent tree: a real control | `open_case` refused 2 of 2: **confirmed, seeds 0 and 1** (seed 2 not yet in the baseline); `determine` formed 0: confirmed s0, s1 |
| c3 "one chain crosses person, office and verdict" (control: parent) | **no instrument named.** `harness/chronicle.py --chains` exists (`--min-depth`); `case_thread` is B36.07, unbuilt (`grep case_thread engine/season/harness/chronicle.py`: 0) | not stated what "crosses" counts | not reproducible: nothing to run |
| c3 `open_case`, `determine` via a seat | R-04.a's `BUILT OUT` block `via` column: exists (baseline line 226ff) | real | `via` 0 for both at s0: confirmed |
| c3 R-04.c3 `argv` "holds today" | [R] `headless --world hearing --seed 0 --auto` printed hash `99ec61f5e5ee98ef6ab9dde142eb7e45` twice | **cannot observe this premise**: it is a determinism read over a fixture whose `open_case` is a planted opening act (`governance_spine.py:810`); it passes with 0 realm cases | confirmed green; the recorded hash in `requirements.yaml` (`62086fa8...`) is for an older tree, a different value: not a failure, stale record |
| c7 "R-04.c7's two test files (HAND)" | [R] `pytest test_shortest_case.py test_playable_inquiry.py`: **17 passed** today, before any c7 work | **cannot observe the failure it excludes**: the three tests that read an ending were deleted by `70b3b61`; 0 of 20 runs end, 17 pass. CLAUDE.md 0.1 pt 2. B44.02's one new test (in the FORK text, not on the card) is the only observer | recorded "3 failed, 17 passed" is stale: now 17 passed |
| c7 `research` and `destroy_record` executed above 0 (control: parent, 0) | yes (baseline) | control is not 0 at every seed: `research` att 2 executed 2 at **seed 1**; att 0 at seed 0. The "2 of 3 above the parent" test is then partly met by the parent | s0 0, s1 2 (baseline; seed 2 not yet in the file) |
| c7 "Overwhelming's writes differ from Success's (control: parent, identical)" | `rosters.yaml:4810-4811` Overwhelming and Success lists identical [read] | real control; but S-R04.c7.01 allows "or is removed", and a removed band cannot show a difference | confirmed identical |
| c7 `surveil` executed share above the parent's 1 of 8 by the noise band | baseline s0: att 8, ex 1, ref 7 | real | confirmed s0 (1 of 8); s1 is 0 of 7 |
| (missing) "an inquiry ends" in the realm | none: the plan states no realm line for the premise | — | 0 `concluded:`, 0 ending predicates in the realm; the inquiry scenario ends only by `cold` at four seasons |

## Batch table (B3). One row per card row; "read only" unless stated
| handle (group) | plain premise | owner exists at call site? | gate/depends resolves? | moves the realm line? | verdict |
|---|---|---|---|---|---|
| S-R04.c3.01 | a seeded season dockets a matter for a judge | `loop/matter.py`, `world_q.py` exist; the refusal site `options.py`, `predicates`/`world_q.py:7805` not named | gate `aperture 2 s`: runs (baseline) | yes, `determine` formed (A5-A7) | holds as an intent; departs on owner files; cannot-tell until designed |
| S-R04.c3.02 | warrant row on the accused; arrest gives custody | `verb_table.yaml` exists; `arrest` formed 0 (elig 13/0) | `[ENTRY]` none; D3 ruling | no: custody is not a ruling | idle for this premise |
| S-R04.c3.03/.04 | no self-case; confession weights | `decision/options.py:547-549`, `loop/resolve.py:544` **already refuse self-counterparty**; `world_q.py:6421` excludes `p` from accusables | n/a | no | **departs: first clause is already true** (read; not run); confession half idle |
| S-R04.c3.05 | five SC orphans homed | owner `[ENTRY]` (undefined) | `[ENTRY]` | no | unreachable until entered |
| B27.13, .17, .18, .26, .28, .29, .32, .33, .34; B33.51 | appeal, construal, docket crossing, sentence consequences, bounded writes, impeachment cost, warrant occasion, witness's cite, record cites crime, strife | `_eff_open_case`, `_eff_determine`, `person_q`, `matter.py` exist | all "read `determine`", i.e. wait on c3.01; B27.17 depends on a live `construe` (B32.05); B27.32's STOPS IF is B48 (closed in v14) | .33/.34 touch the record of a case (A9); the rest are aftermath | waits on c3.01; B27.26 is a test, no behaviour; **no edge in the card orders them after c3.01 except prose** |
| B28.02, .04, .05, .09, .31, .33-.36 | document reaches addressee; petition carried by a draw; forgiveness; covenant; reading; citation; persuasion; `open_case` vs effort acts | `_eff_carry`, `petition_venue`, `_eff_give` exist; `test_vm_s1_*` files are created by the items | `B28.31` is a READING "determine executed above 0", true only after c3.01; `B28.34` DESIGN-FIRST gate = `validate_ed_citations` | B28.04 reaches A5b; B28.36 is about `open_case` formation (A4 neighbourhood) | B28.04: holds; B28.31: waits on c3.01; **B28.36: on the A4 chain (cause b)**, serial after B28.31; B28.05/.09: idle |
| B45.04 | J-10, answer by the ladder | ledger only | ok | no | idle |
| B50.01-.03 | licence mint route (design, build, reading) | design is "no code"; B50.02 edits `_eff_open_case`'s decline "only if" | B50.01 depends on B12c.34: landed (`fed52a4`) | no | idle for this premise |
| B51.20, .21, B37.11, .12 | computed `open_case` naming a person (design); `arrest.made` reach; guards; detention basis | B51.20 may end `STOPPED`, build unscheduled | B51.20 waits on B50.02 | B51.20 is the nearest named row to A4 but is design-first with no build | B51.20 departs: it names the A4 neighbourhood, schedules no build |
| B32.01-.05, .24-.26 | instruments registry; forms; `determine` only on a party before the bench; `pardon` | `instruments.yaml`, `data/instruments.py` new; B32.24's gate reads `aperture 2 0 / 2 1` | B32.24 gate refers to a `test_vb_b_sittings.py` that item creates | B32.24 touches A5 (who is offered `determine`) | B32.24 holds; the rest idle |
| B36.07 | the case thread (chronicle) | `harness/chronicle.py` exists; `case_thread` absent | after R01.readers | reads A9, moves no count | holds, passive |
| B98.02, .58, .93 | dials: `stakes_ob`, six obstacle steps, `sworn_bond` | `data/fixtures.py` | each "if the realm shows it" | no (odds of a ruling, not its existence) | idle |
| B26.01, .06, .10-.15, .18 | questioning cost; withheld rows; `destroy_record`, `seize`, `research`, `reconstruct`, `examine`, `surveil`; a lead is an occasion | `test_questioning.py`, `test_vm_mat_*` are created by the items; none of the B26 commits exist (`git log --grep 'Item: B26'`: 0) | B26.18 STOPS IF B48 (closed) | B26.12-.15 raise attempted counts (B2) | holds for R-04 D2 (more investigation choices); does not move "ends" |
| B44.02, B44.06, B44.R1, B98.06 | `determine` in Cut A; unopposed obstacle; window reading; witness connects | `CUT_A_VERBS` exists (`scenarios.py:413`) | **B44.02's gate is unsatisfiable today** (below) | B44.02 is the only c7 row aimed at "ends" | B44.02 **inert as written**; others idle |
| S-R04.c7.01 | Overwhelming band gets a product or is removed | band table is `rosters.yaml:4810-4812`, read at `loop/witness.py:1083, :1115`; the card's owner `loop/resolve.py` holds no such table | none | no, for "ends" | departs on owner file |
| S-R04.c7.02 | five FI orphans homed, one DESIGN-FIRST | `[ENTRY]`/proposal | none | no | unreachable until entered |
| S-R04.c7.03 | `interrogate` dated test | reading; `interrogate` formed 0 (elig 8/0) | needs custody, i.e. c3.02 (`arrest`) | no | cannot-tell (the test is read at S-R04's close) |
| S-R04.c7.04 | why `surveil` is refused for presence, one edit | `queries/world_q.py`; refusal read `present_at=False` 6 of 7 (baseline) | none | yes (the c7 `surveil` line) | holds |

## Plan-internal defects (B4)
1. **B44.02's gate fails on today's tree, and no plan edge orders it after c3.01.** The FORK text (`v13_part4.md:12`, B44.02) claims `+ determine` gives `{None: 16, 'determined': 4}` on 20 seeds. [R] on this tree: `scenarios.SCENARIOS['inquiry']` with `determine` added reads `endings {None: 20}`, `determine` acts 0, `open_case` 0, `petition` 0 (control: adding `interview` too gives 39 `interview` acts, so the replaced verb set is honoured). Cause read: B27.31 made `determine` form only on a docketed matter (`hole_register.yaml:9404`), landed after v13 (`5bc9401`). B44.02's own TESTS line ("red first on the shipped set, green with the member added") would stay red. Card rows: c7 `B44.02` (`valoria_workplan_v15.md:437`), c3 `S-R04.c3.01` (`:405`); both "merge: any" (track table rows `:372`, `:377`).
2. **The c7 falsifier names the two test files and omits B44.02's observer.** Card `:386`; those files read 17 passed today ([R] `pytest ... -p no:cacheprovider`), so the falsifier is satisfied before any c7 work and cannot observe the failure it excludes.
3. **S-R04.c3.03's first clause is already true.** `decision/options.py:547-549` declines a self-counterparty person-side (`row.self_counterparty_refused`), `loop/resolve.py:544` refuses it in the fold, `verb_table.yaml:1631` says so, and `world_q.py:6421` excludes the asker from `accusables_held`. Read, not run. (H-945's "14 of 27 hearing-world cases are self-cases" predates this.)
4. **S-R04.c7.01's owner file is wrong.** The Overwhelming band is `rosters.yaml:4810-4812` (`finding_terms`), read by `loop/witness.py:1083, :1115`; `loop/resolve.py` only mentions it (`:741`, `:1828`).
5. **No v15 row names H-497.** `grep -n 'H-497' workplans/valoria_workplan_v15.md`: no hit; its arms 2-4 have no owner. The register row still says "`kind: RULING`", so §0's five-step ladder owes it an answer.
6. **A `research` control that is not 0.** Card `:386` says "control: parent sha, 0"; the shared baseline reads `research` attempted 2, executed 2 at seed 1.
7. **A falsifier with no instrument.** "one chain crosses person, office and verdict" (`:382`): `case_thread` does not exist (`grep case_thread engine/season/harness/chronicle.py`: no hit); it is B36.07's own work.
8. **Handles.** Every c3 and c7 handle I looked up exists in `FORK:81e389745` (B26.01 to .18, B27.13 to .34, B28.02 to .36, B32.01 to .26, B33.51, B36.07, B37.11, .12, B44.02, .06, .R1, B45.04, B50.01 to .03, B51.20, .21, B98.02, .06, .58, .93): 0 absent. B27.17 is HELD in its own text (waits on `construe` being live). Rows with owner `[ENTRY]`: S-R04.c3.05, S-R04.c7.02 (undefined at placement). Handle counts add up (c3: 5 + 10 + 9 + 1 + 3 + 4 + 8 + 1 + 3 = 44 positions in 12 rows; c7: 9 + 4 + 4 = 17).
9. **H-944 is a duplicated id** (`hole_register.yaml:9326` and `:9404`, two different holes): the plan cites it as "H-944's second row" (`:405`), which reads the second block; a reader looking up the id gets two. Same as `premise_socialcontest.md` finding 5.

## Play-back (control P)
The seeded realm's people wrong each other: after two seasons forty-four of the eighty-six hold a grievance against someone. Eight of them sit in a seat that lets them put a case before a judge, and the game offers each of them that option. Two of them try, both against the same man, and the world answers "you do not sit over him"; the other six hold grievances against men who are in their reach and never try. No case is opened, no judge is asked, no ruling is made. A hearing built by hand, with the case already opened, does reach a ruling in every one of ten seeds, though eight of ten are dismissed. An investigator in the inquiry world looks, asks and reasons, and the log says "conclusion reached" sixty-three times; but he never writes it down as something he knows, never stops, and the only thing that ends the story is the calendar reaching season four.

## Tags
- [ASSUMPTION: a "wrong", for the realm, is what `holds_dispute` counts (a deed the holder's own ledger scores against the doer); the premise words say only "a wrong".]
- [ASSUMPTION: "the plan's close horizon is four seasons" is §1.2 pt 4's `<k>` at a close; I read it from `valoria_workplan_v15.md:25` (realm-line row of §1.1) and the S-R04 card's close note, not from every use.]
- [GAP: the baseline's 4-season file and seed 2 of the 2-season file were empty or unfinished when I read; seed 2 figures for `research`, `open_case` are not confirmed.]
- [GAP: A6 and A7 under evidence weighting, A8 oblige binding and S-R04.c3.03's self-case clause are read, not re-run by me.]
- [CONFIDENCE: high] on A4 (two seeds, same refusal, cause read in `verb_table.yaml:1634-1639` and `world_q.py:7805`), on the 17-passed reading, on `{None: 20}` with `determine` added. [CONFIDENCE: medium] on cause (b) (the six who never try): the proxy has no positive control, and why the chooser passes over `open_case` was not read.
- [NULL] I found nothing wrong with c3 handles' existence, the c7 `surveil` figure (1 of 8), the `open_case` control arm (2 of 2 at seeds 0 and 1), or the Overwhelming == Success claim.

## Ran / not ran
Ran by me: `headless --world hearing --seed 0 --auto` (twice, hash equal); `scratch/r04b/hearing.py` (hearing, seeds 0-9, 2 seasons); `scratch/r04b/inq_ends.py` (inquiry, 2 seasons seeds 0-19, 4 seasons seeds 0-5); `scratch/r04b/inq_join.py` (2 seasons, 20 seeds, plain, `+determine`, `+determine +interview`); `pytest test_shortest_case.py test_playable_inquiry.py` (17 passed); `scratch/r04b/realm_s0.py` (`build_realm(0)`, 2 seasons, seed 0, output `baseline_S-R04b_realm_s0.txt`); `scratch/r04b/realm_scope.py` (`build_realm(0)`, 2 seasons; for each of the 8 persons holding a `determine` seat, how many of his `accusables_held` fall inside `world_q.scope_reaches` of one of his seats: `('p_npc_004',10 of 10)`, `('p_npc_020',5 of 5)`, `('p_npc_021',4 of 4)`, `('p_npc_038',10 of 10)`, `('p_npc_050',1 of 10)`, `('p_npc_052',0 of 7)`, `('p_npc_073',0 of 4)`, `('p_npc_074',0 of 6)`; total 30 of 56; output `baseline_S-R04b_realm_scope_s0.txt`). That proxy re-implements the fold's `scope` read by calling its own function and is not the fold: the two refusals it predicts (073, 074) are the two observed; the 30 in-scope pairs were not driven through the fold (no positive control). Read from the shared baseline, not re-run: seeds 0 and 1 of `aperture 2`. Not run: any 4-season realm line, seed 2, the whole suite, any control for the oblige binding, the cohort rally arm of `argue`, `--play` mode.
