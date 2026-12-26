# Valoria workplan v19, part 3: the chains (wave 2)

## Status: PROPOSED 2026-12-26 (see part 1). Resolves nothing at runtime.

Eighteen cards on twelve tracks. Six of them each own one whole chain, from its first event to its last; a chain's
card is not done until one reader has followed the chain by hand in one world and it has run unaided in at least two
of three. The other twelve are the repairs the chains stand on. Rules and the form of a card are in part 2. Landing
order in the shared files is the order of the table in part 1, section 3.

The first readings of this wave are taken on the tree as wave 1 left it.

---

## 1. The six chains

### PLEA · track: petitions · L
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
- **Owns.** `loop/effects_information.py::_eff_petition`; in `queries/world_q.py`: `hunger_cause` (worn or empty
  fields are no longer "more mouths than food"; a fourth cause, the ship did not come, is added for the deck),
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
  the King set over that land; if nobody, it waits and the wait is held against him, and the King is prompted to set
  someone.
- **Waits for.** OWN HUNGER.
- **Wrong if.** Over eight seasons fewer than one hunger petition in four is answered either way; lords grant nearly
  everything or nearly nothing; petitions pass a quarter of all acts in any season; an ask can be granted by an act
  that would have happened anyway, so nobody chose it; or a wronged person can forgive before anything has happened
  about the wrong.
- **Rests on.** B4 as corrected; ED-SE-0097 and ED-SE-0098 (nobody has to feed a town by hand; no ask is for a
  delivery); the critic's contradiction 2 (one way for a plea to end); `content/03_machinery.md` item 8.
- **Rows.** `FOOD-017`, `CRT-004`, `CRT-024`, `CRT-077`, `FOOD-013`, `WLD-010`, `BND-015`, `CRT-040`. **Moves:** yes.
- **For Jordan to correct.** Four seasons for "take nothing for a year"; the ten asks.

### RISING · track: petitions, after PLEA · L
**The chain: a grievance is refused or ignored; the town refuses its lord, or, if hungry, riots; the rising is won,
put down or bought off; it ends, and something is left behind.**
- **Notice.** A town whose plea was refused, or left a season unanswered, may stop answering its lord: he can raise no
  soldiers there, take nothing, and give its people no orders, until he grants what answers its cause or his soldiers
  stand in it. That is slow and safe. A hungry town may instead riot: quick and risky, and if it wins the same three
  doors shut at once. A riot put down costs the crowd its chance and not its life, and hurts it only if soldiers were
  there. The lord is told, at a rider's pace, and sees the towns that do not answer him and what each asked.
- **Run.** By hand, one season: a town asks, is refused, and refuses; its lord tries to raise men there and is told
  why he cannot; he grants; next season he can. The same with a hungry town that riots and wins. Then three worlds,
  twelve seasons, everyone acting: each of these at least once somewhere: a plea granted; a plea refused and dropped;
  a refusal bought off; a rising put down; a rising that holds. Today: a won riot moved the condition of one chapel
  house and nothing else; a failed riot cuts the crowd's health from 1,000 to 800 to 500 to 100; 85 of 456 riots were
  by people who had eaten; in three crowds-only worlds riots take heads from about 115 to 2, 91 and under 42 by season
  20. Control: the same worlds with the refusal row removed, and with riots off.
- **Owns.** `queries/world_q.py::riot_place`, a new reading `risen` (read from the record, stored nowhere), and
  `holder_faction_of` only for a province whose living towns have all risen; `loop/effects_economy.py::_eff_riot`
  (the write that damages a building is deleted; injury only where soldiers stood); `_garrison_term` (soldiers count
  against a riot, walls do not); `state/gate.py::may_levy` and the `purview` and `command` clauses that the three
  doors shut; `verb_table.yaml`: `evade / defy` accepts a petition as what it stands on, and `riot`;
  `rosters.yaml: occasion_answers`, one row, `petition_refused`.
- **Its parts, in order.** (1) A town asks before it riots; one rising for each hunger. (2) What a won riot takes: the
  three doors. (3) Refusal as a second way in, for a town and for a body of guards against its commander. (4) Endings:
  a rising ends **when the thing it rose over is granted, or has been gone two seasons**; the order that grants it is
  never blocked by the closed doors; a lost province comes back by a grant or a march and never by waiting. (5) The
  province: lost at once only when every living town of it has won a riot; by refusal, only when all its towns have
  refused for two full seasons unanswered.
- **Waits for.** PLEA; LEVY (a door that shuts must first be open).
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

### COURT · track: courts · L
**The chain: a wrong is done; someone brings it to a court; the court is called for it and everyone concerned is
told; the accuser speaks; a judge rules; the sentence fits the charge and is carried out.**
- **Notice.** A court is called because something waits for it, on a named day. The judges, the accused and whoever
  brought the case are told in time. On the day the bringer speaks before anyone rules, and a judge alone in the room
  decides nothing. Riding away does not save you if word of the court reached you. A ruling is recorded and told
  whether or not the person already serves the judge. Losing can mean custody or a ban, not always service; a prison
  sentence on someone absent makes them wanted. An officer who can arrest is the one sent, and an arrest holds.
- **Run.** Three worlds, two seasons: courts that sat, matters decided, cases in which the bringer spoke, rulings
  refused. Today: 21 courts sat in two worlds and decided nothing; five of ten in one season had nothing to hear;
  nobody was arrested. Then the chain by hand in world 0: a wounding seen by a third person; that person opens a case;
  the court is called; all three attend; the bringer speaks; the ruling is custody; an officer takes the person.
  Control: the unchanged tree; and the same world with the summons row removed.
- **Owns.** `loop/effects_information.py::_eff_determine`, `::_disposal`; `loop/calendar.py::_reslot` (a case is
  matched to its court when the court is called); in `queries/world_q.py`: `hearings_before`, `docket_holds`,
  `called_to`, `sittings_before`, `open_slots`, `matters_awaiting` (a judge may call a court over the ground they
  judge, not only where their seat stands), `custody_seat`, `carried_row`; `state/gate.py::may_determine`;
  `loop/effects_migration.py::_journey`; `queries/person_q.py::charge_offence`, `::listed_wrong`; `offences.yaml`;
  `arrangements.yaml` (one owner for what a verdict does); `verb_table.yaml`: `warrant`, `arrest`, `speak`, `seize`,
  `determine`; `rosters.yaml: occasion_answers`, the rows for calling a court and for speaking at one.
- **Its parts, in order.** (1) Rides are reliable: on an open road, in good health, you arrive on the day reckoned;
  badly hurt or crossing an enemy's land you may be a week late and are told why. (2) The court's day: called only
  where something waits; the list is the summons; the matter is heard that day; the bringer is prompted to speak; a
  judge who did not bring the case rules first; a second person must be in the room. **If the accuser was told and
  stays away, the court rules on the papers.** (3) A ruling closes its case; a held-over motion says so; an adjourned
  court gets a new day. (4) The road is no refuge: the court of the place you left may rule without you once word
  reached you. (5) The sentence follows the charge: custody, a ban or service, from the offence's own row; only wrongs
  are charged, and the worst before the newest; a duel on agreed terms is not a wounding to be charged. (6) Warrants
  go to someone who can arrest; an arrest stops the prisoner issuing, convening and dispatching as a free person.
- **Waits for.** COURT NAMED.
- **Wrong if.** Any court sits with an empty list; fewer than three matters are decided in three worlds over two
  seasons; in more than half of decided cases the bringer stood in the room and did not speak; a person is ruled
  against who held no word of the court; anybody is held who was never in one place with an officer; a winning ruling
  is refused; or a summons delayed by weather arrives after its sitting and the person is judged for not coming.
- **Rests on.** D2 as corrected, D3, D6, D7; A-139 (a judge must not sit alone; the accuser is not barred from
  judging); R1 row 4 ("warrant should be a thing"); v17's unbuilt cards ADJOURN, COURTS/2, COURTS/3, COURTS/4, which
  this card carries.
- **Rows.** `CRT-010`, `CRT-013`, `CRT-014`, `CRT-016`, `CRT-017`, `CRT-018`, `CRT-023`, `CRT-025`, `CRT-027`,
  `CRT-036`, `CRT-037`, `CRT-039`, `CRT-064`, `CRT-086`, `WLD-053`. **Moves:** yes.

### MOTION · track: power · L
**The chain: people who want a post-holder gone gather in secret; when they judge they have the votes, one brings a
motion on a named day; it is voted; the post is taken away or the plotters are known.**
- **Notice.** A plot is a secret count of votes against a post someone has the power to take away, and the player is
  told who that is before joining. When it is ripe one member brings a motion; every member who turns up counts for
  it and the holder's sworn people against. Carried, the superior may strip the post with no further roll. Failed, the
  names are public and the holder holds it against each. A plot ends when its target dies or leaves the post, and a
  new one may be laid against the next holder. Someone dismissed is told if they are barred, and the bar ends with
  the tenure of whoever made it. A king is called to account the same way: a member of Parliament he
  has wronged, or whose plea he ignored for a season, moves to unseat him; Parliament votes; the Church must agree;
  the King keeps life, family and duchy, and yields or fights.
- **Run.** Three worlds, four seasons: plots laid, motions brought, carried, failed. Today: 39 living plots after two
  seasons, none with a member able to strip or claim, 31 of 39 aimed at posts nobody can take away; a dead target
  blocks any other plot for good. By hand: kill a plot's target; the plot ends and a new one may be laid. And the
  flood: every lord wronged by the King, four seasons, three worlds: at least one motion is voted. Control: the same
  worlds with the motion's row removed.
- **Owns.** `loop/effects_information.py::_eff_conspire`; in `queries/world_q.py`: `plot_held`, `plot_targets`,
  `plot_id`, `petition_seat`, `grievance_against`; `offices.yaml` and `offices/orders.yaml`: the `revocation` rows of
  the Church's posts (ruling A-35 applied in the same step, or no plot against a Church officer is ever offered; the
  Order's officers wait, by A-35); the Confessor's act to remove; the petition's naming of a post or the throne;
  `loop/effects_governance.py::_eff_revoke` (the ban and its news).
- **Waits for.** COURT (the motion is heard on a named day with all concerned told); SUCCESSION (the race for an empty
  throne); PLEA (an ignored plea opens the motion).
- **Wrong if.** No plot ever brings a motion; more than half bring one in the season they form; motions carry more
  than half the time; the King falls in all three flooded worlds within a year, or in more than one of three ordinary
  worlds over eight seasons; or the same invitation is made again to someone already in.
- **Rests on.** C3 as corrected (the plot ends with its target; the other approved ending, claiming the post, is kept
  for a member who holds a title); C5; A-16, A-96, A-35, A-14; canon's Settlement.
- **Rows.** `BND-002`, `BND-016`, `BND-011`, `CRT-020`, `CRT-005`, `CRT-026`, `CRT-038`, `SEAT-003`. **Moves:** yes.
- **For Jordan to correct.** Whether the Church's agreement should also be drawn (as decided it is a person's choice).

### WAR AND PEACE · track: war · L
**The chain: someone wants a place, or a person who wronged them; the head of their power agrees to war; armies
march; the aim is won or not; both leaders are pressed to make peace; the peace is on paper and ends the war for
both.**
- **Notice.** To declare war you name what you want. Your enemy is whoever holds it. Only the head of a power takes it
  to war; anyone with a post in it may call for one, and the head answers yes, no or not yet. A lord refused may drop
  it, press, or ride out on his own quarrel with his own men, and answers for it. No war on a power with no land.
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
- **Owns.** `verb_table.yaml`: `declare`; `loop/effects_information.py::_eff_declare` and the peace branch of
  `_eff_commit` (this card takes that branch from AGREEMENTS once that has landed); in `queries/world_q.py`:
  `war_fields`, `war_targets`, `claimed_rungs` (deleted), `peace_offered`, `grievance_creeds`, `claim_creeds`,
  `is_field_kind`, `head` (the head of a power is whoever holds its head seat); `queries/person_q.py::peace_letters`; `state/gate.py::may_declare`; `instruments.yaml`: the peace
  form, with its line on prisoners and, from OWN DEED, a post among its terms; `rosters.yaml: occasion_answers`, the
  rows for a call to war and for an aim met.
- **Its parts, in order.** (1) A declaration names its aim; rumours and plots can no longer be declared on. (2) Who
  may commit a power: **the head's consent is asked when a war begins, never again**; `may_declare` asks for a seat
  that could raise soldiers, and a war stands when the head and someone with soldiers are both behind it. (3) The
  attacked hear of it by rider, and can answer a peace without having pledged to the war. (4) The aim met, and the
  prompt on both leaders. (5) Peace: binds the two who made it, for both at once; **can end a private quarrel as well
  as a war**; carries the prisoners' line. (6) The heir and the captive.
- **Waits for.** FORMS (peace offered at all), AGREEMENTS (a paper that binds), WAR'S HEIRS, TOWN WALLS (a war that
  can take something).
- **Wrong if.** No war ends within four seasons of its aim being met; no war is declared after the first season; every
  war names a neighbour's town and none a claim or a wrong; no lord ever calls for war; heads say yes to more than
  nine calls in ten, or to none; more land changes hands by private quarrels than by war; or a power is at war
  without its head ever having agreed.
- **Rests on.** A3 and A11 as corrected; D12, line 4; B6 as corrected (every prisoner of the war); A-20, A-103, A-74;
  R1 row 22; ED-WR-0079 and A6 (Altonia sends envoys and no armies; no rule names it). "Press the head" exists only
  against a king: against a duke, the Confessor or the Grand Master the choice is drop it or ride.
- **Rows.** `WAR-010`, `WAR-021`, `WAR-028`, `WAR-029`, `WAR-041`, `WAR-055`, `WAR-072`, `WAR-106`, `WAR-116`,
  `WAR-119`, `BND-007`, `BND-021`, `BND-023`, `BND-025`, `WLD-005`. **Moves:** yes.
- **A gap this card does not close.** The Church can call for a war and cannot start one, having no soldiers. The
  critic says it should be able to raise men in its own province as any lord can; that is content for TOWN WALLS'
  written armies, marked for Jordan there.

### AFTERMATH · track: aftermath, after NEWS · L
**The chain: a person of name dies, an army is beaten, or a town is lost; those it touches hear of it; each has
something to do about it, and does.**
- **Notice.** The lord of a town that has fallen is told, by rider. The beaten are told they lost. The heir, the kin
  and the sworn people of someone who died are told, and each is prompted by it: to claim, to avenge, to make peace,
  to petition, to flee. A duke who marches into the King's home province draws an answer from the King.
- **Run.** By hand in world 0, three times: kill a duke; beat an army; take a town. For each, who learns of it within
  thirty days and what each does in the season, beside the same world without the event. Today: after two dukes were
  killed nobody learned of either death in two seasons and nobody claimed; a lord is not told his town has fallen;
  both sides are told the field was "won". Then MEASURE's reading over three worlds: the share of acts in the last
  year that answer a great event is no lower than in the first. Control: the same events with the prompt rows
  removed.
- **Owns.** `rosters.yaml`: `witness_channels.event_reach` for `field.lost`, `field.unopposed`, `army.arrived`,
  `rung.seized`, `rung.razed` and `person.died`, and the `occasion_answers` rows that answer them;
  `queries/world_q.py::questions_for` (the stamps for those prompts only); `verb_table.yaml`: what `march` emits to
  each side; `loop/effects_combat.py::_eff_march` only as it names winner and loser, and whom the loser's grudge is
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

### NEWS · track: aftermath · M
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

### LEVY · track: stores · M
- **Notice.** A lord can take grain from the towns of their own land, and is told why when they cannot.
- **The trace the critic asked for** is in section 3 below; the card follows from it.
- **Run.** Three worlds, one season: levies tried and taken. Today 26 of 26 and 24 of 24 refused for want of leave;
  with leave given by hand, about two in three still fail (526 taken of 1,680). And world 0, three seasons, nobody
  acting: the duchies' grain, today 1,040 falling to 988, 839 and 619 with nothing refilling it. After: some levy is
  taken in every world, a lord's store rises when he takes, and a risen town can be shown to shut that door. Control:
  the same worlds with the changed condition restored.
- **Owns.** `loop/effects_governance.py::_eff_requisition`; `rosters.yaml: consent_acts`; in
  `queries/world_q.py`: `consented`, `needs_count`, `confirming_resolutions`, `rungs_lacking`, `seat_treasury`; the
  `requisition` row of `verb_table.yaml`, its `licence` conjunct and its stake; `decision/options.py::_derive_operand`, `::_from_shortfall_about` (a levy is
  netted against newer news and against what others have taken).
- **Waits for.** HEADCOUNT.
- **Wrong if.** Lords empty their own towns (a town levied goes hungry in more than one case in four); no levy is ever
  refused; or a successor cannot use leave given to the seat.
- **What changes.** (1) A levy by the holder of a land, on a town or store of that land, needs no leave. The
  requirement of a council's count stays where it was first meant: for giving land away, and for a levy on land that
  another lord holds. (2) Leave, where still needed, belongs to the seat and not the person, so a successor may use
  it. (3) The odds of a levy that is allowed are found again: today it fails about two times in three whether a third
  or the whole of a store is asked. (4) A refused levy says what was short.
- **Rests on.** The critic's change 4 and its first gap; A7 as corrected; section 3 below; B4 (a town's remedy is
  "take nothing from us for a year", which supposes its lord can take); ruling A-116 (a lord requisitions on what he
  has last been told a granary holds).
- **Rows.** `CRT-009`, `CRT-032`, `FOOD-030`, `FOOD-018`, `WAR-132`, `CHO-005`. **Moves:** yes.
- **For Jordan to correct.** Whether a lord should need anyone's leave to take from their own towns (as planned:
  no); the odds of a levy.

### SUPPLY · track: stores, after LEVY · M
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
- **Wrong if.** No war outlasts a season because stores are empty everywhere.
- **Rests on.** A7 as corrected; ED-SE-0097, ED-SE-0098; ED-MB-0103 (a soldier abroad eats as ten townspeople: kept).
- **Rows.** `WAR-036`, `WAR-124`, `WAR-096`. **Moves:** yes.

### FIELDS · track: land · L
- **Notice.** Land with all its hands does not wear out; short of hands it wears in proportion. A storm takes a fifth
  of what a harbour has, every time, and the townspeople mend it, sooner if their lord orders it. A town grows only
  when there is a year's food in store. Left in peace, the realm holds steady.
- **Run.** Three worlds, crowds only, 48 seasons: heads, the condition of fields and harbours, hungry towns. Today
  with nobody acting: heads 100, 118, 106 at season 16 and 14, 44, 18 at season 36; the second storm takes 700 of a
  harbour's 1,000. The trial read no hungry season in 60 and heads 112, 117, 116. Control: the same with each of the
  three rules removed in turn.
- **Owns.** `loop/matter.py`: the wear step, the growth step, `_card_site_band` (it becomes a share of what the site
  has); `deck/weather.yaml`: the storm row; `rosters.yaml`: `cohort_moves` (the townspeople may `restore`),
  `site_yield` (grain 40 to 48 for field and harbour), `wear_per_season` (nothing asks for repair unless its condition
  changes something); `order_kinds.yaml`: the order to mend, offered.
- **Its parts, in order.** (1) Wear by hands, and mending. **Missing hands and storms feed the draw ruling A-54 set,
  with the steward's skill in it; they do not replace it.** (2) The storm as a share. (3) Growth on a year's store.
  (4) The harvest: the smallest whole number at which a realm left in peace holds steady for twelve years and its
  towns still grow, found by running the peaceful control. 48 is the number found before armies eat; SUPPLY's card
  finds it again.
- **Waits for.** HEADCOUNT.
- **Wrong if.** With only crowds acting a fully manned field ends lower than it began; harbours average under 800; a
  town that lost half its people keeps fields as good as new; a hungry season comes before the twelfth year of peace;
  or, with everyone acting over eight seasons, no town goes hungry at all.
- **Rests on.** B1 as corrected, B5, B7 readings 1 to 3; A-54, A-56; ED-SE-0098.
- **Rows.** `FOOD-002`, `FOOD-003`, `FOOD-006`, `FOOD-011`, `FOOD-015`, `FOOD-016`, `FOOD-009`, `FOOD-026`.
  **Moves:** yes.
- **For Jordan to correct.** A fifth for a storm; 48; and the size of towns: 53 of 54 crowds are two heads, so a town
  cannot shrink and dies whole. Larger towns are one card for the next plan (LAST WORD carries it), because they touch
  levies and battles.

### TOWN WALLS · track: field · L
- **Notice.** Every held town is defended by its own people on its own walls, whether or not anyone of name is home,
  so taking one needs an army. A person of name is one fighter who brings only the soldiers on their army's paper and
  their own guard. Nobody without men is offered a march. Each power starts with the army written for it. An army
  that wins a town is asked that day whether to keep it, hold it or leave. The townspeople's dead are written down.
- **Run.** Three worlds, four seasons: marches that reached a target, with soldiers; towns defended; towns that
  changed hands after a battle. Today, in three seasons: 60 marches, 1 with soldiers, 47 meeting nobody; 26 of 37 held
  towns with no defender; three nobles alone take a walled town 42 times in 42. The trial read 0 of 42, and 20 marches
  all with soldiers, but no winner held the town at the end; that gap is this card's to close. Control: the same
  worlds with the town's people taken off the walls.
- **Owns.** `loop/sides.py::sides_of` (who defends); `seam/wrappers/mass_battle.py::resolve`, `::field_input`,
  `::squad_field`, `::squad_input`, `::_order_of_battle` (men on an army's paper who are in no unit are formed into
  units; the unit of a thousand made for each person of name is deleted where either side has soldiers);
  `queries/world_q.py::fields_in_reach`, `::field_defender`, `::march_origin`, `::marches_into`;
  `boot/army_presets.py::install` and `boot/realm.py::build_realm` as it builds armies (written, not diced);
  `loop/encounter.py::_march_off` (a march refused the moment it is given does not use up the province's one march);
  `loop/effects_combat.py::_eff_march` as it hands over a won town.
- **Waits for.** OCCUPATION; UNIT SIZE (a battle that can be believed).
- **Wrong if.** No town changes hands by force in any of three worlds over four seasons; a march by people without
  soldiers still takes one; an army three times the defenders' number loses more storms than it wins; or an organised
  army is smaller than the unorganised muster it replaces.
- **Rests on.** A1 as corrected; A6; ED-MB-0101 (armies are at least a thousand); A-68 (the entry is judged first);
  R1 row 1 ("casualties would be written on both sides"); v17's unbuilt WAR/4 and ARMY/4, carried here. ARMY/4 failed
  its own test once and was reverted (kept at `1c2164ea`); read why before starting.
- **Rows.** `WAR-001`, `WAR-003`, `WAR-004`, `WAR-005`, `WAR-011`, `WAR-012`, `WAR-014`, `WAR-024`, `WAR-031`,
  `WAR-039`, `WAR-063`, `WAR-064`, `WAR-065`, `WAR-092`, `WAR-121`. **Moves:** yes.
- **For Jordan to correct.** One townsman in ten on the walls; the armies each power starts with, the Church's and the
  Löwenritter's among them.

### ROAD AND HOME · track: field, after TOWN WALLS · M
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
- **Waits for.** TOWN WALLS (same functions).
- **Wrong if.** Armies that meet turn back nine times in ten; an army beaten on the road still reaches its target; a
  beaten army marches again the same season; beaten powers, unable to march, lose every war in which they lose one
  battle; or armies stop marching because no commander ever has one.
- **Rests on.** A4, A5 as corrected, A10; D12 line 2 ("everyone of name is asked"); A-67 to A-70; A-22.
- **Rows.** `WAR-037`, `WAR-016`, `WAR-053`, `WAR-088`, `WAR-099`, `WAR-097`. **Moves:** yes.

### WOUNDS · track: bodies · M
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
- **Waits for.** Nothing. Its escape roll is seen in play only once TOWN WALLS has landed.
- **Wrong if.** After eight seasons more than one person of name in ten is near death at a season's end; nobody is
  taken in any lost battle, or most are; a duel on agreed terms kills anyone; arrests and self-defence kill more than
  one named person in twenty a year, or nobody dies by violence in eight worlds; or a captured ruler's realm carries
  on as if nothing had happened.
- **Rests on.** A2 (and ED-898: battle never kills the named); C7 as corrected (someone who fails in an attack on a
  guarded person is caught and lives, by A-96); A-125; D12 line 1.
- **Rows.** `DUEL-001`, `DUEL-012`, `DUEL-014`, `DUEL-015`, `WAR-013`, `WAR-038`, `WAR-042`, `WAR-043`, `WAR-086`,
  `CRT-008`, `WAR-118`. **Moves:** yes.
- **For Jordan to correct.** The difficulty of getting away; three in ten.

### SUCCESSION · track: houses · L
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
  lands.
- **Waits for.** Nothing. NEWS makes its news travel better; it does not wait.
- **Wrong if.** A seat with living officers stands empty more than two seasons in most worlds; the same office always
  wins; fewer than two people ever claim one seat; or a king who abdicates claims the throne again.
- **Rests on.** C1; A-58, A-19 (the King's own list stays), A-32; the widow-regent ruling.
- **Rows.** `CRT-002`, `CRT-003`, `CRT-011`, `CRT-034`, `CRT-055`, `CRT-056`, `CRT-087`, `CRT-063`. **Moves:** yes.

### JOINING · track: houses, after SUCCESSION · M
- **Notice.** To join a house you go to its head, or to an officer the head trusts to fill posts, and ask; they say
  yes unless they think ill of you; taking the new pledge ends the old one in the open. Whoever may fill an empty post
  can raise someone from the people of that place, who then has a name, a home and a patron. Nobody appears unless
  someone chooses to raise them, and never more than 94 at once.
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
- **Rests on.** C2, C4; A-44 (the wider cast, Jordan, November); R1 row 35 ("not everyone has to belong to a
  faction"); D11 as corrected (never fewer people choosing; if the time is not met, MEMORY moves forward).
- **Rows.** `BND-005`, `WLD-019`, `BND-051`, `CRT-022`, `WLD-056`. **Moves:** yes.

### OWN DEED · track: deeds · M
- **Notice.** A deed belongs to whoever did it. Being refused friendship no longer makes you like the refuser; being
  appointed is the giver's deed. Losing an argument, a duel, a case or a vote leaves a mark on what the loser thinks
  of the winner. A ruler fills posts from their own people first, and someone in arms against them comes last, behind
  a stranger; a player may still name an enemy and is told what that is.
- **Run.** MEASURE's reading on world 0: play a refusal of friendship, a lost argument and a lost duel each to both
  outcomes; today none moves what the loser thinks. And three worlds, one season: the King's appointments. Today 24
  of 30 go to two rivals, 8 to someone at war with him that day; the trial read 9 of 28. Control: the unchanged tree.
- **Owns.** `queries/person_q.py::attributed_deeds`, `::regard_parts`, `::_kind_engages`; the scoring of `confer` in
  `decision/choose.py::stance_term`; the rows of `rosters.yaml` that judge a lost contest.
- **Waits for.** Nothing in this wave; FORMS has left `decision/choose.py`.
- **Wrong if.** More than one appointment in ten goes to someone at war with the giver; more than one in four to
  another house; no foreigner is ever appointed; or a grudge now makes a hostile act against its object less likely.
- **Rests on.** C8 as corrected ("mend it where it arises: for every deed and not only appointments"); V2 rows 4 and
  9; A-105, A-24, A-103.
- **Rows.** `BND-030`, `BND-008`, `BND-018`, `SEAT-002`, `CRT-028`, `WAR-133`. **Moves:** yes.

### WANTS · track: deeds, after OWN DEED · M
- **Notice.** Every named person wants something that is about a real person or place, and opens the season with it
  unless called to something. Their own want counts for more than the call of office and less than a wrong just done
  to them. A want can be met, and lost. Nobody's want is a place they have never heard of. Every act says something
  about a person's nature, so that nature can show in any choice.
- **Run.** Three worlds, four seasons: the share of acts aimed at the thing wanted. Today about one choice in 80 is
  for a person's own want, and 6 to 8 acts in 100 touch the wanted thing; the trial read 46 opening turns of about
  225 and 9 to 10 in 100. Today 12 wants are named in the text of old test requirements and 34 are dealt out in list
  order. Control: the dice re-rolled with nothing changed (it reads as today).
- **Owns.** `npcs.yaml`: the column of wants, each as a row saying whom or what, for or against; `goals.yaml`: the
  rows for wants; `decision/choose.py::aim_term`, `::goal_lean`; `queries/world_q.py::aim_state` (an aim counts only
  if it became true while the game was being played); `boot/realm.py::seed_goals` (the dealing-out is deleted; and a
  card's own goal, aimed at one office, gives its dislike to whoever holds that office).
- **Waits for.** OWN DEED (same file); AIMS.
- **Wrong if.** Acts at the wanted thing stay under 8 in 100 or pass 25; post-holders answer their superior's orders
  noticeably less; two people with opposite wants act alike; or the Duke of Varfell has still "won" before the first
  turn.
- **Rests on.** C6 as corrected (the order of the weights is a session's proposal; Jordan's words are "smaller spans
  hold harder"); R25; D12 line 9; R1 row 19 (an office informs the choices available; this card removes none).
- **Rows.** `CHO-012`, `CHO-013`, `WLD-008`, `WLD-001`, `WLD-004`, `WLD-011`, `WLD-039`, `CHO-015`, `CHO-032`,
  `BND-013`. **Moves:** yes.
- **Also owns.** `rosters.yaml: tables.alignment` (the 21 acts with no conviction cell gain one);
  `references/npc_registry.yaml` for the three ruled Restoration figures (Solberg, Erikssen, Katri Voss).
- **For Jordan to correct.** The seventeen wants that name nobody, each written in and marked; the weight; the
  conviction cells.

### OFFERS · track: seat · L
- **Notice.** The list shows what your character believes they can do. What they believe they cannot is folded away
  under "you cannot", with the reason. What they do not know is offered and says what it hangs on: "needs 10 grain at
  Auerheim; you do not know what is there". The chance shown is the chance of doing it well once allowed. A refusal
  always says what was short, and your character then knows it. Taking a paper from someone's hands, and speaking at
  a court, need you to be there.
- **Run.** Seated as the King in world 0, one season: refusals that reach the player with no reason; acts refused
  twice for the same want with no news between; acts turned away because the other person was known to be elsewhere.
  Today: "found the hearth at Auerheim" heads the list at 100 in 100, is refused on day 1 with only an event name, and
  is listed again four times; 396 of 445 questionings are turned away for absence; the King's list runs from 1,243 to
  3,232 rows. Control: the unchanged tree.
- **Owns.** `decision/options.py::opening_set` (the reader that drops people found absent, widened to anyone the
  character's newest word puts elsewhere), `::_stocked`; `decision/sheet.py::offer` (the withheld list gains acts
  ruled out by belief); `loop/effects_founding.py` (every refusal carries what was read); `loop/predicates.py` (the
  clause that failed is the one printed); `harness/play_surface.py::_outcome`, `::_ended`, `::last_word`;
  `verb_table.yaml`: the `requires` rows of `found`, `build`, `seize`, `move`, `migrate`, `tend`.
- **Waits for.** FORMS (the same list, after the ways of an act are settled).
- **Wrong if.** Any refusal reaches a player with no reason; the same person is refused the same act twice for the
  same want with no news between; more than one act in twenty is turned away because the other person was known to be
  elsewhere; or the list of unknowns is so long that it hides the choices.
- **Rests on.** D9, D6; A-49; v17's unbuilt half of OFFER/3 (do not offer to hide nothing; held on five tests on
  `claude/offer-3`), which rides here.
- **Rows.** `SEAT-001`, `SEAT-005`, `SEAT-006`, `SEAT-014`, `CHO-001`, `CHO-011`, `CHO-016`, `BND-004`, `WAR-020`, `WAR-033`,
  `WAR-094`, `WAR-107`, `CRT-052`, `FOOD-043`, `KNOW-011`. **Moves:** yes.

---

## 3. Why a lord's levy needs the leave of a council that never sits

The critic asked the planner to trace this before choosing. Read in the code on `main` at `303638db`.

**What the code requires.** The act is `requisition`. The last of its conditions, called `licence`, asks that the
actor hold a council's resolution naming the place levied (`verb_table.yaml`, the `requisition` row;
`queries/world_q.py::consented`). The places that need such a count are listed in `rosters.yaml: consent_acts`:
every settlement, territory, province, duchy and the realm. So every levy on any town needs one. A refusal on it is
`requisition.unlicensed`, which is what all 50 refusals were.

**Why no council gives it.** Three things, each enough alone. A count that the actor's own determination made through
the same seat is no licence ("one body names, another confirms"), and a resolution the actor determined himself never
counts, "so no council licenses the man who sat it"; yet the lord refused is prompted to call his own council, which
cannot grant it (`queries/world_q.py::matters_awaiting`; row `CRT-009`). Nobody can hear the King's own request
(`CRT-005`). And a court called today mostly sits with nothing before it (`CRT-010`).

**Whether a ruling asks for it. None found does.** The requirement came in with workplan v12, item B24a.01, from a
planning row called CR-58. Every place it is written marks it as a builder's assumption for Jordan to correct, with
the way to undo it: the roster's note says "THE LIST IS CONTENT (Jordan's)... the row is drafted for his correction...
[ASSUMPTION; medium; Jordan to correct; revert: `rung_kinds: []`]", and the verb row says "[ASSUMPTION; medium; Jordan
to correct; revert: drop the conjunct and its key]". The planning note behind it says the plan "rules a cession of
land and a requisition only", which is a plan's choice and not a ruling of Jordan's. His one answer that touches a
levy, A-116 of 12 November, is about how a lord learns what a town's granary holds "so he can requisition it", and
supposes that he can. On 26 December the coordinator decided, for a Church head of state, that no levy is raised by
leave. The sixty-five unrecorded rulings hold nothing on levies or consent.

**So the plan treats it as an assumption that did not work**, not as a ruling to be kept. Card LEVY removes the need
for leave where a lord takes from land they hold, keeps it for giving land away and for taking from another lord's
land, and leaves the towns their own answers: the plea "take nothing from us for a year", a paper of immunity, and
refusal. That is the smaller change and the one the other decisions already assume. The other road, making councils
sit and letting a body other than the lord's own grant the count, would give a realm in which every tax is voted; it
is a different game, and it is named in part 1, section 6 for Jordan.

*How far this was checked.* The three code sites and the two notes were opened and read. The ledgers were searched by
word for a ruling on levies and consent, and the November answers and the unrecorded rulings were read for it; a
ruling worded in some other way could have been missed. No season was run for this trace: the 50 refusals are V1's.
