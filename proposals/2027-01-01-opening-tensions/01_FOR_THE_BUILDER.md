# The opening tensions: for whoever builds it

## Status: RATIFIED with `00_FOR_JORDAN.md` (`ED-FA-0171`). Reference; resolves nothing at runtime. Every number is an assumption, for Jordan to correct.

**As built**, where it differs from what follows. The cards are `engine/season/deck/quarrels.yaml`, a family of their own beside the four old grievances, of which one is still drawn. The deal is `boot/realm.py::deal_quarrels`. "Letters sent" is something held: whoever was written to knows the writer's side of it, from them. Both sides' accounts are never crowded out of memory. **Each side has cause to speak of it to the other** (`world_q.quarrels_to_raise`, the reason `old_quarrel`): whoever holds themself wronged puts it to them, in person or by letter, and they answer for their own side. Each says it to the other once, a letter sent before the first season counting as said, and again only on hearing of a fresh wrong by the other's house. Nobody raises it with somebody they have forgiven, or once the accused has taken up the aim. Without that, nobody in the trial worlds raised a card's matter. It is for dealt cards alone; a quarrel grown in play has no words of its own to be told in, and would need a rule of its own. Card 10's wrong is laid to Varfell's house, and not to Sundfjord: the goods were kept at Gransol. Card 14's plea is dated thirteen seasons back, which is the winter four winters ago, where the table below has sixteen.

**Each card's wording was mended to say what is at stake, who gains and who loses by it, and why it has come to a head now** (`ED-IN-0640`). The quarrel, the two sides and the deeds are as approved. These particulars were added and are invented, for Jordan to correct: **1** Varfell was buying bread for the winter, and the next harvest waits on whose count is used. **2** The price was not returned. **3** The Duke has called in the loan, and the King keeps the toll. **4** Her courts keep the fines they take, and the King has written that the charter will not do. **6** The field lies unsown this spring, and others may follow. **7** What was stolen was a timber merchant's, and the sentence has not been carried out. **8** The old families' fields were written down in the books, and two families are asked to prove a field is theirs. **9** A living went with the post, and the Duke will not have a third taken. **10** The town means to sell the goods it kept. **11** The commune paid for its freedoms, first the King and then the Duchess. **12** The farms cannot bear a third levy. **14** The Duke bought the bread on credit, and the sellers want their money this year. **15** Without salt the fishers cannot keep their catch.

Rulings answered: `ED-FA-0151` to `0157`; beside them `ED-FA-0144` (respect, and mild dislike), `ED-SE-0119` (Halvardshelm, designed elsewhere), `ED-IN-0607`, `0609`, `0611` (the axes, Altonia beyond its two passes), `ED-FA-0113` and `ED-WR-0079` (Altonia by envoys, trade and money, no army).

## 1. What rulers can contend over

The four standing issues have a page and a session of their own; what was measured of them here is at commit `1c891078d`.

**Trade between rulers.** There is no market, toll or duty in play (pull request 1100 holds back charter and staple for that reason), and no running debt (`deck/grievance.yaml`, its head note). What two rulers can contend over with today's acts: grain (`transfer`, `requisition`), the oaths of guild people, the Treasurer's and lords' posts, and papers of account. So the trade cards (1, 2, 3, 14, 15) are things remembered, asked for and argued, which grain can settle. The geography gives the contest: Feldmark's granary under the King, on which Hafenmark depends for food; Gransol's harbour and Saltbrück's salt under the Duchess; Sundfjord under the Duke; direct Altonian trade through the King's pass, Löwenskyst, and the Schoenland route from Gransol (`valoria_geography_v30.yaml`, settlement descriptions).

## 2. The deck

**One deck, the one that exists.** `deck/grievance.yaml`, drawn by `boot/realm.py::draw_tension`. The fifteen go there. The four cards there now name none of the three and stay as a separate draw of one, as today, or go: for Jordan, if the coordinator thinks it worth asking.

**What changes:** the draw deals four and not one, under the rules in `00`; strife's `touched` and `seasons_ago` on a seeded fact (`c953e8be1`, branch `claude/strife-decks`). An `aim` in each of these cards carries **no** `stance:`, since `stance: -1` writes a strong dislike, which `ED-FA-0144` rules out.

**Two wait** on the four-issues session: 5 (Doukas resident at Löwenskyst) and 13 (`shut` reaching a school). The other thirteen still meet the rules of the deal.

**One aim a card, held by whoever was wronged.** The first trial gave both sides an aim. The same people then pledged to both, as they do today with any two opposed aims, and the King's side drew nearly all the pledges. The other side answers what is asked of them.

**What makes a card weigh towards a demand** is strife's rule, unchanged: a wrong done to the house, in two seasons, the first at least a year before. Cards 2, 9 and 15 carry that, **at different ages**, so that not every quarrel is ripe on the first day: 9 at four and two seasons before (a demand may be made in the first season), 15 at three and two (from the second), 2 at three and one (from the second). Card 11 carries one old wrong. Card 7 is close to a court, and not to a demand, since the Church holds no house's quarrel; so every deal must hold one of 2, 9 and 15. The others are a memory on both sides and one aim.

**The quiet cards.** As a memory and an aim alone, five cards gave nobody anything to do. Two cures were tried in world 1, all five dealt at once.

- **An offer in writing, waiting on the first day** (`covenant`, form `accord`): fails. All five were accepted in the first season by the one accused, who then pressed others to pledge to it too. *A yes costs nothing*, and nothing holds them to it. This bears on any terms, a peace included.
- **One old wrong of a kind the game counts** (three seasons, beside the same five cards without): the Duke demanded of the Duchess in season 1, where without them there was no demand; he spoke of her or to her 58 times against 11. That is two cards against her adding up (1 and 10). Against the King and the Confessor, one wrong each, little differed.

So each carries one, small, as a seeded fact in the Duke's memory:

| card | who did it | the deed (`predicate`) | to whom (`touched`) | seasons ago |
|---|---|---|---|---|
| 1 | the Duchess | `site.damaged` | Sundfjord | 2 |
| 3 | the King | `commitment.ended` | Varfell | 8 |
| 8 | the Confessor | `requisition.taken` | Grauwald | 16 |
| 10 | the Duchess | `requisition.taken` | Sundfjord, where the families live | 8 |
| 14 | the King | `petition.ignored` | the Duke, who holds it | 16 |

*In the trial 1 was a post taken and 8 a place damaged*; these are smaller, or unlike their neighbours, and are to be played again when built. The old plea is no harm in strife's reckoning, and brings no motion either: it lowers what the Duke thinks of the King, and is told. Two of these wrongs by one ruler against the other open the way to a demand, as 2, 9 and 15 do alone.

A plea laid down before the first day is not a cure either: `fold_prehistory` runs an act at the world's own first tick, `asks.yaml` has no ask for a toll, a book or a town roll, and a refused plea is no harm.

**Which cards could lead to war.** Not by themselves: strife's rule wants a demand that stands unmet, and then a fresh grave wrong. 2, 9 and 15 open the way to a demand. 11 is one small wrong short of it. 3, 4 and 6 set the same two against each other and may bring that wrong. 7, 8, 12 and 13 are with the Church, which fights no war. 1 and 10, dealt together, do as well. 5 and 14 are talk until somebody acts on them.

**To stand as a trouble on the first day** a card needs a dated event in the log, which neither the card's form nor `fold_prehistory` gives today. The memory itself can carry a true date (`seasons_ago`), and that is what the Chronicle can show as "since when".

**Facts taken from what exists:** Lowenskyst is the pass and the garrison; Goldenfurt has the tolled ford; Stillhelm is southern and the Crown's; Gransol has the Duchess's court, harbour and Parliament; Grauwald is the Einhir heritage site where Vedel copies suppressed texts and Askeland teaches; canon has Altonia destroy records, direct trade since 238, a Crown consecrated by the Church and "the Crown is first among equals". Canon also frees the Church's lands of tax, by the Altonian grant kept at the Settlement, so card 12 is about how far that reaches and not whether it stands; and the cast list has Maret Uln as the Duke's secret agent, so in card 9 the King is right about them. **Invented:** each card's event, date and sum; and that the province's courts rest on an Altonian charter.

**Left out.** Marriage and inheritance, and wrongs done to a person, since canon gives none among the three (`ED-FA-0154`). The death of the first Almqvist, whose author is Jordan's to name (`E-01`).

## 3. Real cases, read

`ED-IN-0610`: a card not written by Jordan must be informed by historical research, else it is not built. **Cards 10 and 14 have none that could be read**; Jordan has adopted them as their own. Card 1 follows his scene. None of these is a model for how a card ends.

| card | case | what was read, and how far it goes |
|---|---|---|
| 2 | Norway, 1280s | the Hanse towns and Denmark kept grain from Norway, and "in the end the Norwegians had to yield" ([University of Oslo](https://www.dokpro.uio.no/umk_eng/myntherr/em.html)). Bread as a hold on a neighbour |
| 3 | Orkney and Shetland, pledged by Christian I to James III in 1468 and 1469, annexed in 1472 | B. Smith, [Shetland Museum and Archives](https://shetlandmuseumandarchives.org.uk/blog/550-years-ago-how-shetland-became-part-of-scotland), 2022, part 1 only; not peer-reviewed. A pledge outlives what it was given for |
| 4 | Edward I's inquiries into private courts | Statute of *Quo Warranto*, 1290: holders had to show use since before King Richard's time, or be judged by their charters ([text](https://constitution.org/1-History/eng/stat_quo_warranto_1290.html)) |
| 5 | Venice in Constantinople, 1198 | D. Penna, "Venetian Judges and their Jurisdiction in Constantinople in the 12th Century", *Subseciva Groningana* 8 (2008), [pp. 137-138](https://ugp.rug.nl/sg/article/view/28759): at the Venetians' request, the emperor let their judge try money cases between his subjects and Venetians, but only where the Venetian was the one accused. Card 5 turns on that limit |
| 6 | the princes of the Empire, 1231 | "The serfs of princes, nobles, ministerials, and churches shall no[t] be admitted to our cities" ([art. 12, Thatcher and McNeal](https://history.hanover.edu/courses/excerpts/344fii.html)) |
| 7 | Henry II and the clergy, 1164 | Constitutions of Clarendon, clause 3: a clerk convicted or confessing, "the church ought not to protect him further" ([Avalon, Henderson](https://avalon.law.yale.edu/medieval/constcla.asp)) |
| 8 | Louis IX and the Talmud, 1240 | the Pope asked, the King ordered the seizure ([History of Information](https://www.historyofinformation.com/detail.php?id=1521), citing Marcus 1999; a reference page) |
| 9 | Gerald of Wales, passed over for St Davids, 1176 | the King rejected him, "possibly because" of his Welsh blood and kin; Henry is quoted as saying that it would "give strength to the Welsh" ([Wikipedia](https://en.wikipedia.org/wiki/Gerald_of_Wales), hedged there) |
| 11 | Armagnac and Albret, 1368 | lords of the Black Prince quarrelled with him over a tax, and those who followed them "turned to the French, ultimately appealing to Charles V" ([Gascon Rolls, introduction to C 61/82](https://gasconrolls.org/edition/calendars/C61_82/document.html)) |
| 12 | *Clericis laicos*, 1296 | Boniface VIII excommunicates lay rulers who "impose, exact or receive" payments from the clergy without leave ([Henderson](https://sourcebooks.web.fordham.edu/source/b8-clericos.asp)) |
| 13 | Archbishop Arundel's rules, 1407 to 1409 | nobody to preach unexamined; "masters and all who teach boys" to teach nothing contrary ([Marlowe's translation](https://bible-researcher.com/arundel.html)) |
| 15 | fishermen and the Bergen merchants | producers "risked being caught in a system of credit from which it could be hard to escape" (M. Njåstad, 2022, [abstract only](https://cambridge.org/core/books/food-culture-in-medieval-scandinavia/stockfish-distribution-getting-stockfish-to-the-consumer/038C48C4CE114934320C6B609AEFAE32)) |

## 4. The trial

On a scratch copy of `claude/strife-decks` (`c953e8be1`), cards written as above, without papers. It stands on the old base: no faith mend (#1157) and not the rulers' new rows. Nothing of it is in the repository.

| | world | dealt | what came of it |
|---|---|---|---|
| **First deal**, four seasons, 5 and 13 still in, 2 and 9 both ripe on the first day | 0 | 5, 9, 12, 15 | the Duke demands of the King in season 1; his motion to unseat the King fails in season 2 |
| | 1 | 2, 3, 9, 15 | the Duchess and the Duke both demand of the King in season 1 |
| | 2 | 2, 5, 10, 11 | the Duchess demands of the King in season 1 |
| **Second deal**, three seasons, as proposed now | 0 | 2, 3, 12, 14 | the Duchess may demand of the King from season 2, and has not |
| | 1 | 1, 4, 10, 15 | the Duke demands of the Duchess in season 2, and is to carry it to the King |
| | 2 | 1, 3, 8, 9 | the Duke demands of the King in season 1 |
| **Without the deck** (today's one old grievance stays), four seasons, world 2 three | 0, 1, 2 | | no demand |

No war in any. No card was settled. By the end of the first season the feelings among the three were within a step of the same world without cards.

**Which cards were taken up.** Counted as acts that name a card's aim. Those whose aim is the King's or the Confessor's (4, 11, 12) drew dozens of offers and pledges each, for those two offer much. Of those held by the Duke or the Duchess, the ones with two old wrongs brought demands in five of the six deals. The others (1, 3, 8, 10, 14) were named by nobody, but for 3 in the first deal, where the King had an aim in it too. See *The quiet cards*, above.

**Not shown:** what the King answers to a demand; anything past the fourth season; whether a card can be settled. Three worlds a deal is few.

## 5. Wrong if

Six worlds, eight seasons.

1. In more than one world of six, by the end of the third season, no card's matter has been written about, argued, offered over or taken to court by either of the two it lies between.
2. Most worlds come to the same quarrel, or to war between the same two; or any world opens with two demands in its first season.
3. Any of the six feelings among the three stands below mild dislike on the first day because of a card.
4. A card says how it ends, or nothing anybody does can end it.
5. A card not played is spoken of as true.

## Review record

| | run, or not run and why | what came of it |
|---|---|---|
| Premise check | the trial, section 4 | the first deal pressed the King twice at once in one world; it was spread and tried again |
| One Opus critic, one round | on commit `916860aa3` | ten findings, all taken: no real case was cited for ten cards (`ED-IN-0610`); a plea before the first day would not work; the comparison lacked a world; a deal could leave no demand in reach; card 2's dates; cards 4 and 12 against canon; card 9's missing fact; the table |
| After the critic | the cases read; world 2 played without the deck; the two cures tried | not reviewed again |
