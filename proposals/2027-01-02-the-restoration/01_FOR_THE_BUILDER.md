# The Restoration: for whoever builds it

## Status: APPROVED IN PART with `00_FOR_JORDAN.md`, by the coordinating session. Reference; resolves nothing at runtime. Piece 1 is being built, in two pull requests (`ED-IN-0659`, then the seat); the rest is not. Code read at `9b646a4ce`; line numbers are that commit's.

Rulings answered: `ED-IN-0651` (the request), `ED-IN-0607`, `0608`, `0611`, `0612`; beside them `ED-FA-0173` (burial, the no that says why, payment for the rites), `ED-FA-0163` (Hann and Uln married in secret from the Duke). [GAP: `ED-IN-0640` to `0651` are on no branch I could read on 2 January 2027; I had them in the coordinator's summary only.]

## 1. What is there today

| | where |
|---|---|
| **It is an ordinary house with one seat.** `off_restoration_leader`, held by Vossen; her row's only post | `offices.yaml:933` |
| **Its leaders are announced.** `openly_led_by` names Vossen and Hann. On the first day 13 of the 78 named people hold that Vossen belongs and 24 that Hann does, the King, all the heads of houses and both inquisitors among them; 49 know who sits in the leader's seat | `rosters.yaml: factions.openly_led_by`; `boot/realm.py:1113`, `881`; counted on `build_realm(0)` |
| **Every member knows every other**, in any town | `boot/realm.py:808`, source (1) |
| **Nobody can be asked in.** The one who joins must go to the holder of the head seat. With that seat empty, nobody can be admitted at all | `options.py:2746`; `state/gate.py:1553` |
| **Joining ends any other pledge, and the realm hears of it** | `effects_information.py:2505`; `factions.compatible_with: {}` |
| **Why the King filled the seat.** An elected head seat is closed to outsiders only while another officer of the house sits. This house has no other office, so the guard is empty and the King, whose ground is the realm, may name anybody | `state/gate.py:1118` |
| **Why a member was made Cardinal.** A stranger of no known house costs the one naming 2 steps, and enmity is asked of the namer's house, never of the house whose post it is. Pull request 1272 (open) ends a king's naming a cardinal | `choose.py:511-557` |
| **Why the Church charges only Hann.** He is the one they know; his home is the cathedral at Himmelenger and his `institution:` is the Church | `npcs.yaml`, NPC-041 |
| **Belonging is not protected when somebody is questioned**, unless it was told in confidence. Then it costs at least a friend, or how dear the person is | `person_q.py:4730`, `4757` |
| **Townspeople can ask only over hunger.** They can already refuse their lord over any petition about a place left unanswered; no other kind is ever filed | `world_q.py:13072`, `_left_unanswered`, `grievance_unmet`, `_fed_since` |
| **A town can back the movement**, as an opinion. Three crowds do by their rows | `cohorts.yaml:131, 134, 155`; `world_q.py:2482` |
| **Not there:** a secret membership, a sign by which a meeting or a belonging is discovered, an order forbidding a body | |

### Played

Worlds 0 to 3, one year (four seasons) each, `storybar.drive`, arm `off`, `PYTHONHASHSEED=0`, the tree at `9b646a4ce`. What the coordinator had seen (a member made Cardinal of Justice, Vossen condemned by that member and killed, the King filling her place) did not happen in these four; the code above shows that it can.

| world | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| members at the start, and who joined | 5; nobody | 5; nobody | 5; nobody | 5; Ingrid Stenskald, in season 4 |
| named people who hold that Vossen, Hann, and any of the other three belong | 17, 23, 0 | 17, 23, 0 | 17, 23, 0 | 17, 23, 0 |
| acts of its people; of them, about or toward one another | 1215; 118 | 1340; 188 | 1146; 151 | 1525; 121 |
| what was done to them | Hann barred; Askeland held twice, by Varfell's jarls | Hann barred | nothing | Hann barred, then held |

*World 0.* **1:** Hann lays a plot against the King, taking in the inquisitor Haelgrund. Vedel and Askeland plot against Cardinal Olafsson. Vossen travels to Gransol. **2:** Hann fights a duel with Cardinal Klapp, and is charged by him. Askeland is tried by Varfell's own jarls. Vossen plots against the Lord Steward. **3:** Jarnstal bars Hann. Torberg arrests Askeland and sentences him. Aslaksdottir plots against the Skald-Chief, again with Haelgrund. **4:** Hann fights Rosing for the second time, and Jarnstal; Klapp dismisses a case against him; the people of Himmelenger petition about him. Stillhelm's people back the movement at the end of 3 and of 4.

*World 3.* **1:** Hann plots against Haelgrund. Askeland plots against the King. **2:** Jarnstal bars Hann. **3:** Olafsson arrests Hann. The Duke gives Aslaksdottir three posts at once: Skald-Chief, jarl of the southern farms and lord of Sundfjord. **4:** Stenskald, whose post the first had been, joins the movement. Vossen plots against the Duke, with Torberg and Stenskald. Aslaksdottir, as jarl, opens a case against Maret Uln. Towns petition Aslaksdottir, as they would any lord.

I saw no gathering of its people in any of the four, and nothing done that only the Restoration would do. Nobody came to hold that Vedel, Askeland or Aslaksdottir belong, so the part already unannounced stays so; whether anybody would find it out by looking was not tested.

## 2. What is changed, smallest first

**Taken away: the office.** A house with no head seat is already provided for: *"in a faction with neither, anybody they know to be of it"* may admit (`_admitters`), and the Guilds run so. With the row and its `head_seat` entry gone:

- no king can fill it, for there is nothing to fill;
- any member can bring somebody in;
- the leader's death no longer closes the door;
- the realm gets no news of who sits there.

What goes with it: Hann's oath to the seat (his regard for Vossen carries it); the seat in `goal_church_suppress_restoration` and its stages (section 3); two goals of the card *tension_einhir_incident* that belong to the seat (`tensions.yaml:114, 124`), which go to the movement; tests that use the seat.

**What a missing seat and a second pledge break, found by the critic and checked in the code.** All belong in piece 1:

| | mend |
|---|---|
| Somebody sworn to two bodies reads as sworn to none (`sworn_faction`, `world_q.py:6052`), so **a lord who joined in secret would leave their town held by no house** | `faction_holding`: of a cause and a house, the house. Test: a town's lord joins, and the town, its war and its petitions read as before |
| A house with no head seat is judged by its creed's written subject, here Vossen (`world_q.py:7673`; `realm.py:2115`), by everybody, whoever they have heard of | for a house with no seat, only members the one judging knows of; the creed's subject becomes the movement and no person |
| A wrong by one member turns its witness toward every other member, read from the world and not from what the witness knows (`world_q.py:7705`) | the same |
| A known post hides a known joining (`person_q.py:5529`), so **a clerk, guard or priest known to belong could not be asked** | `_admitters` also takes whoever `house_joined` names |
| Word that somebody joined is about that person, and the movement is in another field, so an ordinary hearer never forms the wish to join (`world_q.py:10277`) | a told joining counts as having heard of the house | **The leader becomes a reading**: each member counts for the one member they know and think best of, and whoever most count for leads. Nothing stored. Nobody in play can read the whole of it, since nobody knows all the members; what each person has is **the one they follow**, and that weighs: when a member decides whether to put their name to a petition, to refuse a lord, to do harm, or to take up a ruler's offer, what the one they follow is known to want counts as an oath-bound person counts their lord's wish. That is one reader, over the loyalty weight that exists. Each member also needs a side on the throne, end it or reform it (`ED-IN-0611`): a `sides:` entry on the four-issues branch's own column, one per member. Without the two, losing Vossen changes nothing and the movement has no cause to divide.

**Rows changed**

| | |
|---|---|
| `openly_led_by` | Hann alone |
| `compatible_with` | the Restoration with every house and with the Church, so that joining it ends no other pledge and makes no news. `joinable` compares a creed with one's own house's; for a compatible one it compares with indifference |
| acquaintance at the start | for this house, only members of one town, and the pairs written down: Hann and Vossen, Vossen and Vedel, Vedel and Aslaksdottir [ASSUMPTION; Jordan to correct]. Vedel and Askeland share a workshop |
| a joining | the word given is known *in confidence* to the one who took it, and the other way |
| three churchmen and the Queen | `npcs.yaml` sets Haelgrund, Olafsson and the Confessor personally against Vossen (lines 89, 120, 170), and the Queen for her (214). The three turn to Hann. The Queen keeps hers: she is the one great person who knows [ASSUMPTION; Jordan to correct] |
| Hann | `institution:` the Restoration. His home stays at Himmelenger, by the four-towns draft, but not in the cathedral |
| `goal_restoration_practitioners_protected` | the reason is that Edeyja is an old southerner the Church wants, not that she practises anything real |

**Two occasions added** (rows of `occasion_answers`, each read by one short function beside `world_q.py:13262`)

1. **Somebody I trust has a wrong nobody has answered.** To a member who knows of it. Answers: tell them in confidence that one belongs; or argue, tend, petition for them; or nothing. The hearer then knows a member, and may ask to join by the act that exists, once the last two mends above are in. So no act of recruiting is added. **Joining against one's oath is a grave act** and comes to mind only with a stake to match: a wrong, a faith, or kin, never a friend's asking alone. It is one case of the motives session's rule and not a second rule. Somebody already sworn who belongs as well is then torn between two oaths (`two_oaths`, `world_q.py:13262`, exists), and the account of their choices says so. **The wrong must weigh in the joining itself.** Today joining turns on opinion of the house alone (`joinable`), which a lost farm does not move; it comes with `ED-IN-0652`. The one trusted may live in another town, so a circle starts where a member's kin are. What stops a member is the danger, when `fears_exposure` and `fear(p, x)` land from the lies and liking sessions. Until then only regard holds them back, and it will recruit too freely: **piece 2 waits for those.**
2. **One of ours.** To a member, when somebody of their circle has died, is hunted, held, sick or turned out, or when a text has come to hand. Answers: keep the rite, read aloud (the literature session's), tend, shelter, copy, carry, warn, or **ask somebody of rank they think well of** to hide, warn or speak for the one in trouble. That last is how a protector is found. Not by a clock.

**Things to ask for** (`asks.yaml`, for a town's southern crowd or one named person): *hear us as you hear others*; *leave for the rites* (the four issues' own). *Give us leave to work the farm* waits for the form and the act above. The petition names its askers, as any does. Not rows alone: `petition_asks` returns nothing about a place without a cause of hunger (`world_q.py:3213`), so it needs a second kind of cause. Refusing the lord afterwards is allowed already (`grievance_unmet`), for a crowd and about a place; but such a rising would end by itself after two seasons with no hunger on the log (`_rising_end`), so **it must end when the thing asked is granted, or the movement in the town gives up**. Burial stays one family's plea, the four issues', and raises no town.

**Forbidding and allowing**, as the institutions session has it: unrecognized unless somebody with the power has said so. To forbid is an order that the body not meet, made known; meeting after that is the offence that exists, `defying_order`. To allow is a written leave. **The `charter` form will not serve**: pull request 1271 deletes it, with `farm`, because neither named a place nor gave anybody anything. What remains and fits is the shape of `immunity`, a paper drawn up only in answer to a petition. So: one order kind, one form.

**A farm, by the same shape** (the coordinator's question, whether a form can carry a family's leave to work a named farm):
1. *The leave:* yes, as a form like `immunity`, answering *give us leave to work it*, and naming a croft, which is a place the game has.
2. *Breaking it:* not yet. A form can forbear only a deed that exists, and no act turns a family out of where they live. That act is the one thing to add, and it would be a wrong with or without a paper.
3. *Uses of the land stay with the lord*, and nothing is owned: the paper gives a family its place there and no more.

**Not added:** a meter, a stage, a clock, a faction kind, a cell, a password, a purse, an offence of belonging, a card, a hidden place. (Hidden places exist in code with no content. The lodge at Grauwald could be the first, later, if a circle proves too easy to find.)

**Circle** is likewise a reading: members of one town who know one another for members.

## 3. What the Church aims at

Its goal names the holder of the leader's seat. Without a seat it should name **whoever the churchman has learned belongs**. That is one new kind of goal object, or a field on `deed_doers`. At the start that means Hann, and nobody else. Olafsson's bargain with Hann (the four-towns draft) then has to outweigh it for Olafsson himself; his row may need to say so. The two heresy goals take `deeds: heresy` from the four issues' work.

## 4. Pieces, each its own pull request

| | what | waits for |
|---|---|---|
| 1 | No seat; Hann alone known; circles that know only themselves; secret beside a lawful oath; the five mends of section 2; the Church's goal re-aimed | nothing, and it is not small: likely two pull requests, the mends first, which move no world while nobody holds two pledges [ASSUMPTION: to be run]. The second moves every world |
| 2 | *Somebody I trust has a wrong* | the lies and liking sessions' fear; the motives session's wrong as a source of its own (`ED-IN-0652`) |
| 3 | *One of ours* | the rite (the four issues), the texts (literature) |
| 4 | The two things to ask for; how such a rising ends; the one they follow, and each member's side on the throne | 1. Halvardshelm would use it first |
| 5 | Forbidding, and written leave | the institutions page |

**What causes each step**

| step | cause | piece |
|---|---|---|
| talk, a circle | occasion 1 | 2 |
| several towns | occasion 1, where the one trusted lives elsewhere | 2 |
| asking openly | a southern crowd's petition | 4 |
| protectors | an answer of occasion 2; what the protector gains is their own ordinary choice | 3 |
| a lawful place | a ruler's written leave | 5 |
| rising | the petition ignored | 4 |
| it dies | no living member, or none free who would ask anybody. Anyone who then takes it up founds it again (`admitted_to`) | 1 |
| it divides | two people followed; the side on the throne | 4 |
| it is bought off | **not yet**: the wrong put right must weigh against belonging (`ED-IN-0652`) | |
| punishment feeds it | **not yet**: a wrong to one's kin as one's own (`ED-IN-0652`) | |
| punishment frightens | **not yet**: `fears_exposure`, `fear` | |

## 5. Wrong if

Six worlds, eight seasons, after piece 4, and again after 5.

1. Anybody outside it holds that Vossen belongs who was not told, did not see it and did not work it out.
2. An outsider fills its leadership, or a member is named to a Church post by somebody who knew.
3. It grows in every world, or in none. Nobody has left it. It has as many members as another house.
4. More than one in three members was brought in by one person.
5. Every world goes up the same steps in the same order, or at the same season.
6. No circle was found in six worlds, or every one was.
7. Nobody was ever accused who did not belong.
8. Joining follows creed alone: more than half the joiners had no unanswered wrong.
9. After an arrest, the kin of the one taken are no likelier to join than others (feeds nothing), or nobody anywhere does less for fear (costs nothing).
10. In a quiet season a circle does nothing any season of the eight.

## 6. The same shape for another cause

`openly_led_by`, `compatible_with`, having no head seat, and occasion 1 name no house. A guild shut out of its town, the Empire's friends, or those who hold with the Duchess that anybody may commune with Solmund could be hidden by rows alone. Occasion 2's answers are the Einhir ones and would need their own. Nothing is built for any of them.

## 7. Considered and refused

- **Keep the seat and hide it, elected by members.** It needs a secret electorate, a secret vacancy and a guard against every other way a seat is filled. Having no seat needs none of them.
- **The old four stages** (`insurgency_pipeline_v30`): latent, insurgency, promoted faction. Each step is a threshold on a count, which Jordan's request rules out in spirit: no step would have a person in it. Kept from it: a movement may end by its sponsor leaving, and by terms.
- **Recruiting by the plot's act** (`conspire`). A plot is against one person in one post and dies with them.
- **Dues.** Real movements pooled money (section 8). Nobody here carries coin.

## 8. Real cases, read

What each shows, and what was read. Nothing is copied: nobody here stands for a real person. Books marked † were searched whole and read in part.

| for | case | read |
|---|---|---|
| meeting under cover of a feast | Lollards of the Thames valley, before 1521: accused because at a marriage they "assembled together in a barn, and heard a certain epistle of St. Paul read" | J. Foxe, *Acts and Monuments*, ed. Townsend, vol. 4 (London, 19th c.), c. p. 228 †; partisan |
| what a text is worth | there "some gave a load of hay for a few chapters" | the same, p. 218 |
| given away by kin | they were made to name one another on oath, "the wife to detect the husband" | the same, p. 218 |
| a circle knows itself and no more; one go-between | Antwerp, c. 1558: sixteen or eighteen sections of 8 to 12 people; messengers, *weetdoeners*, told members where to meet | G. Marnef, *Antwerpen in de tijd van de Reformatie*, pp. 97, 101 † |
| the same, and a quarrel over a levy; an oath forced at knifepoint ends it | the Bundschuh at Lehen, 1513 | E. Belfort Bax, *German Society at the Close of the Middle Ages* (London, 1894), pp. 57-73; old and sympathetic |
| few know many; outward conformity | Waldensians took most sacraments from the Church; some could not name their own confessors | K. Utz Tremp, "Heresy", in Golden (ed.), *Encyclopedia of Witchcraft*, pp. 486-87; R. Välimäki, *Church History* 94 (2025), 21-60 † |
| a husband kept out of it; a child who tells | Margaret Clitherow, York, 1586 | J. Morris (ed.), *Troubles of our Catholic Forefathers*, 3rd ser. (London, 1877), pp. 360-414 † |
| old law bought, pooled for, and ruled worthless | England, 1377: villeins bought extracts of Domesday, "made confederation" and collected money; Parliament answered that the extracts could not help them | Rot. Parl. III, 21-22, in R. B. Dobson, *The Peasants' Revolt of 1381* (1970), pp. 72-78, excerpt; hostile |
| winning at law and losing in the street | the Cagots: judgment for them in Navarre in 1519; the exclusions went on, and violence followed a favourable ruling in 1701 | H.-M. Fay, *Histoire de la lèpre en France* (Paris, 1910), pp. 507-10 †; E. Duteil, *Mutations en Méditerranée* 3 (2025) |
| asking openly; twelve who must speak; punishment that feeds | Augsburg, 1524: about 1,800 at the town hall for a dismissed friar; two weavers beheaded in September for a plot over the drink tax, remembered by two chroniclers as the first to suffer for the new faith | P. Broadhead, PhD thesis (Kent, 1981), pp. 125-50, those pages |
| punishment that works | Augsburg again: the Anabaptists were broken by the arrests of 1528 | the same, c. pp. 244-46 † |
| protectors, and their leaving | Bohemia, 1415: 452 seals on the nobles' protest; 1434-36: the moderate nobles joined the Catholics against Tabor | F. Lützow, *Master John Hus* (1909), p. 339; *The Hussite Wars* (1914), pp. 325-38 † |
| the same | the Low Countries, 1566: after the image-breaking the nobles dissolved their league for a promise of safety | V. Soen, *BMGN* 131-1 (2016), pp. 106-09 |
| toleration bought; a rising whose own town stays home | Granada: 80,000 ducats in 1526; in 1568 the Albaicín did not rise when the mountains did | H. C. Lea, *The Moriscos of Spain* (1901), pp. 217, 234-37 † |
| a house that looks empty of it; a servant who sells it | John Gerard's hiding places | J. Gerard, *During the Persecution* (London, 1886), pp. 59-70 †; his own account |

Not read, and wanted: R. Faith on the 1377 rumour; A. Walsham, *Church Papists*; A. Pettegree on the exiles. Helpers gathered the readings. I checked Foxe, Bax and Broadhead against the texts myself, and the rest I have from the helpers' notes.

## 9. Neighbours

- **Literature**: the Farm Law, a primer, a sailors' guide. A text is a paper that can be held, copied, given, seized, read aloud. A reading gives a circle its claim and its danger; nobody's faith changes by it.
- **Institutions**: standing comes by a paper from whoever rules the ground, and goes with it.
- **The four issues**: owns the rite, burial, the no that says why, `goal_restoration_caste_ended`. Asked and not yet answered: who is let in to a hidden rite. Taken here: the keeper's circle.
- **Strife**: today `lower_plea` reads a southern crowd's petition left unanswered where others got the same, and `sentenced` reads three of one town judged by one court. Both would read this as it stands.
- **Lies**: belonging can be told falsely once it is an ordinary claim about a person. It needs a row in `lies_worth_telling`. That session warns that such a lie is hard to disprove; kept knowingly.
- **Motives**: an unanswered wrong becomes a source of its own (`ED-IN-0652`).
- **Four towns**: Hann keeps the circles quiet, and a movement that comes into the open breaks his bargain. Meant.
