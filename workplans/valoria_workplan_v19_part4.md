# Valoria workplan v19, part 4: strife, the deck, battle and the seat (wave 3)

## Status: PROPOSED 2026-12-26 (see part 1). Resolves nothing at runtime.

Twenty-three cards. Strife and the deck are built in the order `open_rulings/content/03_machinery.md` gives, as the critic
adjusted it. Its items 8 and 9 (what a petition asks; a town's refusal) are already built in wave 2 by PLEA and
RISING, because they are the middle of two chains. What remains is here.

**The line every card in the deck respects** (Jordan, 31 August; ED-IN-0517): change in the peninsula's society comes
from its people's choices. Weather, sickness, torn ground and foreign powers are events that act on the world. So no
card starts a quarrel in play, says what anyone does, or names a date or an outcome. Old quarrels are planted at the
start, one a world (ED-WR-0077).

**How every card here is judged.** A loud event with nothing to do about it brought no acts, and a prompt decides most
choices where it applies. So each item is compared with the same world and seed with only its row removed (MEASURE).
Counting acts in one arm shows nothing.

---

## 1. Strife

### STRAWS · track: prompts · L
- **Notice.** In the talk of a town two facts are shown side by side: "They have taken Askeland's brother, and the
  petition is still lying on the duke's table." A person or a crowd holding a wrong or a plea nobody answered, who
  then hears of a fresh event touching the same lord or town, is prompted to act: to ask again, refuse, plot, leave,
  or, if hungry, riot. A false rumour works as a true one. A town whose lord takes back what he granted may answer at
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
- **Owns.** `rosters.yaml`: one list of straws in data (the lord's death, an arrest or taking there, a killing or
  wounding by the lord's people, a levy, a torn-ground card, a neighbouring town's refusal being granted, and any of
  these heard from someone else), and the `occasion_answers` rows `last_straw`, `breach`, `spoken_of` and the
  soldiers' complaint; `queries/world_q.py::questions_for` (those four stamps, and the stamp for "within your strife" narrowed to the
  person's own lord and town), `::fabric_resented` (it reads the holder a person believes in), `::breaches` (a grant whose paper is
  destroyed or revoked, or ended early by its maker, reads as broken).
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

### ORDERS · track: orders · L
**The chain: a lord gives an order; the person ordered obeys, refuses, reads it otherwise or says nothing; the lord
learns which; something follows.**
- **Notice.** An order says what it orders: go, send, mend, attend, muster, hold. "Your decree was ignored" is said
  when the person ordered has let its time pass, not on the day it was written. Obeying can be seen in the world.
  Silence past the order's time counts as refusal and can cost a post. An order's maker can withdraw it, and it lapses
  when its maker loses the seat. A king can order his own officers.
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
- **Notice.** Each world opens with one old quarrel between two named people, each holding their own account of it:
  the toll at the ford, grain in the short year, the family from Skogheim, the Church's boundary, the jarl who was
  passed over, whose walls, shut out of the Guild, and the two that exist today. The wronged person can put it on
  paper.
- **Run.** World 0 built with each quarrel; one season each, beside the same season with none. Today only *the family
  from Skogheim* and *whose walls* bring acts (ten against none); three of the seven plant no ill will at all and none
  lets the wronged person petition. After: the holder of the office named does at least one thing more about the
  other person than in the same world without the card, for every quarrel. Then seeds 0 to 8: two different quarrels
  do not lead the same person to the same acts.
- **Owns.** `deck/grievance.yaml` (the seven rows, with the sentences of `content/02_cards.md`); `tensions.yaml` and
  `deck/weather.yaml` only for their two stale comments.
- **Waits for.** PLEA (a quarrel nobody can put on paper is a memory only); WANTS, which makes a card's own goal give
  its dislike to whoever holds the office named.
- **Wrong if.** The aim follows the person after they lose the office; or two quarrels read alike in play, in which
  case keep the three that differ most (*Skogheim*, *the Church's boundary*, *whose walls*) and say so.
- **Rests on.** ED-WR-0077; `content/02_cards.md` sections 1 and 5; `content/03_machinery.md` item 1.
- **Rows.** `WLD-062`. **Moves:** yes, every world.

### DRAW · track: deck · S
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
- **Waits for.** DRAW (same file); FIELDS (its storm rule and item 3 change one function, and the cards that take food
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
- **Waits for.** DRAW.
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
come out. Step 0 (an old plan deleted with its row in the ledger of retired files) rides with RESERVES. Step 1 is UNIT
SIZE, in wave 1. All four cards own files under `modules/mass_battle/` and nothing in the season, so the track runs
beside everything else.

### RESERVES · track: battle · M
- **Notice.** At each lull every commander, played or not, may send in a reserve, relieve a tired unit, press or
  withdraw. An unused reserve holds an army only until the next lull: then it goes in or the army leaves.
- **Run.** Four units in line against three with one in reserve, ten battles: after UNIT SIZE alone the reserve side
  loses all ten. After: it does about as well as the same men all in line. Control: commanders silenced.
- **Owns.** `rosters.yaml: window_responses`; `data/fixtures.py`: `npc_decider_roles`;
  `seam/wrappers/mass_battle.py::_field_decider`, `::field_estimate` (twelve samples no longer share one stream of
  chance); `modules/mass_battle/massbattle.py::_lull_behaviour`, `::_apply_window_action`.
- **Waits for.** UNIT SIZE.
- **Wrong if.** An army keeping a reserve loses to the same army all in line more than two times in three; or the
  marshal's fall-back order still changes fewer than one battle in ten.
- **Rests on.** A9 step 2; A8 as corrected (the lull rule binds players too). It settles one of the four settings
  shipped off (`npc_decider_roles`): on.
- **Rows.** `WAR-054`, `WAR-056`, `WAR-074`, `WAR-075`, `WAR-070`. **Moves:** yes.

### GROUND · track: battle, after RESERVES · M
- **Notice.** Armies open 240 metres apart and the walk forward does not use up the battle's time. A broken unit
  leaves by whatever way is open; those with no way out are cut down or taken; it no longer frightens the unit that
  beat it.
- **Run.** A9's checks for steps 3 and 4: no more battles undecided than after RESERVES; two armies that both hold end
  the day without a fight; in a closed ring nobody gets away; the larger side still wins 70 in 100 or more at two to
  one. Control: the tree after RESERVES.
- **Owns.** `modules/mass_battle/orderofbattle.py::APPROACH_ROWS`; `massbattle.py::_run_and_grade`;
  `orchestration.py::_pair_reads`; `battle_loop.py`, the part that removes the broken.
- **Rests on.** A9 steps 3 and 4. **Rows.** `WAR-027`, `WAR-022`, `WAR-109`. **Moves:** yes.

### FRONT · track: battle, after GROUND · L
- **Notice.** A unit has one front, set by its commander. Touching its corner is not a flank attack. A wheel takes the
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
- **Rows.** `WAR-025`, `WAR-026`, `WAR-047`, `WAR-048`, `WAR-076`, `WAR-123`, `WAR-117`. **Moves:** yes.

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
- **Rests on.** A9's note on older findings; V1 row 24. A plain fault: a ruling is not needed to say armour should
  not make a dagger deadlier.
- **Rows.** `WAR-034`, `WAR-078`, `WAR-080`, `WAR-081`, `WAR-108`, `WAR-128`. **Moves:** yes.

### DUELS · track: battle, the second session, after ARMS · M
- **Notice.** A decided duel closes the quarrel it was fought over, and those who saw it remember who won. The odds
  shown before a fight say when one side would be beaten down and live. A challenge is laughed off only for a reason,
  and whether the call-out lands decides whether the duel happens. A challenge closes, and reads as declined,
  correctly.
- **Run.** Three worlds, three seasons: challenges made, fought, laughed off; wrongs held before and after a decided
  duel (today the old wrongs close and the wound becomes a new one). The estimate for a fight to a yield today shows
  no chance of being beaten down and mostly "undecided". Control: the unchanged tree.
- **Owns.** `loop/effects_combat.py::fight_ending`; `loop/effects_information.py::_eff_challenge`;
  `queries/world_q.py::challenge_open`, `::challenge_declined_by`; `seam/wrappers/combat.py::fight_estimate`,
  `::scene_outcome`; `queries/person_q.py::held_against`.
- **Waits for.** WOUNDS (same file), FORMS (the terms of a challenge).
- **Rests on.** D12 line 1 (a decided duel closes the quarrel; a fresh wrong may open a new one); ED-IN-0336; A-125.
- **Rows.** `DUEL-003`, `DUEL-004`, `DUEL-005`, `DUEL-009`, `DUEL-016`, `DUEL-021`, `DUEL-024`, `DUEL-026`.
  **Moves:** yes.
- **For Jordan to correct.** The drafted challenge values; whether winning should bring anything beyond the quarrel
  closed.

---

## 4. The seat, and what can be read

### PAGE · track: seat · L
- **Notice.** You start from a page showing the place you are in: who is there, as your character knows; what waits
  on you (whatever a person has put to you and you have not answered); what calls for you (what stands open that is
  yours to settle); what you want; your plan for the days ahead and what became of the last one; and Continue. Each
  line says who or what asks, what it would cost in days, and when it lapses. The page shows the nearest nine or so
  and says how many more. At the season's end you hear what became of what you let pass, as far as your character has
  heard. The game is back within ten seconds of Continue: the others choose while you read.
- **Run.** Seated as someone with a small office in a town with several named people, world 0, one season: the three
  lists at each stop. Today, as the King, the list is 1,243 to 3,232 rows and "answers something" is empty every time.
  After: "waiting on you" is never empty in a season when somebody wrote to, visited or petitioned you, and never over
  about a dozen. The wait after Continue in seasons 1 and 4. Control: the unchanged tree. Then **the plan's own
  test**, first played here: a person who has not seen the code plays the season and says what they tried, what came
  of it and why.
- **Owns.** `harness/play_surface.py` (the page, the account, names in place of codes; the seated person is asked
  last); `decision/sheet.py::situation`, `::portents`; `rosters.yaml: occasion_answers`, one mark on the rows where
  the occasion is a person's asking; one new reading, who is here as the character knows.
- **Waits for.** OFFERS, NEWS, WANTS.
- **Wrong if.** A new player cannot say what they tried, what came of it and why; cannot name one thing they chose to
  let go; the three lists together hold five or fewer things for most people with no office; or an ignored opening
  was never taken up, lapsed or worsened by the season's end.
- **Rests on.** D8, D10, D14 as corrected (the third list is empty for many until AIMS and WANTS land; cards will not
  fill it), D11 step 1; ED-GO-0010 (the view is exempt from the wait on the count; the engine's port is not planned
  here).
- **Rows.** `SEAT-011`, `SEAT-015`, `SEAT-017`, `SEAT-018`, `SEAT-019`, `SEAT-020`,
  `SEAT-021`, `SEAT-022`, `WLD-020`. **Moves:** no world's results; the seat's own stored pages do.

### WORDS · track: seat, a second session · L
- **Notice.** What was said can be read: a claim says who did what to whom, where, and the King's decree to Baralta
  no longer reads "Yrsa Vossen failed to forgive". An order says what it orders. The chronicle names places and
  people, never an id or a blank, and tells a season by what led to what, not by its rarest event. A capital's fall
  reads larger than a failed lesson. An act records what prompted it and why the person chose it.
- **Run.** Three worlds, four seasons, the chronicle of each: lines with a blank or an id (today one line over four
  seasons, with a blank place name and raw ids); and the share of lines a reader with no knowledge of the code can
  restate correctly, taken on twenty lines by one reader. Control: the unchanged tree, same lines.
- **Owns.** `telling.yaml` (the templates); `harness/chronicle.py`, `harness/act_render.py`;
  `loop/resolve.py::_opening_of` (the prompt is looked up by the occasion's name, not its class);
  `decision/choose.py`, only the record of the term that decided a choice; the place names and descriptions the loader
  reads.
- **Waits for.** Nothing; `decision/choose.py` after WANTS.
- **Wrong if.** A line names the wrong cause; or the same sentence serves two different events.
- **Rests on.** Jordan's narrative session of 26 December; ED-IN-0352 (legible plot points; the draw itself is not
  touched); the brief's ninth requirement.
- **Rows.** `WLD-003`, `WLD-007`, `WLD-013`, `WLD-021`, `WLD-034`, `SEAT-004`, `SEAT-009`,
  `WLD-031`, `KNOW-010`, `BND-012`. **Moves:** no.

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
- **Waits for.** WAR AND PEACE (its peace paper carries the prisoners' line this card reads).
- **Wrong if.** Any run empties the realm while its people were fed and at peace; or a player shown decline cannot say
  what they could have done.
- **Rests on.** B6 as corrected; GD-1 as amended (no major trouble stands); R30 and R31; ED-IN-0560, ED-IN-0561.
- **Rows.** `WLD-009`, `WLD-017`, `WLD-018`, `WLD-036`, `WLD-046`, `WLD-047`. **Moves:** yes, where an ending is
  reached.

### ARGUMENT · track: talk · M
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
- **Rests on.** D12 line 5 (A-142, A-143, A-81); V2 row 5.
- **Rows.** `KNOW-001`, `KNOW-003`, `KNOW-004`, `KNOW-022`, `KNOW-045`, `KNOW-069`, `CHO-010`. **Moves:** yes.

### TELLING · track: talk, after ARGUMENT · M
- **Notice.** When someone tells you something, it is mostly something you did not know. What you were told you can
  pass on, and it weakens as it goes. The histories written for the cast come up in talk. News that one person tells
  another can become the matter they act on.
- **Run.** Three worlds, one season: tellings that told the hearer something new (today 6 of 21); told claims passed
  on a second time (today almost none); authored histories said aloud (today 0 of 188 remembered claims never said);
  and MEASURE's reading on one telling. Control: the same worlds with the preference for news removed.
- **Owns.** `verb_table.yaml`: `tell`; the choice of what to say in `decision/options.py` (`said_choices`);
  `loop/witness.py`, the deposit of a told claim and its chain of tellers; `data/claims_seed.py`.
- **Waits for.** ARGUMENT (same track); NEWS.
- **Wrong if.** Tellings fall by more than a quarter; or a rumour is as strong at the third mouth as at the first.
- **Rests on.** Jordan's test for any mechanic (23 December): content is pulled in from the world, used, and then
  affects the world. A plain telling keeps its roll, by ruling A-24 (what is in doubt is drawn).
- **Rows.** `KNOW-012`, `KNOW-020`, `KNOW-031`, `KNOW-040`, `KNOW-044`, `KNOW-051`, `KNOW-053`. **Moves:** yes.

### INQUIRY · track: talk, a second session · L
**The chain: something hidden is done; someone notices or is told; they look into it; they name a suspect; the
accusation goes to a court.**
- **Notice.** A crime is reported by whoever saw it. An investigator can find a suspect they did not already know of.
  Questioning is among an inquiry's acts and the person questioned must be there. A lie told to someone who saw the
  truth is caught, and a liar can be seen to be caught. Someone told that a person is gone, who then sees them,
  believes their eyes. A lie can be about who did a deed.
- **Run.** The inquiry scenario, twelve starts: today a player told the culprit solves 5 of them, and any conclusion
  about any crime closes the case. After: the case closes only on its own crime, and an unaided investigator names the
  right person in at least a third. Then by hand the whole chain, ending in COURT's first step. Control: the unchanged
  tree.
- **Owns.** `harness/scenarios.py::inquiry_ending`, `CUT_A_VERBS`; `queries/person_q.py::lie_said_of`, `::heard_dead`,
  `::absent_persons`; `queries/world_q.py::_believed_gone`, `::filings`; `loop/witness.py::_told_value`;
  `verb_table.yaml`: `research`, `interview`, `examine`, `lie`; the trail reader.
- **Waits for.** COURT.
- **Rests on.** The coordinator's requirement that one card own inquiry to accusation; v17's unbuilt NEWS/6 and CLM-3
  (clues), carried here; ED-IN-0327 (attunement helps spot a lie).
- **Rows.** `KNOW-006`, `KNOW-007`, `KNOW-009`, `KNOW-013`, `KNOW-015`, `KNOW-019`, `KNOW-024`, `KNOW-038`,
  `KNOW-039`, `KNOW-047`, `KNOW-049`, `CRT-090`, `CRT-007`. **Moves:** yes.
- **For Jordan to correct.** Whether a lie may say that a living person is dead. As built it may, and is disbelieved
  on sight of them.

### FORGERY · track: talk, after INQUIRY · M
- **Notice.** A forgery is made when there is a use for it, costs a written piece like any other paper, and a better
  one is harder to find out. Forging stops being the commonest thing anyone does.
- **Run.** Three worlds, two seasons: papers forged (today 77 then 188 in world 0, the largest visible act of season
  2) and the share that reach anyone. After: under a tenth of all acts, and at least half handed to someone. Control:
  the same worlds with the use condition removed.
- **Owns.** `loop/effects_information.py::_eff_forge`; `verb_table.yaml`: `forge`; `queries/world_q.py::papers_held`;
  `data/fixtures.py`: `obstacle_ceiling` as it hides a forgery's quality.
- **Rests on.** A decision taken here, by the plan's own rule for standing questions (CLAUDE.md §0): the tree limits
  every other written act to five a season, so forging is limited the same way, and offered only where the forger
  holds a paper to copy and a person to show it to. Reversible by Jordan.
- **Rows.** `KNOW-002`, `KNOW-033`, `KNOW-036`, `KNOW-046`, `CHO-004`, `KNOW-042`. **Moves:** yes.

### BUILDING · track: goods · M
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
  `queries/world_q.py::has_room` (where the uprooted go).
- **Waits for.** FIELDS.
- **Wrong if.** Every town builds the same thing; or a razed town is never lived in again within five years (B7,
  reading 4).
- **Rests on.** D12 line 6 as corrected (ruling A-55; nothing asks for repair unless its condition changes
  something); B7 (everything lost can be regained, a razed town included).
- **Rows.** `FOOD-001`, `FOOD-010`, `FOOD-033`, `FOOD-034`, `WLD-049`. **Moves:** yes.

### GOODS · track: goods, after BUILDING · M
- **Notice.** A smith with ore and timber makes arms, and arms can be carried. Goods that do nothing are no longer
  listed.
- **Run.** Three worlds, four seasons: things made at a workshop (today none: no workshop stands where ore and timber
  are kept, and making is switched off). After: at least one in two of three worlds. Control: the workshop's supply
  removed.
- **Owns.** `data/fixtures.py`: `withheld_verbs` (the entry for `craft`); `loop/effects_economy.py::_eff_craft`,
  `::_eff_exchange`; `loop/effects_shared.py::_scaled` (half a success on one unit no longer rounds to nothing);
  `venues.yaml`: where workshops stand; `rosters.yaml: recipes`, `price_base`.
- **Waits for.** FIELDS.
- **Wrong if.** Made goods pile up unused: then the act is deleted and not kept.
- **Rests on.** D12 line 7 (workshops supplied, arms usable: stands); pull request 909, which this card finishes or
  closes; CLAUDE.md §0.2 (nothing ships switched off).
- **Rows.** `FOOD-008`, `FOOD-012`, `FOOD-019`, `FOOD-027`, `FOOD-029`, `FOOD-059`. **Moves:** yes.
- **Not built here.** Coin and pay. There is no coin in play; putting it in is a change to the whole economy with
  soldiers' arrears as one fruit. LAST WORD carries it by name.

### SWITCHES · track: orders, after ORDERS · M
- **Does.** Settles every setting that ships switched off. For each: on, with a run that shows it doing something
  beside the same world with it off; or deleted, with the code that only it reaches.

| setting | where | this plan's answer | why |
|---|---|---|---|
| `npc_decider_roles` | `data/fixtures.py` | **on**, by RESERVES | commanders choose at a lull |
| `crisis_arm` | `data/fixtures.py` | **on as a draw**, if a crisis of faith then fires in three worlds over four seasons; otherwise **deleted** with its arm | held at `rule` because, drawn, none ever fired; a rule nobody meets is scenery |
| `rival_gain` | `data/fixtures.py` | **on**, at the smallest value at which a planted rivalry changes one first choice in MEASURE's reading; otherwise **deleted** | Jordan, 7 December: "don't ship at 0 weighting for stuff" |
| `risk_gain` | `data/fixtures.py` | on or deleted by the same test as `rival_gain` | ships at zero |
| `telling_privacy` | `data/fixtures.py` | **deleted** | it no longer reaches computed play: a computed telling carries its own confidence (`KNOW-070`) |
| `ORDER_OBEY` | `modules/mass_battle/config.py` | on or deleted by the same test | |
| `fatigue.carry` | `references/troops.yaml` | **on**, by ROAD AND HOME | decision A5 |
| the scruple switch | `decision/options.py::scruple` | **on** if one refusal on principle is seen in three worlds; else deleted | requirement R-06 asks for it |
| `field_provisioning` | `data/fixtures.py` | **deleted**, by SUPPLY | decision A7 |
| `larder_walk`'s unused arm | `data/fixtures.py` | deleted | ED-SE-0097 and 0098 superseded it |
| upkeep | `data/fixtures.py`: `upkeep_lead` | deleted | no coin |

- **Owns.** The rows above in `data/fixtures.py`, each with the function that reads it.
- **Waits for.** AIMS, FORMS, RESERVES.
- **Wrong if.** Any setting on this list is still present and off at point 3.
- **Rests on.** CLAUDE.md §0.2 (Jordan, 14 December: a setting with a justification is on; one without is deleted);
  R1 row 20.
- **Rows.** `CHO-023`, `CHO-014`, `WAR-105`, `KNOW-070`, `FOOD-020`, `WLD-059`, `CHO-058`. **Moves:** yes.
