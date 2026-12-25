# How Valoria plays today, seat by seat, and what stands between the engine and a playable game

## Status: PROPOSED (2026-12-25). Lane: IN (GO). Reference under CLAUDE.md §0.05: it changes no code, resolves nothing at runtime and ratifies nothing. Merging it ratifies nothing in it (held back, said in the pull request). One read-only critic attacked it once; its corrections are applied and were not themselves reviewed (§12). A second pass, at Jordan's request, opened or re-ran every claim first taken from a reader (§13).

Written at Jordan's request, relayed by the coordinating session, to *"interrogate each subsystem and overall
system from a gameplay perspective: how, exactly, would it function for a player in a videogame? remember to
work within the Godot engine context"*, with *"we do not necessarily need to design/build in Python what is
already provided for in Godot"*.

**What it changes in `engine/season/`: nothing.** It is a reading of the game as a player would meet it, taken by
playing it, with a ranked list of what is missing (§9) and one reading for Jordan to confirm (§10).

**What answers it.** The interface design for the gaps ranked in §9 is `proposals/2026-12-25-interface-solutions.md`
(with `_part2`).

**Its neighbour.** `proposals/2026-12-25-godot-supply.md` (merged from pull request 903) surveys
what Godot 4.7 supplies and lists seven things the Python model must hand out (its §9). This report does not
repeat that survey. It cites it as *the supply report* and says in §9 which gaps are the same and which are new.

---

## 1. The answer

**Today a player can choose acts and read records of what followed. A player cannot yet play a scene, and is
never told what became of a choice.** Seated at one person, the player is asked up to five times a season to rank
a list of acts. On every surface a person can use, that is the whole of play: a fight, a battle or a hearing the
player is party to resolves by itself and is reported afterwards.

Five findings carry the rest. Each was seen in a run (§2).

1. **The fate of a choice is silent.** I played a season through the pipe a Godot client would use, picking the
   same act at each of five asks. The first was done. The next three were dropped with no word; the only trace
   was a budget that stopped moving (5, 4, 4, 4, 4). No message says which picks ran, which did not, or why.
2. **What the person learned does cross the pipe, but only as question records.** After my first pick the next
   message carried 22 questions, 19 of them holding a record: the result of my own act, a fever at the workshop,
   a hurt to my body, mixed with bookkeeping and in no order a player would read. Nothing ties a result to the
   act that caused it. The fuller account the text runner prints is not sent, nor the ending, a death, an heir or
   the final reveal.
3. **The player's own scenes do not open.** The engine has a way to stop inside a fight, a battle or a hearing
   and ask the seated person (`PlayHost`). The play surface and the pipe do not pass it. A duel's choice and a
   battle's commands are reached only by test and harness code with scripted answers. A hearing can be played by
   hand in a separate runner; I did, and was shown options with no chance on them, nothing of what the other side
   said, and no reason for losing. The engine holds all three; the runner does not print them.
4. **At a seat of office the default offer is not a choice.** As the King the five lists held 1,275, 2,654, 2,818,
   2,818 and 2,818 rows, named by internal ids. A copyist gets 29 to 137. An earlier assessment found the same
   and the proposed plan has a card for it (INST/3). The walk adds what the list is made of. The default offer is
   the offer on the first question, and the engine hangs every standing occasion on that question, so it carries
   the whole business of the office. The rows the engine itself marks as prompted by an occasion number **26 at
   the first ask and 86 at the second** (§13); a client could lead with those. Choosing a later question (A-48)
   gives 5 to 30 rows about one piece of news and no act of office, so it does not shorten the standing list. And
   orders to people under you are ruled free of the five (A-104); the active plan decides an order is a relation
   read on each act and deletes the empty list of orders (O1 in `proposals/2026-12-24-coordination/10_decisions.md`),
   which is not yet built.
5. **The world is not yet one a player can act on with effect** in the ways a player tries first: feed a town,
   bring a case, win a war, give an order. This is the coordinating session's finding from its premise checks,
   not mine, and the proposed plan v18 exists to repair it. It ranks here because no interface makes up for it.

**What holds, and was seen to hold.** The player's choice changes the world: the same seed ended on a different
world hash when I chose differently (§2). The world acts without the player: in one season the copyist learned
of a plot laid beside her, and a crowd heard war declared. The loop is one method throughout: one way of
choosing, one budget, one draw. Those are the hard half of the nine requirements, and they are why the missing
half is mostly a matter of handing out what is already computed and of presentation, not of redesign.

**How much is refinement.** Of thirteen ranked gaps (§9), six are met by handing out or wiring what already
exists, four need building on existing parts, two are already in flight and one is deliberately held. **No
question survives for Jordan**; two that looked open are answered by his own earlier words and by the code (§10).

---

## 2. What was run and read, and how far each claim is checked

Everything was run on `main` at `ff0896b6`, after `git fetch --unshallow`, in this session's container. Seed 0, one
season, unless stated. **I ran:**

| # | command | what it showed |
|---|---|---|
| 1 | `play_surface --seed 0 --seasons 1` | the creation sheet: 100 persons to sit at, 54 of them crowds |
| 2 | `play_surface --person p_npc_088` (Carin Vedel, a copyist) | 5 asks; offers of 29 to 137 rows; 18 verbs; `ENDING unfinished drawn` |
| 3 | `play_surface --person p_npc_020` (holds `off_king`) | 5 asks; 1,275 to 2,818 rows; one question per offer; a chance on 29% of rows |
| 4 | `play_surface --scenario field / squad / hearing / inquiry / season / valley` | what each scenario's default seat is shown |
| 5 | `play_surface --stdio --seat p_npc_088`, driven by a small script that reads each line and sends a pick; run twice, the second recording every question in full | the wire: message keys, sizes, what comes back after a pick |
| 6 | `headless --world hearing --seed 0 --play`, choosing "argue evidence" first | choices inside a hearing, by hand |
| 7 | `scenarios season --seed 0 --play`, choosing "examine the scriptorium" first | a season played by hand in text |
| 8 | `play_surface --person cohort_set_s_001` | a crowd is accepted as the player and is offered nothing |
| 9 | `register --requirements`; `tools/m1_acceptance.py --summary` | met 3, partial 5, not met 1 (stored readings); milestone NOT MET |
| 10 | `build_realm(0)`, counted | 263 buildings, 41 settlements, 18 territories, 3 duchies, 402 sites, 100 persons |
| 11 | second pass: `play_surface --person p_npc_020 --question 1 / 2 / 5`; the same for Carin; then the King's first question read row by row | a later question gives the King 5 to 30 rows, none an act of office, and Carin 6; the first question carries every standing occasion |
| 12 | second pass: one duel with a decider (`scene.play("combat.fight", …)`), answering "engage" each round, then "withdraw" at the third | asked 7 times; withdrawing changed the result from a death to a wound; the trace holds 86 events |
| 13 | second pass: the war scenario with a counting decider (`field_scene.play`) | two battles with 17 and 14 windows |
| 14 | second pass: `surface_trace` with the same pick as run 5, then the world read | one `surveil` act of hers in the store: every repeat was dropped |
| 15 | second pass: `aperture 2 0`, and the realm for four seasons with hunger, lies and covenants read after each | §13's table |
| 16 | second pass: the ninety-day branch (`claude/days-spine` at `a92d53b7e`, unpacked outside the repository) driven on its pipe | one ask at the season's opening, then four "the days run on" notices; 83 seconds |
| 17 | second pass: Godot 4.7.1 headless, a scratch script that starts the engine with `OS.execute_with_pipe`, reads each offer, folds it into a `Tree` and replies | §13's table |

Runs 2 to 4 use the text runner's `transcript`, which **takes no picks**: it seats a person on the automatic
ranking and prints what that person is handed. Runs 5, 6 and 7 are the three places a choice can be typed.

**Control for "the seat matters".** Runs 2 and 3 both end on world hash `81768102…`: a seat that plays as the
automatic chooser changes nothing, as designed. Run 5, where I chose differently at the same seat and seed, ended
on `965e7261…`. Run 6 ended on `5a8a620d…` against `f7e769d1…` for the automatic hearing.

**I opened** the call sites behind the findings: `harness/play_surface.py:316-450` (the wire and the pipe),
`harness/scenarios.py:206-240` (the scenario runner's loop), `loop/deliberate.py:155-170` and `:236-250` (asked
while budget remains; one scene released a lap; no plan kept), `loop/driver.py:326-345` and
`queries/inputs.py:1010-1032` (`PlayHost`), `queries/inputs.py:352-364`, `:545-552`, `:846-849` (what a hearing's
option and view hold; a duel round's `plans`), `data/fixtures.py:1826` and `rosters.yaml:3735-3738` (unplayed
commanders), `rosters.yaml:1891-1899` (the empty orders list), `modules/mass_battle/massbattle.py:778` (no
positions kept), `seam/wrappers/combat.py:655-660` (the fight's trace is returned and read by nothing),
`modules/combat/wrapper.py:355-389`, `:642-651` and `modules/combat/fight.py:281-285`, `rosters.yaml:5136-5189`
(the kinds of module), `architecture/meta/01_AXIOMS.md:304-309`, `architecture/meta/04_CODE_ARCHITECTURE.md:847-862`,
and the ledger rows `ED-IN-0285`, `ED-IN-0302`, `ED-IN-0303`, `ED-IN-0306`, `ED-GO-0002`, `ED-GO-0010`,
`ED-GO-0011`, `ED-907`, `ED-924`.

**First reported to me by three readers:** the other rows of §3; the verb lists and most `file:line` cites of §5;
a duel and a battle run with a decider. In the second pass I opened or re-ran each (§13). Two claims are still a
reader's word and are marked (r). **Godot quotations** are from the 4.7 branch of the official documentation,
fetched by a fourth reader (29 class pages, each loaded on that branch); I did not open the pages myself, and
the second pass ran the pipe in Godot 4.7.1 instead (§13).

Paths without a top-level directory are under `engine/season/`.

---

## 3. What is already decided about the player

Classes: **RULING** (Jordan's words or a row recording his decision), **INTENT** (his stated intent as a document
records it), **RATIFIED** (a ratified text, not his words), **PROPOSAL**, **SUPERSEDED**. Reference for mechanism
under CLAUDE.md §0.05. Rows cited as A-nn are in
`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`.

| topic | what is settled | class | source |
|---|---|---|---|
| who the player is | One person. *"their character is an avatar, which means that the player gets to retain their own beyond-game understanding even if the availabilities in game to act/react may be modified by how externalities have comported their character."* | RULING | `architecture/meta/01_AXIOMS.md:304-306` |
| | Creation is choosing a person already in the world; no authored character | RATIFIED | `ED-IN-0349`; `decision/sheet.py:89` |
| | On death the line continues through an heir, then sworn people, or ends | RATIFIED, a delegated call, not his words | `rosters.yaml:4828-4842`; `play_surface.py:96` |
| what is played | Minigames: *"personal combat, personal combat on tactical grid, mass battle, mass battle on strategic map, social contests, fieldwork and investigations"*. Management spaces: *"governance, faction management, character sheet (as interactable)"* | RULING | `ED-IN-0285` (16) |
| | The world surface: *"the surface where a player interacts with the world directly where they can encounter NPCs and events"*; precedents Tails Noir, Lacuna, Disco Elysium, Esoteric Ebb, Shadows of Doubt, Pentiment | RULING | `ED-IN-0285` (18-20) |
| | The season loop calls a playable scene and handles its result; a contest between non-players *"does not call forward a playable scene"*. Every scene has an automated and a playable mode | RULING | `ED-IN-0285` (13) |
| | *"if a player is involved, it must be able to play as a game"*; a played character has *"an array of choices"* in a proceeding; a contestant gauges *"the perceived expected value"* of his choices | RULING | A-130, A-133, A-141 |
| fights | Two modes of one bout: on a grid *"you choose to attack and then in fire emblem style you see the bout"*; and *"a duel version where you actually decide at each step/beat"* | RULING, intent | `proposals/2026-09-30-character-and-play-surface/05_two_modes_of_one_bout.md:8-11` |
| | Each character can *choose a different intensity or approach of attack per phase* (aggressive, normal, defensive). In a duel the player selects the approach each phase and sees each exchange resolve; on a grid the player selects an approach and the engine runs the round | INTENT, 2026-11-12 | `proposals/2026-11-12-subsystem-audit-suite/AUDIT_BRIEF.md:300-310` |
| | The approach menu as built is **not shipped**: its leans moved results, the policy tested on them had no edge, and *"a menu would need a redesign … which is new work"* (*"Menu not shipped: close B16 now"*) | RULING, 2026-11-26, after measurement | `engine/season/hole_register.yaml` H-580 |
| | A playable fight is a call out that returns the same typed result as the automatic one | RATIFIED | `proposals/2026-10-07-grid-mode-suspension.md` |
| battles | Set doctrine, formations and roles, then *about 5 to 20 intervention windows per battle*, not control tick by tick. The row's own last sentence defers the player's control layers to the videogame's interface | RULING (ratified 2026-06-20) | `ED-907` |
| | The army menu is a list of lawful options in Python; *no Godot screen now* | RULING | `ED-IN-0306` |
| time and budget | *"menu orders, which are management orders like 'assign this' or 'fire this person' or 'raise army' or whatever do not cost scene budget because they are not scenes. however, these CAN prompt scenes after being performed."* | RULING | A-104; `ED-IN-0360` |
| | Five meetings or fights a person starts; what comes to you does not count; writing is free up to five pieces; an order goes to someone under you | RULING | `ED-IN-0518` R1, R2, R11, R13 |
| | The season to design around is ninety days, with travel and long work taking days | RULING; approved "for now" on 25 December (`10_decisions.md:146-155`); built on `claude/days-spine`, not on `main` | `ED-IN-0518` R23 |
| | The days run and the game *"stops for a person only when something needs them"* | the model's own first sentence, NOT ruled as a build step and dropped from the active plan | `proposals/2026-12-24-coordination/06_time.md:40-41`; `11_time.md:139`; `workplans/valoria_workplan_v17_part2.md:503` |
| | The slate is a list of questions; the player picks which, others take the first | RULING | A-48 |
| what is shown | *"The engine owes the ARITHMETIC of what the character already holds, and nothing else."* | RATIFIED | `04_CODE_ARCHITECTURE.md` §C.11 |
| | The world's truth is shown only at the end, after the line ends | RULING, built | A-49; `play_surface.py:237` |
| Godot | The 4.7 series. Python stays the working game; the seat is a Godot view client on a pipe; the engine is ported later | RULING | `ED-GO-0002`, `ED-GO-0010` |
| | Godot's words name Godot's things; a playable module is a scene, in `game/` | RULING | `ED-IN-0302`, `ED-IN-0303` |
| ending | Control of the peninsula by domination or treaties, ended by an era of peace | RULING | `ED-IN-0518` R21, R28 |
| old designs | A generated scene slate with three to five scene actions a season, the three zoom modes, the always-on protagonist lens | RATIFIED once, archived; budgets SUPERSEDED by `ED-IN-0518` and A-48 (r, for the zoom modes and the lens) | `player_agency_v30.md`, `scale_transitions_v30.md`, `articulation_layer_v30.md` |

**One wording to reconcile, not a question.** `01_AXIOMS.md:307` glosses the avatar ruling as *"No state is
hidden from the player."* §C.11 and the later ruling A-49 say the screen shows what the character holds and the
truth comes only at the end. His own sentence is about what the player brings from outside the game, not about
what the game displays. The later ruling governs (CLAUDE.md §0, test 1), so a map shows what the seated person
has learned. The gloss should be narrowed when that file is next edited.

**Not found** (searched: the ledgers, the handoffs, `.designs/`, the coordination files, the retired surface
contract): any ruling on a list of screens, a main menu, a map screen, a camera or a zoom; any ruling that the
player may play a faction, a dynasty as such, or change character mid-life; any ruling on saving, difficulty or
campaign length. `.audit/` was listed and not read in full.

---

## 4. One season as the player meets it today

No screen exists. There are four text surfaces and the pipe: the transcript (prints what an automatic seat is
handed), `scenarios --play` (picks typed by hand), `headless --play` (moves typed inside a hearing), the
`field_scene` harness (a battle with scripted answers), and `play_surface --stdio`. The quotations below are from
the transcript unless a run is named. The text is an instrument written for an agent to read a run, not a design
for a player; where a fault is the printer's and not the data's, that is said.

### 4.1 Choosing who to be

The runner prints one line for each of 100 persons: an id, a name, a list of holdings as pairs, and fifteen
pursuit weights to seventeen decimal places.

```
cohort_set_s_001 · the people of Valorsplatz · holds [('contain', 'set_s_001'), ('reside', 'set_s_001')] · pursuits {'community': 0.03614457831325301, ...
p_npc_088 · Carin Vedel · holds [('contain', 'b_s_026_workshop'), ('reside', 'b_s_026_workshop'), ('commit', 'fac_restoration_movement'), ...
```

Fifty-four of the hundred are crowds. The runner seats one if asked, asks it five times, and offers it no act at
all (run 8). Nothing says who is a duke and who is a fugitive except the ids in the holdings.

### 4.2 Being asked

Up to five times in the season, for as long as budget remains (`loop/deliberate.py:162-169`), the seated person
is handed a **situation** (body, a budget of five, holdings, pursuits, stances), a list of **questions asked of
them**, and an **offer**. The questions are records, not questions a person would ask:

```
asked q:claim:c_acq_p_npc_088_p_npc_003 · claim_landed · about c_acq_p_npc_088_p_npc_003 · his claim: exists:Person = 1
asked q:need:goal_restoration_evade_capture · need · about goal_restoration_evade_capture
```

The first reads, in plain words, "you know that Yrsa Vossen exists". By default the offer is the one formed on
the first question (`data/fixtures.py:661`, `question_aggregation_rule="first"`), and the engine hangs every
standing occasion on that question (`queries/world_q.py:9054-9062`), so every row is labelled with it, whatever
the row is. Carin's first offer, 29 rows, all "for" the fact that an acquaintance exists (when she answers her
second question instead, it is 6 rows about that one piece of news):

```
[0] interview p_npc_038 on=p_npc_003 questioning=press subject=p_npc_038 to=p_npc_038 · for q:claim:c_acq_p_npc_088_p_npc_003 · pursuit +0.00 stance +8.00 fit +0.00 aim +0.00 duty +0.00 occasion +0.00 · believes 0.54 · cost 1
[4] surveil b_s_026_workshop subject=b_s_026_workshop to=b_s_026_workshop · for q:claim:c_acq_p_npc_088_p_npc_003 · pursuit +0.14 ... · cost 1
[18] train p_npc_004 kind=arms subject=p_npc_004 to=p_npc_004 · for q:claim:c_acq_p_npc_088_p_npc_003 · ... stance -8.00 ... · believes 0.68 · cost 2
```

A row gives a verb, its objects as ids, six numbers (how the character's own leanings score it), sometimes the
character's belief in its chance, and a cost. It does not say what the act would change. Beside the rows the
offer lists what is **withheld** and why, which is the one place a reason is given before the fact:

```
withheld challenge p_npc_030 · unmet duty: his own faction's officer, and no grievance past the band
withheld give p_npc_003 · unmet held: held_by
```

**How many options, by seat** (runs 2, 3, 4):

| seat | rows in the five offers | verbs | rows that show a chance |
|---|---|---|---|
| a copyist (Carin) | 29 · 39 · 137 · 137 · 137 | 18 | 77% |
| a village steward (`valley`) | 9 · 28 · 36 · 39 · 36 | 18 | 28% |
| a duchess's commander (`field`) | 491 · 517 · 578 · 578 · 572 | 42 | 35% |
| the King | 1,275 · 2,654 · 2,818 · 2,818 · 2,818 | 42 | 29% |

The King's 2,654 rows are 42 verbs. One verb, `covenant`, is 1,472 of them: eight forms, seven matters, sixteen
counterparts, two offices to act through. The list is a product, printed flat, and the product includes rows no
player would read as sensible: the King may offer a *capitulation* on his own faction's creed to his own kin (30
such rows in the season name `p_npc_030`, `031` or `032`, whom his holdings list as kin), and his own guard is a
counterpart for a covenant. A seat with no leanings authored (the investigator, the steward) gets every row at a
score of zero, so not even an order.

### 4.3 Picking

The reply is an ordered list of row numbers. The engine packs the picks into scenes of one to three acts
(`decision/choose.py:1253`, `:1296`), releases one scene a lap and keeps nothing of the rest: *"the unreleased tail is
not kept: the next lap asks again"* (`loop/deliberate.py:162-165`, `:243`). An act already done or refused this
season is removed after the pick, though the offer still lists it (`_drop_what_was_already_done`: *"a scene-action
is spent on a distinct opportunity, once per season"*). The player is told none of this. In run 5 I picked
"surveil the workshop" at each of the five asks: the first cost one of the budget; the next three cost nothing
and did nothing; the fifth has no later message to judge it by. Reading the world after the same picks (run 14)
settles it: her act store holds one `surveil`. All four repeats were dropped.

### 4.4 Being told what happened

At the next ask the transcript prints what the person has learned since, one record a line:

```
he has learned 23 thing(s) since his last deliberation
learned b_s_026_workshop · card:card_hearth_fever = True · firsthand · when 0.0
learned p_npc_088 · body.changed = True · firsthand · when 0.0 · nobody is named as the doer
learned b_s_026_workshop · seen = Seen(stratum='social', marks=(), who='p_npc_087', why=None) · firsthand · when 0.0
learned p_npc_087 · plot.laid = True · firsthand · when 0.1
```

A fever came to the workshop, her body was hurt, a colleague was seen there, and the colleague laid a plot. The
facts are there. Between a fifth and two fifths of the lines are bookkeeping: lines whose predicate is `seen` or
`exists:` are 28%, 25%, 42% and 21% of the `learned` lines in runs 2 and 3 and the `valley` and `field`
scenarios. Most results state neither how well the act went nor why it failed (`restore.refused = True`). Some
do, in record form: the King's own covenants come back with `('force', 'Overwhelming')` and
`('force', 'Success')`; a refused requisition comes with `requisition.unlicensed = True` and
`purview:off_steward = True`; a failed interview with `absent = b_s_026_workshop`.

Played by hand (run 7) the same shape holds. I chose to examine the scriptorium; the next lap listed what the
bailiff now held, among it `scriptorium · finding.made = True` and `scriptorium · condition = 573`, and the run
closed with `inquiry examine formed 1 refused 0 found 1`.

### 4.5 On the pipe

The message a client receives is `deliberation`, `tick`, `person`, `situation`, `offer`, `digest`
(`play_surface.py:393-401`). The run ends with `end`, `content_hash`, `seasons`, `tick`, `deliberations` (`:447`).

**What crosses.** The situation's questions each carry the record that raised them, so what the person newly
learned arrives there. In run 5, after my first pick, the second message held 22 questions, 19 with a record:

```
b_s_026_workshop · watcher.seen = True · firsthand · doer p_npc_088          (the result of my own act)
b_s_026_workshop · card:card_hearth_fever = True · firsthand · doer None
p_npc_088 · body.changed = True · firsthand · doer None
b_s_026_workshop · seen = {'stratum': 'social', 'marks': [], 'who': 'p_npc_087', 'why': None}
```

The third message held 5 such records, the fourth and fifth none. A record's `doer` field is the only link from a
result to the person who caused it; nothing links it to the pick. Withheld rows cross too.

**What does not cross.** Which picks ran and which were dropped. The account as the transcript prints it (what
changed, what it was before, whose deed). The case board, the faction's standing, the ending and the reveal. The
pipe runs a bare season loop (`surface_trace`, `:361-365`) that reads no ending and does not carry a line on
after a death; the scenario runner's loop does both (`harness/scenarios.py:222-231`). By the code's reading, not
by a run, a seated person who dies stops being asked and the client hears nothing more until the run ends
`[CONFIDENCE: medium — read, not run]`. Sizes in run 5: 14 to 48 kilobytes a message for Carin.

### 4.6 Waiting, and the end

Between asks the engine resolves everyone else. On this container that was about five seconds an ask for Carin
and a season in 32 to 38 seconds. On the ninety-day branch one season at Carin's seat took 83 seconds, about 16
a stretch (run 16); the coordinator reports two to six minutes for later seasons (`30_state_for_fable.md` §3).
The player is shown nothing in that time. After one season the
transcript prints `ENDING unfinished drawn`.

### 4.7 What the player never meets

A map. A name for a record, a proposition or a question; the verbs and the kinds of event do have plain names in
the exported vocabulary (`engine/engine_params/names.json`: `"act.surveil": "watch a place"`,
`"event.travel.turned_back": "journey turned back"`) and no surface uses them. Their own attributes, age, heritage
or traits (the `Situation` has ten fields: the person's id, budget, body, capability, pursuits, stance,
conviction, scar, holdings and the questions). A calendar: the wire has only `tick`. A change of scale: nothing
zooms, opens or closes. On `main` a season is one tick in five laps with no days (`loop/driver.py:363-442`).

---

## 5. Subsystem by subsystem

One block for each row of `CURRENT.md` a player can touch. **Path** is *playable*, *result only* (the player
picks a verb and reads the result), or *none*.

**How NERS is read here.** At the level of the player's seat, by the cut test of `skills/ners/SKILL.md`. Its Rule 3
asks first whether the seat can be occupied at all. Where a choice exists in code and no play surface reaches it,
I do not grade N or the player's half of R for that choice: I write *not gradable at a seat* and say why, the
same for a fight, a battle and a hearing. A verdict that held is given with the attack that failed against it.
Every reading of R rests on one seed and one season and is provisional. E is read last and, where it judges the
printed text, says so.

### 5.1 The season loop, with scale transitions and player agency

- **On screen.** §4. Phases, in order: calendar, matter (weather, hunger, cards), then five laps of
  deliberate, resolve, encounter, witness, then census and endings (`loop/driver.py:363-442`).
- **Decides.** Up to five asks a season; each an ordered pick from 1 to 2,818 rows in the runs; 72 of the 75
  verbs can be offered.
- **Sees.** Records at the next ask (§4.4, §4.5).
- **While idle.** The engine runs; nothing is shown. On `main` the player cannot be idle while budget remains:
  every lap asks, whether or not anything needs them, and no plan is kept between asks. The ninety-day branch
  adds a calendar, a kept plan and reasons to stop, read at the opening of each of five stretches
  (`calendar_rows`, `stop_reasons` in that branch's `play_surface.py`). Run 16: Carin was asked once, at the
  opening (*"a season opens"*, stretch 1 of 5, days 1 to 18), and then sent four notices that the days ran on,
  each of which she may answer by halting.
- **Hands over.** To a scene only through `PlayHost`, which the transcript and the pipe do not pass.
- **Path:** result only.
- **NERS.** N holds. Attack: the seated ask is redundant, since the automatic chooser plays the same person.
  It failed: with the automatic pick the run is the plain run (`81768102…`); only a different pick moved the
  world (`965e7261…`). R, world half, holds provisionally: others plotted and declared war unwatched. R, player
  half, fails at a seat of office (a list of 2,818 is not a strategy). S fails two of its named tests on every
  shipped surface: the season does not *pause* for the player's own scenes and does not *zoom*. Method is one:
  one chooser, one budget. E, last: the root is simple (one question, one ordered pick); what defeats *intuit
  complex outcomes from simple choices* is that no result is tied to the choice that caused it.

### 5.2 Clocks and tracks

- **On screen.** Nothing. The wire carries `tick`; the year and season are on the person's view and not in the
  situation.
- **Decides.** Nothing; no verb belongs to it.
- **Sees.** A card drawn reaches the seat as `card:card_hearth_fever = True`. The card's written text is loaded
  and read by nothing at runtime.
- **While idle.** Cards, weather and dates advance by themselves, once a season.
- **Hands over.** Cards write stores, the condition of sites, bodies and drought, which feed settlements.
- **Path:** none. Church influence, turmoil and how near an ending stands are computed for instruments and
  discarded by the play loop.
- **NERS.** Not gradable at a seat: there is no seat. R, world half, holds: the fever and the drought are the
  unwatched world reaching the player.

### 5.3 Character model, NPC behaviour, decision layer

- **On screen.** The creation list (§4.1); in play, ten fields of one's own person.
- **Decides.** Who to be, once. Thereafter the character's leanings arrive as six numbers on every row. A player
  may pick against them; the engine narrows only by striking rows and by eligibility.
- **Sees.** Capability rises through `train`; pursuits move when argued with; scars and convictions change.
- **While idle, and without the player.** Every other person chooses by the same procedure, every lap.
- **Hands over.** The person's fields are the input to every scene (attributes, kit, wounds, standing).
- **Path:** playable as far as choosing who to be; the character sheet ruled "interactable" does not exist.
- **NERS.** N not tested. R, customization, fails for a player: nothing about one's person can be set, and
  `Person` holds attributes, heritage, traits and age (`state/carriers.py:893`) that the seat is never sent.
  S holds: the player's seat is the NPC's own procedure with the pick handed out. E, of the printed text only:
  fifteen weights to seventeen places are not a character a player can read; that is presentation, and Godot's.

### 5.4 Personal combat

- **Enters by.** `fight`, `capture`, `accept` (a `challenge` files the duel that `accept` answers). In the
  nine transcripts only the King was offered `challenge` (12 rows in his season); none offers `fight`, `accept`
  or `capture`.
- **Decides inside.** With a decider: once a round, among `engage`, `withdraw`, `switch`; `switch` is refused
  without a second weapon. I drove one fight this way (run 12) and was asked seven times, shown the round and
  each side's wounds and health; withdrawing at the third round ended it with a wound where pressing on ended
  it with a death. The intended choice was finer: an approach each phase (§3). It was built, measured and
  reverted, and Jordan ruled the menu not shipped (H-580); what remains is its field
  (`DuelRoundInput.plans`, *"per party `{phase: approach}`"*, `queries/inputs.py:848`), *"read by no round
  yet"* (`modules/combat/fight.py:284`). Depth of commitment is a draw, the defence comes out of the contest of
  reads, and yielding is a roll (`modules/combat/wrapper.py:357-359`, `:384-389`, `:642-651`); these are the
  engine's by design.
- **Sees.** `person.died`, `blows_landed = 3`, `fight_rounds = 7`, `first_blood = True`. The blow-by-blow
  trace exists and is returned (`seam/wrappers/combat.py:660`) and nothing in the season reads it. Captured in
  run 12, it held 86 events for seven rounds: for each exchange the depth of commitment, the contest of reads,
  the defence chosen, the roll, the contact and the outcome.
- **While idle.** A fight the player is not in is never shown; its effects arrive as records.
- **Hands over.** Body, death, capture, capability, a forgiveness stance (`loop/effects_combat.py`).
- **Path:** result only. Automated on every surface; the host hook is built and not passed.
- **NERS.** Not gradable at a seat: no player can reach the choice, and the finer choice Jordan described was
  measured not to pay and is not shipped. R, world half: on the ninety-day branch accepted duels killed office-holders
  (reported); on `main`, none. S: the suspension is designed and ratified and stops at the wrapper.

### 5.5 Mass battle

- **Enters by.** `march` with a posture. Only `storm` ships; `besiege` is added for one scenario.
- **Decides inside.** With a decider: at each window, one of `signal`, `order`, `rally`, `withdraw`, `none`, and
  in a lull `relieve`, `reform`, `commit`; an `order` carries one of nine standing behaviours. The
  `field_scene` harness runs battles with a host answering the windows from scripted policies; a counting
  policy was called 31 times in one season of the war scenario, 17 and 14 in its two battles (run 13), inside
  the five to twenty of `ED-907`. No surface takes a
  person's answer at a window. **An unplayed commander answers every window with nothing**: `npc_decider_roles`
  is empty and `window_responses` has no rows, by its own note; both must be filled before he acts (hole
  `H-943`). The army verbs (`form_unit`, `assign_troops`, `order_unit`) are offered as one bare row each, naming
  the army and nothing else; the menu that fills them (`harness/military_menu.py`) is used by `field_scene` and
  by no play surface.
- **Sees.** In run 4 the commander marched on empty towns: `field.unopposed = True`, `army.arrived = True`. A
  fought field returns won, lost or drawn and a summary by phase. **Positions are not kept in the season**
  (`massbattle.py:778`, `tracing(spatial=False)`); the replay that draws a battle exists only in a developer
  workbench outside the season (r).
- **While idle.** Other factions' fields resolve unseen and are heard of as records.
- **Hands over.** Losses to crowds' bodies, a grudge on the losers, stores, the army record, arrival.
- **Path:** result only. Automated on every surface a person can use; the host hook is built.
- **NERS.** Not gradable at a seat, as for a fight. Two things are observable all the same: a played battle
  would today be against a commander who never reacts, and there is no stream of positions to show one. The
  premise checks add that armies on crossing roads pass each other (coordinator's finding).

### 5.6 Social contest: the argument, the proceeding, the hearing

- **Enters by.** `argue`, `determine`, `covenant`, `interrogate` in full; `tell`, `lie` and `speak` abridged,
  with no choice inside.
- **Decides inside.** With a decider: at each exchange, a move (`argue`, `press`, `concede`, `rest`, `present`,
  and for some rites `answer`, `impugn`; the bench `rule`, `adjourn`) on a ground (`evidence`, `consequence`,
  `authority`, `solidarity`), with an exhibit. In run 6 I was offered 17 options, then 23:

```
-- exchange 0 · lp_accuser · for · issue fact · turns left 2
   hand · rec:hear:file:lp_accuser:0 · record · weight 1
   [0] argue consequence
   [3] argue evidence rec:hear:file:lp_accuser:0
   [12] concede
   [14] present rec:hear:file:lp_accuser:0
move (index, blank = the first): -- exchange 2 · lp_accuser · for · issue fact · turns left 1
   [0] argue consequence
   [1] argue consequence
   ...
hearing · 1 season(s) · seed 0 · tick 2 · ending dismissed · kind lost · exchanges 0 · writes 24
```

  The second list repeats each line. Between my two turns nothing told me what the other side said or how my
  argument landed, and I lost without a reason. **This blindness is the runner's, not the engine's.** Each
  option holds a `relation` (what the repeated lines differ in), a perceived worth `ev` and a perceived chance
  `p`; the view holds the other side's live point and the room's odds as the speaker reads them
  (`queries/inputs.py:354-363`, `:545-549`). The runner prints the move, the ground and the exhibit only. The
  verdict is drawn, not chosen.
- **Sees.** Through the play surface: `argument.won`, `matter.dismissed`. The exchange-by-exchange record is kept
  on the event and could be replayed.
- **While idle.** Arguments among others move pursuits; the seat hears of them as records.
- **Hands over.** A judgment writes an office, a ban or a penalty; an argument moves hearers' pursuits.
- **Path:** playable by hand in `headless --play` only; automated on the play surface and the pipe.
- **NERS.** The nearest thing to a game in the tree, and the one in-scene choice I could reach. As printed, the
  player's half of R cannot be exercised: seventeen options with nothing to tell them apart. As data, the means
  to choose are there. S: it pauses correctly where it is wired, with the same decider shape as a fight and a
  battle. N for the exchange not tested.

### 5.7 Faction and politics

- **On screen.** Rows. Each office verb appears once for each office it can be done through
  (`through off_king`, `through off_duke_valorsmark`).
- **Decides.** Twenty-five verbs of office (appoint, revoke, issue, dispatch, covenant, convene, determine,
  declare and so on). This is where the 2,818 come from. Orders to people under you are ruled free of the
  five and a matter for a management space (A-104). The list that would make them so is empty
  (`rosters.yaml:1891-1899`) and is not to be filled: the active plan decides an order is a relation read on
  each act and deletes the list (O1 in `proposals/2026-12-24-coordination/10_decisions.md`;
  `workplans/valoria_workplan_v17_part2.md:357`). Until that is built they compete for the same five asks.
- **Sees.** A faction's standing is a reading of the world, printed by the transcript as *"host (resolver-side,
  not his belief)"* and not sent on the pipe (`play_surface.py:451`).
- **While idle.** Other office-holders act: 48 acts were done through a seat in two seasons at seed 0 (run 15).
- **Hands over.** A writ or a petition becomes a docket and a sitting; a declaration and a march become a field.
- **Path:** result only; no screen of offices, vassals, treaties or a council.
- **NERS.** N not tested. R, player half, fails for want of the management space ruled in `ED-IN-0285` (16).
  Premise checks: no computed case is ever opened, and nobody is dismissed for defying an order (re-run in §13; first the coordinator's
  finding). A seams review relayed to this session during the work (seed 0, two seasons; not re-run here) adds
  what a player would see as wrong: two factions each taking a town in the same lap; every lie told being of
  the form "X does not exist"; the King offering an accord to his own heir on his own faction's creed, which
  run 3's offer shows from the seat's side (§4.2); and 116 of 119 levies failing for want of a council's consent.

### 5.8 Settlements and territory

- **On screen.** Rows, and records such as `shortfall:salt = 14`, `stores:grain = 68`, `condition.worn = True`.
- **Decides.** Seventeen material verbs (work, restore, build, found, transfer, exchange, requisition, migrate,
  move, train and others). The steward in `valley` was offered 9 to 39 rows.
- **Sees.** Shortfalls, stores and wear of the place they are in; refusals with their cause in record form.
- **While idle.** Weather, harvest, hunger, sickness and wear all run (`loop/matter.py:818`).
- **Hands over.** Acts write stores, sites and tenures; hunger reaches bodies; a `march` leaves for a field.
- **Path:** result only. The geography file has every settlement's position and the roads between them; nothing
  in the situation or the offer says who holds a place or where an army is. It reaches the seat only as records.
- **NERS.** N not tested. R: the seat has real options and no view of the town to weigh them by (the whole sheet
  exists in `harness/valley.py`, world-side). Premise checks: 25 of 33 peopled settlements starving after four
  seasons, and surplus nobody can draw on (coordinator's finding; re-run in §13: 26 of 37).

### 5.9 Fieldwork and investigation

- **On screen.** Rows; in `scenarios --play`, also a case board of claims, suspects and documents (run 7 printed
  `document rec:34ce44dbad2e7531 · account · …`). The board is not sent on the pipe.
- **Decides.** `examine`, `research`, `surveil`, `interview`, `interrogate`, `reconstruct`, `survey`.
- **Sees.** Findings as records. In run 4 the investigator watched a square and learned that someone there had
  asserted something (`proposition.uttered`) and that a neighbouring place had no grain; a `move` offered at
  *"believes 1.00"* came back `travel.turned_back = True` with no reason. Two pairs of rows were identical as
  printed (`lie Sq … to=p_bench_b`, twice).
- **While idle.** Others investigate by the same verbs.
- **Hands over.** A conclusion feeds a petition, a case and a judgment.
- **Path:** result only. Nothing is walked, searched or questioned in a scene; a finding is one roll.
- **NERS.** Ruled a minigame (`ED-IN-0285` 16) and a scene of its own (`ED-IN-0516`); today it has no inside, so
  there is nothing to cut and nothing to grade.

### 5.10 Threadwork

- **Path: none.** One verb (`thread_read`) and it is withheld; `knot` does not resolve; the model under
  `systems/threadwork/sim/` is imported by nothing in `engine/` or `modules/`. Held by Jordan until the plan's
  final reading (`ED-IN-0412` C1). Nothing to do here but say so.

### 5.11 The narrative readings, strife, articulation

- **For the player: none.** `chronicle`, `storybar`, `arc` and `strife` read finished runs for an agent;
  `telling.yaml` is read only by harness readings (`chronicle.py`, `spans.py`). The player's account is §4.4.
- **NERS.** R, world half, is what these instruments measure, and they stay instruments. For the player the
  articulation is presentation (ruled, `ED-IN-0284`), so it is Godot's to render from rows and keys (the supply
  report, §9 item 3), not Python's to write.

### 5.12 Dice and resolution

- **For the player:** the chance on a row (*"believes 0.54"*) is the character's belief and is absent on most
  rows at an office seat; the band of a result is stated for some acts and not for most (§4.4). One method
  everywhere, so S holds.

### 5.13 The rest

The code architecture, the plan, the propagation specification, the archived wrapper doctrine, the evacuated
board game, the retired campaign driver and the draft decision policy have no face to a player. The Godot
conversion row is §7.

---

## 6. The whole, and the handovers between scales

**A person's act reaches every scale, and the player is shown none of the crossings.** The engine does carry a
choice upward and outward: a march becomes a field, a field becomes losses in a town's crowd and a grudge; a
petition becomes a docket and a sitting; a card becomes a shortfall. Requirement R-01 (*decisions must
propagate*) rests on this and two of its three conditions are recorded as holding.

For the player the scales are one flat list. The King's rows mix a cottage, a town's grain, a duchy's office and
a declaration of war, with nothing to say which scale a row acts at. There is no moment at which the view moves
from the realm to a hall to a field. The ruled picture is the opposite: a world surface where the player meets
people, management spaces over the realm, and minigames the loop calls and returns from (`ED-IN-0285`).

| handover | engine today | for the player today |
|---|---|---|
| person to scene (fight, hearing) | a call out that suspends the season and returns a typed result (`PlayHost`) | not passed by the transcript or the pipe; resolves unseen |
| person to settlement | acts write stores, sites, tenures | read back as loose records; no view of the town |
| settlement to province and realm | offices act *through* a seat; standing is a reading | rows marked `through off_king`; standing not sent |
| realm to battle | `march` declares, the field resolves at encounter | `field.unopposed`; no battle shown |
| season to season | endings read; a dead seat's line carried on, in the scenario runner's loop | on the pipe: neither |
| play to the end | the reveal of what was true beside what was believed | built; no caller outside tests (grep of `engine`, `modules`, `tools`) |

**One structural observation.** There are two season loops for a seat. The scenario runner's
(`harness/scenarios.py:206-240`) takes a host, reads endings and carries a line on. The pipe is built on the
other (`surface_trace`), which does none of the three. Most of what the pipe lacks, the first already has.

---

## 7. In Godot: the screens, and what carries each

The 4.7 pages were fetched for every class named here; each loaded on that branch. Base:
`https://docs.godotengine.org/en/4.7/classes/class_<name>.html`. The supply report (§6.4, §7) lists what Python
should therefore not build; this table says what each screen of the walk needs.

| screen or moment | Godot carries it with | what it needs from the engine | sent today |
|---|---|---|---|
| the pipe | `OS.execute_with_pipe` (*"`stdio` - FileAccess to access the process stdin and stdout pipes (read/write)"*; *"implemented on Android, Linux, macOS, and Windows"*), `FileAccess.get_line`, `JSON` | one line out for each thing the player must see or answer | offers, with what was learned among the questions |
| waiting on the engine | a `Thread` for the read, or the pipe opened non-blocking (*"read and write operations will return immediately"*) | a message that says the engine is working, or days passing | nothing |
| choosing who to be | `ItemList` or `Tree`; a `RichTextLabel` sheet | name, office, place and a few plain facts for each person; crowds left out | ids, holdings, weights |
| the offer | `Tree` (*"can be selected, expanded and collapsed"*; *"multiple columns"*): verb, then object, then terms; `LineEdit` to filter; `PopupMenu` on a person or place | the rows and their question (sent); a choice of question; a key for every id | rows sent flat under one question, ids |
| the outcome and the journal | `RichTextLabel` with `meta_clicked` links to people and places | what became of each pick; what was learned, as an account | records among the questions; no fate of a pick |
| the map | `Polygon2D`, `Line2D`, `Camera2D` (`zoom`), `Area2D` for picking by the `input_event` signal it inherits from `CollisionObject2D` (*"Requires input_pickable to be true and at least one collision_layer bit to be set"*), a `CanvasLayer` for panels over it | what the seated person believes: who holds what, armies, journeys | the bare geography export only |
| the character sheet and management spaces | `TabContainer`, `Tree`, `ProgressBar`, `Control.tooltip_text` | the person's own fields; the lists of lawful options | ten fields |
| a hearing | `Control` panels, `ItemList` for moves, `RichTextLabel` for what was said | a message at each exchange: the hand, the options with their chance and worth, the other side's live point | none on the pipe; the engine holds all of it |
| a duel | `AnimationPlayer` or `Tween` over the trace; buttons at each choice | a message at each phase; the trace | neither |
| a battle | `MultiMeshInstance2D` for many soldiers, `Tween` between positions, buttons at each window | positions up to each window; the window's view | neither; positions are not kept |
| opening and closing a scene | a scene instance added over the map; `SceneTree.paused` with `Node.process_mode` (`PROCESS_MODE_WHEN_PAUSED`) so the map waits | which scene to open and its typed input | nothing |
| the world surface | `TileMapLayer` rooms, `Area2D` to notice who is near | who is at the place and the offer keyed by person | the offer, not keyed by person |

Run in Godot 4.7.1 (run 17, §13): the pipe works as the table says. `get_line` on a blocking pipe waits for the
engine (3 to 11 seconds an offer), so the read belongs on a `Thread`; the non-blocking pipe also works, polled.
Every number arrives as a float, and a reply built from one (`{"pick":[0.0]}`) is refused by the engine, so the
client must send whole numbers. One caution from the pages: `SceneTree.change_scene_to_packed` *"Changes the
running scene to a new instance"*, which would discard the map; a scene opened over the map avoids that.

**What Godot makes unnecessary to build in Python, from the walk:** how the offer is laid out, folded and
filtered (a `Tree` does it from the rows as sent); every sentence (rows and keys, then `tr()`); the layout of a
sheet, a journal or a board; the pacing and animation of a fight or battle; pausing. **What only Python can
supply:** the facts; the lawful options and which of them are one act in several forms (the rule half of v18's
INST/3); the chance as the character believes it; the moments at which the player is asked; what became of a
pick; and what the player is entitled to know.

---

## 8. NERS, in one table

Read at the player's seat (§5's method). Every R reading is provisional: one seed, one season.

| subsystem | can the seat be occupied | N | R: the player | R: the world unwatched | S: pauses, zooms, one method | E (last) |
|---|---|---|---|---|---|---|
| season loop | yes, result only | holds (attack: the automatic chooser makes it redundant; failed on the hash) | fails at offices | holds (plot, war) | no pause, no zoom; one method | simple root; no result tied to its choice |
| clocks | no seat | n/a | n/a | holds (fever, drought) | n/a | n/a |
| character | choose once | not tested | no customization; own person mostly unsent | n/a | holds | of the text: unreadable |
| personal combat | in-scene: no | not gradable at a seat | not gradable; the approach menu was measured not to pay and is not shipped (H-580) | deaths on the branch only (reported) | suspension built, not passed | n/a |
| mass battle | in-scene: no | not gradable at a seat | not gradable; the enemy commander never reacts | thin (coordinator) | no pause; no positions | n/a |
| social contest | in-scene: by hand, one runner | not tested | as printed, cannot be exercised; as data, the means are there | arguments run; no case is ever opened on `main` (coordinator) | pauses where wired | of the text: 17 to 23 options alike |
| faction, politics | yes, result only | not tested | no management space; free orders not built | office-holders act (48 acts through a seat in two seasons); justice and orders fail (re-run, §13) | one flat list across scales | 2,818 rows |
| settlements | yes, result only | not tested | options with no view of the town | runs; the realm starves (coordinator) | no view at any scale | n/a |
| fieldwork | yes, result only | nothing to cut | one roll, no inside | runs | no scene | n/a |
| threadwork | no | held | none | none | none | n/a |
| narrative readings | no seat | instruments | n/a | they are its measure | n/a | n/a |

**The pattern.** The method is one, and where N could be attacked it held. What fails or cannot yet be graded,
at nearly every seat, is the half of R that needs the player to see enough to think, and the half of S that
needs the game to stop and change scale for them. Neither is a fault in a rule. Both are things not yet handed
to the player.

---

## 9. What stands between today's engine and a playable game, ranked

Ranked by what stops a player soonest. **Bin:** *refine* (hand out or wire what exists), *build* (new work on
existing parts), *in flight*, *held*.

| # | gap | evidence | bin | what closes it |
|---|---|---|---|---|
| 1 | The fate of a pick is silent, and no result is tied to the act that caused it | run 5: three picks dropped unannounced; `deliberate.py:162-165` | refine | say which picks ran, which were dropped and why; mark each result with its act |
| 2 | What was learned crosses only as question records | run 5, second pass: 19 records among 22 questions | refine | send the account as an account (the engine computes it; the transcript prints it). The supply report §9 item 1 |
| 3 | The player's own scenes do not open | `play_surface.py:364` passes no host; `PlayHost` exists; the scenario runner's loop takes one | build | a message at each choice inside a scene, on the same pipe. The supply report §9 item 6 |
| 4 | The offer is not a choice at an office seat | run 3: 1,275 to 2,818 rows, one question | refine | lead with the rows the engine marks as prompted by a standing occasion (26, then 86, for the King), grouped by the first question's own tags; fold the rest by person or place, then verb, then terms, in the client (the 2,818 rows concern 103 people and places with at most 11 verbs each); offer a later question (A-48) as a piece of news to answer, which needs a second exchange on the pipe and does not shorten the standing list; make acts that differ only in form one entry (v18 INST/3); orders become a relation read on each act when the active plan's decision O1 is built, and nothing is added to the orders list |
| 5 | Most things shown have no name a player can read | §4.7 | refine | use the names that exist for verbs and event kinds; give records, propositions and questions a key; make person ids on the wire match the export's |
| 6 | The world does not answer the acts a player tries first | coordinator's premise checks and seams review | in flight | proposed plan v18's five sentences |
| 7 | The seat has no map knowledge | §5.8; the wire carries no place, holder or army | build | the map as the person holds it. The supply report §9 item 2 |
| 8 | The season in days is not on `main` | `main`: five laps, an ask each while budget lasts, no calendar | in flight | pull request 813, approved for now (25 December) |
| 9 | Scenes are thin where they can be reached | §5.4 to §5.6 | hearing and duel: refine; battle: build | hearing: send the chance, the worth and the other side's live point, which the view and options already hold. Battle: keep positions for a watched battle (the supply report §9 item 7); give unplayed commanders their responses and name the role (`H-943`). Duel: nothing to build under the standing ruling (H-580); show the exchanges from the trace the fight already returns |
| 10 | Death, succession, the ending and the reveal never reach the player | §4.5, §6 | refine | put the pipe on the loop that already reads endings and carries a line on; add the heir's choice as a message |
| 11 | The character sheet is ten fields; a crowd can be seated and is offered nothing | §4.1, §4.7; run 8 | refine | send the person's own fields; list only named persons `[ASSUMPTION: a crowd is not a character to play — basis: the avatar ruling says "their character", and the crowd seat is offered no act]` |
| 12 | No world surface, and no inside to fieldwork | `module_kinds`: *"DELIBERATE's player mode, unbuilt"* | build, after 1 to 5 | §10's reading |
| 13 | Threadwork has no path | §5.10 | held | Jordan's hold stands |

**Against the supply report.** Gaps 2, 3 and 7 are its §9 items 1, 6 and 2; gap 5 is near its item 3; the battle
and duel halves of gap 9 are its item 7. New from the walk: the silent fate of a pick (1), the office seat as
played with the two unmet rulings (4), death, ending and reveal (10), the sheet and the crowds (11), the
hearing's means of choosing being held and unprinted (9), and the two loops (§6).

**Order of work this implies.** Gaps 1, 2, 5 and 11 are additions to what one message carries. Gap 10 and gap 3
are both met soonest by moving the pipe onto the scenario runner's loop, which already has a host, endings and
succession; the hearing is then the first scene that can open, since it is the only one already played by hand.
Gap 4's question choice needs a second exchange for each ask. Each of these changes the frozen contract and so
writes an `ED-GO-` row (`ED-GO-0011`). None was sized by building it `[CONFIDENCE: medium — read, not built]`.

**Not ranked: the wait.** Five seconds an ask on `main` is tolerable; two to six minutes a season on the
ninety-day branch is not, for a player. It is the port's problem and is not a reason to hold anything above.

---

## 10. For Jordan

**No question survives CLAUDE.md §0's five tests.** Two looked open and are answered.

- **What the player decides in a duel** is answered twice by you. Your intent of 12 November was an approach each
  phase (aggressive, normal, defensive). On 26 November, after that menu was built and measured, you ruled it
  not shipped: the leans moved results, but the policy tested on them had no edge, and a menu *"would need a
  redesign … which is new work"* (H-580). So a duel's choice today is to press on, break off or change weapon
  each round, and that stands until a redesign is asked for. The two older questions filed as J-15 (whether
  unwatched fights span scenes; whether duel mode opens the three closed moments, recommended no) are not
  re-asked here.
- **Whether the proof a case needs is shown** (`ED-924`, open since June between two archived designs) is
  answered by the code and by A-141: every option already carries the chance and worth the speaker perceives,
  and the view carries the odds as he reads the room, which may be wrong. Showing them is what §C.11 allows. It
  is gap 9's hearing half, and the ledger row can be closed by its lane.

**One reading to confirm.**
`[ASSUMPTION: the world surface is walked, in rooms drawn once for each kind of building, not once for each
building — basis: your six precedents are all games of walking and meeting, and the realm has 263 buildings of
some twenty kinds]`. If you meant a place shown as a panel of who is present, the first playable is nearer and
cheaper and loses the encounter your precedents share. Nothing in this report is undone either way: the
recommended order (§9) builds the panel's data first in both cases.

**Consequences of what is already ruled, for the player, with nothing to decide:**
- The player sees a map of what their person has learned, which can be stale or false. The true map is the end
  reveal's.
- In a battle the player commands at windows and does not steer units (`ED-907`).
- In a duel the player presses on, breaks off or changes weapon each round and watches each exchange; the
  approach menu is not shipped (H-580), and depth of commitment, the read and yielding stay the engine's.
- Orders to people under you are free and are given from a management space, not from the five.
- The game is one person's life and then an heir's. Nobody has ruled that a player may take a faction or change
  seat while alive, and nothing here assumes it.

---

## 11. Not verified

After the second pass (§13):
- In Godot only the pipe, the parsing and the folding of an offer were run. No screen was built or drawn.
- The ninety-day branch was run for one season at one seat only.
- Two claims are still a reader's word (marked (r)).
- Of the relayed seams review, "two factions each taking a town in the same lap" was not checked, and its count
  of failed levies is not this tree's (§13).
- Whether one answer dominates a duel's round choice was not measured; one comparison shows the choice matters.
- What a dead seat's client receives is read from code, not seen.
- The stored readings of the nine requirements predate about a hundred merges (`30_state_for_fable.md` §1).
- `.audit/` was listed, not read. No CI result was read (CLAUDE.md §11).

## 12. The critic's pass

One critic, read-only, on the model tier and effort the request named for reviewers, steelmanned the draft and
what it rejects and attacked it once. It ran nothing and fetched nothing. Its corrections are applied above and were not
themselves reviewed.

**Two findings changed the report's substance.**

1. *The draft's headline was false.* It said the pipe reports nothing of what happened. The pipe does carry what
   the person learned, as the records inside the questions asked of them. My first pipe run had kept only the
   message keys and cut that field short. I re-ran it recording every question (§2 run 5, §4.5): the critic was
   right. The finding that survives is narrower: the fate of a pick is silent and no result is tied to its act.
2. *The draft put to Jordan a question he had answered.* It asked what the player decides in a duel, called it
   J-15, and recommended opening commitment, defence and yielding to the player. His intent of 12 November
   answers it (an approach each phase); J-15 is two other questions; commitment is a draw, the defence comes out
   of the read that the two-modes design says must stay closed, and yielding is a roll under A-24. The item is
   withdrawn, with a second (`ED-924`) that the code and A-141 already answer.

**Also corrected on its findings:** the free-orders ruling (A-104) was missing where it bears most; "nothing has
a name" was wrong for verbs and event kinds; "no degree, no reason" was overstated; the "stops only when
something needs them" sentence was misattributed and is not a build step; the army menu does have a harness
caller; `speak` is abridged; a hand-play runner (`scenarios --play`) had been missed, and I then played it; the
NERS grades gave one state three different marks and are now one, with untested verdicts marked as such; the
sizes of the work in §9 were asserted and are now marked as unbuilt estimates.

**What it could not break:** the run figures (row counts, shares, hashes, the 17 and 23 options); the code claims
it opened (no host on the transcript or the pipe, no ending or succession on the pipe, unreleased picks not
kept, positions off, the fight trace unread, silent commanders); the quotations of `ED-IN-0285`, `ED-IN-0306`,
`ED-907`, A-48, A-49, A-130, A-133, §C.11 and the avatar sentence; the reconciliation of *"No state is hidden"*
with A-49; and every Godot quotation and node against the fetched pages.

**What it narrowed without defeating:** that the printed text is an agent's instrument (E is now read against
the data, or labelled as of the text); that "result only" is the ruled automated mode (Path now says the hook is
built and not passed); and that the supply report already holds three of the gaps (§9 now says which).

**What it did not check:** anything by running; the branches; the readers' duel and battle; and one search across
handoffs and workplans that the repository's search guard refused, so a later duel ruling it did not see could
exist.

## 13. The second pass: every reader's claim opened or re-run

Asked for by Jordan (*"verify claims"*). Each claim the first version took from a reader was opened at its cited
line, recounted, or re-run. Nothing in this section was reviewed by a critic.

**Opened and found as stated.** Creation is a pick among seated persons (`decision/sheet.py:89-110`); the line's
continuation, heir then sworn (`rosters.yaml:4828-4844`); the two-modes quotation; the rows `ED-IN-0349`,
`ED-IN-0360`, `ED-IN-0516`, `ED-IN-0518` and A-48, A-49, A-104, A-130, A-133, A-141; the verb table (75 rows, 74
the engine can carry, `craft` and `thread_read` withheld at `data/fixtures.py:1485`, so 72 on offer; the grouping
17 material, 9 army, 4 violence, 7 fieldwork, 25 office, 12 social, 1 thread is a true partition); which verbs
contest *the body*, *a field* and *a standing*; which social verbs are full and which abridged; the season's
phases (`loop/driver.py:363-442`); the calendar on the view and not in the situation; the person's fields; card
text loaded and read by no loop code; clocks called from neither the loop nor the decision code; endings read
and returned at `:440-441`; scruples striking rows; the one shipped march posture; eight window commands, nine
standing behaviours, eight triggers; the verdict drawn in `_close` with no caller passing `rulings`; a hearing's
exchanges written on the event; the handovers after a fight and a field; conclusions deposited and read;
threadwork imported by nothing; 32 seats and 2 foreign; `reveal` with no caller outside tests.

**Run again, by me.**

| what | result |
|---|---|
| a duel with a decider (run 12) | asked 7 times; the view holds the round and each side's wounds and health; "withdraw" at round 3 gave *Wounded* where "engage" throughout gave *Felled*; the trace holds 86 events |
| a battle with a counting decider (run 13) | 31 windows in the season: 17 and 14 in the two battles, 5 and 4 of them lulls |
| the repeated pick (run 14) | one act in her store after five identical picks; budgets 5, 4, 4, 4, 4; the same world hash as the pipe run |
| a chosen question (run 11) | a later question gives the King 5, 19 to 25, then 20 to 30 rows, against 1,275 to 2,818 on the first; Carin 6 against 29. None of the King's is an act of office (*through off_king* does not occur in the output). The questions put to the King number 24, 117 and about 28 |
| the King's first question, read row by row (run 11) | it carries every standing occasion as tagged referents (offices 31, settlements 37, larders 30, markets 29, the needy 4 then 16, and others). Rows with a nonzero occasion term: 26 at the first ask (establish 12, dispatch 11, seize a place 2, found 1), 86 at the second (requisition adds 60) |
| the default offer folded by person or place (from run 3's largest offer) | 2,818 rows concern 103 people and places; none has more than 11 verbs; only `covenant` has more than a dozen variants for one counterpart (92) |
| the ninety-day branch on its pipe (run 16) | one ask at the opening with `stretch`, `why`, `calendar`, `sent`, `kept`; four `runs_on` notices; 83 seconds |

**The cited premise checks, re-run on `main` at seed 0 (run 15).**

| as cited | re-run here |
|---|---|
| 25 of 33 peopled settlements starving after four seasons | 26 of the 37 settlements that are not empty: 6 after two seasons, 21 after three, 26 after four; 11 fed |
| no computed case is ever opened | `open_case`: formed 0, attempted 0, in four seasons |
| nobody is dismissed | `revoke`: offered 4 times, attempted 0, in two seasons; 0 in four |
| courts decide nothing | `determine`: 0 in four seasons |
| every lie told is "X does not exist" (24 of 24) | 12 of 12 after two seasons; 21 of 23 after four |
| the King offers an accord to his own heir and a guildswoman | his covenants in four seasons: homage and accord to `p_npc_031`, homage and accord to `p_npc_085`, homage to `p_npc_030`; 030 and 031 are his kin |
| 116 of 119 levies fail for want of a council's consent | **the count is not this tree's.** Here `requisition` was attempted 32 times in two seasons and refused 32 times, as `requisition.unlicensed`. The failure is the same |
| two factions each take a town in the same lap; crossing armies pass each other | not checked. Two towns were seized in two seasons |
| the world's activity | two seasons: 9 fields fought and 10 unopposed; 23 of 75 verbs built out; 202 of 303 declared event kinds never seen |

**In Godot 4.7.1, headless (run 17).** A scratch script outside the repository; no screen was drawn.

| what | result |
|---|---|
| starting the engine | `OS.execute_with_pipe` returned `stdio`, `stderr`, `pid`; five offers and the closing line were read and answered |
| reading | `get_line` on a blocking pipe waits for the engine: several seconds an offer (5.8 to 10.6 in the output kept). With the pipe non-blocking it returns at once and was polled, 38 to 82 empty reads an offer at 100 milliseconds |
| numbers | every number arrives as a float, `tick` and each row's `index` included |
| replying | `{"pick":[0.0]}` is refused (*"`pick` is not a list of row indices"*); `{"pick":[0]}` is accepted |
| size and speed | Carin: 14 to 55 kilobytes an offer, parsed in about 2 milliseconds. The King: 410 to 823 kilobytes, parsed in 11 to 21 milliseconds and folded into a `Tree` in 15 to 37 (2,768 rows into 40 verbs and 421 verb-and-object groups) |

**Currency.** `main` moved by 42 commits while this session worked (pull request 912, this report's first
version, among them; also OFFER/4, INST/1 and FOOD/1 of plan v18). The files the findings rest on
(`harness/play_surface.py`, `harness/scenarios.py`, `decision/sheet.py`, `loop/deliberate.py`) did not change.
Re-measured on `main` at `64a6aa2a1`: the King's default offers are 1,287, 2,668, 2,831, 2,831 and 2,831 rows,
and the fold is the same (103 people and places, at most 11 verbs for one, 92 variants of a covenant). Every
other figure in this report is of `ff0896b6`.

**What this pass changed in the report.**
1. Finding 4 and §4.2 now say what the default offer is made of: the first question, on which the engine hangs
   every standing occasion, with 26 and then 86 of the King's rows marked as prompted by one. This pass first
   got that wrong (item 7).
2. §7's gap on reading a pipe from Godot is closed, with two facts a client must respect (read off the main
   thread; send whole numbers).
3. *"Other office-holders act every lap"* was more than was seen; it is now a count.
4. *"The scene slate of 5 to 7 offers"* is not in the archived file as cited; reworded to what it says.
5. The fifth repeated pick, the windows in a battle and the duel run are now seen, not inferred or reported.
6. §10 had said the duel's approach menu was *"building, not a ruling"*, on the critic's correction. That missed
   a later ruling: the menu was built, measured not to pay, and ruled not shipped on 26 November (H-580). §3,
   §5.4, §8, §9 and §10 now say so.
7. **Two errors of this pass itself, found by the critic of the interface design and then confirmed by me in the
   code.** This section first said the default offer was the sum of all questions and that choosing a question
   (A-48) was the engine's own answer to the size of the list. It is not: the shipped rule is `first`
   (`data/fixtures.py:661`), the first question carries all standing business, and a later question gives a short
   list about one piece of news with no act of office. It also asked for the free orders list to be filled; the
   active plan had already decided that an order is a relation read on each act and that the list is deleted.
   Finding 4, §2 run 11, §4.2, §5.7, §9 gap 4 and the table above are corrected.

**What it found that the first version had missed.** The creation row already carries a `cohort` flag, so leaving
crowds off the list needs no new fact. The exports already hold words written for a player: a line of text on
each card (*"no rain comes, and the fields here will give little for the rest of the year"*), on each battle role,
and a name for each verb and event kind. And the engine already computes, for a seated person, an era marker,
the stories they hold, portents, a recap of what changed, a case board and a derivation of any value from their
own ledger (`decision/sheet.py`, `queries/person_q.py`), none of which the pipe sends.

