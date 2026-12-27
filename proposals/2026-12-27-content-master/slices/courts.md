<!-- Working table of one slice reader, 27 December 2026. Reference; not ruled. Its findings are unified in ../02_register.md, which governs where they differ. Row ids: A content papers and the v19 basis; B coordination and verb papers; C era, strife and content-suite papers; D the November docket; E audits and reviews; F the harvest of all sessions; G sessions; H working pages; I playability files; S1, S2 the sample stories. $S is that reader's scratch folder; its scripts are in ../runs/ where they are kept. -->
## courts
**Verdict: lacks 17 things that move someone and 4 that carry plot.** Courts have offences, hearing forms and a sentence table; they lack anything a person can feel about a verdict.

### What it reads today (opened)
- `offences.yaml`: 11 deeds, each a civil/church sentence and a `tag`; `queries/person_q.py::charge_offence` matches a charge by event kind only; `::listed_wrong` takes the newest.
- `loop/effects_information.py::_eff_open_case` (charge = one held claim; `charge: None` still opens), `::_eff_determine` (the kind a verdict opens comes from the arrangement row), `::_founded_confession`.
- `seam/wrappers/sigma.py::_present`/`::_items_of` (the judge's pursuits, convictions, held claims), `::conflict` (silent recusal when a bench has seats to spare); `bears: dict = {}`, so creed and want never touch the matter; `bias=0.0`.
- `queries/person_q.py::sentenced_deeds` (read by `::regard_parts`): the only thing a verdict does to what anyone thinks.

### The socket exists and gets nothing
`bears` (what the matter is about); `bias` (a judge's own slant); the `precedent`, `confession`, `state_of_realm`, `debt` proof kinds (`_items_of` [HOOK]); the disposal table's `precedent`, `legitimacy+/-`, `record:acquittal`; `offences.yaml: tag`; `appeal_to: crown`; `claims/histories.yaml` (I grepped it for court, trial, jail, sentence, verdict: one row, that a granary court is seated; no past judgment).

### Run for this slice (world 0; King as judge and opener on `legal_trial`; `$S/runs/slice_courts_{c,d,e}.py`; control: case opened, not ruled, moves no regard)
1. Nobody holds what was decided. A Partial (service) and a Success (custody) both leave `matter.determined True`; no claim names offence, sentence or guilt.
2. An acquittal (`matter.dismissed`) is remembered about the **judge**, not the person cleared.
3. A verdict costs the convicted about 1 point of regard with every hearer, own kin included (Lenneth Almqvist: `sentenced=-1.1`, the extra tenth because she likes the judge). The charge was empty (`charge: None, offence: None`).
4. The convicted thinks no worse of the judge: Torben toward the King 2.21 -> 2.28 (judged on their pursuits, as a deed well done); Yrsa -0.02 -> -0.06.
5. A judge's regard of -5, none, or +5 for the accused: 13 convictions of 20 draws each (one draw changed grade).
6. By reading: hating the judge discounts a sentence by at most half (`regard_gain` 0.5 on stored stance); `sentenced_deeds` never reads a pardon or forgiveness, so the mark is for life.

### What a player would expect and does not find
To be able to say "she was wronged", "that judge hates him", "they ruled the other way for the Duke"; to see a family turn on an accuser; a cleared name; a condemned man someone begs for; a heretic whose sentence makes followers.

### Stories that lean on it
Sample arcs 3, 4, 6, 10, 14 (Church overreach, heresy, Church courts, excommunication, rioters' testimony), 31-33 and 36-37 (jurisdiction, heresy tribunal, sanctuary), Vossen's trial, Maret's arrest, Baralta's finding and excommunication. Strife-deck cards *The assize*, *The forbidden teaching*, *What the martyr left*, *The prisoners of the war*.

### Gaps
Path steps: 1 exists, 2 known, 3 told, 4 judged, 5 used, 6 changes, 7 returns.

| # | short name | what is missing; what it makes someone feel, want, do; then the act | whom it moves, and to what | notable / in service | breaks at | finders | covered by (card opened) | w/b | size | NEW? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | a verdict nobody can dispute | A verdict is taken as true by everyone. Missing: each hearer's own answer to "was that just?" (kin, creed, what they saw). Anger or shame; wanting the judge or accuser hurt, the condemned freed; then refusing, shunning, plotting. Accepted by refuse/plot/petition | kin, friends, co-believers: against judge and accuser; enemies: satisfied | notable | 4 | runs 3-6; F-105 F-197 F-009 F-858 C-058 | OWN DEED: only the loser's mark on the winner; kin and bystanders not owned. SENTENCE: nothing | build | M | **yes** |
| 2 | what was decided is not carried | No memory of which way, for what, by whom, what penalty; an acquittal attaches to the judge. Relief or dread can't arise about a cleared or condemned name | hearers: to welcome back or avoid | in service | 2-3 | runs 1-2; A-355 | COURT says a ruling is "told", owns no claim content; WORDS owns templates, not the claim | build | S | **yes** |
| 3 | the mark never lifts | No pardon, overturned ruling, amends or forgiveness removes what a sentence does to a name. Wanting it cleared; hunting the proof; then forgiving | convicted and house: to seek redress; hearers: to readmit | notable | 7 | run 6 (read) | none; PENALTIES amends end the matter, not `sentenced` | build | S | **yes** |
| 4 | a false accusation has no other side | Failing costs the accuser nothing; a lie later exposed does not reopen the verdict; the wrongly condemned are never shown to be. Fury, a wish to unmask; then inquiry, charge, duel | accused's house against the accuser; judge to shame or defend the ruling | notable | 6-7 | runs 3-4; F-197 S2-139 C-133 | LIES catches the lie in the room only; FORGERY the paper; neither returns to a closed case | build + write | M | partly: the reopening is new |
| 5 | heresy | No doctrine and no crime of teaching or practising it; three offices hunt nothing defined. Fear, loyalty, zeal; hiding, denouncing, sheltering | Church to hunt; Einhir and Restoration to hide or defy (tenets: faith, Einhir) | notable | 1 | A-161 E-008 G-029 S1-011 S2-007 S1-009 | LAWS: yes for the offence; **its charge needs what was said to sit in the hearer's memory, which it does not name** | write + build | M | no |
| 6 | treason, broken oath, theft, shelter | No wrong for dealing against one's lord short of arms, breaking sworn word, taking, or hiding the hunted. Betrayal; casting off; vengeance | lord and sworn men against the breaker; hunters against the shelterer (tenet: royal order) | notable | 1 | A-161 E-008 H-082 S1-087 S2-012 | LAWS: arms against one's lord only; part 9 leaves oath and theft out; sanctuary and shelter nothing | build + write | M | no |
| 7 | a standing law | No law to break, keep or call unjust. Indignation; open defiance; informing | the bound: to obey or break; its makers: to enforce | notable | 1 | C-200 C-201 C-202 F-549 G-123 E-017 S2-001 | LAWS: yes | both | L | no |
| 8 | penalties short of jail | Fine, amends made good, penance, public shaming. Humiliation or a debt; paying, defying | sentenced and wronged: to square or nurse it | notable | 6 | A-162 E-009 A-173 E-023 | PENALTIES: yes (six sentences; guild court left out) | build | M | no |
| 9 | the terrible sentences | Death, exile, excommunication that changes how others treat the person (not only the office). Terror, grief, martyr's zeal; fleeing, rescuing, shunning | followers to rise or mourn; the faithful to cut off (tenet: faith) | notable | 6-7 | S1-027 C-178 B-177 S2-096 | none: PENALTIES lists neither; COURT NAMED reaches a ban, which only bars seats | build | M | no |
| 10 | a reason for mercy | Nothing makes anyone plead for, or grant, mercy. Pity, debt, fear of a martyr; begging; pardoning | kin to beg; ruler to weigh the condemned's people | notable | 5 | B-214 B-247 F-304 F-552 B-180 B-178 | none | build + write | S | no |
| 11 | a judge seen as partial | A judge's tie or hatred is neither known, objected to nor shown (recusal is silent; `bias` 0). Distrust; wanting another court; denouncing the judge | accused's side against judge; judge's friends to defend | notable | 2-4 | A-342 A-357 F-165 A-006; run 5 | none; COURT only orders who rules first | build + write | M | **yes** (objection and reputation) |
| 12 | an answer from the accused | Deny, justify, concede, turn on the accuser: each shows what sort of person they are. Contempt or pity in watchers | watchers: toward or against the accused | in service | 5 | A-354 F-476 F-751 E-090 F-866 S2-009 | COURT: citing papers only; the six answers stay deleted | build | M | no |
| 13 | a ruling people cite | No verdict becomes a precedent or a grievance's proof ("they let the Duke off"). Sense of unfairness; arguing from it | later litigants and crowds: to press or distrust | notable | 7 | C-001 S2-127 S2-001 C-002 | none | build | M | no |
| 14 | a court above, and whose court | No appeal in play; no quarrel over whether Church or Crown tries a person. Hope; defiance of a court as not one's own | Crown and Church against each other; accused to flee to the friendlier (tenets: faith, government) | notable | 6 | A-258 A-356 D-124 A-433 H-055 S2-009 F-076 C-101 | COURT NAMED picks a court; none gives a rival claim to it or an appeal | build + write | M | no |
| 15 | the ruler before a court | Nothing his people do can try a ruler. Helpless anger; combining | lords to join against or stand by (tenet: royal order) | notable | 5-6 | E-212 E-241 F-011 F-381 F-862 | MOTION unseats by motion; a charge against him: none | build | M | no |
| 16 | a court that loses its word | A court's verdicts move no legitimacy; disused courts keep full weight. Contempt; settling it by hand | people: to take revenge themselves | notable | 6 | C-075 C-078 C-198 | none (era/regime held; name it there) | build | M | no |
| 17 | no judgment in the past | At the start nobody has been tried, jailed, banished or burned: no old verdict to resent, no martyr, no convict's family. Old bitterness; wanting reversal; then acting on it | named houses and towns: against a judge or See | notable | 1 | A-006 S1-019; histories.yaml | none: MATTERS seeds secrets and rumours, not verdicts; FIRST QUARRELS two grievance cards | write | S | **yes** (A-006 has the Church half) |

**Plot-carrying gaps (in service), kept apart:**

| short name | what is missing | whom it moves | breaks at | finders | covered | w/b | size |
|---|---|---|---|---|---|---|---|
| clues, and wrong clues | nothing lies at a scene; no finding can be planted or wrong. Suspicion; chasing the wrong person | accuser to the wrong target | 1-2 | A-172 E-022 S1-029 S2-026 S2-139 S1-038 A-347 A-345 S2-162 | INQUIRY (clue rows, part 9): yes for clues; planted or wrong: none | write | S |
| witnesses and their weight | who may testify, vouch, or is believed by rank | kin and neighbours to stand by or away | 2 | B-039 C-094 A-371 | COURT tells "everyone concerned"; standing (Q10) none | build | M |
| someone whose job is to catch | no officer who patrols, investigates or inquires with a definition of what they hunt | the hunted to hide | 2 | A-464 A-467 H-116 | INQUIRY is anyone's; seats: none | build + write | M |
| justice near home | no town bench, guild or market court, so a village wrong has no local face | neighbours against each other | 6 | A-259 A-387 A-407 A-370 D-197 | OFFICIALS seats representatives, not judges | build | M |

### Scenes this slice could stage, and what each needs
1. A heretic is sentenced before her followers and the Confessor: needs a doctrine, what she said in memory, a sentence that bites, kin and followers who judge the verdict (1, 5, 9).
2. A lord's son is condemned by a judge everyone knows hates the house: a seeded old quarrel with the judge, partiality that is known, a path to another court or to force (1, 11, 14, 17).
3. The witness recants: a closed verdict, a lie that can surface, a name that can be cleared, an accuser exposed (2-4).
4. A mother comes to the ruler for a condemned man whose town is watching: a heavy sentence, a reason for mercy, a cost to granting it (9, 10).
5. Church and Crown both claim one prisoner: two courts, a doctrine or law, an officer who holds the body (5, 7, 14).
6. "You let the Duke walk": two like deeds, a remembered first ruling, a crowd that compares (13, 16).

### Rows from the extract not counted as a content gap
- **Already built: the offence list, its loader and hearing forms exist (offences.yaml, arrangements.yaml)** (12): A-256 A-292 A-324 B-002 B-054 G-003 G-043 G-048 H-054 H-064 E-014 A-204
- **Court does not sit, is not called, told, attended or closed; matters lapse: mechanism defect owned by COURT (and D2/D3 ledger ED-SC-0100/0101)** (98): F-832 A-207 A-251 A-252 A-253 A-257 A-293 A-326 B-003 B-055 B-105 B-133 B-175 B-190 B-204 B-210 B-243 B-253 C-206 E-040 E-096 E-132 E-159 E-163 E-192 E-253 E-291 E-176 E-177 E-290 E-347 E-252 F-012 F-067 F-070 F-110 F-158 F-172 F-210 F-252 F-254 F-256 F-257 F-260 F-299 F-300 F-302 F-303 F-340 F-344 F-373 F-375 F-378 F-380 F-393 F-436 F-439 F-477 F-526 F-547 F-590 F-591 F-597 F-656 F-657 F-761 F-762 F-763 F-768 F-774 F-884 G-006 G-030 G-031 G-046 H-056 H-077 H-089 H-106 H-133 H-135 H-136 F-163 F-654 B-159 F-166 F-184 F-178 F-171 F-238 B-237 B-203 D-119 D-120 D-157 D-164 D-199 F-857
- **Court is not named or chosen, venue or reach wrong, hearing form not selected: owned by COURT NAMED / COURT** (23): G-094 A-254 A-330 A-333 B-208 B-241 C-167 C-207 D-134 E-076 F-066 F-253 F-370 F-376 F-468 F-480 F-525 F-612 F-771 F-831 G-027 G-059 D-233
- **One sentence for every verdict, sentence not performed, wrong or heaviest charge, non-wrongs charged: owned by SENTENCE** (36): B-004 A-255 A-348 A-352 B-202 B-209 B-242 D-240 E-081 E-089 E-199 E-246 E-248 E-254 E-357 F-046 F-298 F-336 F-379 F-481 F-609 F-611 F-676 F-677 F-759 F-765 F-772 F-826 F-835 G-028 H-131 H-137 F-255 E-374 E-126 F-162
- **Warrant, arrest, capture, custody, interrogation, confession: owned by ARREST (and WOUNDS for captors)** (31): A-223 A-291 A-294 B-185 B-186 B-189 B-213 B-245 E-167 E-247 E-251 E-282 E-323 E-368 F-003 F-127 F-164 F-200 F-301 F-541 F-649 F-653 F-675 F-678 F-679 F-680 F-760 F-818 F-820 H-109 I-152
- **Petitions, papers, asks, carriage, queue: carry content only (27 December ruling); owned by PLEA/COURT** (25): I-019 C-208 A-111 A-121 B-161 E-049 E-105 E-141 E-249 F-010 F-159 F-160 F-161 F-352 F-470 F-478 F-548 F-868 F-869 I-018 I-031 I-043 I-121 I-130 E-361
- **Presentation, player surface or legibility (PAGE, SEAT), not content** (8): D-234 I-122 I-124 I-140 I-141 G-143 B-162 E-119
- **Verb, rite or table tidy-up, unused code, numbers, tuning, instrument or test gaps** (28): C-059 A-154 A-203 A-205 C-299 C-300 D-008 D-125 D-127 D-132 G-044 I-041 I-154 I-155 I-156 I-157 I-158 I-162 F-407 A-311 D-236 D-246 D-274 D-078 D-079 H-097 H-102 H-104
- **Deleted, struck, refused, ruled out or set aside (ED-631, ED-IN-0225, B27.16, T-c, M20, retired key code)** (9): A-080 A-423 D-083 D-263 E-031 E-087 S2-003 D-077 G-054
- **Held for Jordan's design or for the era/regime cards (not designed here)** (15): A-372 C-007 C-047 C-232 C-235 C-236 F-071 F-114 F-530 F-545 F-550 D-254 D-253 D-268 F-338
- **Arc, card, scenario and deck authoring of another slice (era, faith, choosing), no court content of its own** (21): F-211 B-056 B-005 C-256 C-313 D-023 D-060 D-062 D-066 D-070 D-071 D-084 D-085 D-178 D-206 D-207 D-248 D-276 D-278 E-077 S1-017
- **Read as duplicate or general pointer of a gap above** (3): A-432 A-454 G-124

UNACCOUNTED: none
