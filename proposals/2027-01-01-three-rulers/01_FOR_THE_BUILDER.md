# Three rulers: for whoever builds it

## Status: APPROVED by Jordan, 2027-01-01 (`ED-FA-0144`), with `00_FOR_JORDAN.md`. Reference; resolves nothing at runtime. Parts A and K are built; the rest is not yet. Every number is an assumption, for Jordan to correct.

Rulings answered: `ED-FA-0127` to `0140`; `0141` and `0142` (filling posts) are decided and built elsewhere. **The three models lead** (Bismarck, Henry VIII, Richelieu with von Lohengramm). Jordan's Parliament scene is illustrative and sets no rule of behaviour; the archived papers come second (section 8). Nothing here names a person in code. What differs between the three is their rows.

## 1. What was run

`main`, before `ED-FA-0129` was recorded (no game code has changed since). `storybar.drive`, arm `off`, `PYTHONHASHSEED=0`.

**One year, deed by deed** (worlds 0 to 3). `church_influence` at each close: 33, 38, 43, 48 in all four, the season cap every time. Wars, demands, towns seized, battles won: 0. Duchess: `compliance.given` 0, `withheld` 63; terms accepted 0, declined 71. Pleas put to the King 60, granted 10; to the Confessor 42, granted 21. Acts of the three toward an Altonian of the cast, or the reverse: 0. Between the three, nearly all dealing was the King's (225 offers to the dukes; the two dukes made 10 between them). World 1: the Duke's `motion`, carried; the Confessor strips the King; the Queen's `succeed`; the Duke's own refused.

**Season by season** (the same worlds, `main` at `52116c01`, same game code; 6, 6, 7 and 6 seasons, not yet eight). 75 ruler-seasons. Weaker means more kinds of holding fell than rose.

| read | ended weaker |
|---|---|
| towns, votes, posts, people of the house, people sworn, soldiers | **18 of 75** (King 7, Duchess 6, Duke 5): posts fell in 12, votes 11, sworn 5, people 3, soldiers 3 |
| the same and mean standing (moves under 0.05 ignored) | 26 of 75 |
| the holdings and coin, which rises for everyone whatever they do | 9 of 75 |

In the year read by deeds, the three dismissed their own officers 17 times, 11 of them from dislike alone or in part. No other house's post was emptied by any of them.

**Strain**, as regard, first day to last reading: Duchess to King -3.0 to -9.6, -2.1, -6.7 and -13.6, so it eased in world 1. King to Duke jumped from about -2 to above 12 in the third season of worlds 1 and 2, the season after the Duke's motion in world 1 and as he moved in world 2. **A fault, traced since:** the King changes faith. A creed wounded three times gives all its strength to another he has any trace of (`person_q._fold_or_destroy`, at `Fixtures held_reading: any`), even one he stands against, so he goes from the Church to the old faith at full strength, and `heritage_regard` of the southern-born Duke turns from -2.5 to +12.5. By hand, 31 of 46 named people would do the same. To be mended before anything here is built.

Deaths among the three: 0. Others: Kolbrun Thale, Annalie Reichard, and in world 3 the Confessor, in his sixth season. Demands: 1 in 25 world-seasons, and no war: since `ED-FA-0125` (pull request 1082, 30 December) a war needs a demand first. In world 2 the Church's influence passed 60 (63) and nothing came of it.

**Between the three:** 225 offers from the King to the dukes, 10 from the dukes. The King tried 18 times to revoke a duke's seat, always `revoke.unauthorized`. The Duke brought a motion against him in worlds 1 and 2, challenged him in both, and asked him into plots.

**The trial.** Worlds 1 and 2, two seasons, on a copy of the repository with the three's pursuits, wants and lines rewritten (the Duchess still on Catherine, before `ED-FA-0131`). Control: the same seasons untouched. The Duke's lies fell from 41 and 15 to 4 and 2; the King's rose, and he put both dukes under warrant; the two dukes' mix of acts grew more alike (0.22 to 0.77, where 1 is identical). Rows alone do not do it.

**The blind reading.** One reader, once, was given twelve sheets of *counts* of a year's acts, refused acts left out, names removed. So part of what it could not see is the sheet's fault. All twelve were sorted into the right three people. The King was named with fair confidence, by rank; Duke and Duchess were named rightly but at "low" and "very low" confidence. No sheet showed Altonia, the caste, or the Church used for an end.

## 2. The parts

| | rests on, today | the least to add | cost, and what it touches |
|---|---|---|---|
| **A. Steps toward an aim** | `goals.yaml`: both dukes' "takes the Crown" have as object the house's *own* seat, and `goal_deeds: rule` lists only oaths, releases and harms to whoever sits there. `person_q._cause` already turns what someone's deeds did for one's house into regard | on `rule`: a claim made, a vote, a judgment, a blessing, a right granted to the claimant. Unseating the King is no step by itself (`07_axes.md`: hurting one house is no help to another). Check first that each kind records for whom it was done | rows, perhaps one field. Oaths to, and releases of, whoever sits there already count |
| **B. Favour that follows use** | in the way: her fixed sides (`goal_hafenmark_church_influence_suppressed`, `stance: -1`; a feud with Cardinal Olafsson), **the must-answer stage `curb_the_confessor`** (`goal_stages`), and Hafenmark's strong side against Church power. And `person_q._cause` counts each kind of deed once for each one it touched, without fading, so a second favour adds nothing | delete the stage and the `stance`; reword the ambition, *the Church serves Hafenmark's claim and does not judge it*. Weigh the use **in the choice** (`ambition_pull`: what would this act do for my aim now, given what they last did about it), and not in regard, which cannot turn in a season. Change H, approved, lays a deed by right of a post at its house | the hardest of these to get right; one goal row and one term |
| **C. Being gained on** | `harm_grades`, which Strife's `harms_between` reads (branch `claude/v19-war`). `tenure.revoked` and `arrest.made` are there at 2 | at a third: a judgment found against you, a motion carried against you, a sworn lord won away. **Never one's own refused demand** (ruled) | `deed_touches` names who did it and to whom, and has no place for **who brought it**. Parliament's count is the act of whoever presides, and a verdict is the judge's: in world 1 the Duke's motion would have been laid to Annalie Reichard and the Confessor. So one more role is needed. `harm_grades` also feeds how everybody feels: play it with and without |
| **D. Yes, on a condition** | `instruments.yaml` forms already have `due` clauses, something a named person must be seen to do. An offer can be answered only yes, no, or by another offer | one more answer among the others, *yes, on a condition*, which the King's model leans to most: a motion, a plea or an offer is granted with one `due` clause attached. A missed condition is a broken promise, as now | the largest part |
| **E. Seeing people beforehand** | `argue`, `tell` and `covenant` with a voter; `motion_side` decides each vote by wrongs, oaths and regard | one occasion: an open motion prompts its mover and whoever it touches to see those who will vote | one `occasion_answers` row and its stamp |
| **F. First-day papers** | open cases, petitions, oaths, refused bonds, papers | rows, once Jordan has corrected the three pairs | content |
| **G. Staying alive** | the place where a dealt blow or illness is settled | see section 4 | small |
| **H. Parliament's grants** | `motion` counts three kinds: unseat, empty a post of the realm, leave to levy or cede. Forms of lasting right exist (charter, farm, staple, immunity) | a fourth kind: the realm as grantor of one of those forms, ended only by another count. Condition by D | **some of the forms do nothing yet**: pull request 1100 holds back charter and staple until trade exists, and its immunity does not stop a levy. Start with a right that already bites |
| **I. Informants** | see section 5 | | small |
| **J. A refusal with a whom or a what** | `lines` name acts only (`choose.strike_scruples` compares the verb) | a line may be an act *with* a house, or *binding one* to something | one comparison and the loader's check |
| **L. Loans and marriage** | no act makes a marriage, and the debt form is not landed (`instruments.yaml`) | nothing here: marriage is PACTS'. The ladder runs without them until then | none |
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
| `church_influence` (`ED-IN-0343`: a clock "such that a theocratic attempted seizure occurs"; `ED-WR-0104`: the Church ratchets "until it attempts to seize lands and become a theocracy") | the clock is the Chronicle's. **Past its line it brings on the attempt to take land, and makes it likelier as it rises**, as ruled. Who joins the attempt is each churchman's choice |
| the Cardinals' rows in `npc_registry.yaml`. Klapp has no belief written; Tormann is the only one whose faith in the Church is 3 and not 4 or 5 | rows |

So two things meet: the clock brings the attempt, and what each has seen ignored decides who is for it. Jarnstal's row sets him against the Confessor in every world (`npcs.yaml: concerns`), so without a change he will always be the one who refuses. Axis 6 already says the wish to rule is faint at first.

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

**On the first day** (`ED-FA-0144`) each of the three respects the other two and likes neither. *Dislike:* one mild written stand in each of the six directions, replacing today's: none between King and Duke, -3 from King to Duchess and back, -4 from Duke to Duchess. *Respect* does not exist in the game. It is being designed for everybody with fear (`ED-FA-0145` to `0147`, branch `claude/liking-fear-respect`), and the first day rests on that; nothing is built for it here.

`goal_crown_realm_united` has no object, so nobody is committed to it, though its deeds weigh. Leave it. Queen Lenneth is unchanged.

## 4. Staying alive

- **Whom.** Whoever leads one of the realm's three houses when the world begins (`goal_deeds: houses`, less the Löwenritter), for eight seasons. Then whoever leads any house. No name is read. [ASSUMPTION: the Confessor and the other leaders get only the second part]
- **How.** At the end of the fight or illness that is dealt, and only there: the blow lands, wounds and is exposed as now, and all but never kills (*largely* immune). **Not in `mortal_terms`**, which also feeds what an attacker, and the player, believe the odds to be (`seam/wrappers/combat.py`): they would read that the ruler cannot die.
- **After eight seasons**, killing one takes a cause already on record: a plot laid four seasons before, with a member of the victim's household in it; a guard sworn to the victim's seat in such a plot; or capture in a war and a sentence. Illness and age return.
- **What stays possible throughout:** wounding, capture, arrest, exposure, disgrace.
- **Unseating**, which concerns the King only, since Parliament cannot empty a duke's seat. World 1 shows a king removed in his second season by one motion. `ED-FA-0130` reads power as held through the soft time, so until the conflict breaks, a motion against the King needs a wrong left unmended for a season (`ED-FA-0119`, decided and to be built) **and** must already have failed once. [ASSUMPTION; Jordan to correct: this is my reading of two rulings together]

## 5. Informants

- **Keeping one** is `retain`, the offer of service, made by anyone who leads a house or holds a post that may fill others. It opens an oath to that seat, paid each term (`upkeep_of`), which lapses when nobody pays. Found on `main`: about 150 offers refused and two accepted in four world-years. Why was not traced; it has to work first.
- **What is added:** the service may be *to listen*: the person stays where they live and sends word of what they have seen or heard there. **What they say when asked is the fieldwork design's rule, and not a second one** (`02_for_the_builder.md`, section 6, pull request 1124; `ED-FI-0060`): tell it and how they know, tell part, lie, refuse, or say they do not know. Pay is one weight in that and no guarantee, and the one who pays is not told that something was kept back.
- **Like any other investment.** The game has one way of paying for something that lapses, and this is it. No level and no meter: two informants hear more than one; one who has lived in a town for a year has more people who talk to them; an unpaid one is gone.
- **Risk.** Watching can be noticed (`watcher.seen`). Someone found out can be charged, or offered more to serve the other side, by the same act.
- **The Spymaster** holds a post that today may only issue papers. Her written needs (`cases/chain/NPC2.yaml`) ask for more; this gives her the first of them and no new kind of post. She keeps informants for the Crown if her post is given the right to retain. This narrows `ED-787`, as `ED-FA-0133` says: the Duke gets no better price, and his rows make him choose it.

## 6. Reading power

No total is made. Each close, for each house: towns, votes, posts, people sworn or won, coin and stores, soldiers, lasting rights held, the Church's favour, debts owed to it. **A ruler ends a season weaker when more of these fell than rose.** The reading is for testing and for the Chronicle; no one in the world reads it, and nothing is topped up.

**Can the rules deliver it?** On `main`, no: 18 of 75. The first cause is that they dismiss their own officers and the posts stand empty, which `ED-FA-0141` answers. Beyond that, nothing makes a ruler look for what was lost: change E of `03_design.md` (a seat-holder feels what they stand to lose by sitting still) is the approved remedy, and with A, C and D it should make a good season usual. It cannot make it certain. Certainty would need a thumb on the scale. Jordan chose *usually* (`ED-FA-0144`): at most one ruler-season in eight ending with less, and nothing leaning their way.

**Does the source run dry?** Land, towns and votes are fixed and posts nearly so. Of 46 named people, 20 belong to the three houses; four are of the Guilds, four of the Restoration, four of the Löwenritter, seven of the Church. That is too few for three rulers to win one each season for two years. Rights, debts and knowledge have no such limit, so **without D, H and I the gains stop**, and the rulers must take from each other, which is war. That may be how the soft time ends of itself.

## 7. Wrong if

Three worlds or more, eight seasons, unless a row says otherwise.

1. **Every season.** In the soft time any of the three ends a season weaker more than once in eight, by what they hold; or, over a year, two of the three have done one another no wrong. (Not the harms standing: forgetting lowers those.)
2. **The climb.** War between houses opens before the fifth season, or in none of the worlds by the twelfth; or opens where fewer than two soft means were used.
3. **Alive.** Any of the three dies in the first eight seasons, in twenty worlds. Attempts must still happen, and an attacker must believe they could succeed.
4. **Who is who.** First tell today's game the same way, in sentences, as the control. A reader given a year told in sentences, names and ranks removed, cannot name each ruler *and point to the deed that shows the aim*. Sorting them into three is not enough: today's game passes that.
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
| Where Parliament sits | **Gransol** (`ED-IN-0632`): `venues.yaml` and row 9 of `06_house_ambitions.md` have it there. The running code counts "at the realm", in no town (`_eff_motion`), which is to follow |
| von Lohengramm for Vaynard in the timeline | stands (`ED-FA-0135`), beside Richelieu, who leads; canon to gain Richelieu and Bismarck on approval. Henry VIII and Catherine stand as canon has them |
| The archived character papers (bare names, intent only: `npc_foils_v30_infill.md`, `npc_character_analyses_v30.md` and its infill, `npc_behavior_v30.md`, `baralta_v30.md`, `baralta_crown_claim_v30_infill.md`) | used at Jordan's word (`ED-FA-0134`), second to the models. They also name Manuel I Komnenos for the King, and Isabella I and Theodora for the Duchess: colour, not models. **Not carried:** the King's "not flinching"; the Duke's and the King's knowledge of the Thread (`ED-IN-0611`); the Duchess as only ever curbing the Church |
| The King is northern Einhir in the timeline; `ED-IN-0611` gives Valorsmark as central | the later word [ASSUMPTION; Jordan to correct: what is said of the house is true of its King] |
| `ED-FA-0112` ends a war when its aim is met | untouched; war is Strife's |

**What the archived papers add**, second to the models: the King has managed six pressures for 27 years and doubts the caste without deciding; the Duchess takes her successes as God's favour, would put down the Restoration harder than the Church would, and does not see the caste as a wrong; to the Duke, ambition and reform are one thing. *How they misread one another:* the King takes the Duke for a grievance to be managed, and is unsure how far the Duchess's ambition goes; the Duchess takes the King's doubt for weakness; the Duke thinks the King competent at the wrong thing, yet depends on the calm he keeps. Duchess and Duke might still need each other if the throne weakens.

**Used nowhere yet:** Maret Uln, the Duke's operative, torn toward the Restoration, is the natural first informant to fail him.

**The Church's tests.** Wrong if it wants to rule in the first year, or in the same season in every world; if its judgments are always just or always a pretext; if the same churchman is first, or refuses, in every world; if the attempt never comes while its influence stands high; or if a player cannot name the unmended wrongs behind it.

## 9. What the history supports

Approach, not biography. Extracts and passages only, gathered by three sessions; I did not open the pages again.

**Henry VIII.** *Holds:* made his will law through Parliament, mostly managed but not always: it "operated as a rubber stamp", yet the Lords refused one bill until More's name was removed ([Davie 2009](https://nzlsj.com/wp-content/uploads/2016/07/1-matthew-davie-2009-2-nzlsj-1.pdf), a student journal). Came to Parliament in person three times in early 1532 ([Chapuys](https://thomasmorestudies.org/wp-content/uploads/2020/08/Henry-VIII-Visits-Parliament-Three-Times-in-1532.pdf)). Named Defender of the Faith in 1521 ([Cockburn](https://www.bl.uk/stories/blogs/posts/defender-of-the-faith)), and after the break his statutes still disclaimed any change in the articles of faith ([Ames](https://amesfoundation.law.harvard.edu/ELH/mats/Mats8A.pdf)). Pressed the clergy by steps; Bernard thinks money was the chief aim ([extract](https://www.cambridge.org/core/journals/journal-of-ecclesiastical-history/article/pardon-of-the-clergy-reconsidered/C9B01316B547DD92AE7D2C9595958F18)). Temporised with the rebels of 1536 and then punished ([his letters](https://www.british-history.ac.uk/letters-papers-hen8/vol12/no1/pp226-239)). In the dearth of 1527 commissioners searched for hoarded corn ([no. 3572](https://www.british-history.ac.uk/letters-papers-hen8/vol4/pp1596-1610)). *Qualified:* church land was mostly sold, much of it to pay for war, and that it bought loyalty is unverified ([Peyton 2020](https://www.lse.ac.uk/Economic-History/Assets/Documents/WorkingPapers/Economic-History/2020/WP316.pdf), a dissertation), so "pays her friends with what it loses" is the Duchess's. That he blamed Wolsey for the tax of 1525 rests on Hall, whom Brewer distrusts ([introduction](https://www.british-history.ac.uk/letters-papers-hen8/vol4/lxvii-cix)). *Hurt by* taxpayers and peers, and by the want of an heir ([McEntegart](https://www.encyclopedia.com/people/history/british-and-irish-history-biographies/henry-viii)). Unlike her, he held the throne already.

**Richelieu.** *Holds:* fought the Habsburgs through "a complex constellation of proxies" before open war in 1635; had fortresses away from the frontier destroyed; at Alès took the Huguenots' political privileges and largely left their worship, often pardoning leaders who submitted ([Rehman 2019](http://tnsr.org/2019/06/raison-detat-richelieus-grand-strategy-during-the-thirty-years-war/)). The *Testament politique* ranks punishment above reward and would have one negotiate everywhere without cease ([1764 edition](https://archive.org/download/maximesdtatout02richuoft/maximesdtatout02richuoft.pdf); its authorship is argued over). *Qualified:* he also worked to ally with the great nobles and not only to break them ([Gregory 2012](https://ora.ox.ac.uk/objects/uuid:e730d78f-e11c-4f8d-b14f-f073924f3780/files/m025bfaf3bb29bc92e0f16eb0262e5ca5)). He served a king and never sought a throne: that part is Vaynard's own. *Hurt by* dependence on the King's favour, and by tax revolts (Rehman).

**Bismarck.** *Holds:* used Austria in 1864 and fought it in 1866, then treated it leniently so that little hostility should remain ([Headlam 1899](https://www.gutenberg.org/files/12400/12400-h/12400-h.htm)); fought the Catholic Church, failed, and settled, keeping some of his laws ([bpb 2015](https://www.bpb.de/kurz-knapp/hintergrund-aktuell/209483/vor-135-jahren-das-ende-des-kulturkampfes/)); called himself an "honest broker" in 1878 ([speech](https://www.gutenberg.org/cache/epub/13056/pg13056-images.html)). *Qualified:* his 1879 alliance with Austria lasted; and he was no lover of peace as such, since he sharpened the Ems telegram to bring on war in 1870 ([documents](https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/original-and-edited-versions-of-the-ems-dispatch-july-13-1870)). "No open war" is therefore Almqvist's, from Jordan's words. *Hurt by* dependence on one monarch, who let him go in 1890, and by the enemies he made of Catholics and socialists.

**Innocent III and IV** (for the Confessor). *Holds:* III claimed to judge not the fief but the sin (*Novit ille*, 1204, quoted in [Bombi 2025](https://kar.kent.ac.uk/105952/)); put England under interdict in 1208 and took King John's surrender in 1213 ([Schaff](https://ccel.org/ccel/schaff/hcc5/hcc5.ii.vii.v.html)); ordered preaching and yearly confession ([Lateran IV](https://sourcebooks.web.fordham.edu/basis/lateran4.asp)). IV deposed Frederick II in 1245 and freed his subjects from their oaths ([bull](https://www.papalencyclicals.net/councils/ecum13.htm)); had secular rulers force confessions from heretics ([1252, translation](http://www.documentacatholicaomnia.eu/01p/1252-05-15,_SS_Innocentius_IV,_Bulla_%27Ad_Extirpanda%27,_EN.pdf)); "even the clergy were by no means altogether on Innocent's side" ([Britannica 1911](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Innocent/Innocent_IV)). *Qualified:* III was never only a corrector, and held that royal dignity derived from the pope's. They are two men a generation apart, and **no source shows either moving from judging to ruling**: that is invention. Nothing was verified of IV's private faith, or of Cardinals opposing him.

**Von Lohengramm** is fiction (*Legend of the Galactic Heroes*). What is taken from him is what the repository's own papers say: he destroys the old aristocratic order to put "competent autocracy" in its place, his reforms and his ambition being one thing. I checked no other source.

**Not found or not verified:** how Richelieu or Bismarck met a famine; Bismarck's saying about waiting for the steps of God, for which no first source was seen.

## Review record

One critic (Opus, extra effort), once, on all three pages, after which they were mended once and not read again. **It held:** the direction; that the crown goals point at the house's own seat; that no part names a person in code; the absences (war, deaths, Altonia). **Mended:** the Church's clock, which I had softened against two rulings; a choice that Jordan had already ruled on, and another that misquoted "hold on to or increase"; the Duke's backing of the Restoration and the King's "precarious peace", both left out; "nothing climbed", which the runs contradict; the strain and weakness figures; parts B, C and G, which would not have worked as written; stock figures and neat reversals in all three pages; the length of the first, cut by half. **Found by me while mending:** the King's sudden warmth toward the Duke, in two worlds, untraced. **Not checked by it:** the history links, the pull requests, the counts of offers, orders and pleas.
