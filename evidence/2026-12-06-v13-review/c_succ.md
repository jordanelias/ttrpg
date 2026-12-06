# C-SUCC — flagship chain premise check: SUCCESSION

Agent C-SUCC. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_succ/.
Method: premise-check SKILL (STEP 0 → 7). O written below BEFORE opening notes or code for this chain
(caveat: the caller's prompt already named several code facts — age_step/illness_rate 0, vacancies view, succeed's -0.6 cell —
so O is not perfectly blind; it is written from the words, and those facts are treated as claims to run, not as O).
Status: COMPLETE (one round; no repo edits).

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"When a ruler or office-holder dies, resigns or is deposed, the seat falls vacant;
the rightful heir or a rival claims it; the realm's people take sides by loyalty and legitimacy; the matter is settled by
inheritance, appointment, election, or force; and the new holder inherits both the power and the enemies of the old one."*
Scope: SLICE named by the caller — entry link = the holder leaving the seat (death / resignation / deposal); exit link = the new
holder carrying the old holder's power and enmities, and the record of it. Season-loop scale (engine/season). No module owns succession.

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| L1 | OCCASION: holders leave seats — they die (age, illness, violence), resign, or are deposed/recalled | — |
| L2 | VACANCY: the seat becomes empty, as a state the world holds, and the realm knows it (the heir, rivals, the people) | L1 |
| L3 | CLAIM: a person with a claim (the heir) or a rival forms "claim the seat" and acts on it | L2 |
| L4 | LEGITIMACY: the rightful heir's claim is stronger / more lawful than a usurper's; legitimacy is a quantity that differs between them | L3 |
| L5 | SIDES: the realm's people (vassals, office-holders, kin) take sides — back the heir or the rival — by loyalty (regard) and legitimacy | L3 L4 |
| L6a | SETTLE BY INHERITANCE: the lawful heir takes the seat by right when unopposed (or wins the contest) | L3 L4 |
| L6b | SETTLE BY APPOINTMENT: a superior with the power to confer an office names the holder | L2 |
| L6c | SETTLE BY ELECTION: a body convenes and its members determine the holder by vote | L2 L5 |
| L6d | SETTLE BY FORCE: a claimant with arms seizes the seat or fights for it; the winner holds | L3 L5 |
| L7 | THE NEW HOLDER: one person now holds the seat (tenure begins; rank/standing moves; the realm stabilises or not) | L6* |
| L8 | INHERITED POWER: the new holder can do what the seat lets a holder do (its remit, its stores, its vassals' oaths) | L7 |
| L9 | INHERITED ENEMIES: the old holder's enemies (grudges, rival claims, wars, debts, writs) now point at the new holder; the losing claimant becomes an enemy | L7 |
| L10 | RECORD: the Event log tells the story — X died; seat vacant; Y claimed; Z backed Y; Y took the seat; W resents Y | all |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| L1 | E2: each departure is one event (death / resignation / deposal) with an author/cause and a time. E6/E12: over years, holders DO die — of age or illness, at a pace suited to the calendar (a realm of 30+ holders over 4+ seasons should see some vacancy). E1: only the holder may resign; deposal needs someone with power over the seat (a superior, a council, a rising), refused visibly to a stranger. [GENRE: CK-style mortality is the commonest succession trigger] |
| L2 | E2/E4: the seat becomes empty (holder None/vacant) in one event; E10: that vacancy is visible to the heir, rivals and the realm — not only to whoever appoints. E9: a vacant seat's remit does not act (no holder to act). E6: a vacancy persists until filled |
| L3 | E1: the heir (named or by kinship rule) may claim; a rival may also claim, at more cost/risk. E2: a claim is an act with author, seat, time. E4: the heir WANTS the seat — claiming his inheritance ranks high among his options when the seat he is heir to falls vacant (a player would be surprised by an heir who does not bother). E9: no heir + no rival → seat stays vacant or a superior appoints |
| L4 | E4: lawful heir > rival in legitimacy; a usurper carries a visible legitimacy deficit that others read; legitimacy grows with time held. E11: lawful vs usurping act differently |
| L5 | E3: "the realm's people" = the seat's vassals/office-holders/kin; each takes a side; E4: higher regard for X / X's higher legitimacy → more likely to back X; E5: backing the loser costs; E2: backing is an act |
| L6a | E4: an unopposed lawful heir gets the seat by right (fast, cheap); E2 one act. |
| L6b | E1: only one with power to confer the office appoints; E4: the appointee is chosen by fit/loyalty (a better candidate more likely). |
| L6c | E2/E3: a council/assembly convenes; each member votes; plurality/majority decides; E9: a body with no members cannot elect |
| L6d | E4: more force → more likely to take it; E5: resisted; costs men; E11: seizing is the opposite of lawful inheritance (illegitimate, resented) |
| L7 | E4: one holder after settlement (never two, never left empty after a successful claim); tenure resets; E8: the seat's assets/stores stay with the seat (not lost, not doubled) |
| L8 | E4: the new holder can perform the seat's remit acts at once (same as the old holder could); vassals' oaths transfer (or must be re-sworn) |
| L9 | E4/E7: the old holder's grudges against others and others' grudges against the seat carry over; wars the realm was in remain; debts/writs issued by the seat persist or lapse visibly; the beaten claimant resents the new holder (regard falls, revenge wanted) [partly GENRE] |
| L10 | E10: the log names each step with causes[] tracing death → vacancy → claim → backing → settlement |

## STEP 2b — THE NOTES IN AGGREGATE (N), read after O was written
Sources opened: `verb_table.yaml` rows succeed/release/revoke/confer/establish/convene/determine/seize (+ their `_note`s);
`rosters.yaml: conferral_bases, successions, continuation_ties, revocation_bases`; `state/gate.py` FILLED_BY/REVOCATION_DISPOSAL/may_claim/
claimable_seats/may_elect notes; `arrangements.yaml` election/succession rows; `loop/effects_governance.py::_eff_succeed`;
`queries/world_q.py::vacancies, writs_inherited, at_war`; `person_q.legitimacy`; `loop/matter.py::_die`; `harness/strife_moves.yaml`;
hole rows H-253, H-252, H-208, H-217, H-195; ED-IN-0357; HANDOFF_IN row 13; evidence p1_A1 P2, o2 B7/C3/D2/A6/A8, o8 F-03, ks_c gap 1.
N in plain words (latest ruling wins):
- OCCASION. Death is the commonest occasion and it is built: `_die` (one owner) writes `person.died` and one `tenure.closed` per seat the dead
  man held (CP-T02-01 death cascade). But natural death ships OFF: `age_step`/`illness_rate` 0.0 (H-208: "values not chosen", Jordan's);
  the only routes to a death are combat (`fight`) and starvation (strife `DR` = fight; `DN` "Leader dies" is DARK). Resignation = the generic
  closer `release` (own; domain includes `hold`). Deposal = `revoke` (remit:revoke, a seat with a revocation basis/disposal); an `inheritance`
  seat "is revoked by nobody today" (gate.py:681). `seize` cannot take a seat ("an Office has no place, so no purview").
- VACANCY KNOWN. The death/release's `tenure.closed` claim names the seat; WITNESS spreads it; `seats_named`/`vacant_named` give a person the
  belief; the heir hears (test_in61_heir_hears_vacancy, CR-26). `world_q.vacancies` is the CONFERRER's view only (IN-53). A mandatory
  vacancy question (B38.61 `era_mandatory_vacancy`) is PLAN-ONLY (grep: no code).
- CLAIM. Jordan 2026-10-14 (RS-27, IN-61): "designated heir is not a verb but a status or title. the heir still has to claim their throne".
  `succeed` = the claim of a holder of a `successions` title on a vacant `inheritance` seat; one act opens every claimable seat and lays down
  a pass-only title; "first valid claim wins"; the list is ELIGIBILITY, NEVER AN ORDER (A-19): the founding order "is a head start, never a
  right". Two inheritance seats ship (off_king, off_duke_valorsmark), each listing five titles (heir, widow regent, princess, duchess
  Hafenmark, duke Varfell). The claim is DRAWN (contests `a seat`); its audience is nobody ("a claim is exercised through none ... it hears
  nobody and `reception` reads 0 until ... B32").
- LEGITIMACY. `person_q.legitimacy` = stance toward the holder + deed terms over the window (R7, IN-23). No lawful-vs-usurper term; presumption
  (B32.07/B98.60) and the `fold_legit_*` writers (B38) are plan-side; legitimacy's one core reader is `plot_targets` (o2 A6).
- SIDES. No verb named for backing a claimant. The contested succession (CR-35, B21c.02, H-217 CLOSED) is a docketed petition decided by a
  bench under the `succession` arrangement; electors' commits are read where their OUGHT names candidate and seat. REACH 0: "a computed
  `open_case` writes DOCKET_ARRANGEMENT and DOCKET_PETITION as None, so no computed docket item names either row" (arrangements.yaml:654).
- SETTLEMENT. inheritance = `succeed` (claim) or the `succession` bench; appointment = `confer` (appointed/annex/elected/nominated seats; the
  appointer's occasion is `vacancies`; `confer_fit_weight` 0, no seat carries `capability:`); election = `determine` under `election` (REACH 0);
  force = no route to a SEAT (seize refuses an Office; strife `DR` only kills).
- NEW HOLDER / POWER. `World.add_tenure` stamps the seat's grant (`Tenure.granted_acts`) on every opened seat-hold, so the new holder gets the
  remit. `oblige` edges point at the SEAT, so sworn vassals stay sworn to the seat (`continuation_ties: sworn`). ED-IN-0357 (ratified intent,
  NOT built): the Widow Regent's remit should be contingent on the King's vacancy; today it is unconditional.
- ENEMIES. Writs: `writs_inherited` (B21.66) — the predecessor's writs are NOT passed on; the successor is asked to CONFIRM each by `issue`
  ("nothing here decides and nothing is passed on"). War: `at_war` lives "in the seats that wage it" — a commit by the declarer after he leaves
  his seat keeps no war alive (B21.58, A-20). Grudges: regard is per PERSON; nobody holds regard toward a seat (H-195: no `held_by` claim), so a
  grudge against the crown has no carrier. A witnessed `succession.claimed`/`succession.contested` is a remembered deed judged by
  `deed_term` (succeed's alignment cell).
- RECORD. `succession.claimed`, `succession.contested`, `succession.refused` kinds; strife codes IN (installed), CL (claim/deposition),
  RG (rival government), DR/DN (ruler/leader dies). Known limits recorded in N itself: REACH 0 for the bench; DN dark; one title deep;
  H-253 "succeed formed 0 at seed 0" (now stale: o1/o2 count 23-41 formations a season, on HELD seats).

## STEP 3/4 — OWNERS AND RUNS (all runs at HEAD 2d205a843, `build_realm(0)`, 86 persons / 33 seated; scripts in c_succ/)
Cast (seed 0, read at build): King p_npc_020 (holds off_king AND off_duke_valorsmark, both `inheritance`); titles: heir p_npc_031,
Widow Regent p_npc_032 (remit_acts [] — B21.16), princess p_npc_030, Duchess Hafenmark p_npc_050, Duke Varfell p_npc_052. Sworn to the
throne (`gate.sworn_to`): 4 — cohort_guard_off_king, p_npc_070, and the two rival claimants themselves (p_npc_050, p_npc_052). Their regard
toward every claimant is 0.0, except Varfell -> Duchess -4.0. Old King's enemies (regard < 0): 1 person.
Runs: cs1 (control | death, one season, chooser `watch` on every deliberation); cs2 (hand-built acts, n=20 per arm, deepcopy of the
post-death world, paired act ids); cs3 (death + hand-built heir/rival claim that lands, then one season; control = no death); cs4 (throne
deposal); pytest test_in61_succession.py + test_cr35_election.py (28 passed, 273 s). Run-happened checks: control vs death hashes differ
(07563b79.. vs a2966e37..); E12: two separate no-death seed-0 seasons (cs1 control, cs3 control) give the same hash 07563b79..; death arm log shows person.died 1 + tenure.closed; 81/86 ledgers moved to "vacant"; non-empty JSON every run.

## LINK TABLE — season scale (no module owns succession)
| # | link | ordinary reading (O) | notes (N) | code owner (file:line, call site) | RUN (cmd · seed · seasons · control · observed) | verdict · depth · cause | genre-surprise |
|---|---|---|---|---|---|---|---|
| L1a | holder DIES | rulers die of age/illness over seasons | death cascade built; age/illness ship 0 (H-208); A-15 "natural death on" is B37.10's | `loop/matter.py:862` (bodies clock gate `if age_step or illness_rate`) -> `:408 _die` -> `World.write(... death_subjects ...)`; `data/fixtures.py:748-749` (0.0, 0.0) | cs1 control, seed 0, 1 season: person.died 0; x_registers 4 seasons: DN "no route"; planted `_die(king)` (cs1/cs2): person.died 1 + tenure.closed for BOTH his seats (off_king, off_duke_valorsmark vacant). p1_A5 (agent's, not re-run): illness .05 x 2 seasons -> 5 deaths, 3 seats vacated | **FAILS at FIRES (first break)** · EXECUTES holds on the real owner · cause BEHAVIOUR (dials at 0; DELIBERATE pending calibration, safeguard = B37.10) | Y |
| L1b | holder RESIGNS | a holder may step down (rare) | `release` (own, domain incl. `hold`) | `verb_table.yaml:1633`; formation `decision/options.py` own-edge branch (~:302); Office is `occasion_only`, so `release` (no `referent_class`) sees a seat only when it is the question's plain referent | cs1 both arms: `release` candidates on the actor's OWN held seat = 0 (of 1 season of deliberations, 86 persons); the 7 release-on-Office candidates in the death arm were on the VACATED seats by non-holders (formation admits only a referent he holds a domain edge to — an oath, not a seat-hold). EXECUTES: test_in61 `test_a_throne_released_by_its_holder_reaches_the_heir...` passed (A1 RUN B the same) | **INERT at FORMS** (no holder is ever offered resignation) · EXECUTES holds · BEHAVIOUR | N (rare in genre) |
| L1c | holder DEPOSED | a superior/council strips him; an inherited throne needs more than one hand | `revoke`: remit + revocation basis; off_king `revocation: joint_concurrence` (CR-37: a carried motion + a second body's act) | `verb_table.yaml:1808`; `state/gate.py::may_revoke`; `loop/predicates.py::_req_revoke` `concurrence` clause | cs2: positive control King revokes Guard Captain: tenure.closed 6/20, revocation.resisted 14/20 (deposal EXECUTES, resistible). cs4: the one person the gate admits for the throne (Confessor p_npc_021 via off_confessor) -> `revoke.no_resolution` 20/20; Regent (remit []) -> `revoke.refused`. cs1: revoke formed 460-765/season, rank frac med .79-.82, chosen 0; matter.determined 0 (no resolution can exist: the motion is a docketed determination, REACH 0 — L6c) | appointed seats: **INERT at choice**; throne: **UNREACHED** (needs L6c's docket) · COMPOSITION | N (design is sound; genre-plausible) |
| L2 | seat VACANT and KNOWN | vacancy is a state, heard by heir, rivals, people | `tenure.closed` claim -> `vacant_named`; `vacancies` = conferrer's view; mandatory vacancy question = B38.61 (plan) | `loop/witness.py` (deposit) -> `queries/person_q.py::vacant_named`; `queries/world_q.py:4671 vacancies` (`()` without a `confer` grant, :4692-4695) | cs1 death: after one WITNESS 81/86 ledgers read the throne vacant, all 5 claimants, all 4 sworn; control 0/86. `vacancies(w,p)` non-empty for 0 of 86 persons after the death; the throne in nobody's | **HOLDS** (belief) · FIRES on a planted death. NARROWED: no claimant is CORNERED by it (no mandatory question; B38.61's instruction reads `vacancies`, which is empty for every claimant — ks_c's point, now measured) | N |
| L3 | heir or rival CLAIMS | the heir wants his throne; claiming ranks near the top for him | `succeed` = the titled claim (RS-27); list = eligibility, never order; "first valid claim wins" | formation `decision/options.py:298` (OWN_TITLE_DECLINES: title only, not vacancy); score `decision/choose.py:576 score_terms` (succeed's only cell `precedent_substantive -0.6`, rosters.yaml:5651); fold `loop/predicates.py::_req_succeed` -> `state/gate.py:826 may_claim` | cs1 death, 1 season: succeed formed 48 (24 on off_king), every claimant every deliberation; ranks on off_king: heir 61-74 of 88-150; Duchess 54-110 of 413-789; Varfell 123-230 of 448-570; Regent 88-113 of 96-122; Princess 63-105 of 90-151; tops argue/conspire/forge/surveil; **chosen 0**. Control: succeed formed 38 on the HELD throne (formation ignores vacancy). After the hand-built claim landed (cs3) it still formed 20 on the held seat. A1 RUN D (agent's): 0 claims in 3 seasons x 2 seeds | **FAILS at choice — FIRST BREAK on the planted chain** · FORMS holds · BEHAVIOUR (nothing in the score values a vacant seat; A8) + EDGE (forms on held seats: wasted scenes) | Y |
| L4 | LEGITIMACY: lawful heir > usurper | the heir's claim is stronger; a usurper visibly weaker | legitimacy = stance + deed terms (IN-23); presumption B32.07/B98.60 and the claim's room B32.14 are plan | `queries/person_q.py:1194 legitimacy` (no seat, no presumption); claim draw `seam/wrappers/sigma.py` succeed arm: reception 0 (exercised through no seat; verb_table succeed `contests_note`) | cs2 n=20 paired act ids: heir claim lands 10/20, Duke Varfell 5/20 (|diff| 0.25, ~1.7 SE: not separable at n=20; the row's own note gives the obstacle as `routine` + `reception` 0 + `rank_gap` 0 — identical for both — so any difference is the claimant's own pool, and no input names lawfulness). Legitimacy read by the 4 sworn: of the heir after his claim [-0.07, 0, 0.1, 0.14]; of usurper Varfell after his [0, 0.1, 0.14]. A usurper keeps all three seats (Varfell's title is not pass-only) | **FAILS** (no lawful/usurper distinction anywhere a decision or draw reads) · ASSERTED (plan) · BEHAVIOUR | Y |
| L5 | the people TAKE SIDES | vassals back heir or rival by loyalty/legitimacy; backing changes the outcome | no verb to back a claim; bench route reads electors' commits (CR-35) at REACH 0 | claim draw as L4 (audience nobody); bench `world_q.declared_votes_by_member` (test_cr35) | cs2 deterministic pair: the 4 sworn vassals' stance toward the heir set +25 vs -25 -> identical bands (10 claimed/10 contested in both). Bench route EXECUTES (test_cr35 `test_uncommitted_bench_carries_less_often` passed: committed electors carry more often) but no computed docket names it | **FAILS at season scale** (loyalty is read by nothing that settles the seat) · INERT for the bench route (UNREACHED: L6c) · BEHAVIOUR | Y |
| L6a | settled by INHERITANCE | lawful heir takes it, quickly, by right | succeed draw; Partial = Success at control | `loop/effects_governance.py:172 _eff_succeed`; `state/gate.py:879 claimable_seats` | cs2: lands 10/20 (heir); Failure = `succession.contested`, the seat stays open, claim may re-form. tests 28 passed (in61 + cr35). Simultaneous heir + Varfell claims, both orders: heir 5+9, Varfell 11+9, vacant 4+2 of 40 — first resolved valid claim wins | EXECUTES **HOLDS**; FIRES 0 (L3) | N |
| L6b | settled by APPOINTMENT | the one with power names a fit/loyal holder | `confer` on appointed/annex/elected/nominated seats; occasion `vacancies`; `confer_fit_weight` 0 (fixtures.py:1394), no seat `capability:` | `verb_table.yaml:284`; `world_q.py:4671`; `choose.py fit_term` | cs3 (heir crowned): off_heir laid down, VACANT; the new King's `confer` on off_heir formed (rank ~390 of 880), chosen 0; off_heir vacant at season end. cs1: confer formed 4543-9148/season, 0 chosen; 296 formations on the vacant throne/duchy (unfillable by `confer`: FILLED_BY) | **INERT at choice** · FORMS holds · BEHAVIOUR (A8) + EDGE (forms on seats confer cannot fill) | Y |
| L6c | settled by ELECTION / a bench | a council convenes and votes | CR-35 `election`/`succession` rows (`disposes: hold`); "REACH 0: a computed open_case writes DOCKET_ARRANGEMENT and DOCKET_PETITION as None" | `loop/effects_information.py:460-468` (`_eff_open_case`: computed case carries neither key; H-80); `arrangements.yaml:656,675`; `state/gate.py:1083 may_elect` | test_cr35 (hand-built docket): the bench elects into a vacated Church seat; a rival's petition docketed under `succession` gives a Church man the throne; the heir's same-lap claim beats it — EXECUTES. cs1: convene formed 49-116, determine 26-52, open_case 19-25, resolved 0; matter.determined 0; date.scheduled 0 | **UNREACHED at FORMS (REACH 0 by code)** · EXECUTES holds · WIRING | Y |
| L6d | settled by FORCE | a rival with arms seizes the seat or fights for it | `seize` refuses an Office ("an Office has no place"); strife DR = `fight` kills; no force basis in FILLED_BY | `verb_table.yaml:1934`; `state/gate.py:741 FILLED_BY` | cs2: untitled Lord Steward's `succeed` -> `succession.refused`; `seize` of the throne by an `issue` holder -> `seize.unauthorized`. Force can only kill a holder/claimant (`fight` attempted 0 in x_aperture 4 seasons — c_war's chain) | **DEPARTS** (force confers nothing; a usurper with an army and no title has no route except the REACH-0 bench) · COMPOSITION / [INTENT UNDETERMINED] | Y |
| L7 | ONE NEW HOLDER | one holder, tenure begins | first valid claim wins; one title deep | `_eff_succeed` (`Tenure(..."hold")`, `add_tenure`) | cs2/cs3: exactly one live hold on off_king after a landed claim; the heir also takes off_duke_valorsmark (both list his title) and lays down off_heir (pass-only), which then passes to nobody | **HOLDS at EXECUTES** · EDGE: the laid-down title is never refilled (L6b) | N |
| L8 | INHERITS THE POWER | the new holder can do what the old could; oaths carry | grant stamped by `World.add_tenure`; `oblige` points at the SEAT | `state/world.py::add_tenure` (`granted_acts`); `state/gate.py:499 sworn_to` | cs2: grant old == new = [confer, convene, determine, dispatch, issue, revoke]; `person_side_eligible` true for issue/confer/revoke/convene/determine/declare; sworn_to(off_king) 4 -> 4, same subjects. cs3, full season after crowning: the new King's resolved acts = argue 2 (+ the planted claim); 0 acts through the throne | **HOLDS at EXECUTES**; **INERT at FIRES** (power held, never used — the A8 seat-verb zero) | Y |
| L9 | INHERITS THE ENEMIES (and the loser resents) | the old King's foes and the beaten claimants turn on the new holder; wars/debts/writs carry | regard is per PERSON (H-195: no holder operand); writs NOT passed on, successor asked to confirm (B21.66); war lives in the seats that wage it (B21.58) | `queries/person_q.py::regard`/`deed_term`; `decision/choose.py:114` (`ABSENT: H-195 holder`); `world_q.py:4898 writs_inherited`; `world_q.py:5380 at_war` | cs2: the old King's 1 enemy regards the new King +0.05; after hearing the claim the losing claimants' regard moved -0.034..+0.049 (Varfell -0.034, Duchess +0.049, Regent -0.021, Princess +0.021); cs3 one season: 0.000/-0.003; conspiracies against the new King by losing claimants 0 in both crowned arms; plots against the holder resolved: heir-crowned 5, usurper-crowned 1 (p_npc_033), control (old King alive) 0 of 208 formed — one seed, small counts: no legitimacy signal (the usurper drew fewer, not more). The usurper himself spent the season on `conspire` x8, 0 acts through the throne. Writs: test_in61 `test_an_heir_is_asked_about_the_writs_of_the_seat_he_took` passed (EXECUTES). War carry-over: code read only (not run) | **FAILS** (enmity does not pass with the seat; the beaten claimant is indifferent) · writs HOLD at EXECUTES (DELIBERATE: confirm-or-lapse) · BEHAVIOUR | Y |
| L10 | the RECORD | the log tells death -> vacancy -> claim -> settlement -> resentment | `succession.claimed/contested/refused`; strife IN/CL/RG/DR/DN | `verb_table.yaml:2001` emits; `harness/strife_moves.yaml:70-102` | cs2/cs3: `succession.claimed` + `tenure.closed` emitted on a landed claim, heard by 81/86; a failed claim leaves `succession.contested`. No backing, no resentment, no installation by appointment/election appears because none happens | **HOLDS for what happens** · NARROWED by L3-L9 | N |

## STEP 6 — PLAY-BACK (the planted run, cs2 + cs3, told plainly)
*The old King dies in his bed (we had to kill him: nobody in this realm dies on their own). Within a day nearly the whole realm — 81 of 86
people, the heir, both rival dukes, the Queen and the Princess — knows the throne and his duchy are empty. Every one of the five who may
claim it is offered the claim, and every one of them spends the season arguing, plotting and forging papers instead; the throne stays empty.
When we make the heir claim it, he gets it about half the time; when we make the Duke of Varfell claim it, he gets it a quarter of the time,
for no reason anyone in the realm can name, and either way the King's sworn men could love or hate the claimant without changing the
outcome. The new King has the old King's powers and his sworn men — and does nothing with them for a season; his own former title of Heir
is left empty. The old King's one enemy likes him fine; the beaten claimants do not mind.*
"Wait, what?" moments, each traced: nobody dies (L1a); nobody claims (L3); the heir and a rival differ only by a die (L4); loyalty decides
nothing (L5); the crowned King never governs (L8, the A8 zero); the loser does not resent (L9). Sentences written without repo jargon: yes
(E10 holds for what happens).

**Verdict: the premise holds to link 2 (the vacancy is heard, FIRES on a planted death), then breaks at link 3 (the claim is FORMED by all
five claimants and CHOSEN by none — INERT at choice); the first break on the natural chain is link 1a (nobody dies: dials at 0). Planted past
the claim (hand-built, EXECUTES), the chain next breaks at L4/L5 (no legitimacy and no sides reach the settlement) and at L9 (no enmity
passes with the seat); L6c (election / bench) and the throne's deposal are UNREACHED by code (REACH 0); L6d (force) DEPARTS. Season scale
only; depth reached: FIRES for L1a-death-by-plant/L2, FORMS for L3/L6b, EXECUTES for L6a/L6c/L7/L8.**

## BUILD SPECS — ordered by dependency (each: what · OWNER · LAYER · leanest sufficient form · est. lines · carrier · walk test)
**BS-1 — the claim (and the appointment) must be WANTED: a seat-stakes score term. [L3 first break; L6b; L8's idle King]**
- What: a 7th score term valuing what an act WINS: for a candidate whose row opens a seat-`hold` (matched on the row's `writes:` shape —
  `Tenure.since` on a hold — never the verb name, `choose.py:451`'s rule) on an `Office` subject that the actor's OWN ledger names vacant
  (`person_q.vacant_named`), add `stakes_gain x STANCE_MAX x rank(seat)/top_rank`, owned by the actor for `succeed` and by the conferrer
  for `confer`/`establish`. Exactly 0.0 at `stakes_gain` 0 (control). Plus two person-side formation trims at `decision/options.py:298`:
  `succeed` only on a seat his ledger names vacant (control: 38 formations/season on the HELD throne; 20 after it was filled), `confer`
  only on a seat whose basis `confer` opens (`FILLED_BY`, law not world; 296 formations on the unfillable throne/duchy).
- OWNER: `engine/season/decision/choose.py` (beside `duty_term`, :455) + `decision/score_parts.py:28 ATTRIBUTED_TERMS` (+1 name, which the
  file itself demands) + `data/fixtures.py` `stakes_gain` row with an H- row. Seat rank read from the static offices registry via `data/`
  (the `SUCCESSIONS` precedent in options.py), never `world_q`.
- LAYER: 2. `04` §A.2 `decision/` reads Question + PersonInterior and imports `person_q` only (04_CODE_ARCHITECTURE.md:656, :1027 row 2 —
  ks_c's constraint); no Layer-1 amendment. New term licensed by Jordan (C3-L10 and ED-FA-0056(B) overridden).
- Leanest sufficient: NEW LEAN CODE. A data edit cannot do it: `align` cells are verb-level and cannot say WHICH seat or that it is VACANT
  (K1 #1 tried and STOPPED, CR-21/P11); succeed's one cell (-0.6) already exists and ranks it 61-230th.
- Est.: ~45 lines (comparable owner `duty_term`, 40 lines incl. docstring) + 1 + 3 + 4 (two trims).
- Carrier: NONE builds it for `succeed`. B43.04 (v13_part3.md:53) is a reading that omits `succeed` (ks_c gap 1); B44.05 (v13_part4.md:226)
  is the traveller's motive; o2 A1 proposes re-scoping B44.05.
- Walk test: `cs1.py`-shape, `build_realm` seeds 0/1/2, plant `loop.matter._die(king)` + WITNESS, ONE season at the chosen `stakes_gain`:
  observable `succession.claimed` >= 1 and `holder(off_king)` not None at season end in >= 2 of 3 seeds; in the `cs3.py` crowned world the
  new King's `confer` on off_heir is chosen within one season. Control: `stakes_gain` 0 -> realm hash byte-identical to today's (seed 0
  no-death season `07563b7938c77f16938c9bb4f0bc6723`) and 0 claims.

**BS-2 — the vacancy must CORNER those who may claim it (B38.61, instruction amended). [L2 narrowed]** (after BS-1: A-47, a mandatory
question opens a scene and decides nothing — without BS-1 the claim still loses)
- What: stamp a vacant head seat as a mandatory question for `p` where `state/gate.py::claimable_seats(w, p.id, his titles)` names it AND
  `vacant_named(p.ledger, seat)` holds — NOT `vacancies(w, p)` as B38.61's instruction says: measured, `vacancies` is `()` for all 86 persons
  after the King's death (it serves conferrers only, world_q.py:4692-4695).
- OWNER: `engine/season/queries/world_q.py::questions_for` (:6072; world-side, may ask the gate). LAYER 2. Reuse (gate + person_q readers);
  ~8 lines. Depends on `Question.mandatory` (B10). Carrier: B38.61 (v12_part41.md:250) / B98.77 flip — the INSTRUCTION must change.
- Walk test: planted death, seed 0, one season: each claimant's answered question at the first lap after the death names off_king; a
  non-claimant's unchanged; fixture `era_mandatory_vacancy` False -> hash equal.

**BS-3 — holders must die on their own (B37.10, A-15). [L1a, the first break on the natural chain]** (ORDER: after BS-1 — K1 #3: vacating
seats with nothing that refills them only multiplies empty thrones)
- What: ship `age_step`/`illness_rate` at B37.10's calibrated pick, with the authored ages. OWNER `engine/season/data/fixtures.py:748-749`
  (+ boot's authored ages). LAYER 2. DATA EDIT (the bodies clock `loop/matter.py:862` -> `_die` :408 is built and executes). Est.: 2 values +
  ages data. Carrier: B37.10 (v12_part32.md:255). Walk test: realm seeds 0-2, 2 seasons: `person.died` > 0 and >= 1 seat vacated by death
  across the three; control rates 0 -> 0 deaths, hash equal.

**BS-4 — legitimacy and the people's sides must reach the claim (B32.07 + B32.14). [L4, L5]** (after BS-1 for FIRES; EXECUTES-testable now)
- What: (a) `person_q.legitimacy(p, holder, window, ..., seat=None)` gains the presumption term (`presumption_gain`); (b) `succeed`'s contest
  arm reads the room: `reception` summed over three audiences each reading `legitimacy(q, claimant, seat)` — holders on the seat's rung and
  below, `gate.sworn_to(seat)`, residents — and `favourable` reads the FIRST listed title as designated (the "head start, never a right").
- OWNER: `engine/season/queries/person_q.py:1194` and `engine/season/seam/wrappers/sigma.py` (`contest_input`, the `succeed` arm). LAYER 2
  (seam wrapper). Reuse + lean code: ~15 lines (a) (comparable: `legitimacy` itself, 27 lines) + ~50-70 (b) (comparable: the `revoke` arm).
  Carrier: B32.07 (v12_part34.md:261), B32.14 (v12_part34.md:387), B98.60 (flip).
- Walk test: `cs2.py`'s paired sweep at n=40: sworn vassals' stance toward the heir +25 vs -25 must move the heir's carried share in the
  sign's direction beyond +-0.16 (today: identical, 10/20 vs 10/20, deterministic); heir vs an equal-pool rival: heir carries more with
  presumption on, equal with it off; legitimacy(sworn, usurper) < legitimacy(sworn, heir).

**BS-5 — the bench routes (election, contested succession, the throne's deposal) must be reachable: H-80. [L6c; L1c for the throne]**
- What: a computed `open_case` on a petition Record whose `terms` is an Office carries `DOCKET_PETITION` = that petition and
  `DOCKET_ARRANGEMENT` derived from the seat's conferral (`elected` -> `election`, `inheritance` -> `succession`); and a petition may name a
  seat as its terms (o2 B9: today a petition's terms are its addressee). The joint-concurrence motion that alone can strip the throne rides
  the same docket (`council_of_state`/`parliamentary_debate`, `disposes: Record`).
- OWNER: `engine/season/loop/effects_information.py` (`_eff_open_case`, :460-468; `world_q.petitioned_seat` :724 reused) + the petition
  operand in `decision/options.py::operand_bags`. LAYER 2. Lean code ~25 + ~10 lines. Carrier: B21c.03 BLOCKED "(design: no computed route;
  H-80)" (v12_part2.md:255 row 50; v12_part44_cont.md:197) — carried, blocked.
- Walk test: seed 0, vacate off_confessor (`elected`) by `_die`; within 2 seasons a petition naming it is docketed under `election` and
  `matter.determined` opens a hold for a Church member; control: arrangement None (today) -> 0 determinations (cs1: 0).

**BS-6 — the beaten claimant resents, and enmity passes with the seat. [L9]** (after BS-1; EXECUTES-testable now)
- What: (a) `_eff_succeed`, on a landed claim, writes a grudge stance row `(winner, -1, w)` on every OTHER living holder of a `successions`
  title of the seat — the field's precedent (`loop/effects_combat.py:836-840` writes `Person.stance` grudges on a field's losers); the row's
  `writes:` gains `Person.stance` (pair already in write_matrix). (b) H-195's holder operand: a grudge earned by a deed done THROUGH a seat
  (`Act.via`) reads the seat's current holder, so the old King's foes face the new one.
- OWNER: (a) `engine/season/loop/effects_governance.py::_eff_succeed` (:172) + `verb_table.yaml` succeed `writes:`; (b)
  `decision/choose.py::stance_term` at `ABSENT: H-195 holder` (:114). LAYER 2. (a) reuse of a written pattern ~12 lines + fixture weight;
  (b) lean code ~30. Carrier: (a) none; (b) H-195 (grade absent, owner named).
- Walk test: `cs3.py` heir arm: losing claimants' regard toward the new King < 0 after the claim (today -0.034..+0.049) and their `conspire`
  on him formed above the control arm's rank; the old King's enemy reads the new King < 0 (today +0.05). Control: no claim -> no row.

**Not specced (by design or out of slice):** L1b resignation (INERT at FORMS; genre-rare; a lean fix would add the holder's own seats to
`release`'s referents in options.py's own-edge branch — list only, the premise's weakest word); L6d force (DEPARTS: no force basis in
FILLED_BY; answered by precedent — the gate fills a seat only by claim/conferral/determination, so force should act THROUGH BS-4's room and
BS-5's bench (occupying the seat's rung, killing a rival), not as a new basis; a usurpation basis would be a Jordan ruling, not raised here);
writs (DELIBERATE confirm-or-lapse, B21.66, executes); war carry-over (code read, `at_war` dies with the wager's seat — c_war's slice).

## END-TO-END WALK TEST (after BS-1..BS-4, BS-6; BS-5 for the election arm)
`build_realm` seeds 0..4, natural death ON (BS-3's pick), N = 6 seasons each, chooser unscripted; one output file per seed. Read from the
log with `causes[]`: (1) a seat-holder's `person.died` (or `release`/`revoke` `tenure.closed`) -> (2) >= 1 `succession.claimed` or
`tenure.opened`/`matter.determined` on that seat within 2 seasons whose cause chain reaches the closing Event -> (3) for an `inheritance`
seat, >= 2 claimants formed and the winner's carried share tracks the sworn audience's legitimacy (logged reception) -> (4) the seat held
by exactly one person at the season after -> (5) >= 1 act through that seat by the new holder (`Act.via` = the seat) in the following
season -> (6) the losing claimants' regard toward the winner < 0 and >= 1 hostile act (`conspire`/`argue`/`petition` against him) by one of
them or by the old holder's enemies. Controls: same seeds with natural death OFF (no turnover, hash = today's); same seeds with
`stakes_gain` 0 (vacancies persist: today's frozen realm); mirror for (3): swap which claimant the sworn vassals favour and the carried
share must flip. Pass = (1)-(6) observed in >= 3 of 5 seeds, every control as stated. Size: the chain accumulates over seasons, so this is
the one multi-season run; every link has its own one-season test above.

## WHAT CANNOT BE TESTED UNTIL ANOTHER FIX LANDS / WHAT I HAND-BUILT
- Cannot be observed at FIRES until BS-1: L4, L5, L6a-L6b, L7-L9 in the unscripted game (nobody claims or confers). Until BS-5: L6c and the
  throne's deposal at FORMS (REACH 0 by code). Until BS-3: any natural occasion (L1a).
- Hand-built to get past each break: the King's death through the real owner (`loop.matter._die`, MATTER token) — PROXY for L1a; the heir's
  and Duke Varfell's `succeed` acts (L3) — n=20 each, paired; vassals' stance rows +25/-25 (L5 sweep); simultaneous claims both orders;
  a revoke by the gate-admitted Confessor and by the Regent (L1c); a `seize` and an untitled `succeed` (L6d); a landed claim followed by a
  free season (L7-L9). The election/contested-succession hand-built docket is the repo's own test (test_cr35_election.py, run, passed).

## RECEIPT
1. Premise holds to L2 (vacancy heard: 81/86 after one WITNESS of a planted death), breaks at L3: all 5 claimants FORM `succeed` (48/season), none chooses it.
2. Natural chain breaks first at L1a: `age_step`/`illness_rate` 0.0 -> 0 deaths; resignation never FORMS (0 own-seat `release` candidates); throne deposal needs a docketed motion (`revoke.no_resolution` 20/20).
3. Planted past L3 (hand-built claim): heir 10/20, usurper Varfell 5/20; vassal stance +25 vs -25 changes nothing (identical, paired) -> L4/L5 FAIL.
4. Election / contested succession EXECUTE only on a hand-built docket (test_cr35, 28 passed with in61); REACH 0 by code (`_eff_open_case` writes no arrangement; H-80).
5. Force: `seize` of a seat -> `seize.unauthorized`; untitled claim -> `succession.refused` (DEPARTS).
6. New holder gets the grant and the 4 oaths (EXECUTES) but makes 0 acts through the throne in a season; his laid-down Heir title stays vacant.
7. Enmity does not pass: old King's enemy +0.05 to the new King; losing claimants' regard moves <= 0.05; 0 plots by them.
8. Build order: BS-1 seat-stakes term (choose.py, ~45 lines, NO carrier for succeed) -> BS-2 (B38.61 amended: claimable_seats, not vacancies) -> BS-3 (B37.10 data) -> BS-4 (B32.07+B32.14) -> BS-5 (H-80, B21c.03 BLOCKED) -> BS-6 (succeed writes co-claimant grudges; H-195).
9. No Layer-1 amendment needed: decision/ reads person_q + Question only (ks_c's constraint honoured).
10. Scripts/outputs: /tmp/claude-0/s/820534643000/scratchpad/c_succ/ (cs1-cs4 .py/.json, pytest_succ.out). Seed 0 only for the season runs (an instance, not a distribution).
