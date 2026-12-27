# Adjudication: excess detail, NERS and playability

Tree: `/home/user/ttrpg` at `25686532`. Inputs: eight collations (A economy, B personal combat, C mass battle,
D character, E verbs and politics, F information, G precedents, H playability). Nothing in the repository was edited.
"Checked" below means I opened the line or ran the probe myself; the list of what I checked is in §8.

Verdict words: **KEEP** (leave it), **PROXY** (replace a counted or simulated thing with a level or flag that already
exists), **CUT** (delete), **FOLD** (merge into a named sibling), **DEEPEN** (make it a choice the player exercises),
**PRESENT-ONLY** (the computation stays; only what the player is shown changes).

## 1. The test

**A detail earns its place if, with it replaced by the nearest value the game already holds, some person in the world
(played or not) would act differently, or the player would be told a different story, and the player could say why.**
If nobody acts differently and no story changes, it is bookkeeping and goes. If something does change but nobody could
say why, the detail stays in the computation and comes off the screen, or it is cut down to the part that can be named.

Applied as four questions, in order:

1. **Who decides on it?** Name a person (the player, or a non-player person through the chooser) whose choice reads
   this detail. "The engine multiplies by it" is not a decider.
2. **Does swapping it for the nearest existing value change an act or a told event within a few seasons?** Run the
   swap; do not argue it. (Slice D did exactly this for personality weights; slice B for weapon parts.)
3. **Can the cause be named in one line the player would recognise?** "Bad harvest", "no iron here", "he will not
   lie". If the honest line is "condition 730 times a hands ratio", it fails this question even when it passes 2.
4. **Does the number of decisions grow with the number of places, units or people?** If yes, the detail must live at
   the rung where one decision covers many (the territory, the troop type, the institution), or be designed once and
   applied many times.

How it handles the hard cases:

- **Detail no player chooses, but which makes the unwatched world produce drama.** It passes on question 2 through
  non-player people: hunger bands move crowds, kill and cause riots with nobody watching. It must still pass question
  3: the drama has to arrive as an event with a cause. Unwatched simulation that changes nothing anyone is told is
  not drama.
- **Detail that matters only when a player is present** (a duel's blow-by-blow, cells in a battle). Keep the
  computation where the result differs from a proxy; show the detail only in the scene where the player is; elsewhere
  show the result. This is PRESENT-ONLY, not a cut.
- **Customization.** Presumed welcome, but held to questions 2 and 3 harder, not softer: a design knob must move the
  result by more than chance does, must be shown at the moment of choosing, and must cost something so that no one
  design is always right. A knob that moves nothing is worse than no knob, because the player will spend thought on it.
- **Cheap to run, expensive to learn** (five verbs for "give an order", fourteen writ forms as separate rows). Fold
  to what the player intends; keep the variants as parameters.
- **Expensive to run, cheap to learn** (a ten-thousand-man cell battle the player reads as "we won, lost 1,200").
  Keep it where watched or played; unwatched, it must justify its cost by differing from a cheaper estimate in a way
  someone is told. Never run it hundreds of times just to print an odds figure.

**Three cases where the test gives an uncomfortable answer.**

- **Salt.** Salt passes question 2 (slice A ran it: one to three towns a season starve for salt alone). The test
  says keep it, yet it fails question 3: the hunger band says "starving" and names no kind. I keep it (the rulings say
  "food and salt") and make the naming a presentation fix, though the simplest reading of the proxy preference would
  fold it.
- **Personality weights.** Fifteen weights per person are the most "character" thing in the game, and the test says
  thirteen of them are bookkeeping: giving everyone the realm-average personality changes 6 to 12% of first choices,
  keeping only each person's top two changes 1 to 2%. The test cuts the tail of the thing that most looks like depth.
- **The battle cell engine.** Jordan ruled each cell rolls for itself. The test says that for a battle nobody watches,
  cells are detail whose only output is "who won and what was lost", and a proxy would do. The test and the ruling
  disagree for unwatched battles. I do not override the ruling; it is one of the two questions in §6.

The test also cuts against cutting: Battle Brothers replaced an abstract wealth number with visible fields and mines
because players could not see why a town was poor (slice G). A proxy that fails question 3 is no better than the
detail it replaced, so every PROXY below names the one-line cause the player sees.

## 2. Verdicts, worst excess first

File shorthand: R = `engine/season/rosters.yaml`, F = `engine/season/data/fixtures.py`, T = `references/troops.yaml`.
"ED-…" and "A-nn" are Jordan's rulings in the ledgers.

### 2.1 Raw materials and the smithy chain — CUT, with a territory level as PROXY
- **Today.** Mines ("seams") yield counted ore 50 and timber 10 every season (R `site_yield`), wear out, need a crew
  of two, and have depth floors. Ore and timber pay for buildings (always 10 each, R `works_cost`) and feed two
  recipes (R `recipes`): ore + timber makes `arms` at a smithy, ore makes `coin` at a mint. The making verb is
  switched off (F:1473). I ran it: all five smithies can make 0; `arms` is read by no fight (the roster's own note
  says so); nobody holds any coin; ore piles up (750 at start, nothing spends it but five authored buildings).
- **Verdict.** CUT the counted chain. PROXY: each territory has a **wood** level and an **iron** level (none, some,
  lots), authored where the mine counts are authored now (R `site_endowment`). A building that needs iron can be
  built if the territory has iron or is not cut off from one that does (the same "not cut off" reach food already
  uses, ED-SE-0098). No stock, no growth, no depletion.
- **Reaches.** R: `matter_kinds` (timber, ore, arms), `site_kinds` (seam, mint), `site_yield.seam`,
  `wear_per_season` (seam, mint), `site_crew.hands.seam`, `store_spoil` and `price_base` rows for the three
  kinds, `works_cost` cells, `recipes` (both), `band_floors` seam floors, `site_endowment` seam counts.
  F: `withheld_verbs` "craft", the `default_return_kind` timber arm. `verb_table.yaml`: `craft`.
  `loop/effects_economy.py::_eff_craft`, `queries/world_q.py::makeable`, `loop/effects_founding.py` (cost reader),
  `valley.yaml` seed stores.
- **Player gains.** A map fact they can read and fight over ("Varfell has iron; we do not"), in place of numbers
  nobody saw. **Lost.** I tried to hold "starve a rival of ore": it fails, because cutting a territory off already
  does that through reach. And "a mine can be sabotaged": kept as a temporary "cut off" rather than a condition
  number.
- **Precedent.** Hearts of Iron IV (a resource gates a rate, no stockpile); slice G found no grand-scale game that
  hands materials to a smithy. **Confidence** high. **Overturns it:** Jordan wanting a specific good traded by hand.
  **Ruling:** ED-SE-0099 directly; his smithy example.
- The **smithy** stays as a place: see 3.1 (it becomes what lets a territory offer better arms).

### 2.2 How food is grown — PROXY to land, season, weather
- **Today.** Finer than ruled: every field and harbour has a condition that wears 10 a season (so soil runs out in
  about 25 years unless tended), a crew table scales yield by hands present, weather has four grades plus a yearly
  spell. **Coarser than ruled:** the yearly cycle exists and is switched flat, four equal harvests a year (R
  `season_terms`, every value 1.0; checked).
- **Verdict.** (a) Switch the year on: this is the one thing ED-SE-0100 asks for that is missing, and nothing may
  ship switched off (CLAUDE.md §0.2). (b) CUT wear on fields and harbours (R `wear_per_season` field, harbour to 0)
  and with it tending soil as an act; a field is still a place that war can burn (`raze`, `sabotage`, `riot` keep
  writing it). (c) CUT the crew table (R `site_crew`, F `labour_mode`): its own note records that it moved stocks
  14 to 15% and no town's hunger band. (d) Weather keeps its single draw but shows three states; set the two lowest
  grades to one "bad" factor (R `season_band_factors`). KEEP the yearly spell: it is the "climate" in the ruling.
  KEEP the count of fields per territory as the arable level. KEEP 5% grain spoilage: one number, a nameable cause
  ("stores rot"), and the only thing that stops infinite hoards.
- **Player gains.** A harvest they can predict in words: much land, autumn, good year. **Lost.** "Levies starve the
  farms" (crew). I tried to hold it; army rations already tie war to food (`standing_ration` on, checked), so it is
  a second route to the same story. **Confidence** high on (a) to (c), medium on (d) (the factor values are
  Jordan's tuning). **Overturns it:** a run where the crew table moves a hunger band. **Ruling:** ED-SE-0100.

### 2.3 The ruler's action list — PRESENT-ONLY plus two FOLDs
- **Today.** The King is offered 1,234 to 4,949 rows per decision (collator's run; I re-counted its saved output).
  Nearly half are `covenant`, fanned over form × subject × person × seat, with identical printed scores. 36% of all
  rows are the same act offered again "through" his second title. A commoner gets 16 to 108.
- **Verdict.** PRESENT-ONLY: the player picks a person or place first, then one of at most about a dozen things to do
  to it, then terms. FOLD the seat fan: the engine picks the seat that can do the act and asks only when the two
  seats would differ. FOLD the 75 verbs into about 20 intentions with parameters ("Say…" true or false, to one or in
  public; "Investigate"; "Give an order"; "Detain" by warrant or by force; "Work on a site"; one army screen). Every
  verb row stays underneath; nothing is deleted from `verb_table.yaml`.
- **Reaches.** `decision/sheet.py` (the flat list), `decision/options.py` seat fan, `harness/play_surface.py`.
- **Player gains.** A list they can read. **Lost.** Nothing the game can do. **Precedent.** Crusader Kings opens
  interactions from a character. **Confidence** high. **Overturns it:** a seat pair that does resolve differently
  and is not shown. **Ruling:** A-104 (management orders are menu orders, cost no scene).

### 2.4 The information feed — PROXY reach, PRESENT-ONLY the rest
- **Today.** One copyist receives 544 new claim lines in a season; ledgers hold about 1,170 claims a person by season
  three; the bulk is realm-wide news that some seat or oath ended (9,489 told against 304 seen in one season), and
  one's own deeds echoed back.
- **Verdict.** PROXY seat news to local reach: the switch exists and was measured (F:1324 `seat_news`, "local").
  Proclaimed decrees still travel (A-21). Do not print a "seen" line for one's own act. Group the feed by what it
  asks of the player. CUT the two teller-weight terms that read nothing (rank reads 0, `rival_gain` ships 0;
  checked). KEEP seen-versus-heard, who told you, decay.
- **Lost.** A commoner knowing who became bishop three duchies away; he can still be told. **Precedent.** Paradox
  feeds are filtered by relevance. **Confidence** high on reach, medium on the weight terms (no run with them off).
  **Ruling:** A-32 named the local arm as a measured alternative; A-33 (death travels by presence and telling).

### 2.5 Raising an army — FOLD the bookkeeping, CUT its dice
- **Today.** Recruit from one crowd at a time (18 to 43 rows a faction), into a pool, then form a unit, then assign
  men to it; each step takes a dice roll that can half-apply (`loop/effects_army.py`, checked). At world start the
  rolls leave 1,225 to 3,750 men per faction unassigned and unable to fight.
- **Verdict.** FOLD to one order: "raise a unit of this type, this size, from this territory". CUT the roll on
  recruit, form, assign, disband (keep it for orders given in battle, which A-59 is about). KEEP the population and
  training-building limits; keep one "raised from" tag per unit so the dead come off that territory's people.
- **Reaches.** `verb_table.yaml` recruit, form_unit, assign_troops, discharge_troops, disband_unit;
  `effects_army.py`; `modules/mass_battle/armyrecord.py` (`drawn` ledger, trained pool); T `drill.raw_discipline_step`.
- **Lost.** "The levy shirked" as an event. It can return as a consequence of low regard, not a dice tax on a menu.
  **Precedent.** Hearts of Iron templates: design once, raise many. **Confidence** high. **Ruling:** ED-IN-0306
  (limits) protected and kept; A-104 calls "raise army" a menu order; the muster roll is a session assumption.

### 2.6 Personality numbers — PROXY to two or three named pursuits; arm the two readable traits
- **Today.** About 38 numbers a person; 15 pursuit weights projected through a 105-cell table onto 7 hidden axes.
  I re-ran the probe on a third seed: removing the whole term changes 12% of first choices; giving everyone the
  average personality changes 10%; keeping each person's top two changes 3%. Regard for others changes 51%, the
  occasion 42%, blind chance 33%.
- **Verdict.** PROXY each person's 15 weights to their two or three strongest, shown as words. KEEP the roster of 15
  (ED-IN-0261). CUT what nothing reads: 34 lifepaths (`data/cast.py:650`; cast rows already author skills), goal
  `axis` and R `thrust_axes` (no reader), the lean half of `duty`. FOLD `fit` into regard. DEEPEN: switch on the
  scruple (F:1119 `refusal_axis=None`; "he will not lie" is the one trait a player could predict) and the drawn
  crisis of faith (F:1802; A-24 rules it drawn). Both are already ruled and sit switched off.
- **Lost.** Fine shading between people, which the probe says nobody could detect. **Open tuning, Jordan's:** after
  the trim, how strongly a pursuit pulls. Today it pulls at most 0.6 against 9 to 27 for the other terms, so
  character barely decides conduct; that is a limit on "the world makes drama alone", not an excess.
- **Precedent.** Crusader Kings III: about three named traits drive behaviour. **Confidence** high on the proxy,
  medium on `fit`. **Overturns it:** a multi-season run where the small weights diverge people.

### 2.7 Weapons and personal fights — PRESENT-ONLY, DEEPEN the choice, small CUTs
- **Today.** 51 weapons built from about 2,900 part numbers and 236 constants. The season fought 21 fights in three
  runs, 20 of them dagger against dagger. Nobody chooses a weapon: a person carries the best-ranked item stocked
  where they live (`world_q.py:7679`, checked; I ran it: 56 spear, 39 dagger, 5 other). Swapping a weapon moves the
  result 26 to 38 points, armour 4 to 17, a single part 0 to 7.
- **Verdict.** KEEP the part-level record (Jordan asked for a weapon designer built from primitives, 2026-12-14).
  PRESENT-ONLY: show four or five derived figures (reach, weight, thrust-versus-cut, what it does to armour, hand
  protection), not parts. DEEPEN: a person chooses weapon and armour (3.1). CUT: part `material` (inert, run 0.0;
  ED-SE-0099 says do not grow ore grades), the unfilled `disposition` input, three scene observations nothing
  renders. Counted arms stock (263 daggers) becomes presence only: the code already reads only "more than zero".
  FOLD the two ways a wound is sized into one.
- **Reaches.** `modules/combat/weapons.py` (material tokens), `seam/wrappers/combat.py::combat_input`,
  `loop/effects_combat.py:470-490`, R `arms_kinds` stock counts, `boot/realm.py::seed_arms`.
- **Not cut:** the low-effect physics constants (facing, choke, grab). They cost the player nothing, and the battle
  damage table is generated from these duels, so touching them forces a regeneration. Leave them unseen.
- **Confidence** high. **Overturns it:** blunt or pole matchups where single parts move more than 5 points.

### 2.8 Battles — one FOLD, small CUTs, one ruled repair, one question
- KEEP troop types, formations, doctrines, window orders, obedience odds (A-59, ED-907).
- FOLD the three "…with swords/spears" troop types into one "carries a second weapon" choice on a unit (run by the
  collator: identical to their base unless ordered). FOLD posture and target into role and standing orders: three
  ways to say how a unit behaves.
- CUT T `upkeep` (read by nothing; checked), role names with no behaviour behind them, T `fatigue.carry: 'off'`
  becomes on (A-69: armies carry fatigue; nothing ships off).
- PROXY the aftermath's per-man, per-season return draws to "a fixed share of injured and fled return next season";
  keep the four kinds of loss as the report (A-69, A-78).
- PROXY the training building's condition number to standing or not (ED-IN-0306 protects the kinds, not the number).
- PROXY the odds display: it runs 400 whole battles (F `estimate_samples`); at the ruled army size that is about
  half an hour by the collator's arithmetic. Show the commander's own 40-sample belief instead.
- **Ruled, not built, and not excess:** one dice roll still breaks a whole body of men. I ran it: 1,500 heavy
  infantry lose 18 of 20 to levies with the roll on and win 20 of 20 with it off, losing under 1% of their men
  either way. ED-MB-0167 ("One roll DOES NOT DECIDE") already covers it. This matters more to how battles feel than
  anything cut here.
- The per-cell engine for battles nobody watches: §6, question 2.

### 2.9 Court tables — FOLD and CUT duplicates
CUT the rites `trial` and `debate` (no arrangement names them; checked). FOLD `accusatorial` into `default`
(identical in every cell; checked) and `inquisitorial` into `inquisition`. CUT R `knowledge_kinds` (no reader;
checked) and the three evidence columns that hold one value. Sitting observations: keep the three a player would
use (rattled, conceded, leans). Forgery: stop offering to re-forge one's own forgeries (322 of one commoner's 570
offered rows). KEEP moves, grounds, the 15 arrangements, the 11 offences, court context. Reaches
`engine/season/arrangements.yaml`, R, `decision/options.py` (forge formation). Confidence high; no ruling fixes a
rite count; A-120 protects the named arrangements.

### 2.10 Salt — KEEP, PRESENT-ONLY
Keep it (the rulings say "food and salt"; trade needs at least two goods to mean anything) and make the hunger line
name what is short. Folding it into one Food is cheap if Jordan prefers; I do not recommend it.

### 2.11 Trade and money — DEEPEN (required by ED-SE-0101; today absent)
- **Today.** Food and salt already flow between towns by themselves, free, cut off by war
  (`modules/settlements/larder.py`). Hand trade is one unit for one unit and, in three seasons and 3,476 acts,
  never once succeeded. Money is a named kind with no source and no holder (I ran it: none anywhere).
- **Verdict.** Trade is not something the player does by hand. The automatic flow that exists becomes the trade: it
  is priced by the query that exists (`price_of`, need over stock), and money moves the other way. A person steps
  in only to forbid it, tax it or strike an agreement (the covenant forms `farm` and `tribute` exist). Hand moves
  get a real amount (R `amount_shares` ships one member, "take everything": add a quarter and a half, as its own
  note proposes). CUT the 13-row price table (every value 1000).
- **Must show**, per settlement: food (surplus, enough, short, and of what), money (gaining, losing, in debt), and
  the one cause of each. Slice G's warning applies: a wealth number without its cause is worse than detail.
- **Missing and not mine to invent:** where money comes from. §6, question 1.

### 2.12 Officials, institutions and the filter (ED-FA-0101 to 0106)
**What exists** (checked by run and read): 35 seats, 33 people holding one; only 6 of 18 territories and 1 of 41
settlements have a seat; only four seats have anyone sworn to them; a petition already climbs to the nearest court
that can hear it and no further (`world_q.py:834`); a council is already "a seat plus the people sworn to it"
(`world_q.py::establishment_of`); a crowd is already one person standing for many, can petition, obey or refuse,
and cannot hold a seat (`state/gate.py::may_sit`); the sworn hear their seat's business; orders to those under you
are free; an unheard matter lapses after four seasons (F `docket_lapse`).

**Design, from those objects only.**
1. **Territory and above: an institution, not a staff list.** Each territory gets one council seat: one named
   holder, with that territory's crowd sworn to it at world build, on the pattern the guard crowds already use
   (`boot/realm.py` guard rows). That is 12 seats, filled first from the 13 named people who hold nothing today, so
   it adds almost no one. Duchy and realm courts are the same shape: the household already living with the King
   (Steward, Marshal, Treasurer, Spymaster, Clerk; slice E's run) is sworn to the crown, which today it is not. Numbers widen
   downward (1 realm, 3 duchies, 18 territories) without a person per desk.
2. **Settlement and community: the crowd is the representative.** 54 crowds already live in the 41 settlements. A
   community is spoken for by its settlement's crowd. A named representative exists only where the cast already
   puts a named person there. This departs from the session's reading of ED-FA-0104 ("one person each"), which was
   marked an assumption; 105 generated people would break ED-FA-0105.
3. **Hearths: nothing to do.** I ran it: 263 hearths, 21 occupied, all by cast members; no code creates a person for
   a hearth; empty ones are housing capacity (ED-SE-0055). Do not list empty hearths to the player.
4. **The filter is the people.** A village's petition stops at its territory council, whose holder decides by their
   own regard and pursuits, and may sit on it or favour a friend. Only appeals, and what a council has no power to
   decide (appointments, war, judgment), climb. Of 753 items that reached the King in one season, 557 were events,
   refusals and bare facts that ask nothing: those become a digest (presentation). About 25 were real decisions.
5. **What the holder still sees and can overrule.** One line per sworn official each season, built from events that
   already occur: heard, refused, passed up, left waiting. The holder may hear any waiting matter themselves, order
   the official by writ (obey or evade already exist), or dismiss them.
6. **What a filtered-out matter does.** It waits on the lower docket and lapses after four seasons. It must then
   cost something: the petitioner's regard for the official and the crown falls, which is what feeds unrest (A-64:
   "the petition content intensifies"). I did not verify that a lapse lowers regard today; if it does not, that
   one write is the repair.
7. **Headcount rule.** An official nobody is playing needs a seat, a superior, regard toward a handful of people,
   two pursuits and a scruple. Attributes, kit, skills and a private ledger matter only when the player meets or
   becomes them. A season of 100 people already takes minutes to compute and each person carries over a thousand
   claims; every added person pays that, so 2.4's reach cut comes first.
- **Also ruled and unbuilt:** seat holders get extra answering slots (R3, ED-IN-0518).
- **The 66 named ranks** (nine ladders; 3 are held, nothing promotes): FOLD into this. A rank exists where a seat
  does. **Confidence** medium: built from existing parts, not run. **Overturns it:** councils that never decide
  (18 petitions filed in the collator's season, 1 carried, 0 decided: the chain is thin today).

## 3. Where depth should grow (only what the code nearly supports)

1. **Choose your arms.** Seven arms kinds and their fight effects exist; the choice does not. A person picks weapon
   and armour from what their place offers; a place offers more where a smithy stands and the territory has iron
   (this is the smithy's job after 2.1). Constraint from slice G: there must be a cost or a context where each wins.
   Today spear beats longsword 0.915 on open ground, so it is a ladder, not a choice, until indoor or armoured
   contexts count.
2. **Design a unit.** Eleven arms, four armour tiers and the measured duel table exist; a troop type fixes them.
   Let a unit pick arm, second arm and armour within what the table covers. Design once, raise many.
3. **March posture and amounts.** Besiege is written and withheld (R `march_postures` ships only "storm");
   `surrender` is offered hundreds of times and cannot succeed without it. Jordan ratified surrender (ED-FA-0080).
4. **Say what you say.** The player cannot see what a `tell` will assert or choose what a lie claims.
5. **The scruple and the crisis** (2.6), and **the court exchange** (move, ground, exhibit), which is the best-built
   scene in the game and is automated on the play surface.
6. **The duel's three per-round choices** (press, withdraw, switch weapon) exist in the module and reach no player.

## 4. Playability

**Load across a season.** Five decision points; five meetings and five written pieces (the second count is not
shown). A commoner chooses among 16 to 108 rows, mostly `train` repeated; a king among thousands. The scarce
resource, five meetings, is the best number in the game: ruled, small, visible. Leave it.

| fix | kind |
|---|---|
| Target-first list; digest of non-decisions; show both budgets; names not raw ids; three-state weather; hunger names the shortage; pursuits and regard as words with reasons; odds with their two main factors; no empty hearths on the map | presentation |
| Seat chosen by the engine; verbs grouped to intentions; seat news local; no re-forging; one raise-unit order with no roll; representative crowds and territory councils | design |
| One seat of the hundred wins before season one (`p_npc_052`, goal already met at world build); interviews refused 596 of 657 because the target is absent | defects, not granularity |

**Legibility rule from §1, question 3:** every PROXY above ships with its one-line cause, or it is not done.

## 5. NERS (skills/ners §10 form; no scores)

| axis / test | the game today | after these verdicts | what would overturn it |
|---|---|---|---|
| N | FINDINGS: free cuts (materials chain, `arms`, lifepaths, thrust axes, crew, two rites, `upkeep`, `knowledge_kinds`) | PASS on what remains, on the trail in §2 | a reader of any cut object I missed |
| E-overhead | FINDINGS | FINDINGS, fewer: physics constants kept unseen | a cut whose loss shows in a run |
| E-legibility | FINDINGS: thousands of rows, raw ids, unnamed causes | NOT SCORABLE until a surface exists | a played season |
| R-complete | FINDINGS: money and trade absent; scruple, crisis, besiege, year switched off | FINDINGS: money still open (§6) | — |
| R-variety | FINDINGS: no weapon, unit or character choice; spear dominates | unmeasured | a context where swords win |
| R-world | PASS, narrowly: hunger, migration, offices, strife turn over unwatched; but character moves 10% of choices (unmeasured beyond one season) | unmeasured | a multi-season run |
| R-choice | NOT SCORABLE at the King's seat (list unreadable) | NOT SCORABLE until played | — |
| S-up / S-down | FAIL: petitions do not climb (0 decided); settlements have no voice; one writ hop | unmeasured: design only | a run with councils deciding |
| S coverage, pause, method | FINDINGS: three representations of a weapon; four ways to weigh a claim's source; two wound sizings; one battle roll for a body | FINDINGS: claim-weight methods remain | — |
| own falsifier | HITS, one family: detail built ahead of any reader | — | — |
| self-audit | Re-read §2 against §1: salt and the battle cells are where my test and a ruling pull apart; both are flagged, not decided. My additions: no new store, gauge or table; two territory levels replace six rosters' rows; 12 seats use an existing pattern. | an independent reviewer would re-run 2.2(c) and 2.4 over several seasons | |

GRADE: **paper** for everything after the verdicts (nothing built). For today's game: **runs**, on the probes in §8.

## 6. Jordan's calls

1. **Where does a settlement's money come from?** ED-SE-0101 says settlements have finances; nothing makes money
   today. If income follows **people** (a fed crowd pays each season, a starving one does not), rich means populous
   and famine is a fiscal crisis. If it follows **trade** (money only moves when goods do), rich means well-placed,
   and a self-sufficient province is poor. Recommendation: people first, with trade moving it; and a town that
   cannot pay still eats (ED-SE-0097) and goes into debt, so deficit is a state the player can see.
2. **Do battles nobody watches use the full cell engine?** ED-MB-0167 says each cell rolls. At 10,000 a side a
   battle takes about five seconds; fifty a season is minutes. Coarser cells are not a safe shortcut (the collator's
   mirrored armies swung from 23-33 to 7-53). Recommendation: yes, keep the full engine for every battle for now,
   because battles are rare (one in two seasons); revisit only if seasons carry dozens.

Everything else was answerable by a ruling, a precedent in the tree or what the code plainly wants.

## 7. Do NOT change

- **Per-settlement stores.** Required by ED-SE-0101 and A-116 ("a town can hide grain").
- **Hunger bands and crowd growth or loss.** The world's main unwatched drama (ED-SE-0097).
- **Hearths and their 263 dwelling Sites.** Ruled (ED-FA-0106, ED-SE-0055); they cost nothing unseen.
- **The part-level weapon record.** It is the substrate of the designer Jordan asked for.
- **`modules/mass_battle/equipment/`.** Looks like a duplicate catalogue; Jordan directed it be separate
  (2026-06-30, in its docstring). Slice C's cut is overruled.
- **Battle damage priced from real duels (A-100).** Already the proxy pattern this whole exercise wants.
- **Five meetings, 90 days, travel time.** Ruled (R8, R23) and legible.
- **Appointment, election, succession, deposition, heir-must-claim.** Each changes who holds power.
- **The 15 arrangements, 11 offences, court moves and grounds** (A-117 to A-134).
- **Seen versus heard, covers, calm or press.** Few values, clear costs.
- **Scar counts shifting pursuit weights.** Zero effect in one season, but Jordan's own rule (ED-IN-0261) and a
  slow mechanism; one season cannot judge it.
- **Initiative in a fight.** Marked load-bearing by Jordan (2026-06-05).
- **Eras, tensions, event decks.** Computed or tiny; they supply events no character causes.

## 8. What I checked myself

Read at the line: R `matter_kinds`, `wear_per_season`, `site_crew`, `store_spoil`, `price_base`, `works_cost`,
`recipes`, `season_terms`, `season_band_factors`, `site_yield`, `march_postures`, `amount_shares`; F:1473, 623, 1038,
1044, 1119, 1178, 1324, 1484, 1802, `estimate_samples`; `world_q.py` `kit_of`, `_ranked_arms`, `commands`,
`establishment_of`, `petition_venue`; `gate.py::may_sit`; `effects_army.py` muster effects; `choose.py::score_terms`;
`orchestration.py::stand_draw`; T `fatigue`, `stand`, `upkeep`; `equipment/__init__.py`; `arrangements.yaml` (rite
diff by script); greps for readers of `knowledge_kinds`, lifepaths, thrust axes. Ledger rows ED-SE-0097 to 0101,
ED-FA-0101 to 0106, ED-MB-0167, ED-IN-0306, 0349, 0360, 0518.
Ran: smithies and kits at world build; stores by kind; seats, sworn edges and holdings by rung; hearth occupancy;
the personality probe on a fresh seed (2); the stand-roll comparison, 20 seeds
(`/tmp/claude-0/s/236039572914/scratchpad/adj/`). Re-counted from collators' saved output, not re-run: the King's
and commoner's offer lists, forge rows, weapon sensitivity rows.
**Not checked:** the swords-never-cut finding (slice B 2); trade never succeeding (slice A's run); interview
refusals; whether a lapsed petition lowers regard; slice G and H sources; anything in the Godot client.
Corrections to collators: slice C's cut of `equipment/` ignores a directive; slice D's "duty 0%" is 0.4% on my
seed; slice A cites `seed_arms` at a wrong line (the function is at `boot/realm.py:1665`).
