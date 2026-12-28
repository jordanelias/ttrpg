# Valoria workplan v19, part 3: the chains (wave 2)

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

Thirty-two cards: thirty-one on twelve tracks, and RESERVES on the battle track, which is one session running
unbroken from wave 1 to wave 3 on its own files. Six of them each own one whole chain, from its first event to its last; a chain's
card is not done until one reader has followed the chain by hand in one world and it has run unaided in at least two
of three. The others are the repairs the chains stand on, the words they are read in, and the first of the deck. Rules and the form of a card are in part 2. The wave lands in three landings (part 1, section 4), each card's landing given in its heading; within a landing,
shared functions land in the order part 1 names.

The first readings of this wave are taken on the tree as wave 1 left it.

---

## 1. The six chains

### PLEA · track: petitions · L · second landing
**The chain: a town goes hungry; it asks for the one thing that would help; its lord grants, refuses or is silent;
the town hears which.**
- **Notice.** A hungry town's petition says why it is hungry and what it asks: open the road, mend the field or
  harbour, or take nothing from us for a year. It goes to the nearest lord who can grant that. The lord answers by
  letter, and saying no is an answer the town hears. A player who is that lord sees the plea among what waits on them.
- **Run.** By hand, one season, world 0: starve one town by each of the three causes; the petition names the cause and
  the ask; the lord grants one, refuses one and ignores one; each town's record shows granted, refused, and, a season
  later, ignored. Then three worlds, eight seasons, everyone acting: hunger petitions, and the share answered either
  way. Today: a town's paper reads `{terms, to, from}` and asks for nothing; after eight seasons the King's choices
  on four hungry towns' petitions included nothing that helps; 7 of 16 petitions went to officers with no power to
  help. Control: the same worlds with the row of asks removed.
- **Owns.** `loop/effects_information.py::_eff_petition`; in `queries/world_q.py`: `hunger_cause` (a town short of hands, or with its harbour broken, is no longer "more mouths than food"; a
  fourth cause, the ship did not come, is added for the deck; worn fields are not a cause, since FIELDS ends field
  wear),
  `complaints_held`, `governors_named` (skips a seat with no power to grant the thing asked, and skips the person
  complained of), `petition_venue`, `petition_ignored_by`; `rosters.yaml`: the petition's keys and
  `occasion_answers.petition_held` (`transfer` goes; the answers are `issue` an immunity for four seasons, `dispatch`
  the order to mend, `march` or an offer of peace; and one act that says no); one new data file of asks in the shape
  of `order_kinds.yaml`, with its loader, carrying the nine asks of `content/01_strife.md` section 5 **and a tenth,
  "let us elect our mayor"**, granted by the lord and filled through JOINING's way of raising someone new.
- **Its parts, in order.** (1) The one ask for hunger (decision B4). (2) The list of one to three asks from the data
  file, so that a wrong that is not hunger can be put on paper. (3) Granting some leaves the rest open as complaints;
  the plea's own matter ends when the ask that answers its cause is granted. (4) An appeal over the nearest
  office-holder's head when the matter is that office-holder. (5) A matter that needs a sitting is heard by whoever
  the King set over that land; if nobody, it waits and the wait is held against the King, who is prompted to set
  someone. Below the King a plea stops first at the territory's office (OFFICIALS).
- **Waits for.** OWN HUNGER; FIELDS (its order to mend, and because FIELDS removes most of the hunger this card is
  measured on: every reading here is taken after FIELDS has landed); for its fifth part, OFFICIALS; for the ask "let
  us elect our mayor", JOINING. What the lord sees is WAITING's.
- **Wrong if.** Over eight seasons fewer than one hunger petition in four is answered either way; lords grant nearly
  everything or nearly nothing; petitions pass a quarter of all acts in any season; an ask can be granted by an act
  that would have happened anyway, so nobody chose it; or a wronged person can forgive before anything has happened
  about the wrong.
- **Rests on.** B4 as corrected; ED-SE-0097 and ED-SE-0098 (nobody has to feed a town by hand; no ask is for a
  delivery); the critic's contradiction 2 (one way for a plea to end); `content/03_machinery.md` item 8.
- **Rows.** `FOOD-017`, `CRT-004`, `CRT-024`, `CRT-077`, `FOOD-013`, `WLD-010`, `BND-015`, `CRT-040`. **Moves:** yes.
- **For Jordan to correct.** Four seasons for "take nothing for a year"; the ten asks.

### RISING · track: petitions, after PLEA · L · third landing
**Amended in part 11, section 2** (`ED-WR-0121`).
**The chain: a grievance is refused or ignored; the town refuses its lord, or, if hungry, riots; the rising is won,
put down or bought off; it ends, and something is left behind.**
- **Notice.** A town whose plea was refused, or left a season unanswered, may stop answering its lord, who can raise no
  soldiers there, take nothing, and give its people no orders, until they grant what answers its cause or their
  soldiers stand in it. That is slow and safe. A hungry town may instead riot: quick and risky, and if it wins the same three
  doors shut at once. A riot put down costs the crowd its chance and not its life, and hurts it only if soldiers were
  there. The lord is told, at a rider's pace, and sees the towns that do not answer and what each asked.
- **Run.** By hand, one season: a town asks, is refused, and refuses; its lord tries to raise men there and is told
  why not; the lord grants; next season they can. The same with a hungry town that riots and wins. Then three worlds,
  twelve seasons, everyone acting: each of these at least once somewhere: a plea granted; a plea refused and dropped;
  a refusal bought off; a rising put down; a rising that holds. Today: a won riot moved the condition of one chapel
  house and nothing else; a failed riot cuts the crowd's health from 1,000 to 800 to 500 to 100; 85 of 456 riots were
  by people who had eaten; in three crowds-only worlds riots take heads from about 115 to 2, 91 and under 42 by season
  20. Control: the same worlds with the refusal row removed, and with riots off.
- **Also (the content register, 28 December).** News of a rising put down reaches the lord it concerns and the next town.
- **Owns.** `queries/world_q.py::riot_place`, a new reading `risen` (read from the record, stored nowhere), and
  `holder_faction_of` only for a province whose living towns have all risen; `loop/effects_economy.py::_eff_riot`
  (the write that damages a building is deleted; injury only where soldiers stood); `_garrison_term` (soldiers count
  against a riot, walls do not); `state/gate.py::may_levy` and the `purview` and `command` clauses that the three
  doors shut; `verb_table.yaml`: `evade / defy` accepts a petition as what it stands on, and `riot`;
  `rosters.yaml: occasion_answers`, one row, `petition_refused`, and its stamp in `queries/world_q.py::questions_for`.
- **Its parts, in order.** (1) A town asks before it riots; one rising for each hunger. (2) What a won riot takes: the
  three doors. (3) Refusal as a second way in, for a town and for a body of guards against its commander. (4) Endings:
  a rising ends **when the thing it rose over is granted, or has been gone two seasons**; while its lord's soldiers
  stand in it the town obeys, and is risen again when they leave unless its cause was met; the order that grants it is
  never blocked by the closed doors; a lost province comes back by a grant or a march and never by waiting. (5) The
  province: lost at once only when every living town of it has won a riot; by refusal, only when all its towns have
  refused for two full seasons unanswered.
- **Who defends a risen town.** Nobody. It does not man its walls for its lord, so the lord's own soldiers walk in,
  and so would an enemy's; TOWN WALLS' rule that a held town is defended by its people is for a town that answers its
  lord.
- **Waits for.** PLEA; LEVY (a door that shuts must first be open); FIELDS and TOWN WALLS landed. What the lord sees
  is WAITING's.
- **Wrong if.** More than one town in ten is refusing in an ordinary season; refusals never end; no lord ever answers
  one; with only crowds acting heads fall further with riots than without by more than a tenth over 48 seasons; riots
  stop altogether in worlds where a town went hungry; more than one province in ten is held by nobody while its lord
  answered every plea; or the Church's one-town province is lost to one riot.
- **Rests on.** B2 and B3 as corrected; the critic's contradictions 1 to 3 and the coordinator's point 4; J-6 (revolt
  possible, never favoured); canon GD-3; `content/03_machinery.md` item 9. Riot is over hunger only; the older line
  that allowed riot over other wrongs (ED-WR-0024) is replaced by refusal, and LEDGER's row says so.
- **Rows.** `BND-003`, `WLD-016`, `BND-027`, `FOOD-023`, `CHO-003` (riot's odds), `BND-033`, `WLD-032`. **Moves:** yes.
- **Not built here.** A town raising its own ruler (the coordinator's point 3); the new power that rises from land
  nobody holds for two seasons (canon GD-3), which this card makes reachable for the first time and which LAST WORD
  carries by name.

### COURT · track: courts · L · first landing
**The chain: a wrong is done; someone brings it to a court; the court is called for it and everyone concerned is
told; the accuser speaks; a judge rules; the sentence fits the charge and is carried out.** The chain is three cards
on one track, built in order by one session: COURT (the court sits and closes), SENTENCE and ARREST. It is not done
until ARREST has landed and one reader has followed the whole of it by hand.
- **Notice.** A court is called because something waits for it, on a named day. The judges, the accused and whoever
  brought the case are told in time. On the day the bringer speaks before anyone rules, and a judge alone in the room
  decides nothing. Riding away does not save you if word of the court reached you. A ruling is recorded and told
  whether or not the person already serves the judge. A court that has heard its list closes. An accused person may
  cite papers in their own defence.
- **Run.** Three worlds, two seasons: courts that sat, matters decided, cases in which the bringer spoke, rulings
  refused. Today: 21 courts sat in two worlds and decided nothing; five of ten in one season had nothing to hear.
  Then by hand in world 0: a wounding seen by a third person; that person opens a case; the court is called; all
  three attend; the bringer speaks; a ruling is given and closes the case. Control: the unchanged tree; and the same
  world with the summons removed.
- **Owns.** `loop/effects_information.py::_eff_determine` (the one line in it that chooses what a verdict does
  becomes a call to a function SENTENCE owns); `loop/calendar.py::calendar`, `::_reslot`;
  `loop/effects_governance.py::_eff_convene`; `loop/predicates.py::_req_convene`; in `queries/world_q.py`:
  `hearings_before`, `docket_holds`, `called_to`, `sittings_before`, `open_slots`, `matters_awaiting`,
  `sitting_asked`, `carried_row`, `citable_to`, `proofs`, and the reader of who is present at a sitting; `state/gate.py::may_determine`;
  `loop/effects_migration.py::_journey`; `data/days.py::first_free`; `verb_table.yaml`: `speak`, `determine`,
  `convene`; `rosters.yaml: occasion_answers`, the rows for calling a court and for speaking at one, and their stamps in
  `queries/world_q.py::questions_for`.
- **Its parts, in order.** (1) Rides are reliable: on an open road, in good health, you arrive on the day reckoned;
  badly hurt or crossing an enemy's land you may be a week late and are told why. (2) The court's day: called only
  where something waits; a judge may call a court over the ground they judge, not only where their seat stands; the
  list is the summons; the matter is heard that day; the bringer is prompted to speak; a judge who did not bring the
  case rules first; a second person must be in the room. **If the accuser was told and stays away, the court rules
  on the papers.** (3) A ruling closes its case; a held-over motion says so; an adjourned court gets a new day; a
  court with an empty list closes. A speech for one's own matter that cites a true paper is not turned against the
  speaker by the speaking, and a turned speech does not throw out the paper it cited. (4) The road is no refuge: the court of the place you left may rule without you
  once word reached you.
- **Waits for.** COURT NAMED.
- **Wrong if.** Any court sits with an empty list; any of three worlds has no matter decided in two seasons; a true
  and papered case is turned by its own bringer more than one time in three (today a speech citing no paper turned
  the matter 174 times in 276, whatever the speaker's skill); in more than half of decided cases the bringer stood in the room and did not speak; a person is ruled
  against who held no word of the court; a winning ruling is refused; or a summons delayed by weather arrives after
  its sitting and the person is judged for not coming.
- **Rests on.** D2 as corrected, D3, D6, D7; A-139 (a judge must not sit alone; the accuser is not barred from
  judging); v17's unbuilt cards ADJOURN, COURTS/2 and COURTS/3, carried here.
- **Rows.** `CRT-010`, `CRT-025`, `CRT-027`, `CRT-031`, `CRT-033`, `CRT-035`, `CRT-037`, `CRT-043`, `CRT-050`,
  `CRT-051`, `CRT-052`, `CRT-064`, `CRT-076`, `CRT-086`, `CRT-088`, `CHO-045`, `KNOW-052`, `WLD-053`. **Moves:** yes.
- **Read after the three cards, not built.** How often a neutral judge grants (`CRT-042`), how cases end in the
  hearing fixture (`CRT-070`), and how many docket and remit acts happen (`CRT-111`): three readings the chain's
  reader takes.

### SENTENCE · track: courts, after COURT · M · second landing
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** Losing a case can mean custody or a ban, not always service to the judge. Only wrongs are charged, and
  the worst before the newest. A duel on agreed terms is not a wounding to be charged, and a captain is not charged
  for winning a battle. A sentence to serve asks something of the person bound. A prison sentence on someone absent
  makes them wanted, not held.
- **Run.** Three worlds, two seasons: what each decided case ended in. Today every loss ends in service to the judge's
  seat, whatever the accusation; 68 of 69 attempts to open a case charged a deed no offence row lists; after a duel
  both fighters hold a charge of wounding. After: at least two kinds of ending are seen, and no case is opened on a
  deed that is no wrong. Control: the unchanged tree.
- **Owns.** `loop/effects_information.py::_disposal` and the one function COURT calls to choose what a verdict does;
  `arrangements.yaml` and `data/arrangements.py::kind_at` (one owner for a verdict's outcome); `offences.yaml`;
  `queries/person_q.py::charge_offence`, `::listed_wrong`, `::_seen_doing`; the reads of the disposal table in
  `loop/witness.py`; `loop/predicates.py::_req_oblige` (a sentence is not counted as a job).
- **Waits for.** COURT.
- **Wrong if.** Every case still ends one way; or custody is given to someone who was never in one place with an
  officer.
- **Rests on.** D3 (custody on someone absent becomes a warrant); D12 line 1; v17's unbuilt COURTS/4, CRT-2 and
  SIG-1, carried here.
- **Rows.** `CRT-013`, `CRT-017`, `CRT-023`, `CRT-030`, `CRT-036`, `CRT-039`, `CRT-045`, `CRT-059`, `CRT-113`.
  **Moves:** yes.

### ARREST · track: courts, after SENTENCE · M · third landing
- **Notice.** A warrant goes to someone who can arrest, and never to the person wanted, the sovereign or the officer
  who issued it. An arrest holds: the prisoner cannot speak at court, act for themselves or travel as a free person.
  A prisoner can be questioned, and is, and can confess only to what they did, never to something they merely
  heard of.
- **Run.** Three worlds, two seasons: warrants issued, to whom, arrests made, prisoners questioned. Today nobody is
  arrested, and most warrants are refused because the judge does not command the person ordered. By hand: the end of
  the chain, from SENTENCE's ruling of custody to an officer taking the person. Control: the unchanged tree.
- **Owns.** `verb_table.yaml`: `warrant`, `arrest`, `seize`, `interrogate`; `queries/world_q.py::custody_seat`,
  `::accused_before`; `state/gate.py::may_warrant`; the offers of an officer and of custody in `decision/options.py`;
  `loop/effects_information.py::_founded_confession`.
- **Waits for.** SENTENCE; WOUNDS (which owns where a captive is held).
- **Wrong if.** No arrest is made in two of three worlds, or no prisoner is questioned; anybody is held who was never
  in one place with an officer; a prisoner confesses to a deed they only heard of; or arrests kill more than WOUNDS
  allows.
- **Rests on.** ED-SC-0098 ("warrant should be a thing"); D6; C7 as corrected.
- **Rows.** `CRT-014`, `CRT-016`, `CRT-018`, `CRT-041`, `CRT-062`, `CRT-067`, `CRT-007`, `CHO-021`. **Moves:** yes.
- **Checked against the code** (one reader, by reading, nothing run): of the 42 rows first given to COURT, 25 are
  present as described, 12 can be told only by a run, and 5 are mostly gone; the two wholly gone are dropped in part 6
  with what was seen.

### MOTION · track: offices, after OFFICIALS · L · third landing
**The chain: people who want a post-holder gone gather in secret; when they judge they have the votes, one brings a
motion on a named day; it is voted; the post is taken away or the plotters are known.**
- **Notice.** A plot is a secret count of votes against a post someone has the power to take away, and the player is
  told who that is before joining. When it is ripe one member brings a motion; every member who turns up counts for
  it and the holder's sworn people against. Carried, the superior may strip the post with no further roll. Failed, the
  names are public and the holder holds it against each. A plot ends when its target dies or leaves the post, and a
  new one may be laid against the next holder. Someone dismissed is told if they are barred, and the bar ends with
  the tenure of whoever made it. A king is called to account the same way: a member of Parliament the King
  has wronged, or whose plea the King ignored for a season, moves to unseat them; Parliament votes; the Church must agree;
  the King keeps life, family and duchy, and yields or fights.
- **Run.** Three worlds, four seasons: plots laid, motions brought, carried, failed. Today: 39 living plots after two
  seasons, none with a member able to strip or claim, 31 of 39 aimed at posts nobody can take away; a dead target
  blocks any other plot for good. By hand: kill a plot's target; the plot ends and a new one may be laid. And the
  flood: every lord wronged by the King, four seasons, three worlds: at least one motion is voted. Control: the same
  worlds with the motion's row removed.
- **Also (the content register, 28 December).** How each member voted is an event with their name on it, seen by those present and told to the one it was against, and
  judged like any other deed.
- **Owns.** `loop/effects_information.py::_eff_conspire`; in `queries/world_q.py`: `plot_held`, `plot_targets`,
  `plot_id`, `petition_seat`, `grievance_against`; `offices.yaml` and `offices/orders.yaml`: the `revocation` rows of
  the Church's posts (ruling A-35 applied in the same step, or no plot against a Church officer is ever offered; the
  Order's officers wait, by A-35); the Confessor's act to remove; the petition's naming of a post or the throne;
  `loop/effects_governance.py::_eff_revoke` (the ban and its news).
- **Waits for.** COURT, the first of its three cards; SUCCESSION; PLEA (an ignored plea opens the motion).
- **Wrong if.** No plot ever brings a motion; more than half bring one in the season they form; motions carry more
  than half the time; the King falls in all three flooded worlds within a year, or in more than one of three ordinary
  worlds over eight seasons; or the same invitation is made again to someone already in.
- **Rests on.** C3 as corrected (the plot ends with its target; the other approved ending, claiming the post, is kept
  for a member who holds a title); C5; A-16, A-96, A-35, A-14; canon's Settlement.
- **Rows.** `BND-002`, `BND-016`, `BND-011`, `CRT-020`, `CRT-005`, `CRT-026`, `CRT-038`, `SEAT-003`. **Moves:** yes.
- **For Jordan to correct.** Whether the Church's agreement should also be drawn (as decided it is a person's choice).

### WAR AND PEACE · track: war · L · second landing
**Amended in part 11, section 4:** its first part is that a war is felt toward whoever leads the enemy.
**The chain: someone wants a place, or a person who wronged them; the head of their power agrees to war; armies
march; the aim is won or not; both leaders are pressed to make peace; the peace is on paper and ends the war for
both.**
- **Notice.** To declare war you name what you want. Your enemy is whoever holds it. Only the head of a power takes it
  to war; anyone with a post in it may call for one, and the head answers yes, no or not yet. A lord refused may drop
  it, press, or ride out on their own quarrel with their own men, and answers for it. No war on a power with no land.
  The attacked hear of the war and can accept a peace. When the aim is met the leaders on both sides are pressed to
  make peace. An accepted peace ends the war between the two who made it, at once, and says what becomes of every
  prisoner of that war. If whoever declared dies, the heir takes the war on, and is asked at once whether to make
  peace if it was over a wrong done to the dead. A captive ruler can still agree to a peace.
- **Run.** Three worlds, eight seasons: wars declared, on what, aims met, peaces offered, accepted, wars ended, and
  land that changed hands by war against land taken in private quarrels. Today: ten wars in three worlds, all in the
  first season, none ended; four of ten on a power with no town; seven of ten by powers with no army; every agreement
  homage. By hand: a war for one town; the town is taken; both leaders are prompted; one offers; the other accepts;
  both are at peace the same day and the prisoner goes home. Control: the same worlds with the prompt "the aim is met"
  removed.
- **Also (the content register, 28 December).** Whoever hears of a war hears what it is said to be for. The attacked, and the lords called to it, each judge that
  reason by what they believe and by what they hold against either side; that is what makes a lord answer the call or stay
  home. News of a capture reaches the lord it concerns and the next town.
- **Owns.** `verb_table.yaml`: `declare`; `loop/effects_information.py::_eff_declare` and the peace branch of
  `_eff_commit` (this card takes that branch from AGREEMENTS once that has landed); in `queries/world_q.py`:
  `war_fields`, `war_targets`, `claimed_rungs` (deleted), `peace_offered`, `grievance_creeds`, `claim_creeds`,
  `is_field_kind`, `head` (the head of a power is whoever holds its head seat); `queries/person_q.py::peace_letters`; `state/gate.py::may_declare`; `instruments.yaml`: the peace
  form, with its line on prisoners and, from OWN DEED, a post among its terms; `rosters.yaml: occasion_answers`, the
  rows for a call to war and for an aim met, and their stamps in `queries/world_q.py::questions_for`.
- **Its parts, in order.** (1) A declaration names its aim, a place lost by force included; rumours and plots can no longer be declared on. (2) Who
  may commit a power: **the head's consent is asked when a war begins, never again**; `may_declare` asks for a seat
  that could raise soldiers, and a war stands when the head and someone with soldiers are both behind it. (3) The
  attacked hear of it by rider, and can answer a peace without having pledged to the war. (4) The aim met, and the
  prompt on both leaders. (5) Peace: binds the two who made it, for both at once; **can end a private quarrel as well
  as a war**; carries the prisoners' line. (6) The heir and the captive.
- **Waits for.** FORMS (peace offered at all), AGREEMENTS (a paper that binds), WAR'S HEIRS, TOWN WALLS and TAKEN
  TOWN (a war that can take something).
- **Wrong if.** No war ends within four seasons of its aim being met; no war is declared after the first season; every
  war names a neighbour's town and none a claim or a wrong; no lord ever calls for war; heads say yes to more than
  nine calls in ten, or to none; more land changes hands by private quarrels than by war; or a power is at war
  without its head ever having agreed.
- **Rests on.** A3 and A11 as corrected; D12, line 4; B6 as corrected (every prisoner of the war); A-20, A-103, A-74;
  ED-FA-0101; ED-WR-0079 and A6 (Altonia sends envoys and no armies; no rule names it). "Press the head" exists only
  against a king: against a duke, the Confessor or the Grand Master the choice is drop it or ride.
- **Rows.** `WAR-010`, `WAR-021`, `WAR-028`, `WAR-029`, `WAR-041`, `WAR-055`, `WAR-072`, `WAR-106`, `WAR-116`,
  `WAR-119`, `WAR-138`, `BND-007`, `BND-021`, `BND-023`, `BND-025`, `WLD-005`. **Moves:** yes.
- **A gap closed elsewhere.** The Church can call for a war and cannot start one, having no soldiers. TOWN WALLS
  writes it an army raised in its own province, as any lord may (`WAR-137`).

### AFTERMATH · track: aftermath, after NEWS · L · second landing
**Amended in part 11, section 2** (`ED-WR-0121`).
**The chain: a person of name dies, an army is beaten, or a town is lost; those it touches hear of it; each has
something to do about it, and does.**
- **Notice.** The lord of a town that has fallen is told, by rider. The beaten are told they lost. The heir, the kin
  and the sworn people of someone who died are told, and each is prompted by it: to claim, to avenge, to make peace,
  to petition, to flee. A duke who marches into the King's home province draws an answer from the King.
- **Run.** By hand in world 0, three times: kill a duke; beat an army; take a town. For each, who learns of it within
  thirty days and what each does in the season, beside the same world without the event. Today: after two dukes were
  killed nobody learned of either death in two seasons and nobody claimed; a lord is not told their town has fallen;
  both sides are told the field was "won". Then MEASURE's reading over three worlds: the share of acts in the last
  year that answer a great event is no lower than in the first. Control: the same events with the prompt rows
  removed.
- **Owns.** `rosters.yaml`: `witness_channels.event_reach` for `field.lost`, `field.unopposed`, `army.arrived`,
  `rung.seized`, `rung.razed` and `person.died`, and the `occasion_answers` rows that answer them;
  `queries/world_q.py::questions_for` (the stamps for those prompts only); `verb_table.yaml`: what `march` emits to
  each side; `loop/effects_combat.py::_eff_march` (after TAKEN TOWN and WOUNDS have landed in it) only as it names winner and loser, and whom the loser's grudge is
  toward (the victor, not only the victor's house).
- **Waits for.** NEWS (riders), SUCCESSION (what an heir can do), WOUNDS (who is taken).
- **Wrong if.** More than one named person in ten is prompted by a great event in an ordinary season; a prompt is
  answered by the same act whatever the event; or the answers stop after the first year.
- **Rests on.** A-33 (how a death travels: to those present or told, and it is the prompts that then carry it); A-32;
  D4 ("town-fall news to its lord should use the same riders"); Jordan's narrative session; B7, reading 7.
- **Rows.** `KNOW-005`, `WAR-002`, `WAR-017`, `CHO-008`, `WAR-030`, `WAR-087`, `WAR-135`, `CRT-012`, `CRT-047`,
  `KNOW-016`. **Moves:** yes.

---

## 2. The repairs the chains stand on

### OFFICIALS · track: offices · M · first landing
**Corrected in part 11, section 5:** "half stops below" is struck.
- **Notice.** Under every leader there are people who deal with most of what comes to the office, more of them at each
  rung down. A territory has its lord's office: one body, with one or two named faces, that judges local matters, so
  a village's plea stops there first and only what is most serious climbs. The King's household (steward, marshal,
  treasurer, spymaster, clerk) is sworn to the crown, and the cardinals to the Confessor. Hearths need nobody. (Handing a holding to a deputy, a representative for each settlement, and the officials' lines
  are DEPUTIES', in the third landing.)
- **Run.** Three worlds, one season: what reaches the King, and what stops below. Today 753 things reached the King in
  one season, 557 asked nothing of them and about 25 were real decisions; 18 petitions were filed, one carried and
  none decided; settlements, communities and hearths hold almost no officials. After, counting only what asks something of the King (about 196 of the 753): at
  least half stops below. News that asks nothing is not counted and not reduced: Jordan chose that everyone hears
  of offices changing (A-32), and a card that made the King know less would be wrong. Control: the same worlds with the territory offices' power to judge removed.
- **Owns.** `boot/realm.py` as it swears households and seats the territory offices; `offices.yaml` and
  `governance_spine.yaml`; `state/gate.py`: `BENCH_BASIS`, `may_sit`; `queries/world_q.py::establishment_of`;
  the `occasion_answers` row and the stamp in `queries/world_q.py::questions_for` by which a plea calls on the
  territory's office.
- **Its parts, in order.** (1) The territory's office and its power to judge local matters. (2) The households sworn.
- **Waits for.** Nothing. PLEA's fifth part (who hears) waits for it.
- **Wrong if.** Every plea still climbs to the top; the top hears of nothing; a leader cannot look past an official;
  the count of named people rises by more than a handful; or a season takes noticeably longer.
- **Rests on.** Jordan, 26 December: ED-FA-0107 (officials at each rung, more lower down), ED-FA-0109 (settlements and
  communities have one representative), ED-FA-0111 (hearths stay and need nobody), and the directions ED-FA-0106
  (only the most critical reaches a leader), ED-FA-0108 (institutions with one or two named faces), ED-FA-0110 ("we
  don't need a million random characters"). Older, recorded late: ED-SE-0101 (a title at every rung), ED-SE-0103
  (generic offices from hearth to realm first), ED-FA-0104 (leaders assign others to govern their holdings). The
  design is section 5 of `proposals/2026-12-26-detail-and-playability.md`, a recommendation, taken here.
- **Rows.** `PLAY-27`, `PLAY-28`. **Moves:** yes.
- **For Jordan to correct.** Who decides what is critical (as built: the official, by their own loyalties).

### DEPUTIES · track: offices, after MOTION · M · third landing
- **Notice.** A leader may hand a holding to a deputy or a council to govern in their stead. Each settlement and
  community has one representative, who is a name until someone deals with them.
- **Run.** World 0: a duke hands one province to a deputy; pleas from it stop at the deputy; the duke can take one
  back. And the count of named people before and after (it should rise by a handful at most). Control: the same world
  with the holding not handed over.
- **Also (the content register, 28 December).** Someone raised from a crowd takes that crowd's creed and one want of their own, about the place or the patron they were
  raised by, written in `loop/census.py` where they are made.
- **Owns.** The act of handing over a holding (in `loop/effects_governance.py`, beside conferral) and its row in
  `verb_table.yaml`; `cohorts.yaml` (a spokesman's name on each crowd; the four settlements with no crowd gain one);
  `loop/census.py` as it makes a spokesman a full person when dealt with.
- **Waits for.** OFFICIALS, JOINING (the way of raising someone).
- **Wrong if.** A leader cannot look past a deputy; the count of named people rises by more than a handful; or a
  season takes noticeably longer.
- **Rests on.** ED-FA-0104 (leaders assign others to govern their holdings); ED-FA-0109, ED-FA-0110, ED-FA-0111.
- **Rows.** None of its own. **Moves:** yes.

### NEWS · track: aftermath · M · first landing
- **Notice.** What is announced to the realm goes out by riders and is told in each town the day they arrive; everyone
  in the town hears it. You can have a word in passing with anyone who does not stand above you. You learn at once
  that your letter was sent, and its outcome when word comes back.
- **Run.** World 0, one season: who holds each kind of public news at the season's end, and how often a stranger no
  nearer knew first. Today a founded office reaches 13 of about 97 people and a decree 15; a stranger knew first in 14
  of 37; 79 in 100 miss an emptied seat. The trial read 82 and 87, and 1 of 41. And news passed on in a season: today
  62, 47, 34 in three worlds; the trial 103, 111, 98. Control: the pace set to nothing.
- **Owns.** `loop/post.py` (everything whose reach is the realm travels by town; the slip in `send` that hands news to
  everyone who missed it goes; the writer becomes a reader of the outcome, there and back); `notice.py` (news that
  reaches you as news is not rolled for); `queries/world_q.py::officers_heard_of`; the list of public news in
  `rosters.yaml` (`pursuit.moved` and `dispensation.ignored` leave it); the unused "local" arm of `seat_news`.
- **Waits for.** Nothing.
- **Wrong if.** Fewer than three in four hold an emptied-seat news thirty days after; fewer empty seats are claimed
  than today; a person learns of their own dismissal after a stranger further off; someone with no office gets a word
  with a duke without asking; or meetings held by office-holders fall by more than a tenth.
- **Rests on.** D4, D1, D8 part b; A-32; A-33.
- **Rows.** `KNOW-021`, `KNOW-027`, `CRT-001`, `KNOW-054`, `SEAT-008`. **Moves:** yes.

### LEVY · track: stores · M · first landing
- **Notice.** A lord can take grain from land they hold and govern, a quarter, a half or all of a store, without
  anyone's leave. The town may resist, hide grain, ask to be spared for a year, or shut its gates. On land that is not
  theirs a lord can take only by a counted vote of Parliament. An officer can levy only where the holder of the seat
  they serve holds the land. A refused levy says what was short.
- **This reverses a recorded decision.** A ruling made on Jordan's delegation on 12 December (ED-WR-0025, item 1) kept
  the rule that every levy needs a council's leave. This plan supersedes it on adoption, and LEDGER writes that row.
  Section 3 below gives the reasons. Jordan may put it back.
- **Run.** Three worlds, four seasons: levies tried, taken, **and the grain they brought in**, beside what lords'
  armies abroad ate. Today 26 of 26, 24 of 24 and 17 of 17 are refused for want of leave in the first season, and the
  duchies' grain falls from 1,040 to 619 in three seasons with nothing refilling it. With the leave merely removed
  (the critic's run, three worlds, two seasons): 151 tries, 33 taken, one unit of grain each, while the dukes' stores
  fell by 170 to 390. So removing the leave is not enough, and the amount is the test. Control: the same worlds with
  the leave restored; and with the amounts left at one unit.
- **Owns.** `loop/effects_governance.py::_eff_requisition`; in `rosters.yaml`: `consent_acts` and `amount_shares` (a
  levy asks for a quarter, a half or all of a store); in `queries/world_q.py`: `consented`, `needs_count`,
  `confirming_resolutions`, `rungs_lacking`, `seat_treasury`, `matters_awaiting`; the `requisition` row of
  `verb_table.yaml`, its `licence` conjunct and its stake; `decision/options.py::_derive_operand`,
  `::_from_shortfall_about` (a levy is netted against newer news and against what others have taken).
- **What changes.** (1) On land the lord holds and governs: no leave. (2) On land a deputy or vassal governs for them:
  the levy is an order the deputy obeys, refuses or ignores. That comes with ORDERS in wave 3; until then it works as
  on the lord's own land. (3) On land that is not theirs: only with a counted vote of Parliament, which keeps
  Jordan's "licence by count" where its design says it checks a ruler, another person's holding. (4) An officer
  levies only where the holder of the seat they serve holds the land (13 of world 0's 20 tries were on towns someone
  else held, and two of the three that worked were the King's steward and marshal taking from a cardinal's town).
  (5) Amounts of a quarter, a half or all. (6) The odds of a levy are found again. (7) A refused levy says what was
  short.
- **Waits for.** HEADCOUNT. It does not wait for OFFICIALS.
- **Wrong if.** Over four seasons levies put back less than half of what lords' armies abroad ate; lords empty their
  own towns (a town levied goes hungry in more than one case in four); no levy is ever resisted; or an officer takes
  from land their lord does not hold.
- **Rests on.** The critic's reading of both versions (section 3); the coordinator's decision to supersede
  ED-WR-0025; A7 as corrected; B4 (a town's remedy is "take nothing from us for a year"); ruling A-116. **The critic
  ran only the removal of the leave. Nobody has built or run this version.**
- **Rows.** `CRT-009`, `CRT-032`, `FOOD-030`, `FOOD-018`, `FOOD-066`, `WAR-132`, `CHO-005`. **Moves:** yes.
- **For Jordan to correct.** The three amounts; whether to put the leave back.

### SUPPLY · track: stores, after LEVY · M · second landing
- **Notice.** An empty store does not stop an army setting out. It stops it staying: abroad it eats from its lord's
  stores, and when they cannot feed it, the hungry men go home.
- **Run.** World 0: Varfell keeps 3,750 men abroad; today the store runs 240 to 31 in two seasons and nothing follows.
  After: the men unfed are written off the army as fled. Over eight seasons, three worlds: at least one army leaves
  enemy land for want of food, and not every army abroad melts in its first season. Control: stores set full.
- **Owns.** `loop/matter.py::_standing_ration` (its off arm deleted; the shortfall taken from the army's row);
  `data/fixtures.py`: `field_provisioning` and its bound, deleted; `seam/wrappers/mass_battle.py::provision_input`
  and its debit at the battle, deleted.
- **Waits for.** LEVY (something must refill a lord's store), FIELDS (the harvest is found again with armies eating),
  TOWN WALLS.
- **Wrong if.** No war outlasts a season because stores are empty everywhere. This card is worth nothing until LEVY
  brings in real amounts: it is read only after LEVY's own bar is met.
- **Rests on.** A7 as corrected; ED-SE-0097, ED-SE-0098; ED-MB-0103 (a soldier abroad eats as ten townspeople: kept).
- **Rows.** `WAR-036`, `WAR-124`, `WAR-096`. **Moves:** yes.

### FIELDS · track: land · L · first landing
- **Notice.** How much food a territory grows comes from three things a player can name: how much arable land it has,
  the time of year, and whether the season's weather was good, ordinary or bad. The harvest comes in autumn. Soil does
  not wear out. A town that has lost people to a levy or a plague is "short of hands" and brings in less, and says so.
  A storm takes a fifth of what a harbour has and the townspeople mend it, sooner if their lord orders it. A town
  grows only when there is a year's food in store. Left in peace, the realm holds steady.
- **Run.** The famine run, three worlds, ten seasons, nobody acting, counting starving towns each season. Reported
  today: world 0 gives 0, 0, 0, 0, 18, 14, 19, 26, 21, 26 of 41; world 2 gives 0, 0, 0, 0, 0, 17, 23, 24, 19, 19;
  world 1 none; and none anywhere with the table of hands switched off. After: no starving town in ten seasons of
  peace in any of the three, **and** a town that has lost half its people does go short. Then the peaceful control of
  decision B5: crowds only, 48 seasons, heads no lower than they began. Control: each of the card's changes removed in
  turn.
- **Owns.** `loop/matter.py`: the wear step, the growth step, `_card_site_band`; in `rosters.yaml`: `season_terms`,
  `season_band_factors`, `site_yield` (food), `wear_per_season`, `cohort_moves` (the townspeople may `restore`);
  `data/fixtures.py`: `labour_mode`; `deck/weather.yaml`: the storm row; `order_kinds.yaml`: the order to mend, offered.
- **Its parts, in order, landed as one change.** (1) The year: the same yearly total, brought in at the autumn
  harvest. (2) Weather as good, ordinary or bad. (3) Fields no longer wear; built things that produce (a harbour) are
  harmed only by events, and mended. (4) The table of hands is replaced by one named state, "short of hands". (5) The
  storm as a share. (6) Growth on a year's store. (7) **The harvest is set again**: the smallest whole number at
  which a realm left in peace holds steady for twelve years and its towns still grow, found by running; then found
  once more by SUPPLY when armies eat.
- **Two warnings from the report that came with the rulings.** The table of hands is what makes famine happen at all
  today, so it cannot be removed without the harvest being set again in the same change. And the one winter setting
  already in the code starves 27 towns in the first winter: the yearly cycle is built here from the yearly total, not
  by switching that setting on.
- **Waits for.** HEADCOUNT.
- **Wrong if.** A hungry season comes before the twelfth year of peace; harbours average under 800; a town that lost
  half its people brings in as much as before; with everyone acting over eight seasons no town goes hungry at all; or
  hunger is blamed on "more mouths than food" more often than on war and bad years together.
- **Rests on.** ED-SE-0106 (Jordan, 26 December: arable land, the year's cycle, good, neutral or adverse weather;
  "we don't need to know about corn breeds or soil conditions"), which is later than ruling A-54's four grades of
  weather and replaces them as far as food goes, and which removes field wear from decision B1. What stands of the
  decisions: B1's storm and mending for harbours; B5's growth on a year's store and its rule for finding the harvest
  (its figure of 48 was found under the table of hands with nobody acting, and is found again); B7's readings 1 to 3;
  ED-SE-0097 (food "will interact with cohort size"); ED-SE-0098.
- **Rows.** `FOOD-002`, `FOOD-003`, `FOOD-006`, `FOOD-011`, `FOOD-015`, `FOOD-016`, `FOOD-009`, `FOOD-026`, `PLAY-22`.
  **Moves:** yes.
- **Open with Jordan; built as recommended and marked.** Whether a town that loses people should grow less at all. As
  built: yes, as the one state "short of hands". If no, part 4 is a deletion and the harvest is set a third time.
- **For Jordan to correct.** A fifth for a storm; the harvest; how much arable land each territory has; and the size
  of towns: 53 of 54 crowds are two heads, so a town cannot shrink and dies whole. Larger towns are carried by LAST
  WORD, because they touch levies and battles.

### MATERIALS · track: land, after FIELDS · M · second landing
- **Notice.** Each territory has a level of wood and a level of iron: none, some, lots. "Lots" is a surplus to trade,
  "some" is enough for itself, "none" must trade for it. Nothing is mined, counted in the ground, grown or run down.
  Building something that needs iron needs iron at home or a road to it that is not cut. A smithy offers arms where
  its territory has iron or can get it. The player reads it on the map: "no iron here".
- **Run.** World 0: what the map says of each territory, and one building that needs iron tried in a territory with
  none, with its road open and then cut by a war. Today mines yield counted ore and timber at a fixed five to one, wear
  out and need crews; the five smithies can make nothing, the making act is switched off, and no fight reads "arms".
  Control: the same building with iron at home.
- **Owns.** In `rosters.yaml`: `matter_kinds`, `site_kinds`, `site_yield.seam`, `site_crew`, `works_cost`, `recipes`,
  `site_endowment`; `data/fixtures.py`: the `craft` entry of `withheld_verbs`; `loop/effects_economy.py::_eff_craft`;
  `queries/world_q.py::makeable`; `valley.yaml`. Most of this card is deletion.
- **What becomes of pull request 909 and the smith's held card.** Closed. They offered a making act that turned
  counted ore and timber into arms; Jordan's ruling removes the counting. What they wanted, that a smithy matters, is
  met here by what a smithy offers.
- **Waits for.** FIELDS (same file).
- **Wrong if.** A player cannot say in one line why something could not be built; or cutting a road never costs anyone
  iron in three worlds over eight seasons.
- **Rests on.** ED-SE-0105 (Jordan, 26 December: "we can just say some territories have lots of wood and some have
  lots of iron"). The reading that the same holds for stone, clay and the like is marked in that row as an assumption.
  The grain needed to found a new hearth stays.
- **Rows.** `FOOD-008`, `FOOD-019`, `FOOD-027`, `FOOD-032`, `PLAY-21`. **Moves:** yes.
- **For Jordan to correct.** Which territories have lots, some and none.

### TOWN WALLS · track: field · M · first landing
- **Notice.** Every held town is defended by its own people on its own walls, whether or not anyone of name is home,
  so taking one needs an army. A person of name is one fighter who brings only the soldiers on their army's paper and
  their own guard. Nobody without men is offered a march. The townspeople's dead are written down.
- **Run.** Three worlds, four seasons: marches that reached a target, with soldiers; towns defended. Today, in three
  seasons: 60 marches, 1 with soldiers, 47 meeting nobody; 26 of 37 held towns with no defender; three nobles alone
  take a walled town 42 times in 42. The trial read 0 of 42. Control: the same worlds with the town's people taken
  off the walls.
- **Owns.** `loop/sides.py::sides_of` (who defends); `seam/wrappers/mass_battle.py::resolve`, `::field_input`,
  `::squad_field`, `::squad_input` (the unit of a thousand made for each person of name is deleted where either side
  has soldiers); `queries/world_q.py::fields_in_reach`, `::field_defender`, `::march_origin`, `::marches_into`;
  `loop/encounter.py::_march_off` (a march refused the moment it is given does not use up the province's one march).
- **Waits for.** OCCUPATION. It does not wait for UNIT SIZE: if that card is late, this one is built and read on the
  battle as it stands on `main`, and its reading is taken again when UNIT SIZE lands.
- **Wrong if.** A march by people without soldiers still takes a town; or an army three times the defenders' number
  loses more storms than it wins.
- **Rests on.** A1 as corrected; A6; A-68 (the entry is judged first); ED-MB-0171 ("casualties would be written on
  both sides"); v17's unbuilt WAR/4, carried here.
- **Rows.** `WAR-003`, `WAR-004`, `WAR-011`, `WAR-012`, `WAR-014`, `WAR-024`, `WAR-063`. **Moves:** yes.
- **For Jordan to correct.** One townsman in ten on the walls.

### RESERVES · track: battle, straight after UNIT SIZE · M · first landing, if UNIT SIZE has landed
- **Notice.** At each lull every commander, played or not, may send in a reserve, relieve a tired unit, press or
  withdraw. An unused reserve holds an army only until the next lull: then it goes in or the army leaves.
- **Run.** Three units in line and one held back against four in line, both ways round: on `main` the side with the
  reserve wins 1 and loses 12; with UNIT SIZE alone, 9 and 25. After: it does better than the same men all in line in
  a long fight. Control: commanders silenced. It follows UNIT SIZE at once because a reserve loses until commanders
  are asked.
- **Owns.** `rosters.yaml: window_responses`; `data/fixtures.py`: `npc_decider_roles`;
  `seam/wrappers/mass_battle.py::_field_decider`, `::field_estimate` (twelve samples no longer share one stream of
  chance); `modules/mass_battle/massbattle.py::_lull_behaviour`, `::_apply_window_action`.
- **Waits for.** UNIT SIZE.
- **Wrong if.** An army keeping a reserve loses to the same army all in line more than two times in three; or the
  marshal's fall-back order still changes fewer than one battle in ten.
- **Rests on.** A9 step 2; A8 as corrected (the lull rule binds players too). It settles one of the four settings
  shipped off (`npc_decider_roles`): on.
- **Rows.** `WAR-054`, `WAR-056`, `WAR-074`, `WAR-075`, `WAR-070`, `MBS-2`, `MBS-3`. **Moves:** yes.

### ARMIES · track: field, after ROAD AND HOME · L · third landing
- **Notice.** Each power starts with the army written for it, the Church among them, raised in its own province.
  Raising a unit is one order ("a unit of this kind and size from this territory") with **one roll, for how many men
  come**; its dead are that territory's dead. Men on an army's paper are in units and can fight.
- **Run.** Three worlds as built: armies by power, and men in units. Today 3, 1 and 2 army records of 10 powers, with
  2,750, 0 and 0 men in units; 1,225 to 3,750 men a power start unassigned and cannot fight. After: every power that
  should have an army has one, the same at every seed, with every man in a unit. Then one order raising a unit, in
  three worlds. Control: the unchanged tree.
- **Owns.** `boot/army_presets.py::install` and `boot/realm.py::build_realm` as it builds armies (written, not
  diced); `loop/effects_army.py` (`_eff_recruit`, `_eff_form_unit`, `_eff_assign_troops`, `_eff_disband_unit`,
  `_eff_discharge_troops`; REFUSALS owns `_apply` in the same file); the rows for raising and forming units in
  `verb_table.yaml`; `modules/mass_battle/armyrecord.py::fielded`; `seam/wrappers/mass_battle.py::_order_of_battle`;
  the prompts that make the army acts chosen, in `rosters.yaml: occasion_answers`.
- **Waits for.** TOWN WALLS; REFUSALS for `_apply`. Until it lands, towns are defended and armies are as they stand
  today, so TOWN WALLS' readings are taken again after it.
- **Wrong if.** An organised army is smaller than the unorganised muster it replaces; or the men raised are always
  exactly as many as asked.
- **Rests on.** A1 (armies written into the world; men formed into units); ED-MB-0101 (armies are at least a
  thousand); ruling A-24 (what is in doubt is drawn: the one roll stays); v17's unbuilt ARMY/4, carried here. ARMY/4
  failed its own test once and was reverted (kept at `1c2164ea`); read why before starting.
- **Rows.** `WAR-001`, `WAR-005`, `WAR-031`, `WAR-065`, `WAR-092`, `WAR-121`, `WAR-137`, `PLAY-23`. **Moves:** yes.
- **For Jordan to correct.** The armies each power starts with, the Church's and the Löwenritter's among them.

### TAKEN TOWN · track: field, after TOWN WALLS · S · second landing
- **Notice.** An army that wins a town is asked that day whether to keep it, hold it or leave. A town kept changes
  hands, and the seats that stand on that town alone close.
- **Run.** Three worlds, four seasons: towns that changed hands after a battle. In decision A's trial no winner held
  the town at the end of the third season. After: in at least two of three worlds a town changes hands by force and
  is still held a season later. Control: the same worlds with the question removed.
- **Owns.** `loop/effects_combat.py::_eff_march` as it hands over a won town (TOWN WALLS and WOUNDS have landed in it;
  AFTERMATH takes another part of the same function after this card); `verb_table.yaml`: `seize_place`;
  the `revocation` rows of `offices.yaml` for seats that stand on one town.
- **What the loser keeps.** Whoever held the town is the one who lost it, so WAR AND PEACE's aim "a place lost before" is
  open to them, whether or not a war was declared and also where they keep a wider seat. Today a duke who loses one
  town of a duchy gets no claim from it. This card records who lost the town in a form that card can read.
- **Waits for.** TOWN WALLS.
- **Wrong if.** No town changes hands by force in two of three worlds over four seasons.
- **Rests on.** A1 as corrected (the army that wins a town is asked that day); ruling A-66.
- **Rows.** `WAR-018`, `WAR-039`, `WAR-064`. **Moves:** yes.
- **For Jordan to correct.** Which seats close with a town.

### ROAD AND HOME · track: field, after TAKEN TOWN · M · second landing
- **Notice.** Two enemy armies that meet on a road fight there, for no land; either commander may turn back instead,
  on what they believe of the other's strength. A beaten army, like a drawn one, is home the same day, tired, and does
  not march again that season; if its own town has just been lost it goes to the nearest town its side still holds. A
  march takes only those who serve in it: soldiers, officers, and people sworn to the one who marches. Everyone else
  of name is asked.
- **Run.** By hand: two hosts on one road, each direction; today whoever did not declare turns home whatever its size.
  Three worlds, four seasons: people of name on the road with a march they neither ordered, swore to serve nor hold a
  post in (today the King, the Queen, the heir and the steward go with the marshal; 67 carried off in 32 seasons).
  Control: the unchanged tree.
- **Owns.** `queries/world_q.py::gives_way`, `::withdrawal_rung`, `::withdrawals`, `::seat_people_at` (its first half,
  for a march); `loop/encounter.py` (host against host); `loop/sides.py::sides_of` (who sets out; taken over from TOWN
  WALLS once that has landed); `references/troops.yaml`: `fatigue.carry` on and its off arm deleted.
- **Waits for.** TOWN WALLS (same functions) and TAKEN TOWN.
- **Wrong if.** Armies that meet turn back nine times in ten; an army beaten on the road still reaches its target; a
  beaten army marches again the same season; beaten powers, unable to march, lose every war in which they lose one
  battle; or armies stop marching because no commander ever has one.
- **Rests on.** A4, A5 as corrected, A10; D12 line 2 ("everyone of name is asked"); A-67 to A-70; A-22.
- **Rows.** `WAR-037`, `WAR-016`, `WAR-053`, `WAR-088`, `WAR-099`, `WAR-097`. **Moves:** yes.

### WOUNDS · track: people · M · first landing
- **Notice.** A wound is near death, badly hurt, hurt or sound, and mends one step each whole season without a new
  hurt. Near death you keep to your bed: callers, letters and orders, but no travel, march, fight or duel. A duel on
  agreed terms never kills and never leaves anyone near death; only a fight to the death can mark for life, once. A
  battle never kills a person of name; each of the beaten makes one roll to get away, and those who fail are held at
  the seat of the winner's commander. In an arrest or in self-defence, where nobody agreed to terms, a person beaten
  down may die, seldom.
- **Run.** Three worlds, three seasons: people of name near death at each season's end, and marked for life. Today 10,
  9 and 7 of 46 near death, and 9, 6 and 6 marked; replaying the same hurts at a step a season gives 4, 2 and 6. By
  hand: a lost battle with three people of name on the losing side; someone is taken, and is held by the winner and
  not sent to a court of the enemy's. Control: the unchanged tree.
- **Owns.** `loop/matter.py`: the body pass (`recovery_step` deleted); `loop/effects_combat.py::_marks`, `::_harm`,
  `::_eff_capture`, and in `::_eff_march` what a lost field does to its leaders; `queries/world_q.py::
  _nearest_custody_seat`; one question, "can this person leave where they are", asked wherever the code asks whether
  someone is in custody; `rosters.yaml: context_terms` (the lines for crime, defence and seizing a person);
  `write_matrix.yaml`: the row that lets a lost field open custody.
- **Waits for.** Nothing to start. Two functions are shared and land in order: `loop/matter.py`'s season pass after
  FIELDS, and `_eff_march` after TOWN WALLS. Its escape roll is seen in play only once TOWN WALLS has landed.
- **Wrong if.** After eight seasons more than one person of name in ten is near death at a season's end; nobody is
  taken in any lost battle, or most are; a duel on agreed terms kills anyone; arrests and self-defence kill more than
  one named person in twenty a year, or nobody dies by violence in eight worlds; or a captured ruler's realm carries
  on as if nothing had happened.
- **Rests on.** A2 (and ED-898: battle never kills the named); C7 as corrected (someone who fails in an attack on a
  guarded person is caught and lives, by A-96); A-125; D12 line 1.
- **Rows.** `DUEL-001`, `DUEL-012`, `DUEL-014`, `DUEL-015`, `WAR-013`, `WAR-038`, `WAR-042`, `WAR-043`, `WAR-086`,
  `CRT-008`, `WAR-118`. **Moves:** yes.
- **For Jordan to correct.** The difficulty of getting away; three in ten.

### SUCCESSION · track: houses · L · first landing
- **Notice.** News that a seat is empty reaches everyone. A refused appointment no longer reads as a post filled. When
  a holder dies their lands go with the seat: to family first, in the order already built; where a great house has no
  heir, its own officers contend for the seat and no outsider may fill it while one of them lives. The Queen's title
  is the widow regent's.
- **Run.** Kill the Duke of Varfell and the Duchess of Hafenmark on day 1 of three worlds; four seasons. Today, in
  world 0 after two seasons: 10 of 18 provinces and 23 of 40 towns with no holder, nobody claimed, nobody learned of
  either death, and the only attempt was the King's offer of Varfell to an outsider. After: each seat is claimed by at
  least two of the house's people in most worlds and stands empty no more than two seasons. Control: the same deaths
  on the unchanged tree.
- **Owns.** `queries/world_q.py::heir_of`, `::inherited_from`, `::estates_named`; `queries/person_q.py::vacant_named`,
  `::_kinds_of_tenure`; `state/gate.py::may_fill`, `::death_subjects`; `loop/matter.py::_die` (each post's emptying is
  its own news); `loop/effects_governance.py::_eff_succeed`; `rosters.yaml: successions` (the hand-written Hafenmark
  row is deleted); `offices.yaml: off_widow_regent`; the branch of `decision/options.py` that offers a dead person's
  lands. *Added by part 9:* one value, the age of majority, drafted at 16 `[ASSUMPTION; Jordan to correct]`,
  so that the regency this card builds for a child heir ends; today the age is named and never set.
- **Waits for.** Nothing. NEWS makes its news travel better; it does not wait.
- **Wrong if.** A seat with living officers stands empty more than two seasons in most worlds; the same office always
  wins; fewer than two people ever claim one seat; or a king who abdicates claims the throne again.
- **Rests on.** C1; A-58, A-19 (the King's own list stays), A-32; the widow-regent ruling.
- **Rows.** `CRT-002`, `CRT-003`, `CRT-011`, `CRT-034`, `CRT-055`, `CRT-056`, `CRT-087`, `CRT-063`. **Moves:** yes.

### JOINING · track: houses, after SUCCESSION · M · second landing
- **Notice.** To join a house you go to its head, or to an officer the head trusts to fill posts, and ask; they say
  yes unless they think ill of you; taking the new pledge ends the old one in the open. Whoever may fill an empty post
  can raise someone from the people of that place, who then has a name, a home and a patron. Nobody appears unless
  someone chooses to raise them to an empty post, so empty posts are the limit; 94 at once stays as the outer bound,
  and the count of named people is shown at each point.
- **Run.** Three worlds, eight seasons: people who joined a house; empty posts at start and end; newcomers and the
  posts they hold. Today: 140 attempts to join in two seasons, none succeeded; the named cast only shrinks; empty
  posts rise from 3 to 6. Control: the same worlds with each of the two rows removed. **The time of a season is read
  beside it**, with the newcomers counted in the sum.
- **Owns.** `state/gate.py::may_admit`; `queries/world_q.py::admitted_to`, `admission_stands` (deleted);
  `loop/census.py::_individuate`; the candidate list for an empty post in `decision/options.py`; `verb_table.yaml`:
  `commit` (admitted).
- **Waits for.** SUCCESSION (same files).
- **Wrong if.** Nobody joins; more than one named person in ten changes side in a year; one house gains in every world
  while the others only lose; more posts are empty at the end than the start; newcomers hold more than a third of
  posts; or rulers raise strangers while people they like stand idle.
- **Rests on.** C2, C4; A-44 (the wider cast, Jordan, November); ED-WR-0103 ("not everyone has to belong to a
  faction"); ED-FA-0110 (no large numbers of characters nobody will meet: nobody is raised here except by someone's
  choice, and a crowd's spokesman is a name until dealt with); D11 as corrected (never fewer people choosing; if the time is not met, MEMORY moves forward).
- **Rows.** `BND-005`, `WLD-019`, `BND-051`, `CRT-022`, `WLD-056`. **Moves:** yes.

### OWN DEED · track: people, after WOUNDS · M · first landing
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** A deed belongs to whoever did it. Being refused friendship no longer makes you like the refuser; being
  appointed is the giver's deed. Losing an argument, a duel, a case or a vote leaves a mark on what the loser thinks
  of the winner. A ruler fills posts from their own people first, and someone in arms against them comes last, behind
  a stranger; a player may still name an enemy and is told what that is.
- **Run.** MEASURE's reading on world 0: play a refusal of friendship, a lost argument and a lost duel each to both
  outcomes; today none moves what the loser thinks. And three worlds, one season: the King's appointments. Today 24
  of 30 go to two rivals, 8 to someone at war with the King that day; the trial read 9 of 28. Control: the unchanged tree.
- **Also (the content register, 28 December).** A commander whose part of the field broke, rallied or took prisoners is judged for it by those who were there; the field
  already records which.
- **Owns.** `queries/person_q.py::attributed_deeds`, `::regard_parts`, `::_kind_engages`; the scoring of `confer` in
  `decision/choose.py::stance_term`; the rows of `rosters.yaml` that judge a lost contest.
- **Waits for.** WOUNDS, only because one session builds both; FORMS has left `decision/choose.py`.
- **Wrong if.** More than one appointment in ten goes to someone at war with the giver; more than one in four to
  another house; no foreigner is ever appointed; or a grudge makes a hostile act against its object less likely (today 28 kinds of act, fighting and marching
  among them, are likelier against someone you hold a grudge toward; that must stay so).
- **Rests on.** C8 as corrected ("mend it where it arises: for every deed and not only appointments"); V2 rows 4 and
  9; A-105, A-24, A-103.
- **Rows.** `BND-030`, `BND-008`, `BND-018`, `SEAT-002`, `CRT-028`. **Moves:** yes.

### WANTS · track: people, after OWN DEED · M · second landing
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** Every named person wants something that is about a real person or place, and opens the season with it
  unless called to something. Their own want counts for more than the call of office and less than a wrong just done
  to them. A want can be met, and lost. Nobody's want is a place they have never heard of. Every act says something
  about a person's nature, so that nature can show in any choice.
- **Run.** Three worlds, four seasons: the share of acts aimed at the thing wanted. Today about one choice in 80 is
  for a person's own want, and 6 to 8 acts in 100 touch the wanted thing; the trial read 46 opening turns of about
  225 and 9 to 10 in 100. Today 12 wants are named in the text of old test requirements and 34 are dealt out in list
  order. Control: the dice re-rolled with nothing changed (it reads as today).
- **Also (the content register, 28 December).** When a person's want is met or lost, their written second aim takes its place, so that nobody is left wanting nothing.
- **Owns.** `npcs.yaml`: the column of wants, each as a row saying whom or what, for or against; `goals.yaml`: the
  rows for wants; `decision/choose.py::aim_term`, `::goal_lean`; `queries/world_q.py::aim_state` (an aim counts only
  if it became true while the game was being played); `boot/realm.py::seed_goals` (the dealing-out is deleted; and a
  card's own goal, aimed at one office, gives its dislike to whoever holds that office).
- **Waits for.** OWN DEED (same file); AIMS.
- **Wrong if.** Acts at the wanted thing stay under 8 in 100 or pass 25; post-holders answer their superior's orders
  noticeably less; two people with opposite wants act alike; or the Duke of Varfell has still "won" before the first
  turn.
- **Rests on.** C6 as corrected (the order of the weights is a session's proposal; Jordan's words are "smaller spans
  hold harder"); R25; D12 line 9; ED-SE-0100 (an office informs the choices available; this card removes none).
- **Rows.** `CHO-012`, `CHO-013`, `WLD-008`, `WLD-001`, `WLD-004`, `WLD-011`, `WLD-039`, `CHO-015`, `CHO-032`,
  `BND-013`. **Moves:** yes.
- **Also owns.** `rosters.yaml: tables.alignment` (the 21 acts with no conviction cell gain one);
  `references/npc_registry.yaml` for the three ruled Restoration figures (Solberg, Erikssen, Katri Voss).
- **For Jordan to correct.** The seventeen wants that name nobody, each written in and marked; the weight; the
  conviction cells.

### MEANWHILE · track: seat · S · first landing
- **Notice.** After Continue the game comes back sooner: the others work out what they will do while the player reads
  and decides. If the player is quicker than the machine they see a bar that names the day. Nothing that happens
  changes.
- **Run.** World 0, seated, seasons 1 to 4 on the tree after SPEED: the wait after each press of Continue. Reported
  today: about 9, 18, 25 and 30 seconds. After: only carrying out and news wait on the player, about three tenths of
  that. Control: the fingerprint of every season is identical with and without the change
  (`tests/test_rem31_grid_suspension.py` already holds that the order of asking cannot change the season).
- **Owns.** `harness/play_surface.py`, the order in which the seated person and the others are asked.
- **Waits for.** SPEED.
- **Wrong if.** Any fingerprint differs; or the wait in season 4 is still over ten seconds.
- **Rests on.** D11 step 1; the coordinator's card "the others choose while you decide".
- **Rows.** None of its own: it closes the player's half of SPEED's row on a slow season. **Moves:** no. That is its
  test.

### WORDS · track: words and deck · L · first landing
- **Notice.** What was said can be read as a sentence. A claim says who did what to whom, and where: "Arnlod Olafsson
  says the Confessor wounded Yrsa Vossen at Grauwald." A decree says what it grants or orders and to whom: "The King
  orders Duke Baralta to send grain to Valorsplatz." A petition says who asks, of whom, for what, and why: "The
  people of Auerheim ask the Duke to mend the harbour; they are hungry because the storm broke it." Today the King's
  decree to Baralta reads "Yrsa Vossen failed to forgive". The chronicle names places and
  people, never an id or a blank, and tells a season by what led to what, not by its rarest event. A capital's fall
  reads larger than a failed lesson. An act records what prompted it and why the person chose it.
- **Run.** Three worlds, four seasons, the chronicle of each: lines with a blank or an id (today one line over four
  seasons, with a blank place name and raw ids); and the share of lines a reader with no knowledge of the code can
  restate correctly, taken on twenty lines by one reader. Control: the unchanged tree, same lines.
- **Owns.** `telling.yaml` (the templates); `harness/chronicle.py`, `harness/act_render.py`;
  `loop/resolve.py::_opening_of` (the prompt is looked up by the occasion's name, not its class);
  `decision/choose.py`, only the record of the term that decided a choice; the place names and descriptions the loader
  reads. *Added by part 9:* the names of posts as well as of places (`offices.yaml: post`), and the printing
  of a person's title, which nothing prints today.
- **Waits for.** Nothing. Its one line in `decision/choose.py` lands after FORMS. It is in wave 2 so that the readers
  who follow the chains at point 2, and Jordan, read them in sentences.
- **Wrong if.** A line names the wrong cause; or the same sentence serves two different events.
- **Rests on.** Jordan's narrative session of 26 December; ED-IN-0352 (legible plot points; the draw itself is not
  touched); the brief's ninth requirement.
- **Rows.** `WLD-003`, `WLD-007`, `WLD-013`, `WLD-021`, `WLD-034`, `SEAT-004`, `SEAT-009`,
  `WLD-031`, `KNOW-010`, `BND-012`. **Moves:** no.

### DRAW · track: words and deck, after WORDS · S · second landing
- **Notice.** Cards that can fall in one office fall about as often as cards that can fall in fourteen harbours. Some
  seasons bring fewer than three cards. No card falls on foreign ground where nobody in the realm meets it.
- **Run.** The draw alone, no effects, twenty seeds of forty seasons. Today the late ship falls 30 times in 40
  seasons and the Prince's schooling once. After: every card falls between three and nine times. Control: the same
  seeds on the unchanged tree; and the same seed twice gives the same draws.
- **Owns.** `loop/matter.py::draw_cards` (the card is drawn before its place), `::_recently_fallen`; one new value
  `card_rest_seasons` in `data/fixtures.py`; `PLACE_FINDERS` in `loop/matter.py` (foreign roots left out of every kind
  of place except `seat`).
- **Waits for.** Nothing.
- **Wrong if.** Any card falls more than once in four seasons on average; or a season with an eligible card in every
  family has none, in twenty seeds.
- **Rests on.** `content/03_machinery.md` item 2. **Rows.** `WLD-012`, `WLD-025`. **Moves:** yes.
- **For Jordan to correct.** Five seasons' rest.

### FIRST QUARRELS · track: words and deck, after DRAW · S · third landing
- **Notice.** A world may open with one of four old quarrels: the two that exist today, and *the family from
  Skogheim* and *whose walls*, which bring acts as the game stands. Each side holds its own account.
- **Run.** World 0 built with each of the two new quarrels, one season, beside the same season with none: for
  *Skogheim* ten acts against none in the author's trial (the wronged person questions the Inquisitor and five others,
  says aloud what was done, challenges and is refused). After: the same on the merged tree, with AIMS landed, so the
  wronged person still holds the aim at the season's end. Control: the same world with the quarrel's row removed.
- **Owns.** `deck/grievance.yaml` (two rows, with the sentences of `content/02_cards.md`); the stale comment in
  `tensions.yaml`.
- **Waits for.** DRAW (same session); AIMS.
- **Wrong if.** The quarrel is forgiven on day 1; or its aim follows the person after they lose the office.
- **Rests on.** ED-WR-0106 (Jordan, 26 December: the strife research and event decks go into v19); ED-WR-0077 (one a
  world, at the start); `content/02_cards.md` section 5 ("load two now, five later").
- **Rows.** `WLD-062`. **Moves:** yes, every world that draws one.

### REFUSALS · track: seat, after MEANWHILE · M · second landing
**Corrected in part 11, section 5:** what a refusal closes, and for how long.
- **Notice.** A refusal always says what was short, and your character then knows it: "needs 10 grain at Auerheim;
  it has 7". The chance shown is the chance of doing it well once allowed. An act already done well this season is
  not offered again as if new, and a refusal is remembered into the next season. A letter's outcome is shown when word
  of it has come back, not blanked.
- **Run.** Seated as the King in world 0, one season: refusals that reach the player with no reason, and acts refused
  twice for the same want with no news between. Today "found the hearth at Auerheim" heads the list at 100 in 100, is
  refused on day 1 with only an event name, and is listed again four times; officers posting soldiers are refused 43
  times of 57 with every printed condition true. After: none of either. Control: the unchanged tree.
- **Owns.** `loop/effects_founding.py` (every refusal carries what was read); `loop/effects_army.py::_apply` (the same
  for the army acts); `loop/resolve.py::_admits`; `harness/play_surface.py::_outcome`, `::_ended`, `::last_word`; the
  memory of what was refused and what was done, in `loop/driver.py` and `loop/deliberate.py`; `verb_table.yaml`: the
  `requires` rows of `found` and `build` (a building's cost is a stated requirement).
- **Waits for.** MEANWHILE (same file). It does not wait for FORMS.
- **Wrong if.** Any refusal reaches a player with no reason; or the same person is refused the same act twice for the
  same want with no news between.
- **Rests on.** D9; D8 part b; v17's unbuilt CHOOSE/2 (a refusal is remembered), carried here.
- **Rows.** `SEAT-005`, `CHO-011`, `CHO-035`, `KNOW-014`, `BND-036`, `WAR-020`, `WAR-033`, `WAR-094`, `WAR-107`,
  `WAR-115`, `WLD-052`. **Moves:** yes.

### WAITING · track: seat, after REFUSALS · S · second landing
- **Notice.** A player sees what waits on them: whatever a person has put to them and they have not answered. A lord
  sees the pleas put to them, and the towns that do not answer them and what each asked. A leader sees one line for
  each official each season: heard, refused, passed up, waiting; and may take a waiting matter, order the official,
  or dismiss them. A chain the player cannot see is not delivered.
- **Run.** Seated as a duke in world 0, one season with a hungry town in the duchy: the plea appears among what waits
  on them. Today that list holds only orders, challenges and replies to letters. Control: the unchanged tree.
- **Owns.** `harness/play_surface.py::answers_him`; `rosters.yaml: occasion_answers`, one mark on the rows where the
  occasion is a person's asking.
- **Waits for.** REFUSALS (same file). The officials' lines show once OFFICIALS has landed; the towns that do not
  answer, once RISING has.
- **Wrong if.** "Waiting on you" is empty in a season when somebody wrote to, visited or petitioned the player; or it
  runs past about a dozen entries at a stop.
- **Rests on.** D8 part a; the critic's change 5.
- **Rows.** `SEAT-011`. **Moves:** no world's results.

### OFFERS · track: seat, after WAITING · L · third landing
- **Notice.** The list shows what your character believes they can do. What they believe they cannot is folded away
  under "you cannot", with the reason. What they do not know is offered and says what it hangs on. Nobody is offered an
  act on a person they know to be elsewhere, a move to where they stand, rest they will be refused, service from
  someone who cannot give it, or a pledge to their own post. One act is one line, whichever of your offices does it.
- **Run.** Seated as the King in world 0, one season: acts turned away because the other person was known to be
  elsewhere, and the length of the list. Today 396 of 445 questionings are turned away for absence, 94 of 128 offers
  of friendship and 83 of 123 lessons; 9,452 of 77,326 options weighed named someone elsewhere; the King's list runs
  from 1,243 to 3,232 rows. After: under one act in twenty turned away for a known absence. Control: the unchanged
  tree.
- **Owns.** In `decision/options.py`: `_opening_set` (the reader that drops people found absent, widened to anyone the
  character's newest word puts elsewhere), `_stocked`, `_kin_wrong`, `_person_bags`; `decision/sheet.py::offer` (the
  withheld list gains acts ruled out by belief); `queries/person_q.py::faction_named`; `rosters.yaml: offer_needs`;
  `verb_table.yaml`: the `requires` rows of `move`, `migrate`, `tend`, `retain`, `oblige` and `seize` (taking a paper
  from someone's hands needs you to be there).
- **Waits for.** REFUSALS (same session); FORMS (the same list, after the ways of an act are settled).
- **Wrong if.** More than one act in twenty is turned away because the other person was known to be elsewhere; the
  list of unknowns is so long that it hides the choices; or an act a character could have done is no longer offered.
- **Rests on.** D9, D6; A-49; v17's unbuilt half of OFFER/3 (do not offer to hide nothing; held on five tests on
  `claude/offer-3`), which rides here.
- **Rows.** `SEAT-001`, `SEAT-006`, `SEAT-013`, `CHO-001`, `CHO-009`, `CHO-016`, `CHO-055`, `BND-004`, `BND-057`,
  `CRT-021`, `DUEL-023`, `FOOD-043`, `FOOD-065`, `KNOW-011`, `KNOW-028`, `WAR-120`. **Moves:** yes.
- **Checked against the code** (one reader, by reading, nothing run): of the 35 rows first given to this card 26 are
  present as described, 4 can be told only by a run, and 5 are gone or mostly gone and are dropped in part 6 with what
  was seen.

---

## 3. Why a lord's levy needed the leave of a council that never sits, and why the plan drops it

The critic of the decisions asked the planner to trace this before choosing; the critic of this plan then ran both
sides of the choice.

**What the code requires today.** The act is `requisition`. The last of its conditions, `licence`, asks that the actor
hold a council's resolution naming the place levied (`verb_table.yaml`; `queries/world_q.py::consented`). The places
that need such a count are every settlement, territory, province, duchy and the realm (`rosters.yaml: consent_acts`).
A refusal on it is `requisition.unlicensed`.

**Why no council gives it.** Leave is a resolution for one use from the one Parliament. To get it a lord must
petition, the petition must be put on a court's list, the court must sit, and a judge must rule well; then the levy
takes its own roll. In the first season of three worlds every levy was refused (26 of 26, 24 of 24, 17 of 17). The
game also refuses a leave given by the person who wants it, so a lord who governs their own land has nobody to ask.

**Whether a ruling asks for it.** Jordan ruled the means: a counted vote acts through a licence ("licence by count",
29 October); "One parliament". No ruling of Jordan's found says a lord needs leave to take grain. Applying the
licence to every levy was a builder's marked assumption (workplan v12, item B24a.01), then kept by a ruling made on
Jordan's delegation: ED-WR-0025, item 1, 12 December, "THE REQUISITION LICENCE STAYS", marked overrulable.

**Why the plan drops it on a lord's own land.** Three reasons, the critic's. *It is a formality and not a game:* the
body that would give leave governs on the lord's behalf and can be dismissed by them, so its "no" is a servant's
"no". *The town already has a say:* with the leave removed 38 of 51 tries in the first season were resisted, and a
town can also hide grain, ask to be spared for a year (PLEA) or shut its gates (RISING); those are choices with a
cost, and a second lock in front of them adds only waiting. *The leave fills the courts:* with it removed, petitions
in the first season fell from 16 to 3, 18 to 11 and 14 to 2.

**What is kept.** The counted vote, for land that is not the lord's own: the place where "licence by count" was
designed to check a ruler. And the strongest thing the other version offered, that a strong deputy should matter, is
given by ORDERS without a sitting and a vote: a levy on land a deputy governs is an order they may refuse.

**The decision.** The coordinator, acting on Jordan's delegation, supersedes ED-WR-0025 item 1 on adoption of this
plan. Jordan is told on page 1 and may put it back.

`[CORRECTION: the first draft of this section said no ruling asked for the leave. It had missed ED-WR-0025. The
second draft kept the leave and had a holding's council give it. This third is the coordinator's decision on the
critic's reading.]`

*How far this was checked.* The code sites, the roster's and verb row's notes and ED-WR-0025 were opened. The critic
ran the game with the leave removed (three worlds, two seasons) and with it in place. **Nobody has built or run the
version on card LEVY**: amounts, the officer's limit and the vote for others' land are untried.
