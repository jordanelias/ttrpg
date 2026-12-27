<!-- Working table of one slice reader, 27 December 2026. Reference; not ruled. Its findings are unified in ../02_register.md, which governs where they differ. Row ids: A content papers and the v19 basis; B coordination and verb papers; C era, strife and content-suite papers; D the November docket; E audits and reviews; F the harvest of all sessions; G sessions; H working pages; I playability files; S1, S2 the sample stories. $S is that reader's scratch folder; its scripts are in ../runs/ where they are kept. -->
# SL bonds: slices "bonds" and "duels"

Read: every whole row of both packs (306 + 125), pointer rows skimmed (the two long pointer lists in part), both issue files, the cards named, the code at the call sites below. Probes: `runs/slice_bonds_1..4.py`. N = notable, S = in service. w/b = writing / building.

## bonds

**Verdict:** lacks 4 things nobody or nearly nobody had named (ties are unknowable to others; affection from play moves no judgment; quarrels die with their holder; no love), on top of the known list.

**Reads today (opened):** `person_q._bond` (stored stance + oath + `kin_bond` 0.5), `person_q.tied` (belief in a friend, `tie_gain` 0.5), `boot/realm.py::seed_relations` (21 `bond:` claims, holder only) and `::seed_kin` (14 edges, 7 pairs, no claim), `decision/options.py` kin release rule (:120), `effects_information._eff_tie/_eff_conspire`, `_eff_give` (a small warming row), `goals.yaml`.

**Could read and never gets:** a `tie`/`kin` as a claim someone else can hold and tell; `tied` in `_bond`; registry `relations:` grounds `feud`/`patronage`/`rivalry` (read only as a teller discount); the estate hand-over, which passes things and no feeling.

**A player expects and does not find:** to know who is whose; to be jealous, loyal, torn; an enemy's son who remembers; a benefactor you cannot bring yourself to betray; someone you love.

**Stories that lean on it:** hostage and ward stories (S1-031, S2-016), mother against son (S2-050), estrangement (S2-052 / Arc 47), spouse's secret life (S1-079), Vaynard–Maret (G-095), marriage arcs (S2-069). All lean on a tie that others can see or that changes a choice.

### Gaps

| short name | what is missing: feel/want → do → act | breaks at | whom it moves, to what | N/S | finders (ids) | covered now by | w/b | size | NEW? |
|---|---|---|---|---|---|---|---|---|---|
| Ties nobody else can know | Who is friend, sworn man, plot partner or kin of whom is in no third head. A player feels suspicion or jealousy, wants to expose, court away, or strike through the loved one; none can form. Kin ties are engine edges with no claim at all (`boot/realm.py::seed_kin`); 21 `bond:` claims, each held by its holder only. RUN: after A befriends B, two bystanders remember only 'A formed a bond' plus an opaque edge id; B is not told it is B | 2 KNOWN | every third party: to jealousy, caution, approach through the tie, 'you are his man' | notable | none for the gap itself (near: D-226, F-362 on rumour) | nothing. CAST writes more ties and PACTS writes marriage ties; neither makes any of them known | building | M | **YES** (run) |
| A friend made in play is not on your side | Want to take a friend's part; do: resent who hurts them. `queries/person_q.py::_bond` weighs a wrong done to X by the stored stance, an oath and kin only; the `tie` act is read for how far you believe the friend (`tied`), and affection earned by deeds is never read. RUN (act forced): a wrong to the new friend weighs 0.88 against a stranger's 1.0, the old dislike deciding and the friendship counting for nothing | 4 JUDGED | the friend: to anger, side-taking, a choice between friend and lord | notable | C-117, C-161, E-025, E-201, E-274, A-175, H-156, F-229 | STRAWS' friend row (prompt on arrest/wrong/spoken against; friend = 'thinks well of and tied') adds a prompt, not a weight; death of a friend is in neither it nor AFTERMATH | building | S | part new (the reader is named nowhere; the fault is known) |
| Friendship itself barely happens and is one-sided | A player expects two people to become friends, know it, and fall out. 1 and 2 live ties after a season (run, 2 worlds), none mutual; directed, the other has no say; offered to absent people | 1 EXISTS | both: to loyalty, later betrayal | notable | E-266, C-162, G-077, F-442, F-279, B-108 | OFFERS / REFUSALS (absent people, BND-004); nothing gives a reason to befriend | both | M | no |
| Love | No affection that is its own reason: no lover, courtship, rival suitor, affair, or a match someone resists. Feel longing or jealousy → elope, protect, betray a house for them. PACTS marriage is a treaty between houses | 1 EXISTS | two people and both houses: to defy duty; bears on caste (who may love whom) and royal order | notable | S2-050 (kin against office, nearest); S1-049 | nothing; no card and no row names love | both | L | **YES** |
| Marriage, betrothal, births, the household | Want to bind houses or keep a child → give in marriage, refuse, annul; a household has no head | 1 EXISTS / 6 | families: to alliance, refusal, inheritance quarrels; royal order, faith (rite), caste | notable | A-157, B-038, B-084, E-004, H-063, S2-069, A-493, A-307, A-381, C-070, C-074, C-060, G-009, G-014 | PACTS (marriage as a pact, no child, built last and may be cut); SUCCESSION (age of majority). Births closed (ED-WR-0011) | both | M | no |
| Family ties are five families | Feel for your own → hesitate, avenge, plead, claim | 1 | kin: to grief, side-taking | notable | A-169, A-269, D-017, E-019, F-228, H-143, A-339, G-015, S2-134, S1-079 | CAST (at least 30 of 46, invented ties marked) | writing | S | no |
| A quarrel dies with its holder | Feel your father's wrong as yours → carry on the feud, or end it by marriage or payment. Heirs receive Records and land only (`estate_object_kinds`); stance rows and memories die with the person | 7 RETURNS | heirs and the enemy house: to inherited enmity or a settlement; royal order | notable | near: A-014, H-028, B-060 (no old grievance at build) | nothing. AFTERMATH prompts the kin to 'avenge' the death, not to take up the dead one's quarrels | building | S | **YES** |
| Kindness, rescue and teaching bind nobody | Feel owed → repay, stand by, forgive for their sake. A gift warms by hundredths; `train` writes a skill and no record of who taught whom, so no master, pupil or school exists | 4 | the helped: to loyalty, a debt of honour, pain at betraying a benefactor | notable | F-275, H-142, F-134, F-186, H-158, F-848 | OWN DEED / regard rows (BND-032, WAR-134: kindness credited to giver). LEVERAGE counts a gift for one season. Teacher-pupil: nothing | building | S | part new: no teacher–pupil bond is recorded |
| Grief and loss | Lose someone or something held dear → withdraw, swear, change. A death ends no oath, the dead are still argued with | 6 | the bereaved: to mourning, vow, changed aim | notable | C-135, S1-081, E-366, E-349, C-261 | AFTERMATH (kin, heir, sworn are told and prompted; friends are not). Mourning and burial left out (part 9) | building | M | no |
| Nobody can be pressed | Fear → yield, or turn on the one pressing | 5 USED | the pressed: to submit, flee, hate | notable | A-153, A-195, E-002 | LEVERAGE (secret or fear only; debts refused, ED-SC-0035) | both | M | no |
| Betrayal, loyalty and vows that bind | Keep or break faith with a person → pay for it. Loyalty never moves; no dated vow; silence toward a follower is no abandonment | 4/6 | followers: to drift, desert, defect | notable | S1-013, S1-014, S1-058, S2-119, S2-124, S2-159, E-086, S2-034, S2-094, S2-095 | OWN DEED in part; loyalty-to-creed movement unruled | building | M | no |
| Refusal and being turned down leave no mark, or the wrong one | Feel slighted → remember, not ask again | 6 | asker: to resentment | notable | F-440, F-627, F-628, F-695, F-742, F-849, F-838, F-845 | OWN DEED (BND-030, -018, -008), CHOOSE/OFFERS (BND-036) | building | S | no |
| Agreements never bind | A sworn word → rely, accuse of breaking it | 6/3 | both parties: to trust, then outrage | in service | F-005, F-013, F-113, F-286, F-444, F-497, F-593, F-625, F-689, F-693, F-694, F-754, E-112, E-160, E-183, E-184, E-335, F-817, B-188, B-224, B-263, A-346, A-365, F-624 | AGREEMENTS, FORMS | building | M | no |
| Broken grant and accord not felt | Lose what was given → refuse, rise | 6 | town, house: to revolt | notable | A-030, A-124, A-146, E-064, F-623, F-659, F-660, F-822, A-395 | STRAWS (broken grant); ROAD/AGREEMENTS (passage); CHARTERS none | both | S | no |
| Plots go nowhere or outlive their target | Want someone brought down → one deed with others, or be betrayed by a partner | 6 | plotters and target | notable | F-014, F-064, E-135, E-136, E-157, E-256, E-257, E-216, B-265, F-441, F-688, F-821, E-339 | MOTION (ripe plot → motion), QUARRELS; murder by plot (approved 16 Dec) has no card found | building | M | no |
| Nobody can join a house; factions only shrink | Want to belong, or leave a master for another | 6 | joiner and both houses | notable | B-112, B-194, B-267, E-107, E-193, E-215, E-267, F-305, E-276, C-151, G-111, E-048 | JOINING | building | M | no |
| Offers to the absent and hopeless acts | (plumbing behind every bond) | 3 | — | in service | B-264, E-258, F-626, F-686, F-690, F-691, F-748, F-755, F-840, A-475, E-346 | OFFERS, REFUSALS | building | S | no |
| Grudges fade, freeze or cannot be forgiven | A wrong → nurse it, forgive it, make amends; no list of amends | 6 | both | notable | E-162, E-363, F-117, F-144, F-401, F-402, F-527, F-528, F-529, F-564, H-094, B-122, B-225, C-231, E-371 | STRAWS (lapse), OWN DEED, regard rows (BND-019, -041, -045) | both | M | no |
| Named people want nothing of their own | Want → pursue, lose, be stopped | 4 | each cast member | notable | A-215, A-518, A-519, F-032, F-034, F-224, F-225, F-271, F-277, F-324, F-335, F-720, F-757, F-816, F-841, F-878, F-886, C-136, C-140, C-163, C-245, C-257, E-042, F-222, F-563, F-207, C-308, C-309 | WANTS, AIMS, LADDERS; arcs/beliefs/flaws/secrets still have no home (MATTERS takes secrets) | both | M | no |
| Great events move nobody | A death, seizure or ruling → victims and lord act | 5 | victims, kin, liege | notable | E-072, E-349, E-350, F-855, C-106, C-118, C-222, H-146, C-209 | AFTERMATH, ANSWERS | building | M | no |
| Turning points of a life | See something → become other (stage of knowing, loyalty gauge, violence at a hearing) | 6 | the person | notable | C-103, C-139, G-095, S2-052, S2-083, S2-097, S2-032, S2-011, S1-056, S1-057, S1-062, S1-071, S1-031, B-135 | mostly none (ED-IN-0225 bars arc carriers; WARD = PACTS; secrets = MATTERS/LEVERAGE) | both | L | no |

### Judged not a content gap (or built / ruled / refused)

- needs goods, coin or households first: A-031 A-077 A-084 (no coin/credit), B-238 (standing rules, open for Jordan)
- refused or ruled out: A-091 (progress counters), C-120 (pledging to news, fallback not built; restriction is a filter, not content) C-159 E-273 E-359 E-364, A-485 (superseded)
- held: threadwork / knot: D-098, E-268, F-116, F-122, F-190, F-220
- parameter, value or calibration, not content: A-266, C-280, C-328, C-331, C-332, D-013, D-081, D-200, F-081, F-183, F-206, F-518, F-520, F-521, F-523, F-561, F-749, I-040, I-094, I-099, I-103, I-104, C-175, E-369
- a showing / UI matter (others' character and regard not shown): I-006, I-105, I-106, I-113, E-283 (caught liar seen; TELLING)
- code fault or plumbing, owned by a card: B-215, B-248 (kin released without cause; BND-046), F-212, F-540, F-546, F-553, F-587, F-629, F-692, F-718, F-719, F-797, F-803
- missing people, acts, names or records belonging to another slice: A-158 (wards: PACTS), E-005, A-171, A-166 (belongings left out, part 9), A-201 (SUCCESSION), E-015 (extortion: LEVERAGE), E-043 (grudges: OWN DEED, FIRST QUARRELS), F-284 (creation), F-291 (liking sign), F-307 (BND-046), F-330 (arc cards, carrier refused), F-337 (crowds: SIDES), F-339, F-506 (WANTS adds them), F-622 (name conflict), F-877 (C4 ruled, ED-WR-0112), G-079, G-088, G-114 (OWN DEED/JOINING part), H-045 (occasions: GATHERINGS), H-119 (offers: PACTS), I-017, I-034 (settlement spokesman: offices), I-111 (knots), I-115 (births closed), I-134 (crowds cannot join: design), F-135 (forgive priced low)
- other slices: crown/risk breakers, custom, peoples, leaders, sorting: A-297 (forge text: FORGERY/WORDS), A-304 (nobody heals), A-386, A-471, A-474, A-489, A-491, A-492, A-525, A-530, A-539, A-543, C-071, C-072, C-273

### Scenes this slice could stage, and what each needs

- **The exposed friendship:** two people of opposed houses, a third who finds out, both liege lords; at stake an office. Needs: ties that can be known and told, a friend weighed in judgment.
- **Torn:** a sworn captain whose lord arrests the captain's friend. Needs: friend made in play weighs beside the oath.
- **The heir's inheritance:** a dead duke's child meets the duke's old enemy. Needs: quarrels that pass down; kin known.
- **The match resisted:** two young people, two heads of house, a truce hanging on a marriage. Needs: marriage pact (PACTS) and an affection that is its own reason.
- **The benefactor accused:** someone once nursed or taught by the accused sits among the accusers. Needs: who saved or taught whom remembered.
## duels

**Verdict:** the fight works and its aftermath is being carded; what it lacks is a reason worth fighting over, an audience that knows the reason, and anything a person can choose about another (stand in, spare, run).

**Reads today (opened):** `decision/options.py` `_duel_context/_enmity_context`, `person_q.holds_dispute/dispute_grounds`, `loop/effects_information.py::_eff_challenge`, `seam/wrappers/combat.py::combat_input` (kits, attributes, terms, odds), `loop/effects_combat.py::_eff_kill/fight_ending/_marks/_harm`. Season fills no tradition or technique (`queries/inputs.py` fields exist).

**Could read and never gets:** the grounds it already stores (`GROUNDS_KEY`) as something said aloud; `Seen.marks` for a maim; `traditions`/`techniques` on the combat input; the fight trace (blows, shaken, rallied) that no reader takes.

**A player expects and does not find:** an insult answered; a champion; mercy asked and given; a scar with a story; a school whose people stand up for each other; running away.

**Stories that lean on it:** Ehrenwall's coup and Torsvald (honour, mutual silence), Arc 39/40 (protection by peer recognition, S2-034), any arc where a lord is challenged; The Wound Economy (story 53).

### Gaps

| short name | what is missing: feel/want → do → act | breaks at | whom it moves, to what | N/S | finders (ids) | covered now by | w/b | size | NEW? |
|---|---|---|---|---|---|---|---|---|---|
| Duels are fought over nothing, and nobody knows what about | Feel insulted, wronged, betrayed → call them out, and the room takes sides. RUN, seeds 0 and 1, one season each: 18 and 14 call-outs; the grounds are 'gave up a cause or oath' (11 of 18; 6 of 14), 'a lesson failed', 'surveyed a faction', 'spoke', 'declined an interview', 'refused a friendship', 'declared war'; of 32 call-outs one rested on a hurt to the challenger and none on a death or a taking. `person_q.holds_dispute` counts any deed the challenger's creed frowns on. The `challenge` record holds private claim ids, so the challenged and onlookers never learn the cause | 4 JUDGED / 2 | challenger: only to what a person would fight for; challenged and witnesses: to defend, apologise, take a side | notable | none (near: DUEL-026, DUEL-021; the tie DUEL-002) | DUELS ('laughed off only for a reason') and FORMS ('first blood unless the wrong is grave') both rest on this reading and neither changes it | building | S | **YES** (run) |
| An insult cannot be a ground | Be mocked, slandered, called coward → demand satisfaction or sue. What was said is in nobody's memory; no deed kind is an insult; no nameable honour to lose | 1/3 | the insulted and their house: to challenge, feud; caste (whose honour counts) | notable | B-230, F-071 | nothing (held for Jordan's design, D-254/F-071; B-230 records 'an insult is a ground' as ruled: the two disagree) | both | M | no |
| Nobody can stand in for another | The old, hurt or highborn want someone to fight for them; a follower wants to → a champion is named, or refuses | 5 | lord, champion, both houses: to gratitude, shame, a life risked | notable | none | nothing. WOUNDS bars the near-dead from duels, which leaves them no answer | building | M | **YES** |
| Sparing a beaten enemy is a die, not a choice | Stand over them → spare, finish, or ask a price; the spared feels debt or worse shame. `left_for_dead`/`spared` are the mortal draw's bands (`fight_ending`) | 5/6 | victor, loser, loser's kin: to mercy remembered, or hatred | notable | none (F-025 asks only if a yield-fight may kill) | nothing; DUELS 'for Jordan: whether winning brings anything' | building | M | **YES** |
| A maim nobody can see | Meet a one-armed captain → ask who did it, fear or pity, pick the fight now. Others see heritage and post only (`epistemic.py::_term_marks`; the `marks` roster is open); the hurt body is observed by the actor alone | 2 KNOWN | everyone who meets them: to pity, contempt, opportunity, a remembered enemy | notable | none | WOUNDS keeps the mark (fight to the death only) and shows nothing of it | building | S | **YES** (socket: `Seen.marks`) |
| Winning and watching a duel count for nothing | Win → be feared or honoured; watch → remember who yielded | 7 | winner, onlookers | notable | E-320, F-227, E-196 | DUELS (onlookers remember the winner), OWN DEED (loser's mark); no prize, office or claim | building | S | no |
| A decided duel settles nothing | Fought it out → let it rest | 6 | both | notable | E-321, F-218, F-060, C-255 | DUELS, ED-SC-0097 forgiveness | building | S | no |
| The player's own fight is not theirs | Choose to press, yield, spare, run | 5 | the player and whoever watches | notable | E-325, F-806, D-112, I-070, F-813, B-129, I-069, C-297, C-298, D-110, E-324 | DUELS shows odds; PAGE; choice inside a bout not carded | building | M | no |
| No flight | Be beaten → run, and be hunted or called coward | 6 | loser, pursuer | notable | F-100, F-573 | carried by name in LAST WORD; no card | building | M | no |
| Wounds: cost, recovery, self-defence | Hurt → keep to bed, be nursed, be struck while down | 6 | the hurt, their enemies, their seat | notable | C-134, E-227, E-305, E-319, E-337, E-354, F-403, F-447, F-475, F-509, F-510, F-572, F-589, F-639, D-111, F-460, F-834, E-094 | WOUNDS | building | M | no |
| Arms and traditions of arms say nothing about who a person is | Feel pride in a school, a master, a blade → seek a teacher, despise a rival school, inherit a sword. No tradition or technique reaches a fight; no weapon is chosen; nothing personal is handed down | 1 | fighter, master, rival school: to loyalty, contempt, inheritance; caste (who may bear what) | notable | A-272, B-153, E-326, G-024, G-140, I-023, I-008, I-037, I-047, I-061, I-067, I-068, F-124, D-102, D-103, D-118, D-229, D-270, F-359, F-360, I-073, I-072 | nothing (declared deferred; ARMS is mass battle only) | both | L | no (the school-and-master social half is thinly named) |
| Edge cases that decide who lost face | Walk away or refuse → be thought coward | 6 | challenger, challenged | in service | F-239, F-248, F-515, F-599, F-637, F-640, F-666, F-138, F-101, D-258, F-411, E-322, E-318 | DUELS, FORMS, WOUNDS | building | S | no |
| Outrage against a person starts nothing | A killing by a known hand → victim's people act | 4 | kin, town | notable | A-014, C-097 | STRAWS (last straw), ANSWERS | building | S | no |

### Judged not a content gap (or built / ruled / refused)

- combat tuning, physics, armour table or weapon-model numbers (not content): B-275 (served_at fault; DUELS), C-322 (forecast ruled out), D-010, D-029, D-105, D-113, D-114, D-115, D-117, F-061, F-097, F-102, F-516, F-517, F-673, F-674, I-009, I-062, I-063, I-064, I-065, I-066, I-071, I-075, I-164, I-168
- stale: the season now sends kits and attributes (`seam/wrappers/combat.py::combat_input`, opened): D-104, D-106, D-107 (armour follows the kit; per-piece armour remains unbuilt), D-108 (shield: design choice)
- values owed per person / capability numbers: D-177 (Baralta heir: a name owed, LEAVE), D-014, D-020, D-165, D-166 (answered, ED-IN-0328), D-167, D-168, D-169, D-180, D-181, D-182, D-183, D-213, E-016
- assumption or record to check, not content: C-109, C-179 (death signature of a held duellist)
- held or set aside: A-181 (arc mechanisms, ED-IN-0225)

### Scenes this slice could stage, and what each needs

- **The call-out:** challenger, challenged, both lords, a room; at stake face and a life. Needs: a stated wrong done to someone, known to the room.
- **The champion:** a hurt ruler, a follower asked to fight, the follower's family. Needs: standing in; kin and oath weighed.
- **The beaten one at your feet:** victor, loser, loser's kin, the victor's lord. Needs: spare or finish as a choice; a life owed remembered.
- **The maimed returns:** someone marked meets the one who marked them among people who ask. Needs: a mark others see and can put a name to.
- **Two schools:** a master, two pupils, a rival master; at stake a post in the guard. Needs: who taught whom, a tradition a person holds.

UNACCOUNTED: none
