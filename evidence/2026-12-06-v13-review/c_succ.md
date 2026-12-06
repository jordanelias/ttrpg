# C-SUCC — flagship chain premise check: SUCCESSION

Agent C-SUCC. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_succ/.
Method: premise-check SKILL (STEP 0 → 7). O written below BEFORE opening notes or code for this chain
(caveat: the caller's prompt already named several code facts — age_step/illness_rate 0, vacancies view, succeed's -0.6 cell —
so O is not perfectly blind; it is written from the words, and those facts are treated as claims to run, not as O).
Status: IN PROGRESS — written incrementally.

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
