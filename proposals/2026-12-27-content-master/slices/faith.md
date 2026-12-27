<!-- Working table of one slice reader, 27 December 2026. Reference; not ruled. Its findings are unified in ../02_register.md, which governs where they differ. Row ids: A content papers and the v19 basis; B coordination and verb papers; C era, strife and content-suite papers; D the November docket; E audits and reviews; F the harvest of all sessions; G sessions; H working pages; I playability files; S1, S2 the sample stories. $S is that reader's scratch folder; its scripts are in ../runs/ where they are kept. -->
# Slices: faith, era (group "faith")

Read-only, 27 Dec. Runs: world 0, scripts `runs/slice_faith_{w0,heresy,season,caste}.py` (season ones: one season each, no paired control; each is a count, not an effect claim).
Canon read: 02_canon_constraints, 03_canonical_timeline, 04, README, philosophy/{README, 00 §0.1–0.4, 05, 08, 09, 10} in full; 00_philosophical_foundations §8–§11 and search hits; philosophy 01–04, 06, 07, RULINGS, DECISIONS, the supplement, both amendments and the A-rule set by search only (metaphysics; nothing on custom or the past was found that 05/08 do not own). Pointer rows: skimmed by first line.
Latest rulings: threadwork held (ED-IN-0515); era wording replaced (ED-WR-0117). Era and regime are held for their own cards: listed, not designed.

## Canon: what it already states, and whether engine/season holds it

Paths: `canon/03_canonical_timeline.md` = T; `canon/philosophy/08_history.md` = H; `05_confrontation_and_sensitivity.md` = C5. "Held" = some file or world 0 carries it; "read" = something decides differently because of it.

### Disputed or hidden past
| claim | at | held in engine/season | read by |
|---|---|---|---|
| The Einhir wove a site-network over the whole peninsula; practitioners held it for generations | T:16 | three ground Sites (locked, snapped, oscillating) | wear only (`loop/matter.py::GROUND_HARMS`) |
| Its mechanism: T:19–22 says an inverted working; H:13–40 rules a held balance that broke and retires "Catastrophe" (T is not updated) | T:22, H:15 | no | — |
| Popular blame falls on the southern Einhir | T:26 | `claims/histories.yaml:9–13`, five accounts | nothing reads the predicate but a test |
| Why the surfeit took its forms is unknowable; the best account may lie in Southernmost libraries, partial | H:66–80, T:213 | no | — |
| Solmund helped living things, for reasons no one can know | T:36 | no | — |
| He ended because he stopped the work; the Church reads a death | T:38, H:259 | no | — |
| Where he ended is contested among Church, Restoration and Einhir-sympathetic lines | T:40 | no | — |
| Reality strained around him; it was read as miracle: "the marks are in the record" | H:265–285 | no | — |
| Whether he meant any suppression, or knew what was made of him, is open; the inner tradition may debate it | H:345–365 | no | — |
| The conquest: Altonia contained the Church and destroyed records, monuments, temples | T:55–68 | histories `conquest_*`, five accounts | nothing |
| The secession war was mostly northern; the south was left out; the northern Einhir may have been unable to believe the south | T:76, H:396–410 | histories `secession_*` (the belief part: no) | nothing |
| Almqvist rule comes of deeds consecrated by the Church; hereditary only by presumption, rebuttable | T:82–92 | `secession_north/church`; succession titles; motions | succession draw (not the dispute) |
| The founder king's hunting death, widely thought murder; killer undecided (E-01) | T:116, T:175 | no (only test cases and a comment) | — |
| Almud's Schoenland trade: toxic, Church objects, its missionaries profit | T:118 | no | — |

### Doctrine
| doctrine | at | held | read |
|---|---|---|---|
| The Church worships Solmund, a real being mistaken for the ground; no lie, no fraud | H:229–255 | creed = "carries the creed of Church of Solmund" (no content) | loyalty only |
| God unchanging, all-knowing, determining; things have fixed natures | H:295–320 | no | — |
| Thread experience is spiritual contamination; the encounter is the vector | H:322–327, C5 §5.3 | no | — |
| All threadwork is heretical (Calamity → threadwork → heresy), sincerely held | H:369–386 | `thread_read: -1` under orthodoxy (`rosters.yaml: affiliation_engagement`) | the verb is withheld |
| Sensitivity that develops in laypeople is incipient heresy | H:380 | no | — |
| Wardens are persecuted like any practitioner | H:378 | no Wardens | — |
| Inner tradition: passed on as technique, ritual gesture, apprenticeship; outsiders hear religious poetry | C5:331–345 | affiliation `inner_tradition` only | — |
| Southernmost culture of equanimity | C5:360, `00:329` | no | — |
| Pastoral compassion and ethnic suppression are one act (the Confessor) | T:142 | no | — |

### Custom, rite, institution
| item | at | held | read |
|---|---|---|---|
| Caste: southern Einhir second class, informal, a geographic gradient from the Southernmost; southern Crown land seen as instrumental | T:96–100 | crowd and cast descent; `heritage_engages` | `person_q::heritage_regard` (regard only) |
| Settlement suppresses Einhir cultural practices (political convenience and real fear) | T:98, T:104 | past events (stones broken, lodge searched, family taken) | nothing |
| Consecration of a ruler; the Church's price | T:82 | no | — |
| Containment grant: Himmelenger tax-free, education, archive, charity; in exchange no political challenge and no mobilising followers | T:58 | `charter_himmelenger`, `past_s_036_tax_exemption_confirmed` | the charter only as forgeable paper; the "no mobilising" half: no |
| Church's method: hospitals, charities, settling disputes | T:68 | no | — |
| Crown first among equals; a duke cannot be overridden unilaterally; Hafenmark parliament; Varfell independence | T:88 | `title_*` charters, parliament | parliament yes; the limit: no |
| Dates counted from Solmund's end; calendar name undecided | T:9, T:176 | no year | — |

### Prohibitions on content (what a writer may not do)
| rule | at |
|---|---|
| No pilgrimage, relic-retrieval or site node at the dissolution site; it is off the map | T:40 |
| No moral framing of monstrous things; "was Solmund good" is a question that does not apply | H:353–366, `10_constraints.md` P-02, P-04 |
| Thread knowledge does not pass as information; study alone gives nothing | `10_constraints.md` P-08, P-13 |
| The Church is not an antagonist by being wrong; both sides sincere | H:247–250 |
| Calamity is structural; no agency to the ground | P-07 |

## faith

**Verdict:** lacks nearly all of its own matter: the Church has seats, a number for creed and a descent bias, and nothing that is believed, done, kept, found or lost.

**Reads today (opened):** five affiliations 0–5 per person (`rosters.yaml`; `person_q::stands_for`, `religious_intensity`); clashes between them (`world_q::commensurate`); which verbs offend a creed (`rosters.yaml: affiliation_engagement`, `data/affiliations.py::engagement`); descent bias (`person_q::heritage_regard`); Church courts' reach (`rosters.yaml: church_reach`); three goals against heresy and the Restoration (`goals.yaml`, `person_q::deed_doers`); two hearing forms (`arrangements.yaml`); the influence count (`rosters.yaml: clocks`, read by `harness/clocks.py`).

**Sockets that never get anything:** `world_q::creed_occasion` (one who left a faction and holds a seat may publish a creed: a heresiarch, with no tenets to put in it); worship Sites (41, upkeep only); `venues.yaml` pilgrim quarter, hostel, almonry; five history accounts per event; `Person.thread_sensitivity` (10 of 46); `age_of_faith` court weights (never emitted); the rank ladders of clergy, inquisitor, Templar (`offices.yaml` names only).

**A player expects and does not find:** something to believe or doubt; a rite to attend or break up; a heretic they can name for a reason; a relic; an omen; a martyr; a priest in their town; a conversion; to be cut off from the Church.

**Stories leaning on it:** 4, 10, 14, 16, 21, 22, 24, 36, 44, 50 of the sample arcs; Lenneth, Himlensendt, Vossen, Olafsson, Klapp.

| gap | what is missing | breaks at | N/S | feel/want → do (act) · whom it moves, to what | covered by (v19 card: what its Owns gives) | W/B | size | NEW? | finders |
|---|---|---|---|---|---|---|---|---|---|
| F1 Nothing is believed | No statement of the Church's faith that a person can hold, preach or deny (God = Solmund, unchanging, all-knowing, determining); no forbidden or suppressed words; creed = five numbers and 'carries the creed of <house>' | 1,4 | notable | awe, duty, doubt → a believer defends, a doubter keeps quiet or says it aloud (speak, utter, argue) · clergy and crowds toward whoever says it | MATTERS: 8–12 questions, the three named are custom, tax and levy; none is about Solmund or worship. LAWS: no doctrine rows | both | M | partly | A-409, A-499, S2-066, S2-150, S2-151, D-045, D-046 |
| F2 No heresy; the aim that hunts it hunts oaths | No deed or saying is heresy. The Church's aim names as heretic whoever did any vow-shaped deed: after one season the Senior Inquisitor's memory names 36, 29 of them churchmen (run) | 1,4 | notable | fear, zeal, suspicion → accuse, watch, shelter (open_case, surveil, conceal) · an inquisitor toward the speaker; friends toward shielding them | LAWS gives the form ('speaking against a law of the Church on doctrine') but writes one starting law, on Einhir practice. No doctrinal law exists at open, so heresy starts empty; the aim in goals.yaml is not in its Owns | both | M | YES (the measured targets; LAWS starts empty) | A-360, A-550, H-026, S1-060, H-050, G-047 |
| F3 No rite, prayer or life-event observance | No liturgy, funeral, marriage, blessing, confession, consecration, penance, feast or night vigil among the 75 verbs; 41 places of worship are used only for upkeep | 2,5 | notable | belonging, grief, outrage when it is stopped or defiled → attend, refuse, break it up, hold it in secret · kin and neighbours toward or against whoever stops it | nothing. LAWS offers 'no rite outside a church', but no rite act exists for it to forbid. PENALTIES gives penance only | both | L | YES (LAWS would forbid acts that do not exist) | A-410, A-498, A-190, A-212, A-216, A-483, G-076, G-026, A-277, A-160, E-007, H-042, S1-028, S2-102, I-060 |
| F4 No Einhir practice to suppress or keep | The suppression is canon and seeded as past events (stones broken, lodge searched); no custom, song, schooling or gathering is a thing anyone does, finds or loses; 'forbidden schooling' aims point at no ban | 1,5 | notable | pride, shame, defiance → practise in secret, teach (train), report, raid · Einhir kin and Restoration toward; Church and orthodox neighbours against | LAWS: the one starting law. Supplies the ban, not the practice. MATTERS: one question (teaching heritage) and the two schooling aims | writing | M | no | A-009, A-156, S1-043, A-399, A-488, A-487, S2-045, S2-106, B-033 |
| F5 Caste is a feeling with no deed | A descent bias already ships (regard of a person by believed descent × the holder's creed; after one season 26 are non-zero, 11 of them lowering a southern Einhir, run). No custom, bar, insult, office or marriage refused, nobody's stance, no crowd that 'holds them lower' | 5,6 | notable | contempt, humiliation, anger → refuse to serve or marry, petition, rise · southern Einhir against whoever bars them | MATTERS (a question), LAWS (suppression), ENDING (a reading 'towns still holding southern Einhir lower' from crowds: cohorts.yaml rows carry descent and creed, no field says who is held lower). No card gives a caste act | both | M | YES (the bias is live; v19 and WLD-023 say nothing reads caste) | S1-001, C-023, C-172, D-191, G-125 |
| F6 Seeded wrongs have no culprit | Every history row is (place, event, year): the family taken at S-027 has no taker, the stones no breaker. 39 copies held after a season, none is a deed, none was said (run). Three events are told five ways and nothing reads which | 4,5 | notable | grief, a grudge, the wish to find who → ask, accuse, avenge · the holder toward the Church or a lord | nothing. MATTERS writes new secrets with a doer; it does not give the seeded wrongs one | writing (+ a reader) | S | YES | A-006, A-038 |
| F7 Canon's disputed past is mostly not in anyone's head | Held: who caused the Calamity, what the conquest and secession were. Not held: the founder king's 'accident', the Church's public objection to trade its missionaries profit from, where Solmund ended, whether he meant what was made of him, what the strain around him was | 1 | notable | suspicion, loyalty to the dead → accuse, argue, keep a secret · the King's house against whoever is suspected; rivals toward using it | MATTERS: about a dozen secrets and a dozen rumours; names none of these | writing | S | YES (hypocrisy over trade; no row has it) | A-512, A-521, S1-084 |
| F8 No relic, sacred object or sacred text | Nothing holy can be held, stolen, forged, shown, profaned or burned; no scripture to quote or to find altered | 1,5 | notable | reverence, covetousness, horror → take, hide, destroy, parade (give, seize, forge, destroy_record) · a congregation against the profaner | nothing (charters are the only held documents) | both | M | no | A-082, S2-089, G-069 |
| F9 No sign, wonder or prophet | A sight read through faith (bad crop, tear, great mending) has no reader, nobody is given a crowd by it, and the three readings of a wonder are unwritten | 1,4 | notable | dread, hope → gather, flee, preach, blame a marked group · a crowd toward whoever reads the sign for them | TORN GROUND: the tear only, and two prompt rows. No card for the crop omen or the wonder | both | M | no | A-011, A-023, A-052, A-098, D-264, F-331, H-025, H-043, H-078, A-092, F-322, G-047, A-559 |
| F10 No martyr | A punished or killed believer never becomes a cause others carry; suppression costs the suppressor nothing | 6,7 | notable | pity, rage → join, retell, rise · townspeople toward the victim's side and against the court | nothing (STRAWS and RISING read grievance, not a named dead) | building | M | no | H-024, S1-044, S2-081, S2-107 |
| F11 No Church on the ground | Seven officers in one town and one at court; no priest, bishop or abbot who can wrong, shelter or back anyone anywhere else; preaching is a prompt with no act of its own | 1,4 | service | trust or resentment of a known priest → confide, hide with them, denounce them · parishioners toward or against their priest | PARISH: one priest post per territory with a church, a tithe form, one occasion to speak. Supplies the person; not what they believe or do besides speak and collect | both | M | no | A-159, A-199, A-411, A-392, A-527, E-006, B-022, A-086, A-202, A-419, I-033 |
| F12 The head of the Church cannot be contested | No electors, no College, no Prelate, no vacancy rule, open whether the See stands above the Confessor | 5,7 | notable (a rival claim) | ambition, loyalty → canvass, split, refuse the new head · cardinals against each other | nothing | writing (Jordan's questions) + building | M | no | A-231, A-412, A-422, A-445, A-446, A-447, F-024, F-044, G-071, B-073, E-242, D-174 |
| F13 The Church cannot cut a person off or be refused | No excommunication, interdict, sanctuary or release by contrition; no staged inquiry or evidence bar; no rule that it spares its own; reach by land-holder half carried (a ban can strand forever) | 5,6 | notable: excommunication, sanctuary; service: the stages | dread, scorn, protectiveness → shun, shelter, defy, sue for pardon · neighbours away from the banned; a lord toward shielding them | PENALTIES: fine, amends, penance, censure. No excommunication, interdict or sanctuary | building | M | no | A-413, A-414, A-416, A-418, A-421, A-424, B-072, F-613, F-614, F-615, C-173, H-053, G-096 |
| F14 No tithe, alms or works | The Church takes nothing from anyone and gives nothing remembered as its own (hospital, charity, arbitration) | 1,4 | notable (a levy is a wrong; alms is a debt) | resentment, gratitude → withhold, riot, or stand by the Church · a parish toward or against the Church, creed unchanged | PARISH: tithe (waits on TRADE). Charity, hospital, arbitration: nothing | both | M | no | A-189, A-196, A-415, S1-003, S2-020, S2-021, S2-022, S2-023, S2-146 |
| F15 The Church grows on paper only | Influence is counted and brings nothing; no claim or seizure of ground, no men of its own, no visible tally of its offices a rival could complain of | 6 | notable | alarm → appeal to Crown, arm, resist · Hafenmark, Varfell, a town against the Church | STRIFE DECK: 'Church asks / takes ground' at the bands. WAR-137 named for Church levies. Land only | building | M | no | A-237, A-247, A-273, A-417, E-057, E-102, E-161, E-170, F-454, F-791, F-811, F-575, S2-051, D-100, F-123 |
| F16 Two believers cannot be told apart | 1,031 of 1,035 pairs of named people read as opposed (run); crowds hold strengths of three loyalties; faith quarrel card written and not loaded | 4 | notable | kinship or enmity over a question → side, refuse, befriend · two people who differ, differently from two who agree | SWITCHES measures held_reading; MATTERS adds questions. Neither writes what a person believes | writing + building | M | no | A-170, A-337, C-036, E-020, F-223, F-347, H-001, D-024, D-028, D-031, D-057, D-086, D-087, D-201, B-029, B-078, C-324, S1-080, S2-046, F-226 |
| F17 Faith cannot be shaken or won | No conversion; loyalty to a creed never moves; confession, oath and sentence change nothing; crisis and scruple off; a creed change emits no event; an outsider cannot join the Church | 6,7 | notable | doubt, shame, fervour → leave, join, refuse to lie, publish a new creed · the believer's friends and confessor | SWITCHES: crisis as a draw, scruple on. Nothing for conversion, loyalty moving, or the event others would hear | building | M | no | C-005, C-025, C-061, C-160, E-261, F-562, F-185, I-007, I-042, I-100, I-101, B-152, S1-067, G-121, C-011, C-253, E-272, S2-008 |
| F18 No keepers of the other knowledge | No Warden body, seat or covert cell; no checked way the truth-keepers know what they claim | 1,2 | notable | secrecy, loyalty to a task → hide, warn, betray · an inquisitor toward them; Varfell toward shielding | nothing | writing + building | M | no | B-026, B-076, C-014, S2-043, S2-076 |
| F19 The Restoration is one seat | No cells, joining, exposure, demands or stages; no split over taking patronage | 4,6 | notable | hope, fear of discovery → join, inform, quarrel inside · commoners toward; Church against | nothing | both | M | no | A-438, A-439, S2-077, S2-155, A-535 |
| F20 Churchmen have no private life in play | Written secrets and protocols are absent: the rule for the Church's own sensitives, a Cardinal's underworld ties and belief shifting, a delegated loyalty | 1,2 | notable (a hidden protocol, a hidden belief) | fear of exposure, compassion → use or refuse the secret rule, investigate a colleague, keep silent · Himlensendt, Klapp, Olafsson toward each other | MATTERS: two of these start points (cardinal's dealings and proof) | writing | S | no | A-526, A-528, F-507, S2-018, S2-143, S2-147, S2-073, S1-007, S1-064 |


**Not a content gap, held or refused**
- **ruled out, refused or decided:** A-096 (covered by goals; Niflhel retired) A-104 (retired score cards) A-358 (argument styles deleted; argument slice) E-106 (a decision to confirm, not content) F-437 (decided: leave it) B-093 (held)
- **held by Jordan (threadwork) — not designed here:** S2-110 A-549 B-047 B-048 B-107 B-141 B-226 B-268 C-274 C-281 C-282 C-323 F-091 F-092 F-093 F-189 F-199 F-836 F-889 G-005 G-082 H-162
- **mechanism or behaviour fault, not missing content:** A-039 (quarrel waits on ASKS) A-384 (town temperament waits on scale ladder) B-266 (forgive has no amends; bonds slice, PENALTIES amends) F-446 (offers to the wrong people) F-494 (ruler's offers tie on list order)
- **owned elsewhere or colour:** I-126 (no one sworn to the Confessor; offices slice) S1-039 (order for a garrison; orders slice) D-032 (faction dossier text; nothing would judge it) D-161 (refusal axis; covered by SWITCHES scruple) A-461 (Order's oath and rites; war/bonds slice, same hole as F3) C-015 (Church schools and archives as a regime; era table E6)


**Scenes this slice could stage, and what must exist first**
1. A sermon against the founder's godhood in Himmelenger: Vossen, the Confessor, a Cardinal, the crowd; stake: whether she is named. Needs: the doctrine as held statements (F1), a heresy row (F2), a speech that carries what it bears on.
2. A vigil broken up in a southern town: an elder, a priest, a lord's captain, neighbours who did or did not report it; stake: the dead unmourned or a family taken. Needs: a rite as a deed (F3, F4), a ban, a local priest (PARISH).
3. The man who knows who took the family: a survivor, the taker, the Inquisitor; stake: vengeance or silence. Needs: a doer on the seeded wrong (F6).
4. A southern Einhir offered a seat or a marriage: the candidate, the refusing house, their own kin; stake: standing. Needs: a caste act that can be done to someone (F5).
5. A crop fails beside the torn ground: priest, Restoration speaker, lord; stake: whom the town blames. Needs: the sign and its two readings (F9).
6. A death in custody: kin, inquisitor, townspeople; stake: a martyr or a warning. Needs: a named death that others can carry as a cause (F10).

## era

**Verdict:** held; the game has only peace/war labels and no list of what is being argued (needs E1–E7 before it can exist). Around it lack: outside events, a calendar, content at the Southernmost, an ending with something to say.

**Reads today (opened):** court weights by age, constitution and strife (`arrangements.yaml: context`; only `plain` and `crown` are reached per A-335, C-202, not re-run); `world_q::regimes`, `::_peace_cuts`, `person_q::era_known` (located, bodies not opened); `rosters.yaml: endings` (two-part victory, read); six tensions (`tensions.yaml`, read once at build); weather, sickness and grievance cards (`deck/`).

**Sockets that never get anything:** `age_of_faith`, `mercantile`; `theocracy` and `commune` constitutions; `utter` (mints a proposition nobody files under a tenet).

**A player expects and does not find:** to know what the age is about and which side their house is on; a feast; a thing that happens to everyone; a journey south; to be told how it ended for them.

**Stories leaning on it:** the 20 threadwork stories (held); 6, 33, 44.

**What era and regime would need as content (listed, not designed)** is E1–E7. Canon already answers much of E4: caste is the standing order since the settlement (T:96–100); the royal house's right is open in principle (T:92); the Church's truth is the given, challenged by beliefs with few institutions (H, T:104); the Einhir question reads (my reading) as closed against them since the settlement (T:98, T:104), a closing with a shut-out side; government form is mixed by duchy (T:88). E-rows below that name tenets: faith, caste, royal order, form of government, Einhir.

| gap | what is missing | breaks at | N/S | feel/want → do (act) · whom it moves, to what | covered by (v19 card: what its Owns gives) | W/B | size | NEW? | finders |
|---|---|---|---|---|---|---|---|---|---|
| E1 The list of tenets | Which few questions define an era, each with its lines (caste, royal order, form of government, Solmund's faith, the Einhir as faith and as people) | 1 | notable | (held) what the peninsula is arguing about → take a side · every house and town | nothing; MATTERS' questions are not marked as tenets | writing | S | no | C-028, G-118, C-023, C-024, D-003 |
| E2 A stance for each house, crowd and institution | Where it stands and how much it cares, or none; what a crowd's '1' means | 4 | notable | (held) recognition of friend or foe → back, obey, resist | SIDES writes whom a town backs, not what it holds | writing | S | no | C-053, G-119, G-120 |
| E3 A mark on each event, paper and speech | What question it bears on and which way; the same need as ALSO KNOWN | 4 | service | the carrier of every reaction above | nothing | building | M | no | G-122, G-108, C-039, C-113 |
| E4 The state each tenet starts in | Given, open or closed at world open, per tenet; canon supplies most of it (list below) | 1 | notable | (held) | nothing | writing | S | no | C-079 |
| E5 Openings, closings and who was shut out | A record of when a question opened, was closed by whom, against whom, and whether it held | 7 | notable | (held) a losing side's memory → reopen it | LAWS records a law, not a closing | building | M | no | C-027, C-054, H-032, S1-088 |
| E6 What each institution applies and reaches | Whose court, school, rite or proclamation decides what counts as true, for whom; subjection and who one becomes by answering | 2,4 | service | (held) | PARISH and LAWS add institutions; none says what each applies | writing + building | M | no | C-009, C-012, C-035, C-069, C-205, C-092, F-346, F-722, C-031, C-081, A-335, C-204 |
| E7 The measure and the turnings | Three readings per line, what ends an era, a name for the age; history told differently by side | 6,7 | service | (held) 'what age is this' on the player's page | ENDING covers only the ending | building | L | no | C-018, C-026, C-046, C-052, C-055, C-065, C-067, C-089, C-088, C-203, C-021, C-199, F-029, D-251, F-202, F-289, F-345, F-582, G-008, G-167, G-129, G-115, H-067, B-106, E-082, E-084, S1-015, S2-084 |
| G1 Nothing happens that nobody caused | One season deck: weather, road, sickness, outside, tear; eligibility, weights, limits; the thin shipped six | 1,3 | notable | fear, hardship → blame, help, petition, flee · a town toward whoever answers | DRAW and SITES, TORN GROUND, ROADS (v19); card texts and effects still to be written | writing + building | L | no | B-011, B-061, B-095, A-233, A-209, D-002, D-061, D-065, D-260, D-261, D-265, E-052, E-373, F-326, F-329, F-332, F-323, A-240, A-248, A-249, A-250, A-239, B-052, C-246, D-001, A-034, F-450 |
| G2 No calendar, feast or season | No year, dated day, festival, fair, quarter day; spring and autumn do not differ | 1,6 | notable (a feast is an occasion people keep or break) | anticipation, memory → gather, pay, fight, refrain · neighbours | nothing: fixed days were dropped (conflict with D7); ROAD/ days work gives positions, not feasts | writing + building | M | no | A-495, A-496, A-497, B-035, B-140, C-336, D-101, H-155 |
| G3 The Southernmost is three empty grounds | Three ground kinds now stand on the map (locked, snapped, oscillating; world 0), with no town, gate camp, post, expedition, finding or forgetting | 1,4 | notable | curiosity, dread → go, bring back, bar the way · Varfell, Church, Restoration toward what is found | TORN GROUND: the spread and two prompts. No place content | writing + building | M | partly (rows saying 'not on the map' are stale) | A-182, A-242, A-243, A-280, A-323, A-393, A-397, A-441, A-546, A-553, A-134, A-235, B-066, B-068, G-174 |
| G4 The ending has nothing to say | No defeat, nothing told from where a person stands, no reading of caste or faith resolved, victory unreachable while wars stand | 6,7 | notable | pride, loss → the last acts | ENDING: four-part telling, empty-realm collapse, a caste reading (see F5); religious resolution has no reader | writing + building | M | no | E-054, E-088, E-207, E-208, E-331, E-333, E-345, E-372, G-170, D-252, F-145, F-804, F-876, F-885, F-036, B-101, B-125, C-294, A-105 |
| G5 Lore facts unsettled | Conquest date, counties, Varfell's city, River Vargard, season names, Altonian rite; the wiki unread | 1 | service | none until it enters play | nothing; needs the export from Jordan | writing | S | no | A-218, A-219, A-510, A-560, A-562, B-051, B-096, F-349, F-508, B-050, D-259, F-585, D-011 |
| G6 People have no age | No named person has an authored age or birth year, so no generation, minority or old man's memory | 1 | service | tenderness, impatience → defer, succeed, pass on | nothing | writing | S | no | D-019 |


**Not a content gap, held or refused**
- **refused by the card rules (dates, chains, empire-wide, clocks, arcs):** A-067 A-074 A-078 A-097 A-100
- **held by Jordan (threadwork):** A-188 A-198 A-308 A-557 A-558 E-038 E-169
- **reader, counting or record fault, not missing content:** C-152 C-335 F-531 F-544 F-580 F-723 F-724 F-802 F-856 E-113 E-209 E-330
- **instrument, evidence, method, shell or ruling-text rows:** B-145 A-151 C-017 C-030 C-064 C-066 C-104 C-124 C-183 C-218 C-229 C-260 F-120 D-256


**Scenes this slice could stage, and what must exist first** (held; content only)
1. The feast of the founding: King, Confessor, Baralta; stake: whose deed made the realm. Needs: a dated occasion (G2) and the three secession accounts.
2. The expedition that comes back from the Southernmost: a Warden, an inquisitor, Vaynard; stake: who may say what was seen. Needs: a findable thing (G3).
3. A hard winter nobody caused: lord, Church store, southern tenants; stake: who is fed first. Needs: outside cards (G1).
4. The day a long-given thing is said aloud (the south owes no blame): Vossen, a northern house; stake: a tenet opening. Needs: E1, E2, E3.
5. The end told twice: a winner's captain and a shut-out elder. Needs: ending content (G4) and E5.

UNACCOUNTED: none
