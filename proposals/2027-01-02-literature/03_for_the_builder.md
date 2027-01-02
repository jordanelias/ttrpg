# For the builder: what exists, what is added, what would show it wrong, sources

## Status: steps 1 to 3 APPROVED by the coordinating session, 2027-01-02, each its own pull request, stopping after 3; the rest PROPOSED. Reference; resolves nothing at runtime. Lane IN (reaches FI, SC, FA, WR). Every number [ASSUMPTION; Jordan to correct]. Read at `9b646a4ce`; nothing here was run.

## 1. What is there

| | |
|---|---|
| **A paper that says one thing** | `account`: `terms`, and `said`, one claim whose `chain` ends in its writer (`rosters.yaml: record_kinds`; `effects_information.py::_account_of`) |
| **Reading it** | **taking it in hand** is reading it. Whoever comes to hold it in play learns what it contains and takes its claim as told by the writer, unless they distrust the giver, know better, or see that it is forged (`loop/witness.py`, the account deposit). Two gaps: a paper with no writer on it is skipped, and somebody who holds one **from the first day** is given its contents and not its claim as told (`boot/realm.py`) |
| **Reading another's** | `research`, by anyone in the same place as the paper. Its row asks for presence and not for the keeper's leave. It teaches who holds the paper and its contents, and not the claim as told. It takes ten days, against the part of a day on page 1 |
| **Using it** | a held Record counts as a proof in a hearing (`sigma.py::_sitting_items`). A remembered claim counts only if it is about a deed (`person_q.proof_kind`) |
| **Forging, burning, seizing** | `forge`, `destroy_record` (never chosen in the December survey), `seize` (never chosen) |
| **Where it is** | where its holder stands; with no holder, where it was made (`world_q.place_of`) |
| **Seeding** | `claims/charters.yaml` gives a named person a paper on the first day |
| **Missing** | any title, tongue, or second thing said; any notion of who can read; any way to show a paper without giving it away; any offence of owning. Shutting a school or a copyist's shop: `shut` takes a shrine only, so the four issues' item 8 is still to come |

**`text` is not the place to begin.** It is declared with no fields, and computed play never makes one. `account` already has an author, a reader, a forger and a place in court, so a book is an `account` that says more.

**A warning from the cast session:** of three facts it gave to people who would know them, none had been told to anyone after two seasons. **A thing said by a book that no choice reads will be inert.** So each line of each of the ten must be one of these, or it is not built:
1. a deed somebody did (acts through regard, accusation and testimony);
2. a claim to a town, seat or post, as the charters are;
3. a proposition that people are for or against, which `argue` already works on;
4. an account of the past that differs from one somebody holds (the card *two tellings* reads these for keepers of memory).

| | what its lines are |
|---|---|
| Farm Law | 2 (the farms), 3 (headmen may be put out; burial without a priest) |
| Primer | 4 (town names); its use is to give the tongue |
| Southern Pilot | 4, against what people already hold in `claims/histories.yaml` on who is to blame |
| Acts, Sayings | 3 |
| Settlement | 2 (whose courts) |
| Roll | 2. Being on the Roll has no carrier today: waits on one |
| Book of the War, Spartfell Letters | 1, by people long dead: whether a dead stranger's deed moves anybody is untested. 4 if not |
| Bread Song | 1 |

Tales carry no claim of any kind, so nothing can cite them.

## 2. What is added, in order, each its own pull request

| | the least to add | done when |
|---|---|---|
| **1. A paper may say several things** | optional keys on `account`: `title`, `tongue`, `also` (further claims), `copy_of`. The reading loop takes each claim in turn, for first-day holders and for `research` as for a new holder. An unsigned paper names an unknown hand | a hand-built book with three lines gives each of the three kinds of reader three claims; so do one by a dead author, one unsigned and one under a false name; a one-line account gives what it does today. Two copies can differ by a whole missing line, and two people can hold different versions in good faith |
| **2. Who can read** | tongues derived from post and upbringing, with a written exception per person. Applies only to papers that name a tongue, so no letter or writ in play changes | someone without the tongue holds the book and learns nothing of it |
| **3. The Farm Law and its web** | one seeded book, Rosing its holder; one copy, Vedel its holder; the cardinal's letter and the receipt as accounts | over three worlds and four seasons, at least one of the six people acts on it in each, and not all in the same way; **and more comes of it than in the same worlds with its lines given as plain seeded claims and a charter**, which costs nothing. **Tried: no. See section 4** |
| **4. Asking to see, and reading aloud** | the keeper's leave on `research`, and a part of a day in place of ten; the line read given to everybody present. The fieldwork session asks that it be the same conversation and not a second one | a refusal is met in play; a reading reaches someone who cannot read |
| **5. A page against one's faith** | the reader doubts the paper and whoever brought it, or is left with a question for somebody they trust. Reading never writes `conviction`; the rare last straw comes through the crisis of faith the game already has | no creed moves for a page alone |
| **6. The other nine** | data only | as 3, for each |
| **7. Closing and leave** | waits on the institutions design | |

Stop after 3 if it is inert, and say so.

**Not added:** a second kind of object, a library stock, a reading skill, a measure of fame or danger, a card, an offence, a printing press. Shelves that hold papers while the keeper is out belong to INQUIRY (v19 part 4); until then the keeper carries them.

**Comparing copies (answered by the lies session):** not possible today. A forged paper is found out by its reader alone, with one roll against how well it was made, and is true or false as a whole. Comparing two copies would be a new act, designed here and ending in the same finding a reader reaches. One altered line would be a mark on that line and not a second kind of forgery. Neither is in steps 1 to 3. A forged text is given its maker's gain (`ED-IN-0640`).

## 3. Wrong if

Six worlds, eight seasons, after 6:
1. a creed changed because of a page, in somebody with no earlier wound to it;
2. more than two of the ten are touched by nobody in every world;
3. everybody of one house wants the same thing of the same book;
4. anything in the record lets a reader conclude that the old tales are true;
5. books turn up as the cause of most quarrels: they should be rare and remembered;
6. the same book ends the same way in every world.

## 4. Step 3, tried and not built (2 January 2027)

**The book did nothing that the plain facts did not do. It was not put into the world.** Worlds 0, 1 and 2, four seasons, same seeds, three arms: nothing added; the facts as plain claims with a charter; the papers (the Farm Law with Rosing, Vedel's copy, the order to burn it, the shipowner's receipt, and who believes that whom has it). A throwaway script on steps 1 and 2; nothing of it is kept.

| | papers | plain facts | nothing added |
|---|---|---|---|
| somebody seeks, asks for, gives, copies or burns the book | 0 of 3 worlds | - | - |
| people who come to know what the law says, beyond the two who read it on the first day | 0 | 0 | - |
| the shipowner tries to burn the receipt that names him | 3 of 3 (burnt once, seen twice) | none was given | - |
| the book is laid before a sitting, and told of | world 2 | world 2, of the charter instead | - |
| Rosing charged, worlds 0, 1, 2 | 7, 0, 1 times | 7, 0, 1 | 7, 0, 1 |

- **Nobody can want a paper, or ask for one.** A want is for a person or a place, and no act asks a holder for a thing. So the four who believe they know where the book is never stir.
- **The sitting was no choice.** Whoever sits down to argue brings every paper they hold, whatever the matter (`seam/wrappers/sigma.py::_items_of`). That is how a hidden, stolen book was shown. It is a fault of its own, since it gives secrets away.
- **The order to burn** was cited by Rosing against a charge of plotting, to which it says nothing, because it is a paper about him.
- **The receipt worked at once, for a plain motive.** A paper that says what a *living, named* person did is acted on today.

**What would change it, least first** (none approved):

| | | size |
|---|---|---|
| a | try first a writing about what living people did: the Bread Song, which names Brask. It needs nothing new but a way to be heard, and its claims are of the kind that moved the shipowner | data, and reading aloud from step 4 |
| b | bring to a sitting only papers that bear on the matter | small; the social contest's |
| c | a want may be for a paper, and is met by holding it | small: two places |
| d | ask whoever they believe has it; the answer is to give it, refuse, or say something else | medium; the same conversation as the fieldwork visit |
| e | what the law says as something people are for or against (may the farms put out their headman?), so that a reader has an argument, and Jarl Krag and his tenants have sides | small to medium |

c and d go together: either alone leaves the book where it is. Then the same trial again, same seeds.

## 5. Real cases

Read by a research assistant and not by me. "Summary" means that a later account was read and not the work itself.

| for | case | what was read |
|---|---|---|
| reading to others | Norwich diocese, 1428-31: Margery Baxter's husband read to her at night from a book; she hid a preacher's books | S. Forde, *Leeds Studies in English* (1998), 109-26: the article |
| reading without writing | the two were separate skills | C. P. Wormald, *TRHS* 27 (1977), 95-114: abstract |
| books give words to what a reader already thinks | Ginzburg's miller Menocchio, whose reading was "one-sided and arbitrary"; J. Elliott doubted that he was typical | C. Hill, *LRB* 2:21 (1980): a summary |
| copying time | two to three leaves a day; 200 leaves in two to three months | Camps and others, arXiv 2505.19246 (2025), a modelling preprint, not reviewed |
| lending | Abingdon's books left only against a pledge; the Council of Paris, 1212, called lending a work of mercy | J. W. Clark, *The Care of Books* (1901), about pp. 67-74: in part |
| chained and lending shelves | the Sorbonne had both; 1321 statute | Clark, ch. IV: in part |
| closing by licence | Arundel's constitutions, 1407-9: new translations of scripture needed a bishop's approval | translated text |
| owning as evidence, by rank | William Harry of Tenterden, 1428, confessed to reading English scripture; more than 250 such Bibles survive, many in orthodox hands | M. Dove, *British Academy Review* 10 (2007), 42-45 |
| leave to read | Trent's rules: written licence from a bishop or inquisitor | translated text |
| histories as title | Edward I had monasteries search their chronicles over Scotland, 1291; several found nothing of use | A. A. M. Duncan, "Revisiting Norham" (2008), 69-83: extract |
| forged charters | the *Privilegium maius*, 1358-59: doubted by Petrarch, refused by one emperor and confirmed by another in 1442 | S. Gruber, habsburger.net: a summary |
| a forgery shown by its language | Valla on the Donation of Constantine, 1440, written while he served the Pope's opponent | C. Coleman's introduction (1922) |
| lampoons | libels "read aloud, performed and sung", posted on crosses and church doors | C. Egan, "Libel in the Provinces": accepted text |
| a hidden store | Almonacid, found 1884: Morisco books under a false floor, at first thought worthless and torn up by children; perhaps a bookseller's stock | Codera (1884), quoted in J. C. Villaverde Amieva, pp. 102-3 |

None is copied: no person or book here stands for a real one. Searched for and not found: who was let into princely archives. Clanchy, Stock and Ginzburg were not read directly.
