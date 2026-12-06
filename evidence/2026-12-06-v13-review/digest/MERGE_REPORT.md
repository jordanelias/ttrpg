# MERGE REPORT — cross-category findings register (merge agent)

Inputs: the 12 category files in digest/ (937 rows, all validator-clean at start). Output: digest/MERGED.jsonl (841 rows). Validator: digest/validate_merged.py -> 0 problems; COVERAGE 937 of 937 original ids each in exactly one merged row's merged_from. Repo HEAD read for adjudication: 260675b59 (no repo edits). No realm runs (machine load).

Merge rule: rows collapsed only where owner/site and claim match (80 clusters, 176 member rows -> 80 rows); 218 related-but-different pairs kept separate and cross-referenced (`xref`). A merged row keeps the primary's id, the union of sources, cites, verdicts and carriers, the best grade, `member_status`/`member_kind`, `owner_alternatives`, `fix_alternatives`, `member_notes`, and flags (KILLED_MEMBER, STATUS_SPLIT, KIND_SPLIT, OWNER_SPLIT, HOLDS_CONTRADICTED_BY/QUALIFIED_BY, SEE_CONFLICTS:D-nn). No KILLED row is hidden: all 26 KILLED originals sit in the 24 merged rows whose status is KILLED (two pairs of KILLED rows stating the same kill collapsed: CHOOSER-046+HYGIENE-013, HYGIENE-007+PLAN-133).

## 1. Counts before / after

| cat | before | after |
|---|---|---|
| CHOOSER | 69 | 69 |
| GOVERN | 66 | 62 |
| WAR | 69 | 65 |
| SOCIAL | 70 | 64 |
| EPISTEMIC | 29 | 28 |
| COMBAT | 67 | 67 |
| ECONOMY | 65 | 58 |
| SEAMS | 35 | 29 |
| PLAN | 150 | 139 |
| HYGIENE | 66 | 59 |
| SWITCHES | 118 | 97 |
| EMERGENCE | 133 | 104 |
| total | 937 | 841 |

| kind | before | after |
|---|---|---|
| DEFECT | 204 | 181 |
| HOLDS | 201 | 184 |
| UNREACHED | 114 | 104 |
| DEAD | 113 | 98 |
| PLAN-DEFECT | 92 | 83 |
| GAP | 77 | 72 |
| STALE | 56 | 50 |
| CONFLICT | 29 | 25 |
| MISOWNED | 29 | 26 |
| ARBITRARY | 22 | 18 |
| total | 937 | 841 |

| status | before | after |
|---|---|---|
| OPEN | 850 | 761 |
| NARROWED | 26 | 23 |
| SUPERSEDED | 35 | 33 |
| KILLED | 26 | 24 |
| total | 937 | 841 |

Merged-row flags: {'SEE_CONFLICTS': 65, 'KIND_SPLIT': 18, 'ADJUDICATED': 4, 'OWNER_SPLIT': 21, 'STATUS_SPLIT': 9, 'HOLDS_MEMBER_IN_NON_HOLDS_ROW': 2, 'HOLDS_CONTRADICTED_BY': 7, 'HOLDS_QUALIFIED_BY': 11, 'CONTRADICTED_BY': 2, 'TITLE_COMPOSED_FROM_MEMBERS': 4, 'CONSEQUENCE_CONTRADICTED_BY_SOURCE': 1, 'VERDICT_SPLIT': 2, 'CARRIER_CORRECTED': 1, 'CARRIER_STOPPED': 2, 'CARRIER_NOT_A_POSITION': 1}.
needs_verification rows: before 70, after 42; needs_jordan rows: before 87, after 84.

## 2. The 30 highest-consequence findings (by emergence / NERS / nine impact)

Ordered by how many emergence chains and nine conjuncts the finding blocks (rows 1-6 share one root: the score values whom, never what). This orders findings, not the plan. est = the row's own estimate; G = grounded, U = ungrounded.

1. **CHOOSER-001** [merged: EMERGENCE-001, EMERGENCE-016] — No score term values what an act achieves: 18 turnover verbs are formed and offered and attempted 0 times  
   NERS: R (no-player half; impact), N, S · nine/premise: R-04.a, R-04.c2, R-05.b; K1-1 · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ (AX-2: reads PersonInterior/View/Question only) · fix: NEW: one person-side term valuing what a candidate's fold achieves for a stake the person holds (Question classed referents, own ledger), on stance's scale; no Layer-1 amendment by 04's text (CONFLICTS CHOOSER-003); licence is Jordan's (CHOOSER-002) · est 70 (U) · carrier: B44.05, B43.04, B47.07, B45.01, B98.07 (+4) · grade RAN
2. **CHOOSER-033** [merged: ECONOMY-029, SWITCHES-090] — A held shortfall claim orders attention first but no score term reads it: a hungry steward chats about it  
   NERS: R, S, N · nine/premise: R-04.c6; K1-1 (G3 response side) · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ (AX-2: read the claim from the own ledger) · fix: NEW: the outcome term's need gate (shortfall in the actor's own ledger); measured: 0 -> 16 relief transfers with a need term · est 30 (U) · carrier: B44.05, B44.04 · grade RAN
3. **GOVERN-016** [merged: EMERGENCE-018, EMERGENCE-042] — Vacated seat stays vacant: a planted throne/duchy vacancy is not refilled in 3 seasons (2 seeds); natural vacancy at see  
   NERS: R, S · nine/premise: R-04.c2; K1-3 · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ · fix: no separate edit: CHOOSER-001's term plus a person-side vacancy reading (vacant_named, not world_q.vacancies: AX-2) · est None (U) · carrier: B43.04, B44.05, B37.10, B37.10, B38.61 (+2) · grade RAN
4. **CHOOSER-006** [merged: EMERGENCE-017] — The draw decides the top in 85% of deliberations: exact ties at the top in 47-51%, outvoted a further 28-37%  
   NERS: E (intuit outcomes), S, R · nine/premise: R-06.d (reads yes on a different quantity: PLAN-048); K1-2 · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/; 04 PART D row 41a CONFORMS · fix: upstream: fewer ties once CHOOSER-001 supplies a valued input; do not fix at the draw · est 30 (U) · carrier: B44.05, B43.04, B47.07, B45.01, B98.07 (+2) · grade RAN
5. **CHOOSER-004** — Two scales in one sum: stance (regard x2, 4-10) against pursuit (<= 2.04 by bound, ~0.3 median top)  
   NERS: S (calculations consistent), R · nine/premise: R-08.a; K1-2 · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ · fix: DATA: retune stance_scale only beside the outcome term (B98.07 has no collapse bound: CHOOSER-047) · est 3 (U) · carrier: B98.07 · grade RAN
6. **EMERGENCE-031** — G9-P7 consequence fails: after 2 seasons the played world equals the nobody-acts world on persons, seats, rungs, stance  
   NERS: R (impact), N · nine/premise: K1-6; G9-P7 · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ · fix: same root as CHOOSER-001 (after 2 seasons the played world equals the nobody-acts world) · est None (G) · carrier: B43.04, B44.05 · grade RAN
7. **ECONOMY-001** — The realm economy is a countdown: treasuries seeded once, never refilled, empty at season 3, 9 cohorts dead at season 5  
   NERS: R, S, N · nine/premise: R-04.c6; G3 · owner `engine/season/loop/effects_governance.py` · layer 2; 04 F.18 (a verb, not a MATTER clock) · fix: NEW: a verb flow refills the treasury (requisition amount from believed need, valued by the need term); a MATTER tax is barred by 04 F.18 · est 15 (U) · carrier: B12c.34, B12c.13, B12c.14, B12c.15 · grade RAN
8. **COMBAT-016** [merged: EMERGENCE-072, EMERGENCE-075] — L2 INVERTED: a beaten man is recorded as having declared the fight; attacker and bystander hold the grievance vs him  
   NERS: R, S, N · nine/premise: feud L2 (premise R-04 per row); no carrier · owner `engine/season/epistemic.py` · layer 2; 04 §C.6 (witness deposit) row · fix: CLOSE: a violent row's Declared-band deposit names its actor (BS-1) · est 5 (G) · carrier: none · grade RAN
9. **WAR-004** — A planted motive plus a heard creed still leaves declare unchosen: it forms 10x and ranks 1550 of 1574 (score -0.115)  
   NERS: R, N · nine/premise: R-04.c4; K1-1 (G4) · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision row (term reads the Question; World side stamps it) · fix: NEW: one war term beside duty_term (BS-4); start-state hostility is Jordan's content (WAR-001) · est 40 (G) · carrier: B45.01, B98.07, B98.14, B47.07, B23.12 · grade RAN · needs_jordan
10. **EMERGENCE-021** [merged: WAR-011] — The 8 v 8 field cap is each side's own rung store over the ration (80 // 10), not a shared treasury; K1's cause is false  
   NERS: S, R · nine/premise: K1-5 (R-07.c field reach) · owner `engine/season/seam/wrappers/mass_battle.py` · layer 2; 04 §A.2 adapter row · fix: DATA: revert REALM_SWEEP (1 line) or each side eats from economy stores (~8; LF-2 is Jordan's); the King fields 0 (WAR-010) · est 8 (G) · carrier: B22.33, B22.33, B31.13 · grade RAN · needs_jordan
11. **WAR-016** [merged: EMERGENCE-019] — Casualties lower body, never weight: a beaten army fields the same size next season and no seat or levy feels a loss  
   NERS: S, R · nine/premise: K1-4a · owner `engine/season/seam/wrappers/mass_battle.py` · layer 2; 04 §A.2 adapter row + census row (fix at the reader, not the writer) · fix: REUSE: weights = weight x clamp(body/scale) through the helper _order_of_battle already uses · est 5 (G) · carrier: B22.33, B20.14, B22.33 · grade RAN
12. **COMBAT-022** — A challenge Record is not spent by the duel it licensed: the same challenge is accepted and fought again  
   NERS: R, N · nine/premise: K1-4b · owner `engine/season/loop/effects_combat.py` · layer 2; 04 §B.8 ('what an act can open, an act can close'); §C.2 (Record, stages) · fix: CLOSE: _eff_kill writes the Record's spent stage (B28.07 as planned) · est 12 (G) · carrier: B28.07 · grade RAN
13. **EPISTEMIC-001** [merged: EMERGENCE-008] — 99.8% of hearsay has no named teller: the reach channel deposits told_by claims with an empty chain (9,088 of 9,108)  
   NERS: R, S, E · nine/premise: G5; P-03 (no R conjunct named) · owner `engine/season/epistemic.py` · layer 2; 04 §C.6 reach row (CONFORMS as written; silent on chain) · fix: NEW: reach deposits a teller (Claim.chain) or cut the teller apparatus built on 0.2% (PLAN-054) · est 40 (U) · carrier: none · grade RAN
14. **GOVERN-001** — A decree orders nothing: 15 of 17 resolved writs carry the issuer's own faction Proposition as their terms  
   NERS: R · nine/premise: A1.P1 (no R conjunct named) · owner `engine/season/verb_table.yaml` · layer 2; 04 §C.4 the fold · fix: NEW: writ term types as data rows naming the act compliance performs; three plan routes, none chosen (GOVERN-040) · est 70 (U) · carrier: B28.03, B32.05, B43.04 · grade RAN
15. **GOVERN-011** — A petition asks nothing: its terms are its addressee (subject == to for 110 of 110), so every cohort petitions a notable  
   NERS: R, E · nine/premise: A1.P4, G10 (petition churn 109 of 151 strand moves) · owner `engine/season/verb_table.yaml` · layer 2; 04 §A.3 row 11 · fix: DATA: a petition's terms bind a matter the petitioner holds a claim of; with GOVERN-012's answer occasion (NEW ~25) · est None (U) · carrier: B25.05, B38.08 · grade RAN
16. **SOCIAL-048** [merged: EMERGENCE-078] — FIRST BREAK of crime-to-justice: knowing of a crime makes a case on the doer rarer (3/6 vs 5/6); witnesses duel (18/18)  
   NERS: R, S, E · nine/premise: R-04.c7; K1-1 (justice J3) · owner `engine/season/queries/world_q.py` · layer 2 · fix: REUSE: SOCIAL-047's sibling stamp over holds_dispute (~20) + SOCIAL-049's polarity cells · est None (U) · carrier: none · grade RAN
17. **SOCIAL-053** — The verdict ignores whether he did it: forger determined 33 of 60, equal to the clerk with no crime; innocent copyist 41  
   NERS: R, N, S · nine/premise: R-04.a (justice) · owner `engine/season/loop/effects_information.py` · layer 2; 04 §C.4 F6 · fix: REUSE: _eff_open_case files the opener's held cites as case-file stages · est 15 (G) · carrier: B27.28, B25.09, B27.01 · grade RAN
18. **EPISTEMIC-022** [merged: SOCIAL-012] — Persuasion is content-free: argue's topic is read by nobody, so a won argument moves ALL held pursuits toward the arguer  
   NERS: R, S, E · nine/premise: A2.S1 (no R conjunct named) · owner `engine/season/queries/person_q.py` · layer 2 · fix: CLOSE: argued_pursuits moves only the pursuits the topic bears on · est 10 (U) · carrier: B27.05, B27.05 · grade FULL
19. **CHOOSER-009** [merged: EMERGENCE-033] — oblige binds a person to a seat chosen by noise: stance reads regard of the seat id (0), 36% of executed acts  
   NERS: R, E · nine/premise: G9-P6 (no R conjunct named) · owner `engine/season/decision/choose.py` · layer 2; 04 §A.2 decision/ · fix: CLOSE: read regard toward the seat's believed holder (holders_named) and ship holder_gain > 0 · est 6 (G) · carrier: B38.06 · grade RAN
20. **ECONOMY-018** [merged: GOVERN-019, EMERGENCE-011] — Natural death is off: age_step and illness_rate ship 0, named people are immortal, no no-act vacancy source  
   NERS: R · nine/premise: K1-3; G7 · owner `engine/season/data/fixtures.py` · layer 2 · fix: DATA (values Jordan's): mortality on only after a refill path exists (order: refill before vacate) · est 4 (U) · carrier: B37.10, B37.10 · grade RAN · needs_jordan
21. **CHOOSER-034** — Migration formation is inverted: a fed outsider is offered migration INTO the famine, the starving cohort none  
   NERS: R · nine/premise: G3 (no R conjunct named) · owner `engine/season/queries/world_q.py` · layer 2; 04 §A.2 queries/world_q · fix: CLOSE: a destination the person believes in (destination larder in his ledger beside the home dearth); with ECONOMY-025 · est None (U) · carrier: B44.04, B44.05 · grade RAN
22. **EMERGENCE-067** — FAMINE: deaths are known to nobody (24 realm deaths, 0 person.died claims held by a governor); no seat or regard moves  
   NERS: R, S · nine/premise: c_famine L8a/L8b · owner `engine/season/loop/witness.py` · layer 2; 04 §C.6 witness · fix: REUSE: deposit a cohort's person.died to governors_of its settlement (the shortfall route) · est 5 (G) · carrier: none · grade RAN
23. **COMBAT-023** — A duel settles no dispute: holds_dispute stays True 10/10 whoever won; ED-IN-0336 ('a martial means to resolve') unbuilt  
   NERS: N, R, S · nine/premise: ED-IN-0336 (feud L10) · owner `engine/season/queries/person_q.py` · layer 2; 04 §A.2 queries/person_q row (PersonInterior only) · fix: REUSE: on Wounded/Felled bands append B28.05's forgiveness mark for both parties · est 8 (G) · carrier: B28.05 · grade RAN · needs_jordan
24. **GOVERN-048** [merged: WAR-009] — war_fields filters targets by the seat's purview: the declarer and any foreign power get no targets while the declared-u  
   NERS: R, S · nine/premise: G5.XA/OW (strife) · owner `engine/season/queries/world_q.py` · layer 2; 04 queries/ · fix: CLOSE: drop the purview conjunct for the parties' muster seats in war_fields · est 3 (U) · carrier: none · grade RAN
25. **GOVERN-047** [merged: WAR-052] — seize needs the seat's lawful purview, so a rebel can win a field and occupy a town but can never take title  
   NERS: R · nine/premise: G5.SZ (strife); ED-IN-0316 · owner `engine/season/verb_table.yaml` · layer 2 · fix: CLOSE: one basis reader purview_or_occupation for seize/requisition · est 10 (U) · carrier: B23.04, B23.04 · grade RAN
26. **WAR-050** — The defender cannot end a war: only the attacker's commit holds it, a peace offer needs an in-person hand-over  
   NERS: R, S · nine/premise: war L13 · owner `engine/season/loop/effects_information.py` · layer 2 · fix: NEW: value release by ratio / the peace covenant, delivered like dispatch (BS-4(e)) · est 5 (G) · carrier: B23.16 · grade RAN · needs_jordan
27. **EMERGENCE-040** — Horizon: per-season CPU rises x7-12 (24 -> 198/246/162 s by s10), RSS to 358-377 MB; soak grade_cost FAILS 2.96-3.29  
   NERS: E, S (cost) · nine/premise: HZ-1 (soak grade_cost fails) · owner `engine/season/epistemic.py` · layer 2 · fix: profile one late season before any edit (not run) · est None (G) · carrier: none · grade RAN
28. **CHOOSER-042** [merged: GOVERN-057, SWITCHES-047] — budget keeps an office-bonus term that 04 §A.3 row 15 refuses; the King's budget is 14 against 5 releasable laps  
   NERS: E, S · nine/premise: Layer-1 conformance (04 §A.3 row 15) · owner `engine/season/decision/budget.py` · layer 2 vs 1 (CONVENTION; the CODE moves, not the spec) · fix: CUT: delete the office-bonus term (B43.01); the measured price is -24% of acts (Jordan sees the price) · est -3 (G) · carrier: B43.01 · grade RAN · needs_jordan
29. **SWITCHES-115** [merged: SWITCHES-050, SWITCHES-064, SWITCHES-105, ECONOMY-050] — 12 of 71 B98 BUILD flips target settings absent at HEAD; the plan calls them one-value edits (SWITCHES-115 lists the 12)  
   NERS: N, R (plan) · nine/premise: B98 BUILD rows · owner `workplans/valoria_master_workplan_v12_part44.md` · layer 2 · fix: CLOSE (plan): mark the 12 flips as waiting on the positions that build their keys · est None (G) · carrier: B98.47, B98.54, B98.55, B98.56, B98.61 (+10) · grade GREP
30. **SWITCHES-093** [merged: ECONOMY-006, ECONOMY-007, ECONOMY-008, ECONOMY-009] — B98.25/.27/.29/.31 judge at two seasons and ship nothing: no shortage before s3 (.29/.31), no journey (.25/.27)  
   NERS: R (plan) · nine/premise: B98.25/.27/.29/.31 · owner `workplans/valoria_master_workplan_v12_part44_cont.md` · layer 2 · fix: CLOSE (plan): judge at the horizon the source needs, or on the scarce fixture · est None (G) · carrier: B98.25, B98.27, B98.29, B98.31, B44.05 · grade RAN

## 3. needs_jordan rows, grouped (84 merged rows; each in exactly one group)

### Layer-1 ratifications (13)
- CHOOSER-028 [DEAD, OPEN] The Sensation channel computes standing every deliberation and no term reads it
- HYGIENE-048 [DEAD, OPEN] The Sensation channel (loop/deliberate.sense -> Sensation(standing)) is computed every deliberation and read by no choos
- GOVERN-055 [MISOWNED, OPEN] rival_precedence ships draw for seats, Records and larders; 04 §C.4, row 36 and F.26 license a keyed draw only for the p
- SWITCHES-046 [DEAD, OPEN] rival_precedence 'draw': no rivalry group forms in 91 draw calls over 10 runs, so draw vs hash is a no-op in play
- PLAN-039 [HOLDS, OPEN] ED-IN-0405 (2) (rival_precedence ships draw; two calls) stays needs_jordan: survives all five ladder steps
- SOCIAL-030 [MISOWNED, OPEN] Three recorded Layer-1 deviations of the fieldwork seam (Findings not Margin, driver store, pair return) stay unmade
- SEAMS-009 [DEAD, OPEN] 04 §A.2 names ConveningCondition as calendar state; the code has no such carrier and the matrix row names an unused key
- PLAN-145 [MISOWNED, OPEN] B26.15 steps 4-5 add a sixth witness channel against the five channels of architecture/meta/04_CODE_ARCHITECTURE.md:826-
- HYGIENE-046 [DEAD, OPEN] Rung.dates, Rung.sites and Rung.records have no readers or writers; 04 B.3 still declares them
- HYGIENE-047 [MISOWNED, OPEN] 04 B.2 still spells Person.axis_count[axis], which write_matrix retired (IN-08 H3) with no carrier, producer or reader
- COMBAT-034 [UNREACHED, OPEN] Fighting identity never reaches a season fight: traditions, techniques, axes, dispositions are empty in 20 of 20 records
- CHOOSER-042 [MISOWNED, OPEN] budget keeps an office-bonus term that 04 §A.3 row 15 refuses; the King's budget is 14 against 5 releasable laps
- CHOOSER-029 [DEAD, OPEN] View.claim_ids (view_ids) is written for every question and read by no term or formation

### Content values (numbers, cells, cast) (43)
- WAR-001 [DEFECT, OPEN] Every muster-holder dislikes some rival, but none of 28 such pairs can reach a rival town: the motive is unreachable
- WAR-006 [DEFECT, OPEN] A war on the landed factions meets no defender: every march is Unopposed, so no field is fought and field switches idle
- WAR-055 [GAP, OPEN] The Royal Marshal's and Guard Captain's seats cannot reach the realm's war targets: only the King's purview can wage it
- GOVERN-052 [GAP, OPEN] The insurgent seat off_restoration_leader grants [issue] only: its holder can never march, raze, arrest, declare or recr
- EMERGENCE-112 [GAP, OPEN] Plan will not fix: how often wars start is content (B45.01 cells held, B98 dials); declare/march/retain may stay att 0
- WAR-041 [DEFECT, OPEN] Combined arms are no better than one arm and cavalry beats heavy infantry 14/1/3 at ~0% loss (J-19's question)
- COMBAT-013 [DEFECT, OPEN] Kit choice is unbalanced: heavy armour and reach weapons dominate (heavy 96% vs none; spear .84 vs arming .42)
- COMBAT-041 [GAP, OPEN] A person's kit is fixed at build: no site yield produces any arms_* or harness_* kind, so nothing in play re-arms anyone
- SWITCHES-077 [UNREACHED, OPEN] regrow_seasons 1 or 2 is runaway (+38% realm population in a season); only 4 or 8 (Jordan's), with per_head+famine+mend
- ECONOMY-012 [DEAD, OPEN] regrow_seasons ships 0: no births, population only falls and nothing recovers from any loss
- ECONOMY-015 [DEAD, OPEN] season_terms ship 1.0 on every multiplier: winter == summer (200 seeds x 4 seasons); the year is a label
- SWITCHES-073 [UNREACHED, OPEN] season_terms winter yield .25, want 1.5, illness 2.0 [Jordan's; ship with hunger set]: alone kills 9 of 12 thin towns
- ECONOMY-021 [DEAD, OPEN] Dwelling and garrison wear ship 0: houses and walls last forever; nothing reads a dwelling's condition
- ECONOMY-053 [DEFECT, OPEN] A realm settlement's whole population is two heads (weights 2 x39 + 4 = 82 for 38 settlements): a famine kills '2'
- EMERGENCE-121 [DEFECT, OPEN] Horizon: the population collapses to a floor (-29% to -34%, 12-13 of 38 settlements emptied, never repopulated)
- ECONOMY-018 [DEAD, OPEN] Natural death is off: age_step and illness_rate ship 0, named people are immortal, no no-act vacancy source
- SWITCHES-097 [UNREACHED, OPEN] notice_arm on at notice_ob plain [SWITCH-ON; magnitude Jordan's]: bystanders miss 56-60% of non-public deeds
- SOCIAL-027 [UNREACHED, OPEN] notice_arm ships off, so the main source of leads (a bystander noticing a deed) is dark
- SWITCHES-112 [HOLDS, OPEN] Social ship-set A (B + notice_arm plain): knowledge halves; seed 0 loses the duel loop and six verbs, seed 1 loses none
- SWITCHES-099 [UNREACHED, OPEN] npc_decider_roles += social_contest.proceeding [KEEP-OFF]: NPCs concede by lot until cells and CHOICE_RANGES rows exist
- SOCIAL-055 [ARBITRARY, OPEN] open_case derives no arrangement: every computed verdict is one oblige, four seasons' service for forgery or killing
- SOCIAL-065 [GAP, OPEN] Four of five punishing verbs (arrest, capture, pardon, interrogate) are uncelled: a witnessed arrest moves no regard
- EPISTEMIC-006 [UNREACHED, OPEN] No confidence is made or broken in computed play: shipped arm shows 0 broken confidences and 0 circle claims
- EPISTEMIC-011 [DEFECT, OPEN] heritage_regard is near-dead: nonzero on 2 of 365 known pairs (then 10.0), moves 0 of 86 tops; 2 of 5 heritages mapped
- COMBAT-028 [DEFECT, OPEN] A yield is valued 0 on all seven axes as a deed, so no regard, standing or grievance reader values a man giving way
- SWITCHES-069 [UNREACHED, OPEN] Duel stakes [SWITCH-ON-AFTER B28.06 + choices.stakes cells]: 5/5 challenge Records carry stakes None
- SWITCHES-060 [HOLDS, OPEN] field_walls_dr 3 + garrison grading [SWITCH-ON, keep 3]: halves attacker wins at even force; dr >= 6 only zeroes losses
- SWITCHES-061 [HOLDS, OPEN] field_morale_loyalty_gain 0.4/1 [KEEP-OFF]: double-counts the stance row while loyalty_toward_creed is True
- SWITCHES-072 [HOLDS, OPEN] Military ship-set measured: revert REALM_SWEEP, keep the rest; 'everything on' gives one war, 0 battles, 0 deaths
- SWITCHES-084 [HOLDS, OPEN] granary_seasons 4 [KEEP]: sets the famine date (cliff at seasons 3-5); H-527's control arm 0 cannot run on the shipped r
- SWITCHES-063 [UNREACHED, OPEN] Rival-creed seed opens declare's formation (81->282) and one war at seed 1; declare never top [AFTER the declare term]
- SWITCHES-044 [UNREACHED, OPEN] turmoil_violence_relief_on, turmoil_vassal_war_on, nation_functions_on: Turmoil never rises in any run, so none can fire
- SWITCHES-054 [DEAD, OPEN] Standing order retreat_at 0.5/0.25 never fires: sides rout at 15-30% losses, before any unit is down to half
- SWITCHES-068 [UNREACHED, OPEN] field_casualty_model scaled_by_degree: not judged at season scale, read by nothing in 0 fields
- SWITCHES-103 [UNREACHED, OPEN] Argument-topic reader bears = {} [SWITCH-ON-AFTER world_q.matter_bears]: consumer live, bound ~15% of verdicts (s0)
- SWITCHES-030 [PLAN-DEFECT, OPEN] B98.09's gate (median computed regard half >= 0.5) fails at every seed under every set: 0.25-0.37
- SWITCHES-059 [DEFECT, OPEN] field_provisioning True via REALM_SWEEP [revert]: the levy stops setting force size; harmful once a field is fought
- WAR-010 [DEFECT, OPEN] At the shipped setting the King fields 0 troops: his seat rung r_valoria holds no grain
- EMERGENCE-021 [DEFECT, OPEN] The 8 v 8 field cap is each side's own rung store over the ration (80 // 10), not a shared treasury; K1's cause is false
- WAR-012 [DEFECT, OPEN] One field empties both territory treasuries and the next march between them is refused 0 v 0 (one-shot budget)
- WAR-013 [DEFECT, OPEN] 33 of 38 settlements are defended by crash-floor phantoms: their treasury holds no grain, so 1 troop a man
- COMBAT-046 [DEFECT, OPEN] The whole elastic range returns each season (ELASTIC_RETURN_PER_SEASON = ELASTIC_RANGE = 6): cost bites only in-season
- COMBAT-051 [DEFECT, OPEN] The d10 integer sampler and the one continuous sampler deal different odds at the same (pool, Ob): up to 0.085 in a band

### Design calls (28)
- CHOOSER-002 [CONFLICT, OPEN] Is a new score term licensed? Plan text says no seventh term; the evaluation briefs say Jordan overrode C3-L10
- EMERGENCE-111 [GAP, OPEN] Plan will not fix: 'no score term is added': a formed, outranked verb stays unattempted if B43.04 (d)/B44.05 fail
- EMERGENCE-125 [GAP, OPEN] Stake-term emulation (o1 X1): K=8 without grievance occasions makes governance turn over unattended (0 -> 2/6/3 opened)
- CHOOSER-015 [ARBITRARY, OPEN] march and declare are scored on no input the war supplies: all march targets tie at one score
- WAR-004 [DEFECT, OPEN] A planted motive plus a heard creed still leaves declare unchosen: it forms 10x and ranks 1550 of 1574 (score -0.115)
- WAR-005 [DEFECT, OPEN] A +2 war term lifts march from 0.047 to 1.886 and it is still never top; only +20 makes march win a deliberation
- SWITCHES-062 [UNREACHED, OPEN] The march decision gates every field switch: a +20 scratch term gives 6 executed marches, all Unopposed, 0 fields
- GOVERN-042 [DEFECT, OPEN] A plot has no terminal: plot is not a violence context, so a plot's target never draws fight from his plotters and plots
- COMBAT-018 [GAP, OPEN] The premise's entry act is absent: no verb insults or humiliates, and 'answer with words' is court speech
- COMBAT-023 [DEFECT, OPEN] A duel settles no dispute: holds_dispute stays True 10/10 whoever won; ED-IN-0336 ('a martial means to resolve') unbuilt
- COMBAT-031 [DEFECT, OPEN] Kin and friends take up no quarrel: bond:kin is read by nothing; a stranger in the room avenges exactly as a kinsman
- COMBAT-042 [DEFECT, OPEN] No score term reads an actor's Thread creed: 4 sensitive persons offered thread_read 4/4, chose it 0 of 8 person-seasons
- COMBAT-048 [GAP, OPEN] B35 as written has no temporal-dimension effect (P-01/P-11/P-14): Temporal Disjunction has no carrier and no schedule
- COMBAT-049 [PLAN-DEFECT, OPEN] B35.03 swaps a uniform Leap charge for a uniform zero: the Leap stays uniformly risky whatever environment/type (P-15)
- SOCIAL-057 [CONFLICT, OPEN] pardon cannot lift a computed sentence: the imposed oblige is outside its domain, recorded as ruled in code (D-5, A-37)
- SOCIAL-063 [GAP, OPEN] Theft has no verb: seize is a seat's act (remit:issue) and grep for steal/theft finds nothing
- EMERGENCE-069 [GAP, OPEN] FAMINE: theft and rising are ASSERTED: no theft verb, stability read by nothing in the loop, no rising act for a cohort
- WAR-050 [DEFECT, OPEN] The defender cannot end a war: only the attacker's commit holds it, a peace offer needs an in-person hand-over
- WAR-053 [GAP, OPEN] No owner for tribute, ransom, indemnity or treaty terms: a war ends with no terms (code grep: 0 hits)
- SEAMS-030 [GAP, OPEN] endings_near and endings_reached are read only by the season report and instruments: no NPC reacts to a near ending
- CHOOSER-057 [PLAN-DEFECT, NARROWED] ED-FA-0056 (i) had no carrier; B45.01 now re-reads declare/march/retain, which adds a reading and cannot move R-05.b
- EMERGENCE-057 [GAP, OPEN] WAR build specs BS-1..BS-7 -> digests: WAR (creed, opinion_of, treasury, casualties, peace), CHOOSER (war term), Jordan
- EMERGENCE-063 [GAP, OPEN] SUCCESSION build specs BS-1..BS-6 -> digests: stake term (CHOOSER), B38.61, B37.10 data, B32.07/.14, H-80, grudge
- EMERGENCE-071 [GAP, OPEN] FAMINE build specs BS-1..BS-9 -> digests: ECONOMY (data, transfer, requisition), CHOOSER (need), GOVERN, EPISTEMIC
- EMERGENCE-077 [GAP, OPEN] FEUD build specs BS-1..BS-8 -> digests: COMBAT (deposit, seen, risk, spent, settle, yield, kin, grounds); insult: Jordan
- EMERGENCE-082 [GAP, OPEN] JUSTICE build specs BS-1..BS-9 -> digests: SOCIAL (formation, accuse, warrant, interrogate, evidence, pardon, memory)
- PLAN-040 [HOLDS, SUPERSEDED] PR #661 held-back list (ED-1094): ED-IN-0405 (2), cell VALUES of declare/march/retain, J-03/J-07/J-10, B98 split, one-ba
- PLAN-070 [PLAN-DEFECT, NARROWED] Critical-path tail is width 1 for the last ~90 h (B38->B39->B40->B98->B99); B98 alone 42.5 h; B39a split moves B40 besid

## 4. Layer-1 amendments (Jordan ratifies)

- **CHOOSER-028 / HYGIENE-048** — 04:455 and :171 name Sensation(standing) as a decision/ input; deliberate.py:416 builds it, no term reads it (choose.py:1056). Amend 04 to retire the channel, or give it a reader (Layer 2). Owner split recorded (D-31).
- **GOVERN-055 (+SWITCHES-046, PLAN-039)** — rival_precedence ships 'draw' for seats, Records and larders; 04 §C.4 :662, PART D row 36 :1065, F.26 :1227 license a keyed draw only for the person case. A no-op in play today (SWITCHES-046). ED-IN-0405 (2) is held for Jordan.
- **SOCIAL-030** — three recorded Layer-1 deviations of the fieldwork seam (Findings not Margin, driver store, pair return) stay unmade: amend 04 or move the code.
- **SEAMS-009** — 04 §A.2 names ConveningCondition as calendar state; no carrier exists and the matrix row names an unused key.
- **PLAN-145** — B26.15 steps 4-5 add a sixth witness channel against 04's five (04_CODE_ARCHITECTURE.md:826-): ratify or re-route the plan.
- **HYGIENE-046** — 04 §B.3 declares Rung.dates, Rung.sites, Rung.records; no reader or writer exists.
- **HYGIENE-047** — 04 §B.2 still spells Person.axis_count[axis], retired by write_matrix (IN-08 H3).
- **COMBAT-034 (conditional)** — carrying fighting identity into a season fight needs a new Person field: a §B.2 type change.
- **Not amendments (recorded so they are not raised as such)** — CHOOSER-003 (adjudicated: 04 bounds no score-term count); CHOOSER-042 (04 refuses the office bonus: the CODE moves); SEAMS-008 (name the two root files at their sites: CONVENTION); SEAMS-020 (04 §B.9's Act tuple has none of the dead fields); CHOOSER-052 (KILLED: feeding a term from world_q breaches AX-2).

## 5. Known gaps in coverage, and what has not been examined

- **ECONOMY read c_famine's header only.** The famine chain's links L8a/L8b (deaths known to nobody; neglect leaves no trace), theft and rising, and its build specs BS-7/8/9 are carried only in EMERGENCE-067, -068, -069, -071 (c_famine is cited by 2 ECONOMY rows, 11 EMERGENCE rows). The ECONOMY category has no row of its own for neglect or tax-raises-regard.
- **g10 (horizon) landed PARTLY.** 24 rows cite g10.md (23 EMERGENCE). Its R5 control reading is unwritten (EMERGENCE-037); one figure in it was wrong and is adjudicated here (EMERGENCE-123: the spine plays filled 2 of 6, not 'succession 0 of 3'). Re-digest g10.md if it has grown.
- **X-agent realm runs were killed under load.** The economy ship-set at realm scale is not measured (SWITCHES-092); regrow's realm figure is one season of a killed run (SWITCHES-077 [PARTIAL]); lattice_coupling/wound untested (SWITCHES-080); said_choices not run (SWITCHES-110 [CLAIM]); no run combines the five groups' ship-sets (SWITCHES-117); 34 of 72 B98 BUILD ids have no activation row (SWITCHES-116).
- **One-seed and short-horizon limits.** Most chain verdicts (c_war, c_succ, c_feud, c_justice, c_famine) are seed 0 and 1-4 seasons; horizon checks changed 5 of 12 Part 1 verdicts (g10 HZ-3). Three CONFLICT rows stay OPEN for want of a run (EPISTEMIC-024, COMBAT-024, EMERGENCE-046), plus D-07 and the seed-1 half of D-20.
- **Uncarried hole rows not digested one by one.** x_gaps.md lists 359 hole_register ids that no workplan names; the register holds them as one aggregate row (PLAN-136). Their individual consequence is unexamined.
- **x_plan.md / x_body.md (each ~0.5 MB, measured @ f22bdda1f) were not a digester source;** only PLAN rows cite them. Anything they hold beyond the x1-x5 tables is unexamined here.
- **Commit drift.** Source runs span 744ff2a92, f22bdda1f, a676f9e17, 2d205a843, 2aded4cdb; several sources state engine/ and modules/ unchanged since 744ff2a92. Adjudication greps here ran on HEAD 260675b59. A finding whose cite moved since is not re-checked unless listed in CONFLICTS.md.
- **Not examined at all by any source:** the Godot port and valoria-game repo (out of scope); presentation/UI; campaign-level balance (no live instrument: CLAUDE.md §7); save/resume beyond H-550 (GOVERN-037); performance beyond the one CPU-growth reading (EMERGENCE-040, unprofiled); canon P-01..P-15 compliance except where a row cites a P-id (no canon-guard pass in the inputs); proposals/ beyond the few cited (B15.14's design, U3_JORDAN_CALLS).
- **Side effect to know:** digest/validate_findings.py globs digest/*.jsonl, so it now also reads MERGED.jsonl and reports a duplicate id for every merged row. The category files themselves are unchanged; check them with MERGED.jsonl moved aside, or use validate_merged.py for the merged register.
