# Skills: for the builder

## Status: PROPOSED, 2027-01-01. Lane IN (reaches FA, SC, SE, FI, MB). Companion to `01_for_jordan.md`. Reference under `CLAUDE.md` §0.05.

Every number here is `[ASSUMPTION; Jordan to correct]` unless it is marked *measured*.

## 1. What the tree does now (read or run at `44ab363ac`)

| fact | how known |
|---|---|
| `law` reaches no outcome. No verb names it (`data/verbs.py::skills_without_a_verb`), so no lesson can teach it; `proceeding_moves` maps it to the rungs `procedure` and `definition`, but `sigma._rank_key` reads a map at the rite's FIRST issue, and every rite with an issue ladder opens on `fact` (`arrangements.yaml: rites`) | read; and run: every person given `law` 7, one season, seeds 0 and 1: the count of every act by verb and by seat is unchanged |
| `Present.rank` is one number a sitting: the same rank feeds making a case, answering, pressing, and resisting (`h.will + h.rank`, `T.will + T.rank`) | `proceeding.py::case_pool`, `::speech` |
| the module already marks each speech `raises`, `answers` or `presses` | `proceeding.py::menu` |
| no seat row names a `capability:`; nothing anywhere deposits a `capability:<skill>` claim, so `believed_capability` answers `None` for everybody | `person_q.py`, the comment above `CAPABILITY_CLAIM`; grep |
| acts through a seat in one season: the 14 town lords together 8 (seed 0), 8 (seed 1); all seats about 170, mostly the King's and Confessor's `covenant` and `issue` | run |
| lessons: `capability.raised` 33 and 27 times in two seasons, about 100 people | run, seeds 0 and 1. That is about 15 a season, or three ranks a head in 20 seasons. `_eff_train` does not read the teacher, and a step from 5 to 6 costs what 0 to 1 does |
| regard at build is 0 for most pairs, about 5 for a friend; a stranger of another house stands at -2, one in arms at -6 | run; `choose.py:486` |
| chance of Success or better, a `routine` act nobody opposes: attribute 3 rank 0, 40 %; 3 and 3, 59 %; 5 and 5, 75 % | `sigma_leverage.band_odds` |

## 2. The list

`references/descriptor_registry.yaml: capabilities` gains three rows; nothing else defines a skill.

| id | gloss | the cut: what dies without it |
|---|---|---|
| `rebut` | Answers another on the spot: turns a point, presses it, spoils its source. | the two debaters of section 4 become one |
| `management` | Runs stores, works, accounts and orders so that little is lost and things get done. | the main job of 19 of 65 seats reads no skill |
| `deceit` | Keeps a false thing looking true: a lie, a cover, a hidden paper. | the best pleader is the best liar. `lie` and `conceal` are about 230 acts a season, both unskilled |

**Ruled out before, and why it changes or does not:**
- `rhetoric` (D-U1-03) **stays out**: it differed from `argue` only in audience. `rebut` differs in the act, which the module already distinguishes.
- `insight` (ED-IN-0378) **stays out**: Attunement reads a person, and ED-FI-0061 rules hints to Attunement and Reason. Questioning is `inquiry`; Quintilian says the schools gave no instruction in it and that it came from talent or practice (5.7.28).
- `deception` (ED-IN-0378) was dropped because its detection draw was cut. ED-FI-0061 (2027-01-01) brings a draw back: the hint. The visit's design already needs the number, "a lie, less where lying comes easily to them" (`../2027-01-01-fieldwork-visit/02_for_the_builder.md` §4). So it returns as `deceit`, widened to `conceal`. It never adds to how persuasive a lie is: a lie stays an `argue`.
- Of the fourteen of 2026-10-28: `lore` is `law` or `inquiry`; `watch` is `inquiry` with Perception (the `notice` site); `reckoning` is `management`; `stealth` is `deceit` where it hides a thing. `craft`, `labour` and `fieldcraft` have no act whose result differs by them. `thread` is Thread Sensitivity's.

`management` is not the pursuit `stewardship`, which is care for dependants.

## 3. Verb cells (`verb_table.yaml`, `capability:`)

| skill | verbs |
|---|---|
| `management` | `issue`, `requisition`, `establish`, `build`, `found`, `transfer` if it ever rolls |
| `argue` | `confer`, `revoke`, `retain`, `oblige`, `conspire`, `give`, `utter`, `speak` (the last two from `copying`) |
| `law` | `determine` (from `argue`), `warrant`, `construe` |
| `deceit` | `conceal` |
| `command` | `marshal`, `order_unit`, and the other army acts that name none |
| none, and right | `tie` (from `copying`), `move`, `migrate`, `march` (the field reads `command`), `work`, `restore` (hands, not the lord's), `riot`, `commit`, `forgive` |
| left open | `train`: a teacher's skill was dropped from v19 (`part7`, GOODS/3) until lessons matter; section 7 reads the teacher's rank as a limit only. `seize`, `sabotage`, `raze` |

## 4. The social contest

What a person does, and what it rests on.

| doing | rests on | ground |
|---|---|---|
| making a case | `argue`; Reason and Presence by ground (R11, kept) | Wilson 1560, Book I: nature, then art, then "much practise" |
| answering, turning, pressing, spoiling a source | `rebut`; same attributes | Quintilian 6.4.5 (mediocre speakers famed "simply by their excellence in debate"), 6.4.8 (quick understanding), 6.4.21 (practised with a fellow student taking the other side); Bacon, *Of Discourse* ("weakest in the course, are yet nimblest in the turn") |
| knowing the rules | `law` | Quintilian 12.3; Cicero, *De Oratore* 1.167 to 1.200 against 1.234 to 1.255 (Antonius never learned it, and managed); *Brutus* 145 (Crassus and Scaevola). Elyot, *Governour* I.xiv: moots taught invention and arrangement, not delivery |
| questioning | `inquiry` | Quintilian 5.7.20, 5.7.26 to 28 |
| lying | `deceit`, against the hint only | Bacon, *Of Simulation and Dissimulation* |
| reading the room | Attunement | *De Oratore* 2.186. He calls it a labour of inquiry, so it is partly learned; kept an attribute by ruling |
| holding ground; temper; manners | Spirit; Spirit and Grace; Grace | Quintilian 6.4.10 |
| voice, bearing, moving a crowd | Presence, by `crowd_lean` | *De Oratore* 1.114 to 115: gifts of nature that art improves |
| friendly room, rank, proof in hand | circumstance | `bonds`, `power`, `items` |

**Build.**
1. `Present.rank` becomes a small map by the speech's kind: `raises` reads `argue`, or `law` on `procedure` and `definition`; `answers`, `presses`, `impugn` and `answer` read `rebut`, or `law` on those two rungs. Read at the rung being argued, not the first, so `_rank_key` and its refusal go. The chooser's menu reads the same map, so a person plays to their strength.
2. **Resisting.** A listener resists with Will and their own rank in the same kind. A JUDGE resists with Will alone, and `law` joins Reason in `validation` (how far they weigh the soundness of a speech and not the speaker's standing).
3. **A change of balance is needed.** *Measured* on a copy of the module with step 1's split, one neutral judge, all attributes 4, rank 5 in one skill and 0 in the other, 1,200 to 1,500 sittings a cell (standard error about 1.3 points):

| sitting | strong speaker opens | strong answerer opens | both 3 |
|---|---|---|---|
| set speeches, three turns each | 55 | 14 | 33 |
| open debate, six turns | 41 | 31 | 30 |
| questioning, six turns | 39 | 32 | 30 |
| questioning, `answer_level` major, `press_ob` 0 | 31 | 40 | 32 |

Put the last row's two values on the questioning and council rites as cells, not on every sitting. `press_ob` 0 is outside its registered sweep (0.625 to 2.5), so the sweep widens or the answerer is favoured another way.

## 5. Posts

`offices.yaml` gains `post_parts:` (the parts, once) and `post_kinds:` (parts and weights). Each seat row names a `post_kind:`. The unused per-row `capability:` key and `seat_capability` go.

| part | attributes | skill | shown by |
|---|---|---|---|
| keeping | Reason, Focus | `management` | the season's work (5.1); `issue`, `build`, `requisition` |
| judging | Reason, Focus | `law` | `determine`, `warrant`, `validation` |
| soldiers | Presence, Reason | `command` | `recruit` (band sizes the turnout today), the field |
| winning over | Presence, Grace | `argue` | `confer`, `retain`, `oblige`, sittings |
| watching | Perception, Attunement | `inquiry` | the season's work (5.1); `survey`, `interview` |
| secrets | Grace, Focus | `deceit` | `conceal`, lies |
| council | Reason, Presence | `rebut` | debates |
| records; tending; guarding | as the verbs | `copying`; `healing`; `arms` | as now |

| kind | main (2) | also (1) | seats |
|---|---|---|---|
| town lord | keeping | judging, soldiers, winning over, watching | 14 |
| ruler (King, duke, duchess, Confessor) | winning over | keeping, judging, soldiers | 5 |
| keeper (Treasurer, Steward, Comptroller, Kommerkiarios, Cardinal of Prudence) | keeping | judging | 5 |
| commander (Marshal, Grand Master, Military Jarl, Hafenmark's commander, Cardinal of Fortitude, Katepano) | soldiers | keeping | 6 |
| judge (Cardinal of Justice, Clerk of Parliament, legal adviser, Senior Jarl, Skald-Chief) | judging | records, council | 5 |
| finder (Spymaster, Senior Inquisitor) | watching | secrets, judging | 2 |
| agent (the two Riskbreakers) | secrets | guarding, watching | 2 |
| spokesman (Archbishop's Representative, Guild Leader, commune representative, Restoration leader) | winning over | council | 4 |
| priest | winning over | tending | 16 |
| guard captain; Cardinal of Temperance | guarding; records | soldiers; judging | 1; 1 |
| Queen, heir, princess, Warden-Chief | none (the Warden's work is threadwork) | | 4 |

By main skill, of 61: `argue` 25, `management` 19, `command` 6, `law` 5, `inquiry` 2, `deceit` 2, `arms` 1, `copying` 1. Without the priests `argue` is 9 of 45. The thirteenth-century *Seneschaucie* (Lamond 1890, pp. 85 to 101) supports separate parts: it asks law of the seneschal and husbandry of the bailiff and the reeve, though it also gives the seneschal the measuring of land.

### 5.1 The season's ordinary work

Two draws a season for each town, at MATTER, on the one ladder, keyed by world, tick, town and part. The roller is whoever holds the lord's seat, or the stand-in (ED-FA-0126), else an untrained nobody. This is the site `settlement_effect` that U1 §3 designed and nothing built, and `season_factor_of`'s docstring still waits for.

| band | grain that rots (per mille, now 50) | harbour's wear | house's dues that arrive |
|---|---|---|---|
| Overwhelming | 10 | half | all |
| Success | 35 | as now | all |
| Partial | 65 | as now | nine tenths |
| Failure | 100 | half as much again | three quarters |

At `plain` difficulty the expected rot is 55 for an ordinary lord (3, rank 0) and 29 for an able one (5, rank 5), so over eight seasons an untouched store keeps 64 % against 79 %. **The harvest is not touched**: ED-SE-0106 took the steward's skill out of it. The harbour row is ED-SE-0108's, already decided. Once the granary of v19 part 14 lands, grain there does not rot, and this row shows only in towns without one.

**Watching.** On Success the holder hears of the gravest secret deed done in their town this season that they do not already know; on Overwhelming of two. It lands as an ordinary told claim with its usual doubt.

### 5.2 Choosing somebody

`fit_term` adds half the believed fitness: the weighted mean of the believed rank in each part, 0 to 7, so at most 3.5. A friend (about 5) with no gift beats an able stranger; an able stranger beats a dull one; somebody in arms (-6) is never lifted over a neutral. Unknown counts as 0, and attributes are not known to others, so a clever novice is undervalued.

**Where belief comes from,** all as `capability:<skill>` claims: at the start, each of an official's own house about the others, off by one either way one time in three; any rank 5 is known across the realm; then, a witnessed act in a skill that ends Overwhelming or Failure moves the witness's figure one step; and it travels by telling.

`choose.py` belongs to session_01Ub36iNGpSBQZrFVGcFtuci: agree the edit first. That session's generated people take one or two parts of the post they stand behind, rank 1 to 3, a 4 one time in ten.

## 6. Who has what

Where a row's own words say what somebody is good at, they lead. The archived character papers were read for intent.

| | change | basis |
|---|---|---|
| NPC-009 Strand | `management` 5, `law` 3; drop `argue` | roster: "executes at high quality" |
| NPC-037 Reichard | `management` 4, `inquiry` 3 | goal: accounts sound |
| NPC-041 Hann | `management` 4, `argue` 3 (from 5) | belief: "infrastructure and not speeches" |
| NPC-050 Baralta | + `management` 4 | decades of able government |
| NPC-020 Almud | + `management` 3 | "He is competent", 27 years |
| NPC-052 Vaynard | + `management` 3, `deceit` 3 | the Richelieu model; **the three-rulers session's to settle**, with the two above |
| NPC-013 Tormann | `management` 5, `law` 3; drop `argue` | the Church's wealth |
| NPC-073 Holdar | `management` 3 | holds the Steward's post; has nothing |
| NPC-040 Jarnstal | `command` 3, `arms` 3 | "The Soldier Who Outgrew His Chain of Command" |
| NPC-083, 089, 090, 012, 007 | + `management` 3, 3, 4, 3, 4 | governors, trade prefect, factors |
| NPC-085 Grindvold | `law` 5, `rebut` 5, `argue` 3 (from 5) | advocate at court |
| NPC-008, 071, 004 | + `rebut` 3 | procedural objector; contradicts in private; inquisitor |
| NPC-002, 005, 033, 034, 038, 010 | + `deceit` 3 | agents, a double loyalty, a hidden underworld, a broker |
| NPC-021 | none added | "not calculating" |

On `claude/big-four-cast` (its owner's to apply): `management` for Brask 4, Birgitta Lohse 4, Margrit Hallberg 4, Voll 4 (from `command` 3, which is for soldiers), Nordholt 3, Grimm 3, Aasen 3 (from `command` 2), Ruprecht Hallberg 3, Maurer 2, Winter 2 ("an untidy ledger"); `rebut` for Koller 4 and Krall 3; `deceit` for Bertram Bruck 4, Koller 3, Brask 3, Nordholt 2, Grimm 2. None of those 31 has attributes, so each reads at the middle; they need them.

**Attributes against descriptions.** No written attribute contradicts its row. The gaps are in the skills above, and NPC-030, 031 and 073 have no attributes at all.

## 7. Growth

- A lesson lifts a pupil by one, to 3 at most, and only under somebody of higher rank.
- From 3, by use alone: one rank for as many Success-or-better results in that skill, since the last rise, as the rank being reached. A season's ordinary work counts as one.
- Practice's passing bonus (`practice_cap`, 2 dice) stays.
- Target: after 20 seasons at most one named person in eight holds 5 or more in any one skill.

## 8. Order, and what would show it wrong

| PR | content | shown by | wrong if |
|---|---|---|---|
| 1 | rows, verb cells, people, growth, claims | 20 seasons or the longest run affordable, ranks held | over one in eight at 5; `law` still moves nothing |
| 2 | the contest | the table of section 4 through the host's own builder, 1,000 sittings a cell; and a `definition` rung for `law` | the speaker leads in both grounds |
| 3 | posts | one town, able and poor holder, all else equal, 30 seeds, 8 seasons, MATTER alone where no act is needed: grain, harbour, dues, secrets heard, verdicts that match the proof. Then 200 appointments from hand-built candidates | the able and the poor overlap; ability or regard decides over 80 % of contested choices |

PR 2 waits on session_01Ub36iN8qigz8WqysDbNr2t for `accuracy`, the hint and pressing.

## 9. Sources

Read at the cited passages, through a page reader, in these copies: Quintilian, *Institutio Oratoria*, tr. Butler (1920), LacusCurtius; Cicero, *De Oratore*, tr. Watson (1860), and *Brutus*, tr. Jones (1776), attalus.org; Bacon, *Essays*, Gutenberg 575; Wilson, *Arte of Rhetorique* (1560 text), and Elyot, *Governour* (1531), Renascence Editions; *Seneschaucie*, tr. Lamond (1890), archive.org. All are public-domain editions, not modern critical ones. No modern scholarship was consulted `[GAP: how early modern officers were in fact trained rests on one thirteenth-century manual and on Elyot]`.
