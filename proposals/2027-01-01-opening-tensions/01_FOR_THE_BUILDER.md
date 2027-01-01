# The opening tensions: for whoever builds it

## Status: PROPOSED with `00_FOR_JORDAN.md`. Reference; resolves nothing at runtime. Not built. Every number is an assumption, for Jordan to correct.

Rulings answered: `ED-FA-0151` to `0157`; beside them `ED-FA-0144` (respect, and mild dislike), `ED-SE-0119` (Halvardshelm, designed elsewhere), `ED-IN-0607`, `0609`, `0611` (the axes, Altonia beyond its two passes), `ED-FA-0113` and `ED-WR-0079` (Altonia by envoys, trade and money, no army).

## 1. What rulers can contend over

The four standing issues have a page and a session of their own; what was measured of them here is at commit `1c891078d`.

**Trade between rulers.** There is no market, toll or duty in play (pull request 1100 holds back charter and staple for that reason), and no running debt (`deck/grievance.yaml`, its head note). What two rulers can contend over with today's acts: grain (`transfer`, `requisition`), the oaths of guild people, the Treasurer's and lords' posts, and papers of account. So the trade cards (1, 2, 3, 14, 15) are things remembered, asked for and argued, which grain can settle. The geography gives the contest: Feldmark's granary under the King, on which Hafenmark depends for food; Gransol's harbour and Saltbrück's salt under the Duchess; Sundfjord under the Duke; direct Altonian trade through the King's pass, Löwenskyst, and the Schoenland route from Gransol (`valoria_geography_v30.yaml`, settlement descriptions).

## 2. The deck

**One deck, the one that exists.** `deck/grievance.yaml`, drawn by `boot/realm.py::draw_tension`. The fifteen go there. The four cards there now name none of the three and stay as a separate draw of one, as today, or go: for Jordan, if the coordinator thinks it worth asking.

**What changes:** the draw deals four and not one, under the rules in `00`; strife's `touched` and `seasons_ago` on a seeded fact (`c953e8be1`, branch `claude/strife-decks`). An `aim` in each of these cards carries **no** `stance:`, since `stance: -1` writes a strong dislike, which `ED-FA-0144` rules out.

**Two wait** on the four-issues session: 5 (Doukas resident at Löwenskyst) and 13 (`shut` reaching a school). The other thirteen still meet the rules of the deal.

**One aim a card, held by whoever was wronged.** The first trial gave both sides an aim. The same people then pledged to both, as they do today with any two opposed aims, and the King's side drew nearly all the pledges. The other side answers what is asked of them.

**What makes a card weigh towards a demand** is strife's rule, unchanged: a wrong done to the house, in two seasons, the first at least a year before. Cards 2, 9 and 15 carry that, **at different ages**, so that not every quarrel is ripe on the first day: 9 at four and two seasons before (a demand may be made in the first season), 15 at three and two (from the second), 2 at three and one (from the second). Card 11 carries one old wrong. Card 7 is close to a court, and not to a demand, since the Church holds no house's quarrel. The others are a memory on both sides and one aim.

**To stand as a trouble on the first day** a card needs a dated event in the log, which the card's form cannot lay down; `harness/corpus_run.py::fold_prehistory` can, and puts the acts through the real rules. Cards that would then meet a strife card's conditions: 6 and 10 (a plea unanswered: *The plea of those held lower*), 9 (a holder dismissed who still lives: *Two claimants*), 11 (*the oath given back*), 12 and 7 (*the Church asks*). The Chronicle session asks for the same event, so that the record has a true "since when". **Recommended:** build the deck first with memories, wrongs and aims; lay down the events when the strife cards can be played.

**Facts taken from what exists:** Lowenskyst is the pass and the garrison; Goldenfurt has the tolled ford; Stillhelm is southern and the Crown's; Gransol has the Duchess's court, harbour and Parliament; Grauwald is the Einhir heritage site where Vedel copies suppressed texts and Askeland teaches; canon has Altonia destroy records, direct trade since 238, a Crown consecrated by the Church and "the Crown is first among equals". **Invented:** each card's event, date and sum; and that the Duchess's courts rest on an Altonian charter.

**Left out.** Marriage and inheritance, and wrongs done to a person, since canon gives none among the three (`ED-FA-0154`). The death of the first Almqvist, whose author is Jordan's to name (`E-01`).

## 3. Real cases, read

| card | case | what was read |
|---|---|---|
| 4 | Edward I's inquiries into private courts | Statute of *Quo Warranto*, 1290: holders had to show they had used their liberties since before King Richard's time, or be judged by their charters ([text](https://constitution.org/1-History/eng/stat_quo_warranto_1290.html)). So the King's question has an honest answer, and the Duchess has one older than his crown |
| 7 | Henry II and the clergy | Constitutions of Clarendon, 1164, clause 3: if the clerk is convicted or confesses, "the church ought not to protect him further" ([Avalon, Henderson's translation](https://avalon.law.yale.edu/medieval/constcla.asp)) |
| 3 | Orkney and Shetland, pledged by Christian I of Denmark and Norway to James III in 1468 and 1469 for a dowry, and annexed in 1472 | B. Smith, [Shetland Museum and Archives](https://shetlandmuseumandarchives.org.uk/blog/550-years-ago-how-shetland-became-part-of-scotland), 2022, part 1 only; not peer-reviewed. He doubts Christian meant to redeem them. From it: a pledge outlives what it was given for |
| 5 | the Hanse merchants in London | they "elected their own alderman in their own guildhall" ([Map of Early Modern London](https://hcmc.uvic.ca/~london/site/old/6.3/STEE2.htm), a page that calls itself a draft; read in part). *Limit:* an alderman, and no proof here of a court over Englishmen |

Card 1 follows Jordan's own scene in its matter. The other ten rest on no case.

## 4. The trial

<!-- TRIAL -->

## 5. Wrong if

Six worlds, eight seasons.

1. In more than one world of six, by the end of the third season, no card's matter has been written about, argued, offered over or taken to court by either of the two it lies between.
2. Most worlds come to the same quarrel, or to war between the same two; or any world opens with two demands in its first season.
3. Any of the six feelings among the three stands below mild dislike on the first day because of a card.
4. A card says how it ends, or nothing anybody does can end it.
5. A card not played is spoken of as true.
