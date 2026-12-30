# Parliament of Valoria: the organisation

## Status: APPROVED by Jordan, 30 December 2026 (`ED-IN-0612`), with his changes to who votes. Not built.

Where `ED-IN-0612` and this page differ, the row holds.

2026-12-30, read from the tree before pull request #1040 merged. Nothing here is built or run. Labels: **[owner ruled]**; **[delegated]** (decided on delegation,
reversible); **[our choice]** (no source, no ruling); or a source S1-S6.
## 1. What runs today
- **Who sits.** `members_of` (in `engine/season/queries/world_q.py`) seats anyone holding a post at town rank or higher: about 32 people, among them the royal
  family, the Confessor, four cardinals, an inquisitor, the spymaster, the guard captain, two Riskbreakers, guild officers and the roll's own clerk.
- **How it votes.** `motion_side` (same file): against the King the mover is for, everyone sworn to the King is against, anyone else is for only if personally
  wronged, and the rest have no vote. The Duchess, the Duke and four officers who hold Valorsmark towns are sworn to the King, so 0 carried of 24 is the
  rule's own result.
- **Why days lapse.** `loop/calendar.py::_motions` drops a named day if its mover is dead, held or on the road, the holder has left the post, or the plot is
  over: 47 of 126.
- **What needs leave.** Levying grain on land not one's own, and giving land away (`consented`; `rosters.yaml: consent_acts`). The leave travels as a petition
  to a court list. `parliament_sits` is a stand-in read off any realm court.
## 2. Sources opened (primary texts in translation unless marked)
- **S1 Golden Bull 1356** (avalon.law.yale.edu/medieval/golden.asp): ch. 20, a vote "may not devolve upon any other than upon him who is recognized as
  possessing that principality itself"; ch. 2, the majority's choice stands "as if it had been unanimously carried"; ch. 12, the electors meet "once every
  year".
- **S2 Magna Carta 1215** (sourcebooks.fordham.edu/source/magnacarta.asp): cl. 12, no aid "without its general consent"; cl. 14, a fixed day and place, and
  business goes ahead though not all come; cl. 61, a wrong is reported, the king has forty days to mend it, and only then may the barons act against him.
- **S3 Confirmation of the Charters 1297** (avalon.law.yale.edu/medieval/confcha.asp) cl. 6: no "aids, mises, nor prises ... but by the common assent of all
  the realm".
- **S4 Walsingham, the Good Parliament 1376** (sourcebooks.fordham.edu/source/1376goodparliament.asp): the king's chamberlain accused in parliament and
  deprived "by judicial sentence of his office".
- **S5 Henrician Articles 1573**, **S6 Reichstag, Sejm, Aragon** (Wikipedia only): a law-breaking king frees his subjects from obedience; members sent envoys;
  the one-man veto and unanimity are how such bodies jammed.
- **Not opened:** the 1401 roll on grievances before money (paywalled); the depositions of 1327 and 1399; any monograph. Games (one read at acoup.blog, two
  from memory) taught only: votes must belong to named people, not to a meter.
## 3. The organisation
1. **One Parliament** [owner ruled, ED-IN-0353], at Valorsplatz.
2. **The land sits.** Each town of the three duchies carries one vote: 18, as 8, 5 and 5 [owner ruled, ED-SE-0112 and today's words]. The vote goes with the
   town [S1 ch. 20]. Its voter is the lesser noble seated in the town's lord post. Where the King, Duke or Duchess holds the town themselves, somebody
   they name votes for it, not they in person [owner ruled, ED-IN-0612: "lesser nobles or royal appointees"]. Granting a town gives away a vote.
   Taking a town by force does not take its vote: the house with title keeps it until title passes [owner ruled, ED-SE-0115].
3. **Who does not vote.** The royal family, court officers, Löwenritter, guildsmen, the clerk and churchmen, unless one holds a town. Hafenmark's burghers vote through
   the commune's elected Banneret, who holds a town. Himmelenger lies outside the duchies [owner ruled, ED-SE-0112], so the Church has no vote; it must agree
   before a king is unseated [delegated, ED-FA-0119].
4. **The count.** More for than against carries [S1 ch. 2]; nothing is rolled [delegated, ED-FA-0119, ED-WR-0107]; a tie fails [our choice]; no veto, no
   unanimity [S6].
5. **The sitting.** One fixed day a year; nobody calls it [S1 ch. 12; S2 cl. 14]. Every waiting question is counted that day, whether or not its mover is
   there. A voter who has heard of it and is not a prisoner answers, in person or by envoy [S6]; one who has not heard, or is held, casts nothing; business
   goes ahead without them [S2 cl. 14]. The King presides; where the King is a party, the highest-ranking member who is not [delegated, ED-FA-0119].
6. **Only Parliament can:**
   - recognize a house's claim to a town it took by force and has held for five years [owner ruled, ED-SE-0115, ED-SE-0116];
   - give leave to levy grain on land not one's own, a vassal's included [delegated, ED-WR-0107, ED-WR-0119; S2, S3];
   - give leave to give land away (the engine asks this today, through the same test as the levy);
   - empty a post of the realm, by a count of its voters [S4];
   - unseat the King: a wronged or unheard member puts the wrong to him, he has a season to mend it, then the motion, the count, and the Church's agreement
     [delegated, ED-FA-0119; S2 cl. 61].
7. **How a voter decides** (first rule that applies; no new feelings):
   - *Party.* The mover is for; the one whose land or post is at stake is against; a king has no vote on his own case [delegated, ED-FA-0119].
   - *Redress first.* A voter the asker has wronged or left unheard votes against the asker's request; one wronged by a post-holder votes to remove them [S2
     cl. 61]. Engine: `wronged_or_unheard`, the test that already opens a motion.
   - *Oath, on removals only.* A voter sworn to the person being removed votes against, unless freed by the rule above [the standing MOTION card; S5]. An oath
     does not bind a vote on leave.
   - *Regard.* Otherwise the voter sides with whichever of the two people they regard more, and abstains if equal. Engine: `regard`, one number already summed
     from deeds seen and told, dues unmet, kin, caste and creed. The six axes enter here, through people [owner ruled: factions never act]. Each vote is a
     named deed, judged like any other.
8. **Defeat and boycott.** A failed question cannot be put again by the same mover this season or next [our choice; the bar `motion_open` already applies].
   Not answering is a vote not cast; the rest can carry without it.
9. **Cost to a character.** One day a year; no travel, petition, docket or hearing is needed to be counted.
## 4. The realm's posts
- **Four today:** Royal Marshal, Lord Treasurer, Lord Steward, Chief Parliamentary Clerk; officers stationed in the duchies join later. Outside the shares:
  the Grand Master and Riskbreakers (the Order serves the realm and acts for the sovereign [owner's words today]), the Spymaster and the Guard Captain.
- **Shares by towns held now** [owner's words today]: 4 x 8/18 = 1.8; 4 x 5/18 = 1.1; so **King 2, Duchess 1, Duke 1**.
- **A vacancy** goes to whoever is furthest below their share that day [our choice]. A changed map dismisses nobody.
- **Parliament does not confirm; it can empty a post** [S4]. Today all four are the King's people.
## 5. The arithmetic (a check)
Built today: 14 lord posts, each with its own holder (the 19-town map is not yet in `offices.yaml`). Valorsmark 6: the King; Reichard, Thale, Voss, Strand
(each also a King's officer, sworn to him); Kronvald. Hafenmark 4: the Duchess; Heljason; Geirson; Falkenrath the Banneret. Varfell 4: the Duke; Holdar;
Torberg; Stenskald. On the ruled map the four towns with no lord post and the heads' own would be cast by people they name: King 3 of 8, Duchess 2 of 5, Duke 2 of 5 (assumed
from the split).

| Line-up | Ruled (18) | Built (14) | Result |
|---|---|---|---|
| Valorsmark alone, both others against | 8 to 10 | 6 to 8 | fails: with 8 the King must win somebody over |
| Valorsmark with either other house | 13 to 5 | 10 to 4 | carries: each smaller house can make the majority |
| Hafenmark and Varfell, all of them | 10 to 8 | 8 to 6 | carries |
| The same, one of them turned | 9 to 9 | 7 to 7 | tie fails: one vote won stops them |
| The King asks; nine against, one abstains | 8 to 9 | 6 to 7 | fails: nine of the ten can stop him |

Unseating, built map: the King has no vote; six voters are sworn to him (Duchess, Duke, four officer-lords) and vote against unless he has wronged them; seven
are free. He falls only if the free turn almost as one or he has wronged his own sworn; then the Church decides. No house always wins and each completes a
majority, until one house has title to more than half the towns: conquest shows in Parliament only once it is recognized (ED-SE-0115, ED-SE-0116).
## 6. The smallest set of code changes (each names its owner in `engine/season/`)
1. `queries/world_q.py::members_of` and `rosters.yaml: office_bodies.members`: one voter per town, read from the `off_lord_*` posts, falling back to
   `governing_hold` (who holds a place; alone it returns only the three heads). Deleted: the rank rule and its loader `_load_body_members`.
2. `world_q.motion_side`: the four rules of §3.7. Reuses `wronged_or_unheard`, `sworn_men`, `regard`.
3. `loop/effects_governance.py::_eff_motion` and `world_q.motion_present`: count the town votes of those who have heard and are free; for a realm post a
   carried count empties it (today only plotters count and a superior strips). `loop/calendar.py::_motions`: on the sitting day a question is counted without
   its mover; the day is one data row.
4. Leave for `requisition` and `give` goes to the same count. Carried, the presiding member writes the paper, never the asker (`consented` refuses leave its
   own user issued); `consented` and `leave_stands` are untouched. Deleted: the petition-and-docket road for leave.
5. `world_q.parliament_sits` reads "the sitting counted within the year". It will then be true in nearly every world, so the difficulty it adds to entering
   another's land in peace (`entry_ending`) becomes standing; worth a look.
6. `state/gate.py::may_fill` (who may name to an empty post): for the four realm posts, the head furthest below share. Kept: the `parliamentary_debate` row of
   `arrangements.yaml` (the default hearing and the Clerk's nomination use it).
## 7. Three tests that could prove this wrong
1. **The count.** Every bloc line-up and single defection on the built realm: wrong if a house with half the towns or fewer carries alone, or some house is in
   no winning line-up.
2. **The measured run** (three worlds, four seasons): wrong if a waiting question goes uncounted on the day; if the King falls having wronged nobody, or never
   falls where he has wronged every lord; or if over half of questions carry.
3. **Leave.** Wrong if a levy or cession on another's land succeeds without a carried count, is refused with one, needs a petition, or is licensed by the
   asker's own paper. Control: the same worlds with no sitting day.
## 8. What the owner chose (`ED-IN-0612`)
1. **By land:** "votes by land approved for parliament".
2. **The Church does not vote** while its ground lies outside the duchies: read from "votes by land" [our reading; his to correct].
3. **Two of the four posts are already held** at the start by people the Duchess and the Duke named: "yes two of the offices held by Duke and duchess".
4. **To settle in the build:** how a head names the voter for a town they hold. First choice: the lord's seat they may already hand over. Section 5 counts such
   towns as the heads' own votes; the persons named may vote otherwise, so its bloc arithmetic is the most a head can expect and not a certainty.
## 9. The alternative rejected: estates in benches
Lords, clergy and towns each a bench with one voice, two of three to carry (Sweden, the Reichstag). Its case: real assemblies seated their church and towns,
and it writes three of the six axes into the structure. It loses because the first contest named is three houses competing to rule and benches cut across
houses; a clergy bench hands the Church a third of every decision from the first day, granted rather than growing; it needs rolls of clergy and townsmen the
engine does not hold; and 14 to 18 voters make three handfuls. The axes still reach the count (§3.7).
## 10. Not verified
- Nothing was run; the arithmetic is by hand from `offices.yaml`. A lord's house is their post's duchy, not their loyalty.
- S5, S6 and envoys rest on Wikipedia; "redress first" is opened only as the forty-day rule; no opened source covers an assembly deposing a king. Unknown: how
  often `regard` ties; whether every voter hears in time; the four unbuilt towns.
