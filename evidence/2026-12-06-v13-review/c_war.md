# C-WAR — flagship chain premise check: WAR

Agent C-WAR. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_war/.
Method: premise-check SKILL (STEP 0 → 7), O written below BEFORE opening notes or code for this chain.
Status: IN PROGRESS — written incrementally.

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"A ruler with a grievance and the means declares war on a rival realm or faction;
his vassals and allies answer the call; armies muster, march, and fight; the war ends in peace, conquest or ruin, and the people
involved remember it."*
Scope: SLICE named by the caller — entry link = the ruler weighing war; exit link = the memory of the war. Season-loop scale
(engine/season) and module scale (modules/mass_battle) reported separately where they differ.

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| L1 | MOTIVE: something in the world gives a ruler a reason to want war (a grievance, ambition, threat, insult, enmity of creed, an opening) | — |
| L2 | KNOWLEDGE: the ruler knows who the rival is, where it is, roughly how strong, what it believes | — |
| L3 | MEANS: the ruler holds what war needs (men, food, coin) and the weighing compares his means with the rival's | L2 |
| L4 | DECISION: the ruler's decision layer weighs war against other options and forms "declare war" when motive × means is high | L1 L3 |
| L5 | DECLARATION: declaring is one act, authored and timed, that creates a war state between two named bodies, visible to all | L4 |
| L6 | TARGET: the war has an object (a seat, a territory, a claim) that the targeting reads from grievance/opinion | L5 |
| L7 | CALL TO ARMS: vassals and allies are summoned; each answers or refuses; refusal costs | L5 |
| L8 | MUSTER: armies are raised from the people and stores (levy), proportional to what the side holds | L7 |
| L9 | MARCH: an army moves toward the enemy, taking time | L8 |
| L10 | SUPPLY: each side feeds its army from its own stores; a bigger army eats more; hunger weakens or scatters it | L8 |
| L11 | BATTLE: armies meet; strength, command, terrain and walls decide; either may win | L9 L10 |
| L12 | RETURN: the battle's result changes the realm — the dead leave the population, the loser loses ground/stores/prisoners/morale | L11 |
| L13 | ENDING: the war ends in peace (a treaty), conquest (seats change hands) or ruin (the beaten realm collapses, its ruler dies or is replaced) | L12 |
| L14 | MEMORY: the people involved remember — regard toward the victor moves, revenge is wanted, vassals of the loser may defect | L12 L13 |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| L1 | E4: a ruler wronged (a raid, a killed kinsman, a seized seat, an insult, a rival creed) wants war MORE than one not wronged; E9: no grievance + no ambition → no war; E12: a world with no player still produces wars over time [GENRE: CK/EU-style AI rulers declare wars] |
| L2 | E3: the rival is a definite body the ruler can name; he can see its location and an estimate of its strength; creed known if public. E9: an unknown rival cannot be targeted |
| L3 | E4: stronger relative means → more willing; E9: a ruler with no army or no food does not declare (or does so recklessly, with a visible cost) |
| L4 | E2/E4: the decision layer OFFERS "declare war" to a ruler with motive + means; weighs it; picks it sometimes. FORMS > 0 in a realm with grievances |
| L5 | E1: only a ruler (holder of the realm's head seat) may declare; others refused visibly. E2: one event, author, time, target. E4: creates a persistent "at war" relation; E7: lasts until peace |
| L6 | E3: the target is a rival body/seat/territory, not a document or a person's speech; chosen by grievance or opinion (worst-regarded rival first) |
| L7 | E3: "his vassals and allies" = every holder sworn to him + bodies allied to him; E5: each may refuse; refusing costs (oath broken, regard falls); E2 each answer is an act |
| L8 | E4/E8: levy size ∝ population/holdings; bodies leave work (population/production falls while under arms); E9: no people → no army |
| L9 | E6: takes time (a season or more); E2: an army is somewhere en route; can be intercepted |
| L10 | E8: each side's own stores pay; E4: bigger army eats more; E9: zero food → attrition/desertion, not a bigger army |
| L11 | E4: more/better troops win more often; E12 mirror ~50/50; terrain/walls favour defender; command matters |
| L12 | E8: the dead are removed from the population/levy; E4: bigger victory → bigger change; the loser loses something (seat, ground, stores); E10 the record names the winner |
| L13 | E6/E7: a war ends: peace treaty (an act, with terms: tribute, ceded seats), conquest (target seat passes to victor), ruin (loser's ruler killed/captured → succession); E12: no war state without an exit |
| L14 | E4: those who lost kin/ground regard the victor worse; that regard is READ by later decisions (revenge war, defection of the loser's vassals to the victor or to rivals) |

## STEP 2b — THE NOTES IN AGGREGATE (N), read after O
Sources (opened this session): `verb_table.yaml` rows `declare`, `march`, `seize`, `raze`, `surrender`, `covenant`, `release`, `retain`,
`recruit`, `capture`, `dispatch`, `convene`, `forgive` (eligibility/notes/writes/emits); docstrings of `queries/world_q.py::war_targets`,
`grievance_creeds`, `war_fields`, `at_war`, `side_in`, `propositions_heard`, `opinion_of`, `mustered`, `seat_people_at`;
`loop/sides.py::sides_of`; `loop/effects_information.py::_eff_declare`; `loop/effects_combat.py::_eff_march` (casualty block);
`loop/effects_governance.py::_eff_dispatch`; hole rows H-175, H-233, H-295, H-342, H-620, H-232, H-241, H-256; prior evidence
o6.md (O6-01..31), g7.md (SU/WB/OUT/SI), o2.md (A1, B16), x_registers.md (aperture 4 0, strife).
N says, in plain words:
- MOTIVE/KNOWLEDGE: a seated muster-holder may declare only on a rival creed he has HEARD from another (`propositions_heard`, "`()` for
  everyone at build") and READS BELOW INDIFFERENCE (`war_targets`), or on the faction of a man who WOUNDED someone he judges
  (`grievance_creeds`; "a killing raises nothing", H-209). No other occasion (ambition, threat, insult, opportunity) is named.
- DECISION: `declare` carries `regard_sign -1` ("a grudge toward the creed raises the act"); seven authored [ASSUMPTION] cells; no term
  values winning, odds, prize or strength (O6-21/22; ED-FA-0056(B), C3-L10 — both overridden by Jordan's licence for a new term).
- DECLARATION: "a war is a `WAR` Proposition plus `commit` edges owned by their subjects ... NEVER a stored flag" (D-48); only a
  `declare` opens one; refused for a seat with no faction, own faction, no rostered faction, already at war, actor not a wager.
- TARGETS: `war_fields` = the other party's settlements the declaring seat's purview reaches; a claimed-territory war targets the claim.
- CALL TO ARMS: no summons verb. The army is "the seat's PEOPLE at the marcher's settlement: its faction's members and the seat's sworn
  men present" (`seat_people_at`, B21.79: "Retainers fight; a vassal's oath yields men"). A man elsewhere comes only if `dispatch`ed
  ("an order deposited, not a man moved ... `comply` relocates him"). Allies: a `covenant` whose terms are the WAR, held by the ally,
  gives him a side (`side_in`, B21b.14); with his own `commit`, his seat's purview gives him targets.
- MUSTER/SUPPLY: each side bounded by `min(Σweight, treasury grain // ration)` from its own rung (LF-2/LF-3; g7 SU, O6-01).
- MARCH: one act, resolved at once (no journey time); a won/unopposed march moves the army (`_relocate`), a lost one stays (#453 R-7).
- BATTLE: `resolve_field` (module) — morale from stance rows, commander record (obey arm off), terrain, walls.
- RETURN: losers' and winners' `body` by part share, floored at 1 (DELIBERATE: "a wound cannot kill"); each loser gets a stance row
  toward the winning FACTION (`field_grudge_weight`) and one toward his own faction (morale); title never moves by battle ("presence,
  never title", R-6) — only by a later `seize`; captives "not wired" (B19.60 counts them as the loser's loss).
- ENDING: "Peace is still the commit's own release" (`at_war`); the war ends when no seated wager of either party is committed.
  "The same instrument held by an enemy committer is a peace offer ... his `release` is his own act" (`side_in`). `surrender` yields a
  settlement under siege only (`surrender.refused` otherwise); `besiege` is withheld from `march_postures` (g7 SI). No tribute, ransom,
  indemnity or treaty-terms writer is named anywhere (grep `tribute|ransom|indemn` in engine/season .py: 0 code hits).
- MEMORY: the field's grudge row names the winning faction, not the victor (H-342, NAME); `forgive` removes it; `opinion_of` is computed
  from pursuit, affiliation and regard of the faction's head and ledger-named members — a row on the faction id is not among its inputs
  (O6-16). `joinable` (defection) and `war_targets` (revenge) read `opinion_of`.
Disagreements inside N: `_fed`'s "ONE TREASURY FOR BOTH SIDES" vs per-side treasuries — settled per side by g7/O6 runs. `test_dispatch_sends`
says "no `dispatch` forms in realm play"; W0 below counts 6 formed — the later observation stands (STALE-PROSE, test docstring only).

## STEP 3/4 — RUNS (all seed 0, `build_realm(0)` at HEAD 2d205a843; engine/ and modules/ unchanged since o6's 744ff2a92 (`git diff --stat` empty))
Scripts and stdout: /tmp/claude-0/s/820534643000/scratchpad/c_war/ (one output file per job).
- **W0** `w0.py` — shipped realm, one season, watch on 19 war/answer verbs (214 s; non-empty: 14 muster-seat rows, FORMS table). CONTROL for every season arm.
- **W1-plant** `w1.py plant` — the King given a grievance (one stance row, valence −10, on the Church head `p_npc_021`) and the Church creed
  heard (one claim, doer `p_npc_004`); one season, same watch (445 s).
- **W1-war** `w1.py war` — as plant + a hand-built `declare` (King, `off_king`, on `fac_church_of_solmund`) before the season; events appended
  to `w.log` but NOT witnessed (harness artefact: nobody learns of the war). **W1-warw** `w1.py warw` — same, the declare WITNESSED (82 persons
  then hold a claim on the WAR Proposition).
- **WALK** `walk.py <prov> <faction> <attacker weight>` — the chain by hand through the real fold (`test_march._fold_one`), three arms:
  `ship 0` (shipped provisioning), `off 0` (provisioning off, levy decides), `off 12` (provisioning off and the King's army weighed 12 each).
  Stages: motive/knowledge plants and a grievance sweep (−0.5..−25); declare + unseated-member N-control; war_fields + defenders; call-to-arms
  census; march ×2 (tapping `resolve_field`'s troops); snapshots (bodies, weights, treasuries, holder, stance, opinion); seize, raze,
  surrender, release; the defenders' memory gates (stance, opinion_of, war_targets with the victor's creed planted as heard, joinable).
- **CALL** `callarms.py p_npc_052` — after a MATTER barrier: declare; `dispatch` (King → his sworn Duke of Varfell, dest the King's origin
  `set_s_002`) → WITNESS → the Duke's `comply`; then `covenant` (terms = the WAR) → `give` (co-presence planted) → the Duke's `commit`.
- **ACC** `acc.py 0 3` — three seasons, no hand: per boundary, each muster-seat holder's heard rival creeds, rivals below indifference,
  war_targets; declares/marches/fields so far.
- **STATIC** (inline, in this transcript): settlements by holder faction and own-member presence; the 28 (holder, rival below indifference)
  pairs at build against settlements of that rival inside the holder's seat purview; seat purview/grants of the King, Marshal, Guard Captain.
- Re-confirmed from prior evidence by these runs: O6 S5 (march on war targets scores −0.114, never chosen) — W1-war reproduces −0.114 on the
  King's own war; O6 S7/g7 RUN 2 (one field empties the defender's treasury) — WALK ship: terr_T9 80 → 20 → 0.

## STEP 5 — LINK TABLE (season scale; module scale noted at L11)
Depth key: EX = EXECUTES (hand-built act), FO = FORMS (offered by the decision layer), FI = FIRES (seeded season, no hand).

| # | link | ordinary reading (O) | notes (N) | code owner (call site) | RUN (command · seed · seasons · control · observed) | verdict · cause | genre surprise |
|---|---|---|---|---|---|---|---|
| L1 | MOTIVE | a wronged ruler wants war; grievance, ambition, threat, insult, creed enmity or opening each can move him | two occasions only: a heard rival creed read below indifference (`war_targets`), a wound's doer (`grievance_creeds`); killings raise nothing (H-209) | `queries/world_q.py::war_targets` gate `opinion_of(...) < INDIFFERENCE` (:4192), spliced in `questions_for` (:6377); `grievance_creeds` (:6382) | STATIC seed 0 tick 0: 14/14 muster-holders read ≥1 rival below indifference — 28 pairs (Guilds 13, Altonia 7, Restoration 6, Church 2) — and **0 of 28 has a settlement of that rival in the holder's seat purview**; the landed rivals (Hafenmark 10, Varfell 10 of 38 settlements) are liked by every holder. WALK grievance sweep (one stance row on the Church head): −3 → opinion 0.325→0.205; −8 → 0.005; **−10 first crosses (−0.075)**; ~0.04 opinion per stance unit. ACC after season 1: 0/14 holders with war_targets. Ambition/threat/insult/opportunity: no owner (searched `war_targets`, `grievance_creeds`, `claim_creeds`, score terms) | **DEPARTS · COMPOSITION** at FO: the motive exists and points only at rivals that cannot be reached; ASSERTED for ambition/opportunity [GENRE] | Y |
| L2 | KNOWLEDGE | he knows his rivals, where they are, roughly how strong, what they believe | creeds known only by hearing (`propositions_heard`: "`()` for everyone at build"); no strength estimate read by any NPC (O6-12) | `world_q.propositions_heard` (:5119-5146); `seam/wrappers/mass_battle.py::field_estimate` (player-only) | W0/STATIC tick 0: heard rival creeds 0/14. ACC season 1: 11/14 have heard ≥1 rival creed — all of factions they like (Valorsmark, Hafenmark, Löwenritter); 0 of a disliked faction. Strength: `believed_chance(march, …)` None (O6 S5, not re-run) | **DEPARTS · BEHAVIOUR** at build (nobody knows a neighbour's creed); NARROWED after 1 season (knows the wrong ones) | Y |
| L3 | MEANS weighed | stronger relative means → more willing; no army/food → no war (or a reckless one with a visible cost) | no term reads force, odds, stores (O6-21, ED-FA-0056(B)) | `decision/choose.py::score_terms` (:576-634) — six terms, none reads means | W1-plant: the King's declare terms = (pursuit −0.115, stance −0.0, fit/aim/risk/duty 0); WALK ship: the same King fields **0 troops** (his seat's rung `r_valoria` holds no grain) — the decision cannot see it | **ASSERTED** (no owner in the decision) | Y |
| L4 | DECISION to declare | offered to a ruler with motive + means, weighed, sometimes taken | `regard_sign −1` on declare; seven [ASSUMPTION] cells | `choose.py::score_terms`; formation by `war_targets` | W0 (no plant): declare FO 81 (11 persons), best 0.443, rank 0 never; FI 0. W1-plant (motive −10 + creed heard): **declare on the Church FORMS 10× for the King, best −0.115, rank 1550/1574**, top 10.0 (`argue` own creed); the planted grievance enters the gate only (stance on the creed id is 0; the grudge is on the head); FI 0. aperture 4 0 (x_registers, not re-run): 0 `war.declared` in 4 seasons; ACC season 1: 0 | **INERT · BEHAVIOUR** at FO (offered, valued below 98% of the slate) | Y |
| L5 | DECLARATION | one act by the ruler only, timed, visible; opens a lasting war state | WAR Proposition + declarer's commit; never a flag; refused for non-wagers | `loop/effects_information.py::_eff_declare` (:1494-1520); `world_q.at_war` (:5380) | WALK: King `off_king` → Church: `war.declared`, `at_war` True; N-control unseated member via `off_king`: `declare.refused`. W1-warw: witnessed, 82 persons hold a claim on the WAR | **FOLLOWS** at EX (keyed refusal visible) | N |
| L6 | TARGETS | the rival's places he can reach; a war gives an object | `war_fields`: enemy settlements the seat's purview reaches | `world_q.war_fields` (:4211), spliced `questions_for` (:6384) | WALK: King v Church → (`set_s_036`), 6 defenders present. probe: King v Hafenmark → 10 settlements, **0 defenders in any** (all 4 Hafenmark members live in Valorsmark-held towns); STATIC: Hafenmark and Varfell hold 20/38 settlements with none of their own members present. Only the King's seat reaches the target: the Royal Marshal (`terr_T1`) and Guard Captain have `war_fields` () — their seats' purview does not reach `set_s_036` | **FOLLOWS** at EX/FO; **EDGE**: a war on the two largest landed factions is an unopposed walk-in everywhere; WORD/content: the Royal Marshal cannot be offered the realm's war [GENRE] | Y (walk-in) |
| L7 | CALL TO ARMS | his vassals and allies are summoned; each answers or refuses; refusal costs | no summons verb; army = faction members + sworn men PRESENT at the marcher's settlement; a man elsewhere comes only if `dispatch`ed and he `comply`s; an ally holds a `covenant` on the war (`side_in`) | `loop/sides.py::sides_of` (:150-160) → `world_q.seat_people_at` (:2801); `loop/effects_governance.py::_eff_dispatch` (:45); `effects_migration.py::_eff_comply` (:82); `world_q.side_in` (:5420) | WALK: King's army = [King, `cohort_guard_off_king`] (Σweight 5); his 3 sworn lords (Duchess of Hafenmark, Duke of Varfell, Grand Master) are elsewhere and do not come; commits to the WAR: the King only. CALL (EX): dispatch → WITNESS → the Duke learns it → `comply` (`compliance.given`, `travel.ordered`) → he stands at `set_s_002` and **is in the King's army** (3 claimants). Ally: covenant → `give` refused until co-presence planted → `record.given` → `side_in` = Valorsmark → commit → `war_fields` () (his purview does not reach). FO: W0 dispatch FO 6 best 0.24 never chosen; W1-war: dispatch FO 3 best 0.24 rank 66; commit to the WAR FO 0 (war not witnessed). **W1-warw (witnessed)**: the "rally" `commit` to the WAR FORMS 304 (rank 0 ×66, best 0.619) and **FIRES 16** — 15 settlement cohorts (incl. `cohort_set_s_016/017/024/025`, populations of HAFENMARK-held towns) and `p_npc_010`; none is a Valorsmark member or the King's sworn man present at `set_s_002`, so the King's army is unchanged (`seat_people_at` reads membership/oath + presence, not the commit) and none keeps the war alive (`at_war` counts seated wagers). `covenant` on the WAR FO 647, best 0.104, 0 resolved on the WAR; `dispatch` FO 1 (guard captain), never chosen; `retain` FO 0 | **EX FOLLOWS** (summons by dispatch+comply works); **INERT at FO** (nobody is summoned); the rally FIRES and is **INERT in effect** (a commit adds no man to an army); refusal cost: n/a (no summons offered) | Y |
| L8 | MUSTER | army ∝ the people and holdings raised; the levy leaves work | troops = min(Σweight, treasury grain // 10) per side (LF-2/LF-3) | `seam/wrappers/mass_battle.py::_fed` (:393), `_seat_treasury` (:350), `_defender_treasury` (:359); `modules/settlements/provision.py` | WALK ship: **troops fed (0, 6)** — the King's treasury (`r_valoria`) holds no grain → attacker at the crash floor; WALK off: (5, 6) = Σweight; off 12: (24, 6). g7 RUN 1 / O6 S1 (not re-run): 8 v 8 cap from 80 grain on both territory treasuries | **DEPARTS · COMPOSITION/EDGE** on the ordinary path: the realm's ruler fields nothing at the shipped setting; the levy binds only with provisioning off | Y |
| L9 | MARCH | takes time; the army is somewhere en route; can be met | one act resolved at once; Won/Unopposed relocates; Lost stays | `loop/effects_combat.py::_eff_march` (:600-880), `_relocate` | WALK off 12: `march.declared`, `field.won`, `army.arrived` in one fold; the second march leaves from `set_s_036` (the army now lives there: 25 troops, the Lord Treasurer who lives at the cathedral joins). No intermediate position, no interception. W1-war: the King's march on `set_s_036` FO 10, best −0.114, rank 1543/1583 (O6-21 reproduced) | EX **DEPARTS · DELIBERATE** (instant march, R-7/#453; time is [GENRE]); **INERT at FO** | Y |
| L10 | SUPPLY | each side feeds its own army; bigger eats more; hunger weakens | per-side treasury debit (`_ration_debits`) | `effects_combat.py::_ration_debits` (:905), `_debit` | WALK ship: defender treasury `terr_T9` 80 → 20 → 0 over two fields (debit = fed troops × 10); attacker debited nothing (had nothing); the larders people eat from untouched (target stores identical before/after) | **DEPARTS · COMPOSITION** (one-shot authored budget; no hunger where anyone lives; O6-18 confirmed) | Y |
| L11 | BATTLE | numbers, command, terrain, walls decide; either may win | module `resolve_field`; commander arm off | `modules/mass_battle/massbattle.py::resolve_field` (:570-720) | WALK off: 5 v 6 → `field.lost` twice (rout, shares 927/986); off 12: 24 v 6 → `field.won` twice (998/989). Module scale (O6 M1, not re-run): 2v1 Won 45/60, 1v2 Lost 44/60; commander ≤2/150 | **FOLLOWS** at EX in direction (bigger wins); command DEAD (O6-05) | N (direction) |
| L12 | RETURN | dead leave the population; the loser loses ground, stores, men, morale; record names the winner | body by share, floor 1 ("a wound cannot kill"); stance rows on losers; title only by `seize`; captives not wired | `effects_combat.py::_eff_march` `_casualties` (:826-857) | WALK off 12, two won fields: persons 86 → 86; defenders' body 1000 → 947-996; **weights unchanged** (1 → 1; King's 12 → 12); holder unchanged until `seize`; each defender +2 stance rows (−1 toward Valorsmark each field); WALK ship: a "lost" field with 0 v 6 troops hurt nobody (shares 1000/1000) and still wrote the King's grudge rows | **DEPARTS · BEHAVIOUR** (casualties never reach the levy: O6-02 confirmed) + E10: a field nobody fought writes grudges | Y |
| L13 | ENDING | peace by treaty with terms; conquest moves seats; ruin collapses the loser (ruler dead/captured → succession) | peace = the committer's own release; enemy's covenant = a peace offer; `surrender` only under siege (posture withheld); conquest by `seize` after occupation | `world_q.at_war`; `effects_information.py::_eff_seize`/`_seize_rung` (:1185/:1223), `_eff_surrender` (:1281); `effects_founding.py::_eff_raze` (:251) | WALK off 12: after the won fields `seize` → `rung.seized`, holder Church → Valorsmark (**conquest EX FOLLOWS**); `raze` → `raze.refused` (target own-held); `surrender` → `refused`/`unauthorized` (no siege). PEACE: the King's `release` → `at_war` False (EX); a Church member's `release` → `release.refused` (he holds no commit): **the defender cannot end the war**; peace offer by hand: covenant(WAR→King) → give (co-presence planted) → King releases → at_war False (EX). FO: W1-war release FO 5 for the King, best −0.126, rank ~1560; at_war True at season end. Tribute/ransom/terms: no owner (grep 0). Ruin: no ruler can die in a field (floor 1), capture not wired | conquest **FOLLOWS** at EX, **INERT** at FO (seize FO 0 in W0/W1); peace **DEPARTS · BEHAVIOUR** (attacker-only, termless) and **INERT** at FO (a war with no exit in play, E12); ruin **ASSERTED/DELIBERATE**; terms **ASSERTED** [GENRE] | Y |
| L14 | MEMORY | those who lost regard the victor worse; that regard is read later (revenge, defection) | grudge row names the winning faction (H-342); `opinion_of` does not read it (O6-16) | `effects_combat.py` (:836-841) writes; `world_q.opinion_of` (:4044), `war_targets` (:4176), `joinable` (:4158) read | WALK off 12: defenders' stance → Valorsmark 0 → −2.0; **opinion_of(Valorsmark) identical** (0.75, 0.184, 0.746, 0.683, 0.265, 0.873 before and after); with the victor's creed planted as heard, `war_targets` () for all 6 (no revenge can form); `joinable` unchanged; no wound claim reaches them (body.changed claims held 0) so `grievance_creeds` gets no doer; stance toward the King (victor person) 0. **MEMORY** `memory.py` (prov off; King's army weight 12; declare, two marches, seize, release): each beaten defender's score for a revenge `declare` on the victor's creed (`score_terms` on a synthetic Candidate) goes from −0.107..−0.203 to **+1.80..+1.89** (stance term 0 → +2.0 from one grudge row) while `opinion_of` is unchanged and `war_targets` stays () — the grudge reaches the SCORE of an act that can never FORM; control arm (King loses, defenders win): defenders' rows and scores unchanged (winners remember nothing, CR-24) | **DEPARTS · BEHAVIOUR** at use (memory written, read by nothing that decides war or loyalty); defection toward the victor **ASSERTED** [GENRE] | Y |

