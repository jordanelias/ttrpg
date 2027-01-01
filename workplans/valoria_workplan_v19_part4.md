# Valoria workplan v19, part 4: strife, the deck, battle and the seat (wave 3)

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

Twenty-two cards. Strife and the deck are built in the order `evidence/2026-12-27-v19-basis/content/03_machinery.md` gives, as the critic
adjusted it. Its items 8 and 9 (what a petition asks; a town's refusal) are already built in wave 2 by PLEA and
RISING, because they are the middle of two chains. Its item 2 (the draw) and the two old quarrels that bring acts
today are in wave 2 as well: nothing holds them back, and Jordan ruled the deck into this plan (ED-WR-0106). What
remains is here.

**Part 8 adds six cards to this wave** (TROUBLES, STRIFE DECK, DENSITY, CLOSINGS, RETELLING, CHRONICLE) **and part 9
six more** (MATTERS, LAWS, PARISH, LEVERAGE, PENALTIES, PACTS). Where this part differs from part 8 or 9, the later part
governs.

**The line every card in the deck respects** (Jordan, 31 August; ED-IN-0517): change in the peninsula's society comes
from its people's choices. Weather, sickness, torn ground and foreign powers are events that act on the world. So no
card starts a quarrel in play, says what anyone does, or names a date or an outcome. Old quarrels are planted at the
start, one a world (ED-WR-0077).

**Two ways a card is called.** Weather, sickness, torn ground and the outside world are *drawn* each season. A
gathering is *called* by a trouble that has stood past its line (card GATHERINGS). Both are families in the one deck
and the one loader, and they do not conflict: drawn cards change only physical facts, and a called card only gives
someone an occasion.

**Eras, regimes and the sample arcs.** The readers of eras, regimes and arcs stay what they are, readings over the
record that carry nothing into play (ED-IN-0225 refused a carrier for arcs). Three cards read them: WORDS, so that
the chronicle can say whose reign and which trouble a season fell in; ENDING, for what the realm has become; and LONG
PLAY, for troubles that begin and end. No card makes an era or an arc cause anything, and the sample arcs are a
test the long run forces again, not a script. *Part 8 changes that sentence for three scales and no
more: a trouble, a person's own want, and a fresh deed may each add worth to a named reason to act (part 8, section
2). No arc is stored, and era and regime are held (part 8, section 4).*

**How every card here is judged.** A loud event with nothing to do about it brought no acts, and a prompt decides most
choices where it applies. So each item is compared with the same world and seed with only its row removed (MEASURE).
Counting acts in one arm shows nothing.

---

## 1. Strife

### STRAWS · track: prompts · L
- **Notice.** In the talk of a town two facts are shown side by side: "They have taken Askeland's brother, and the
  petition is still lying on the duke's table." A person or a crowd holding a wrong or a plea nobody answered, who
  then hears of a fresh event touching the same lord or town, is prompted to act: to ask again, refuse, plot, leave,
  or, if hungry, riot. A false rumour works as a true one. A town whose lord takes back what was granted may answer at
  once. The person talked about hears that they were talked about, and may ask the teller for a meeting, challenge,
  answer, forgive or open a case. A body of soldiers kept under arms more than four seasons away from its home town,
  or abroad on short rations, may ask to be sent home, and refuse if refused. Someone who resents the lord they
  believe holds their ground is offered sabotage, which the act for it never was.
- **Run.** Four readings by hand, each with its arms. *Last straw:* an old wrong with no arrest; an arrest with no old
  wrong; both; only the third prompts; then the same with the arrest merely lied about. *Broken grant:* the lord frees
  a town of levies and levies it next season; the town is prompted and may refuse without asking first; without the
  row nothing follows (today `queries/world_q.py::breaches` stamps a prompt that no act answers). *Spoken of:* a
  telling about a person that they would count against the teller prompts them; praise does not. *Soldiers' term:* a
  body formed five seasons ago and away from home petitions its commander; one formed last season, and the three
  standing garrisons, do not. Then three worlds, eight seasons, with and without each row.
- **Also (the content register, 28 December).** The friend's row also covers someone sentenced: the friend may ask whoever holds the prisoner for a pardon, one more
  row in PLEA's list of asks, answered by the pardon that exists.
- **Owns.** `rosters.yaml`: one list of straws in data (the lord's death, an arrest or taking there, a killing or
  wounding by the lord's people, a levy, a torn-ground card, a neighbouring town's refusal being granted, and any of
  these heard from someone else), and the `occasion_answers` rows `last_straw`, `breach`, `spoken_of` and the
  soldiers' complaint; `queries/world_q.py::questions_for` (those four stamps), `::fabric_resented` (it reads the holder a person believes in), `::breaches` (a grant whose paper is
  destroyed or revoked, or ended early by its maker, reads as broken).
- **Added by part 9.** One more row: a friend of someone arrested, wronged or spoken against is prompted to
  speak for them, visit, petition or stay out of it (`BND-031`; a friend is someone they think well of and are
  tied to, read from their own memory).
- **Its parts, in order.** Spoken of; broken grant; last straw; soldiers' term. A lord's death does one thing more:
  pleas the dead lord left unanswered are put to whoever takes the seat, who has refused nothing yet.
- **Waits for.** RISING.
- **Wrong if.** More than one named person in ten is prompted by a straw in an ordinary season (then shorten the list;
  do not weaken the prompt); lords stop granting because every grant costs them later; the last straw and the
  existing prompt for the aggrieved both pay for one resentment; or it cannot be settled whether the memory of a
  telling names the teller to the person told of, in which case that part stops and says so.
- **Rests on.** `content/01_strife.md` sections 4, 8 and 10; `content/03_machinery.md` items 10 to 13; J-6; the
  critic's contradiction 4 (**a quarrel may end by lapse as well as by an act**: Jordan, 7 December; the content's
  rule to the contrary is struck).
- **Rows.** `BND-029`, `WLD-024` (pay is not built; the term is), `WAR-035`, `BND-039`, `WLD-041`. **Moves:** yes.

### GATHERINGS · track: prompts, after STRAWS · M
- **Notice.** A trouble that has stood too long in a place calls for a gathering about it. The holder of the office
  that may call a court or council over that place is given the occasion to call one, and everyone the news reaches
  is told why: "Auerheim has gone hungry two seasons; the Duke is looked to to call the province together." It is
  called by the trouble itself and not by paper about it, so a lord cannot escape a hearing on hunger by answering
  every plea "no". Refusing to call it, or calling one that decides nothing, is remembered by those it concerned.
  It never chooses or acts for anyone: whether to call, who comes and what is decided are people's own acts.
- **Run.** By hand in world 0, three arms: a town hungry for two seasons whose lord has answered every plea "no";
  the same town hungry for one season; and the first again with the card's row removed. Only the first gives the lord
  the occasion and tells the town why. Then the lord ignores it, and the town's people hold that against them a
  season later; and the lord calls it and the gathering decides nothing, with the same result. Then three worlds,
  eight seasons: gatherings called for a standing trouble, by kind of trouble, and troubles that ended within two
  seasons of one. Today: no occasion names a standing trouble; a judge is prompted only by a single waiting case
  (the `matter` row), and a lord only by a plea put to them. That is the "not yet". Control: the same worlds with
  the row removed.
- **Owns.** One row of `rosters.yaml: occasion_answers` (a standing trouble, answered by `convene`) and its stamp in
  `queries/world_q.py::questions_for`; one new family of card, called and not drawn, in `data/tensions.py` (beside
  `DRAWN_FAMILIES`, read by the same loader) with its rows in one new file under `deck/`: one card for each kind of
  trouble, carrying the sentence people are told and nothing else; the line in `loop/witness.py` by which an
  occasion left unanswered is remembered as neglect (the rule that already serves an ignored plea).
- **What it reuses, and adds nothing beside.** The troubles are `queries/world_q.py::troubles` as WAR'S HEIRS leaves
  it: computed when read, each with its place, its sides and the season it opened. "Too long" is the two seasons the
  game already uses (`era_quiet_seasons`), read from that opening season; **no count is stored and there is no second
  table of troubles**. The gathering is COURT's: the same act of calling, the same list, the same day, **no second
  sitting**. Who is told, and how fast, is NEWS. One gathering at a time in a place; where several troubles stand,
  the largest place first, then the longest standing.
- **Which troubles.** Those that can be read today: hunger and dearth (the events v17 built for when each begins and
  ends), war, occupation, and a disputed seat, all from `troubles`; and, read from their own readers and not added to
  that table, pleas left unanswered (`petition_ignored_by`) and cases unheard (the court's list). **Left out, by
  name:** a quarrel over creed (the reader says "against" for 4,652 of 4,950 pairs as shipped, so it would call a
  gathering everywhere); a quarrel over caste (it is in canon and in the data as descent, and nothing reads it as a trouble); orders or dues refused (ORDERS builds that chain in
  this wave, and its reading comes first); soldiering and Altonia (no column in the design).
- **How it does not pay twice.** PLEA prompts a lord about a paper put to them; COURT's `matter` row prompts a judge
  about one waiting case; STRAWS prompts the aggrieved about a fresh outrage. This card prompts the holder who may
  call a gathering, about the trouble itself. Where the same holder already has an occasion open from PLEA or from
  `matter` about the same matter, this one **raises that occasion's worth and adds no second one**; for unheard
  cases it is exactly the `matter` row at a higher grade, as the coordination design decided.
- **Waits for.** STRAWS (same rows and function); COURT, NEWS, WAR'S HEIRS, PLEA and FIELDS landed.
- **Wrong if.** More than one holder in five has such an occasion open in an ordinary season (then the line is too
  short); two sittings are open at one bench in one season for the same matter; a gathering is called for a trouble
  that ended before it was called; no gathering called this way ever decides anything in three worlds over eight
  seasons; or the card's own text decides what a gathering does.
- **Rests on.** Jordan, 24 December: "we can use thresholds and densities and saturations to trigger
  events/cards/occurrences/conditions"; "set pieces that are probabilistic gatherings as per strife cards"; "it's not
  chance so much as what are the saturations/aggregates of character/settlement/territory/faction states/matrices
  and consequently what kind of strife card is called upon to coalesce and orchestrate activity"
  (`proposals/2026-12-23-season-time-model_part2.md`, section 8, items 37 to 39). The design is that proposal's part
  12, section B4, "Cards", and decisions D5, D6 and W06 of `proposals/2026-12-24-coordination/13_content.md`.
  ED-WR-0106 (the strife research and event decks go into v19); ED-IN-0517 (a card never chooses or acts for anyone).
- **A limit to know.** An occupation stops standing as a trouble the day the town is seized outside a declared war, so this card
  never calls a gathering about a town already taken; its former lord is prompted once, by AFTERMATH.
- **Not built here.** Density and saturation, Jordan's other two words: how many of a place's parts have a trouble
  standing, and how many kinds stand in one place at once. This card reads only the first, a line crossed in one
  place. The Church's occasion to seize as a called card (W06) also waits. LAST WORD carries both by name.
  *Part 8 builds all three: DENSITY, and the Church's cards in STRIFE DECK, where at the 60 band
  the Church's head may claim and take ground (part 8).*
- **Rows.** None of the collected issues names this; the coordinator's narrative session found the gap. **Moves:**
  yes.
- **For Jordan to correct.** Two seasons as the line.

### ORDERS · track: orders · L
**Amended in part 11, section 2** (`ED-WR-0121`).
**The chain: a lord gives an order; the person ordered obeys, refuses, reads it otherwise or says nothing; the lord
learns which; something follows.**
- **Notice.** An order says what it orders: go, send, mend, attend, muster, hold. "Your decree was ignored" is said
  when the person ordered has let its time pass, not on the day it was written. Obeying can be seen in the world.
  Silence past the order's time counts as refusal and can cost a post. An order's maker can withdraw it, and it lapses
  when its maker loses the seat. A king can order their own officers. A levy on land a deputy or vassal governs is such an order, which they obey,
  refuse or ignore.
- **Run.** Three worlds, two seasons: orders by kind, and for each whether it was obeyed, refused or ignored, as the
  giver comes to know it. Today orders say little but "go there" or "send grain", no order to mend, attend or muster
  is ever given, no record carries an order's kind so nothing can say whether it was obeyed, and the rule for silence
  does not fire inside two seasons because an order's last stage falls about three seasons out. Control: the same
  worlds with the kinds removed.
- **Owns.** `order_kinds.yaml` and its loader in `data/content.py`; `loop/effects_migration.py::_eff_comply`;
  the `issue` effect and `_eff_dispatch`; `loop/witness.py`, the rule for silence; `verb_table.yaml`: `issue`,
  `comply`, `evade / defy`, `dispatch`; `queries/person_q.py::commanded_read`; `offices.yaml`: which officers stand
  beneath the crown seat.
- **Waits for.** RISING (which owns refusal by a town), FORMS (the kinds of decree).
- **Wrong if.** More than half of orders are of one kind; an order is judged obeyed on a half delivery; or regard for
  the giver still decides obedience outright within a tenth of a point.
- **Rests on.** ED-FA-0059 (Jordan: "Yes, but ensure consequences for not obeying"); ED-IN-0410 (a writ pays `comply`
  only); v17's held ORD-1 (was the order obeyed), carried here.
- **Rows.** `BND-001`, `BND-035`, `BND-038`, `BND-048`, `BND-049`, `BND-056`, `CRT-046`, `CRT-053`, `CRT-124`.
  **Moves:** yes.
- **For Jordan to correct.** Whether a duke's decree may reach another house's officer (as built: no).

---

## 2. The deck

### QUARRELS · track: deck · M
- **Notice.** Five more old quarrels can open a world: the toll at the ford, grain in the short year, the Church's
  boundary, the jarl who was passed over, shut out of the Guild. With the four from wave 2 that makes nine. The
  wronged person can put the quarrel on paper.
- **Run.** World 0 built with each quarrel; one season each, beside the same season with none. Today only *the family
  from Skogheim* and *whose walls* bring acts (ten against none); three of the seven plant no ill will at all and none
  lets the wronged person petition. After: the holder of the office named does at least one thing more about the
  other person than in the same world without the card, for every quarrel. Then seeds 0 to 8: two different quarrels
  do not lead the same person to the same acts.
- **Owns.** `deck/grievance.yaml` (five rows, with the sentences of `content/02_cards.md`); `deck/weather.yaml` only
  for its stale comment.
- **Waits for.** PLEA (a quarrel nobody can put on paper is a memory only); WANTS, which makes a card's own goal give
  its dislike to whoever holds the office named.
- **Wrong if.** The aim follows the person after they lose the office; or two quarrels read alike in play, in which
  case keep the three that differ most (*Skogheim*, *the Church's boundary*, *whose walls*) and say so.
- **Rests on.** ED-WR-0077; `content/02_cards.md` sections 1 and 5; `content/03_machinery.md` item 1.
- **Rows.** None of its own: it shows PLEA's row on old quarrels met for a wrong that is not hunger. **Moves:** yes,
  every world.

### SITES · track: deck, after DRAW · M
- **Notice.** The river takes a fifth of one field; a crop comes up wrong beside torn ground; a fever travels with a
  guest from a sick town; a late ship halves what one harbour brings in for a season; an envoy holds a sealed
  instruction from the Emperor that nobody else knows of.
- **Run.** One season each by hand. A field stands a fifth lower in spring, its harvest is smaller by the same
  measure, and the townspeople have mending on their list. A traveller from a fevered town makes the next town
  eligible; without the traveller it is not. One harbour takes half its grain and salt this season and all of it the
  next. The envoy, and nobody else, holds the paper and knows it. Each beside the same season without the card. Then
  B7's first reading, crowds only, with and without the four rows that take food.
- **Owns.** `PLACE_CONDITIONS` in `loop/matter.py` and `CONDITIONS` in `data/tensions.py` (winter; spring or autumn; a
  guest from a sick place), and the effects `site_share`, `paper_to` and `landings_short`; `loop/matter.py`, the part that applies a
  card's effect; `queries/world_q.py::produce_input`; `deck/weather.yaml`, `deck/sickness.yaml`, and two new files
  beside them for the torn-ground and foreign cards (`deck/tear.yaml`, `deck/outside.yaml`); one row of `write_matrix.yaml` (a card may make a document); `rosters.yaml: tension_effects`.
- **Waits for.** DRAW, in wave 2; FIELDS (its storm rule and item 3 change one function, and the cards that take food
  are not loaded until the harvest is found).
- **Wrong if.** The fever reaches a third of households in ten years; fields average under 900 with only crowds
  acting; a town's hunger from a late ship is recorded as "more mouths than food"; anyone but the envoy learns of the
  paper with no act done; or the envoy gains no choice by it.
- **Rests on.** `content/03_machinery.md` items 3, 5, 6; ED-WR-0079 (envoys and trade, no armies); v17's unbuilt
  DEC-4, carried here.
- **Rows.** `WLD-033`, `FOOD-055`, `WLD-058`. **Moves:** yes.

### ROADS · track: deck · S
- **Notice.** In a hard winter journeys take twice as long; when the river is up, one stage more. Letters, armies and
  summonses slow with travellers. Before setting out you see the days you know of; on arrival you learn why you were
  late.
- **Run.** One winter season with the card: the first town to the second takes 14 days and not 7, a letter 6 and not
  3. The same season without the card is unchanged.
- **Owns.** `queries/world_q.py::road_days`; `loop/effects_migration.py::arrived` (one line); one effect name,
  `road_days`, in `data/tensions.py`'s list, agreed with SITES before either starts.
- **Waits for.** DRAW, in wave 2.
- **Wrong if.** An army whose doubled road runs past the season is lost instead of arriving in spring; or a summons
  under a hard winter arrives after its sitting and the person is judged for not coming (COURT's rule; tested by hand
  here).
- **Rests on.** `content/03_machinery.md` item 4. ED-IN-0560 dropped slower winter roads as a standing rule; a card
  that falls is not that rule, and LEDGER's row says so. **Rows.** `FOOD-064`. **Moves:** yes.

### TORN GROUND · track: deck, after SITES · L
- **Notice.** The ruin in the south spreads to the land beside it. Someone who has stood in two failing places is
  prompted to examine, to research, or, holding a Church office, to open a case or preach. Whoever holds an unanswered
  instruction is prompted to tell, issue, conceal, ask for a meeting or offer an agreement.
- **Run.** Three worlds, four seasons: territories the tear has reached, people who hold a claim of it, and acts that
  cite one. Today with the wound switched on by hand it reaches two territories and 114 people hold a claim, and no
  act cites one. After: at least one act a season cites it, in two of three worlds. Control: the same worlds with the
  two prompt rows removed.
- **Also (the content register, 28 December).** Hearing of the tear counts, for the hearer, as a sign for the question it bears on: whether the southern Einhir brought
  the Calamity. And a third row of prompts, `dearth`: when a town's harvest has failed (`failed_harvest_at`), its holder and
  its people are prompted that season, before anyone is hungry, to send grain, ask for it, buy it or leave.
- **Owns.** `boot/realm.py::build_realm` (the wound ships on); `loop/matter.py::_ruptures`; `data/fixtures.py`:
  `lattice_coupling`; `rosters.yaml: occasion_answers`, the rows `failing_together` and `instructed`; their two stamps
  in `queries/world_q.py::questions_for`.
- **Waits for.** SITES.
- **Wrong if.** The spread, switched on, damages fields faster than FIELDS' rule can hold (B7 reading 2 fails with it
  and passes without); or the three torn-ground cards never fall.
- **Rests on.** v17's unbuilt SPR-1 and OCC-1, carried here; ED-IN-0517. **This card works no thread**: threadwork
  stays held (ED-IN-0515), and the tear is weather to everyone.
- **Rows.** `WLD-042`, `FOOD-057`, `FOOD-058`. **Moves:** yes.

---

## 3. Battle

The order is decision A9's. Each step is one change, measured by itself, and none is adjusted to make a famous battle
come out. Step 0 (an old plan deleted with its row in the ledger of retired files) rides with RESERVES. Step 1 is EVEN
SIDES and UNIT SIZE, in wave 1; step 2 is RESERVES, in wave 2, straight after. **Battle is the least certain part of
this plan**: decision A's rule for step 1 fails its own bar in its own trial, and every card below is judged in
battles that step 1 must first make end for the right reason. All four cards own files under `modules/mass_battle/` and nothing in the season, so the track runs
beside everything else. Every battle card takes its readings on BENCH (wave 0) as well as on its own table.

### GROUND · track: battle, after RESERVES · M
- **Notice.** Armies open 240 metres apart and the walk forward does not use up the battle's time. A broken unit
  leaves by whatever way is open; those with no way out are cut down or taken; it no longer frightens the unit that
  beat it.
- **Run.** A9's checks for steps 3 and 4: no more battles undecided than after RESERVES; two armies that both hold end
  the day without a fight; in a closed ring nobody gets away; the larger side still wins 70 in 100 or more at two to
  one. Control: the tree after RESERVES.
- **Owns.** `modules/mass_battle/orderofbattle.py::APPROACH_ROWS`; `massbattle.py::_run_and_grade`;
  `orchestration.py::_pair_reads`; `battle_loop.py`, the part that removes the broken.
- **Wrong if.** More battles are undecided than after RESERVES; anyone gets away from a closed ring; or a unit of
  fewer than four cells still exists to rout.
- **Rests on.** A9 steps 3 and 4. **Rows.** `WAR-027`, `WAR-022`. **Moves:** yes.

### FRONT · track: battle, after GROUND · L
- **Notice.** A unit has one front, set by its commander. Units in a line keep the line instead of shoving forward
  one at a time (this part comes forward into UNIT SIZE if that card cannot pass its gate without it). Touching its corner is not a flank attack. A wheel takes the
  time its width needs. A unit that has won goes on to the next enemy; one that gives ground keeps its shape. Word of
  an attack runs through a unit, men turn to meet it, and only men facing an enemy strike.
- **Run.** A9's checks for steps 5 and 6: sliding an attacker along a side in quarter-blocks never changes which side
  is struck; the same men in one unit or two win within the test's own margin; **at Cannae the horse reaches the Roman
  rear** (today 0 of 20); a unit struck in the rear does nothing at first and fights back fully once turned. Control:
  the tree after GROUND.
- **Owns.** `modules/mass_battle/hierarchy/units.py::_node_advance`, `::_commit_cell_position`;
  `orchestration.py::_arc_of`, `::_contact_face`, `::_compute_front_fixers`; `core/contact_draw.py` as it asks which
  cells may strike.
- **Wrong if.** After this step the horse at Cannae still does not reach the rear: then, by decision A9's own test,
  the order is mistaken and the track stops for the coordinator.
- **Rests on.** A9 steps 5 and 6; Jordan's eleven statements of how a formation works; ED-MB-0166, whose open row on
  giving ground (slower than any pursuer, by Jordan's ruling) is met here.
- **Rows.** `WAR-025`, `WAR-026`, `WAR-047`, `WAR-048`, `WAR-076`, `WAR-123`, `WAR-117`, `MBS-4`. **Moves:** yes.

### RANKS · track: battle, after FRONT · L
- **Notice.** The tired and fallen are replaced from the block behind, and an attack from two sides hollows the
  middle. Idle blocks close round an enemy's end. Whole units change places in good order and can be caught doing it.
  Battles cost what battles cost.
- **Run.** A9's checks for steps 7 to 10: two attacks at opposite ends tire a unit faster than two side by side; a
  deep unit lasts longer and hits no harder, and yet equal pikes break in most battles; a wide line beats a narrow
  one of the same men without leaving a front one block deep; a relieved unit ends fresher than one that is not; and
  decision A8's bar for losses (the winner loses about 3 to 10 in 100, the loser, flight included, 10 to 20, half or
  more if ridden down). Control: the tree after FRONT.
- **Owns.** `modules/mass_battle/hierarchy/units.py::close_ranks`, `::ROLE_INSTRUCTION_PRIMITIVES`; `config.py`: the
  support settings and the killing figure; `battle_loop.py::run_battle` (the shock of being surrounded reads the share
  of the army's men lost that tick, as Jordan ruled).
- **Waits for.** FRONT; ARMS lands before this card's last fitting of the killing figure.
- **Wrong if.** A deep unit hits harder as well as lasting longer; equal pikes still stand until night; or the
  loser's losses, flight included, fall outside 10 to 20 in 100 for equal foot.
- **Rests on.** A9 steps 7 to 10; ED-MB-0165 to 0170. The killing figure is fitted twice, at UNIT SIZE and here, by
  decision A9's own reasoning.
- **Rows.** `WAR-045`, `WAR-046`, `WAR-049`, `WAR-050`, `WAR-051`, `WAR-052`, `WAR-111`, `WAR-093`, `WAR-110`.
  **Moves:** yes.

### ARMS · track: battle, a second session · M
- **Notice.** Medium armour is never worse than none. Heavy foot can hurt heavy foot. Spearmen in a wall are an answer
  to horse.
- **Run.** The contact table's felled shares by armour for each weapon: today a dagger fells 3.0 in 100 with no
  armour, 3.8 light, 4.4 medium, 2.7 heavy. After: never rising with armour. Then the roster's open measurements read
  again on the tree after FRONT (light foot round a pike block; horse against shaken foot).
- **Owns.** `references/mb_contact/duel_grid.json` and the duel sweep it is made from;
  `modules/mass_battle/core/contact_table_data.py` only by its exporter; `modules/mass_battle/equipment/armour.py`;
  `modules/mass_battle/troop_types/troops_data.py` (light horse gets a matchup row of its own).
- **Waits for.** WOUNDS (the duel code it measures); before RANKS' last fitting, as decision A9 asks.
- **Wrong if.** For any weapon the share felled rises with heavier armour; or mending the table makes a duel between
  named people come out differently (the duel's own stored results must not move).
- **Rests on.** A9's note on older findings; V1 row 24. A plain fault: a ruling is not needed to say armour should
  not make a dagger deadlier.
- **Rows.** `WAR-034`, `WAR-078`, `WAR-080`, `WAR-081`, `WAR-108`, `WAR-128`. **Moves:** yes.

### DUELS · track: battle, the second session, after ARMS · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** A decided duel closes the quarrel it was fought over, and those who saw it remember who won. The odds
  shown before a fight say when one side would be beaten down and live. A challenge is laughed off only for a reason,
  and whether the call-out lands decides whether the duel happens. A challenge closes, and reads as declined,
  correctly.
- **And a serious wrong for blood** (`ED-SC-0106`, Jordan: "Yes, serious wrong"). Only a serious wrong, done to the challenger or
  theirs, may be fought over to blood or death; over a small one the two fight until one yields, or it stays a quarrel. Serious
  is read from `person_q.py::grievance_against` (`deeds`), the measure forgiveness reads. Before setting the line, read what is
  held at each challenge in three worlds: the smallest grudge must fall below it, and a kinsman killed above it. Someone holding
  a small wrong is told so when the option is not there. Wrong if nobody fights to blood in three worlds, or a yield kills.
- **Run.** Three worlds, three seasons: challenges made, fought, laughed off; wrongs held before and after a decided
  duel (today the old wrongs close and the wound becomes a new one). The estimate for a fight to a yield today shows
  no chance of being beaten down and mostly "undecided". Control: the unchanged tree.
- **Owns.** `loop/effects_combat.py::fight_ending`; `loop/effects_information.py::_eff_challenge`;
  `queries/world_q.py::challenge_open`, `::challenge_declined_by`; `seam/wrappers/combat.py::fight_estimate`,
  `::scene_outcome`; `queries/person_q.py::held_against`.
- **Waits for.** WOUNDS (same file), FORMS (the terms of a challenge).
- **Wrong if.** A decided duel leaves both fighters holding a fresh wrong against the other; the odds shown say
  "undecided" for a fight in which one side is beaten down more than half the time; or more than half of challenges
  are still laughed off with no reason given.
- **Rests on.** D12 line 1 (a decided duel closes the quarrel; a fresh wrong may open a new one); ED-IN-0336; A-125.
- **Rows.** `DUEL-003`, `DUEL-004`, `DUEL-005`, `DUEL-009`, `DUEL-016`, `DUEL-021`, `DUEL-024`, `DUEL-026`.
  **Moves:** yes.
- **For Jordan to correct.** The drafted challenge values; whether winning should bring anything beyond the quarrel
  closed.

---

## 4. The seat, and what can be read

### PAGE · track: seat · L
- **Notice.** You choose whom or where first, then one of about a dozen things to do there, then its terms; the game
  picks which of your offices does it and asks only when that matters. No act is removed. News is a short digest of
  what concerns you, grouped by what it asks of you, with the rest summarised; your own act is never reported back to
  you as news; nothing is taken out of what your character knows. A person's loyalties and two or three pursuits are
  shown as words. You start from a page showing the place you are in: who is there, as your character knows; what waits
  on you (whatever a person has put to you and you have not answered); what calls for you (what stands open that is
  yours to settle); what you want; your plan for the days ahead and what became of the last one; and Continue. Each
  line says who or what asks, what it would cost in days, and when it lapses. The page shows the nearest nine or so
  and says how many more. At the season's end you hear what became of what you let pass, as far as your character has
  heard. (The wait after Continue is MEANWHILE's, in wave 2.)
- **Run.** Seated as someone with a small office in a town with several named people, world 0, one season: the three
  lists at each stop. Today, as the King, the list is 1,243 to 3,232 rows and "answers something" is empty every time.
  After: "waiting on you" is never empty in a season when somebody wrote to, visited or petitioned you, and never over
  about a dozen. Control: the unchanged tree. Then **the plan's own
  test**, first played here: a fresh session given only the page plays the season and says what they tried, what
  came of it and why.
- **Owns.** `harness/play_surface.py` (the page, the account, names in place of codes; the seated person is asked
  last); `decision/sheet.py::situation`, `::portents`; `rosters.yaml: occasion_answers`, one mark on the rows where
  the occasion is a person's asking; one new reading, who is here as the character knows.
- **Waits for.** OFFERS, MEANWHILE, NEWS, WANTS.
- **Wrong if.** A new player cannot say what they tried, what came of it and why; cannot name one thing they chose to
  let go; the three lists together hold five or fewer things for most people with no office; or an ignored opening
  was never taken up, lapsed or worsened by the season's end.
- **Rests on.** D8, D10, D14 as corrected (the third list is empty for many until AIMS and WANTS land; cards will not
  fill it), sections 4.3, 4.4 and 4.6 of `proposals/2026-12-26-detail-and-playability.md` (whom first, then what; the digest;
  pursuits in words: recommendations, taken here, screen only); ED-GO-0010 (the view is exempt from the wait on the count; the engine's port is not planned
  here).
- **Rows.** `SEAT-015`, `SEAT-017`, `SEAT-018`, `SEAT-019`, `SEAT-020`,
  `SEAT-021`, `SEAT-022`, `WLD-020`, `PLAY-25`. **Moves:** no world's results; the seat's own stored pages do.

### ENDING · track: seat, a third session · M
- **Notice.** Every ending is told from where the person stands, in four parts: what they held when it came; what
  became of each thing they wanted; who of their own is living, dead, estranged or in prison; and what the realm has
  become. It never says won or lost. The realm's story ends in collapse only when no town has anyone living in it.
  Burning towns no longer shortens the way to peace. The player can see how far the realm is from peace.
- **Run.** By hand: raze the one town of the smallest province; today the way to peace then asks for 14 provinces and
  not 15. An emptied realm today plays on. After: 15, and an ending. Then the telling for three people in one world at
  the same ending differs in all four parts. Control: the unchanged tree.
- **Owns.** `rosters.yaml: endings` (one row, the empty realm; the unused chance-drawn form deleted);
  `queries/world_q.py::endings_reached`, `::_ending_selected`, `::_settled`, `::open_referents`;
  `harness/scenarios.py::realm_ending`, `::run`.
- **Added by part 9.** Two things. One row of `rosters.yaml: occasion_answers` and its stamp: a holder may
  lay a seat down, for a reason (a motion against them they expect to lose, a body that will not mend, a called
  card they cannot answer, an heir they trust). And one reading for the ending's "caste politics resolved
  enough": how many towns still hold their southern Einhir lower, read from the crowds written by descent
  (`WLD-023`; caste is in canon and in the data, and only this reading was missing).
- **Waits for.** WAR AND PEACE (its peace paper carries the prisoners' line this card reads).
- **Wrong if.** Any run empties the realm while its people were fed and at peace; or a player shown decline cannot say
  what they could have done.
- **Rests on.** B6 as corrected; GD-1 as amended (no major trouble stands); R30 and R31; ED-IN-0560, ED-IN-0561.
- **Rows.** `WLD-009`, `WLD-017`, `WLD-018`, `WLD-036`, `WLD-046`, `WLD-047`. **Moves:** yes, where an ending is
  reached.

### ARGUMENT · track: talk · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** Winning an argument moves the listener on the thing argued and on the want the speech appealed to, and
  on nothing else. The loser no longer drifts toward the winner, and remembers. What a person believes their chance
  to be depends on who they are and whom they face. A first lesson in arguing or fighting changes the next argument
  or fight.
- **Run.** MEASURE's reading: one argument played to a win and to a loss; today the thing argued changes nothing and
  the loser moves toward the opponent. And the believed chance for ten speakers before ten listeners: today 21.4 in
  100 for everyone. Control: a want the speech never touched does not move.
- **Owns.** `loop/effects_information.py::_argued`, `::_eff_argue`; `seam/wrappers/sigma.py::
  believed_proceeding_odds`; `seam/wrappers/pool.py::skill_score`; the `argue_backstep` value, deleted.
- **Waits for.** OWN DEED.
- **Wrong if.** A want the speech never touched moves after an argument; everyone still believes the same chance; or
  outlooks across the realm drift together over twelve seasons.
- **Rests on.** D12 line 5 (A-142, A-143, A-81); V2 row 5.
- **Rows.** `KNOW-001`, `KNOW-003`, `KNOW-004`, `KNOW-022`, `KNOW-045`, `KNOW-069`, `CHO-010`. **Moves:** yes.

### TELLING · track: talk, after ARGUMENT · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** When someone tells you something, it is mostly something you did not know. What you were told you can
  pass on, and it weakens as it goes. The histories written for the cast come up in talk. News that one person tells
  another can become the matter they act on.
- **Run.** Three worlds, one season: tellings that told the hearer something new (today 6 of 21); told claims passed
  on a second time (today almost none); authored histories said aloud (today 0 of 188 remembered claims never said);
  and MEASURE's reading on one telling. Control: the same worlds with the preference for news removed.
- **Also (the content register, 28 December).** Two of the rewritten town histories are kindnesses done by the Church, such as a town fed or a dispute settled, each
  held back for Jordan with the rest.
- **Owns.** `verb_table.yaml`: `tell`; the choice of what to say in `decision/options.py` (`said_choices`);
  `loop/witness.py`, the deposit of a told claim and its chain of tellers; `data/claims_seed.py`.
- **Waits for.** ARGUMENT (same track); NEWS.
- **Wrong if.** Tellings fall by more than a quarter; or a rumour is as strong at the third mouth as at the first.
- **Rests on.** Jordan's test for any mechanic (23 December): content is pulled in from the world, used, and then
  affects the world. A plain telling does not roll: it is done once chosen, and
  whether it is believed is the hearer's own judgement (`ED-IN-0615`, 30 December, later than A-24, which said otherwise).
- **Rows.** `KNOW-012`, `KNOW-020`, `KNOW-031`, `KNOW-040`, `KNOW-044`, `KNOW-051`, `KNOW-053`. **Moves:** yes.

### INQUIRY · track: talk, a second session · L
**The chain: something hidden is done; someone notices or is told; they look into it; they name a suspect; the
accusation goes to a court.**
- **Notice.** A crime is reported by whoever saw it. An investigator can find a suspect they did not already know of.
  Questioning is among an inquiry's acts. Older crimes leave a trail as well as the newest. A lead not followed is
  marked as lapsed. (That a prisoner confesses only to what they did is ARREST's, in wave 2.) A look that
  was refused leaves no false belief that the thing is not there.
- **Run.** The inquiry scenario, twelve starts: today a player told the culprit solves 5 of them, any conclusion about
  any crime closes the case, and questioning is not among its acts. After: the case closes only on its own crime, and
  an unaided investigator names the right person in at least a third. Then by hand the whole chain, ending in COURT's
  second part. Control: the unchanged tree.
- **Also (the content register, 28 December).** A paper lying where someone stands, held by nobody, is offered to them to read or take; this card owns that offer. One
  clue row points at the wrong person, and whoever holds two or more clues about one deed is prompted to conclude.
- **Owns.** `harness/scenarios.py::inquiry_ending`, `CUT_A_VERBS`; `verb_table.yaml`: `research`, `interview`,
  `examine`; `epistemic.py::trail_of`; `queries/world_q.py::leads_named`; the stamps for a reported crime and a lapsed lead in
  `queries/world_q.py::questions_for`; `WORLD_ONLY_STEMS` in `data/requires.py`; the `surveil` row of
  `rosters.yaml: observation_terms`.
- **Added by part 9.** The clue rows: things lying at the scene of a deed, written into the starting
  histories. Under v17 this stopped because "nobody is ever offered research on a paper nobody holds"; HELD PAPERS
  (part 9) removes that, so the rows are written after it lands.
- **Waits for.** COURT.
- **Wrong if.** Every inquiry names the first person questioned; or the list fills with questioning that is bound to
  fail (refused interviews rise).
- **Rests on.** The coordinator's requirement that one card own inquiry to accusation; v17's unbuilt CLM-3 (clues),
  carried here.
- **Rows.** `KNOW-006`, `KNOW-015`, `KNOW-026`, `KNOW-029`, `KNOW-034`, `KNOW-038`, `KNOW-062`, `KNOW-072`,
  `CRT-121`, `REC-033`. **Moves:** yes.
- **Checked against the code** (one reader, by reading, nothing run): of the rows first given to this card four are
  already gone and are dropped in part 6 with what was seen (`CRT-090`, `CRT-106`, `CRT-107`, `KNOW-047`).

### LIES · track: talk, after INQUIRY · L
- **Notice.** A lie told to someone who saw the truth is caught, and a liar can be seen to be caught, by everyone
  who was there. Someone told that a person is gone, who then sees them, believes their eyes. The dead leave the
  conversation. A lie can be about who did a deed. A claim carries when it was seen, so an honest repeat of old news
  is not called a lie and a lie about last season can be. A hated or discredited teller is doubted. An honest slip in
  a written account is not raised as a lie. Attunement helps a person spot one.
- **Run.** Three worlds, two seasons: lies told, lies caught, and by whom. Today most lies say that a living person
  no longer exists, are told to someone who saw the truth, and are believed; a half-good lie about an amount is not
  caught by someone who saw the truth (a test pins this on purpose); nobody is ever publicly caught. By hand: tell
  someone a person is dead, then put them in a room together. Control: the unchanged tree.
- **Owns.** `queries/person_q.py::lie_said_of`, `::heard_dead`, `::absent_persons`, `::record`, `::teller_weight`;
  `queries/world_q.py::_believed_gone`, `::filings`, `::contradicted_tellers`; `loop/witness.py::_told_value` and the
  deposit of a deed held as false; `loop/effects_information.py::_account_of`; `verb_table.yaml`: `lie`.
- **Waits for.** INQUIRY (same session; `contradicted_tellers` and `_believed_gone` are called from the function
  INQUIRY stamps in); TELLING.
- **Wrong if.** Lying stops altogether; every lie is caught; or a truthful teller is called a liar more than one time
  in twenty.
- **Rests on.** ED-IN-0327 (attunement helps spot a lie); v17's unbuilt NEWS/6 (a lie about who did a deed), carried
  here; NEWS/5's own condition for being wrong, which the pinned test contradicts.
- **Rows.** `KNOW-007`, `KNOW-009`, `KNOW-013`, `KNOW-019`, `KNOW-024`, `KNOW-030`, `KNOW-032`, `KNOW-035`,
  `KNOW-039`, `KNOW-049`, `CRT-114`. **Moves:** yes.
- **For Jordan to correct.** Whether a lie may say that a living person is dead. As built it may, and is disbelieved
  on sight of them.

### FORGERY · track: talk, after LIES · M
- **Notice.** A forgery is made when there is a use for it, costs a written piece like any other paper, and a better
  one is harder to find out. Forging stops being the commonest thing anyone does.
- **Run.** Three worlds, two seasons: papers forged (today 77 then 188 in world 0, the largest visible act of season
  2) and the share that reach anyone. After: under a tenth of all acts, and at least half handed to someone. Control:
  the same worlds with the use condition removed.
- **Owns.** `loop/effects_information.py::_eff_forge`; `verb_table.yaml`: `forge`; `queries/world_q.py::papers_held`;
  `data/fixtures.py`: `obstacle_ceiling` as it hides a forgery's quality.
- **Wrong if.** Forging stays above a tenth of all acts; a better forgery is found out as easily as a poor one; or
  nobody forges at all in three worlds over four seasons.
- **Rests on.** A decision taken here, by the plan's own rule for standing questions (CLAUDE.md §0): the tree limits
  every other written act to five a season, so forging is limited the same way, and offered only where the forger
  holds a paper to copy and a person to show it to. Reversible by Jordan.
- **Rows.** `KNOW-002`, `KNOW-033`, `KNOW-036`, `KNOW-046`, `CHO-004`, `KNOW-042`. **Moves:** yes.

### TRADE · track: goods · L
- **Notice.** Every settlement keeps its own stores and its own money, and either can be in surplus or short. Goods
  go by themselves from where there is a surplus to where there is a shortage, and money goes the other way, at a
  price set by need against stock; war on the road stops it. A person steps in to forbid it, tax it or strike an
  agreement. Each settlement shows food, wood, iron and money as surplus, enough or short, **with the cause**: "short
  of salt: the harbour at Auerheim is broken".
- **Run.** Three worlds, eight seasons: what moved between settlements, and each settlement's four readings with their
  causes. Today food and salt already move by themselves and stop at war; trade by hand has never succeeded in a run
  (a fair swap is declined about 88 times in 100); money has no source and nobody holds any. After: a town with "lots"
  of iron is richer for it; a town cut off by war goes short and says why; at least one person in each world forbids,
  taxes or agrees a trade. Control: the same worlds with trade stopped everywhere.
- **Owns.** `modules/settlements/larder.py` (the movement that exists, extended to wood, iron and money);
  `queries/world_q.py::price_of`; in `rosters.yaml`: `price_base`, `store_spoil` (LEVY owns `amount_shares`);
  `loop/effects_economy.py::_eff_exchange`; `loop/effects_shared.py::_scaled`; `verb_table.yaml`: `exchange`,
  `transfer`.
- **Later pieces.** Forbidding trade goes to RULES and taxing it to DUES (part 14), so the first landing is not judged on
  them. Wood and iron move when BUILDING wants them.
- **Waits for.** MATERIALS, LEVY, SUPPLY (a levy and an army's keep draw on the same stores).
- **Wrong if.** A player cannot say why a town is poor; every town ends with the same readings; or money piles up
  with nothing to spend it on.
- **Rests on.** ED-SE-0107 (Jordan, 26 December: "we can have trade among settlements, so surfeits and deficits can
  occur across both good stores as well as finances"); ED-SE-0097 and ED-SE-0098 (nobody has to feed a town by hand).
- **Rows.** `FOOD-007`, `FOOD-012`, `FOOD-014`, `FOOD-028`, `FOOD-029`, `FOOD-031`, `FOOD-036`, `FOOD-037`, `FOOD-040`,
  `FOOD-059`, `PLAY-24`. **Moves:** yes.
- **Open with Jordan; built as recommended and marked.** Where a settlement's money comes from. As built: people pay
  (a fed town pays each season) and trade moves it; a town that cannot pay still eats and goes into debt. That
  ordinary trade runs by itself, and that wood and iron are traded like food, are the report's choices and not
  rulings.
- **What this makes possible and does not build.** Soldiers' pay. With money in the world, arrears become one more
  fact in the soldiers' complaint (STRAWS). LAST WORD carries it.

### BUILDING · track: goods, after TRADE · M
- **Notice.** A lord may have a new building plan drawn for a town they hold, for a building that does something, so
  building does not end when the five plans the world opens with are used. A razed town may be founded again on its
  own ground by someone who brings people and timber, and its people are not left living in no town. An empty town
  with standing houses and unworked fields is the first place the hungry and homeless think of.
- **Run.** Three worlds, eight seasons: plans drawn, places built, founded and restored. Today the world opens with
  five plans and no act draws another; building ended by season 4 in the old long run; 51 of 79 households leaving a
  starving town went to another starving one. By hand: raze a town, then found it again. Control: the same worlds
  with the plan-drawing act removed.
- **Owns.** `venues.yaml: planned_works`; `loop/effects_information.py::_eff_create_record` as it draws a plan;
  `loop/effects_founding.py` (the raze effect and founding again); `loop/effects_migration.py::_eff_migrate` and
  `queries/world_q.py::has_room` (where the uprooted go). Works cost coin as well as goods: with DUES, what a town's
  and a lord's coin is for (TRADE's first landing leaves it piling up).
- **Waits for.** TRADE (same track); FIELDS. Its plan-drawing part goes first and alone, as PLANS (part 14, `ED-SE-0117`).
- **Wrong if.** Every town builds the same thing; or a razed town is never lived in again within five years (B7,
  reading 4).
- **Rests on.** D12 line 6 as corrected (ruling A-55; nothing asks for repair unless its condition changes
  something); B7 (everything lost can be regained, a razed town included).
- **Rows.** `FOOD-001`, `FOOD-010`, `FOOD-033`, `FOOD-034`, `WLD-049`. **Moves:** yes.

### SWITCHES · track: orders, after ORDERS · M
- **Does.** Settles every setting that ships switched off. For each: on, with a run that shows it doing something
  beside the same world with it off; or deleted, with the code that only it reaches.

| setting | where | this plan's answer | why |
|---|---|---|---|
| `npc_decider_roles` | `data/fixtures.py` | **on**, by RESERVES | commanders choose at a lull |
| `crisis_arm` | `data/fixtures.py` | **on as a draw**, with its obstacle set so that a crisis of faith fires in three worlds over four seasons | the crisis of faith is a ruled trait; it sits off only because, drawn at the first number tried, none fired |
| `rival_gain` | `data/fixtures.py` | **on**, at the smallest value at which a planted rivalry changes one first choice in MEASURE's reading; otherwise **deleted** | Jordan, 7 December: "don't ship at 0 weighting for stuff" |
| `ORDER_OBEY` | `modules/mass_battle/config.py` | on or deleted by the same test | |
| `fatigue.carry` | `references/troops.yaml` | **deleted**, by TIRED AND HUNGRY (part 14) | one number for tired and hungry men replaces it |
| the scruple (`refusal_axis`) | `decision/options.py::scruple` | **out of this card**: replaced by the personal line of `ED-IN-0606`, whose build deletes the setting | a ruled trait ("he will not lie"); requirement R-06 asks for it |
| besieging | `rosters.yaml: march_postures`; the `Invested` band of `march` | **on**, once TOWN WALLS has landed, so that a town can be invested and surrender can succeed | it is written and off, so surrender is offered constantly and never works |
| `field_provisioning` | `data/fixtures.py` | **deleted**, by TIRED AND HUNGRY (part 14) | decision A7 |
| `larder_walk`'s unused arm | `data/fixtures.py` | deleted | ED-SE-0097 and 0098 superseded it |
| upkeep | `data/fixtures.py`: `upkeep_lead` | deleted | no coin |

- **Nine more that sit at their off value**, each read by something. This plan's reading of each; SWITCHES confirms it
  by the same test or says why not.

| setting | as shipped | this plan's answer |
|---|---|---|
| `sworn_bond` | 0.0 | **out of this card**: the oath is weighed by `ED-IN-0606`'s build, which deletes or re-uses it |
| `scruple_temperature` | 0.0 | on, with the scruple |
| `self_told_floor` | 0.0 | on or deleted by TELLING's reading |
| `tension_goals` | empty | on: the drawn quarrel's goal rows, with FIRST QUARRELS |
| `territory_yield_scale` | empty | on or deleted with SITES' cards that harm fields |
| `wear_draw` | off | deleted by FIELDS, which ends field wear |
| `season_endurance` | 0 | settled by FIELDS, which turns the year on |
| `combat_wounded_above` | none | settled by WOUNDS |
| `held_reading` (*added by part 9*) | `any` | **measured first**: at `any` the game reads 4,652 of 4,950 pairs of people as opposed in creed, at `stands` 1,148; an earlier change of it was reverted, so it is turned only if PLEA's, ARGUMENT's and the court's readings hold |
| `scar_excludes_actor` | off | a choice between two rules, not a switch: stays, and the row says so |

- **Not on this table.** `telling_privacy` is among the rows the ledger lists as Jordan's (ED-IN-0515) and stays as
  it is.
- **Owns.** The rows above in `data/fixtures.py`, each with the function that reads it.
- **Waits for.** AIMS, FORMS, RESERVES, TOWN WALLS.
- **If UNIT SIZE's gate has stopped the battle track**, only the commanders' setting is left open, and the card
  says so.
- **Wrong if.** Any other setting on these lists is still present and off at point 3.
- **Rests on.** CLAUDE.md §0.2 (Jordan, 14 December: a setting with a justification is on; one without is deleted);
  ED-IN-0569 ("don't ship at 0 weighting for stuff").
- **Rows.** `CHO-023`, `CHO-014`, `WAR-105`, `WAR-062`, `FOOD-020`, `WLD-059`, `CHO-058`, `PLAY-26`.
  **Moves:** yes.
