# Decisions B: land, food, unrest and endings

26 December 2026. Decided on Jordan's behalf, under "Yes. For open rulings, have Opus run premise check, refer to precedents and
research, and scan overall videogame trajectory and previous rulings in order to decide best approach". Each stands until Jordan
reverses it. Nothing here is built.

## The decisions

| | question | the decision, in short | how sure |
|---|---|---|---|
| 1 | Does worked land keep itself, do people mend storm damage, what does a storm cost | Land with all its hands does not wear; short of hands it wears in proportion. A storm takes a fifth of what a harbour has, every time, and the townspeople mend it | high; medium on how fast they mend |
| 2 | What a won riot takes from the ruler | The town stops answering its lord (no soldiers, no takings, no orders) until he grants what it asked, or it is fed two seasons running, or his men stand in it. When all of a province's towns have risen, nobody holds the province | high; medium on the province step |
| 3 | What a failed riot costs the crowd | Its chance, not its life. A town may rise only if hungry now and refused or ignored by its lord, once for each hunger, and is hurt only if soldiers put it down. Walls no longer count against a riot | high |
| 4 | What a hungry town may ask, and who hears requests when the King is away | The one thing that answers the recorded cause of its hunger: open the road, mend the harbour or field, or take nothing for a year. The lord answers by letter. A matter that needs a sitting is heard by whoever the King set over that land; if nobody, it waits and is held against him | high; medium on hearing |
| 5 | Should towns grow more, and by what rule | Yes, a fifth more (48 grain, from 40), but two things first: stop taking 10,000 farmers off the fields for 225 soldiers (a fault), and let a town grow only on a year's food in store. The rule is the smallest harvest at which a peaceful realm holds steady and still grows | high on the fault, the limit and the rule; medium on 48 |
| 6 | Can the story end in collapse; how an ending is told | Only when nobody is left living in any town. Short of that, decline is a chapter. Every ending is told from where the person stands, in four parts, never as won or lost. Burning towns no longer shortens the way to peace | high on the telling; medium on collapse |
| 7 | Is decline wanted; what is a healthy long game | No. Left in peace the realm holds steady; everything lost can be regained, a razed town included. Eight readings define health | high; medium on the bounds |

**The one to look at first is in question 5.** A counting fault, not a design choice, was starving the realm, and it was present in every earlier measurement of decline, the land trial's included.

**The order to build them.** The soldier count (5), the land rule (1), the riot rules (3), the limit on growth and the harvest (5), then petitions (4), then what a won riot takes (2), endings (6) and the readings (7). Questions 2, 3 and 4 are one loop and
should be built by one session: ask, be answered or not, rise, be reconciled.

## How the measurements were made

- **Version.** The current `main` (303638db5), which has the ninety-day season, petitions, marching and food. Every "today" below was
  run on it, not taken from the audit.
- **Who acts.** A full season with everyone choosing costs minutes, so long runs use one of three casts: *nobody* (only weather, wear,
  harvest, hunger and birth), *crowds only* (the 54 town populations choose; the 46 named people do not), and *everyone*.
- **Heads** are the people the crowds stand for: 110 at the start of every world. **Condition** is out of 1,000. A season is three months.
- **Changed rules** were tried in a copy outside the repository. Three starting worlds (seeds 0, 1 and 2) unless said.
- **A fault present throughout.** Except where it says "soldiers counted truly", every figure here, and every figure in the land trial and the audit, was measured with the fault described in question 5, which leaves 5 to 15 of
  the 37 working towns short of hands from the first day in the three worlds used. It makes hunger come sooner. It does not change which rule of questions 1 and 3 did better, because each was compared with others under the same fault.
- **Limit.** No long run has everyone acting. What named people would add over decades (war, razing, repair, relief) is not measured.

---

## 1. Does fully worked land keep itself in repair, do townspeople mend storm damage, and what should a storm cost?

**Today.** Every field, harbour and mine loses 10 of 1,000 a season however well it is worked. Storms strike harbours on top: 15 to 18
in 24 seasons over 14 harbours. The first storm costs a harbour up to 200; the second costs 600 to 700; the third finishes it (one
harbour in seed 0: 980 to 789, then 709 to 89, then 19 to nothing). That is because a storm drops the harbour to just below the next
of its "floors" (800 and 100), and the gap between those two floors was an invented number (hole H-08), not a choice about storms.

Townspeople cannot mend, because mending is not among the things a crowd may do. Named people may, but a mender must stand at the place, and
they live in houses inside the town, not at its harbour or fields. With everyone acting (seed 0 for two seasons, seed 1 for three) they mended 16 things: 12 churches,
two harbours, two mines and no field.

| nobody acting, today's rules | heads at season 16 | 24 | 36 | 48 | harbours / fields at 24 |
|---|---|---|---|---|---|
| seed 0 | 100 | 79 | 14 | stopped at 37 | 458 / 760 |
| seed 1 | 118 | 103 | 44 | stopped at 45 | 507 / 760 |
| seed 2 | 106 | 69 | 18 | 0 | 439 / 760 |

So a realm at peace, in which nobody does anything wrong, is empty within twelve years.

**Earlier rulings.**
- Jordan, ED-IN-0255: "subsistence/starvation should largely be an abstract/governance issue". Jordan, ED-SE-0097: "Characters should not
  need to actively feed the town. Either there is enough food in town or there isn't." A rule under which towns starve unless a named
  person mends fields is feeding the town by another name.
- A-56: the common people have "a few heavy moves (petition, migrate, work, tend, comply or refuse, riot)". *Work* is on the list.
- A-54: wear answers to how a place is kept ("a steward's skill bears on it").
- Architecture rule AX-5: the world moves by itself only through matter, bodies, fading memory and drawn events. Wear is matter, so how
  fast a place wears may depend on its hands. A place that *rises* by itself has no such licence; somebody must mend it.
- No ruling exists on wear, repair or storms. The storm's size is marked as an assumption for Jordan to correct.

**The options.**
- *Keep wear, let people mend it.* Best case: upkeep is work, and neglect shows. Against: it asks for several hundred acts of mending a
  decade that no player would notice, and the trial found that with ordinary wear and no mending by crowds the realm dies at every yield.
- *Land repairs itself, storms included.* Best case: least code. Against: AX-5; it removes the one thing a lord can order done; and the
  trial found it is not needed.
- *Worked land holds; damage needs hands.* Best case: ordinary upkeep is part of the farming already counted in the harvest, so it costs
  nobody an act. Land falls into ruin exactly when its people are gone, dead or fled or driven off, and the lord can see why.

**History.** Upkeep of banks, drains and quays commonly fell on those who worked and held the land beside them (general knowledge, not checked here). Dunwich, whose harbour the sea choked, petitioned the Crown again and again, and its yearly payment was cut from £65 to £14 10s 9d
in 1357 after a storm (search summary of the National Archives catalogue, SC 8 petitions; the pages refused to open).
**Games.** Old World's cities repair themselves under "autonomous rule" and leave the player the rest
(`research/game_precedent_suite/tutorials/T01_realm.md:197`); Songs of Syx makes maintenance the work of staffed people
(`tutorials/T03_colony_a.md:207,237`).

**What a storm costs.** Two sister cards already measure their harm the same way: rot in the granary takes a fifth of the grain, and camp
flux takes a fifth of the garrison (`engine/season/deck/weather.yaml`, `sickness.yaml`). A storm should take a fifth of the harbour. It is
then the same event every time, a harbour struck twice stands at about two thirds, and no invented floor decides who starves.

**Tried together** on today's `main`, crowds only, with the riot rule of question 3 and today's harvest. The land holds; it does not by itself feed everyone (question 5):

| | season | harbours | fields | heads | towns hungry | nobody acting, today's rules |
|---|---|---|---|---|---|---|
| seed 0 | 16 | 926 | 987 | 108 | 25 | harbours 663, fields 840, heads 100 |
| seed 1 | 24 | 974 | 994 | 122 | 22 | harbours 507, fields 760, heads 103 |
| seed 2 | 16 | 916 | 977 | 111 | 23 | harbours 656, fields 840, heads 106 |

(In these trials a storm took a flat 200 of 1,000. A fifth of what stands, as decided, is the same for a sound harbour and milder for a worn one. I stopped these runs at seasons 19, 27 and 19 to give the machine to question 5, whose runs carry the same land rule to season 60: with that question's rules added, fields stand at 999 or better, harbours at 907 to 939, and no town is hungry.)

### Decision

**Land that has all its hands does not wear out; land short of hands wears in proportion, and land with nobody wears at the full rate. A
storm takes a fifth of what a harbour has, every time, and the townspeople mend it as part of their work, sooner if their lord orders it.**

**What changes.** `loop/matter.py`, the wear step: a producing place's wear is multiplied by the share of its hands that is missing, the
same share the harvest already reads (`world_q.labour_ratios`). `deck/weather.yaml`: the storm's row says a fifth (`per_mille: 200`), and
`_card_site_band`, which no other card uses, becomes a share like `_card_store_share`. `rosters.yaml: cohort_moves`: `restore` is added as
the second verb of A-56's *work*, exactly as `comply` and `evade / defy` are the two verbs of its "comply or refuse". Buildings that produce
nothing (churches, schools, houses) are outside this rule. The order to mend, already written in `order_kinds.yaml` and never offered, is
offered (question 4).

**Depends on.** Question 5 for the size of the harvest and question 3 for what empties the towns.

**What would prove it wrong.** With nobody but the crowds acting for 48 seasons, a fully manned field ends lower than it began; or harbours
average under 800; or a town that has lost half its people keeps its fields as good as new.

**How sure.** High on the wear rule and on the storm. Medium on how fast crowds mend: about four tries in ten succeed, which was enough
here but was not measured with everyone acting.

---

## 2. What does a successful riot take from the ruler?

**Today: nothing.** A won riot damages the building in the town that is in the best repair. In all 37 towns that is a house, because houses
never wear, and the state of a house changes nothing (audit, finding P4). I played one won riot by hand in the King's town: the only thing that
moved was the condition of the townspeople's own chapel house. The King still held the town, could still levy the same 22 populations, and
no province changed hands.

**Earlier rulings.**
- Canon GD-3: revolt is how new powers are born. Two neighbouring provinces that nobody controls for two seasons become an insurgency, and an
  insurgency can become a faction. The game has a reading for land nobody controls (`world_q.uncontrolled`), described in its own text as
  "what a revolt leaves behind", and no riot has ever been able to reach it.
- J-6 (Jordan, 10 December, in ED-WR-0024): "ensure that there isn't a specific bias for revolt and uprising, just that it's possible". The same
  row: a holder answers defiance "by concession or force alike".
- A-81: "scenes ALWAYS move the game world somehow". A-80: a held position must build pressure and give others something to act on.
- A-57 and A-58: a won *battle* takes land only for an aggressor who marched to take it. A riot is not a battle, so it may not hand the land to anyone.
- Older design: at the lowest public order a town revolts and its "Governor [is] expelled unless garrison present"
  (`.designs/.../settlement_layer_v30.md`, section 4.3).

**The options.**
- *Dues and levy stop until the town is fed or answered* (the audit's recommendation). Best case: it takes exactly what a lord wants from a town,
  it is easy to foresee, and it can be undone. Against: "dues" do not exist in the game (`order_kinds.yaml`: "nothing performs them"), so the
  rule must rest on what does: soldiers, requisitions, orders.
- *A second riot drives out the steward* (also the audit's). Against: there is no steward to drive out. Of the 34 offices filled at the start, two sit
  in a town, and both are Altonian posts abroad. It would be a rule about nothing.
- *The town changes hands at once.* Best case: dramatic. Against: to whom? It favours revolt (J-6), and one hungry season would cost a king a province.
- *The lord loses standing only.* Against: standing already moves on riots, and nothing follows from it.

**History and games.** Crowds in dearth acted on what they wanted: they stopped grain leaving, opened stores, set the price (E. P. Thompson 1971, in
`research/fa_se_historical_precedent_research_v1.md`, theme T3); officials were bargained with. Bohstedt's publisher sums up three centuries of English
food riots: rioters sometimes "parleyed with magistrates" and, in the book's own phrase, "food riots worked"
([Routledge](https://www.routledge.com/products/9781315554297)). In *Anno 1800* rioters stop working and stop paying
(`research/game_precedent_suite/tables/R8_npc_life_economy.md:55`). In *Crusader Kings III* a discontented county presents a demand first and
rebels only if refused, and it yields less tax and fewer soldiers while out of control (search summary of the developers' diary; the page refused to open).

### Decision

**When a hungry town wins its riot, it stops answering its lord: he can raise no soldiers there, take nothing from it, and give its people no
order, until he grants what it asked for, or it has gone two seasons without hunger; his soldiers can make it obey only while they stand in it.
When every living town of a province has stopped answering, nobody holds the province, and anyone the rules allow may claim it.**

A partial success is the same for one season only.

**What changes.**
- One new reading, `risen(town)`, worked out from the record (the last won riot, not yet answered, not yet two seasons fed) and stored nowhere.
  Two seasons is the quiet time the endings already use (`era_quiet_seasons`), not a new number.
- Three places ask it: raising soldiers (`gate.may_levy`), requisition (its `purview` clause), and orders and writs to the town's people (the `command`
  clause). Not the general test of a seat's reach, because a petition uses that test and a risen town must still be able to petition.
- `world_q.holder_faction_of`, the one owner of who controls a place, answers "nobody" for a province whose living towns have all risen. The lord keeps
  the title and has lost the land: such a province does not count towards anyone's peace until somebody holds it again. That is what lets `uncontrolled`, and later GD-3's insurgency, begin from play.
- The won riot no longer damages a building. The write in `_eff_riot` is deleted.
- The lord is told, at a rider's pace, and the player's sheet lists the towns that do not answer him, and what each asked for.

**Depends on.** Question 4 (what the town asked for). **A1**, whose draft says every held town is defended by its own people on its own walls: the people who rise are then the people who would
have defended it, so a risen town does not man its walls for its lord, and "his soldiers" means men on his army's paper or his guard who are standing there. **C4**, whose draft lets only someone
who may fill a post raise a new person of name: a lost province then has no leader of its own, and stands open to its neighbours until GD-3's insurgency is designed. **A3**, whose draft makes a war
name a place or a person: a risen province is a place that may be named.

**What would prove it wrong.** Over eight seasons with everyone acting, no lord ever grants, marches to or loses a risen town (then it is scenery again); or more
than one province in ten is held by nobody because of riots while its lord has answered every petition (then revolt is favoured, against J-6).

**How sure.** High that it must cost the lord obedience and not a building. Medium on the province step: it is canon's own pipeline, but no run has reached it.

---

## 3. What does a failed riot cost the crowd?

**Today.** A failed riot cuts every rioter's health to the next floor: 1,000 to 800, 800 to 500, 500 to 100. The same crowd may try again every
stretch of every season, because the rule asks only whether it has heard of a shortage in the last *twenty* seasons, not whether it is hungry now: 85 of 456 riots
in my three crowds-only worlds were by people who had eaten that season. And
a riot nearly always fails: worked out exactly for all 54 populations, between 76% and 96% of the time, and 87% for the middle one. The chief reason is
that the town's walls count fully against it, and all 37 towns are walled. The weaker the crowd, the surer the failure, so each defeat makes the next one likelier.

| heads, crowds only | season 12 | 16 | 20 | riots won / put down by then |
|---|---|---|---|---|
| nobody acts, no riots possible | 115, 115, 113 | 100, 118, 106 | 86, 120, 89 | none |
| **today's rule** | 104, 115, 107 | 23, 108, 42 | 2, 91, (stopped at 16) | 24/157, 15/124, 39/188 |
| one riot for each hunger, same injury | 114, 115, 114 | 81, 118, 97 | 37, 117, 66 | 10/59, 2/53, 16/60 |
| **and only after the town has asked and waited a season** | 114, 115, 114 | 89, 118, 100 | 62, 118, 80 | 3/27, 1/15, 8/26 |

(Three worlds in each cell. Land and food as they are today, so the towns still starve; only the riot rule differs.)

So today's riots do not follow the famine, they outrun it: in seed 0 they turn a realm of 86 into a realm of 2.

**Earlier rulings.**
- **The odds are already ruled.** ED-SC-0097, Jordan, 26 December, on how often an attempt may fail: "the 80 % ceiling stands". 48 of 54 populations are past it.
- A-81 again: a failure must still leave something behind. A-64 (Jordan): when someone "is trying to petition but can't get through", the petition's
  "content intensifies". Asking comes first, and being ignored is what raises the stakes.
- ED-SE-0098: hunger itself already thins a crowd by a quarter a season. A riot need not do hunger's work for it.
- ED-WR-0024 calls riot "the commoner's opener", the act that opens a quarrel. A town that petitions first still opens the quarrel with its riot, because an unanswered petition is not strife.

**The options.**
- *Nothing.* Best case: the realm lives. Against: A-81, and I tried it. With no price a crowd simply tries again: 238 refused attempts in ten seasons in one world.
- *A smaller injury each time.* Against: it is still a slow bleeding, and it needs an invented number.
- *Heads.* Against: a town population is two people; losing one is losing half.
- *The chance itself.* Best case: a crowd that has been beaten off has spent what it had. The lord knows who rose and that he won, and the town must live with its hunger until something changes.

**History.** Deaths were the exception. "Occasionally troops killed rioters, or judges condemned them to the gallows", but riots increasingly "prompted wealthy
citizens to procure relief supplies" (Routledge's description of Bohstedt, as above). The price of a failed riot fell on a few, and it needed soldiers.

### Decision

**A town asks before it rises: a riot can start only when the town is hungry now and its lord has refused its petition or let a season pass without
answering. A riot that fails costs the crowd its chance, not its life: it cannot rise again over the same hunger, and it is hurt (one step, once) only if
soldiers were there to put it down.**

**What changes.**
- `world_q.riot_place`: hungry *now*, one rising for each hunger, and only on a petition refused or ignored. The game already records an ignored petition
  (`petition.ignored`, one season after it is filed), so nothing new is stored. The same twenty-season memory also lets crowds leave home long after they are fed (`uprooted`), against
  ED-SE-0076 ("only when hungry, homeless or in danger"); it should ask about hunger now too.
- The odds: soldiers present count against a riot, walls do not (`_garrison_term` reads men under arms), and a riot is a `routine` act, not a `demanding` one. Worked out
  exactly for the 54 populations: the middle one then fails 65% of the time, and one of the 54 stays past 80% (82%). That one is measured again when built. Walls keep their use against armies.
- `_eff_riot`: the injury is written only when soldiers were there.

**Depends on.** Question A1. Its draft gives towns no soldiers of their own, only townspeople on the walls. So a riot is hurt only where the lord's men, or an enemy's, are standing in the town, and most failed riots will injure nobody.

**What would prove it wrong.** With the land rule of question 1 and crowds only, heads fall further with riots than without them by more than a tenth over 48 seasons; or riots stop
happening at all (none in eight seasons with everyone acting, in worlds where a town went hungry).

**How sure.** High. The harm, its cause and the cure were each measured. Not tried together: soldiers instead of walls, and injury only where there are soldiers; both can only lower the cost shown in the table.

---

## 4. What may a hungry town's petition ask for, and who hears requests when the King is away?

**Today.** The town's paper says only its own name, to whom, and from where: `{terms: set_s_036, to: p_npc_021, from: set_s_036}`. It does not say what is wanted. After eight
seasons with crowds acting I read the King's list of choices about the four hungry towns whose petitions he held. He could call a council, swap, move, *requisition from them*, surrender,
hide the matter, tell someone or lie about it. Nothing on it would help. The two answers the rules name are sending food, which since ED-SE-0098 reaches towns by itself, and opening
a court case. Seven of the 16 petitions went to the Royal Marshal or to a legal adviser, being the nearest seats; neither can grant a town anything.

**Earlier rulings.**
- Jordan, ED-SE-0097 and ED-SE-0098: food moves without anyone sending it, from "any land not cut off". So a petition may not ask for a delivery.
- ED-SE-0098: when a town goes hungry the game records why: cut off by war, the harvest failed, or more mouths than food. The question answers itself, because
  each cause has one thing a lord can do about it.
- Jordan, ED-IN-0516: "responding to individual petitions can be done in a sequential batch that also does not count". R15: changing a standing rule of a place you run "takes no days and no count".
- Jordan, 2 September (`offices.yaml`): "all of Kings, Dukes, Counts and Lords can assign others of lesser rank to govern any of their holdings in their stead". The architecture text records his ruling of
  3 September that regency must be possible, as "a seat conferred over the domain while the title stays put" (`architecture/meta/01_AXIOMS.md`, section E.2).
- ED-IN-0357: the Queen's sovereign powers begin when the King is gone for good, so she does not stand in while he travels.

**The options for what to ask.** *Drop the plea* (audit B: "if nothing, drop the plea"). Against: it is the crowds' one formal voice, and question 3 makes it the lord's fair warning.
*One general plea*: it cannot be granted, because nobody can tell what granting it means. *The remedy for the recorded cause*: three things, each an act that already exists.

**History.** Dunwich again: a storm, then petitions asking for a lighter yearly payment or an inquiry, then the payment cut (search summary; pages refused). James Scott's finding is that what
breaks obedience is not how much is taken but taking the same in a bad year (`research/fa_se_historical_precedent_research_v1.md`, theme T3).

**The options for who hears.** *Leave it.* The case for change has weakened: on the current version the King does decide requests in seasons 6 to 8, and lapses are 3, 2 and 4 in
three worlds (`running_list.md`, HEAR/2 final figures). *Any member of Parliament whose seat covers the land* (that session's recommendation): I read every office at the start, and in the King's
own provinces the only seats that can judge are his. The rule would change nothing there until he appoints someone. *Whoever he has set to govern that land*: Jordan's own sentence.

### Decision

**A hungry town's petition names the cause of its hunger and asks for the one thing that answers it: if war has cut it off, open the road; if its fields or harbour are damaged,
mend them; otherwise, take nothing from it for a year. It goes to the nearest lord who can grant that, he answers by letter from wherever he is, and it costs him nothing but the choice.**

**A request that needs a sitting is heard by whoever the King has set to govern that land, and by the King where he has set nobody. If he is away and has left nobody, it waits, and the wait is held against him.**

**What changes.**
- The petition gains one line, `asks`, filled from the cause the town was told (`world_q.hunger_cause`). That reading must be corrected first: it calls worn or empty fields "more mouths than food"
  (`running_list.md`), and with question 1's rule it can tell them apart by condition and hands.
- `occasion_answers.petition_held`: `transfer` goes; the answers become `issue` with the form *immunity* (already written: the lord forbears to requisition there) for four seasons; `dispatch` with the order
  *mend*; `march`, or an offer of peace, for the road.
- A refusal is an answer the town hears, and with silence it is what lets a riot start (question 3). Granting it is what ends one (question 2). One loop: ask, be answered or not, rise, be reconciled.
- `governors_named`: skip a seat that has no power to grant the thing asked.
- Sittings: the room is the nearest one over the land whose holder may judge. That is already how the search runs (`petition_venue` walks up from the land), and a
  founded lordship already carries the power to call and judge (`offices.yaml: founding`). What is missing is a reason: no row of the list of prompts ties an unheard request to founding a lordship. One row is
  added, so that a request nobody can hear prompts the King to set someone over that land.

**Depends on.** Question 1 (mending) and question A3 (offering peace; its draft presses both leaders to it once the aim is won). It feeds C5, whose draft lets a member of Parliament "whose petition the King has ignored" move against him.

**What would prove it wrong.** Over eight seasons with everyone acting, fewer than one hunger petition in four is answered either way; or lords grant all of them, so that no riot can ever start; or requests lapse more often than they do now.

**How sure.** High on naming the cause and on a letter being enough. Medium on hearing: it rests on Jordan's sentence and on reading the offices, not on a run.

---

## 5. Should towns grow more food than they do, and by what rule is the amount found?

**Today.** The realm eats 1,100 grain a season. Its fields and harbours, sound and fully worked, would yield about 1,190 in an average season by the game's own weather, worked out over 200 seasons in each of six worlds. That should
nearly do. It does not come near it, for three reasons. Two are question 1's: land wears out, and storms wreck harbours. The third nobody had seen:

**A fault, not a choice.** One "head" stands for 10,000 people (`recruitment.py`, `TROOPS_PER_WEIGHT`). When a town has soldiers in an army, the game takes the men out of its fields, *rounded up to a whole head*. So 225 soldiers cost a
town 10,000 farmers, half its people.

| world | soldiers at the start | that is | taken off the fields | working towns that start short of hands, of 37 |
|---|---|---|---|---|
| seed 0 | 9,925 | 1.0 head | 25 heads of 110 | 15 |
| seed 1 | 3,750 | 0.4 | 9 | 5 |
| seed 2 | 7,249 | 0.7 | 18 | 15 |
| seeds 3, 4, 5 | 13,612, 16,800, 11,475 | 1.4, 1.7, 1.1 | 29, 35, 24 | 14, 21, 12 |

These are armies at peace, that never go home. They cost the realm up to a third of its workers for good. That is why the land trial needed a quarter more yield.

**What counting them truly does to the common store** (a sum over the realm: six worlds, 120 seasons, 110 people, land kept sound; the share of seasons in which the realm is short of grain):

| grain per field and harbour | 40 (today) | 44 | 48 | 50 | 52 | 54 |
|---|---|---|---|---|---|---|
| soldiers counted as today | 73% | 45% | 14% | 5% | 2% | 0 |
| soldiers counted truly (about 1 person in 100, so taken as none) | 1.4% | 0 | 0 | 0 | 0 | 0 |

So the fault is worth more than any change to the harvest that anyone has proposed. The step is also sharp: once the harvest beats what is eaten by about a tenth, the store is deep enough to carry the realm through bad years.
That sum leaves out droughts, storms and births, so it is too kind. I used it to choose what to run in full, and the full runs corrected it.

**Then a second thing appeared.** Raising the harvest alone only puts hunger off. Populations grow at 2% a year whenever they are fed, until the store is empty. Nothing then brings them back but famine, and hungry people bring in less, so hunger,
once it starts, stays. What was missing is a limit: people should multiply on a surplus, not on this season's dinner.

Whole runs on today's `main`, crowds only, with the rules of questions 1 and 3 and soldiers counted truly. Three worlds in each cell, to season 48 unless the run was stopped earlier:

| a town grows when | grain | first hungry season | hungry towns in an average season, of 37 | people at the end |
|---|---|---|---|---|
| it is fed this season (today's rule) | 44 | 33, 29, 33 | 4.5, 6.0, 4.4 (to 40 to 43) | 122, 129, 129 |
| two seasons' food in store | 48 | 46, 43, 46 | 0.9, 1.5, 0.4, and hungry nearly every season after | 122, 136, 130 |
| a year's food in store | 40 | 16, none, 34 | 6.5 (to 39), 0, 5.5 | 108, 108, 106 |
| a year's food in store | 44 | 46, none, 52 | 0.5, 0, 0 | 108, 108, 108 |
| a year's food in store | 46 | none in 60 seasons | 0 | 108, 108, 108 |
| **a year's food in store** | **48** | **none in 60 seasons** | **0** | **112, 117, 116** |

In the last row, after fifteen years, fields stand at 999 or better, harbours at 907 to 939, and the common store at two to three seasons' food. It is the smallest harvest tried at which the realm is steady *and* its towns still grow.

**Earlier rulings.**
- Jordan, ED-SE-0097: "Either there is enough food in town or there isn't", and "It will interact with cohort size". ED-SE-0098 reads the second as: a town with enough can grow, and a bigger town can outgrow its food.
- ED-SE-0098: a town goes hungry because it is cut off by war, because the harvest failed, or because it has more mouths than food. Too small a harvest makes the third cause universal, and then it says nothing.
- No ruling fixes the yields. The rules file itself says "WHAT A HARBOUR PRODUCES IS INVENTED" (`rosters.yaml: site_yield`).
- The growth of crowds (2% a year) was kept by ED-SE-0098; its rate is marked in the code as drafted, for Jordan to correct. The limit added here is on when they grow, not how fast.

**The options.** *Leave it at 40.* Best case: it touches nothing, and with the count mended it nearly works. Against: two worlds in three go hungry within nine years at peace and stay hungry. *A quarter or a half more, as the trial suggested.* Best case: safe
for longer. Against: it was paying for the counting fault, and without a limit on growth any harvest is outgrown. *The least that lets a peaceful realm hold steady and still grow*: a rule, which finds the number.

**History.** How far people before modern farming held back births in dear times is argued over: Wrigley and Schofield's work made the case for England, several later studies found weak effects on marriage, and one of about 80,000 families found births spaced further apart when real wages fell
(search summary of Cinnirella, Klemp and Weisdorf and others; not read). The shape I rely on needs only that people multiply faster in fat years than in lean ones.

### Decision

**First count soldiers truly: a town loses to its fields the men it sent, not half its people. Then let a town grow only when there is a year's food in store where it draws from. Then set the harvest at the smallest whole number at which a realm left in peace holds steady for twelve
years and its towns still grow. On what I measured that is 48 grain from each field and harbour, a fifth more than today. Salt stays as it is.**

**Hunger does not go away.** In peace it becomes rare, as it should. With everyone acting, war cut off seven towns in seed 0 and four in seed 1 in the first season alone, and no harvest reaches a town that is cut off. Droughts now show as thin stores and years without growth, and turn to famine when war, storms or razing come on top.

**The rule for finding it again.** Whenever the land, the people, the weather or the armies change, run the peaceful control (crowds only, 48 seasons, at least three worlds) and take the smallest whole number at which readings 1 and 3 of question 7 hold and heads end no lower than they began. If no reasonable number does it, something else is broken,
and that is what to look for: here it was the count of soldiers and the missing limit on growth.

**What changes.** `world_q.labour`: subtract the share of the town that is under arms, not a whole head. The rounded count stays for whoever needs whole heads. `loop/matter.py`, the growth step: beside "fed in full this season" and "room", one more condition, that the
stores the town can draw on hold a year's food for everyone who draws on them (`_beyond_towns` already names those stores). My trial asked it of the whole realm's store, which is the same thing in peace. `rosters.yaml: site_yield`: grain 40 to 48 for field and harbour.

**Depends on.** Question 1. **A7**, whose draft has an army abroad eat from its lord's stores: soldiers would then eat more than they do now, and the number must be found again. A town that loses a tenth of its hands to an army loses a tenth of its harvest, which is the
honest price of a levy.

**What would prove it wrong.** In the peaceful control a hungry season comes before the twelfth year, or no town grows. With everyone acting over eight seasons, no town goes hungry at all; or hunger is blamed on "more mouths than food" more often than on war and failed harvests together.

**How sure.** High on the fault, on the limit to growth and on the rule. Medium on 48: three worlds, crowds only, and named people will change it.

---

## 6. Can the story end in collapse, and when? How is an ending told?

**Today.** One thing ends the realm's story: one faction holds or binds every settled province while no major trouble has stood for two seasons. Dearth is one of the major troubles, so a hungry realm cannot be won. A
player's own run also ends if their line dies out, or their seasons run out. Nothing notices a realm that empties. In question 1's table seed 2 has no townspeople left at season 48 and the game would simply go on.

I also found a hole. The game counts as "settled" only a province that still has a town. I took away the one town of the Church's province (T9), as a razing does, and the victory asked for 14 provinces instead of 15.
A conqueror can therefore shorten the way to peace by burning towns. In seed 1, with everyone acting, three towns were razed in the first season and a fourth in the second.

**Earlier rulings.**
- R21 and R28, as recorded from Jordan: the game "ends by ushering in an era of peace and stability", and then for certain. GD-1: control of the peninsula "is the sole victory condition", over "all 15 territories".
- R30, which Jordan accepted: when peace comes the game "ends for everyone and each ending is told from where that person stands; no verdict of won or lost". R31: a settled war whose prisoners a court sentenced is over only if both sides accepted the
  sentences in the terms. Both are marked as owed.
- Older design disagrees with itself. The victory document and the strain document: "**No shared loss. No fade to black.** Every crisis becomes a new chapter", with one true end, after "a decade of complete failure". The campaign
  document: a shared loss when the world's fabric fails. No ruling settles it (`proposals/2026-12-23-content-and-events/11_geography_and_threadwork.md:139,207` looked and found none; so did I).
- The code can already read a losing ending from ruined places, drawn by chance (`site_band`). None is listed, and R28 replaced chance with counting for endings.

**The options.**
- *Collapse at a threshold, say half the towns empty.* Best case: stakes. A game that can only be won or run on has a soft floor, and the repository's own research calls *The Republic of Rome*'s shared loss "non-optional"
  (`research/valoria_game_precedent_companion_v1.md`). Against: that reason is about players round a table who will block each other for ever unless ruin threatens them all. Here one person plays, and the computer's people do not weigh the realm's end, so
  a shared loss would change nobody's conduct. It would take the game away from the player at its most dramatic point. And "half" is a tuned number.
- *Never.* Best case: it is the letter of R21 and of "no fade to black". Against: with nobody left alive there is no next chapter, only seasons in which nothing can happen.
- *Only when there is nobody left to rule.* It adds no number, and it does for the realm what the end of a line already does for a person.

**Games.** *Crusader Kings III* ends only when your line does, never because the realm is in ruins (`research/game_precedent_suite/tables/R1_dynasty_realm.md:14,75`). *Songs of Syx*'s community wiki says losing citizens or money does not end the
game (`tutorials/T03_colony_a.md:244`; contested there). *Frostpunk* ends at a threshold of discontent (`tables/R3b_colony_sims_2.md:103`), but it is a few hours long and built around that threshold.

### Decision

**The realm's story ends in collapse only when no town in it has anyone living there. Short of that, decline is a chapter and not an ending: an age is named for its troubles, and the game goes on, because people can come back.**

**An ending is told from where the person stands, in the same four parts for everyone: what they held when it came; what became of each thing they wanted; who of their own is living, dead, estranged or in prison; and what the realm has become. It
never says won or lost.**

**What changes.**
- `rosters.yaml: endings`: one row, `empty_realm`, not a victory, which selects the realm's towns and is reached when none has a living crowd. The unused chance-drawn `site_band` form is deleted (nothing ships switched off).
- The victory asks for the provinces that were settled *when the world was built*, so razing removes nothing from it. That restores GD-1's fifteen.
- `realm_ending` (`harness/scenarios.py`) returns a telling, not a bare name, built from readings that exist: seats held, `aim_state` for each ambition, kin and ties, prisoners, and the realm's towns and people against the first season. The words
  "won", "lost" and "drawn" stay inside the test instruments and never reach the player. That holds for the end of a line and for running out of seasons as well: R30 speaks of the peace, but the reason for it covers them.
- R31: a paper of peace carries one line on prisoners, either *they go free* or *the sentences stand*. Accepting the paper accepts the line. `open_referents` stops counting a prisoner under sentence once both sides have accepted *the sentences stand*. The line appears only
  when there is such a prisoner.
- The player's sheet shows how far the realm is from peace: which provinces are lacking and which troubles stand. That is worked out every season (`endings_near`) and never shown.

**Depends on.** Questions 1, 3 and 5, without which every long game reaches the empty realm. Question A3 for peace papers. Question C1 (lands with no heir; its draft gives them to the house's own officers), since a province nobody holds also blocks peace.

**What would prove it wrong.** Any run in which the realm is emptied while its people were fed and at peace (the collapse is then a fault, not a story); or players who are shown decline and cannot say what they could have done about it.

**How sure.** High on what is told and on closing the razing hole. Medium on collapse: Jordan's words name one ending, and I read them as naming how the game is *meant* to end, not as forbidding it to stop when nobody is left.

---

## 7. Is decline over long play wanted, and what does a healthy long game look like?

**Today** everything declines and nothing refills. Fields, harbours and town populations: question 1. Riots: question 3. With everyone acting, towns are razed (41 places at the start were 40 in seed 0 and 37 in seed 1 after two seasons) and a razed town cannot be founded
again. From the audit's sixteen-season run on the older version: the named cast fell from 46 to 40 with nobody new, 19 offices stood empty by season 11, and building ended by season 4 when five plans were used up. A town of two people gains one head in about a hundred seasons and dies in one.

**Earlier rulings.**
- Jordan, A-80: "we want to generate gameplay opportunities and worldly churn"; a control must show "positions hold and the world still produces stories". Jordan, R19 and R20: ages of peace, of war, of change. An age can only turn if it can turn back.
- Jordan's definition of *robust* (`CLAUDE.md`, 0.06): "emergent and compelling narrative hooks and scenarios WITHOUT player involvement".
- Architecture rule AX-5: what moves by itself is a short list. A general rot is not on it.
- A-55: "fixed map"; "never adding nodes" stands. A-73: the taker may ruin what he took.
- The plan (v17, SPR-1) already holds the one slow decline that belongs to this world: ruin spreading from the broken ground in the far south. It has a source, a place, a direction and a cure, and it is not yet switched on.

**The options.**
- *Decline is the theme.* Best case: older designs had a clock that ran down every year, and a dying world is a mood. Against: a clock nobody caused gives the player nothing to answer and makes every long game one story.
- *Growth.* Against: it removes hunger and want, which make people act.
- *No drift either way: every loss has a cause and a way back.* Best case: the world can go badly wrong, someone did it or something befell it, and the next generation can mend it.

### Decision

**No. Left in peace, the realm holds steady; it rises and falls only because of what people do and what befalls them, and everything that can be lost can be regained.**

**A healthy long game is defined by these eight readings**, taken over 48 seasons (twelve years) in three worlds. The first two, and half of the third, use a control in which only crowds act; the rest need everyone acting.

| | reading | healthy | what it guards against |
|---|---|---|---|
| 1 | Heads, crowds only | never more than a tenth below the start | built-in decline |
| 2 | Condition of fully manned fields and harbours | fields 950 or more; harbours 800 or more on average | rot |
| 3 | Hungry towns | crowds only: fewer than one in ten in an average season. Everyone acting: some town goes hungry, and war, a failed harvest or a storm is the cause more often than "too many mouths" | hunger as a constant, or hunger gone |
| 4 | The way back | a hungry town is fed within a year of its cause ending; an emptied or razed town is lived in again within five years; an empty office is filled within a year | losses that only add up |
| 5 | The cast | as many named people living at the end as at the start, give or take a tenth, some of them new | a dwindling story |
| 6 | Troubles | every kind of major trouble begins at least once *and ends* at least once | wars and occupations that never close |
| 7 | Acts that answer a great event (a death, a defeat, a lost town, a plot found) | no fewer in the last year than in the first | a world that goes quiet |
| 8 | Sameness | no one act is more than a quarter of all acts in any season after the first year | copying papers, courting, forging |

The tenths, quarters and years are starting values and mine; each is to be corrected once from the first run that can take it. A reading that fails names a fault to fix, never a number to tune until it passes.

**What changes.**
- `harness/soak.py` already grades a long run's cost and the mix of its acts. It gains these readings; no new instrument is built.
- **A razed town may be founded again on its own ground.** That adds no node to the map (A-55): the place was always there. Someone must bring people and timber, so it is a deed.
- **Empty towns fill from neighbours.** The people who move are, by ruling, the hungry, the homeless and those in danger. An empty town with standing houses and unworked fields should be the first place they think of: today 51 of 79 households that left a starving
  town went to another starving one (audit A).
- Decisions elsewhere refill the rest: new people (C4), offices (C1, and the plain fault that records a refused post as filled), building plans (audit part 6).

**Depends on.** Every other question in this part; C1 and C4; and the speed of a season (question D11), since readings 4 to 8 need long runs with everyone acting, which today cost hours.

**What would prove it wrong.** All eight are healthy and the seasons read alike; then steadiness has become stillness, which A-80 forbids. Or a player who does nothing for twelve years finds no trouble worth answering.

**How sure.** High that drift is a fault and not a theme. Medium on the bounds.

---

## Found on the way

Not decisions. Each was seen while measuring and belongs to whoever plans the next work.

1. **Soldiers cost half a town** (question 5). `world_q.under_arms` rounds up to a whole head of 10,000. The largest single cause of hunger I found.
2. **Riots and flight on old news.** Crowds act on a shortage heard of within twenty seasons (`short_here`), so people who are fed riot and move house (questions 3 and 1).
3. **Petitions go to the nearest seat, not the nearest one that can help** (question 4). A legal adviser with no powers received three of 16.
4. **Razing shortens the way to victory** (question 6).
5. **A town of two people cannot shrink; it dies whole.** 53 of 54 populations are of two (audit, F4). Jordan's "it will interact with cohort size" cannot be seen in play until populations are larger numbers. Starting each at twenty units of a thousand people, with crews and harvests to match, would show it
   and would remove the rounding in 1 as well. It touches levies and battles, so it is one card for the planner, not a side effect of this work.
6. **Hunger feeds on itself.** Hands count by health, so a hungry town brings in less and stays hungry: in the runs, once the store was empty it seldom refilled. If reading 4 fails when this is built, let a hungry town work in full until it is badly weakened, and measure again.
7. **For question D11 (speed).** In crowds-only seasons, asking whether a seat's land contains a place by listing everything under the seat (`gate._ground_reaches` calling `descendants`) took about a quarter of the time, measured under a profiler. Walking up from the place instead gives the same answer. I used that in my trial copy. I did not time a full
   season with it.

## What was not done

- No independent critic has read this file; the coordinator's cross-check is the one planned.
- No long run had everyone acting. The rules of questions 2, 4, 6 and 7 were not run at all: they rest on rulings, on the code as read, and on single hand-built checks.
- Two decisions were tried in a slightly different form from the one written: the storm (a flat 200, not a fifth of what stands) and the riot (walls and injury as today, not soldiers only).
- The National Archives, Paradox forum and Huntington pages refused to open. What is said from them comes from search summaries and is marked so.
- The trials ran in a copy outside the repository. The rule changes (as one patch), the scripts and the readings are in `trials/b_land_food_riots/`, whose README says which run stands behind which table.
