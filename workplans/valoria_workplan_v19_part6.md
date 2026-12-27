# Valoria workplan v19, part 6: where every known issue about the game went

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

The collected state, final at commit `dbd70831`, has 956 rows in `evidence/2026-12-27-v19-basis/state/issues/`. Read a row in full in
`evidence/2026-12-27-v19-basis/state/issues/<file>.md` (the letters of a row's id name
the file: WAR war, DUEL duels, CRT courts, BND bonds, FOOD food, WLD world, KNOW knowledge, CHO choice, SEAT seat,
TOOL tools, TIDY tidy, REC records). **Every row is here or in part 7, once**: given to a card, or left out with one
sentence saying why. This part holds the 643 rows about the game; part 7 holds the rows
about tools, tidiness and records, and the items of `issues/carried.md`.

**This table is the one home of a row's placement.** A card names the rows that define it (shown here in bold); the
rest of what it closes is listed only here. A row not in bold that sits in lines a card is already changing is taken
along by that card's session; if the session finds it does not belong, it says so in the pull request and the
coordinator moves the row here, not the session. Placements of rows not in bold were made by four readers working
from the rows' text and one decision each by the planner on the 152 they could not place; no code was run for
them.


## 1. By card, in the order of the waves

### SPEED (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-006** | In seasons with only crowds acting, asking whether a seat covers a place by listing everything under the seat took about a quarter of … | Named on the card as the gate.py ground-reaches walk. |
| **WLD-002** | A season is slow: at seed 0, 108 processor seconds for season 1 and 227 for season 2 here; the coordinator saw about 2.5 and 5 to 6 … | Named on the card: a season comes back sooner. |
| **WLD-051** | Working out who each person is aggrieved at took 0.34 to 0.44 seconds for the whole realm, ten times the other readings, and it … | Named on the card: the cost of the grievance reading is season time. |
| **WLD-061** | The known strands of everyone are rebuilt per person per lap, a cost nobody has measured. | Named on the card: the rebuilt strands are season time. |

### TESTS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CRT-065 | The share of hearing seeds that held a sitting fell from 7 of 12 to 3 of 12 across the B25 changes, and four tests now use hand-picked … | Thin court tests that rely on hand-picked seeds. |
| KNOW-059 | create_record is a drawn task, so papers including army mints can spoil; this caused a cluster of red tests. | The row is about red tests caused by papers spoiling. |

### MEASURE (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-007** | Little follows from anyone else: between 0 and 36 per cent of four leading people's successful acts follow from another person's act. | Named on the card: the tool that reads whether acts follow from others' acts. |
| CRT-069 | Removing the Duke from the governance spine for three laps changed nothing measured, so who holds a seat may not matter. | Its one-row-removed reading is taken with a seat's holder removed. |
| WLD-054 | The game's own record does not show a private scene leading to what a ruler did. | Showing that a private scene led to a ruler's act needs the removal comparison MEASURE builds. |

### AIMS (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-002** | People throw away their own aims to use up their letters. After one season more than half of what the named cast wanted is gone. The … | Named on the card: the lean question is asked of every pick after the first. |
| **CHO-018** | The same act is repeated two or three times inside one scene (one covenant up to six times in a season; interviews, lessons and … | Named on the card, which changes pack_scenes. |
| CHO-053 | Assumptions the builder made for computed people: past the first thing in a stretch, an act that spends neither budget is done only if … | The builder's assumption about what a computed person does past the first pick is in pack_scenes, which the card owns. |

### FORMS (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-009** | Computer-played rulers only ever offer homage, never peace, tribute, surrender terms or the accord, because the forms score alike and … | Named on the card: the kind of agreement or decree is no longer chosen by list order. |
| **CHO-017** | A choice between options weighs only the verb and the regard for the subject, not place, partner or size, so about half of choices are … | Named on the card: the way of doing a thing is drawn by how much each way appeals. |
| **CHO-026** | About 30 oblige candidates fill a median list of 60 and the draw chooses over instances and not over kinds of act, so anything formed … | Named on the card: what remains is that the way of an act is never chosen. |
| CHO-038 | Every band of challenge now writes, so the chooser reads it as certain and its rank moved. | Rides along: a challenge is not read as certain. |
| CHO-046 | The chooser weighs about ten acts as if they could not fail, because a failure also writes something (found, build, issue, challenge, … | Rides along: acts whose failure also writes are not weighed as if they could not fail. |
| CHO-047 | A choice passed over is one rated almost as good, so imperfect judgement does not show in play. | Drawing between ways by how much each appeals is the imperfect judgement requirement R-08 asks for. |
| CHO-052 | Which occasion a candidate act answers is the first match in the question's own order, so a change of order changes behaviour. | The card's rule that the order of a list decides nothing covers first-match occasion order, though it is not named. |
| CHO-061 | A computed act cannot declare its own operands, such as the terms or stages of a paper it draws up. | The card chooses an agreement's or decree's kind and terms for a reason, which is the missing operand. |
| CHO-062 | §F2's RANKING CANNOT DISCRIMINATE OVER MOST OF THE VERB TABLE. score(c) = Σ conviction[axis] · alignment(verb, axis) + stance + … | The card draws among ways by appeal, which addresses the ties but not the sparse alignment table. |
| **DUEL-002** | Every duel is fought until one side yields, never to first blood, because the three terms score alike and the first listed wins; first … | Named on the card: a duel is to first blood unless the wrong is grave. |
| **SEAT-024** | The King offers the accord to their own heir, and a guild member is offered one on their own creed. | Named on the card. |

### OCCUPATION (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-006** | Any single member of another faction who lives in or passes through a town makes the game read that town as occupied by their faction. … | Named on the card: occupation is read only from armed men arriving by a march. |
| **WAR-032** | An accord joins lands on paper but opens no road. After the Duchess's four territories are bound to the Crown, neither side may cross … | Named on the card: an ally's guest under an accord no longer reads as an invader and passage follows. |
| WAR-077 | Occupation and custody errors: an occupation drops out of the record while the dead lord of the occupied land has no heir holding it, … | The card owns the occupation reading; the captive-to-an-enemy-court half is met by WOUNDS. |
| WAR-079 | An occupier and a holder whose army is on the ground fight no further, and it is unsettled whether a rival seizing the town ends the … | The card owns _occupation_closes, where a rival's seizure ends an occupation. |
| WAR-085 | A raze is lawful through a commander's seat with an army present although the commander is not there. | The card owns may_ruin. |
| **WAR-112** | An army that has marched away is still read as occupying the town until it arrives elsewhere, so peace and endings can wait on it. | Named on the card: an army that marched away no longer reads as occupying. |
| **WAR-113** | Unheld land that an army arrives at cannot be seized. | Named on the card, which owns occupying_faction. |

### AGREEMENTS (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-006** | Agreements never bind. Every agreement made in the season is worth nothing the moment it is accepted. | Named on the card: an accepted agreement is in force for both. |
| BND-037 | A covenant binds the person and not the seat, and an accord lapses when its maker loses the office, so treaties live or die with … | The card owns how a covenant binds and stays in force. |
| **BND-042** | A maker's word now weighs 1.0 and cannot be given again (strongest covenant fell from 4.5 to 3.0), a covenant on a war or creed opens … | Named on the card: a renewed word counts. |
| BND-043 | Withdrawing an offer nobody answered is judged worse than breaking a weak covenant. | The card owns covenants, though the weighing of a withdrawn offer against a broken one sits in the witness step. |
| KNOW-061 | give is offered only where the writer's ledger places the addressee with them, and because accounts name their addressee, a held … | Rides along: what naming an addressee in a held account does. |
| **WAR-019** | passage_granted and war_fields judge a covenant standing without the age rule, so a covenant with no force still grants passage. | Named on the card, which owns passage_granted and the covenant strength reading. |
| WAR-084 | Accords can read differently from what was offered: the troubles reading asks today's accord about past arrivals, the offer asks who … | Accords are read the same way when offered and when in force. |

### COURT NAMED (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-006** | A case the game opens cannot name its court, so it can only end in an obligation to serve. The session calls this the missing piece … | Named on the card: a matter stores the court it waits at. |
| **CRT-015** | A docket item stores no venue, so a matter whose room has no open slot is re-slotted from the matter's place: a petition to the King … | Named on the card: the stored court stops a matter being re-slotted to the wrong judge. |
| CRT-068 | No kind of wrong chooses a different court or judge, so every case is the same case. | The kind of wrong chooses the court, where a case is opened. |
| CRT-071 | Grievances pile up with no outlet: 44 of 86 people held a dispute after two seasons (302 pairs), almost none opened a case and six … | Read after the card: how many held disputes are brought as cases. |

### HEADCOUNT (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-004** | Soldiers are taken off the fields rounded up to a whole head of 10,000 people, so 225 soldiers take 10,000 farmers, half a town; … | Named on the card: men under arms are counted together before any rounding. |
| **WAR-091** | At seed 0 two cohorts at s_001 can go short of grain when the build puts them under arms; at peace strength sites beat a town levy 4 … | Named on the card: men are counted together before rounding, so fields keep their hands. |

### OWN HUNGER (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-014** | Crowds act on a shortage heard of within the last twenty seasons, so people who are now fed riot and move house. | Named on the card: a crowd acts on hunger only if it went short this season. |
| **FOOD-005** | Starving crowds cannot complain or rise. | Named on the card: hunger is read from the crowd's own shortfall this season. |
| **FOOD-052** | Common people's hunger and danger last as long as the claim window, so one short season frees a crowd to migrate for a long time, and … | Named on the card: hunger is read for this season only and not from an old claim. |

### WAR'S HEIRS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-009** | A war stays open in the record after everyone waging it has lost their seat. | Named on the card: a war passes to whoever takes the seat or closes. |
| **WAR-114** | The same person leaves the same war over and over. | Named on the card, which owns how a war closes and who is in it. |

### EVEN SIDES (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-007** | Two identical mixed armies with the same plan are not an even fight. The side marked attacker loses about four in five. | Named on the card: two equal mixed armies are made an even fight. |

### UNIT SIZE (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-008** | Cutting an army into more units beats adding men. 3,000 spearmen in six units nearly always beat 3,000 in three; 10,400 mixed troops … | Named on the card: splitting the same men into more units no longer wins. |
| **WAR-015** | A unit breaks when broken cells hold half its men and an army when broken units hold 0.6 of its starting men, so two to one is certain … | Named on the card, which owns the two break shares. |
| **WAR-044** | Per-cell standing (support pulled several ways; ordered giving ground is not defeat; panic crossing friendly units; a general's fall … | Named on the card, which starts from the held per-cell standing branch. |
| WAR-095 | The causes were never traced for the dip at 3 to 1, the mirror match leaning to the defender and the larger-defender inversion; the … | The three untraced readings are run again as part of the card's own table. |
| **WAR-103** | A unit taken in the rear breaks having lost almost nobody. | Named on the card, which owns the stand draw. |
| **WAR-104** | Fights between equal forces often reach no result; between like units the loss band at which men break is never reached head on. | Named on the card: a unit breaks of its losses and equal lines are rarely undecided. |
| **WAR-109** | A unit routs below 80 men although a unit cannot have fewer than four cells of 50 men (200). | Named on the card: the floor of 80 men is deleted. |

### PLEA (12)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-015** | A wronged person tries to forgive before anything has happened about the wrong: in four of six seasons that opened with ill will, one … | Named on the card: a wrong cannot be forgiven before anything has happened about it. |
| **CRT-004** | "Granting" a petition punishes the person named in one kind and rewards the asker in another, and the petition does not say what the … | Named on the card: the petition says why the town is hungry and what it asks. |
| **CRT-024** | A petition goes to the nearest seat and not the nearest one that can help; a legal adviser with no powers received three of 16. | Named on the card: a petition goes to the nearest lord who can grant the thing asked. |
| **CRT-040** | Only the King can hear most requests, so they wait while the King is away or busy. | Named on the card: a matter needing a sitting is heard by whoever the King set over that land. |
| CRT-058 | Nothing gives a reason for mercy: pardon is offered, no motive exists and none happened in two seasons. | "Release this prisoner" is an ask, and a pardon is what grants it. |
| CRT-066 | With 30 people calling on one king, nobody without an office was ever heard, because the order of precedence leaves commoners last. … | Who is heard: a town's plea is not left behind every office-holder's. |
| **CRT-077** | A petition reaches no addressee's hand in computed play, so a witness's commitment from a held petition is never executed, and every … | Named on the card: the petition reaches a lord who must answer it. |
| CRT-084 | A petition learned of late in one season and answered early in the next is still remembered as ignored; one arriving after the turn is … | The card owns petition_ignored_by, which decides when a plea counts as ignored. |
| CRT-085 | A petition written to someone already dead is refused the same day, which tells the writer of the death. | The card owns the petition effect and how a petition is answered or not. |
| **FOOD-013** | A town hungry because its fields and harbours are worn out is told it has "more mouths than food". | Named on the card: hunger_cause stops calling worn fields more mouths than food. |
| **FOOD-017** | A hungry town's plea is filed and never answered. | Named on the card: a plea names its ask and is granted, refused or ignored. |
| **WLD-010** | No old quarrel, new or live, can be put on paper: a person can petition only about a shortage, a hidden deed or a refused council. | Named on the card: a quarrel can be put on paper through the list of asks. |

### RISING (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-003** | A riot that succeeds damages a building in the rioters' own town or nothing; no ruler loses a town, a post or standing. | Named on the card: a won riot shuts the lord's three doors. |
| **BND-027** | One absent person can riot alone and take a dwelling from full to nothing, and a riot against the whole realm succeeds, so a riot does … | Named on the card: what a riot does and who it takes are rewritten. |
| BND-028 | Who defies a ruler is decided by the draw: a writ prompts comply, evade or defy and construe alike, although the ten decisions said it … | The card owns refusal of an order, where who defies a ruler is decided. |
| **BND-033** | The insurgency rule has no season form past its first condition. | Named on the card: the rising gets its season form. |
| BND-047 | Defying a writ was unseen by the issuer and cost nothing. Partly answered since: a botched obedience has its own judgement cell, open … | The card gives refusing an order its cost and answer. |
| BND-052 | comply and evade / defy share the refusal kind compliance.impossible for an act refused on sequence, so a person's record cannot say … | The card owns evade / defy, where the shared refusal kind sits. |
| **CHO-003** | Several common acts (riot, oblige, conspire, tend, tie) fail four or five times in six, past the 80% limit written for failure. | Named on the card for riot's odds; the row's other verbs (oblige, conspire, tend, tie) are not reached by it. |
| **FOOD-023** | Hunger does not feed Turmoil or tension, so famine by itself causes no unrest (riots and complaints are separate, see HV3-7). | Named on the card: hunger becomes a way to unrest through refusal and riot. |
| FOOD-039 | No unrest sign concerns a settlement and none is passed on, so every person reads stability as zero at every settlement and a trade … | A town that has risen is the sign of unrest a person can read. |
| **WLD-016** | A riot put down injures the rioting common people by a whole band of health, and a riot that succeeds wears a building, which in the … | Named on the card: a riot put down no longer costs the crowd its life and building damage is deleted. |
| **WLD-032** | Troubles do not end and cannot be read off the record: no strife closes, no regime turns over, strands never conclude and the span … | Named on the card: a rising gives a trouble a beginning and an end. |

### COURT (22)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-045** | A meeting or sitting of three days cannot be begun in the last two days of a season, because its days must all fall inside one season; … | Rides along: a sitting may run across the end of a season. |
| **CRT-010** | Courts are called and sit with nothing before them. | Named on the card: a court is called only when a matter waits, and hears it that day. |
| **CRT-025** | A ruling that wins is refused, with no reason given, when the person already serves the judge's office, and the case stays open; a … | Named on the card: a winning ruling is recorded and told and a held-over motion says so. |
| **CRT-027** | A judge may call a court only over the ground where their seat stands, not over the ground they judge. The Cardinal of Justice, whose … | Named on the card: a judge may call a court over the ground they judge. |
| **CRT-031** | An accused person cannot cite papers in their own defence, and the weight of proofs reads nothing when the opponent is the actor. | An accused person may cite papers in their own defence (answered by Jordan; a card was owed). |
| **CRT-033** | A request for a council's count is heard only while the asker stands (or lives) on that council's land. | The card owns may_determine, which decides where the asker must be for a request to be heard. |
| **CRT-035** | The judge who rules on a charge also argues the case for it. | The card sets who speaks and who rules on a charge, which decides whether the judge also argues it. |
| **CRT-037** | A convened court never closes: nothing ends a sitting, and an emptied docket slot reopens, so one convening makes a standing court … | Named on the card: a ruling closes its case and the court's sittings are reworked. |
| CRT-042 | A neutral judge grants about 1 request in 12, short of the 1 in 4 target. | Read after the three court cards, not built: how often a neutral judge grants. |
| **CRT-043** | The accuser rarely gets to speak, because another judge rules first (3 of 24 seeds, against 11 on the earlier main). | The card has the bringer speak before anyone rules. |
| **CRT-050** | The King can rule twice on one request through the crown seat and the ducal seat in one sitting where the land is in their own duchy; … | A ruling closes its case on this card, so a second ruling on the same request should not be offered. |
| **CRT-051** | Only one request is heard per sitting per season, so a queue builds before the King. A failed request with more than one ballot keeps … | The card owns the sitting, docket and slot functions that limit hearings to one request. |
| **CRT-052** | COURTS/2 is half built: seize, speak and carry still do not require presence, and each needs a new reader in WorldReader (using … | Named on the card. |
| CRT-054 | A judge may cite only the case file, which proves nothing, so a hearing can be decided on empty grounds. The case file has since been … | Read after the card: the case file is now citable, so this may be moot. |
| **CRT-064** | A party on a road on the day of a sitting cannot be judged, because no bench's ground covers them, while someone in another town can … | Named on the card: the court of the place you left may rule once word reached you. |
| CRT-070 | In the hearing fixture 10 of 10 cases opened, 2 were determined and 8 dismissed, and surveil ran 1 of 8; if dismissal is the usual … | Read after the three court cards, not built: how cases end in the hearing fixture. |
| **CRT-076** | A ruling needs no sitting and a sitting does not change the ruling; convene asks for no purview over the venue and summons nobody. | The card calls courts only for a waiting matter, tells those concerned and rules at the sitting. |
| **CRT-086** | An adjourned court gets no new day. | Named on the card: an adjourned court gets a new day. |
| **CRT-088** | A convening with no venue still passes, although a past date is now refused. | The card reworks how a court is called, including the convening check for a venue. |
| CRT-111 | THE FOUR REMIT VERBS PLAN POSITION 19 MADE RESOLVABLE EXECUTE FROM HAND-BUILT ACTS, AND IN THE SHIPPED WORLDS RARELY OR NEVER -- AND … | Read after the three court cards, not built: docket and remit acts over four seasons. |
| **KNOW-052** | Speaking for your own matter turns it against you half the time or more. | Named on the card. |
| **WLD-053** | Most journeys arrive a leg late, a high share that points at the odds. | Named on the card: rides are made reliable. |

### SENTENCE (9)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-013** | Whatever the accusation, losing means becoming sworn servant of the judge's seat; no court in play jails or bans anyone, and the … | Named on the card. |
| **CRT-017** | After a duel both fighters hold a charge of wounding against the other, and may take it to court. | Named on the card. |
| **CRT-023** | People are charged with things that are not wrongs, and there are no arrests. | Named on the card. |
| **CRT-030** | A sentence to serve the judge asks nothing: the judge almost never orders the person bound. | Named on the card. |
| **CRT-036** | What a verdict does has two sources. The fold opens the arrangement row's one disposes kind at any disposing band, Partial included, … | Named on the card. |
| **CRT-039** | A court is told the newest wrong, not the worst. | Named on the card. |
| **CRT-045** | The Church first charges its own captains for winning battles. | Named on the card. |
| **CRT-059** | A judge who was only told of a capture can charge nobody, because a telling carries no hand, while two captures in one lap, where one … | Named on the card. |
| **CRT-113** | A SENTENCE AND A JOB ARE THE SAME oblige EDGE TO EVERY READER, AND _req_oblige's DESIGN NEVER CONSIDERED TELLING THEM APART. … | Named on the card. |

### ARREST (9)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-021** | Some verbs are never offered because no reason can exist yet: interrogate (there are no detainees to prompt it), a move home for a … | ARREST makes prisoners to question and does not say what amends are. Amends are PENALTIES' (part 9, proposed); until it lands that half is open. |
| **CRT-007** | A prisoner can confess to a crime they know nothing about, or only heard about. | Named on the card. |
| **CRT-014** | Arrest orders go to people who cannot arrest, or to the wanted person, so nobody is arrested, questioned or pardoned. | Named on the card. |
| **CRT-016** | Capture and arrest are not formed in play: a captor outside their seat's ground holds nobody (may_warrant), capture was offered in … | Named on the card. |
| **CRT-018** | A successful arrest only stops the prisoner travelling: they can still issue, convene, dispatch and speak as a free person, and are … | Named on the card. |
| **CRT-041** | Most warrants are refused, mainly because the judge does not command the person ordered. | Named on the card. |
| **CRT-062** | A warrant refused for want of standing leaves the judge a claim that can stop them forming determine on that person, a refused … | Named on the card. |
| **CRT-067** | Warrants were issued against the dead, the sovereign, a proposition and the issuing officer themselves (7 of 12 each). | Named on the card. |
| CRT-075 | Several conditions of the information batch's gate are unmet: construe is offered to people who agree with the terms, verbs that used … | Its custody item is built here; the rest is listed in the pull request as left. |

### MOTION (12)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-002** | A plot is talk: it writes a belief and pledges, unlocks no deed and changes nothing about hostility. | Named on the card: a ripe plot becomes a motion to take a post away. |
| **BND-011** | The same invitation is made again and again where the plotter already holds a plot about someone else or the invitee is already in. | Named on the card: the same invitation is not made again to someone already in. |
| **BND-016** | One plot a person, for ever. A plot against someone who has died still counts, and a plot once dropped can never be started again … | Named on the card: a plot ends with its target and a new one may be laid. |
| CHO-051 | A dispatch packed after a plot against the same person no longer hangs on the plot. | Rides along: a dispatch packed after a plot hangs on the plot. |
| **CRT-005** | Nobody can hear the King's own petitions or a complaint against the King, so the King can never be licensed for a levy through the … | Named on the card: a king can be called to account and petitions may name the throne. |
| **CRT-020** | Nothing his people do can cost a ruler the throne: no court reaches the King, and removal needs a motion that no character can raise. | Named on the card: a wronged member of Parliament can move to unseat the king. |
| **CRT-026** | Someone dismissed is barred for life from every post on the dismisser's land, and nobody tells them. | A dismissed person is told of the ban, and the ban ends with the tenure of whoever made it; drafted as an assumption for Jordan. |
| **CRT-038** | Church and Order officers cannot be dismissed by anyone; even the head of the Church is refused. | Named on the card: ruling A-35 is applied to the Church posts' revocation rows (the Order's officers wait). |
| CRT-060 | A ban written by revoke rides no Event, so it holds no trouble open and two instruments no longer see it: troubles end while a penalty … | A ban rides its own event, so a trouble stays open while a penalty stands. |
| CRT-061 | A Church ban on a person who then stands on barred land cannot be lifted, because Crown land is barred and no record can carry leave: … | A Church ban can be lifted wherever the banned person stands. |
| CRT-095 | The deed-of-service half of Parliament membership is not built, and the Chief Parliamentary Clerk sits under the rule although … | The card has Parliament vote on a king, so who is a member of Parliament matters there. |
| **SEAT-003** | The act a plan turns on is not on the list and nothing says why (a plot only against someone already thought ill of; the copyist's … | Named on the card: the player is told who a plot can be aimed at before joining. |

### WAR AND PEACE (20)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-007** | A leader who is attacked cannot accept a peace. The attacker can always walk away; the attacked can only be walked away from. | Named on the card: the attacked can accept a peace without having pledged to the war. |
| BND-017 | People on neither side pledge themselves to other people's wars. | The card says who may commit a power to a war, which is where outsiders pledging belongs. |
| **BND-021** | Accepting a peace only withdraws the accepter's own pledge; the war goes on until the offerer also gives theirs up. | Named on the card: an accepted peace ends the war for both at once. |
| **BND-023** | Whoever starts a war is mostly not offered a peace for it, only giving the war up; one war-declaring seat has no right to write at all. | Named on the card: leaders are prompted to make peace and can offer one. |
| **BND-025** | A peace counts as offered when the acceptance comes from someone whose side cannot be read, or from a third-faction ally, so someone … | Named on the card: the card owns peace_offered. |
| BND-026 | head() returns the newest member who joined by a drawn pledge over the head-seat holder (reproduced in Varfell), and its docstring … | The head of a power is whoever holds its head seat. |
| CRT-057 | The built realm opens in civil war, so nearly every sitting is tried under war (798, 363 and 2003 against 1, 137 and 5 in peace) and … | Peacetime courts are seen once wars are declared for a reason and can end. |
| CRT-099 | Giving a place that one holds (a cession) never happens in computed play, because no person forms such a gift. | A place can be given up as a term of peace. |
| **WAR-010** | The head of the Church can declare war and no war starts until a holder of a muster seat commits, which the computer Templars tend not … | Named on the card, which sets that a war stands once the head and someone with soldiers are both behind it. |
| **WAR-021** | A faction that is attacked often does not know of the war or cannot offer peace: on an earlier main 5 of 8 wars had nobody who both … | Named on the card: the attacked hear of the war by rider and can answer a peace. |
| **WAR-028** | War can be declared on a power with no land, an army can walk into a town or capital unopposed with nothing changing, and nothing says … | Named on the card: no war may be declared on a power with no land. |
| **WAR-029** | Starting and ending a war cost almost nothing and settle nothing. | Named on the card: a declaration names its aim and the head must consent, and a peace settles things. |
| **WAR-041** | "Declare war" is offered on rumours, plots and other statements that are not factions, and is then refused. | Named on the card: rumours and plots can no longer be declared on. |
| **WAR-055** | An accepted peace behaves like joining the war: it leaves no deed cell, the holder of the paper is still offered commit on that war, … | Named on the card, which takes over the peace branch of the commit effect. |
| **WAR-072** | A peace letter bars its reader from that war for as long as they remember it, even unasked; letting an uninvolved reader join would … | Named on the card, which owns peace_letters and lets the attacked answer a peace. |
| **WAR-106** | An army can attack another faction with no war declared. | Named on the card, which owns how war is declared and aimed. |
| **WAR-116** | The one who offered a peace does not learn of a distant acceptance until they hear of it, so the maker's side of the war stays open, … | Named on the card, which owns peace_offered. |
| **WAR-119** | Lesser holders can still be offered declare through joinable and own_referent and are refused by the fold, so clause 2 of card WAR/1 … | Named on the card, which sets who may declare. |
| **WAR-138** | No decision says who acts for a captive or dead head: under A11 nobody can declare, and it should say a captive ruler can still agree … | Named on the card: a captive ruler can still agree to a peace. |
| **WLD-005** | The realm victory is out of reach in runs because some war always stands. | Named on the card: wars end by a binding peace. |

### AFTERMATH (14)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-008** | Marches and seizures rarely move anyone: a duke's marches are prompted by unrelated matters and not by the loss of his town, and a … | Named on the card: the lord and the King are told of lost towns and arrivals and are prompted to answer. |
| **CRT-012** | One death empties all of a person's posts with a single announcement, so one missed notice loses them all. | Named on the card: a death is told to heirs, kin and sworn people, who are prompted. |
| **CRT-047** | A death closes office holds but other effects of the death are only partly built. | Named on the card: the further effects of a death are the prompts it sends out. |
| CRT-109 | A DEAD VICTIM'S DEATH CLAIM NEVER BECOMES A QUESTION, SO IN-72 DOES NOT UNBLOCK RS-23'S PETITION CONJUNCT (IN-12 step 5). … | The card makes a death prompt those it touches. |
| **KNOW-005** | A death, a defeat, a lost town or a discovered plot gives nobody a reason to act, and news of a death reaches almost nobody. | Named on the card: a death, defeat or lost town prompts those it touches. |
| **KNOW-016** | There is no prompt for a dearth, a seized seat or a lost roll, a person with no claim on a topic gets no question and cannot say they … | Named on the card: it adds the answers to these prompts. |
| **WAR-002** | The lord of an invaded land does not hear that an enemy entered or took his town unless someone there tells him. | Named on the card: a fallen or entered town's lord is told by rider. |
| **WAR-017** | Both sides are told the field was "won", the loser is not told of the loss, wound or duel winner, and a lord is not told their town … | Named on the card: the beaten are told they lost and the lord is told the town has fallen. |
| **WAR-030** | War has no shape: the attacker walks in, the loser neither rallies nor offers peace, the same towns are fought over, and a conquest … | Named on the card: the beaten and the lord are told and each has something to do about it. |
| WAR-073 | A field fought by levies opens no strand for their faction because crowds have no faction, so war does not raise tension between the … | A field fought by levies is counted for the house that fielded them, so war raises tension between the sides. |
| **WAR-087** | A fought field's loser shows no change of regard toward the victor: the counter reads a stance write, the loser's write is labelled … | Named on the card: the loser's grudge is toward the victor. |
| WAR-100 | Razing ends the place and nothing around it (those who stood in it are left placeless), only the razer witnesses it, and no computed … | The card owns who hears of rung.razed, though it does not address the placeless or who chooses to raze. |
| WAR-130 | A KILLING TURNS NOBODY TOWARD THE KILLER'S FACTION IN COMPUTED PLAY, SO IN-70'S EXIT ATTENTION CONJUNCT IS NOT MET IN THE REALM (it … | The card tells kin and sworn people of a death and prompts them against the doer. |
| **WAR-135** | A LOST FIELD PLANTS THE LOSER'S GRUDGE TOWARD THE WINNING FACTION, NOT THE VICTOR (premise-check, regard). _eff_march writes a stance … | Named on the card: the grudge falls on the victor and not only the victor's house. |

### NEWS (10)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-024 | A pledge sworn by letter to a lord in another town does not reach them unless they hear of it another way. | The card owns loop/post.py, so a pledge sent by letter can reach the lord it names. |
| CHO-054 | A letter whose reader has died comes back, and the writer learns that it lapsed but not why (H-2340). | The card sends word of a letter's outcome back to the writer. |
| **CRT-001** | Most people, often the appointer, miss the news that a post is empty, because the bystander notice draw is applied to news that is … | Named on the card: emptied-seat news travels by rider and is not rolled for. |
| KNOW-017 | A natural recovery with no act behind it is put through the notice draw like a covert deed, so a tender can go on believing a healed … | NEWS owns notice.py, where a recovery is wrongly drawn for. |
| **KNOW-021** | Public news (offices, oaths, war) is known everywhere at once, so strangers hear of a revocation or a seat taken before the person … | Named on the card: public news travels by rider. |
| **KNOW-027** | Every office holder is out of reach of a passing word since M.D9, so a word to one takes a meeting and tellings fell from 110, 111 and … | Named on the card: a word in passing reaches anyone not above you. |
| **KNOW-054** | Seeded claims about who holds a seat skip the draw for who has heard, so everyone knows at the start. | Named on the card: who knows of public news at what time. |
| KNOW-063 | The holder of a paper who withstood its seizure still has to draw to notice the attempt, so a person can fail to know someone tried to … | NEWS owns notice.py, where the victim's draw is taken. |
| KNOW-065 | A won argument's change of pursuit is reported to people who were not there. | NEWS takes pursuit.moved out of the public news list. |
| **SEAT-008** | A "ran" row quotes the log's outcome and degree without checking that word of it reached the player. | Named on the card. |

### LEVY (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-005** | Balance is untuned: training and forging are among the commonest acts, and no levy was granted in a first season for want of a … | Named on the card: a lord can levy from their own land and is told why when they cannot. |
| **CRT-009** | No levy is ever taken. Every lord who tries needs a council's leave and no council sits. | Named on the card: a lord can take grain from their own towns and is told why when they cannot. |
| **CRT-032** | A successor cannot use the leave to levy that was granted to the previous holder of the post. | Named on the card: leave given to the seat serves a successor. |
| **FOOD-018** | A levy asks every larder for the whole shortfall, is not netted against newer news and the old shortfall claim does not expire, so … | Named on the card: a levy is netted against newer news and what others took. |
| **FOOD-030** | A licensed levy almost never succeeds. Levies made on a council's resolution numbered 3, 2 and 0 over three seeds and the town … | Named on the card: the requisition row and its stake are the card's. |
| FOOD-041 | A treasury is one pot per place and not per faction, so seats of different factions draw into the same stores. | LEVY owns _eff_requisition and seat_treasury, though the card does not promise one treasury per faction. |
| **FOOD-066** | No decision says how a lord gets grain: taking needs a council's leave and no council sits, and a lord's store only runs down (the … | Named on the card. |
| **WAR-132** | WHETHER A LEVIED TREASURY PROVISIONS A SEASON FIELD. requisition moves stores into the seat's treasury (the rung of Act.via's office) … | Named on the card, which owns requisition and the seat treasury. |

### SUPPLY (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-036** | An empty treasury costs a lord nothing in war: an army fields the same men with stores full or empty, and an unfed army abroad is only … | Named on the card: an army abroad eats from its lord's stores and hungry men go home. |
| **WAR-096** | Tolls and lasting laws are not built, and a village whose people are called up loses no work, so an army costs nothing to keep. A-F3 … | SUPPLY builds the cost of an army and nothing else of this row. Lasting laws are LAWS' (part 9, proposed); tolls wait on TRADE's money and are not in v19. |
| **WAR-124** | Field troops are capped by the treasury, so raising unit weights above about 8 does nothing: a setting that looks live and is not. … | Named on the card, which deletes the treasury cap on field provisioning. |

### FIELDS (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-002** | With nobody acting, the realm grows less food than it eats: towns go hungry from season 5 and the number of common people keeps … | Named on the card: worked land keeps itself and the yield is found again so the realm holds steady. |
| **FOOD-003** | Fields and harbours wear out and are hardly ever repaired: the common people have no repair act, and named people seldom stand where … | Named on the card: townspeople may restore fields and harbours and wear follows missing hands. |
| **FOOD-006** | A storm lowers a harbour by one band, and the bands are so uneven that the second storm takes 700 of the 1,000 (799 to 99) and a third … | Named on the card: a storm takes a share of what the harbour has. |
| **FOOD-009** | Crowds of common people start at two heads, so a hungry town stays the same size and then its people vanish at once, and a crowd of … | Named on the card: growth and crowd loss are the card's matter steps, with larger towns carried by LAST WORD. |
| **FOOD-011** | Hunger feeds on itself: working hands count by health, so a hungry town brings in less and stays hungry; once the store was empty it … | Named on the card: mending and a found harvest yield break the hunger spiral. |
| **FOOD-015** | A lord can order grain sent but cannot order a harbour or field mended, although a mend order exists. | Named on the card: the order to mend is offered. |
| **FOOD-016** | The state of a church, school, smithy or house changes nothing for its people, yet churches get the most repairs. | Named on the card: nothing asks for repair unless its condition changes something. |
| FOOD-022 | Work never puts anything into a store, although the word promises it, and labour succeeds about one time in four. | Work that mends is counted where FIELDS adds the townspeople's mending; the odds of labour are read with it. |
| **FOOD-026** | A town of two population units cannot shrink and dies whole (53 of 54 are of two), so the ruling that hunger interacts with cohort … | Named on the card: its note on crowd size says larger towns are carried by LAST WORD. |
| FOOD-035 | Grain on the public rungs stayed at 1,500 to 2,100 while towns starved (starving towns by season with nobody acting 0, 5, 17, 30, 28, … | Read in the peaceful control: grain no longer sits on public stores while towns starve. |
| FOOD-042 | The opening stock ignores hands, so a treasury such as T9's can start with no grain. | FIELDS owns yield by hands and the harvest number that seed_stores should agree with. |

### MATERIALS (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-008** | Smiths have no ore: no workshop stands where ore and timber are kept, so making arms could not work even if it were switched on. | Named on the card. |
| **FOOD-019** | Craft would not be chosen even with ore and staff: it scores nothing on every axis, no occasion answers it, a smithy is offered coin … | Named on the card. |
| **FOOD-027** | Most goods do nothing: ore and timber pile up, there is no coin, making goods is switched off, and a player is not offered a weapon. | Named on the card. |
| **FOOD-032** | Ground added for hunting or mining shares the same hands, so ore and timber output halve and salt falls by a quarter; adding content … | Overtaken by the ruling: nothing is mined or counted, so added ground no longer shares hands. |

### TOWN WALLS (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-003** | A ruler standing at a duchy gathers nobody, so every march he orders is refused. | Named on the card, which owns march_origin so a ruler at a duchy can gather men. |
| **WAR-004** | Most held towns have nobody to defend them and none has soldiers, so an army walks past walls at full strength. | Named on the card: every held town is defended by its own people on its own walls. |
| **WAR-011** | A march refused the moment it is given still uses up the province's one march of the season. | Named on the card: a march refused when given no longer uses up the province's one march. |
| **WAR-012** | With a guard or army present every named person fields as a thousand soldiers; without one they fight person by person, so one guard … | Named on the card: the thousand-man unit per person of name is deleted where either side has soldiers. |
| **WAR-014** | A fight between named people ignores walls, morale, ground and standing orders, so two people can take a walled capital. | Named on the card: a person of name is one fighter, so two people cannot take a walled capital. |
| **WAR-024** | Raising an army is the worse choice, since a few nobles cost nothing, meet no defenders in most towns and never die. | Named on the card: taking a town needs an army, so a few nobles alone no longer serve. |
| WAR-040 | The one march a season into a province is shared by all sides, so the lord cannot march into his own province after an enemy has. | The card owns marches_into, the one-march-a-season count this row is about. |
| **WAR-063** | A lord's guard counts when the lord attacks, but not when the lord is attacked. The guard and the townspeople belong to no faction. | Named on the card, which owns who defends, including the guard and townspeople. |

### RESERVES (6)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-054** | No computer commander chooses anything once a battle starts. | Named on the card: every commander chooses at each lull. |
| **WAR-056** | The believed odds of a field are sampled on one random stream handed to every sample (twelve samples agreed eleven times), so the odds … | Named on the card: field estimate samples no longer share one stream of chance. |
| **WAR-070** | A rear or reserve post takes a melee unit out of the fight. | Named on the card: reserves can be sent in, so the post no longer removes a unit for good. |
| **WAR-074** | The marshal's fall-back order seldom changes a battle: at 0.75 it changed 1 of 8 attacker and 0 of 8 defender fields because units … | Named on the card: the fall-back order must change at least one battle in ten. |
| **WAR-075** | The marshal's battle order can hardly be given by the side that attacks: only realm-wide seats may order it on a town outside their … | Named on the card: commanders give their orders at each lull. |
| WAR-098 | A leader's quality showed no observed effect on a field, so choosing a general may not matter. | Read again once commanders choose at a lull: a leader's quality should then show. |

### ARMIES (12)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CHO-020 | The prompts for seize (a warranted paper heard of) and for the army acts (an own army paper, a known front to marshal, a siege to … | The army acts and seizure gain the prompts that make them chosen. |
| **WAR-001** | Much of a faction's recorded army is never fielded because it is not in a unit. | Named on the card. |
| **WAR-005** | Most factions start with no army, and many armies that exist have no men in any unit, because each opening order is still rolled. | Named on the card. |
| **WAR-031** | The Löwenritter have a commander and nothing to raise, so they never field an army. | Named on the card. |
| **WAR-065** | No season field reaches the ruled 5,000 to 10,000 typical battle. | Named on the card. |
| WAR-071 | An army is treated as taking orders from its holder with no faction check, although army verbs do check faction; addressing a unit as … | Rides along: an army takes orders only from its own house. |
| WAR-089 | Army work rows were never built: levy, organising, capture, restoring works, a siege draw, depositing defender strength and a posture … | Levying and organising an army are built here; capture is WOUNDS'; besieging is turned on by SWITCHES. |
| WAR-090 | The six army verbs have no alignment cells so deliberation never picks them, and armies mustered at build are preset acts with no … | The army acts gain reasons to be chosen once armies are written into the world. |
| **WAR-092** | A side with no army record fields its whole muster, so an organised peacetime army is smaller than the unorganised line it replaces. | Named on the card. |
| **WAR-121** | The Crown's muster is a single 43,300-man levy unit, which already crashed one world. | Named on the card. |
| WAR-122 | War numbers were drafted and never swept: entry-draw levels and obstacle, march_grievance_regard -5.0, aftermath and doctrine shares, … | The drafted war values are listed on the card for Jordan to correct. |
| **WAR-137** | The Church can call for a war and cannot start one, having no soldiers; no decision lets it raise men in its own province as any lord … | Named on the card. |

### TAKEN TOWN (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-018** | B23.02 ships with no seat on holder_of_rung, so seizing a place never closes the seats on it (re-rowing the council seats removed the … | Named on the card. |
| **WAR-039** | The Löwenritter march into towns and can never take one, because their commander's seat has no power to seize. | Named on the card. |
| **WAR-064** | A won field does not hand over the town; a separate seize act by a holder of the issue power is needed, and in the audit's runs only … | Named on the card. |

### ROAD AND HOME (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-016** | A march takes every member of the faction in the town, the King's household included, without asking; the player vanishes onto a road … | Named on the card: a march takes only those who serve in it and asks everyone else. |
| **WAR-037** | When two hostile armies meet on a road, the side that was declared on goes home whatever its size, and no battle is fought on the road. | Named on the card: hostile armies meeting on a road fight there unless one chooses to turn back. |
| **WAR-053** | The beaten usually stay in the town they lost. | Named on the card: a beaten army goes home, or to the nearest town its side holds. |
| WAR-057 | A march whose commander dies on the road is not fought, and a siege bars the commander from every other act while it stands. | A march whose commander dies on the road passes to the next officer or goes home; besieging is turned on by SWITCHES. |
| **WAR-088** | A beaten side cannot retreat onto its own territory, since only a march places anyone at a territory. | Named on the card, which owns where a beaten army goes. |
| **WAR-097** | Two leaders may be able to muster the same people. (The other half, one band marching to six towns in a round, is overtaken by marches … | Named on the card, which owns who sets out on a march. |
| **WAR-099** | After a field only defenders the attacker could muster retreat, so a rival who was beaten can stay on the ground. | Named on the card: a beaten army goes home the same day. |

### WOUNDS (24)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-008** | Captives are sent to the enemy's own court. A rebel officer who takes a loyalist prisoner hands them to the King. | Named on the card: the beaten are held by the winner's side and not sent to an enemy court. |
| CRT-083 | Resisting arrest involves no violence: it is a lost roll on standing. | The card covers what happens to someone beaten down in an arrest, including a rare death. |
| CRT-092 | Custody edge cases: a captor who has died still holds a trouble open, two captors after one person in one round both fight, and a … | The card owns capture and custody, where these edge cases sit. |
| **DUEL-001** | A duel that nobody dies in can lower a person's highest possible health for life (to 799, 499 or 99 of 1,000); neither rest nor … | Named on the card: a duel on agreed terms never leaves anyone near death or marked for life. |
| DUEL-007 | A person of high rank is much harder to heal, even by their own hand. | Rides along: rank no longer makes a person harder to heal. |
| DUEL-008 | A person at or under the lowest body band is offered no contest they would start, so a badly wounded person cannot strike back at an … | The card decides that someone near death keeps to bed with no fight or duel, and owns the wound states. |
| DUEL-011 | Duels: the better fighter almost always wins, and "until one yields" leaves the loser near death. | The card applies ruling A2: a duel not to the death leaves nobody near death. |
| **DUEL-012** | Being cut down costs little: people near death plot, forge and fight within days. | Named on the card: near death you keep to your bed. |
| **DUEL-014** | A named person mends 50 a season against 10 for crowds, and mending from near death takes nearly twenty seasons while the person still … | Named on the card: a wound mends one step each whole season. |
| **DUEL-015** | A wounded person can accept a new duel the next day and can conspire with the opponent in the same meeting, since the fight is fought … | Named on the card: the near death cannot duel. |
| DUEL-020 | The fight verb was never offered in a computed season, because no violence context (war, crime, duel or defence) ever arose in the … | The card owns the context lines for crime, defence and seizing a person, which decide when violence can arise. |
| DUEL-022 | A lasting mark touches no roll: a person maimed for life fights as well as ever but does fewer things. | The card owns the lasting mark, which now comes only once and only from a fight to the death. |
| FOOD-061 | A BODY ONLY FALLS, SO RECOVERY IS SILENT: r2 04_MATTER_AND_WORKS.md MW-11 (test_an_upward_body_band_crossing_emits) IS RED, FOR TWO … | WOUNDS owns the body pass, where recovery is applied and can be told. |
| FOOD-062 | A STARVING COHORT RESTORES ITS BODY WHOLE BY RESTING, WITH NO FOOD EATEN (premise-check, larder). After a season in which every home … | WOUNDS owns the body pass that lets a starving crowd mend by resting. |
| FOOD-063 | BODY LOSS FROM HUNGER SCALES WITH THE COHORT'S HEADCOUNT (premise-check, larder). The loss is body_step times the units short, and a … | WOUNDS owns the body pass in loop/matter.py, though the card speaks of wounds rather than hunger loss by headcount. |
| KNOW-037 | A spell's fall carries no observed body value, so after a mend in the same stretch witnesses keep believing the higher health and act … | WOUNDS owns the body pass whose mend should be what witnesses see. |
| **WAR-013** | Losing a fight between named people can leave a character at 1 of 1,000 condition. | Named on the card, which replaces lost condition with wound steps and owns what a lost field does to leaders. |
| **WAR-038** | The beaten are never taken prisoner; captured men are counted and then lost to everyone. | Named on the card: those of the beaten who fail to get away are held prisoner. |
| **WAR-042** | A badly wounded leader fields as fully as a sound one beside soldiers. | Named on the card: a badly hurt person cannot march or fight as if sound. |
| **WAR-043** | Nobody of name ever dies in a war. | Named on the card, which keeps that battle never kills the named (A2) and adds capture instead. |
| **WAR-086** | A beaten commander is never hurt; casualties and grudges fall on the cohorts at home. | Named on the card, which owns what a lost field does to its leaders. |
| **WAR-118** | Capture is offered and never attempted in play, so its change is unexercised; capture picks the nearest able seat with no faction … | Named on the card, which owns _eff_capture and custody. |
| WAR-127 | What a lost field costs a person's health is an assumed value, and whether the losses of a battle ever return is still open. | The card sets what a lost field does to a person's health; the return of battle losses stays open. |
| WLD-037 | A spell of illness does not read Endurance or the wound band, so a strong or a wounded person falls ill like anyone. | Rides along: illness reads Endurance and the wound. |

### SUCCESSION (10)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-002** | A dead person's lands are never offered to the heir; a ruler's widow can take the crown and none of the provinces. | Named on the card: a dead holder's lands go with the seat, family first. |
| **CRT-003** | Only 5 of the named people have a family tie, so when a house head dies the house's lands usually have no heir and leave the faction. | SUCCESSION settles heirless houses only and writes no family tie. The ties are written by CAST (part 9, proposed); until it lands this row is open. |
| **CRT-011** | A refused or resisted appointment reads to the appointer as news that somebody took the post, so an empty post stops being offered. | Named on the card: a refused appointment no longer reads as a post filled. |
| **CRT-034** | The Queen's title can be given to a duke; the ruling that the Queen is widow regent is not built. | Named on the card: the Queen's title is the widow regent's. |
| CRT-048 | An office question does not make dismissal or appointment happen in the built realm. | News of an empty seat prompts whoever may fill it. |
| **CRT-055** | A king who abdicates is handed the heir's title by the Prince and claims the throne again (a test was changed to admit it). | Named on the card: a king who abdicates must not claim the throne again. |
| **CRT-056** | Succession limits left by the heir repair: an heir who wins a different seat during a short term lays the title down and cannot claim … | Named on the card: the succession function's repeat claims are settled there. |
| **CRT-063** | A failed appointment to an empty seat is logged as resisted (5 of 20), although an empty seat does not resist, so the log and the news … | Named on the card: the appointment effect and the news of an empty seat are reworked. |
| CRT-082 | Two foreign posts can never be refilled once empty. | Rides along: the two foreign posts can be filled again. |
| **CRT-087** | heir_of cannot tell a release from a death in the same tick, and the claim audience's last-resident arm misses a dead holder. | Named on the card: the card owns heir_of. |

### JOINING (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-005** | "Pledge to this faction" is offered to outsiders and always fails, for a player too. | Named on the card: you join a house by asking its head. |
| BND-046 | Kin are disowned with no reason (4 of 20 releases); the design asked for a held wrong first and it was not found built. | Rides along: kin are disowned only over a held wrong. |
| **BND-051** | The founder of a party does not belong to it. | Named on the card: joining and membership are rebuilt, including the founder's. |
| **CRT-022** | Offices pile onto one person. | Named on the card: empty posts can be filled by raising someone new, and newcomers' share of posts is watched. |
| **WLD-019** | The named cast only shrinks; nobody new ever joins. | Named on the card: an empty post can be filled by raising someone from the people. |
| WLD-055 | Names for people individuated in play are assumptions from memory (150 given and 100 family names), Einhir family names are place … | JOINING raises new people with names, which is where these name lists are drawn. |
| **WLD-056** | Nothing stops two minted people drawing the same full name, and at shipped weights the Altonian list is never drawn at build. | Named on the card: it owns _individuate, where newcomers are named. |

### OWN DEED (22)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-008** | Losing leaves no mark. People who lose an argument, are lied to, or are turned down for an agreement feel exactly as before about the … | Named on the card: losing leaves a mark on what the loser thinks of the winner. |
| **BND-018** | Turning down an invitation counts as joining the cause. Someone who refuses an oath is read as active for the Restoration. | Named on the card: a refusal no longer counts as joining. |
| **BND-030** | Being refused friendship makes you like the refuser more. | Named on the card: a deed is credited to whoever did it. |
| BND-032 | For most deeds the one wronged feels no more than a bystander, and kindness earns little. | A regard row: how much the wronged party feels a deed compared with a bystander. |
| BND-040 | The readers of live ties used by obedience and negotiation were flagged for Jordan and the regard term shipped as a hash mover against … | A dead or broken tie no longer counts. |
| BND-041 | A held grudge adds its weighed size to the obstacle against dropping it, and a stance can reach 25, which can fill the obstacle, so … | A regard row: a strong grudge can make forgiveness impossible. |
| BND-045 | Forgiving mostly fails: at control 14 of 20 planted draws fail because the person forgiven counts as opposition under the generic rule … | A regard row: forgiveness mostly fails because the forgiven counts as opposition. |
| BND-054 | Forgiveness limits: the same wrong done again by one person counts once, a grudge and an unrelated wrong count as the larger and not … | A regard row: how repeated wrongs and forgiveness are counted. |
| BND-055 | A writ with no issuer stamp leaves the addressee unable to regard who ordered them. #778 now reads regard toward the seat's holder, … | A regard row: whom the addressee holds responsible for an order. |
| BND-058 | Regard for lapsed dues never fires and the grudge of a wounded survivor is not built. | A regard row: the survivor's grudge and the feeling over lapsed dues. |
| BND-059 | A personal tie stacks on an office goal's regard and can silently switch off an arrest. | A regard row: a personal tie stacking on an office goal's regard. |
| CHO-019 | Most verbs (62 of 75 when measured, 60 of 75 now) declare no liking sign, and the loader then assumes that liking a subject draws the … | An act declares whether liking its subject draws it or not; the loader assumes nothing. |
| **CRT-028** | The King spends the season on appointments and orders that cannot be carried out. They appoint to posts already filled and command the … | Named on the card: the ruler's choice of whom to appoint is rescored. |
| CRT-091 | A failed impeachment's cost reaches regard only through regard_parts, so it may change nobody's choices. | The card owns regard_parts and the judging of a lost contest. |
| CRT-108 | A PERSON'S REGARD FOR ANOTHER DOES NOT DECIDE WHAT THEY WILL SAY OR GIVE TO THEM (premise-check, conversation and regard). tell's … | A question of what regard does, which goes with the card that owns regard. |
| CRT-115 | A GRUDGE LOWERS petition AND open_case AGAINST THEIR OBJECT, WHILE IT RAISES CONTESTED ACTS AGAINST THEIR SUBJECT (premise-check, … | The card requires that a grudge never makes a hostile act against its object less likely. |
| CRT-117 | FORGIVE IS PRICED BY THE GRUDGE IT REMOVES, SO IT RANKS NEAR LAST (premise-check, regard). forgive scores (1 + gain) times the regard, … | A regard row: how forgiving is weighed against the grudge it removes. |
| CRT-119 | WHETHER WHAT IS DONE TO A MAN DECIDES WHAT HE THINKS OF WHO DID IT -- deed_counterparty (B10.20; U5a_CHAR_owed_amendments §4, … | The card decides what a deed makes its target think of the doer. |
| CRT-122 | WHAT A FAILED IMPEACHMENT COSTS THE ONE WHO MADE IT: a failed impeachment costs the impeacher in the room: RULED by Jordan, the judges … | The card makes losing a contest leave a mark, which is where the ruled cost of a failed impeachment belongs. |
| KNOW-056 | A seen claim inferred from two Events is not stamped as the holder's own act, so a person may misread their own deed; a test avoids it … | A person misreading their own deed is what OWN DEED's attribution of deeds mends. |
| **SEAT-002** | The King gives posts and provinces to leaders of rival houses, even ones at war with him, because nothing about war, faction or … | Named on the card: a ruler fills posts from their own people first. |
| WAR-134 | NO ACT RAISES ANOTHER PERSON'S REGARD, AND A GIFT MOVES IT BY HUNDREDTHS FOR EVERYONE WHO SAW (premise-check, regard). Stored stance … | A kindness or gift is credited to its giver and raises what the receiver thinks of them. |

### WANTS (15)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-013** | The strongest feelings are written when the world is built (stances toward a few faction targets), and a wrong or kindness done in … | Named on the card: each person's own want weighs against the strong built-in stances. |
| **CHO-012** | A person's or faction's goal almost never shows in the act they pick. | Named on the card: own wants are about real people or places, can be met or lost and weigh in the choice. |
| **CHO-013** | A person's own want can never be met or lost and carries almost no weight, so it rarely changes what they do. | Named on the card: own wants are about real people or places, can be met or lost and weigh in the choice. |
| **CHO-015** | About a fifth to a quarter of the verbs (21 of 75) have no conviction alignment cell on any axis, among them surrender, pardon, raze, … | Every act has a conviction cell, so a person's nature can show in any choice (requirement R-06 asks for it); the cells are content for Jordan to correct. |
| **CHO-032** | An earlier question starves the grievance aim, so the per-world grievance changes no act; whether an old grievance should outrank … | Named on the card: a person's own want takes the first turn of their season. |
| CHO-041 | Stance was the largest term in about 80% of first picks and pursuit in 13%, so a person's nature barely shows in what they do (near … | The card changes how much own wants weigh against stance, though not pursuit weight itself. |
| CHO-059 | The weight of full regard in a choice, the weight of primary pursuits and how surely a scruple stops a person are settings at control … | The weight of pursuits is set where the weight of a person's own want is set. |
| CRT-103 | AMBITION ENTERS THE DECISION LAYER AS A SWITCH AND NOT AS A WEIGHT (premise-check, Proceedings, slice S6). A person's ambition is a … | Ambition is a want with a weight, not a switch. |
| **WLD-001** | Playing Duke Magnus Vaynard in "live one life" mode is won before the first turn, and most named people have no aim that can be met. | Named on the card: an aim counts only if it became true during play. |
| **WLD-004** | House Varfell's founding goal is to win the Southernmost, and nobody in the world has ever heard of it. | Every want is about a person or place its holder has heard of; Varfell's founding goal is a place its people know. |
| **WLD-008** | The wants of all 46 named people are the text of software test requirements and not aims of their own, so characters have no motive a … | Named on the card: every named person gets a want about a real person or place. |
| **WLD-011** | A faction goal's dislike passes to people only through loyalty to the faction, so a private wrong can plant a memory and an aim but no … | Named on the card: seed_goals gives a card's goal its dislike of the office holder. |
| **WLD-039** | Ruled Restoration figures Solberg, Erikssen and Katri Voss (R-75) are in neither the registry nor the game. | The three ruled Restoration figures are added to the cast. |
| WLD-040 | The Praefectures aim has no seat, built or planned, so the person's aim cannot be acted on. | WANTS makes every aim point at a real person or place, which an aim with no seat fails. |
| WLD-068 | The last stage of ARC-47 never counted an ambition as met, and the manner rows in npc_registry.yaml are unread, so authored arcs … | WANTS owns when an aim counts as met (aim_state), though the unread manner rows go beyond it. |

### WORDS (18)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-012** | "Your decree was ignored" is the writer's own failed roll, shown the day of writing before anyone has read it. | Named on the card: what was said reads true about who failed at what. |
| CHO-027 | The motive shown is often not the motive, since the die settled the choice and nothing says so. | The card records the term that decided each choice, which is where a chance-settled motive can be shown. |
| CRT-104 | A SOCIAL CONTEST'S EVENT RECORDS THE BAND AND THE ACT BUT NOT THE MARGIN, THE POOL, THE OBSTACLE OR WHICH INPUT MATTERED … | The record of a contest says by how much and what mattered. |
| FOOD-049 | A repaired site still heard as worn keeps offering a restore that is refused; adding a worn claim made other acts on the site cite the … | WORDS owns _opening_of, which makes later acts cite the wearing as their cause. |
| FOOD-056 | Hunger can be prompted by the season's last store change (harvest or spoilage) and not by the shortfall, so the cause shown is wrong. | The cause shown for a hunger prompt is wrong, and WORDS owns looking up what prompted an act. |
| **KNOW-010** | People swear by and argue about entries in the game's own log. | Named on the card: what people swear by and argue about is made readable. |
| KNOW-060 | A person who has only heard of another faction's head seat reads that holder as the current era, so the player's line about whose … | It is about which ruler's name is read as the current reign. |
| **SEAT-004** | The record cannot be read as a story: programme names for events, no reason in words, a capital's fall no larger than a failed lesson. | Named on WORDS for the record half and on PAGE for the list half. |
| **SEAT-009** | Nothing records why a person chose an act, so the player cannot be told why. The unused score_parts code was deleted and the need was … | Named on the card. |
| WAR-129 | THE LOG CANNOT SHOW THAT A DECISION USED A CLAIM (premise-check, whole subject). Act carries a reads field, and it is empty for every … | The card has an act record what prompted it and why it was chosen. |
| **WLD-003** | Speech has no content: a claim is a person and a kind of event, so the King's decree to Baralta reads "Yrsa Vossen failed to forgive", … | Named on the card: a claim says who did what to whom and where. |
| **WLD-007** | The chronicle picks its story by the rarest kind of event, not by what led to what. | Named on the card: the chronicle follows what led to what. |
| **WLD-013** | The chronicle gives one line over four seasons, with a blank place name and raw ids. | Named on the card: no blanks or raw ids in the chronicle. |
| **WLD-021** | An act's prompt is looked up by the occasion's class and not its name, so an arrest or dispatch can name an unrelated prompt or none … | Named on the card: the prompt is looked up by the occasion's name. |
| WLD-022 | The form of rule has no record, so a change of constitution cuts no regime, and a dead holder's turns in office are missed, so the … | The record of who ruled and when is what can be read about a reign, though no card adds a record of the form of rule. |
| **WLD-031** | Narrative readers are not built: overlap classes G1 to G4 print as not built or no reader, journal and case_thread have only test … | Named on the card: the log is to be read back as a story. |
| **WLD-034** | No act names the card that provoked it, so the player cannot see why towns rioted or moved after a storm. | Named on the card: an act records what prompted it. |
| WLD-063 | The game reads only one proposition per person, gives a document's holder no content claim and loads no place names or descriptions. | WORDS owns place names, descriptions and, with part 9, the names of posts. A holder's knowledge of a paper is HELD PAPERS' (part 9, proposed). |

### DRAW (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WLD-012** | Cards are drawn place first, so one that can fall in 14 harbours drowns one that can fall in one office, and every family with … | Named on the card: the card is drawn before its place. |
| **WLD-025** | Cards can fall on foreign ground (the Schoenland harbour, Altonia's land), using one of the season's three where nobody in the realm … | Named on the card: foreign ground is left out of the places a card can fall. |

### FIRST QUARRELS (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WLD-062** | The old-grievances card was never measured over two seasons, and telling is the only route from it. | Named on the card. |

### REFUSALS (12)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-036** | A person turned down forgets it: declined gifts, oaths, duties and plot invitations are outside the chooser's refusal memory across … | Named on the card. |
| **CHO-011** | The sheet shows a 100% chance for moving house and for founding, and both often fail; the refusal gives no reason (seen for "found the … | Named on the card. |
| **CHO-035** | A refused act hung on another act's band that fails its own precondition is not closed, and claims stamped at boot can reopen a barred … | Named on the card. |
| **KNOW-014** | A person repeats in a later season what they did before, because only refusals are remembered across seasons. | Named on the card. |
| **SEAT-005** | A refusal is an event name with no reason, and the list of letters sent still says "no word" about news the player's own character … | Named on the card. |
| SEAT-014 | An act the rules could never allow still reads as lost or resisted, a declaration is not covered by the refusal rule, and an … | Mostly gone in the code; what is left, a refusal at the gate read as a lost roll, rides here. |
| **WAR-020** | The engine-wide rule that a refused act stays closed until news means a computer commander whose ledger says nothing is off doctrine … | Named on the card. |
| **WAR-033** | Officers try to post soldiers and are refused without a reason. | Named on the card. |
| **WAR-094** | In forced runs disband_unit, discharge_troops and order_unit were refused although every clause printed in the refusal read true, so … | Named on the card. |
| **WAR-107** | A march refused for the season's limit tells the player no reason. | Named on the card. |
| **WAR-115** | Two drill orders in three are refused, some with no recorded reason. | Named on the card. |
| **WLD-052** | Many other journeys are blocked too. | Named on the card. |

### WAITING (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **SEAT-011** | The seated King is asked many questions none of which is a decision, and is not told their own family is plotting around them (only … | Named on the card. |

### OFFERS (19)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-004** | Offers of friendship, service and conspiracy mostly go to people who are not there or to guard companies, are refused, and are … | Named on the card: offers to absent people are dropped and hopeless acts folded away. |
| **BND-057** | A relative also held by another tie is withheld from offers whole (an assumption). | The card owns what is offered or withheld, including a relative held by another tie. |
| **CHO-001** | Most attempts to question, befriend or teach someone are turned away, mostly because the person is not there. | Named on the card: people the character believes elsewhere are dropped from the list. |
| **CHO-009** | Trusted service is offered only to people who cannot take it. | The card's opening_set work drops acts aimed at people who are absent, though the offer to a guard company needs its own condition. |
| **CHO-016** | People are offered acts that cannot work and repeat them: a move to the town they already stand in, a migration barred by two sworn … | Named on the card: acts ruled out by belief are folded away. |
| **CHO-055** | Offer preferences are unfinished: a town fed from the rung above is still withheld a tend the fold would admit, tell was held back … | The card reworks what is offered and withheld in options.py. |
| **CRT-021** | People keep trying to swear service to their own post or to empty ones. | The list folds away acts the character believes cannot work, such as swearing to their own or an empty post. |
| CRT-112 | migrate IS RESOLVABLE AND EXECUTES ONLY FROM HAND-BUILT ACTS -- in the shipped worlds it is formed wherever move is and refused every … | Read after the card: whether migration is still refused every time. |
| CRT-123 | give OF A WRIT IS OFFERED TO ADDRESSEES WHO ARE NOT WHERE THE ISSUER IS (premise-check, orders). In realm seed 0, 41 of 42 attempted … | Mostly gone in the code; what is left, a writ offered to someone never heard of, rides here. |
| **DUEL-023** | People try to strike, or take up a challenge from, someone who is not there. | The card stops offering people the character's newest word puts elsewhere. |
| **FOOD-043** | A hungry town crowd is offered rest that it is always refused. | Named on the card: a rest that will always be refused is no longer offered. |
| FOOD-060 | ACTS ARE OFFERED, RELEASED AND PAID FOR THAT THE FOLD REFUSES EVERY TIME (premise-check, decision making). opening_set forms a … | Read after the card: which acts are still refused every time, over three worlds. |
| **FOOD-065** | THE DECISION LAYER'S move GOES, ALMOST ALWAYS, TO WHERE THE MOVER ALREADY IS (premise-check, exploration). Realm seed 0, two seasons: … | OFFERS owns the requires row of move, where a move to where one already stands should be left off the list. |
| **KNOW-011** | A refused act also deposits that the person exists, so someone found absent is then known and the older presence filter drops them … | Named on the card: it owns the reader that drops people found absent. |
| **KNOW-028** | Surveys of emerged factions no longer form since B26.08: a thing a player could do was removed and not listed. | Surveying a party founded in play is offered again. |
| **SEAT-001** | The list offers acts the rules are bound to refuse, often with a chance printed beside them, chiefly acts on people who are not there. | Named on the card. |
| **SEAT-006** | The list grows without end, much of it the same act through two titles or a war, pledge or treaty about a war itself. | Named on the card. |
| **SEAT-013** | A person away from home is offered a gift out of the place they stand in and is always refused, is not offered their own hearth, may … | The card corrects what is offered against what the character believes, which covers the refused gift and missing hearth. |
| **WAR-120** | A prisoner is still offered the army orders and is refused. | The card folds away what a prisoner knows they cannot do and says why. |

### STRAWS (5)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-029** | A broken grant prompts its party, but no act answers the prompt; a grant whose paper is destroyed or revoked reads as no breach at all. | Named on the card: a broken grant is read as broken and can be answered. |
| **BND-039** | With strife_reach on, sabotage is no longer covert (the settlement-wide claim names the doer), riots form and none succeeds, and no … | STRAWS keeps sabotage covert. Which acts a Church or guild forbids is LAWS' (part 9, proposed); until it lands that half is open. |
| **WAR-035** | Nobody can take revenge on a lord by sabotage, though the act exists. | Sabotage is offered to the resentful: the reader takes the holder a person believes in, not only seat announcements. |
| **WLD-024** | The game has no running pay or recurring due, so soldiers' grievances (arrears, length of service, bad coin) cannot begin in play; … | Named on the card: pay is not built here; TRADE brings the money it needs. |
| **WLD-041** | The "within your strife" stamp comes almost wholly from realm-wide strands and lands on nearly everyone (about 4,100 of 4,170 stamps … | The stamp for "within your strife" is narrowed to the person's own lord and town. |

### ORDERS (10)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-001** | An order can say little except "go there" or "send grain"; obeying a decree does nothing anyone can see; no order to mend, attend or … | Named on the card. |
| **BND-035** | Regard for the giver of an order is almost a switch: it changes compliance only within about 0.1 of zero on a scale that runs to 25 … | Named on the card. |
| **BND-038** | The rule that silence counts as refusal does not fire in two-season play, since an order's last stage falls about three seasons out; a … | Named on the card. |
| **BND-048** | A decree reaches by place and territory and not by faction, so a duke can address another faction's reeve. | Named on the card. |
| **BND-049** | A decree never lapses and its issuer cannot withdraw it: a writ is still answered after its issuer is unseated. | Named on the card. |
| **BND-056** | Order rows: the loader accepts any args list, transfer.made also fires on a half delivery so the amount must be judged, and … | Named on the card. |
| CHO-034 | release shows no play gain (holding the peace paper it ranks fourth, behind obeying or defying it, and a marshal ranks the march above … | Read with the card: what releasing gains, and dismissal after defiance inside a season. |
| **CRT-046** | No record names an office, and no writ reaches the person who would act on it. | An order names the office it is for and reaches whoever would act on it. |
| **CRT-053** | A King acting as King cannot order the Spymaster, the Royal Marshal or the Steward, because none of them is beneath the crown seat. | The King's own officers stand beneath the crown seat. |
| **CRT-124** | OBEYING OR DEFYING A DECREE CHANGES NOTHING IN THE WORLD (premise-check, decree). comply and evade / defy write nothing and emit one … | Named on the card. |

### SITES (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| FOOD-048 | A drought cuts the sea catch as well as fields, and harbour towns are the only salt; whether that is wanted is open. | SITES owns the weather deck and what a card takes from fields and harbours. |
| **FOOD-055** | The late-ship card says goods do not come but nothing ships goods in; whether it needs a trade mechanism or may cost a harbour town … | Named on the card: a late ship halves what one harbour brings in. |
| **WLD-033** | Card files are not checked (goal ids, event kinds, claim subjects), a card's partial grain loss writes no stock report, and a garrison … | Named on the card: it owns the card effects and the deck files. |
| **WLD-058** | Camp flux takes a quarter and then a third of a garrison instead of a fifth and only the King's guard is large enough to lose anyone; … | Named on the card: it owns the sickness deck. |

### ROADS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-064** | A MOVE COSTS ONE LEG WHETHER IT IS ONE HOP OR EIGHT (premise-check, exploration). Hh to S, D and R each cost one leg, and a spine path … | Named on the card: it owns road_days and how long a journey takes. |
| WLD-065 | Unruled assumptions set how long things take: effort on a journey costs one more day a step, a place in no settlement reads as one … | ROADS owns road_days, where journey time is reckoned. |

### TORN GROUND (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-057** | The settings for how strain breaks a neighbouring building or field (the draw's values, the floor-less kinds, the resistance of sound … | Named on the card: it owns the spread of strain through _ruptures. |
| **FOOD-058** | How much strain spreading across the lattice can couple has no source at Askeheim, so a non-zero weight there couples ordinary wear … | Named on the card: it owns lattice_coupling. |
| **WLD-042** | With the Thread wound switched on, decay reached two neighbouring territories in four seasons and 114 people held a claim of it, but … | Named on the card: the wound ships on and gets prompts that answer it. |

### GROUND (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-022** | Landing 8, the broken: a broken unit should leave or be taken on the tick it breaks and should not shock its victor; a routed unit can … | Named on the card: broken units leave or are taken and no longer frighten the victor. |
| **WAR-027** | Landing 4: armies should open forty cells apart and empty approach bouts should not count; they open 3 rows apart or by bowshot, and … | Named on the card: armies open 240 metres apart and the walk forward does not use up the battle. |
| WAR-059 | Narrow pass, broken forest and the slowing effect of a river crossing apply nothing, and walls apply cover only, not their no-flanking … | The card owns massbattle.py::_run_and_grade, which the row names, though its text does not mention these terrain clauses. |

### FRONT (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-025** | The historical Cannae cannot be produced: the cavalry never comes round to the Roman rear and both sides rout having lost about 1%. | Named on the card: its test is that the horse reaches the Roman rear at Cannae. |
| **WAR-026** | A unit giving ground stretches out, its front halting while its rear walks back. | Named on the card: a unit giving ground keeps its shape. |
| **WAR-047** | Landing 5: a unit should have a commanded front, wheel at a price set by its width, and read flank or rear by position; its heading … | Named on the card: a unit has one commanded front and a wheel priced by width. |
| **WAR-048** | Landing 6: cells should turn in a wave as word spreads, and only cells that have turned should strike. | Named on the card: word of an attack runs through a unit and only turned men strike. |
| **WAR-076** | Giving ground is now as fast as balanced foot, against Jordan's ruling that it is slower than any pursuer. | Named on the card: giving ground is slower than any pursuer. |
| **WAR-117** | Side effects of the movement fixes: cells of one unit can end past each other inside a tick, which contacts count as a charge has … | Named on the card, which owns the movement functions. |
| **WAR-123** | Front has two readers: the face count uses block front and contact cells while _compute_front_fixers reads whole-body centroids, so a … | Named on the card: one front read by one rule. |

### RANKS (9)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-045** | Closing ranks moves men but not their cell morale, so broken men's places are refilled from the rear. | Named on the card, which owns close_ranks. |
| **WAR-046** | Landing 3: closing ranks should fill from the men nearest the fight; it still fills by depth along the front, so a unit hollows the … | Named on the card: the fallen are replaced from the block behind. |
| **WAR-049** | Landing 7: replenishment by cell and no added blows from rear ranks; the support stack is still on. | Named on the card, which owns the support settings and replenishment. |
| **WAR-050** | Landing 8, strain and the draw: strain under several contacts should drive one stand draw six ticks after contact; a flank or rear … | Named on the card: attacks from two sides tire and hollow a unit. |
| **WAR-051** | The envelopment shock should read the share of the army's men lost that tick, as Jordan ruled; it divides by Discipline times span, … | Named on the card: the shock of being surrounded reads the share of the army lost that tick. |
| **WAR-052** | Landing 9: idle cells should move round to engage; they do not. | Named on the card: idle blocks close round an enemy's end. |
| **WAR-093** | Calibration targets are unmet: the loss ratio stays about 1.1 against a target of 1.7 to 5.2, the median share lost is 0.17 to 0.23 … | Named on the card: losses are fitted to decision A8's bar. |
| **WAR-110** | Several unit roles (pin, loose, harass, screen, pursue, volley, shoot-and-move) have no behaviour behind them. | Named on the card, which owns the role instruction primitives. |
| **WAR-111** | Landing 10: relief between units over ticks is not built; only the between-bout relieve window exists, and no commander uses it. | Named on the card: whole units change places in good order. |

### ARMS (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-034** | Wearing medium armour makes a dagger more likely to kill you than wearing none. | Named on the card: the armour table is mended so medium armour is never worse than none. |
| **WAR-078** | Heavy infantry can hardly hurt heavy infantry: a heavy cut fells a man in medium armour about 0.4 percent per exchange against 4.7 for … | Named on the card: heavy foot can hurt heavy foot. |
| **WAR-080** | Horse against levy or shaken foot wins every field, and spearmen in a shield wall lose to half their number of shock horse (24 of 24), … | Named on the card: spearmen in a wall are an answer to horse. |
| **WAR-081** | Light foot sent round a pike block no longer clearly pays (262 of 400 flanking against 249 in line, about one standard error), and the … | Named on the card, which reads light foot against a pike block again. |
| WAR-083 | Half of the pike-and-sword ruling is not built (swords when the line closes need contact depth), the second weapon is chosen in the … | The price of the second weapon is measured again; a player's own choice of it is carried by LAST WORD with styles. |
| **WAR-108** | Light horse has no matchup row of its own, so it closes on a set wall. | Named on the card: light horse gets a matchup row of its own. |
| **WAR-128** | The armour numbers for mass battle are placeholders awaiting a physical grounding pass that no plan schedules. | Named on the card, which owns armour.py. |

### DUELS (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **DUEL-003** | The odds estimate for a fight to a yield shows no chance of being beaten down and mostly "undecided", which hides the danger; no … | The odds shown before a fight say when one side would be beaten down. |
| **DUEL-004** | Winning a duel gains no standing, office or claim; only the one who gave way is judged. | A decided duel closes the quarrel it was fought over, and those who saw it remember who won. |
| **DUEL-005** | A duel starts the next quarrel: a decided duel closes the wrongs held before it, but the wound it leaves becomes a new wrong. | The wound of an agreed duel is not a new wrong; a fresh wrong may still open a new quarrel (decision D12, line 1). |
| **DUEL-009** | A challenge can be closed or read as declined wrongly: another challenger's decline read the same season also closes a second … | A challenge closes and reads as declined correctly. |
| **DUEL-016** | Drawn-challenge edge cases: an untouched duel spends nothing, a victim who strikes back gets the opener's edge, a warrant-holder's … | The edge cases of a drawn challenge. |
| **DUEL-021** | Many challenges are laughed off rather than fought. | A challenge is laughed off only for a reason. |
| **DUEL-024** | Whether the call-out roll lands or fails does not change whether the duel happens. | Whether the call-out lands decides whether the duel happens. |
| **DUEL-026** | Challenge is drawn on a plan's assumption (J-10 and ED-SC-0055 never answered), with enmity_floor -0.08 and mark_ob 2.4 drafted and a … | The drafted challenge values are listed for Jordan to correct. |

### PAGE (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **SEAT-015** | Nothing is asked of a player on a road or at an opening with no question, a meeting that began meanwhile is not announced, and a kept … | Named on the card. |
| **SEAT-017** | Triage of the scene list (4 to 9 openings against 3 to 5 scene actions) has no code and no plan, although it is the player's main turn … | Named on the card. |
| **SEAT-018** | "waited: not_begun" does not say whether the player ran out of days or had already done the thing that season. | Named on the card. |
| **SEAT-019** | The first page of the offer is long (30 entries for the King early, about 100 later). | Named on the card. |
| **SEAT-020** | Folds and fates give ids, not names. | Named on the card. |
| **SEAT-021** | A ruler can spend a season's meetings in the first days and then holds thousands of rows with nothing marked as out of reach; a peace … | Named on the card. |
| **SEAT-022** | A ruler who is getting better may be shown as failing. | Named on the card. |
| **WLD-020** | The player is never told how the realm stands or what would end the game. | Named on the card: the page shows the player how things stand. |

### ENDING (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WLD-009** | Razing a town shortens the way to victory. | Named on the card: burning towns no longer shortens the way to peace. |
| **WLD-017** | Taking every town of a province does not take the province or bring anyone nearer victory. | Named on the card: it owns the settled and ending-selection readings. |
| **WLD-018** | The realm can be won but never lost. | Named on the card: the empty realm is added as a way the story ends. |
| WLD-023 | Caste and militarism have no data, so the ending cannot be tested in the terms Jordan used. The other half of the report, that no … | ENDING gains one reading with part 9 (proposed): how many towns still hold their southern Einhir lower. Caste is in canon and in the data as descent; the militarism half is not in v19. |
| **WLD-036** | Endings may be reported wrongly: they count only holding (the accord's bound_to is not built in), nothing says who won or lost (J5), … | Named on the card: endings are told from where the person stands and never say won or lost. |
| **WLD-046** | No life in the shipped realm is won or lost through play in two seasons. | Named on the card: it owns the endings reached through play. |
| **WLD-047** | Portrait Retirement, the game's ending for a character, is built by nothing and is in no plan. | Named on the card: every ending is told from where the person stands. |

### ARGUMENT (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-010** | The first two successful lessons in fighting or arguing change nothing in a fight or an argument. | A first lesson in fighting or arguing changes the next fight or argument; shaping a new character is carried as not in v19. |
| CRT-105 | NONE OF argue, determine OR interrogate WRITES AN ACCEPTED PROPOSITION TO ANYONE, AND THE PROPOSITION'S CONTENT NEVER ENTERS THE ROLL … | The card makes winning an argument move the listener on the thing argued. |
| **KNOW-001** | Everyone believes the same chance of winning an argument, telling news or telling a lie: 21.4%, whoever they are and whoever they face. | Named on the card: the believed chance depends on who speaks and whom they face. |
| **KNOW-003** | Winning an argument makes the listener more like the arguer in general; the thing argued, and which side of it, changes nothing. | Named on the card: winning moves the listener on the thing argued. |
| **KNOW-004** | An arguer who loses moves toward their opponent, and losing is the commonest result. | Named on the card: the loser no longer drifts toward the winner. |
| **KNOW-022** | Over the seasons people's outlooks drift together. | Named on the card: only the thing argued and the want appealed to move. |
| **KNOW-045** | A hearer's own commitment does not resist an argument, and a hearer with none cannot be moved; the ruled resistance has an owner and … | Named on the card: what a hearer holds bears on an argument. |
| KNOW-050 | An argument is one line and one reply. | ARGUMENT owns the argue effect, though it does not promise a longer exchange. |
| KNOW-067 | Whether the obstacle ceiling bounds only the opposing score or the whole sum is unsettled, and a plea's concession reward depends on … | Whether the ceiling bounds the opposing score or the whole sum is settled where the odds are read. |
| **KNOW-069** | A person can argue a proposition they do not hold. | Named on the card: arguing a proposition one does not hold. |
| KNOW-071 | The even-sheet centre of a shortened conversation reads 16.6 per cent against the intended one in four. | ARGUMENT owns the argument odds that this centre reading belongs to. |

### TELLING (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **KNOW-012** | The histories written for the cast never come up in conversation. | Named on the card. |
| **KNOW-020** | People keep telling each other things and a telling often fails outright. | Named on the card. |
| **KNOW-031** | Claims that a claim-landed question is about have an empty teller chain (all 919 on the built realm), so no claim has a last teller, … | Named on the card. |
| **KNOW-040** | A Partial telling states a wrong value at the teller's own confidence with no sign the hearer can see, so rumour never weakens. | Named on the card. |
| **KNOW-044** | Told claims are almost never passed on a second hop: the chooser repeats the news of the telling and not the hearsay, and a stop … | Named on the card. |
| **KNOW-051** | Most good tellings told the listener nothing new (15 of 21); a change to tell only what the hearer had not witnessed was tried and … | Named on the card. |
| **KNOW-053** | News that one person tells another rarely becomes the matter they act on. | Named on the card. |

### INQUIRY (9)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-121** | THE INQUIRY WORLD'S FOUR ENDINGS ARE NOT REACHABLE AT TWO SEASONS, SO NO RUN OF THE SHORTEST CASE ENDS BY A PREDICATE (v12 B11.76; … | The card owns inquiry_ending and how the inquiry case closes. |
| **KNOW-006** | Inquiry can hardly be won: nobody reports the crime, suspects come only from names the investigator already holds, and travel is often … | Named on the card: crimes are reported and new suspects can be found. |
| **KNOW-015** | In the inquiry scenario any conclusion about any crime closes the case, and questioning is not among its acts. | Named on the card: a case closes only on its own crime and questioning is among its acts. |
| **KNOW-026** | What each investigating act deposits, by degree, and whether its subject learns of it, is not defined. | INQUIRY owns the investigating verbs whose deposits are undefined. |
| **KNOW-029** | Every unpaired deed became a lead, and refused interviews rose from 9 to 17, so lists and scenes fill with questioning that is bound … | INQUIRY owns questioning, where the person asked must be there. |
| **KNOW-034** | In play surveil never supplies the why that presence does, so the watch's admission is untested and surveillance may admit no one; two … | It is about what watching lets an investigator learn, which sits with the inquiry chain. |
| **KNOW-038** | Only the latest hidden deed of each kind at each place leaves a trail that can be found, so older crimes cannot be found. | Named on the card: it owns the trail reader. |
| **KNOW-062** | A distant examine can leave a stale claim that something is not there. | INQUIRY owns examine, which leaves the stale claim. |
| **KNOW-072** | A finding raises its question only in the window right after it lands, and an unfollowed lead lapses without a mark. | A finding's question and a lapsing lead are steps of the inquiry chain. |

### LIES (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CRT-114** | NOTHING LETS A HEARER CHECK A TOLD CLAIM (premise-check, lying). The premise unless they check it has no owner: a search of … | Named on the card. |
| **KNOW-007** | Lies are mostly told to someone who saw the truth. | Named on the card. |
| **KNOW-009** | Someone told that a person is gone keeps counting them gone after seeing them again, because only the newest "exists" claim is read … | Named on the card. |
| **KNOW-013** | The dead stay in the conversation: people argue with them, forge and tell about them, and lie that they are dead. | Named on the card. |
| **KNOW-019** | A half-good lie about an amount is not caught by someone who saw the truth, and a test pins this on purpose against NEWS/5's own … | Named on the card. |
| **KNOW-024** | A lie about who did a deed cannot be told, because no record holds a deed as false. | Named on the card. |
| **KNOW-030** | Inquiry and forgery are thinner than designed: a pressed lie was not built (it needs a seam in the proceeding input), how the guilty … | Named on the card. |
| **KNOW-032** | A claim carries no time of observation, so a lie about something seen in an earlier season is never caught, an honest repeat of an old … | Named on the card. |
| **KNOW-035** | An honest writer's slip in a written account is raised as a lie; speech has a rule against this and paper does not. | Named on the card. |
| **KNOW-039** | Attunement was ruled to help spot a lie (ED-IN-0327), but no reader for it was found outside a bench reading. | Named on the card. |
| **KNOW-049** | A liar or forger is never publicly seen to be caught. | Named on the card. |

### FORGERY (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-004** | The same few gestures repeat: forged letters and the rumour that the living King is dead above all. | Named on the card: a forgery is made only when there is a use for it. |
| CRT-118 | A PERSON WHO WANTS WEALTH REACHES FOR forge FIRST (premise-check, decision making). wealth projects -0.4 onto partisan_equitable … | The card limits forging and offers it only where there is a use for it. |
| **KNOW-002** | Forging is free, private, costs no written piece, and every copy is a new paper that can be copied again, so it swells over the … | Named on the card: forging needs a use and costs a written piece. |
| KNOW-023 | Destroying a record is refused on both of its eligibility routes. | A record can be destroyed. |
| **KNOW-033** | A better forgery is no harder to find: research reads obstacle 2 at quality 0, 1 and 2 because the obstacle ceiling is 2. Whether this … | Named on the card: a better forgery is harder to find. |
| **KNOW-036** | Documents seeded as content are inert: holders of a seeded charter get no content claim, so give and reading are not offered on it, a … | FORGERY gives forging a use and does not give a holder the paper's content. That is HELD PAPERS' (part 9, proposed); until it lands this row is open. |
| **KNOW-042** | Being found out as a forger raises the finder's regard for the forger for 8 of 15 pursuit profiles. | Named on the card: how a found-out forger is regarded. |
| **KNOW-046** | Only forgery leaves a trail, the trail has one hop, and a forged paper is almost never handed on, so no seeded realm can follow it. | Named on the card: forged papers are handed on. |

### TRADE (13)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-007** | A fair swap is declined about 88% of the time, retain fails about 90% and give 86%, and asking far too much raises decline only to … | Named on the card. |
| **FOOD-012** | Half a success on one unit of goods moves nothing. | Named on the card. |
| **FOOD-014** | A town is fed or it is not, so moving grain matters only before a town is cut off, and even then the player cannot choose an amount: a … | Named on the card. |
| **FOOD-028** | Food is sent only from the office's own store, in offers of one unit, and was not sent once in a season of play. | Named on the card. |
| **FOOD-029** | Trade is offered and always fails, and craft is held back. | Named on the card. |
| **FOOD-031** | Swap limits: every town and hearth is answered for by its territory's lord (seven places have no holder and refuse), the trader does … | Named on the card. |
| **FOOD-036** | Sending one's own grain to another town is a roll that usually fails (about 27 % arrived). | Named on the card. |
| **FOOD-037** | Salt is rarely sent: a send takes its kind from grain by default, so a town can lack salt while grain is moved. | Named on the card. |
| **FOOD-040** | The derivation of the recipient binds most transfers to the giver's own hearth, so the act is a transfer to oneself. | Named on the card. |
| FOOD-046 | A lord away from home cannot offer a swap out of a town their land holds although they answer for its store; copying transfer's rule … | A lord away from home can offer a swap from a town their land holds. |
| FOOD-051 | The distance step lowers carried-out transfers by about a third, a choice that rests on one noisy 20-seed test. | The step for distance is measured again where trade is built. |
| **FOOD-059** | The base value of each good and the number of seasons of upkeep a seat holder pays in advance are unset, so the upkeep source ships … | Named on the card. |
| KNOW-064 | Surveying land draws up a faction sheet, reading the thread finds things at places that do not exist (9 of 20), and goods cannot be … | Goods can be given; the thread half is held. |

### BUILDING (5)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **FOOD-001** | The world opens with five building plans and no chosen act draws a new one, so building and founding end once they are used and a … | Named on the card. |
| **FOOD-010** | A razed town is not gone: its buildings stand and people live in them inside no town, and a crowd left standing nowhere neither acts … | Named on the card. |
| **FOOD-033** | A works is barely ever worked: the one works sits where there is no timber and the capital has none under ground endowment. | Named on the card. |
| **FOOD-034** | Since travel takes days, fewer works land: places built, founded and restored over two seasons fell from 4 to 1, 4 to 3 and 7 to 5. | Named on the card. |
| **WLD-049** | A whole town crowd keeps trying to move into a single court or hall that cannot hold it. | Named on the card. |

### SWITCHES (9)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **CHO-014** | Nobody ever refuses an act on principle, because the switch is off. | Named on the card: the refusal switch is turned on or deleted. |
| **CHO-023** | Four settings ship switched off (crisis_arm at rule, npc_decider_roles empty, rival_gain 0, telling_privacy 0). The coordinator finds … | Named on the card: each of the four shipped-off settings is turned on or deleted. |
| CHO-036 | Feelings toward a person barely steer choice: grudge and stance switches are withheld, a planted grudge changes nobody's first choice … | The withheld grudge and stance switches are settings shipped off, which the card settles. |
| **CHO-058** | How a crisis of faith comes out and how hard it is to hold against are settings not yet chosen, so the same people break at every seed. | Named on the card. |
| **FOOD-020** | A town with no seated rung above it keeps its whole stock ladder, and Jordan's chosen option (stock stops at the seat) was built as a … | Named on the card: the unused larder_walk arm is deleted. |
| KNOW-025 | One path by which a believed report breaks is not reached in computed play. | Settled with the deletion of the privacy setting. |
| **WAR-062** | Surrender is offered to towns that are not besieged, then refused with every printed condition true. | Named on the card: besieging is turned on, so surrender can succeed. |
| **WAR-105** | Orders are never obeyed by draw and a season army never arrives tired: both switches ship off. | Named on the card: order obedience and fatigue are turned on or deleted. |
| **WLD-059** | A crisis of faith never fired in three runs of four seasons; content was added later and not re-checked. | Named on the card: the crisis arm is turned on as a draw or deleted. |

### MEMORY (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **BND-019** | What a person thinks of another is worked out from the deeds they still remember, so forgetting a deed erases the grudge, against … | Named on the card: a grudge survives the forgetting of its deed. |
| **CHO-040** | Scars saturate at their cap, so trauma stops meaning anything. | Named on the card. |

### LONG PLAY (15)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CHO-043 | conviction.moved and stance.moved fired 0 times in the reading, so nobody appeared to change their mind. | The long run re-reads whether anyone's conviction or stance moves. |
| CHO-048 | No limit is set on how long a self-feeding loop can run. | The long run is where an unbounded self-feeding loop would show. |
| FOOD-053 | Every new building adds a dwelling, so housing, crowds and levies can grow over seasons; not measured. | Whether dwellings, crowds and levies keep growing is a reading of the long run. |
| SEAT-016 | In a trial of the ninety-day model the cap of five written pieces stopped 45 or 46 of 100 people and the cap of five meetings 16 to … | The long run reads how much a person does in a season and whether the unseated are approached. |
| **WLD-006** | Stakes run down: after the first season new wars, plots and grants dwindle and forging rises. | Named on the card (FIRST LONG RUN names it too): the long run reads whether stakes run down. |
| WLD-014 | Some steps of the sample story arcs never succeed even when forced (Baralta's claim to the throne 0 of 60, losing the draw; Vaynard's … | LONG PLAY forces the steps again and supplies nothing. Laying down a seat is one row on ENDING with part 9 (proposed); leave for a follower to go is left out, so Maret's release stays forced; the Thread step stays held. |
| WLD-027 | Few people have a story of their own. | Whether people gather arcs of their own is read over long play, after the fixes that feed it. |
| **WLD-029** | No ending has been shown reachable in computed play. | Named on the card (FIRST LONG RUN names it too): the long run reads whether an ending is reached. |
| WLD-030 | The world's reading and a person's reading of whether a strand concluded can disagree: an arrived army's band degrees never conclude, … | It concerns whether a strand of trouble has concluded, which is how troubles end over long play. |
| **WLD-035** | A faction is never read as wiped out, a successor does not carry a dead person's quarrel, a contest keeps only its first two … | Named on the card: it reports the faults that keep troubles from closing. |
| WLD-038 | Natural death is calibrated to one to three per twelve seasons and reads 0 at two and four seasons, so succession almost never fires … | Deaths over twelve seasons are read; the drafted ages are listed for Jordan. |
| **WLD-044** | Faults the span reader was to avoid: the regime test replayed one seat and could not see a change of ruling faction, arcs vanish for … | Named on the card: the long run reads whether regimes and strife are read correctly. |
| WLD-050 | The rest of one story finding is open: closed tenures and offered covenants are still listed as strife, so an era can turn troubled … | It concerns whether an era reads as troubled from closed paperwork over long play. |
| WLD-064 | Dates of closure of a trouble fall back to an earlier act if a captive dies held. | It concerns the date a trouble is read as closed. |
| WLD-066 | Eras now hold many more strands and whether duchy isolate slots starve was not measured; an era counts an unplayed season as quiet … | It concerns how eras and quiet seasons are counted over long play. |

### THE NINE (6)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CHO-025 | 42 of the 75 acts have no listed reason, so they lose to acts that have one. | Counted again after the chains have added their reasons; acts still without one are listed for the next plan. |
| CHO-037 | Many persons are offered only one candidate, so there is no choice to make and character does not decide; pursuits decide fewer cast … | Read again: how many people are offered one thing only. |
| **CHO-039** | Acts that complete and write nothing still fail requirement R-05.c (56, 33 and 71 of 836, 767 and 857 acts: assign_troops, recruit, … | Named on the card. |
| CRT-072 | Office gives few usable powers: of 9 seat verbs 3 or 4 ran through a seat, and requisition, open_case, determine, dispatch and revoke … | Read again: how many office-holders use a power of government. |
| SEAT-007 | Many actions are never offered to any seat. | Acts never offered to any seat are counted again and listed. |
| **SEAT-012** | In one run 14 of 33 office-holders used an office power and only 4 used a power of government (requirement 4 asks for government). | Named on the card. |

### SEASON TIDY (11)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-034 | Three readers of a closed or absent tie read nothing in play. | Three readers of closed or absent ties that read nothing are dead code in the season. |
| CHO-049 | The re-read of declare, march and retain against the new conviction cells was not done, so those verbs may be scored on stale cells. | Re-reading the alignment cells for declare, march and retain is a data check no card owns. |
| CRT-120 | A PERSON DELETED WITH NO EVENT STILL LOSES FIVE CLASS-STAMPED ROWS (v12 B11.08). 16_PESSIMIST_FI_C's falsifier is *any pair of worlds … | A person removed with no event leaves no rows behind. |
| FOOD-044 | Nothing calls failed_harvest_at, so a failed harvest is noticed by nobody; treasuries above the settlement are not counted and a … | failed_harvest_at has no caller, so it is used by its owner or deleted. |
| FOOD-045 | Parliament has two homes: the hall is at the royal seat, S-001, and its seats sit at S-018, where the clerk stands. | Two homes for Parliament is a second owner of one fact, fixed by one line in venues.yaml. |
| FOOD-047 | DTH-1 is built and has no caller, along with other built items that have no effect. | Built items with no caller are dead code. |
| FOOD-050 | trained_at has no reader, training rarely runs because pupil and teacher are apart, and grain spoil is set at a rate an earlier … | A field with no reader (trained_at) and related unused values are tidy matters in the season's code. |
| FOOD-054 | The seats at T14 appear to move 80 salt of the Crown's starting reserve from Valorsmark. | One check of the opening stores. |
| KNOW-055 | A lone half proof reads as no level by an exact-half-down rule in the module while the host's proofs source rounds differently … | Two roundings of one quantity is a second owner, though it sits in modules/social_contest. |
| KNOW-057 | The slant and floor on telling have no effect in the realm, and other class-stamped rows still differ after a silent death. | Settings with no effect in the realm are tidy matters in the season's code. |
| SEAT-023 | Who is sworn to a seat, or governs a town, is read at the end of a stretch and not on the day. | Who is sworn to a seat is read on the day. |

### BATTLE TIDY (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **WAR-060** | Sibling mass-battle checks pass by two different rules: recall passes on a Success band while feigned retreat and morale cascade pass … | Named on the card: the three sibling checks that pass by two rules. |
| **WAR-061** | Battle discipline is normalised two ways: (d-2)/3 for a unit break point and d/6 at cell level. The morale cap is typed as 3.0 where … | Named on the card: the two ways of normalising discipline and the typed constant. |

### TOOLS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CRT-098 | Executing a detained prisoner is not read as harm done to them: the strife reading sees no victim, so a real execution reads as … | The strife reading in the harness should count an execution as harm. |
| FOOD-021 | The valley scenario cannot be saved by good play: its salt has one source yielding 30 against 45 eaten, its one planned project is a … | The valley scenario and its warn-only test are harness and test files (harness/valley.py). |

### RECORDS (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CHO-060 | Whether acts are taken in person order or in one canonical order across the world is unsettled. | The register's own answer is written into the row and the row closed. |
| KNOW-066 | Whether hearsay of an event skips a fact its holder already holds untold is an assumed rule. | An assumed rule kept in the hole register is a record to restate or close. |
| WLD-057 | Ehrenwall stays Lisbeth although canon says Sigrid. | A registry name that disagrees with canon is a record-keeping correction. |
| WLD-067 | Limits of the loop noted before the season ran in days: a mid-season change to stores never re-runs eating, a search of any depth … | Old limits of the loop, several overtaken by the season in days; the record is corrected. |

## 2. Left out, each with its reason

### Not in v19: real, left out, and carried by name by LAST WORD (49)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-020 | Loyalty to a creed is set when the world is built and no ruler's deed ever raises or lowers it. | A ruler's deeds moving loyalty to a creed is a design nobody has ruled. |
| BND-031 | A friend is treated like anyone else: a tie weighs how far you believe them and little more. | STRAWS gains one row with part 9 (proposed): a friend of someone arrested, wronged or spoken against is prompted. It does not wait on Jordan. |
| BND-044 | The Church head's reach reads as none since the Schoenland chapel sits under another root. | The Church head's reach across a foreign chapel needs a design call. |
| CHO-022 | No term in choice carries fear, and nothing weighs how an act will be judged by those who will see it; fear appears only as a dialogue … | Fear, and the judgement of onlookers, as terms of choice: a design nobody has ruled. |
| CHO-028 | Several acts that should change a person inside (a wound of the mind, a lasting change) have no writer. | A register row with no card that needs it: acts that change a person inside. |
| CHO-029 | A described damping loop has no producer. | A register row with no card that needs it. |
| CHO-030 | What an authored ought's predicate does is not defined. | A register row with no card that needs it. |
| CHO-031 | Who a place's regarded party is cannot be read from a person's side. | A register row with no card that needs it. |
| CHO-042 | "Conviction" is five religious affiliations and 20 of 46 cast members stand for none, so nearly half the cast has nothing to defend. | Convictions for the twenty who have none are content nobody has written. |
| CHO-050 | Five readers treat any strength of affiliation above nothing as holding it, and which strength should count is open. | Which strength of affiliation counts needs a decision no card turns on. |
| CHO-056 | Pressure as a person's standing crossing a band never fires in computed play. | Pressure from a crossing of standing never fires; no card turns on it. |
| CHO-057 | The softer obstacle ceiling disagrees with the calibrated arm, so the flip to it is held. | A calibration choice between two obstacle ceilings, with no reading that favours either. |
| CRT-029 | Elected posts are never elected: a superior may simply fill them, and the King can make a relative head of the Church. | Elected posts being elected needs its own design; a gathering and a vote exist only for Parliament. |
| CRT-044 | Judges can be out wounded or taken up with their faction's feud. | Judges out wounded or busy with a feud: another judge of the bench sits (COURT); whether more is wanted waits on Jordan. |
| CRT-049 | How severe a failure is, by who saw it, is not built. | How severe a failure is by who saw it: no ruling asks for it and no card turns on it. |
| CRT-073 | A seat cannot seize a vassal's holding in peace (a settlement is taken only by an occupying army), and the person dispossessed is not … | Taking a vassal's holding in peace: a war now names the place wanted, and no ruling asks for more. |
| CRT-074 | Factions are a flat set and offices have no superior, and governing authority, sovereign power and holdings are not modelled apart, so … | Institutions that sit under one another are a design nobody has ruled. |
| CRT-078 | A contestant's offices, standing and backers do not reach the social roll: sixteen such inputs moved nothing. | Office, standing and backers reaching the roll of an argument is a design nobody has ruled. |
| CRT-093 | Nothing carries the Jarl Council's resistance on Varfell land, so Church reach there is unopposed. | The Jarl Council's resistance to Church reach is content nobody has written. |
| CRT-094 | The Confessor stands on Crown land at build, so no Church court reaches them. | Where the Confessor stands at the build is recorded as decided in the running list. |
| CRT-096 | Every sitting in wartime reads the war condition, and which era condition a court reads is only drafted. | Which era a court reads needs a ruling; courts must first decide anything at all. |
| CRT-097 | A seat's electorate needs no one present and sits wherever its members stand, so an election never requires a gathering (an … | The same: elected posts being elected. |
| CRT-101 | How oaths to a victim's seat bind a judge, and how far a person must credit a teller to believe something told about themselves, are … | Two settings at their control values, with no reading that they are wrong. |
| CRT-116 | AN ELECTED OR ANNEXED SEAT IS FILLED BY A PLAIN confer DECREE, EXACTLY AS AN APPOINTED ONE (premise-check, seats). The three conferral … | The same: elected posts being elected. |
| DUEL-006 | A player's own duel is fought for them: they accept and read the result. | A player fighting their own duel is its own piece of work; the seat first needs its page. |
| DUEL-010 | The duel accepts a per-person approach decider and fight plans and no round reads either, and no one switches to a second weapon when … | Tactical choice inside a duel waits with styles and schools. |
| DUEL-017 | Flee is unbuilt (no verb row), so the beaten cannot run, and whether reach decides too many fights is unread. | Carried by name: fleeing a fight. |
| DUEL-018 | The duel contradicts what a player expects of a defence: the exchange degree is the striker's roll so a defender who reads and winds … | The duel's own design questions wait with styles and schools. |
| DUEL-019 | In the simulator's roster scores, weapon choice spans about ninety points of win rate (polearms near the top, dagger and unarmed near … | Weapon against training is a question for the duel's own design. |
| DUEL-025 | Everyone fights alike: no styles, no choice of weapon, schools and techniques never reach play. | Styles, schools and a choice of weapon were declared deferred. |
| FOOD-024 | Nothing happens to those who exceed housing capacity: the authored realm starts over capacity and nobody is moved or penalised. The … | What happens above a building's capacity is a design nobody has ruled. |
| FOOD-025 | A settlement has no prosperity, either as a field or as a query (the holon refuses social fields by design), so governing a place has … | A settlement's prosperity waits on the settlements proposal. |
| FOOD-038 | Nothing is exploration: no act goes to an unknown place and learns what is there, and arriving somewhere teaches the traveller nothing … | Exploration is a design nobody has ruled. |
| KNOW-018 | Interception changes little: a petition taken on the road is still docketed for the judge it was sent to, because the docket reads the … | What interception changes needs its own look once letters and courts run by day. |
| KNOW-041 | The fieldwork design's depth axis, evidence track, case board, and exposure and cover tracks have no carrier in the season loop. | The fieldwork design's tracks and case board have no ruling to be built on. |
| KNOW-043 | No witness channel reads faction, so a faction's members and rivals learn of its acts only by being in the room or having sworn to the … | Hearing by house is a design nobody has ruled. |
| KNOW-058 | With the intercept chance set to 1, 28 of 99 addressees' letters were taken, all by one enemy land holder. | A recorded measurement with no fault stated. |
| KNOW-068 | A faction sheet drawn up by survey has no bound on what it may contain and little around it. | What a house's sheet may contain is a design nobody has ruled. |
| KNOW-070 | The privacy setting no longer reaches computed play, because a computed tell or lie now carries its own confidence. | The privacy setting is among the rows the ledger lists as Jordan's (ED-IN-0515) and stays as it is. |
| WAR-058 | Battle orders take no time to travel: there is no messenger delay by distance and no relay through officers (go-codes were built), so … | Carried by name: battle orders that take time to reach a unit. |
| WAR-082 | New unit kinds cannot appear in play: ships, engines, siege throwers, ground-wise foot, beasts, fire, field works and supply trains … | New unit kinds each need a mechanism of their own. |
| WAR-125 | Battle trace rows carry no causes, so the planned report of turning points that would let the player read a battle back was not built. | Carried by name: a battle a player can read back, turning point by turning point. |
| WAR-126 | The Empire's march on the capital is chosen at some seeds and is not the conqueror's usual choice. | What Altonia does instead of conquering is content beyond the three envoy cards. |
| WLD-015 | The sample arcs need things nothing carries: a crisis of cultural drift, a constraint with several costs, a closing reserve, stages of … | The carriers the sample arcs need are designs nobody has ruled. |
| WLD-043 | Crowd rows have no faction allegiance and no aims and may do only a few things, nobody holds any community or household rung, the … | The side: SIDES (part 9, proposed), which reads a crowd's `side:` and never a membership; v17's attempt made a side a membership and broke 45 tests (`40_failures.md`, COH-1). People and land for the Guilds and Schoenland are not in v19; LAST WORD carries them. |
| WLD-045 | No verb row says at which scale it acts, and scale planning exists only in prose, so nothing can zoom between personal and realm play. | A scale on every act, and zoom between scales, is a design nobody has ruled. |
| WLD-060 | Restricting crowd moves roughly halved the act count and cut chain ends from 232 to 4. | A recorded measurement with no fault stated. |
| WLD-069 | What an early position made executable is not reached by the shipped worlds: works advance only a works that no computed act declares, … | Built acts the shipped worlds never reach; read again by THE NINE's count of acts carried out. |
| WLD-071 | The new power that rises from lost land (canon GD-3: two neighbouring provinces nobody controls for two seasons) has no builder in any … | The new power of canon GD-3 needs a design of who that power is; RISING makes it reachable and LAST WORD carries it by name. |

### Dropped: recorded as fixed (16)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-010 | A person already committed to a covenant's cause cannot accept the covenant without first releasing: 35 of 53 covenants offered in … | Commit ff168e99f offers commit again on a later covenant. |
| CHO-033 | The asker-only fan applies to every row with 'with to', not only tell and lie, so a silent person has argue, give and the like aimed … | Read in the code: only telling and lying are aimed at whoever asked. |
| CRT-019 | People summoned to a court held for a province could not travel there. | Commit 9c1cf3dd9 sends the person to the nearest town of the court's land. |
| CRT-079 | The built realm does not close the loop of order, answer, response, vacancy and filling; for example issue forms on pairs of person … | Read in the code: an order is offered only to those the seat commands; what is left is a weight in choosing. |
| CRT-090 | Nobody can look into what happened to a person: examining a person was refused every time. | Read in the code: examine forms only on a place, so it is never tried on a person. That no inquiry takes a person as its subject is INQUIRY's. |
| CRT-100 | A seat holder can open a case on themselves, and a later ruling can bind them by it. | Read in the code: a case against oneself is refused when formed and when resolved. |
| CRT-102 | THE DECISION LAYER FORMS argue FOR HEARERS WHO ARE ELSEWHERE (premise-check, persuasion). Over 10 realm seeds x 2 seasons there were … | Read in the code: an argument is offered only to hearers seen since the speaker last moved; stale sightings are OFFERS' row CHO-001. |
| CRT-106 | A CONFESSION IS GRADED BY THE DICE AND NEVER BY WHETHER THERE IS ANYTHING TO CONFESS (premise-check, interrogation). interrogate's … | Read in the code: a confession now reads the deed; what is left is row CRT-007, on INQUIRY. |
| CRT-107 | THE DECISION LAYER FORMS INQUIRIES AND TELLINGS THE RESOLVER THEN REFUSES (premise-check, inquiry and telling). Seeded realm, 3 seeds: … | Read in the code: interview needs the other person there and surveillance a vantage; the rate of refusals left is read by OFFERS. |
| CRT-110 | [PRODUCED AT v9 SC-03b (B-O): determine is contested (contests: "a proposition", the social_contest provider) and … | Read in the register: the row itself begins "produced"; what is left, a tenure's degree with no reader, goes to SEASON TIDY by row CRT-036's owner. |
| DUEL-013 | On main at the time of the audit, a fight to a yield or to first blood could still kill. | Fixed by #813 (f4d635f0e): yield and blood terms cannot be mortal. |
| KNOW-047 | Research and interview do not require the inquirer to be where the matter is, and interview has no check on the other party. | Read in the code: research asks that the inquirer be there and interview that the other party be. |
| WAR-023 | One draw decided a pair of bodies although Jordan ruled that each cell in contact rolls individually. | Commit 6eb2c60db (ED-MB-0167, merged by #934) makes each cell in contact roll. |
| WAR-067 | Marching cells turned toward the middle of the enemy unit, so a wide line took flank losses head on. | Commit 6c94d3a8 (ED-MB-0169, merged through #934) gives cells the unit's heading. |
| WAR-068 | Cells that break one by one did not end their unit. | #934 makes half the men in broken cells break the unit; spread between units is carried by WAR-044. |
| WAR-069 | Landing 2 (own-side stop inside one unit repaired; one march pace). | Built on main by #923 (ED-MB-0166). |

### Dropped: closed as false by a run (10)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-050 | The world build gives members of an organisation, the King included, a feeling toward themselves, because goal referents are not … | Closed as false or fine by V1 (no self-directed feelings at build). |
| CHO-044 | Guard cohorts with no conviction values choose by dice and pick oblige (all 11 slates tied at zero), so guards behave at random. | Closed as false: no guard took or offered an oath in either season. |
| CRT-080 | Two faults listed on 24 December as "never happens in play" now happen: dismissal succeeds sometimes (3 of 12 tries in a seed 0 … | Closed as false: dismissal does sometimes succeed and sites are repaired. |
| CRT-081 | 15 of 17 conferrals were aimed at the person conferring (on a fixture), so appointment as a way to reward others does not show. | Closed as false or fine by V1 (0 of 20 and 2 of 27 appointments aimed at oneself). |
| KNOW-008 | No interview was ever answered (0 of 7 asked in the same scene; 93 of 116 refused), because the reply waits for a later round; giving … | Closed by V1: interviews are answered, and the real trouble is that most are put to someone absent. |
| KNOW-048 | At four seasons all 18 arguers rolled ten dice although their skills differ, so who argued did not change the odds. The cause was not … | Closed by V2: dice now vary by person (8.3 to 15.7). |
| WAR-101 | Numbers do not order results: 6,000 spearmen attacking 3,000 won 0 and lost 31 of 120, 3,000 attacking 6,000 won 29 and lost 37, and … | V1 closed it: 6,000 spearmen now beat 3,000 and numbers order results. |
| WAR-102 | A float-order change can empty a battle of casualties: with math.fsum over position centroids, Cannae scenario S03 seed 1 ends with no … | V1 closed it: math.fsum is gone from the code. |
| WAR-136 | In a sweep of 48 fields the attacker lost 46. This is not a balance verdict and no campaign instrument exists, but if it holds, … | V1 closed it: attacking is no longer hopeless. |
| WLD-048 | 45 written "signature breaks" (what would change a person) are read by nothing, so authored turning points never happen. | Closed by V2: these are lines a tool prints where two tables disagree, not authored turning points. |

### Dropped: threadwork, held by Jordan (ED-IN-0515); nothing is deleted (8)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| BND-022 | The "knot", the deepest bond, does not exist in play. | The knot is a tie thread act held by ED-IN-0515. |
| BND-053 | oblige binds only the actor, building a knot by hand crashes (48 of 48), and tie is held with threadwork, so two words do not do what … | The oblige, knot and tie words are held with threadwork under ED-IN-0515. |
| BND-060 | Reading the thread takes no account of bonds, and a bond's strength never reaches the season. | Thread reading is threadwork, held under ED-IN-0515. |
| SEAT-010 | knot, interrogate and arrest do not ask that the two be in one place. | Questioning and arrest now ask that both be there; only the knot is left, and it is threadwork, held. |
| WAR-131 | systems/fieldwork/sim/knots.py IS CORRECT AND UNPLUGGED, WITH THREE EDGES (premise-check, threads). form_knot formed in 216 of 300 … | Knot and tie thread work is held by ED-IN-0515. |
| WLD-026 | Threadwork depth and sensitivity gates. The Territorial depth has no difficulty of its own and falls to the easiest; weaving asks no … | Thread depth and sensitivity gates are threadwork, held by ED-IN-0515. |
| WLD-028 | Nothing writes a person's coherence. | Coherence is written only by threadwork, which is held by ED-IN-0515. |
| WLD-070 | No person in the case worlds carries Thread Sensitivity, so reading the thread cannot execute there, and the sensitivity gate has no … | Thread Sensitivity in case worlds is threadwork, held by ED-IN-0515. |

### Dropped: overtaken (4)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| CHO-024 | Within one stretch of the season everyone chooses at once, so what happens that day changes nobody's choice until the next of the five … | The ninety-day season (344be74df) resolves days in order so one stretch reaches the next. |
| CRT-089 | RETIRED AT B09.01 -- NO Claim.confidence DAMPING CYCLE EXISTS TO DERIVE. MATTER no longer walks ledgers: a claim fades where it is … | The register row's own text says it was retired at B09.01. |
| WAR-066 | A levy line never closes to contact, and walls stop slow infantry from storming. | The row's own re-run shows levy lines now close and take losses and walled territory can be stormed. |
| WAR-133 | A GRUDGE MAKES A HOSTILE ACT ON ITS OBJECT LESS LIKELY FOR EVERY ROW BUT SEVEN (premise-check, regard). … | Out of date, read in the code by the critic: 28 kinds of act, fighting and marching among them, are now likelier against someone you hold a grudge toward. |

## 3. Findings that came after the collection

These are not rows of `issues/`. They are given ids here so that nothing is lost. `PLAY-21` onward are the findings of
`proposals/2026-12-26-detail-and-playability.md` (numbered from 21 so as not to be confused with the audit's own
findings 1 to 12, which the collection's index calls by the same prefix). `MBS-1` to `MBS-8` are from the first
readings of the battle test bench (`proposals/2026-12-26-mb-stress-and-history.md`, section 6.5); its two largest
findings, that units break having lost almost nothing and that history seldom wins, are UNIT SIZE's own subject.

| id | what was found | where it goes | what happens to it |
|---|---|---|---|
| PLAY-21 | Ore and timber are counted by the unit and the chain that was to turn them into arms does not run. | MATERIALS | Wood and iron become levels of a territory (ED-SE-0105). |
| PLAY-22 | Food is finer than ruled in places (field wear, a table of hands, four grades of weather) and coarser in one (the year is flat); with nobody acting 17 to 26 of 41 towns starve from season 5 or 6 in two worlds of three. | FIELDS | Arable land, the year and the weather; the harvest set again and proved over ten seasons (ED-SE-0106). |
| PLAY-23 | Raising an army takes three acts, each with a roll that can half succeed; 1,225 to 3,750 men a faction start unassigned and cannot fight. | ARMIES | One order raises a unit, with one roll for how many men come; men on an army's paper are formed into units. |
| PLAY-24 | Trade by hand has never succeeded in a run; money has no source and no holder. | TRADE | Goods and money move between settlements (ED-SE-0107). |
| PLAY-25 | A king is offered 1,234 to 4,949 acts at a time; one copyist received 544 new pieces of information in a season, as ids. | PAGE | Whom first, then what; a digest; names; screen only. OFFERS shortens the list underneath, and WAITING shows what waits on the player in wave 2. |
| PLAY-26 | The scruple and the crisis of faith are ruled traits that sit off; besieging is written and off, so surrender cannot succeed. | SWITCHES | All three turned on. |
| PLAY-27 | The tree of offices is upside down: most territory offices are filled, many by posts that merely sit there; settlements, communities and hearths have almost none. | OFFICIALS | Officials at each rung; one representative for each settlement and community (ED-FA-0107, ED-FA-0109, ED-FA-0111). |
| PLAY-28 | Of 753 things that reached the King in a season 557 asked nothing of them; 18 petitions were filed, one carried, none decided. | OFFICIALS | A territory's office judges local matters; only the serious climbs (ED-FA-0106). |
| PLAY-29 | Personality is about 38 numbers of which two or three pursuits matter; 34 life paths and one goal axis are read by nothing. | SEASON TIDY | What nothing reads is deleted; PAGE shows the top pursuits as words. That character barely steers conduct is WANTS'. |
| PLAY-30 | 51 weapons from about 2,900 part measurements, and nobody chooses one: 20 of 21 fights were dagger against dagger. Designing a weapon or a unit from parts is wanted and unbuilt. | not in v19 | Its own piece of work, after the seat has its page; carried by LAST WORD. The two unused inputs and the two ways of sizing one wound go to BATTLE TIDY. |
| PLAY-31 | Three troop types "with a sidearm" should be a choice on a unit; the odds display runs 400 whole battles, and the commander's own estimate is 40 imagined battles a march. | ARMS, RESERVES | ARMS folds the sidearm types; RESERVES shows the commander's estimate and reads its cost. |
| PLAY-32 | Courts carry duplicate and unused procedures and columns that hold one value everywhere; forging one's own forgery again fills a commoner's list. | SEASON TIDY, FORGERY | The duplicates are deleted; FORGERY stops the re-forging. |
| PLAY-33 | A player cannot choose what a lie claims, or play the exchange in a court or a duel. | not in v19 | Carried by LAST WORD with the duel's own design. |
| MBS-1 | A unit under about 80 men routs untouched; an order of battle that splits 200 men into seven units is accepted and routs unfought. | UNIT SIZE | With row WAR-109: the floor of 80 men is deleted, and an order of battle with units too small to stand is refused when given. |
| MBS-2 | "Do not pursue" is ignored at the end of a bout. | RESERVES | An order given at a lull holds through the bout's end. |
| MBS-3 | A standing order for a tick after the eighteenth is accepted and never fires. | RESERVES | Such an order is refused when given, with the reason. |
| MBS-4 | The ends of wide lines jump: a body with a pace of one cell is moved up to 11.5 cells in a tick as a 66-cell line turns, against the ruling that no man moves faster than his unit. | FRONT | A wheel takes the time its width needs (ED-MB-0166, A2a). |
| MBS-5 | One field takes about 40 seconds at 70,400 against 50,000. | RESERVES | Read with the cost of the commander's estimate; if a full-size field is too slow for play it is carried by LAST WORD. |
| MBS-6 | Units stand idle while friends fight, mostly missile units. | RANKS | Idle blocks close round an enemy's end; missile units standing idle are read again there. |
| MBS-7 | Three overlaps of opposing cells at 100,000 a side; one routed cell moved 19.3 cells in a tick. Seen, not investigated. | not in v19 | Two sightings with no cause traced; BENCH counts them at every reading, and a card is written if they recur. |
| MBS-8 | `test_persubunit_stress.py` fails two checks; `mirror_probe.py` exits 1; `walkthrough.py` and `stress.py` under the battle sim folder do not run. | EVEN SIDES, BATTLE TIDY | EVEN SIDES owns the mirror probe; the other three go to BATTLE TIDY with the workbench that does not start. |
