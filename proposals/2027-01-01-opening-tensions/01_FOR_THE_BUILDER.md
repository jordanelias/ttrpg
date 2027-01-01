# The opening tensions: for whoever builds it

## Status: PROPOSED with `00_FOR_JORDAN.md`. Reference; resolves nothing at runtime. Not built. Every number is an assumption, for Jordan to correct.

Rulings answered: `ED-FA-0151` to `0157`; beside them `ED-FA-0144` (respect, and mild dislike), `ED-SE-0119` (Halvardshelm, designed elsewhere), `ED-IN-0607`, `0609`, `0611` (the axes, Altonia beyond its two passes), `ED-FA-0113` and `ED-WR-0079` (Altonia by envoys, trade and money, no army).

## 1. The four today, measured

`main` at `52116c01`, worlds 0 to 3, a year each, every act recorded; the first day from `build_realm(0)`. The strife session's counts (worlds 0 to 2, eight seasons, its branch at `6df3c43cc`) are marked S.

| | sides on the first day (`Person.conviction`, 3 or more of 5; `Person.heritage`) | acts |
|---|---|---|
| Church | `solmund_orthodoxy`: 11 of 46 cast, 31 of 54 others (crowds, guards). Nobody rejects it outright (0) | `fac_church_of_solmund` argued 1,014 times in four world-years, the most of anything. **S:** 37 bans by sentence, all on members of the Church itself |
| Heritage | `einhir_restoration`: 10 cast, 15 others; 5 cast at 0 | `fac_restoration_movement` argued 220 times. `shut`, `pull_down`: 0. **S:** no act is about rites, tongue or texts as such |
| Caste | `heritage` is written for 4 of 46 cast; `heritage_regard` reads 0 for all three rulers toward everyone on the first day, since it needs a birth that has been *seen* | `goal_varfell_caste_overturned` has `deeds: take`, whose row counts only deeds of war (`goal_deeds`), so no peaceful act serves it. **S:** pleas by southern crowds to a lord who is not one: 16; refused 5, granted 5; one trouble in all |
| Altonia | `altonian_civics`: 3 cast, all beyond the border, and the Altonian crowd at Löwenskyst; 1 cast at 0 | the Empire's people act hundreds of times, among themselves. **S:** their one journey to the realm is `travel.blocked` in season 1 |

**The rulers.** Acts of the three that name one of the four in their operands, over four world-years: the King 238, nearly all offers and orders asking somebody to take up or drop an aim (166 of them on heritage, caste or Altonia); the Duchess 1; the Duke 0. *Limit:* an argument over a proposition named only by its number, or an act that names a person and not the matter, is not counted.

Strife's four readers and the Chronicle's `creed_shares` stay as they are; nothing here makes a second reading.

## 2. What the four need

**One open question each, with sides.** A proposition of mood OUGHT, as a house's aim is, committed to for or against on the first day. `argue`, `utter`, `tell`, `covenant` and the count of who holds it already work on any proposition (`church_torn`, a question of the same kind, is argued today). Sides come of what is there: creed, birth, `political_axes`, and for a few people a row. This gives the Chronicle session what it asked for: an opening event, a place to look, and no end.

| | smallest change | what it touches | size |
|---|---|---|---|
| all four | four propositions and who starts on which side; an aim of each house on each, with deeds that serve it | `goals.yaml`, `rosters.yaml: political_axes`, `goal_deeds` | rows |
| **Altonian influence** | a sixth quarrel, *Altonian ways: keep, or end*, with the sides of `07_axes.md` axis 2 (left out of `political_axes` only because no aim lay on it). Stephanos Doukas is seated and lives at Löwenskyst as the Empire's resident; the sealed letters of `deck/outside.yaml` go to him. `altonian_civics` at 3 for guild leaders, the chief parliamentary clerk and the Duchess's lawyer; 0 for the Duke, Ehrenwall and the Restoration's leaders | `political_axes`, `npcs.yaml`, `offices.yaml`, `deck/outside.yaml`, `npc_registry.yaml` | rows; the post must stop counting as beyond the border |
| **Caste** | a birth for every named person; the Duke's aim served by a post given to a southerner, a southern plea granted or a case against one dropped, and no longer by armies; a refusal that was decided by birth says so, and a *refused* plea counts as an ignored one does | `npc_registry.yaml`, `goal_deeds`; the refusal's reason is one field on the record of it | rows, and one field |
| **Heritage** | `shut` reaches a school or workshop that keeps the old texts, and not a shrine alone; its reverse, a licence, is `issue`. Uwe Askeland's school and Carin Vedel's shop, both in Grauwald, are the first such places | `verb_table.yaml`, `venues.yaml` | one verb's reach |
| **Church** | each ruler's leave, or refusal, for the Church to summon laymen on their land, as a standing order the Church's judges meet | `issue`, `warrant` | needs reading before it is sized |

After Jordan's word the strife session builds the troubles and readings of the three weak ones; this session the rulers' part and the deck.

**Trade between rulers.** There is no market, toll or duty in play (pull request 1100 holds back charter and staple for that reason), and no running debt (`deck/grievance.yaml`, its head note). What two rulers can contend over with today's acts: grain (`transfer`, `requisition`), the oaths of guild people, the Treasurer's and lords' posts, and papers of account. So the trade cards (1, 2, 3, 14, 15) are things remembered, asked for and argued, which grain can settle. The geography gives the contest: Feldmark's granary under the King, on which Hafenmark depends for food; Gransol's harbour and Saltbrück's salt under the Duchess; Sundfjord under the Duke; direct Altonian trade through the King's pass, Löwenskyst, and the Schoenland route from Gransol (`valoria_geography_v30.yaml`, settlement descriptions).

## 3. The deck

**One deck, the one that exists.** `deck/grievance.yaml`, drawn by `boot/realm.py::draw_tension`. The fifteen go there. The four cards there now name none of the three and stay as a separate draw of one, as today, or go: for Jordan, if the coordinator thinks it worth asking.

**What changes:** the draw deals four and not one, under the rules in `00`; strife's `touched` and `seasons_ago` on a seeded fact (`c953e8be1`, branch `claude/strife-decks`). An `aim` in each of these cards carries **no** `stance:`, since `stance: -1` writes a strong dislike, which `ED-FA-0144` rules out.

**What makes a card weigh towards a demand** is strife's rule, unchanged: a wrong done to one of the house, in two seasons, the first at least a year before. Only cards 2 and 9 carry that. Card 11 carries one old wrong. The others are a memory on both sides and an aim of each seat.

**To stand as a trouble on the first day** a card needs a dated event in the log, which the card's form cannot lay down; `harness/corpus_run.py::fold_prehistory` can, and puts the acts through the real rules. Cards that would then meet a strife card's conditions: 6 and 10 (a plea unanswered: *The plea of those held lower*), 9 (a holder dismissed who still lives: *Two claimants*), 11 (*the oath given back*), 12 and 7 (*the Church asks*). The Chronicle session asks for the same event, so that the record has a true "since when". **Recommended:** build the deck first with memories, wrongs and aims; lay down the events when the strife cards can be played.

**Facts taken from what exists:** Lowenskyst is the pass and the garrison; Goldenfurt has the tolled ford; Stillhelm is southern and the Crown's; Gransol has the Duchess's court, harbour and Parliament; Grauwald is the Einhir heritage site where Vedel copies suppressed texts and Askeland teaches; canon has Altonia destroy records, direct trade since 238, a Crown consecrated by the Church and "the Crown is first among equals". **Invented:** each card's event, date and sum; and that the Duchess's courts rest on an Altonian charter.

**Left out.** Marriage and inheritance, and wrongs done to a person, since canon gives none among the three (`ED-FA-0154`). The death of the first Almqvist, whose author is Jordan's to name (`E-01`).

## 4. Real cases, read

| card | case | what was read |
|---|---|---|
| 4 | Edward I's inquiries into private courts | Statute of *Quo Warranto*, 1290: holders had to show they had used their liberties since before King Richard's time, or be judged by their charters ([text](https://constitution.org/1-History/eng/stat_quo_warranto_1290.html)). So the King's question has an honest answer, and the Duchess has one older than his crown |
| 7 | Henry II and the clergy | Constitutions of Clarendon, 1164, clause 3: if the clerk is convicted or confesses, "the church ought not to protect him further" ([Avalon, Henderson's translation](https://avalon.law.yale.edu/medieval/constcla.asp)) |
| 3 | Orkney and Shetland, pledged by Christian I of Denmark and Norway to James III in 1468 and 1469 for a dowry, and annexed in 1472 | B. Smith, [Shetland Museum and Archives](https://shetlandmuseumandarchives.org.uk/blog/550-years-ago-how-shetland-became-part-of-scotland), 2022, part 1 only; not peer-reviewed. He doubts Christian meant to redeem them. From it: a pledge outlives what it was given for |
| 5 | the Hanse merchants in London | they "elected their own alderman in their own guildhall" ([Map of Early Modern London](https://hcmc.uvic.ca/~london/site/old/6.3/STEE2.htm), a page that calls itself a draft; read in part). *Limit:* an alderman, and no proof here of a court over Englishmen |

Card 1 follows Jordan's own scene in its matter. The other ten rest on no case.

## 5. The trial

<!-- TRIAL -->

## 6. Wrong if

Six worlds, eight seasons.

1. In more than one world of six, by the end of the third season, no card's matter has been written about, argued, offered over or taken to court by either of the two it lies between.
2. Most worlds come to the same quarrel, or to war between the same two; or any world opens with two demands in its first season.
3. Any of the six feelings among the three stands below mild dislike on the first day because of a card.
4. A card says how it ends, or nothing anybody does can end it.
5. One of the four open questions goes a year in which no ruler acts on it; or everybody of one birth or creed stands on one side.
6. A card not played is spoken of as true.
