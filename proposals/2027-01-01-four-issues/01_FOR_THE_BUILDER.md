# The four issues: for whoever builds it

## Status: APPROVED with `00_FOR_JORDAN.md` (`ED-FA-0173`). Reference; resolves nothing at runtime. Built so far: births, sides and the no that says why (`ED-FA-0175`, `0176`). Every number is an assumption, for Jordan to correct.

Rulings answered: `ED-FA-0153`, `ED-FA-0156`; beside them `ED-IN-0607` and `0611` (the axes and sides), `ED-IN-0609` and `ED-WR-0079` (Altonia: no town, envoys and trade), `ED-SC-0107` (heresy, by deeds and words; "being Einhir by birth is not heresy" is its coordinator's reading), `ED-FA-0128` (the three rulers). It starts from the rulers' session's draft (`claude/opening-tensions`, `1c891078d`); section 4 says what it changes there.

## 1. What is there today

| | |
|---|---|
| **A no has no reason** | `decision/choose.py::answer_request` weighs regard, in which birth is one addend (`person_q.regard_parts`), and returns only yes or no. `loop/resolve.py::_put_off` logs `approach.refused` with nothing observed. Worlds 0, 1, 2 for four seasons: 927, 1,040 and 947 such refusals, no reason on any |
| **Birth is read from faith** | `person_q.heritage_regard` colours regard for a *southern* Einhir by the observer's stand on `einhir_restoration`, which is about the old faith. Nobody's view of caste is read. By it 36 of the 46 named would think less of any southerner (of the named, only the Duke is written as one today) |
| **The Church's aim at heretics does nothing** | its two goals carry no `deeds:`, "until there is a deed of heresy" (`rosters.yaml: goal_deeds`). `offences.yaml` has no heresy |
| **Old rites** | a shrine can be open, shut, pulled down or mended. Nobody does anything *at* one |
| **Altonia** | with the road shut, the three dealt with Princess Elske alone, whose husband is one of them. The road was shut by two faults, mended in this session's first pull request. The Emperor's letters (`deck/outside.yaml`) have no sender, no addressee, and nothing follows from them |
| **Burial** | nothing. After a death there is an estate and an heir |
| **Dress, tongue** | nothing, and nothing proposed: no act would read them |

**A correction to a count this began from.** The strife session's 37 Church bans were said to fall on its own officers alone. The seven people named are six churchmen and Aldric Hann (`p_npc_041`), a leader of the Restoration, who in every world joined the Church in the second season and was very likely its member when it banned him. So the statement stands, and the count of outsiders given here before was wrong. The joining was a fault, mended since: nothing weighed his faith against an offer in the hand. Played again, he stays, and the Church sentences him as the Restoration's man in every world.

## 2. What is added, in the order of preference given

**Acts that exist, done for this reason or to this person: 3** (1 to 3). Shutting, pulling down and mending a shrine serve as they stand.

| | the least to add | size |
|---|---|---|
| **1. The no that says why** | in `answer_request`: where the answer is no, ask again with the birth addend at 0; if that is a yes, birth decided it. Birth alone: `regard_parts` has an addend for descent and none for faith. No threshold and no number. The reason is one Observation on the refusal (`plea_why` is the shape), told to the one refused and to whoever was there. It covers a friendship, a guild or house (`commit`), a service (`oblige`), a present, a hearing asked face to face. **A lord's no to a written plea does not pass through here**: it is one choice weighed against granting (`choose.py::_stance_arm`). There the test is whether granting would have ranked first with birth at 0; to be sized apart | small: 1 function, 1 Observation, 1 line in `loop/witness.py`, 1 sentence. The written plea: unsized |
| **2. Naming and dismissing** | a post given to a southerner, and a southern town's plea granted, serve *caste: end* and hurt *caste: keep* (`goal_deeds`). `goal_varfell_caste_overturned` and `goal_restoration_caste_ended` take that row in place of `take`, which counts deeds of war only | **not rows alone.** Both goals are about one place, `terr_T6`, and count only deeds done there (`person_q.ambition_side`); and no row can ask whether the one touched is southern. One new field on a `goal_deeds` row, and the goals' object changed |
| **3. The Empire's resident** | Stephanos Doukas (`p_npc_090`) lives at Löwenskyst. The trial does not show that it helps (section 5): build it with 11, or not at all. The letters of `deck/outside.yaml` come to him and are addressed to the person they are for. Everybody's existing acts then reach him: offer, tell, argue, petition, accuse | rows, and `to:` on one card effect |

**New subjects for acts that exist: 7** (5 to 11)

| | act | the least to add | size |
|---|---|---|---|
| **5. Passing for another birth** | `conceal` (it emits `cover.assumed`) | it hides a name today. Let it also carry a birth, so that `seen.marks` shows the one claimed until it is found out | small; to be read before it is sized |
| **6. "Bury our dead among the faithful"**. Rare: one named death in the three worlds in a year, and one loss of people in a town in each. Build it last | `petition`, a row of `asks.yaml` | kin of the dead ask the parish priest, or whoever heads the town's church. Granted, refused (with a reason) or ignored, as any plea. A priest weighs what he *knows* the dead did | row, one occasion, one grant |
| **7. "Give me the empty post"** | `petition` | asked of the one who fills it, by somebody fit for it **whose own pursuits want it**, once for each vacancy, and not for the sixteen priests' posts, which the Church fills. Without this a southerner passed over never learns it | row, one occasion |
| **8. A school or a copyist's shop** | `shut` | the verb's referent takes a site that keeps the old texts (Askeland's school, Vedel's shop, both at Grauwald) | small |
| **9. Heresy** | `open_case`, `warrant`, `arrest` | one offence row: a rite seen kept. Church courts only. The two goals take `deeds: heresy` | rows |
| **10. Leave to keep the rites** | `issue` and `covenant`, one form of `instruments.yaml` | the holder of the ground undertakes not to shut the place nor to hand over those who keep the rites, for a payment or for none | one form |
| **11. The Emperor's title and yearly payment** | `covenant`, one form | Doukas offers; the one who accepts undertakes one thing, such as a vote or a judge for the Empire's traders. A payment missed breaks it. Nothing of it is public until told or found | one form; **whether the Empire has coin to pay with must be settled first** |

**New acts: 1** (12)

| | why nothing else serves | size |
|---|---|---|
| **12. Keeping the old rite** (`keep_rite`) | heresy is ruled and needs a deed; the old faith has no deed at all; and burial by the old rite is the same act with the dead as its subject | a throwaway build took about 140 lines over 11 files; its faults are in section 5 |

Occasions of `keep_rite`, each once for its cause and none by a clock: a death in one's family or town; a storm, a sickness or a tear in the world that falls on the town (the cards already drawn each season); a hunger that **begins in play**, not one the town starts with. Whoever there holds to the old faith keeps it together, once for the cause. In the open at the town's shrine while one stands open; behind doors once it is shut. So shutting a shrine does not stop the rites: it hides them, and makes the Church look for them. Hidden, it is seen by family and by whoever was let in.

**Not added:** marriage (the PACTS work); any order against dress or speech; an Altonian clergy (Altonia's people are Solmundan "and other randoms", `ED-IN-0611`); Altonian law as an act (the card *The judge at the pass* carries it); a ruler's leave for the Church to summon laymen (the rulers' session's, as it has sized it). No meter, no clock, no card.

## 3. Who holds a side

Three of the four already have a stand that each person holds, and it is enough: `solmund_orthodoxy`, `einhir_restoration`, `altonian_civics`. **Only caste has none.** So one open question is added and not four: *may a southern Einhir hold any post?*, a proposition of mood OUGHT that people are for, against, or undecided on from the first day, and that `argue`, `utter` and `tell` already work on.

Where someone starts: a southerner against the caste; a member of a house by its side in `political_axes`; a guild master in a northern or central town for it, since it keeps rivals few [ASSUMPTION; Jordan to correct]; the King undecided, the Queen against, Uta Falkenrath undecided [ASSUMPTION]; the Löwenritter, the Church and foreigners none, as `ED-IN-0611` has it. A southerner may be for it, if their row says so: a family that has passed for northern has most to lose.

**Birth, for the 46.** Four have one. The trial used these, every one [ASSUMPTION; Jordan to correct] but for the four:

| | |
|---|---|
| central | most of the Crown's people and the royal family but the King, whose row says northern and `ED-IN-0611` central; Klapp, Tormann, Ehrenwall, Feldhaus, Hann, Vedel |
| northern | the Duchess and her council; Himlensendt, Olafsson, Jarnstal, Haelgrund, Linder; Brandt, Haldorsen; Kessler, Bergvall; Holdar |
| southern | the Duke (canon); Uln, Stenskald, Torberg; Vossen, Askeland; Torsvald, Virke, Grindvold; Edeyja, Orm |
| Altonian | Laskaris (written), Palaiologina, Doukas |

As built (`ED-FA-0175`) brothers and sisters share a birth: Virke is central; Stenskald, Torberg, Askeland, Kronvald and Feldhaus northern.

Thale's southern birth is a rumour in the archive ("unconfirmed"); let it stay one, as a claim some hold.

**The forty now being written** (`claude/big-four-cast`, read at `cfeaf8be`, not edited here) have a birth and the three creeds each. Each needs only a side on caste, and for a few a fact that this design can use as it stands:

| | what they already are | what they need |
|---|---|---|
| Emil Nordholt, clerk | a southerner under an invented northern name; Brask knows | 5, and a row saying what he would do to keep it |
| Griseldis Amtmann, Ruprecht and Margrit Hallberg, Wenzel Pohl | a false descent in the Roll of Gransol | the false entry as a paper that can be shown in court; Hallberg *for* the caste |
| Signe Maurer, Ebba Krall | a southern master with a Varfell offer; a barred witness | 1 on the refusal to hear Ebba |
| Ove Krag, Liss Torv, Mette Skov | a hidden marriage across the line, and a child coming | nothing but their sides; the birth is an occasion the PACTS work may want |
| Ragnfrid Aslaksdottir, Halldora Ness, Evert Rosing | the old words, the lost book, and a churchman who has begun to quote it | 8 and 12; Rosing a reason to be charged by his own |
| Ulrik Sander, Ortlieb Hasse, Agathe Winter | priests and an almoner | 6: who in each town is asked to bury |
| Henning Brask, Lothar Grimm, Hallberg | hold to Altonian ways (3 of 5) | 11: they are whom Doukas would approach first |

## 4. What this changes in the rulers' session's draft

- **One open question, not four** (section 3).
- **A birth for everyone is not enough, and alone does harm**: `heritage_regard` would then set most of the cast against every southerner for the wrong reason. The reading must change in the same commit (section 5, the middle arm).
- Kept: Doukas at Löwenskyst; `shut` reaching a school; the Duke's aim served by peaceful deeds; the refusal that says so. Cards 5 and 13 can lean on them as written.
- Added: burial, the rite, heresy, the leave, the payment, asking for a post.

## 5. The trial

Three worlds (seeds 0, 1, 2), four seasons, `storybar.drive`, arm `off`, `PYTHONHASHSEED=0`. *Before* is this branch with the road mended. *After* adds births, the caste reading of section 6, the test of 1, Doukas living at Löwenskyst, 9 and 12. Nothing else of section 2 was built. The reason was counted and not fed back: nobody in the trial remembers being refused *for birth*. The build was thrown away. It was run twice: the first time everybody kept a rite in the first season over hunger the towns began with, which the critic found would leave almost nothing once mended; the occasions were mended and it was run again. The figures are the second run's, with the first's after a stroke where they differ in kind.

| world | 0 | 1 | 2 |
|---|---|---|---|
| refusals face to face met by southerners, after | 291 | 287 | 309 |
| of them decided by birth (before: no reason on any) | 54 / 75 | 62 / 69 | 52 / 78 |
| by how many people, of how many | 8, of 5 | 11, of 9 | 10, of 5 |
| the two who refused most, share | 59% | 40% | 35% |
| old rites: causes in the year, by season | 9: 2, 3, 3, 1 | 8: 3, 3, 1, 1 | 11: 2, 3, 6, 0 |
| what the 28 were over, all worlds | 12 tears, 9 weather, 4 hunger, 3 sickness; no death | | |
| keepers' acts: open, hidden | 17, 2 | 13, 4 | 23, 3 |
| heresy charged | 0 | 0 | 0 |
| shrines shut | 0 | 0 | 0 |
| dealings between the three Altonians and the realm: road shut, *before*, after | 37, 297, 274 / 189 | 16, 114, 483 / 52 | 37, 623, 318 / 126 |

**Births alone** (two seasons, `heritage_regard` as it ships): birth decided 57 of 108, 42 of 93 and 50 of 124 refusals of southerners. The King refused most in all three (15, 13, 18); southerners refused one another for it. So the reading comes first.

**What the trial showed wrong, to be put right in the build**
1. Most refusals were of an argument, a plot, a gift or news (world 0: 25 arguments, 10 plots, 9 offers of terms, 5 of care). None was of a guild, an oath or a hearing. Five were of a post that a southerner *offered*; none of one a southerner asked for. Hence 7.
2. In world 0 two people make 59% of them, 21 of the 54 by Frieda Kessler, whom the trial wrote as for the caste. Guild masters should lean so only where the newcomer would be their rival.
3. No churchman saw a rite, so nobody was charged. Most parishes begin with no priest (filling them is decided, `ED-FA-0141` and `0142`, and not built). **9 is silent until they are filled, and should land after them.** That a case forms from a rite seen was checked only on the charge itself, by hand.
4. One churchman in each world (Linder, Tormann, Linder) kept the old rite himself: most likely the known fault by which a shaken faith turns a person to what they stood against (not traced here). It was mended on main by pull request 1157 after these runs: in three worlds played since, none of the seven leading churchmen's faiths moved in a year.
5. A hidden rite in a large household was seen by all nine of it, the King among them.
6. The witness's claim does not say what the rite was for.
7. No shrine was shut in any run, so hidden rites were few, and the turn from open to hidden was not seen in play.
8. Dealings with Altonia vary too much from run to run to say that anything but the road moved them. Doukas at the pass was never tried alone: his own dealings went from 40, 13 and 94 to 121, 79 and 99 in the second run, and to 72, 6 and 23 in the first.

## 6. For the neighbours

- **Liking, fear and respect:** `heritage_regard` is to come off `einhir_restoration` for birth and read the observer's own side on caste; that session agrees, and leaves the mend to this one, in the same commit as the births. The trial used -3 stance steps from one who keeps the caste toward a southerner, and 0 from everyone else. It belongs in liking alone, and adds nothing to fear or respect. A refusal for birth is worth, to the one refused, what a refused friendship is (0.33 in `harm_grades`), once for each person who refuses; to others against the caste, only what `person_q._cause` already gives [that session's assumptions]. Open, for Jordan: should somebody who cares little for Altonian government dislike Altonians? Today 43 of 46 do, by the same kind of reading.
- **Strife:** `lower_plea` may read the reason on a refused plea, and no longer infer it. New troubles this makes possible: a refusal for birth unanswered; a family refused burial; a town whose shrine was shut and that still keeps the rites; someone charged and sheltered; a taker of the Empire's money found out.
- **Chronicle, what it may read:** for each issue the last deed whose *recorded* reason or subject is one of these: `approach.refused`, `terms.declined`, `commitment.refused` with reason birth; posts given to and taken from southerners; `rite.kept`; shrines and schools shut or mended; heresy charged, sentenced, sheltered; burials asked, granted, refused; anything between an Altonian and one of the realm; the Church's acts toward laymen. `rite.kept_hidden` and an accepted payment are **secret**: shown to a player only where they know it. Since when: the first day. Where a season has none, it says so.
- **The disputed town:** Halvardshelm gets 1, 6, 7, 9 and 12 with nothing of its own. That session has it ready: an open shrine, which is the Duchess's to shut; a parish priest in the post on the first day, raised by her, though the Confessor fills it afterwards and the church is not hers.

## 7. Real cases, read

| for | case | what was read |
|---|---|---|
| 1, 7 | 16th-century Augsburg: a fisherman might marry a skinner's daughter, "he could no longer practice his trade", was put out of his guild and "made his living as a day-laborer" | K. Stuart, *Defiled Trades and Social Outcasts* (Cambridge, 1999), introduction only |
| 1 | the Empire's trade ordinance of 1731 ordered guilds to admit children of despised trades, except skinners "up to the second generation"; Stuart says guildsmen had long defied such commands. So a ruler's order changes what may be said, and not at once what is done | the ordinance, arts. I-XV as excerpted, *German History in Documents*; Stuart as above |
| 5 | Toledo: proofs of clean descent bought and sworn to; "one apparent result ... was the creation of a sizeable number of perjurers" | L. Martz, *Sefarad* 54 (1994), 83-107, large parts; her view that the statutes barred few is disputed |
| 10 | Valencia: the Moriscos of Cortes paid their lord "a special tax in return for which he allowed them to practice Islamic customs"; the admiral of Aragon was punished in 1570 for, among other things, letting his vassals keep a mosque | S. Haliczer, *Inquisition and Society in the Kingdom of Valencia* (California, 1990), chapter on the Moriscos |
| 12 | Prussia, 1249: converts promised to give up the men who praised the dead at funerals; Estonia, 1774: peasants "who are not afraid of punishment" buried their dead in the old groves | S. Szczepański, *Tabularium Historiae* 2 (2017), Latin in n. 27; T. Jonuks, *Folklore* 42 (2009), quoting Hupel. Jonuks doubts how common it was, and finds little in the ground |
| 6 | Lithuania, 16th-17th centuries: many buried in ancient barrows, perhaps from church pressure, distance and the fees for Christian burial | L. Kurila, *Lietuvos archeologija* (2019), abstract only |
| 11 | Byzantium: titles that gave precedence at table, pupils and hostages at court, yearly payments; refused to Bulgaria's envoys as an insult in the 960s, and war followed. Ragusa paid the sultan and lived by the trade it bought | Liudprand's *Relatio* (hostile) and D. M. Lang, *The Bulgarians*, ch. 3, in part; V. Miović, *Dubrovnik Annals* 9 and 24, in part |

None of it is copied: no people here stands for a real one.

## 8. Wrong if

Six worlds, eight seasons.

1. In any world one of the four has no deed in a whole year, other than argument.
2. More than half of the refusals of southerners in a year are for birth, or none is.
3. Refusals for birth come from one or two people.
4. Everybody of one birth, or one creed, does the same.
5. The Church still charges almost none but its own.
6. Anything here is done on the same day of every season, or by everybody at once.
7. A sentence in the record speaks of a people as being what its enemies say it is.
