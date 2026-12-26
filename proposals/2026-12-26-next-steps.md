# Next steps for Valoria, 25 December 2026

For the coordinating session. Read against `main` `25ad388af`; every reading marked **run** was made by me on that commit
(Python 3.11, seed 1 unless said). Reads that I did not check say **reported**. Commit and pull request numbers are `#`.

## 0. Corrections after one adversarial critic (read these over the text below)

The main finding reproduced and the six first tasks stand. Changed, and already sent to the builders:

- **Petitions and councils:** three links more than the text says. Nothing prompts a judge to decide; matters can reach a
  court that can never decide them; and a granted levy stays with the judge unless the lord may act on a resolution
  addressed to him that he has heard of (now allowed, never for the man who decided it). The King's own petition has no
  room to be heard in, and 12 of the 28 starving towns eat from his duchy's store.
- **Forgiveness:** the main cause is the penalty for forgiving someone of higher rank, not the grudge setting. Forgiveness
  no longer reads it (coordinator's decision, reversible).
- **Stores:** the levy's chance of success is left alone; no setting of the one named could meet the aim.
- "No two tasks share a function" is wrong: the ninety-day merge lands last and resolves them by hand.
- Trade and peace must wait for the people-and-offers merge.

## 1. Verdict

**What most limits the game is that its answers are built and nobody is given a reason to use them.** Of 578 acts
people chose in two seasons (run), 243 were chosen for liking or disliking someone, 138 because the act answered a *reason* stamped on
what they were asked (worth about 9 points), and 193 for nothing in particular (no term above 1). The acts that would feed, judge and
make peace have neither. `transfer` was offered on 25 questions, `convene` on 82, `exchange` on 184, `open_case` on 7, `carry` on 3
and `revoke` on 35, scoring at or near 0: **one attempt in all, a trade.** The levy does have a reason. It was tried 44 times and refused 39
times for want of a council's vote, and no council ever sits, because calling one has no reason attached. So towns starve, nothing
is judged, and wars do not end. The second limit is that the work lives on two trees, `main` and the ninety-day branch. More
verbs, buildings or cards will help neither.

**The hunger is not a shortage (run, with controls, no one acting at all):**

| towns starving, of 37 (seed 1, nobody acting) | after 3 seasons | 4 | 5 | 6 |
|---|---|---|---|---|
| as it is | 14 | 28 | 30 | 30 |
| each season I carry the towns' surplus up to their duchy by hand | 1 | 18 | not read | not read |
| the same, and the crowds do not grow | 1 | 16 | 16 | 27 |

- Mining and craft towns grow no food and eat from the duchy's store. That store starts full and nothing refills it: grain
  1,040 → 741 → 437 → 166 → 0, salt 1,120 → 840 → 560 → 280 → 0. Meanwhile the farm and harbour towns pile up
  2,227 grain and 2,021 salt. A season's need is about 1,090 grain and 545 salt.
- Moving stock up inside each duchy only delays it, because the duchies then split: after five seasons Valorsmark has 969 grain and Hafenmark and
  Varfell have none, holding 393 and 674 salt. The realm as a whole still has two seasons of grain. **They must trade, or take from each
  other.** That is a good game, and no one is prompted to start it.
- Every crowd grows by one head in the same season, the fourth, because all of them count "quiet seasons" from the day the
  world was made: 109 heads to 137, or to 154 when fed, in one season.
- **One prompt proves the point.** With a single row added in memory (`matter`, answered by `convene`) councils were called
  26 times in four seasons against 0, and 20 dockets formed against 0 (the same run also let any complaint prompt a petition). Still no levy was licensed: the next broken link is
  that the lord's petition never reaches the docket (1 matter docketed in four seasons).

## 2. Corrections to the reports, before anyone builds on them

| reported | what I found |
|---|---|
| `transfer` never tried, mostly for lack of a `from` | It is formed 70 to 144 times a season and scores 0. When a lord's own store fails, that store is left out of "places in need" (he would be giving from it), so the act he has left is the levy. |
| Wave 2 of plan v18 must wait for the ninety-day merge | **Not so for food, councils and courts.** `_derive_operand`, `places_in_need`, `consented`, `matters_awaiting`, `complaints_held`, `petition_venue`, `parties_before`, `docket_question`, `dock_petitions`, `_eff_determine`, `_eff_open_case`, `_eff_carry` are byte-identical on `main`, `claude/days-spine` and #915. They can be built on `main` now. |
| growth reads the wrong season's draw | Unconfirmed, and not the main fault: the crowds' clocks are all in step (above). |
| `forgive` never succeeds, nobody knows why | Its settings. `grievance_step` 0.5 was kept although its own register row (H-1262) says every value above 0 breaks its 80 % failure bound, and since BONDS/2 the obstacle counts the grudge **and** the wrongs that made it. Run: a small grudge fails 62 to 65 %, a grudge of 2 or more fails 86 to 90 %. |
| `oracle_pins.json` breaks its number contract | Confirmed: 73 bare numbers at or above 2^53. |
| `head()` can name the newest member over the seat's holder | Confirmed by reading: it returns the last graded `commit`, and `commit` now writes grades. |
| Parliament has two seats | Confirmed: `venues.yaml` says S-018, `venues/crown.yaml` builds its hall at S-001 (`ED-IN-0353`: one parliament). |
| READ/A of plan v18 | Done by this file for items 1, 2 and 4. Do not spawn it. |

Not checked by me, so a card's first step is to reproduce it: a bargain struck with an absent person (`_sat`), the retry
in `driver.py`, one random stream per battle estimate, the failed appointment, the petition re-slotted to a duke.

## 3. Build cards

**House rules for all.** Base `main` unless the card says otherwise. One track, one session. Reviewers run Opus at extra-high effort (the owner's
instruction); builders run the model named. Each card runs its own test files plus one reading, never the whole lane, unless it says so.
Nobody but PINS re-records a stored value. Several cards share a file and none shares a function; whoever merges second re-derives
`season_registries.json` and `sim_params.json` and never merges them by hand. A card whose "wrong if" comes true reports it and stops; it does not tune until it passes.
Sizes: S under 2 hours, M half a day, L a day, of one session's time `[ASSUMPTION: from today's sessions, not measured]`.

**If sessions start being refused, spawn in this order:** LAND, HEAR, FEED, DAYS, SEAT, WAR. Six is the most to run at once, and no
separate reading sessions: each card carries its own proof.

### In hand (coordinator)

**LAND/1 · #922 and #919 together.** Already on `claude/integrate-late-1798241240`. Merge when its run shows no red that
`main` does not have. Keep #919's factor on the whole step in `_node_advance`, as its session asked.

### Wave 1: start now, in parallel, no ruling needed

**LAND/2 · the people close, and forgiveness can succeed** (#915, then close #873)
- *Player sees:* you can be forgiven, seldom for a great wrong and often for a small one. You are no longer offered
  bargains with people who are not there.
- *Do:* merge #915 onto LAND/1 (conflicts in `season_registries.json`, re-derive it; `options.py`, `person_q.py`,
  `verb_table.yaml`, by hand). Count a wrong once in `_grievance_of`. Set `grievance_step` so the
  heaviest grudge seen in play fails no more than its own stated 80 %. `test_task_draw.py` is not touched.
- *Files:* #915's; `seam/wrappers/sigma.py::_grievance_of`; the `grievance_step` key; the H-1262 row's text goes in the PR for the coordinator.
- *Depends on:* LAND/1. *Model:* Opus. *Size:* M.
- *Proof:* `test_task_draw.py` green unedited; over four seasons at seeds 0 to 2 at least one `forgive` succeeds and more than half of all fail.

**HEAR · a petition is heard, and a council's vote licenses a levy** (v18 JUSTICE/1, COUNCIL/1, COUNCIL/2 as one track)
- *Player sees:* you can ask a council for something and get an answer; lords call councils; a levy can be lawful.
- *Do, in this order, stopping at each link until it yields:* (1) row `matter`, answered by `convene`; (2) a reason for a lord
  refused for want of a vote to petition for it (today `complaint` asks for a shortfall claim he does not hold); (3) the petition reaches the
  docket of the room that sits (`dock_petitions` finds its room by `petition_venue`); (4) the sitting decides and mints the
  resolution; (5) the levy is licensed. Take `members_of` from #799 for who sits, then close #799.
- *Files:* `rosters.yaml: occasion_answers`; one stamp line in `questions_for`; `petition_venue`, `carried_matter`,
  `parties_before`, `docket_question`, `members_of` in `world_q.py`; `dock_petitions`; `_eff_carry`, `_eff_determine`; tests
  `test_dock_petitions.py`, `test_courts.py`, `test_sc_consent.py`. **Not** `sittings_before`, `courts_of` or `_eff_convene`: those differ on the
  ninety-day branch. If the fault is there, tell DAYS.
- *Depends on:* nothing. *Model:* Opus. *Size:* L.
- *Proof:* four seasons at seeds 0 to 2: matters determined, and a levy first refused for want of a vote later taken on a council's resolution, in two of three seeds (determinations now 0). Wrong if a council of one licenses its own caller, or a
  bench hears a petition against its own holder.
- *Starting instrument:* `/tmp/claude-0/s/129124329607/scratchpad/ns_arms.py <base|both> <seed> <seasons>` (paste it into the card; the scratchpad does not last).

**FEED/1 · lords fill their stores before they are empty, and crowds do not all grow at once** (v18 FOOD/2, FOOD/4)
- *Player sees:* a famine has a cause you can name (a war, a bad harvest, a lord who took too little), not the fourth season.
- *Do:* (1) a levy asks for what the lord's store will need next season by his own news of it, not one unit until the store has failed
  (`_derive_operand`, the `amount` branch); (2) crowds grow by a keyed draw at a yearly rate a head, not one head each on a
  shared clock, and not in a town that is hungry or starving; draft the rate, mark it, show it; (3) `stakes_ob.requisition` so a licensed levy for a
  real need succeeds more often than not (it now fails about 75 %, run over 46 people at world build).
- *Files:* `decision/options.py::_derive_operand`; the regrowth block of `loop/matter.py::matter`; fixtures `regrow_seasons`, `stakes_ob`; tests `test_demand_delivery.py`,
  `test_in34_bodies_clock.py`.
- *Depends on:* nothing to build; its full effect needs HEAR. *Model:* Sonnet. *Size:* M.
- *Proof:* population by season never moves more than a few percent in peace; the amounts asked match the coming need. After HEAR merges, re-run `ns_supply.py`'s table with people acting: fewer than 14
  towns starving after season 4 at two of three seeds (now about 27).

**DAYS/1 · one tree** (#775, then #813)
- *Player sees:* a season with dates, journeys, letters and a calendar.
- *Do:* merge `main` into `claude/days-spine` first (nine conflicted files) and **push that merge at once**, since SEAT branches from it. Then run the
  season files one at a time, fix what the merge broke, and take `main` in once more after LAND/2. Its own questions stay at the options
  already marked approved for now; question 3 is asked below.
- *Files:* the nine conflicts, `loop/driver.py`, `loop/calendar.py`, `loop/post.py`, `loop/deliberate.py`, `sittings_before`, `courts_of`, `_eff_convene`.
- *Depends on:* nothing to start; merges after LAND/2. *Model:* Opus, one session. *Size:* L. Reuse the existing session if it is open.
- *Proof:* two seasons at seeds 0 to 2 finish; every season test file run once; no red that `main` lacks, unless its mover is named. Report minutes a season: it does about nine times the acts.

**SEAT/1 · you are told what became of what you chose**
- *Player sees:* each pick ran, waited or was refused, and why; your account of the season; the acts that answer something first, the rest folded by person or place;
  only people who can act are on the list to play (54 of 100 are crowds offered nothing).
- *Do:* the ninety-day branch already keeps a notebook of plans, refusals, letters and reasons to stop (`Kept`, `noted`, `last_word`, `stop_reasons`), so wire
  that; do not write a second one. Send the account and the person's sheet as data with keys, not sentences. Any change to the
  message gets an `ED-GO-` row, which the coordinator writes (`ED-GO-0011`).
- *Files:* `harness/play_surface.py`, `decision/sheet.py`, `test_play_surface.py`, `test_surface_trace.py`. No engine file.
- *Base:* DAYS/1's pushed merge. *Depends on:* that push; merges after DAYS/1. *Model:* Sonnet. *Size:* M.
- *Proof:* a scripted seat on the pipe makes three picks, one impossible, and reads the fate of all three; the King's first page is a few dozen entries; `World.content_hash()` is unchanged.

**WAR/1 · only a head of faction starts a war** (#907, finished to A-20 as written)
- *Player sees:* wars are acts of state. A head with no soldiers can call for war, and it begins when someone who can muster answers.
- *Do:* on #907's branch remove the one departure from A-20, the declaring word of a head who cannot muster counting by itself (today only the Confessor).
  This follows the standing ruling, so it can merge now; question 1 below may later reverse it.
- *Files:* #907's own. *Depends on:* LAND/2 (both touch `world_q.py`, no conflict found). *Model:* Sonnet. *Size:* S.
- *Proof:* the Confessor declares alone: no war stands. A mustering seat of the Church commits: it stands. Nobody below a head declares in four seasons at seeds 0 to 2.

**PINS/1 · stored values re-recorded, once**
- *When:* after LAND/1, LAND/2, HEAR, FEED/1, WAR/1 and DAYS/1. One session, nothing else merging. *Model:* Sonnet. *Size:* M.
- *Do:* re-record the stored hashes, `runs/results.json`, `oracle_pins.json` and the lane caps, naming what moved each. Write whole numbers of 2^53 and above as text in
  `tools/export_oracle_pins.py`. §3a says which reds are stored values and which are faults.
- *Proof:* the full suite once, on `main`. Any red left has a named owner. Nothing skipped, loosened or exempted.

**3a. The 27 reds on `main`, sorted (run: 14 of them; the rest from the sessions' lists)**

| tests | what they are | who clears them |
|---|---|---|
| `test_go07` (2), `sc02`, `scene_sequence`, `scene_store`, `task_draw` arm-off, `cr81`, `strife_credit`, `claim_fade`, `24d_i`, `test_oracle_pins` (6) | stored hashes, counts and pins, overtaken by merged work: 16 | PINS/1 |
| `test_mass_battle_partition` (5) | real: some match-ups are certain (a line beats a block 0 of 100; two to one, the smaller side wins 0 of 100) and the same men fight differently when split into two units | FIELD/1 |
| `cr17` (3), `in62`, `regard_unit` | real: how sharply people choose, and whether loyalty restrains them | CHOICE, after the prompts change what is offered |
| `staged_goals` (ARC-47) | real: a petition about the King has no room to be heard in | question 5 |

So `main` is not green after PINS/1; 11 are left, each with an owner. LAND/1's quarter run finished while I wrote: 13 failed, 1,338 passed, and all 13 are in this table.

### Wave 2: after PINS/1 (each needs only what it names)

| card | what changes for a player | files (owner of each) | depends on | proof | model, size |
|---|---|---|---|---|---|
| **TRADE** | Grain-rich and salt-rich duchies bargain; a refusal is a grievance | row for the stamp `market`, answered by `exchange`; `_eff_exchange`; `markets_known` | FEED/1 | grain and salt cross a duchy border in two of three seeds; fewer starving than after FEED/1 | Sonnet, M |
| **CASE** (v18 JUSTICE/2, OFFER/1) | A wrong done to you can go to court and be judged | `accusables_held` (a second reader beside it), `charge_offence`, `_eff_open_case`; `_opening_set`: no case on a matter already docketed | HEAR | a case opens and is determined in four seasons in two of three seeds; none refused because the office does not reach | Opus, M |
| **PEACE** (v18 WAR/5) | A losing or starving side sues for peace; wars end | new query beside `at_war`; row answered by `covenant` in its peace form; `_eff_covenant`, `_eff_commit`; a war also closes when its declarer loses the seat | WAR/1, DAYS/1 | over six seasons a war closes in two of three seeds, never without terms or release | Opus, L |
| **SEAT/2** | Your own duels, hearings and arguments open and ask you; an ending, an heir and the reveal reach you | `harness/play_surface.py` on the loop `harness/scenarios.py` already runs with a host | SEAT/1 | a scripted seat plays one hearing and one duel choice by choice, dies, and continues as an heir | Opus, L |
| **SMITHS** (v18 PEOPLE/1, #909) | Somebody works the forge; arms are made | the placement block of `boot/realm.py::build_realm`; ore and timber that reach a smithy; then #909 | PINS/1 | `craft` forms and succeeds in two of three seeds; if it still forms 0 times, close #909 | Sonnet, M |
| **LIES** (v17 NEWS/6) | People lie about who did a deed, so a court can condemn the wrong person | the `lie` row and its effect; `_told_value` in `loop/witness.py` | LAND/1, CASE | lies that name a wrong doer are told and believed (now 21 of 23 lies say "X does not exist") | Opus, M |
| **FIELD/1** (after the movement audit) | What the audit decides | #923's branch and the battle module; the audit is being written on that branch tonight, so leave it to that session | the audit; LAND/1 | its own ten tests; its three deliberate reds resolved, not loosened | as the audit says |

### Wave 3

| card | what changes for a player | depends on | model, size |
|---|---|---|---|
| **DEFY** (v18 PROMPTS/1's proof, JUSTICE/3) | Three seasons of defiance lose a man his office. The row exists (#913); show it in play, and list order kinds or delete the list | HEAR | Sonnet, S |
| **SENTENCE** (v18 COUNCIL/3, v17 COURTS/3 and /4) | A sentence fits its offence; a petition to the King is heard by the King | CASE | Opus, M |
| **MARCH** (v18 WAR/2 to /4) | Hostile armies meet on the road; soldiers hold a town; a commander can be hurt. The fall-back line fires before a unit breaks | DAYS/1, FIELD/1 | Opus, L |
| **DOUBT** (v18 KNOW/1 to /3) | A report carries its date and can be doubted; public news rides | DAYS/1 | Opus, L |
| **TRUTH** (small repairs, one session) | A failed appointment no longer fills the seat in people's minds; natural healing is no covert deed; hungry people whose own town still has a store may complain; the King heads his faction, not its newest member; one seat for Parliament; the architecture's "three ways" text | PINS/1 | Sonnet, M |
| **CHOICE, then REQ and READ** (v18 CHOICE/1, REQ/1, READ/2) | Regard grades obedience; the nine requirements are read again on the finished tree | all above | Opus, M |

The Godot client starts after SEAT/1 fixes the message, in the other repository (question 4).

## 4. Plan v18: adopt it, amended

Adopt v18 as the one plan, in one commit that retires v17 (five files, five `FORK:` rows). It aims at the right five sentences and its file-ownership table is sound. Amend it by putting §3 above in place of its §5 and §6, and:
- **strike** FOOD/1 (#905), INST/1 (#904), PROMPTS/1 (its row landed in #913), READ/A (done here, items 1, 2 and 4), FOOD/3 (the lord is short of a licence, not of news);
- **keep as written**, after PINS/1, the v18 cards not named in §3: ARCH/1, FOOD/5, INST/2, PEOPLE/2, PROMPTS/4 and /5, DAYS/2;
- **stop waiting** for DAYS/1 on every food, council and court card (§2);
- **add** LAND, SEAT, TRADE, LIES and TRUTH, which it lacks, and move the player's seat from the last wave to the first;
- **replace** its line that #873 stays out: #915 carries that repair without the exemption that kept it out.

| open v17 card | verdict |
|---|---|
| DAYS-DATA, CORE, ROADS, ANSWER, WORK; ARCH; M.D11 | carried: DAYS/1, SEAT/1 |
| COURTS/2 rest, COURTS/3, COURTS/4, CRT-2, ADJOURN, SIG-1 | carried: HEAR, CASE, SENTENCE |
| PROMPTS/3, /9; OCC-1; ORD-1; PAR-1 (#799) | carried: HEAR, MARCH, TRADE and CASE, DEFY, HEAR |
| WAR/6 (#907); GOODS/4 (#909); NEWS/6 | carried: WAR/1, SMITHS, LIES |
| PINS, READ | carried: PINS/1, READ |
| WAR/3 sieges, WAR/4 a march needs men | carried in MARCH only as v18 states them |
| OFFER/3's concealing half | carried in TRUTH: do not offer to hide nothing |
| ARMY/4 | dropped: its own "wrong if" fired |
| PROMPTS/4, PROMPTS/7a (#863), 7b | dropped: tried and had no effect; close #863 (v18's own PROMPTS/4, dearth, is a different card and stays) |
| COH-1, SEA-1, DEC-4 | dropped: COH-1 failed, SEA-1 was stopped, DEC-4 adds cards to a deck that already runs |
| SPR-1, CLM-3, KNW-1 | deferred to after READ, listed under v18's "not in this plan": wanted content, but content is not what limits play now |
| GOODS/3 a teacher's skill, CHOOSE/2 a refusal remembered, GRADES | dropped for now: tuning before the chains run is wasted; CHOICE looks again |
| HARDSHIP/2, RUN-1, RUN-3, INST-5 | dropped: readings of a tree that is about to change |
| ACCORD with nothing to stand on (BONDS/3 unmet) | carried in PEACE: the terms must be put in the other side's hand |

#770 and #768 are the owner's own session's; leave them. #893 closes when its plan is adopted.

## 5. For the owner

Everything else was answered by a ruling, a precedent or the code. Work goes ahead on the default shown.

1. *(Already answered for now, approved 25 December: no. A levy waits for the council's licence.)*
2. **If the Confessor, who has no soldiers, declares war, is the Church at war that day?** Yes: his word alone does it. No: he calls, and war begins when a
   lord with soldiers answers. *Default: no, your earlier ruling (A-20). A later provisional approval (v18 A3) assumed the other answer; A-20 was asked about ending a war.*
3. **Can a fight fought only until someone yields ever kill?** Today it never does on the ninety-day branch, and nobody died in two seasons in three runs. Before that rule nine people died in the first
   season across eight runs. *Default: it never kills; deaths come from war, hatred and duels to the death.*
4. **May sessions open the Godot repository and start the player's screen, and is the world between scenes walked through in rooms, or read as a panel?** Rooms make places matter and cost far more art. *Default: a panel, and nothing starts
   until you open that repository.*
5. **Who hears a complaint against the King?** Nobody can today: no court may judge its own holder and nothing stands above him, so one authored
   story (ARC-47, the heir's petition) cannot run and its test stays red. A council of the realm makes the King answerable to
   his lords; the Church makes him answerable to it; nobody makes rebellion the only remedy. *Default: nobody. This also means the King can never get a levy licensed.*

`knot` and `thread_read` stay held, as you ruled on 18 December; the requirement that counts them cannot be met until you release them. The movement audit may bring questions of its own.

## Added as tasks reported

- **WAR/1 (#907, head 11ab41f4):** done, waits for the people-and-offers merge. In play the Church never goes to war: the Confessor
  never chose to call one (seeds 0 to 2, four seasons), and when the call was made by hand no Church lord committed. To add to
  CHOICE: a lord who has heard a call from his head has a reason to answer it.
- **TRUTH gains one repair:** `at_war` also requires the committer to be a member of the party, narrower than A-20's words, so an
  heir to the throne from a duchy can declare for the Crown but not answer it again. Apply A-20 as written.
