# Second reading of wave 1

Every fault of wave 1 tried again by someone who did not build it, in worlds 0, 1 and 2, on the merged game (`1257f0a9c`), against the game before the wave (`401adbd5e`). Read on 27 December 2026. Nothing was changed.

Figures given as 4 / 3 / 2 are for worlds 0, 1 and 2.

## The page

**Seven of the wave's nine faults were read here. Five are met; two are met only in part, agreements and the ways of doing things. The other two are battle faults (even sides, unit size): no repair for them is in this version, so they are not read.** The small extra repair (a person's own failure) is met.

**The largest surprise: two repairs work against each other.** The agreements repair was read before the repair of the ways of doing things (FORMS) joined it. Together, far fewer agreements reach the other person than either pull request says.

| Fault | Before | After | Verdict | What a player would notice |
|---|---|---|---|---|
| People give up what they want (AIMS) | 54 of 110, 47 of 108, 48 of 107 aims kept after a season | 103, 98, 98 kept | **Met** | A person who wanted something in spring still wants it in summer. By the end of the second season it is just under nine in ten in worlds 1 and 2, and people keep adding new aims |
| Every agreement, challenge and order is of one kind (FORMS) | all 98 agreements homage, all 46 challenges "until one yields", all 71 decrees blank | agreements: 30 farms and 21 homages; no decree blank; 47 of 48 challenges to first blood, 1 to the death | **Met in part** | Decrees now say something: charters, land, staples, commissions. But duels are nearly all of one kind, and nobody at war offered peace in two seasons |
| Towns taken or burned in peacetime (OCCUPATION) | 3 / 4 / 3 towns taken or burned in a season by people no army had brought, the first on day 1 | 0 / 0 / 0 in two seasons; every town taken had been marched into | **Met** | Nobody loses a town because a stranger lives in it |
| Papers never reach the other side (AGREEMENTS) | 0 of 98 handed over; none in force | 11 of 51 handed over in the first season, 2 in force; 27 of 143 and 4 after two | **Met in part** | When two people meet, the paper does change hands (11 of 11 in the first season, 27 of 29 over two). But most papers are now written to someone who is elsewhere, and those are almost never delivered |
| A case names no court (COURT NAMED) | the King's case against Baralta: no court, refused 20 times of 20 | court named; Baralta condemned 15 / 11 times of 20 in worlds 0 and 1 | **Met for the King; not met for the Church against Baralta** | The King can bring a duchess to judgement. The Church cannot reach her; it can reach Vaynard, and rarely wins (2 in 20) |
| Soldiers empty the fields (HEADCOUNT) | 25 / 9 / 18 heads of 110 off the land for 9,925 / 3,750 / 7,249 soldiers; 15 / 5 / 15 towns short of hands | 1 / 0.4 / 0.7 heads; 4 towns short, the same 4 as with no soldiers at all | **Met** | A town that sends 225 men loses 225 men's work. Hunger comes later |
| Hungry towns cannot ask or rise (OWN HUNGER) | of 43 hungry crowds, 1 may petition | all 43 may petition; no crowd that has eaten counts as hungry | **Met** | Hungry towns write to their lord. They may riot only after a season without an answer |
| A war outlives everyone who can fight it (WAR'S HEIRS) | with no one left to wage them, 4 / 3 wars still listed as open while the game also said "no war" | the list and the question agree: closed with no heir, carried on by an heir | **Met** | A war ends when nobody is left to wage it, or passes to whoever takes the seat |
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

**Not read:** the FORMS card's eight-season limit; the Church court in any land but the two tried; the two battle cards.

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
| `sim_params.json` | **current** | yes, one value and its note: `enmity_floor` -0.08 to -0.16 | AIMS (`data/fixtures.py`) |
| `test_cp_t03_08_tend_on_the_wounded.py` `(54, 30)` | out of date | see the tests below | |
| `runs/results.json` | current | no; its test passes | none |
| `canonical_sha__*` (7) | current | no; `freshness_gate.py` passes | HEADCOUNT re-pinned `module_contracts.yaml` in its own change |
| the other eleven exported files | current | no; every `--check` passes | none |

So one stored file that was right before the wave is wrong now (`sim_params.json`). The rest that are wrong were wrong already, and the wave moved most of them again.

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
| OWN HUNGER | same | same | same | nobody is hungry in the first season |
| WAR'S HEIRS | same | same | same | no declarer lost a seat |
| speed (964) | same | same | same | |

**The file that cannot be rebuilt.** `python tools/export_oracle_pins.py --build` refuses on the frozen tree: "surface.seeds.0.content_hash, surface.seeds.1.content_hash is not its slice 2 hash". Before the wave it wrote. In world 1 the two plays make the same 3,867 acts; the only difference in the whole world is the `decided` note on two booked meetings of `p_npc_002`, `draw` in the plain play and blank in the recorded one. The recorded play goes through `decision/sheet.py::development_space`, which drops `decide` on purpose; `World.booked` keeps the note over the season's end (`state/world.py:742`), so it reaches the fingerprint. The merge before FORMS (`628e536ab`) agrees in world 1 both ways; FORMS only changed who had a meeting waiting. World 0 was not traced. No card owns it; TOOLS is nearest.
