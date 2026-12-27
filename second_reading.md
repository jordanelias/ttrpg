# Second reading of wave 1

Every fault of wave 1 tried again by someone who did not build it, in worlds 0, 1 and 2, on the merged game (`1257f0a9c`), against the game before the wave (`401adbd5e`). Read on 27 December 2026. Nothing was changed.

Figures given as 4 / 3 / 2 are for worlds 0, 1 and 2.

## The page

**Eight of the wave's ten repairs are in this version. Five are met. Three are met only in part: agreements, the ways of doing things, and the Church's courts. The two battle repairs (even sides, unit size) are not in it, so they are not read.** A small extra repair, that a person's own failure is no wrong done to them, is met.

**The largest surprise: two repairs work against each other.** The agreements repair was read before the repair of the ways of doing things (FORMS) joined it. Together, far fewer agreements reach the other person than either pull request says.

| Fault | Before | After | Verdict | What a player would notice |
|---|---|---|---|---|
| People give up what they want (AIMS) | 54 of 110, 47 of 108, 48 of 107 aims kept after a season | 103, 98, 98 kept | **Met** | A person who wanted something in spring still wants it in summer. By the end of the second season it is just under nine in ten in worlds 1 and 2, and people keep adding new aims |
| Every agreement, challenge and order is of one kind (FORMS) | all 98 agreements homage, all 46 challenges "until one yields", all 71 decrees blank | agreements: 30 farms and 21 homages; no decree blank; 47 of 48 challenges to first blood, 1 to the death | **Met in part** | Decrees now say something: charters, land, staples, commissions. But duels are nearly all of one kind, and nobody at war offered peace in two seasons |
| Towns taken or burned in peacetime (OCCUPATION) | 3 / 4 / 3 towns taken or burned in a season by people no army had brought, the first on day 1 | 0 / 0 / 0 in two seasons; every town taken had been marched into | **Met** | Nobody loses a town because a stranger lives in it |
| Papers never reach the other side (AGREEMENTS) | 0 of 98 handed over; none in force | 11 of 51 handed over in the first season, 2 in force; 27 of 143 and 4 after two | **Met in part** | When two people meet, the paper does change hands (11 of 11 in the first season, 27 of 29 over two). But most papers are now written to someone who is elsewhere, and those are almost never delivered |
| A case names no court (COURT NAMED) | the King's case against Baralta: no court, refused 20 times of 20 | court named; Baralta condemned 15 / 11 / 10 times of 20 | **Met in part**: yes for the King, no for the Church against Baralta | The King can bring a duchess to judgement. The Church cannot reach her; it can reach Vaynard, and rarely wins (2 / 2 / 1 in 20) |
| Soldiers empty the fields (HEADCOUNT) | 25 / 9 / 18 heads of 110 off the land for 9,925 / 3,750 / 7,249 soldiers; 15 / 5 / 15 towns short of hands | 1 / 0.4 / 0.7 heads; 4 towns short, the same 4 as with no soldiers at all | **Met** | A town that sends 225 men loses 225 men's work. Hunger comes later |
| Hungry towns cannot ask or rise (OWN HUNGER) | of 43 hungry crowds, 1 may petition | all 43 may petition; no crowd that has eaten counts as hungry | **Met** | Hungry towns write to their lord. They may riot only after a season without an answer |
| A war outlives everyone who can fight it (WAR'S HEIRS) | with no one left to wage them, 4 / 3 / 2 wars still listed as open while the game also said "no war" | the list and the question agree: closed with no heir, carried on by an heir | **Met** | A war ends when nobody is left to wage it, or passes to whoever takes the seat |
| Your own failure counts as a wrong done to you | on the same worlds, 6 / 9 / 11 quarrels came from the person's own failed acts | none | **Met** | Failing to question someone no longer makes you their enemy |
| Even sides; unit size | | | **Not in this version** | |

### Three things to know before saying yes to new stored results

1. **One stored file cannot be rebuilt today.** The tool that rebuilds the file the Godot port is checked against refuses to write in worlds 0 and 1. It plays each world twice, once recording what people were offered, and the two no longer match. Every act is the same. Only a label differs: on a meeting put off past the season's end, the note saying how it was chosen is blank in the recorded play. The fault is older than the wave; the wave made it show. It needs a small repair first.
2. **Most stored results that differ were already out of date before the wave.** See the second part.
3. **Nobody has yet read the merged game for more than two seasons with everyone acting.** The new long run is another session's.

### What surprised me

- FORMS and AGREEMENTS working against each other, above. With FORMS taken out of the merged game, 67 of 149 papers are handed over in a season and 35 are in force; with it, 11 of 51 and 2.
- The people a war is declared on do not hear of it. After two seasons in world 0, none of the five people of Varfell knew they were at war.
- A sentence of custody holds nobody. Baralta was condemned on day 55 and went on training, spying and burning papers.
- A person can be nearly dead and issue a challenge the same season.

---

# Second part: where my readings differ from the pull requests

| Pull request | It says | I read | Why |
|---|---|---|---|
| 957 AGREEMENTS | season 1: 155 finished, 65 handed over, 15 in force; two seasons: 294, 99, 39 | 51, 11, 2; two seasons: 143, 27, 4 | It was read before FORMS joined. With FORMS removed from the frozen tree I read 149, 67, 35. FORMS offers homage only to someone lower and not of the house, and offers farm leases, which are drawn up for people elsewhere. The card's own "wrong if" (fewer than half of finished papers reach the other side) is **true** on the merged tree: 19 in 100 |
| 962 FORMS | farms 13 / 13 / 11, homage 14 / 27 / 19; fingerprints `f1d9f714…`, `a222d5e1…`, `7d9045a6…` | farms 9 / 13 / 8, homage 4 / 8 / 9; `5dd6e443…`, `37ad7363…`, `1d4be272…` | Its table predates its last merge, which joined AGREEMENTS' rule on homage to its own |
| 962 FORMS | reversing the lists changes nothing | the same, in all three worlds | Confirmed |
| 950 AIMS | 101 / 98 / 97 kept, givings-up 14 / 13 / 13, letters 165 / 172 / 158 | 103 / 98 / 98, 14 / 18 / 16, 180 / 169 / 180 | Neighbours merged since. Letters are down 10 to 17 in 100, inside the card's quarter |
| 956 OCCUPATION | 18 seats could seize or burn before | 21 | I count each office once, empty ones included; the 16 pairs agree |
| 954 OWN HUNGER | heads at season 16, crowds only: 113 / 115 / 112 against 29 / 97 / 33 | 112 / 118 / 114 against 23 / 108 / 42 | One draw each, not a mean of four. Same direction. **The survival is HEADCOUNT's, not this card's:** with only this card removed I read 112 / 116 / 114. What this card changes is risings: 26 / 17 / 16 with it, 90 / 38 / 26 without |
| 948 HEADCOUNT | store short in 73.3 seasons in 100, then 6.1 | the same; but 4.2, not 1.4, with soldiers counted as none | The difference is in how the "none" arm is built; it does not touch the verdict |
| 958 COURT NAMED | King's case 6 ruled against of 10; the Confessor against Vaynard 4 of 10 | 15 / 11 / 10 of 20; 2 / 2 / 1 of 20 | More draws. Without the card: refused by every judge, 20 of 20 (worlds 0 and 1) |
| 961 own failure | quarrels held 731 to 672 and so on | on one and the same saved world the old rule adds 6 / 9 / 11 | Two separate plays drift apart; one world read by both rules does not |
| 964 speed | no result changes | the same: identical fingerprints in three worlds, two seasons in world 0 | Its times were not retaken: the machine was busy |
| 955 MEASURE | the tool works | its control reads 0 and its planted yes 6.4 points; 5 of 20 acts moved some next chance by a point or more, 15 changed what is offered next | World 0 only |

**Controls.** For each card I made a copy of the frozen tree with only that card's change reversed (for AGREEMENTS, only the hand-over). Each fault comes back in its copy:
aims kept 58 / 49 / 52; 16 occupied pairs and towns taken without a march; papers handed over 1 / 0 / 0; the case names no court; 25 / 9 / 18 heads off the land; 1 hungry crowd in 43 may petition. For WAR'S HEIRS and the ways of doing things the control is the tree before the wave.

**Not read:** the FORMS card's eight-season limit; the second-season effect of single cards beyond the two named in the third part; the Church court in any land but the two tried; the two battle cards.

---

# Third part: the stored results

"Out of date" means the stored value was already different before the wave. Nothing was re-recorded.

| Stored result | State before the wave | Moved by the wave? | Card whose code moved it |
|---|---|---|---|
| `_realm_goldens.py: BUILD[0]` | out of date | no: `cdc42683…` both sides | none |
| `_realm_goldens.py: SHIPPED` (6) and `CENSUS` (6) | out of date | yes, all | see the next table |
| `_realm_goldens.py: ARM_OFF` (6), `ONE_INTERACTION_SEASON_1` | out of date | yes by the same code; new values not read | the same |
| `oracle_pins.json`: the two registry digests | out of date | yes | `composition.json`: HEADCOUNT. `season_registries.json`: OWN HUNGER, AGREEMENTS, COURT NAMED, FORMS |
| `oracle_pins.json: slice1` build and starting sizes, 3 worlds | out of date | no | none |
| `oracle_pins.json: slice1` two idle seasons, 3 worlds | out of date | yes | **HEADCOUNT alone**: with it removed all three read exactly as before the wave |
| `oracle_pins.json: slice2` and `surface`, 3 worlds | out of date | yes | as `SHIPPED` |
| three battle fingerprints (`ci_golden_modes_check.py`) | two differ on this machine, `unit_field_mor0` and `cell_field_mor0` | no: the same readings on the tree before the wave | none; the wave's one battle change, in `armyrecord.py`, is not reached. This check is known to differ between machines, so GitHub's reading is the one to use |
| `sim_params.json` | **current** | yes, one value and its note: `enmity_floor` -0.08 to -0.16 | AIMS (`data/fixtures.py`) |
| `test_cp_t03_08_tend_on_the_wounded.py`: four names and `(54, 30)` | the count was out of date (54, 53); the names were right | yes, the names: nine now | AIMS, FORMS, OCCUPATION, OWN HUNGER and 961 each change the reading; HEADCOUNT does not |
| `runs/results.json` | current | no; its test passes | none |
| `canonical_sha__*` (7) | current | no; `freshness_gate.py` passes | HEADCOUNT re-pinned `module_contracts.yaml` in its own change |
| the other eleven exported files | current | no; every `--check` passes | none |

**In all, 33 stored values would change if re-recorded:** 20 in `_realm_goldens.py`, 11 blocks in `oracle_pins.json`, one in `sim_params.json`, one test's list. The wave moved 32 of them (all but `BUILD[0]`). Only `sim_params.json` and that list's names were right before the wave; the rest were out of date already.

**Which cards move a played season.** The fingerprint after one season, with each card alone taken out:

| Taken out | World 0 | World 1 | World 2 | The code |
|---|---|---|---|---|
| nothing (the frozen tree) | `5dd6e443` | `37ad7363` | `1d4be272` | |
| AIMS | `65b83a4a` | `86102a49` | `62788ccc` | `decision/choose.py::pack_scenes`; `fixtures.py: enmity_floor` |
| FORMS | `2798f225` | `920ecf36` | `8c71703f` | `choose.py::settle_and_order`, `options.py::_form_fan` |
| OCCUPATION | `0788c546` | `31b57cbe` | `b6b6b82e` | `world_q.py::occupies`, `::occupying_faction` |
| AGREEMENTS (hand-over) | `cb2f65a6` | `9c4d7813` | `fc1f2657` | `choose.py::pack_scenes` |
| HEADCOUNT | `76228561` | `f035a8b2` | `32f352a7` | `world_q.py::labour`; `armyrecord.py::under_arms` |
| own failure (961) | `5fc9c481` | `15826dd2` | `9aca0dc8` | `person_q.py::_Filed.deeds` |
| COURT NAMED | `269cd743` | same | `448b0696` | `effects_information.py::_eff_open_case` (no case was opened in world 1) |
| OWN HUNGER | same | same | same | nobody is hungry in the first season; **after two seasons it moves worlds 0 and 1** (`339d190b`, `1d012b6e` against `4f0eb55f`, `4dac9593`): `world_q.py::short_here`, `::riot_place` |
| WAR'S HEIRS | same | same | same | no declarer lost a seat; the same after two seasons in worlds 0 and 1 |
| speed (964) | same | same | same | |

**The known failing tests.** The season and battle lanes, with the stored-value tests, on the frozen tree: 17 failed, 4,280 passed; with the two pin tests run apart, 19 failures. They are the 19 already known, and no other test fails.

| tests | what they are |
|---|---|
| `test_go07_canonical_digest` (2), `test_scene_sequence`, `test_task_draw`, `test_oracle_pins` (2), `test_cp_t03_08…rem52s_fall` | **7: an out-of-date stored value** |
| `test_mass_battle_partition` (5) | **real fault**: the same men in more bodies win 0 to 4 in 100 or nearly always. UNIT SIZE |
| `test_mass_battle_contact_draw…shifted_by_a_fraction` | **real, tiny**: rounding in the twelfth decimal. No card |
| `test_staged_goals…arc47` | **real fault, or a case the game has outgrown**: nobody may judge the King. MOTION is nearest |
| `test_cr17_odds_weighting` (3) | **open question**, H-1482: a choice temperature of 0.25 also passes the rule; the game uses 0.1 |
| `test_in62…pursuit_share` | **a target the game misses**: 119 of 276 against 146 with the control, as before the wave |
| `test_regard_unit…strong_loyalty` | **asks about a setting the game does not use**: 112 of 200, as before the wave |

**The file that cannot be rebuilt.** `python tools/export_oracle_pins.py --build` refuses on the frozen tree: "surface.seeds.0.content_hash, surface.seeds.1.content_hash is not its slice 2 hash". Before the wave it wrote. In world 1 the two plays make the same 3,867 acts; the only difference in the whole world is the `decided` note on two booked meetings of `p_npc_002`, `draw` in the plain play and blank in the recorded one. The recorded play goes through `decision/sheet.py::development_space`, which drops `decide` on purpose; `World.booked` keeps the note over the season's end (`state/world.py:742`), so it reaches the fingerprint. The merge before FORMS (`628e536ab`) agrees in world 1 both ways; FORMS only changed who had a meeting waiting. World 0 was not traced. No card owns it; TOOLS is nearest.

---

# Fourth part: where each chain of wave 2 stops today (world 0)

Paths are under `engine/season/`. "Played" means everyone acting for two seasons; "by hand" means I made the first step myself.

### A town asks for help (PLEA, RISING)
Played. Four towns starve from the second season, three because war cut them off. Six hungry crowds write to their lord on the first day; the letters reach him in 3 to 10 days.
**It stops at the lord.** The paper is `{terms, to, from}`: it names the town, not the cause or what is wanted (`loop/effects_information.py`, the petition's mint). The lord holds it (`queries/world_q.py::petition_ignored_by` names him) and answers none of the six. The one row that answers a held petition offers `transfer` or `open_case` (`rosters.yaml: occasion_answers.petition_held`): Magnus Vaynard is offered one gift of grain for Yrnastead and does not take it; Björn Holdar is offered nothing that helps his two towns. There is no way to refuse.
**The second stop is the rising.** No crowd rose in two seasons. Of the seven crowds still hungry at the end, five have left the town they wrote about and one never wrote; `world_q.py::has_asked_and_not_risen` asks for a plea about the place where they stand now. One may rise.

### A wrong comes to court (COURT, SENTENCE, ARREST)
By hand: Sigrid Torsvald wounds Gerik Strand at court, before others. The King and two more who saw it are offered a petition or a challenge; the King, who can judge, is also offered a case. He opens it and it names its court.
**First stop:** the case waits with no date (`world_q.py::slot_for` finds no sitting) until someone convenes one, and nobody is called because of it.
**Second stop:** the sentence. Baralta, condemned by the King on day 55, is held on paper on his seat (`loop/effects_information.py::_disposal`) and loses the use of her own: four orders the same week are refused. But no one takes her. The King's warrant is issued and no arrest follows; she trains, spies, and burns a paper.
Played: three cases were opened, two dismissed and one decided. `convene` was refused 11 times.

### A war is fought and ends (WAR AND PEACE, TOWN WALLS)
By hand: the King declares war on Hafenmark, his marshal marches into a Hafenmark town unopposed and takes it.
**First stop:** the Duchess is not told, of the war or of the town, that day or in the season that follows.
**Second stop:** nobody is offered a peace. A peace is offered only on a question about the war itself (`decision/options.py::_form_fan`, reason `war_other_side`), and neither head is asked one: nothing marks the aim as met.
The last steps work if made by hand: the Duchess's letter of peace reaches the King, he is offered the answer, accepts, and the war closes that day in both lists. The town stays his. Taking a town asks nothing about prisoners, and none were held.
Played: the two wars of the first season are still open after the second.

### A seat falls empty (SUCCESSION)
By hand: the Duke of Varfell and the Duchess of Hafenmark die on day 1.
**It stops at the news.** After two seasons nobody knows of either death: `person.died` has no reach (`epistemic.py::_ch_reach`; ruling A-33) and nobody was in the room. That the seats are empty is known to 3 and 7 people. `world_q.py::heirs_named` offers a claim only to someone who holds a listed title and has heard. Nobody claims. All 14 of their lands, titles and armies have no holder. The only attempt is the King's offer of Varfell to an outsider, which failed.

### A wound (WOUNDS)
By hand: the King and his marshal are set at 60 of 1,000. They mend 50 a season (`loop/matter.py`, the body pass), so about nineteen seasons to be whole. Neither keeps to bed: they spy, convene courts and train, and the marshal issues a challenge.
**It stops at the choice.** Nothing in what a person is offered asks how badly hurt they are.
Played: 7 of 46 are at or under 100 after two seasons (4 and 1 in the other worlds); before the wave 11, 8 and 8.
**Lost battles:** two fields were won against people of name; nobody was held. A field never takes a prisoner (`loop/effects_combat.py`; only the separate `capture` does), and no capture was made.

### News of a great event (NEWS, AFTERMATH)
Played, of 46 people of name:

| event | who knows after two seasons |
|---|---|
| Altonia declares war on Varfell | 3; none of Varfell's five |
| Altonia takes Sundfjord | 2; not its lord, the Duke |
| four towns begin to starve | nobody by news; the lords learn from the letters |
| a court decides a case | 10 |

**It stops in two places.** The fall of a town reaches only that town, and a hunger nobody (`epistemic.py::_ch_reach`). A declaration of war should reach the whole realm, but each hearer must then pass the draw made for bystanders who might notice a deed (`notice.py::notice`, asked in `loop/witness.py::witness`). For Altonia, outside the realm, the reach is its own land alone.

---

# Fifth part: the carried items

Part 7 says 183 items are unchecked and does not say which 40 were drawn, so all 220 recorded as fixed or overtaken were read by five readers. I opened the lines of the main ones myself; the rest rest on one reader. **24 are still present in whole or part, 2 cannot be told by reading, the others are gone or concern the process.** Several name one fault.

| item | what is still there | where | card |
|---|---|---|---|
| G2-006 | the newest member with a graded pledge is read as head before the seat's holder. In the six worlds I checked it named nobody wrongly | `queries/world_q.py:8164` | WAR AND PEACE (BND-026) |
| E1-018 | a wrong done to oneself weighs nothing; the ruling that a struck person keeps the grudge is not built | `queries/person_q.py:1083` | OWN DEED (BND-058) |
| P3-053 | a levy still needs a council's leave | `verb_table.yaml`, `requisition`, `licence` | LEVY (CRT-009) |
| E3-009 | a beaten defender is not moved off the field unless the winner may command them | `loop/effects_combat.py:1018` | ROAD AND HOME (WAR-088) |
| E3-116 | how strongly a sentence was won is stored and read by nothing | `loop/effects_information.py:1352` | SENTENCE (no row) |
| P3-052, P3-096 | order kinds are read only to check one name; the sentences listed for offences are read by nothing | `data/content.py:4` | ORDERS; SENTENCE (CRT-017) |
| G2-049 | a failed throw adds a leg on an open road for a healthy traveller | `loop/effects_migration.py:112` | COURT (its text on decision D7) |
| E1-057 | winter is the same as every other season | `rosters.yaml:2950` | FIELDS (PLAY-22) |
| G4-031 | duellists' schools and techniques never reach a duel | `seam/wrappers/combat.py:395` | not in v19; LAST WORD (DUEL-025) |
| E3-039 | the journal and the recap are not shown to a player | `queries/person_q.py:4296`, `harness/chronicle.py:451` | WORDS (WLD-031) |
| P3-097 | the two outside cards are missing | `deck/` | SITES |
| M3-098 | the want column still holds requirement text | `npcs.yaml:38` | WANTS (REC-030) |
| M3-067, B1-027, G2-008 | nothing prompts a person to draw a conclusion within their reach | `rosters.yaml:5864` | none; left out of v19 as PROMPTS/4; INQUIRY nearest |
| P5-034 | no occasion for being summoned, dearth, sickness, instruction or failing together | `rosters.yaml: occasion_answers` | TORN GROUND for the last two; none for the rest |
| P3-068 | nothing prompts a lord to retain someone | `rosters.yaml: occasion_answers` | none; OFFERS has the offer (CHO-009) |
| E4-058, E1-046 | no one weighs danger to themselves when choosing; the setting was deleted on purpose on 17 December | `decision/choose.py:600` | none |
| G1-085 | everyone chooses once as a stretch opens, before its days are played | `loop/driver.py:440` | none; CHO-024 was dropped |
| M2-074 | the pinned file for the port is stale | `engine/engine_params/oracle_pins.json` | point 1; TOOLS |
| P4-028 | a battle moved a tenth of a cell differs in the twelfth decimal, so an exact test fails | `tests/valoria/test_mass_battle_contact_draw.py:237` | none; BATTLE TIDY nearest |
| G2-005 | an old report still says a lie can never be found out; the code is fixed | `verb_premise_check_part5.md:24` | none |

**Cannot be told by reading:** E3-043 (the other repository); B1-073 (whether anyone dies in eight seasons; nobody did in two). A third, X-11, I settled by the played world: `restore` worked 8 times of 19 and `revoke` 4 of 10, so it is gone.
**Row REC-005** (the war repairs of closed pull request 911): all six are on the frozen tree. The one helper not found, `_holder_as_of`, was replaced by `_governor_at` (`queries/world_q.py:11986`).
