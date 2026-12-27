# Valoria workplan v19, part 5: long play, the nine, tidying and records (wave 4)

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

Eight cards, and one proposed in part 8 (ANSWERS), which is built before LONG PLAY so that the long run reads
it. Tidiness, tools and records are gathered into four of them, and most of their rows will already have
gone by the time this wave opens: a build session takes along the small rows that sit in lines it is changing (part 2,
rule 12), and parts 6 and 7 name the card each row rides with. What these four cards hold is what is left.

**No card here adds a check on the repository's own process** (CLAUDE.md §0.1 pt 5). A row that asks for one is
answered by deleting the thing that can be wrong without cost, or is dropped in part 7 with that reason.

---

### MEMORY · one session · M
- **Notice.** In a long game people forget the details of old deeds that never touched them, and keep what they
  think of one another. A grudge is not erased when the deed behind it is forgotten: the opinion stays at the
  strength it had faded to, and stays open to forgiveness.
- **Run.** World 0 to season 10: the wait after Continue in seasons 1, 4 and 10, and what each person remembers.
  Today a named person remembers about 700 things after one season, and the limit of 3,200 is expected near season
  ten, where forgetting a deed erases the grudge (against ED-IN-0320). By hand: fill one person's memory past the
  limit; the opinion of the person who wronged them is the same the day before and the day after. Control: the same
  with the stored opinion removed.
- **Owns.** `queries/person_q.py::regard`, `::stance_toward`; `state/ledgers.py::evict_over_cap`; `data/fixtures.py`:
  `ledger_cap` (unchanged in size; the rule of what goes first changes).
- **Waits for.** Wave 3. It moves forward to any earlier point at which the long run reports a season over ten
  seconds after Continue, or cannot finish.
- **Wrong if.** A person's opinion of anybody changes on the day a deed is forgotten; a stored grudge can no longer
  fade or be forgiven; or a deed that a paper or a case rests on is let go.
- **Rests on.** D11 step 3 as corrected; ED-IN-0319, ED-IN-0320. Never: a flat cut in what people remember, fewer
  stretches, fewer named people choosing, or news left untold.
- **Rows.** `BND-019`, `CHO-040`. **Moves:** yes, from the season the limit is reached.

### LONG PLAY · the long-run reader, changes nothing · M
- **Does.** The long run again on the tree after wave 3: twelve seasons, three worlds, everyone acting; and the
  peaceful control of 48 seasons with crowds only. Reports decision B7's eight readings, each with its bound, and the
  six things strife should show at least once over the years (a plea granted; a plea refused and dropped; a refusal
  bought off; a rising put down; a rising that holds; a grant broken later). *Proposed with part 8:* each season,
  how many wars, plots and troubles began and how many ended, by kind and by how; how many called cards were open;
  and RETELLING's counts. A failing reading names a fault, never a
  number to tune. Each fault it finds is written as one line for the next plan.
- **Run.** Itself, beside FIRST LONG RUN and the runs at points 1 to 3.
- **Owns.** `harness/soak.py` gains the readings it lacks; `harness/spans.py`, which already reports eras, regimes, strife and
  arcs, gains the story column it leaves empty, by following what prompted each act. No new tool.
- **Wrong if.** All eight read healthy and the seasons read alike (stillness, against ruling A-80); or a player doing
  nothing for twelve years finds no trouble worth answering.
- **Rests on.** B7; R19, R20; ED-IN-0339 and ED-IN-0341 (stakes should rise, not run down).
- **Rows.** `WLD-006`, `WLD-029`, `WLD-035`, `WLD-044`, `TOOL-112`. **Moves:** no.

### THE NINE · one reader, changes nothing but one page for Jordan · M
- **Does.** Runs each of the nine requirements' own conditions on the merged tree and reports met, partly or not, with
  the command and its output. Lists every condition that does not measure its requirement's sentence, with the
  sentence, the condition, and a rewording, for Jordan's yes or no. Does not edit `requirements.yaml`; the coordinator
  does, on Jordan's word.
- **Run.** Itself. Today: 3 met, 5 partial, 1 not met, on readings typed in on 18 December; the register that reports
  them runs nothing.
- **Wrong if.** A requirement is reported met on a count above zero with no control, or on a reading older than the
  tree.
- **Rests on.** CLAUDE.md §0.2; `evidence/2026-12-27-v19-basis/E4.md` section 12, points 1, 5 and 10.
- **Rows.** `TOOL-001`, `TOOL-007`, `TOOL-003`, `TOOL-070`, `TOOL-099`, `TOOL-109`, `SEAT-012`, `CHO-039`.
  **Moves:** no.

### SEASON TIDY · one session · L
- **Does.** The tidiness rows of the season's code that no earlier card took along: a second owner of one fact, dead
  code, a comment that says the opposite of the code, a function with no caller. Each is settled by editing the owner
  or deleting; none adds apparatus. Rows are worked file by file in the order of part 7.
- **Run.** For each row, the behaviour is unchanged: the fingerprints of three worlds over two seasons are identical
  before and after. That is its control, and the reason it runs after the last point at which results move.
- **Owns.** Under `engine/season/`: the files of the rows part 7 lists against this card.
- **Wrong if.** Any fingerprint moves.
- **Rows.** Part 7, under SEASON TIDY. **Moves:** no. That is its test.

### BATTLE TIDY · one session · M
- **Does.** The same for `modules/mass_battle/`, `modules/combat/` and their tools under `systems/`: the workbench that
  does not start, two ways of normalising discipline, three sibling checks that pass by two rules, a constant typed
  where its name exists.
- **Run.** The battle and duel lanes, and the stored tables' own export checks, identical before and after.
- **Waits for.** RANKS; so it waits with the battle track if UNIT SIZE's gate stops it, and then takes only the rows
  that touch nothing the gate holds back.
- **Rows.** `WAR-060`, `WAR-061`, `TOOL-005`, and part 7 under BATTLE TIDY. **Moves:** no.

### TOOLS · one session · L
- **Does.** What outlives the thinning of the tests: instruments that cannot see their subject are repaired on a
  planted positive or deleted; a tool whose subject has died is deleted with its row in the ledger of retired files;
  the export for Godot carries whole numbers Godot can read and all the venues; a save records the rules it was made
  under and refuses to load under others.
- **Run.** Per row: the instrument reads its planted positive and its planted zero. For the export:
  `python tools/export_oracle_pins.py --check` and `python tools/export_season_registries.py --check`. For saving: a
  game saved, loaded and continued has the same fingerprint as one never interrupted.
- **Owns.** The files under `tools/`, `engine/season/harness/` and `tests/` named by the rows part 7 lists against this card.
- **Waits for.** TESTS.
- **Wrong if.** An instrument is kept that still cannot read a planted positive.
- **Rests on.** CLAUDE.md §3 (a tool whose subject has died is deleted); ED-1050 (a port never corrects its oracle in
  place); ED-GO-0010.
- **Rows.** `TOOL-004`, `TOOL-008`, `TOOL-010`, `TOOL-026`, and part 7 under TOOLS. **Moves:** no.

### RECORDS · the coordinator · M
- **Does.** Record-keeping rows: ledger rows that say the wrong thing, registers that point at retired files, hole
  rows closed by this plan's cards, the two stale comments not taken by QUARRELS. Each hole-register row that a card
  of this plan met is closed with the pull request that met it.
- **Run.** `python tools/validate_ed_citations.py` and `python tools/freshness_gate.py` before and after.
- **Rows.** Part 7, under RECORDS. **Moves:** no.

### LAST WORD · the coordinator, with Jordan · S
- **Does.** Four things. (1) **The plan's own test** (part 1, section 2) is played by a fresh session given only the
  page, and what they said is written down as they said it. (2) **Threadwork**: before the nine are counted, Jordan is
  told that an older instruction (ED-IN-0413) would delete the thread acts at that count and a later one (ED-IN-0515)
  keeps them as Jordan's, and is asked which; nothing is deleted without Jordan's word. (3) **What v19 did not build is carried
  by name** to the next plan, one line each, from the list below and from LONG PLAY. (4) Point 4.
- **Carried by name, not built in v19.**
  - That a person's office, standing and backers do not reach the roll of an argument (`CRT-078`): the next thing a
    player will notice once courts work, so it is first on this list.
  - Soldiers' pay and arrears, which TRADE's money makes possible.
  - A town raising its own ruler unasked; the new power that rises from land nobody has held for two seasons (GD-3).
  - Larger towns (crowds of twenty heads and not two), which touch levies and battles.
  - Threadwork: the four acts, how long a working takes, what a Leap risks (decision D13 proposes; nothing is ruled).
  - The Godot client and the port of the engine (ED-GO-0010: after the count).
  - Character creation; styles, schools and a choice of weapon in a duel; a player fighting their own duel or
    playing the exchange in a court; designing a weapon or a unit from parts; choosing the words of a lie.
  - Sieges, ships, engines and the unit kinds that need a mechanism each.
  - Elected posts being elected.
  - What Altonia does instead of conquering, beyond the three envoy cards.
  - Battle orders that take time to reach a unit; a battle a player can read back; fleeing a fight.
  - Sides for the crowds; people and land for the Guilds and Schoenland. *With part 9:* the side is built by
    SIDES; people and land for the Guilds and Schoenland stay here.
  - *With part 9, each with what it costs a player in that part's first table:* belongings and gifts; burial and
    mourning; conversion of a crowd, rites and martyrs; mediation; councils that can be called; leave for a sworn
    follower to go (Maret's release stays forced); news carried by house; oath-breaking and theft as offences.
  - Density and saturation as callers of a gathering (how many of a place's parts have a trouble standing; how
    many kinds stand in one place at once), and the Church's occasion to seize as a called card. *If the amendment
    of part 8 is adopted these three leave this list, and its section 6 (content gaps) joins it.*
  - Era and regime as scales that condition play (part 8, section 4: held for Jordan's wording).
  - Every row marked "not in v19" in part 6, each with its reason.
- **Rows.** Parts 6 and 7, "not in v19": each row there is left out of v19 with its reason and carried by this card.
