# Three rulers: for whoever builds it

## Status: PROPOSED and HELD, 2027-01-01, with `00_FOR_JORDAN.md`. Reference; resolves nothing at runtime. Building is paused. Every number is an assumption, for Jordan to correct.

Rulings answered: `ED-FA-0128` to `0135`, `ED-FA-0127`. **The three models lead** (Bismarck, Henry VIII, Richelieu with von Lohengramm). Jordan's Parliament scene is illustrative and sets no rule of behaviour; the archived papers come second (section 8). Nothing here names a person in code. What differs between the three is their rows.

## 1. What was run

`main`, before `ED-FA-0129` was recorded (no game code has changed since). `storybar.drive`, arm `off`, `PYTHONHASHSEED=0`.

**One year, deed by deed** (worlds 0 to 3). `church_influence` at each close: 33, 38, 43, 48 in all four, the season cap every time. Wars, demands, towns seized, battles won: 0. Duchess: `compliance.given` 0, `withheld` 63; terms accepted 0, declined 71. Pleas put to the King 60, granted 10; to the Confessor 42, granted 21. Acts of the three toward an Altonian of the cast, or the reverse: 0. Between the three, nearly all dealing was the King's (225 offers to the dukes; the two dukes made 10 between them). World 1: the Duke's `motion`, carried; the Confessor strips the King; the Queen's `succeed`; the Duke's own refused.

**Season by season** (the same worlds, `main` at `52116c01`, same game code; 5, 5, 6 and 5 seasons). 63 ruler-seasons. Read at each close: towns, votes, posts held by the house, its people, those sworn to the seat, soldiers, mean regard, coin. Weaker means more of these fell than rose, or the seat was lost.

| | ended weaker |
|---|---|
| coin counted | 12 of 63 (King 7, Duchess 3, Duke 2) |
| coin left out, since it rose in all 63 | 23 of 63 |

Votes fell 15 times and rose 8; posts fell 13 and rose 8; towns never moved. Deaths among the three: 0. Regard, first day to last: Duchess to King fell in all four (-3.0 to between -4.2 and -13.6); King to Duke rose to 12.5 and 14.0 in two worlds; King to Duchess eased in three of four. **Not measured:** rights, debts, the Church's favour, which the game does not hold; eight seasons; what killed anybody, since two named officers died in world 0 and nobody of the three.

**The trial.** Worlds 1 and 2, two seasons, on a copy of the repository with the three's pursuits, wants and lines rewritten (the Duchess still on Catherine, before `ED-FA-0131`). Control: the same seasons untouched. The Duke's lies fell from 41 and 15 to 4 and 2; the King's rose, and he put both dukes under warrant; the two dukes' mix of acts grew more alike (0.22 to 0.77, where 1 is identical). Rows alone do not do it.

**The blind reading.** One reader, once, was given twelve sheets counting a year's acts, names removed. All twelve were sorted into the right three people. The King was named with fair confidence, by rank; Duke and Duchess were named rightly but at "low" and "very low" confidence. No sheet showed Altonia, the caste, or the Church used for an end.

## 2. The parts

| | rests on, today | the least to add | cost, and what it touches |
|---|---|---|---|
| **A. Steps toward an aim** | `goals.yaml`: both dukes' "takes the Crown" have as object the house's *own* seat, and `goal_deeds: rule` lists only oaths, releases and harms to whoever sits there. `person_q._cause` already turns what someone's deeds did for one's house into regard | on `rule`: a claim made, a vote, a judgment, a blessing, a right granted to the claimant. Unseating the King is no step by itself (`07_axes.md`: hurting one house is no help to another). Check first that each kind records for whom it was done | rows, perhaps one field |
| **B. Favour that follows use** | A gives `_cause` something to read. In the way: the Duchess's fixed sides (`goal_hafenmark_church_influence_suppressed`, `stance: -1`; a feud with Cardinal Olafsson) | that ambition becomes *the Church serves Hafenmark's claim and does not judge it*, with deeds both ways; a deed done by right of a post is also laid at its house (change H of `05_factions.md`, approved) | H as planned; one goal row |
| **C. Being gained on** | `rosters.yaml: harm_grades`, which Strife's `harms_between` reads (branch `claude/v19-war`). `tenure.revoked` and `arrest.made` are there at 2 | at a third: a judgment found against you, a motion carried against you, a sworn lord won away. **Never one's own refused demand** (ruled) | each needs a `deed_touches` row. `harm_grades` also feeds how everybody feels, so play it with and without |
| **D. Yes, on a condition** | `instruments.yaml` forms already have `due` clauses, something a named person must be seen to do. An offer can be answered only yes, no, or by another offer | one more answer among the others, *yes, on a condition*, which the King's model leans to most: a motion, a plea or an offer is granted with one `due` clause attached. A missed condition is a broken promise, as now | the largest part |
| **E. Seeing people beforehand** | `argue`, `tell` and `covenant` with a voter; `motion_side` decides each vote by wrongs, oaths and regard | one occasion: an open motion prompts its mover and whoever it touches to see those who will vote | one `occasion_answers` row and its stamp |
| **F. First-day papers** | open cases, petitions, oaths, refused bonds, papers | rows, once Jordan has corrected the three pairs | content |
| **G. Staying alive** | `world_q.mortal_terms`, the one place a felled or stricken body is judged | see section 4 | small |
| **H. Parliament's grants** | `motion` counts three kinds: unseat, empty a post of the realm, leave to levy or cede. Forms of lasting right exist (charter, farm, staple, immunity) | a fourth kind: the realm as grantor of one of those forms, ended only by another count. Condition by D | **some of the forms do nothing yet**: pull request 1100 holds back charter and staple until trade exists, and its immunity does not stop a levy. Start with a right that already bites |
| **I. Informants** | see section 5 | | small |
| **J. A refusal with a whom or a what** | `lines` name acts only (`choose.strike_scruples` compares the verb) | a line may be an act *with* a house, or *binding one* to something | one comparison and the loader's check |
| **K. Who they are** | `npc_registry.yaml`, `npcs.yaml` | section 3 | rows |

**A fact said aloud** needs nothing new of its own: what one holds can be told before witnesses and argued in Parliament. What is missing is a *published* figure to be caught out. Left out; the Duke works with what informants bring.

**Where the ladder ends.** Agreed with the Strife session: no second counter and no second gate. The formal demand is the last soft move and Strife's first step. One condition is added in `war_stage` before `open`: since the first harm, the declarer has used at least two different soft means against that house. It reads the declarer's own deeds, which is nearer to "impossible to resolve through diplomacy and parliament and soft power" than counting what was done to them. A third-grade harm builds a quarrel and cannot be its last straw. **Only what the ruler has heard counts**, and riders carry only the graver harms: a judgment or a vote must be told to the ruler it hurts.

**No relief.** Forgiving lifts only that person's deeds; a peace lifts everything, but before a war there is none. So nothing in the soft time clears the account between two houses.

**Order.** A and C, then K with B, then E, F and G, then D, H, I, J. Waits on: the obeying rule (`08_to_obey.md`), grants as offers (1100), the Chronicle's work on the Church's influence, Altonia's envoys (SITES), PACTS.

### The Church's turn (`02_THE_CONFESSOR.md`, `ED-FA-0136`)

| rests on | the least to add |
|---|---|
| `goals.yaml: goal_stages`: an aim's stages, each passed by a claim in the holder's own ledger | the grammar asks only whether one claim exists; a stage here needs *how many* judgments by one's own Church were heard by the one judged and followed by the same wrong. LADDERS (v19) already plans counts a person keeps of what they have heard: use that and no second count |
| `utter` proclaims something of a person; `determine` needs a case | a judgment that names the deed (the claim it condemns) and its doer |
| `off_confessor`: `determine` realm-wide; the concurrence in unseating a king | nothing |
| `church_influence` (from 60, land may be taken: `ED-IN-0343`) | the Chronicle's. It opens step 4's last part and does not decide anyone's mind |
| the Cardinals' rows in `npc_registry.yaml`. Klapp has no belief written; Tormann is the only one whose faith in the Church is 3 and not 4 or 5 | rows |

Not a clock: nobody turns because a number is reached, but because of what each has seen ignored. Axis 6 already says the wish to rule is faint at first.

### The Duchess's right, and a second head of the faith (`ED-FA-0137`)

| rests on | the least to add |
|---|---|
| a proposition can be proclaimed, believed by those present, argued and retold (`utter`, `argue`, `tell`). In four worlds of a year the Duchess argued only for her house, was mostly refused a hearing, and never spoke of her right | her claim as a written proposition on the first day, which she and her believers can proclaim and argue; an aim that gives her reason to |
| presence: `charisma` 5 in her row | nothing. No bonus for being her |
| deeds colour what people think of whoever did them | a success or failure of hers bears on belief in *this* proposition, for those who hold it or weigh it |
| a creed can be founded in play, and a member's allegiance moves by `commit` (`is_faction_proposition`) | a founding that says it is a second headship of an existing faith: the same teaching but for one article, *who may speak with God* (`ED-FA-0138`, `0140`). Everyone of the old allegiance who hears of it is asked which they hold to. General: anyone with the believers could do it |
| the consecration of a ruler | does not exist in play: one rite, by a churchman with the right to it, or by the claimant, and who did it is remembered |

`ED-IN-0611` holds: Hafenmark stays strong in Solmund's faith. Her written belief in `npc_registry.yaml`, "Anyone may commune with Solmund without the Church's mediation", stands (`ED-FA-0140`) and nothing reads it; a second is added, *God chose me to rule*. They are two propositions and travel apart: a person can hold either, both or neither, and one who holds the first may bear a claim of their own about who should rule. Whether anything truly speaks to either of them is decided nowhere, and no text may tell the player. From the Chronicle session: nothing for a schism is waiting in the game (v19 part 10 lists the old rows for deletion), so this needs one new row among the troubles, in the faith deck. And two heads of one teaching do not show in the faith figures, which count crowds by creed (`creed_shares`). **To be added:** which head each crowd holds to, kept as people's allegiance is, and a reading of it.

**Wrong if:** the belief reaches everyone who meets her; it never falls after her failures; a second headship arises in most worlds, or in none of twenty; or nobody of rank in the Church ever goes over, or all do.

## 3. Who they are

| | today | would read |
|---|---|---|
| King | "...by never flinching", held as a grudge against the Duchess; virtue .45 | *keep the realm whole and the last word in it mine*; stability first, practical, virtue small (canon's doubt about the caste) |
| Duchess | set against the King and the Confessor; stability .50, justice .30; will not conspire or forge | against the King until she holds the throne; the Church as in B. Temper little changed: Henry VIII fits what is written. Lines kept: **law is both what she believes and what she fights with**, so she has people condemned and does not plot |
| Duke | against one cardinal (for "expel the Church"); for the Queen (for "break the caste") | *take the throne*, then the Church, then the caste; patient and hard to argue round (Richelieu), proud and for merit over birth (von Lohengramm) |

`goal_crown_realm_united` has no object, so nobody is committed to it, though its deeds weigh. Leave it. Queen Lenneth is unchanged.

## 4. Staying alive

- **Whom.** Whoever leads one of the realm's three houses when the world begins (`goal_deeds: houses`, less the Löwenritter), for eight seasons. Then whoever leads any house. No name is read. [ASSUMPTION: the Confessor and the other leaders get only the second part]
- **How.** In `mortal_terms`: the blow lands, wounds, and is exposed as now; it does not kill. Nothing tells the player.
- **After eight seasons**, killing one takes a cause already on record: a plot laid four seasons before, with a member of the victim's household in it; a guard sworn to the victim's seat in such a plot; or capture in a war and a sentence. Illness and age return.
- **What stays possible throughout:** wounding, capture, arrest, exposure, disgrace.
- **Unseating.** World 1 shows a king removed in his second season by one motion. `ED-FA-0130` reads power as held through the soft time, so until the conflict breaks, a motion against the head of a house needs a wrong left unmended for a season (`ED-FA-0119`, decided and to be built) **and** must already have failed once. [ASSUMPTION; Jordan to correct: this is my reading of two rulings together]

## 5. Informants

- **Keeping one** is `retain`, the offer of service, made by anyone who leads a house or holds a post that may fill others. It opens an oath to that seat, paid each term (`upkeep_of`), which lapses when nobody pays. Found on `main`: about 150 offers refused and two accepted in four world-years. Why was not traced; it has to work first.
- **What is added:** the service may be *to listen*: the person stays where they live and sends word of what they have seen or heard there. They tell by the ordinary rules, so they can be wrong, slow, or silent about one they love; what they will not say, the fieldwork design's "what people keep back" decides (pull request 1124), and a visitor learns it by the same rule.
- **Like any other investment.** The game has one way of paying for something that lapses, and this is it. No level and no meter: two informants hear more than one; one who has lived in a town for a year has more people who talk to them; an unpaid one is gone.
- **Risk.** Watching can be noticed (`watcher.seen`). Someone found out can be charged, or offered more to serve the other side, by the same act.
- **The Spymaster** holds a post that today may only issue papers. Her written needs (`cases/chain/NPC2.yaml`) ask for more; this gives her the first of them and no new kind of post. She keeps informants for the Crown if her post is given the right to retain. This narrows `ED-787`, as `ED-FA-0133` says: the Duke gets no better price, and his rows make him choose it.

## 6. Reading power

No total is made. Each close, for each house: towns, votes, posts, people sworn or won, coin and stores, soldiers, lasting rights held, the Church's favour, debts owed to it. **A ruler ends a season weaker when more of these fell than rose.** The reading is for testing and for the Chronicle; no one in the world reads it, and nothing is topped up.

**Can the rules deliver it?** On `main`, no: see section 1. Nothing makes a ruler look for what was lost: change E of `03_design.md` (a seat-holder feels what they stand to lose by sitting still) is the approved remedy, and with A, C and D it should make a good season usual. It cannot make it certain. Certainty would need a thumb on the scale, which is Jordan's choice 1.

**Does the source run dry?** Land, towns and votes are fixed and posts nearly so. Of 46 named people, 20 belong to the three houses; four are of the Guilds, four of the Restoration, four of the Löwenritter, seven of the Church. That is too few for three rulers to win one each season for two years. Rights, debts and knowledge have no such limit, so **without D, H and I the gains stop**, and the rulers must take from each other, which is war. That may be how the soft time ends of itself.

## 7. Wrong if

Three worlds or more, eight seasons, unless a row says otherwise.

1. **Every season.** In the soft time any of the three ends a season weaker more than once in eight; or the harms standing between any two houses are fewer at a season's close than at the one before.
2. **The climb.** War between houses opens before the fifth season, or in none of the worlds by the twelfth; or opens where fewer than two soft means were used.
3. **Alive.** Any of the three dies in the first eight seasons, in twenty worlds. Attempts must still happen: none at all is also wrong.
4. **Who is who.** A reader given a year told in sentences, names and ranks removed, cannot name each ruler *and point to the deed that shows the aim*. Sorting them into three is not enough: today's game passes that.
5. **Swapped aims**, the control. Give the Duke the Duchess's aims and lines and leave his temper: if the reader still calls him the Duke, only habit shows.
6. **The Duchess and the Church.** Two copies of one world: its court finds for her in one, against her in the other. She treats it the same next season; or she is never seen to do both in any world.
7. **An empty throne.** Unseat the King by hand. A season later the Duchess has done nothing about it.
8. **Conditions.** No answer among the three is ever a conditional yes, or all three give it alike; or conditions are never kept, or never broken.
9. **Cost by a player.** Take one thing from a ruler by hand: they make no move to recover it in two seasons. Take three at once: they do not end that season weaker.
10. **Informants.** An informant reports what they could not have seen or heard; none is ever found out; the Duke keeps no more than the others; or a house that stops paying goes on hearing.
11. **Everybody else.** No other named person's favour ever follows use, or a rule is found that reads who the three are.

## 8. Conflicts and places

| | taken here |
|---|---|
| **Where Parliament sits**, for the coordinator to settle | the running code holds its yearly sitting "at the realm", in no town (`_eff_motion`). `venues.yaml` gives Parliament's seat as Gransol; `proposals/2026-12-30-parliament.md` says Valorsplatz; `06_house_ambitions.md` row 9 says Gransol |
| von Lohengramm for Vaynard in the timeline | stands (`ED-FA-0135`), beside Richelieu, who leads; canon to gain Richelieu and Bismarck on approval. Henry VIII and Catherine stand as canon has them |
| The archived character papers (bare names, intent only: `npc_foils_v30_infill.md`, `npc_character_analyses_v30.md` and its infill, `npc_behavior_v30.md`, `baralta_v30.md`, `baralta_crown_claim_v30_infill.md`) | used at Jordan's word (`ED-FA-0134`), second to the models. They also name Manuel I Komnenos for the King, and Isabella I and Theodora for the Duchess: colour, not models. **Not carried:** the King's "not flinching"; the Duke's and the King's knowledge of the Thread (`ED-IN-0611`); the Duchess as only ever curbing the Church |
| The King is northern Einhir in the timeline; `ED-IN-0611` gives Valorsmark as central | the later word [ASSUMPTION; Jordan to correct: what is said of the house is true of its King] |
| `ED-FA-0112` ends a war when its aim is met | untouched; war is Strife's |

## 9. What the history supports

Approach, not biography. Extracts and passages only, gathered by three sessions; I did not open the pages again.

**Henry VIII.** *Holds:* made his will law through Parliament, mostly managed but not always: it "operated as a rubber stamp", yet the Lords refused one bill until More's name was removed ([Davie 2009](https://nzlsj.com/wp-content/uploads/2016/07/1-matthew-davie-2009-2-nzlsj-1.pdf), a student journal). Came to Parliament in person three times in early 1532 ([Chapuys](https://thomasmorestudies.org/wp-content/uploads/2020/08/Henry-VIII-Visits-Parliament-Three-Times-in-1532.pdf)). Named Defender of the Faith in 1521 ([Cockburn](https://www.bl.uk/stories/blogs/posts/defender-of-the-faith)), and after the break his statutes still disclaimed any change in the articles of faith ([Ames](https://amesfoundation.law.harvard.edu/ELH/mats/Mats8A.pdf)). Pressed the clergy by steps; Bernard thinks money was the chief aim ([extract](https://www.cambridge.org/core/journals/journal-of-ecclesiastical-history/article/pardon-of-the-clergy-reconsidered/C9B01316B547DD92AE7D2C9595958F18)). Temporised with the rebels of 1536 and then punished ([his letters](https://www.british-history.ac.uk/letters-papers-hen8/vol12/no1/pp226-239)). In the dearth of 1527 commissioners searched for hoarded corn ([no. 3572](https://www.british-history.ac.uk/letters-papers-hen8/vol4/pp1596-1610)). *Qualified:* church land was mostly sold, much of it to pay for war, and that it bought loyalty is unverified ([Peyton 2020](https://www.lse.ac.uk/Economic-History/Assets/Documents/WorkingPapers/Economic-History/2020/WP316.pdf), a dissertation), so "pays her friends with what it loses" is the Duchess's. That he blamed Wolsey for the tax of 1525 rests on Hall, whom Brewer distrusts ([introduction](https://www.british-history.ac.uk/letters-papers-hen8/vol4/lxvii-cix)). *Hurt by* taxpayers and peers, and by the want of an heir ([McEntegart](https://www.encyclopedia.com/people/history/british-and-irish-history-biographies/henry-viii)). Unlike her, he held the throne already.

**Richelieu.** *Holds:* fought the Habsburgs through "a complex constellation of proxies" before open war in 1635; had fortresses away from the frontier destroyed; at Alès took the Huguenots' political privileges and largely left their worship, often pardoning leaders who submitted ([Rehman 2019](http://tnsr.org/2019/06/raison-detat-richelieus-grand-strategy-during-the-thirty-years-war/)). The *Testament politique* ranks punishment above reward and would have one negotiate everywhere without cease ([1764 edition](https://archive.org/download/maximesdtatout02richuoft/maximesdtatout02richuoft.pdf); its authorship is argued over). *Qualified:* he also worked to ally with the great nobles and not only to break them ([Gregory 2012](https://ora.ox.ac.uk/objects/uuid:e730d78f-e11c-4f8d-b14f-f073924f3780/files/m025bfaf3bb29bc92e0f16eb0262e5ca5)). He served a king and never sought a throne: that part is Vaynard's own. *Hurt by* dependence on the King's favour, and by tax revolts (Rehman).

**Bismarck.** *Holds:* used Austria in 1864 and fought it in 1866, then treated it leniently so that little hostility should remain ([Headlam 1899](https://www.gutenberg.org/files/12400/12400-h/12400-h.htm)); fought the Catholic Church, failed, and settled, keeping some of his laws ([bpb 2015](https://www.bpb.de/kurz-knapp/hintergrund-aktuell/209483/vor-135-jahren-das-ende-des-kulturkampfes/)); called himself an "honest broker" in 1878 ([speech](https://www.gutenberg.org/cache/epub/13056/pg13056-images.html)). *Qualified:* his 1879 alliance with Austria lasted; and he was no lover of peace as such, since he sharpened the Ems telegram to bring on war in 1870 ([documents](https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/original-and-edited-versions-of-the-ems-dispatch-july-13-1870)). "No open war" is therefore Almqvist's, from Jordan's words. *Hurt by* dependence on one monarch, who let him go in 1890, and by the enemies he made of Catholics and socialists.

**Innocent III and IV** (for the Confessor). *Holds:* III claimed to judge not the fief but the sin (*Novit ille*, 1204, quoted in [Bombi 2025](https://kar.kent.ac.uk/105952/)); put England under interdict in 1208 and took King John's surrender in 1213 ([Schaff](https://ccel.org/ccel/schaff/hcc5/hcc5.ii.vii.v.html)); ordered preaching and yearly confession ([Lateran IV](https://sourcebooks.web.fordham.edu/basis/lateran4.asp)). IV deposed Frederick II in 1245 and freed his subjects from their oaths ([bull](https://www.papalencyclicals.net/councils/ecum13.htm)); had secular rulers force confessions from heretics ([1252, translation](http://www.documentacatholicaomnia.eu/01p/1252-05-15,_SS_Innocentius_IV,_Bulla_%27Ad_Extirpanda%27,_EN.pdf)); "even the clergy were by no means altogether on Innocent's side" ([Britannica 1911](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Innocent/Innocent_IV)). *Qualified:* III was never only a corrector, and held that royal dignity derived from the pope's. They are two men a generation apart, and **no source shows either moving from judging to ruling**: that is invention. Nothing was verified of IV's private faith, or of Cardinals opposing him.

**Von Lohengramm** is fiction (*Legend of the Galactic Heroes*). What is taken from him is what the repository's own papers say: he destroys the old aristocratic order to put "competent autocracy" in its place, his reforms and his ambition being one thing. I checked no other source.

**Not found or not verified:** how Richelieu or Bismarck met a famine; Bismarck's saying about waiting for the steps of God, for which no first source was seen.

## Review record

REVIEW
