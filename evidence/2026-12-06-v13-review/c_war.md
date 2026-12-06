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

