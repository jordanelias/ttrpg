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
