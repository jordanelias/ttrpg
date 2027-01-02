# Skills: for the builder

## Status: APPROVED, 2027-01-01 (`ED-FA-0158`, Jordan: "yes, approve the skills page for now, and yes to the granary loss"); one critic's round applied. Lane IN (reaches FA, SC, SE, FI, MB). Companion to `01_for_jordan.md`. Reference under `CLAUDE.md` §0.05.

Every number here is `[ASSUMPTION; Jordan to correct]` unless it is marked *measured*.

## 1. What the tree does now (read or run at `44ab363ac`)

| fact | how known |
|---|---|
| `law` reaches no outcome. No verb names it (`data/verbs.py::skills_without_a_verb`), so no lesson can teach it; `proceeding_moves` maps it to the rungs `procedure` and `definition`, but `sigma._rank_key` reads a map at the rite's FIRST issue, and every rite with an issue ladder opens on `fact` (`arrangements.yaml: rites`) | read; and run: every person given `law` 7, one season, seeds 0 and 1: the count of every act by verb and by seat is unchanged |
| `Present.rank` is one number a sitting: the same rank feeds making a case, answering, pressing, and resisting (`h.will + h.rank`, `T.will + T.rank`) | `proceeding.py::case_pool`, `::speech` |
| the module already marks each speech `raises`, `answers` or `presses` | `proceeding.py::menu` |
| no seat row names a `capability:`; nothing anywhere deposits a `capability:<skill>` claim, so `believed_capability` answers `None` for everybody | `person_q.py`, the comment above `CAPABILITY_CLAIM`; grep |
| acts through a seat in one season: the 14 town lords together 8 (seed 0), 8 (seed 1); all seats about 170, mostly the King's and Confessor's `covenant` and `issue` | run |
| lessons: `capability.raised` 33 and 27 times in two seasons, about 100 people | run, seeds 0 and 1. That is about 15 a season, or three ranks a head in 20 seasons. the teacher's rank widens the lesson's dice, but somebody with none can still teach, a pupil may pass their teacher, and a step from 5 to 6 costs what 0 to 1 does |
| regard at build is 0 for most pairs, about 5 for a friend; a stranger of another house stands at -2, one in arms at -6 | run; `choose.py:486` |
| chance of Success or better, a `routine` act nobody opposes: attribute 3 rank 0, 40 %; 3 and 3, 59 %; 5 and 5, 75 % | `sigma_leverage.band_odds` |

## 2. The list

`references/descriptor_registry.yaml: capabilities` gains three rows; nothing else defines a skill.

| id | gloss | the cut: what dies without it |
|---|---|---|
| `rebut` | Answers another on the spot: turns a point, presses it, spoils its source. | the two debaters of section 4 become one |
| `management` | Runs stores, works, accounts and orders so that little is lost and things get done. | the main job of 19 of 65 seats reads no skill |
| `deceit` | Keeps a false thing looking true: a lie, a cover, a hidden paper. | the best pleader is the best liar. `lie` (about 180 acts a season) is spoken as an `argue`; `conceal` (about 45) reads no skill |

**Ruled out before, and why it changes or does not:**
- `rhetoric` (D-U1-03) **stays out**: it differed from `argue` only in audience. `rebut` differs in the act, which the module already distinguishes.
- `insight` (ED-IN-0378) **stays out**: Attunement reads a person, and ED-FI-0061 rules hints to Attunement and Reason. Questioning is `inquiry`; Quintilian says the schools gave no instruction in it and that it came from talent or practice (5.7.28).
- `deception` (ED-IN-0378) was dropped because its detection draw was cut. ED-FI-0061 (2027-01-01) brings a draw back: the hint. The visit's design already needs the number, "a lie, less where lying comes easily to them" (`../2027-01-01-fieldwork-visit/02_for_the_builder.md` §4). So it returns as `deceit`, widened to `conceal`. It never adds to how persuasive a lie is: a lie stays an `argue`.
- Of the fourteen of 2026-10-28: `lore` is `law` or `inquiry`; `watch` is `inquiry` with Perception (the `notice` site); `reckoning` is `management`; `stealth` is `deceit` where it hides a thing. `craft`, `labour` and `fieldcraft` have no act whose result differs by them. `thread` is Thread Sensitivity's.

`management` is not the pursuit `stewardship`, which is care for dependants.

## 3. Verb cells (`verb_table.yaml`, `capability:`)

| skill | verbs that roll on it | cells that only make it teachable and practised |
|---|---|---|
| `management` | `issue`, `requisition`, `establish`, `build`, `found` | |
| `argue` | `confer`, `revoke`, `retain`, `oblige`, `conspire`, `succeed`, `seize`, `seize_place`, `utter` (from `copying`) | `argue`, `tell`, `lie`, `speak` (from `copying`): a sitting rolls them |
| `law` | `warrant` | `determine` (from `argue`): the sitting reads it, section 4 |
| `inquiry` | as now | `interrogate`: section 4 |
| `deceit` | `conceal` | |
| `command` | `recruit`, `form_unit`, `assign_troops`, `raze` as now; `disband_unit`, `discharge_troops` where they roll | |
| none, and right | `tie` (from `copying`), `give` (a hand-over), `carry`, `destroy_record`, `sabotage`, `move`, `migrate`, `work`, `restore` (hands, not the lord's), `riot`, `commit`, `forgive`; `march` (the field reads `command`); `construe`, `marshal`, `order_unit` (nothing is rolled) | |
| left open | `train`: a teacher's skill was dropped from v19 (`part7`, GOODS/3); section 7 reads the teacher's rank as a limit only | |

**What resists.** Whoever an act is done to resists with their own rank in the same skill, or in `rebut` where the act makes a case (`argue`), in a sitting and out of one; except in `law`, `management` and `deceit` (`resisted: false`): a good steward is no harder to command.

**Attributes moved with them.** `issue`, `requisition`, `warrant`: Reason and Presence (today Presence alone). **Grace** (ED-FA-0148) joins Presence where the act is done before company that expects form: `confer`, `oblige`, `succeed`. In a sitting Grace already meets the room's `standard`; an `audience` is the loosest there is (`plain`), so raise it to `routine`, and to `demanding` before a ruler or a cardinal. Parliament and the council are `routine`; read them again once the feelings session's work lands.

## 4. The social contest

What a person does, and what it rests on.

| doing | rests on | ground |
|---|---|---|
| making a case | `argue`; Reason and Presence by ground (R11, kept) | Wilson 1560, Book I: nature, then art, then "much practise" |
| answering, turning, pressing, spoiling a source | `rebut`; same attributes | Quintilian 6.4.5 (mediocre speakers famed "simply by their excellence in debate"), 6.4.8 (quick understanding), 6.4.21 (practised with a fellow student taking the other side); Bacon, *Of Discourse* ("weakest in the course, are yet nimblest in the turn") |
| knowing the rules | `law` | Quintilian 12.3; Cicero, *De Oratore* 1.167 to 1.200 against 1.234 to 1.255 (Antonius never learned it, and managed); *Brutus* 145 (Crassus and Scaevola). Elyot, *Governour* I.xiv: moots taught invention and arrangement, not delivery |
| questioning somebody; being questioned | `inquiry`; `rebut` | Quintilian 5.7.20, 5.7.26 to 28 |
| lying | `deceit`, against the hint only | Bacon, *Of Simulation and Dissimulation* |
| reading the room | Attunement | *De Oratore* 2.186. He calls it a labour of inquiry, so it is partly learned; kept an attribute by ruling |
| holding ground; temper; manners | Spirit; Spirit and Grace; Grace | Quintilian 6.4.10 |
| voice, bearing, moving a crowd | Presence, by `crowd_lean` | *De Oratore* 1.114 to 115: gifts of nature that art improves |
| friendly room, rank, proof in hand | circumstance | `bonds`, `power`, `items` |

**Build.**
1. `Present.rank` becomes a small map by the speech's kind: `raises` reads `argue`; `answers`, `presses`, `impugn` and `answer` read `rebut`; on a `procedure` or `definition` rung all read `law`; the side that questions in an interrogation reads `inquiry` throughout. Read at the rung being argued, not the first, so `_rank_key` and its refusal go. The chooser's menu reads the same map, so a person plays to their strength.
2. **Somewhere for `law` to be argued.** Every ladder opens on `fact` and moves on only when a side concedes. One new rite, `interpretation`, with issues `[definition, justification]`, for disputes over what a paper says. Built on `succession` alone: every case that nobody arranged is heard under `arbitration`, a charge of fact among them, so a dispute over an agreement needs a row of its own before it can open there.
3. **The judge.** A judge resists with Will alone. In a judge's own close (a bench, not a crowd or a voting house), what the papers add (`_lever`) is multiplied by `0.7 + 0.1 x law`: 0.7 at rank 0, 1.0 at 3, 1.2 at 5. Today it counts the same for every judge, and the close reads no skill. `validation` (Reason) is not touched.
4. **A change of balance is needed.** *Measured* on a copy of the module with step 1's split; one neutral judge, all attributes 4, rank 5 in one skill and 0 in the other, 1,000 to 1,500 sittings a cell (standard error about 1.5 points):

| sitting | strong speaker opens | strong answerer opens | both 3 |
|---|---|---|---|
| set speeches, three turns each | 55 | 14 | 33 |
| open debate, six turns, as shipped | 41 | 31 | 30 |
| open debate, `answer_level` major, `press_ob` 0 | 32 | 41 | 32 |

How often the one questioned holds out, six turns, against a questioner with `inquiry` 5:

| | strong speaker | strong answerer | both 3 |
|---|---|---|---|
| as shipped | 54 | 60 | 61 |
| with the two values changed | 47 | 61 | 58 |

Against a questioner with none, 74 to 84. Put the two values on the debating and questioning rites as cells, not on every sitting. `press_ob` 0 is outside its registered sweep (0.625 to 2.5), so the sweep widens, or the answerer is favoured another way.

**As built.** The module reads a skill by what the speaker does, at the rung being argued (`proceeding.rank`; the cells are `rosters.yaml: proceeding_moves`, where `argue` has one skill for a new point and another, `answering`, for meeting one). Whoever a speech is meant to move stands against it with that skill of answering. The side that questions in an interrogation draws on `inquiry` (`arrangements.yaml`, `questions:`). Somebody argued with to their face who gives no ground has practised answering. The values go on the rows of `parliamentary_debate` and `council_of_state` (`settings:`): the two this section names were too weak in the game's own sittings (the speaker still won 53 in 100), and two more turned it: `rattle_gain` 6 (from 1.5), what it costs to be caught out under pressure, and `contempt_step` 3 (from 1), what it costs to leave a point unanswered. Measured through the host's builder, 500 sittings a cell (1,000 a figure, standard error about 1.5), a judge who favours neither, each debater opening half the time:

| sitting | the good speaker beats the good answerer |
|---|---|
| set speeches | 59 |
| council, no settings of its own | 56 |
| council, as built | 44 |

What those two do to a council between people of equal skill (800 sittings; 400 for the others): the motion carries 41 times in 100, where it carried 28; a sitting still lasts every turn it has; somebody is caught out in 57 sittings in 100 (45 before). Nobody is finished by it: where the other side is caught out first the mover wins 60, so the side caught out still wins 40. Somebody middling beats somebody better 39 in 100 (44 before). `rattle_gain` 4 alone left the speaker ahead (53); 8 alone gave 40, with somebody caught out in 84 sittings of 100.

**In played worlds the motions carried do not rise.** Three worlds, four seasons: 11 carried with these settings, 10 without. Seven of the debates in those worlds replayed 200 times each, the votes counted each time: 62 in 100 carried with them, 64 without. Parliament votes, and a debate only adds to what each voter thinks already; the 28 to 41 above is one judge deciding. But who is good at what does tell: on one real motion the mover carries 98 as the good speaker and 90 as the good answerer without the settings, 80 and 93 with them. How often a mover who is caught out first recovers is unknown, since it hardly ever happens.

Questioned by somebody good at finding out, the speaker gives way 44 times in 100 and the answerer 30 (with no settings of its own, as built); questioned by somebody with no such skill, 17 and 15. Whoever opens is at a disadvantage everywhere, as before.

**Whose part is whose** (ED-FA-0147; agreed with session_01Ub36iMc3JfTGmMputamewY, 2027-01-01): a skill adds dice to the one acting; a feeling changes how this listener takes it. No skill frightens, and none adds liking or respect.

## 5. Posts

**As built:** `offices.yaml: post_kinds` names, for each kind, the skill its work mostly turns on (`main`), the others it asks for (`also`) and the posts of that kind; a part is its skill, so no list of parts was needed, and no seat row names a kind. The loader refuses a post in no kind or in two. The unused per-row `capability:` key and `seat_capability` are gone. `council` is `rebut`, among what a judge and a spokesman are asked for. Three posts this table missed: Knight of the Peace (judge), Royal Investigator (finder), Riskbreaker Commander (agent).

| part | attributes | skill | shown by |
|---|---|---|---|
| keeping | Reason, with Focus (the season's work, `build`) or Presence (orders) | `management` | 5.1; `issue`, `build`, `requisition` |
| judging | Reason (and Focus and Attunement, as the sitting reads a judge today) | `law` | the judge's close; `warrant` |
| soldiers | Presence, Reason | `command` | `recruit` (band sizes the turnout today), the field |
| winning over | Presence, Grace | `argue` | `confer`, `retain`, `oblige`, sittings |
| watching | Perception, Attunement | `inquiry` | 5.1; `survey`, `interview` |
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

**Keeping.** One draw a season for each town, at MATTER, on the one ladder, keyed by world, tick and town. The roller is whoever holds the lord's seat, or the stand-in (ED-FA-0126), else an untrained nobody. This is the site U1 §3 called `settlement_effect`, here `keeping`, that it designed and nothing built. It writes matter's own cells (stores and coin) and no others.

| band | grain that rots (per mille, now 50) | the house's dues that arrive |
|---|---|---|
| Overwhelming | 10 | all |
| Success | 35 | all |
| Partial | 65 | nine tenths |
| Failure | 100 | three quarters |

**As built** (`loop/keeping.py`, `rosters.yaml: keeping_bands`): the draw is at `demanding`, by `management` with Reason and Focus. Expected rot is then 48 in the thousand for an ordinary lord (attributes at the middle, rank 0), 64 for a poor one (a point lower in both) and 18 for the best (a point higher, rank 5). Against the flat 50 an average lord leaves the realm no hungrier; at `plain`, which this page named, the flat rate would have been nearly halved for everybody. The draw is once for each lord's land, which holds one town. Dues that do not arrive are **lost**, not left with the town, or a poor lord would enrich it. Agree that with whoever holds MONEY and the DUES card (v19 part 14).

- **The harvest is not touched**: ED-SE-0106.
- **No wear.** ED-SE-0111 withdrew the harbour's wear and with it the steward's part, so buildings show a lord only through `build` and through orders.
- **Granaries.** Part 14's approved granary stops all rot. Jordan ruled that a careless lord loses a little even there (`ED-FA-0158`): Partial 10 and Failure 25 per mille in a granary.

**Watching.** Not at MATTER, which runs before the season's deeds and may write nothing social. After RESOLVE, at the witnessing step, the lord is given the ordinary `notice` draw (`inquiry`, Perception) for each deed done in secret in their own town though they were not in the room, one level harder as for anyone not in the room, and one more because it is done in secret; the doer's `deceit` opposes every watcher of a deed in secret. What they notice they hold as an inference, with its usual doubt.

### 5.2 Choosing somebody

`fit_term` is today `0.5 x regard`, plus -2 for a stranger of another house and -6 for one in arms. Add, unhalved, the believed fitness: **half from the main part, half from the mean of the others**, by believed rank. Unknown counts as 0. Attributes are not known to others, so a clever novice is undervalued.

Examples, for a town's lord: Strand as a stranger, 2.9 - 2 = 0.9; a housemate with no skill and no particular regard, 0; a friend with none (regard 5), 2.5. So ability beats indifference, friendship beats most strangers, and somebody in arms is never lifted above nobody.

**One rule stays and blunts this.** Whoever already holds a post ranks below a stranger for a second (`_holds_a_post`, v19 JOINING), and holders rank among themselves as anybody does. Most able people written today hold one, so ability shows mostly among spare people and after a dismissal.

**Who keeps anybody from being sent for.** Only somebody at hand whom the chooser rates no lower than a newcomer nobody knows. Sending for somebody is a letter and spends no meeting (`ED-IN-0600`).

**Where the belief comes from.** One claim a person and skill, `capability:<skill>`, its value the believed rank, 0 to 7; no claim is unknown, never 0. Read only through `believed_capability`. Session_01Ub36iMc3JfTGmMputamewY will read it for respect and builds none of it; ability must not enter `fit_term` a second time through respect.
1. **At the start:** the people of one house about one another, off by one either way one time in three; any rank of 5, across the realm. So the three rulers know what the others are good at on the first day.
2. **By seeing:** a witnessed act in a skill that ends Overwhelming or in Failure moves the witness's figure one step up or down. At the start nobody is known for `deceit`. Somebody of whom they held nothing is put at 4 or at 1.
3. **By results:** a town's people and its lord's superior read the season's keeping the same way, at its two outer bands.
4. **By telling:** as any claim travels, with its loss of certainty, and it can be a lie.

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
| NPC-052 Vaynard | + `management` 3, `deceit` 3 | the Richelieu model; settled by the coordinator, with the two above |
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
- By doing the work: a rank for twice as many good results in a year as the rank being reached, never fewer than eight, and one such rise a year. So it can also be learned alone, slowly. (Built at two a rank: at one, as first written, the realm gained ranks as fast as before.) A season's ordinary work will count as one result.
- A word in passing (`tell`, `lie`, `speak`) is no practice, or whoever talks most would argue best. A verdict given is practice whichever way the matter went. Not being moved by an argument is practice in `rebut` for somebody who has some of it, and never the first step.
- Practice's passing bonus (`practice_cap`, 2 dice) stays.
- Target: after 20 seasons at most one named person in eight holds 5 or more in any one skill.

## 8. Order, and what would show it wrong

| PR | content | shown by | wrong if |
|---|---|---|---|
| 1 | rows, verb cells, people, growth, claims | 20 seasons or the longest run affordable, ranks held | over one in eight at 5; `law` still moves nothing |
| 2 | the contest | the two tables of section 4 through the host's own builder, 1,000 sittings a cell, and the same for `law` under `interpretation` | the speaker leads in council too |
| 3 | posts | one town, able and poor holder, all else equal, 30 seeds, 8 seasons: grain and dues at MATTER alone; secrets heard, works finished, and verdicts against the weight of the proof by planted cases. Then 200 appointments from hand-built candidates | the able and the poor overlap; ability or regard decides over 80 % of contested choices |

PR 2 waits on session_01Ub36iN8qigz8WqysDbNr2t for `accuracy`, the hint and pressing.

### Settled by the coordinating session, 2027-01-01 (Jordan's to correct)

- `deceit` returns; it never makes a lie more persuasive.
- Dues that do not arrive are lost, as waste and spoilage. The coordinator holds the DUES card and takes the row in.
- The second-post rule stays for now. After the characters session has filled emptied posts, report the counts: an able officer ought to be able to rise from a small post to a greater one.
- NPC-020, 050 and 052 take the skills of section 6. The 31 on `claude/big-four-cast` wait for that branch to land; attributes for them are asked of this session then.
- **PR 1 carries `law` made to do something** (section 4, steps 2 and 3) and the limits on lessons (section 7), so that no skill lands that moves nothing. Its reviewer reads the Grace and belief parts (sections 3 and 5.2) closely, since no critic has.
- No pull request for these two pages until the battle batch lands.

## 9. Sources

Read at the cited passages, through a page reader, in these copies: Quintilian, *Institutio Oratoria*, tr. Butler (1920), LacusCurtius; Cicero, *De Oratore*, tr. Watson (1860), and *Brutus*, tr. Jones (1776), attalus.org; Bacon, *Essays*, Gutenberg 575; Wilson, *Arte of Rhetorique* (1560 text), and Elyot, *Governour* (1531), Renascence Editions; *Seneschaucie*, tr. Lamond (1890), archive.org. All are public-domain editions, not modern critical ones. No modern scholarship was consulted `[GAP: how early modern officers were in fact trained rests on one thirteenth-century manual and on Elyot]`.
