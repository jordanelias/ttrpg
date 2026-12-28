# Valoria workplan v19, part 2: rules, the first readings and the first wave

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

Paths beginning `loop/`, `decision/`, `queries/`, `data/`, `boot/`, `harness/`, `state/`, `seam/` or `deck/` are under
`engine/season/`; so are bare `rosters.yaml`, `verb_table.yaml`, `offices.yaml`, `instruments.yaml`, `order_kinds.yaml`
and `goals.yaml`. A function is written `file::function`.

---

## 1. Rules for a build session

These carry forward workplan v17's rules for a build session, which worked, with four changes marked **new**.

**Start.**
1. Use Python 3.11 (`/usr/bin/python3.11` first on PATH) and run `python tools/session_provision.py`. Fingerprints read
   under another version do not count.
2. Read CLAUDE.md §0, §0.1, §0.4 and §10, this section, and your card. Nothing else is needed to start.
3. Branch `claude/v19-<card>` from the tip of `main`. If the card is second on its track, branch from your own first
   card and merge `main` in once that lands.
4. **New: take the first reading before you edit anything.** Run the card's run on the unchanged tree and write its
   result in the first commit's body. It must say "not yet". If it already says "yes", stop and tell the coordinator:
   the card is wrong or already done. The same commit names every function, roster key and table row you will edit.
   That is your write set.

**Build.**
5. Write the test first and see it fail. It observes the state of the game and sits in one lane (CLAUDE.md §0.1 pt 3).
6. Edit only your write set. If you need anything outside it, stop and say so; do not edit it.
7. Whatever you build ships switched on. No special case for a named person, place or outcome.
8. A missing value the card leaves to you is drafted, marked `[ASSUMPTION; Jordan to correct]` at the place code
   reads it, and listed in the pull request. A missing decision is a stop.
9. Mid-card, run only the test file covering your edit. Whether a thing happens at all needs one season.
10. Commit and push after each step, with `[skip ci]` in work-in-progress subjects. Only pushed work survives.
11. **New: edit the owner before adding.** If the card can be met by changing, cutting or reusing what exists, it is.
    A new file, table or setting is named in the pull request with the reason nothing existing would serve.
12. **New: riders.** Parts 6 and 7 list small rows about tidiness that sit in the functions of your write set. Take those
    that fall inside lines you are already changing, say which in the pull request, and leave the rest.

**Never.**
- Edit `CLAUDE.md`, `CURRENT.md`, `workplans/`, any handoff or ledger, `references/id_reservations.yaml`,
  `requirements.yaml` or `tests/_realm_goldens.py`. Put the line you would have written in the pull request.
- Re-record a stored result. **New:** if your change moves one, leave the old value, list the tests that now differ
  under "moved by this card", and go on. Stored results are re-recorded at a wave's point, on Jordan's word.
- Skip, delete or loosen a test to get green.
- Rebase, force-push, use `--no-verify`, or merge your own pull request.
- Arm a timer, poll, subscribe to a pull request or read CI (CLAUDE.md §11).
- Start a second review, or an audit nobody asked for.

**Finish.**
13. Merge `main` into your branch and take the card's run again.
14. Run one `methodology-close` over the card's diff, against the card. Its one test run is the lane
    `python tools/tests_for_diff.py` names for your diff. Its fixes are not themselves reviewed.
15. Open a pull request into `main` whose body opens with the evidence below, send the coordinator one message, and
    end your turn.

**Who builds and who reviews** (Jordan, 25 December). Build sessions run on the middle tier of CLAUDE.md §10.
Every reviewer, the critic inside a card's close and the readers at a wave's end alike, runs on the top judging tier
of that section, at extra effort or higher.

**The person who has not seen the code.** Where a card or the plan's own test asks for one, it is a fresh session
given only the page a player would see, and nothing of the code or this plan. Jordan playing it is welcome and not
required.

**Trials already made.** The sessions that took decisions B, C and D kept their trial patches and scripts, on
branches `claude/rulings-b-1798319027`, `claude/rulings-c-1798319027` and `claude/rulings-d-1798319027` under
`open_rulings/trials/`. A card that rests on one of those decisions reads its trial before starting. They are
material, never merged as they stand.

### The evidence at the top of the pull request

| line | holds |
|---|---|
| `base:` | the `main` commit merged in |
| `first reading:` | the card's run on the unchanged tree, its command and result ("not yet", with the figure) |
| `reading:` | the same run on the branch, and its control (the same world with the card's change removed) |
| `files:` | `git diff --name-only <base>...HEAD`, and for the five shared files the functions or rows touched |
| `tests:` | the command and its last line; every failing test with its result on `base` |
| `moved by this card:` | every stored result that now differs, or `none` |
| `rests on:` | the ruling or decision, by id |
| `assumed:` | every `[ASSUMPTION; Jordan to correct]` |
| `riders:` | rows from parts 6 and 7 taken along |
| `undone:` | what is not done or not checked |

The coordinator merges when the files are inside the write set, the first reading said "not yet", the reading moved
and its control did not, no test was weakened, one close ran, and the branch merges cleanly in its turn. A merge
commit, never a squash.

### What a card is

Each card below gives: **Notice** (what a player would notice); **Run** (the one run that shows it and its control,
with today's reading, which is the "not yet"); **Owns** (its write set); **Waits for**; **Wrong if** (what would show
the card wrong even though it was built as written); **Rests on**; **Rows** (the rows of the collected issues that
define it; every row it closes is in part 6 or part 7); **Moves** (whether stored results move); **Size** (S: half a day or
less; M: about a day; L: several days for one session).

Every run names its worlds. "Three worlds" is seeds 0, 1 and 2 with `PYTHONHASHSEED=0`. Counting how often a thing
happens in one arm shows nothing: every run is read beside its control.

---

## 2. Wave 0: be ready to measure

### LEDGER · the coordinator · S
- **Does.** Before any session starts: allocates, in `references/id_reservations.yaml`, a block of ledger ids for each
  wave and writes the block on each card's message, so no build session allocates; records each of the forty-two
  decisions, as the critic left it, as a ledger row marked decided on delegation and reversible by Jordan; closes
  pull requests 893 (replaced by this plan) and 909 (see MATERIALS); writes the row that supersedes ED-WR-0025 item 1
  (the levy's leave; part 3, section 3) and the row that says riot over wrongs other than hunger (ED-WR-0024) is
  replaced by refusal; retires v17 with its row in `references/restructure_ledger.md`; and edits the part of
  `skills/methodology-execute/SKILL.md` that names v17's paths so that it names this plan's.
- **Run.** `python tools/validate_ed_citations.py` passes on the tree with the new rows.
- **Wrong if.** Any card later cites a ruling by a row of a file that is not on `main`.
- **Rows.** None of its own.

### SPEED · the session already at work · M
- **Notice.** A season comes back sooner; nothing else changes.
- **Run.** World 0, four seasons, before and after: the fingerprint of every season is identical, and the time falls.
  Today on `main`: 117, 306 and 572 seconds for seasons 1 to 3; the branch reports 49, 88, 118 and 148 for seasons 1
  to 4.
- **Owns.** What branch `claude/season-speed-1798319027` touches, and `state/gate.py::_ground_reaches` (a quarter of a
  crowds-only season, by decision B's profile).
- **Wrong if.** Any world's fingerprint differs with and without it.
- **Rests on.** D11, step 2.
- **Rows.** `WLD-002`, `CHO-006`, `WLD-051`, `WLD-061`. **Moves:** no. That is its test.

### TESTS · landed (pull request 940) · M
- **Does.** Lands the thinning of the tests in hand on `claude/tests-thin-1798319027`, and names each of the tests
  failing on `main` with its cause (19 known failures now, where there were 28): stale, a real fault (then which card owns it), or measuring nothing.
- **Run.** The lanes before and after, with counts; each of the 28 has a line.
- **Wrong if.** A test that observed the game is gone and nothing else observes the same thing.
- **Rows.** `TOOL-020` and the test rows part 7 lists under TESTS. **Moves:** no.

### BENCH · landed (pull request 941; `main` at `bab31c2c`) · M
- **Does.** Lands the battle test bench from Jordan's battle session (`run_cases.py`: nine historical battles, each
  with a control arm, a drawing of every tick, and a count of men checked every tick). It is the instrument for every
  battle card of this plan: EVEN SIDES, UNIT SIZE, RESERVES, GROUND, FRONT, RANKS and ARMS each take their first
  reading and their reading on it, beside their own table.
- **Run.** The nine battles on `main` as it stands. Its first readings (`proposals/2026-12-26-mb-stress-and-history.md`,
  section 6): the history arm meets 13 of 64 scored predicates, and only 2, both at Hastings, tell history from its
  control; of 1,109 unit breaks 58 in 100 were of units that had lost under 1 in 100; Cannae's wings never envelop.
  On the held per-cell standing branch (its section 6.8): 15 of 57 held, none told history from its control, and 42
  in 100 of breaks were under 1 in 100 lost. Those are the "not yet" for the battle track.
- **Owns.** What its pull request touches.
- **Wrong if.** A battle's control arm reads the same as its history and the bench cannot say whether the game or the
  control is at fault.
- **Rows.** Its findings `MBS-1` to `MBS-8` go to the battle cards or are left out by name (part 6). **Moves:** no.

### MEASURE · one session · M
- **Notice.** Nothing in play. It is what lets every later card say "this happened because of that".
- **Does.** Two readings, added to `harness/arms.py`, which already compares two settings of one rule over the same
  seeds. (a) *One row removed*: the same world and seed run twice, once with a named row of data or one named function
  switched to its old form, reporting what differs. (b) *What an act changes*: load one saved world, take twenty acts
  people really did, play each to a success and to a failure in two copies with a second success as the control that
  must read 0, and report the share that move any next chance by a point or more, and what is offered next, for the
  actor, the target and one bystander. One training act is the planted yes.
- **Run.** (b) on world 0 as it stands. Today: of eight kinds of act tried by hand, one (training) moved anything.
  The control reads 0 and the planted yes reads above 0, or the tool is not finished.
- **Owns.** `harness/arms.py`; one test file.
- **Wrong if.** The control ever reads other than 0; or the reading takes more than ten minutes for twenty acts.
- **Rests on.** V2, "smallest honest measure"; `content/03_machinery.md`, "how to judge any of them".
- **Rows.** `TOOL-006`, `TOOL-009`, `CHO-007`. **Moves:** no.

### FIRST LONG RUN · one reader, changes nothing · M
- **Does.** Twelve seasons, three worlds, everyone acting, on `main` as it stands once SPEED has landed, through
  `harness/soak.py`. Reports the eight readings of decision B7 as far as the tool can take them today, the time of
  each season, how much each person remembers, and the three parts of the plan's first measure (part 1, section 2).
  Takes the nine requirements' own conditions by running them. Writes one page; changes no file but that page, which
  goes in the wave's pull request body and not in the tree.
- **Run.** Itself. It is expected to read badly; that is the "not yet" for the plan.
- **Wrong if.** It cannot finish twelve seasons of one world in an afternoon: then say so at once, and LONG PLAY in
  wave 4 is planned at eight seasons.
- **Rests on.** B7; D11.
- **Rows.** None of its own: it is the first reading for LONG PLAY's and THE NINE's rows. **Moves:** no.

---

## 3. Wave 1: the nine faults

**These change results Jordan has seen.** After this wave, at the same seeds: different towns fall, and none on day 1
in peacetime; people hold about twice as many aims after a season and do about a tenth fewer things; agreements other
than homage appear, and some bind; hungry towns petition and riot where they could not, and fed ones stop; fewer towns
are short of hands, so there is less hunger; the list of open wars changes; and battles between armies that differ in
grouping or in the order they are handed over come out differently, once the battle cards land. Every world's fingerprint moves. None is
re-recorded until point 1.

### AIMS · track: choosing · S
- **Notice.** A person who wanted something at the start still wants it a season later, unless something happened.
- **Run.** Three worlds, one season: aims held at the build and at the season's end, and the count of acts of giving
  something up. Today: 110 to 54, 108 to 47, 107 to 48, with 63, 71 and 65 givings-up. The trial of the repair read
  110 to 101, 108 to 98, 107 to 97 and 14, 13, 13. Control: the same worlds with the one condition restored.
- **Owns.** `decision/choose.py::pack_scenes` (the question "does this person lean to it at all?" is asked of every
  pick after the first, not only of those that use neither a meeting nor a letter).
- **Waits for.** Nothing.
- **Wrong if.** Fewer than nine aims in ten survive a quiet season; or people stop writing letters they have reason to
  write (acts in writing fall by more than a quarter); or a person with nothing worth doing still does five things.
- **Rests on.** The critic's change 8 ("this repair comes first"); C6 and D14 as corrected; V2 row 1. No ruling asks
  that the five letters be used up; the line is marked in the code as an assumption for Jordan.
- **Rows.** `CHO-002`, `CHO-018`. **Moves:** yes, every world.

### FORMS · track: choosing, after AIMS · M
- **Notice.** A ruler at war offers peace to the other side; surrender comes only from the side that is losing; a
  duel is to first blood unless the wrong is grave; a decree is a charter, a grant, an order or a commission and never
  blank. Asking twice in the same world gives the same answer, and the order of a list decides nothing.
- **Run.** Three worlds, one season: the kinds of agreement, challenge and decree made. Today all 493 agreements are
  homage, every challenge is "until one yields" and every decree is blank. Control: reverse the lists in the data and
  run again; the world's fingerprint must be identical (today the reversed list gives all surrenders and all duels to
  the death).
- **Owns.** `decision/choose.py::_sample_order` (one key made from the whole content of the choice);
  `decision/options.py::_form_fan`; one column of conditions in `instruments.yaml`; `rosters.yaml: challenge_terms`;
  and in `decision/choose.py` the settling of one way of doing a thing, joined with `settle_conclusions` and its three
  siblings into one function that **draws by how much each way appeals** and never simply keeps the best.
- **Waits for.** AIMS (same file).
- **Wrong if.** One form takes more than two in three of its act over eight seasons; duels to the death pass one in
  twenty; a world with a war has no peace offered; a less likely suspect is never named (the draw for suspects was
  lost in the joining); or the reversed list changes anything.
- **Rests on.** C9 as corrected (reasons for the ways of questioning and teaching too); D15 as corrected, which lands
  here or not at all; Jordan's requirement R-08, recorded as ED-IN-0577 ("characters may not make the optimal decision"); ED-IN-0336.
- **Rows.** `BND-009`, `DUEL-002`, `CHO-017`, `CHO-026`, `SEAT-024`. **Moves:** yes.

### OCCUPATION · track: towns · M
- **Notice.** Nobody's town is seized or burned in peacetime because a member of another house lives in it or is
  passing through.
- **Run.** Three worlds as built, before any act: the pairs of town and house read as occupied, and the seats licensed
  to seize or burn. Today in world 0: 16 pairs and 18 seats, with no war anywhere; in play one town is taken on day 1
  and one burned on day 3. After: none at the build, and in one season no seizure or burning of a town that no army
  marched into. Control: march an army in by hand; it does occupy.
- **Owns.** In `queries/world_q.py`: `occupying_faction`, `occupies`, `mustered`, `may_ruin`, `place_seizable_by`,
  `_occupation_closes`. Occupation is read from the arrival of armed men by a march (the arrival event exists), and
  the town's own people are counted on the town's side.
- **Waits for.** Nothing.
- **Wrong if.** A town an army has marched into and holds cannot be seized by it; or an army that has marched away
  still reads as occupying; or an ally's guest under an accord reads as an invader.
- **Rests on.** A1 as corrected ("only soldiers who marched in occupy it"); V1 row 1. The second half of that
  correction, that the army which wins a town is asked that day whether to keep it, is in TOWN WALLS.
- **Rows.** `WAR-006`, `WAR-112`, `WAR-113`, `WAR-032`. **Moves:** yes.

### AGREEMENTS · track: papers · M
- **Notice.** When two people are in one place, the one who drew up the terms hands them over, the other accepts,
  refuses or takes them away to think, and an accepted agreement is in force for both.
- **Run.** Three worlds, one season: agreements finished, handed to the other side, accepted, and in force. Today: 98
  finished, none handed over; of 25 and 40 taken up in two worlds, none in force. Control: the same worlds with the
  hand-over row removed.
- **Owns.** `loop/effects_information.py::_eff_covenant`, `::_eff_give`, `::_eff_commit`;
  `queries/world_q.py::_covenant_strength`, `::passage_granted`; one word in the table of how acts reach (drawing up
  alone is a written piece, not a meeting); one line of `rosters.yaml: occasion_answers` (a paper put in your hands
  asks for an answer). Homage is not offered to someone already sworn to the same house, and a renewed word counts.
- **Waits for.** Nothing. Until FORMS lands, what binds will be homage.
- **Wrong if.** Fewer than half of finished papers reach the other side; none is accepted; anybody is held to terms
  that were never in their hands; or drawing up alone still costs a meeting.
- **Rests on.** D5; V1 row 3; ED-FA-0058 (only peace travels by letter).
- **Rows.** `BND-006`, `WAR-019`, `BND-042`. **Moves:** yes.

### COURT NAMED · track: papers, after AGREEMENTS · S
- **Notice.** A case opened in play says which court will hear it, so it can end in something other than a duty to
  serve the judge.
- **Run.** World 0 with the King's case against Baralta opened by the game's own act and nothing set by hand: today
  the case names no court and can end only in service (Baralta already serves the King, so nothing follows). With a
  court named by hand the finding lands 6 times in 10. After: the same without the hand. Second reading: a Church
  court rules on the Confessor's case against Baralta unaided, which is what excommunication needs; today the court
  must be named and Baralta moved to Church land by hand. Control: the unchanged tree.
- **Owns.** `loop/effects_information.py::_eff_open_case`, `::_docket_item` (a matter stores the court it waits at);
  `queries/world_q.py::petition_venue` only as it is read for a case.
- **Waits for.** AGREEMENTS (same file).
- **Wrong if.** A case names a court that may not judge it; or a petition to the King is heard by a duke.
- **Rests on.** Jordan's narrative session of 26 December ("the missing piece that blocks most"); D2.
- **Rows.** `CRT-006`, `CRT-015`. **Moves:** yes, where cases are opened.

### HEADCOUNT · track: food · S
- **Notice.** A town that sends 225 men to an army loses 225 men's work, not half its people.
- **Run.** Six worlds as built: soldiers under arms, heads taken off the fields, and working towns short of hands.
  Today: 9,925 soldiers take 25 of 110 heads and leave 15 of 37 towns short in world 0. After: the share taken equals
  the share under arms. Control: the store sum over 120 seasons, counted both ways (today short in 73 seasons in 100
  at 40 grain; counted truly, 1.4).
- **Owns.** `queries/world_q.py::under_arms`, `::labour`, `::labour_ratios`. The rounded count stays for whoever needs
  whole heads. An army's men are counted together before any rounding.
- **Waits for.** Nothing.
- **Wrong if.** Any reader that needs whole heads now receives a fraction; or a town with no soldiers changes.
- **Rests on.** B5, first step ("the best find in the set", the critic); the critic on A7 ("one repair, not two").
- **Rows.** `FOOD-004`, `WAR-091`. **Moves:** yes, every world with soldiers.

### OWN HUNGER · track: food, after HEADCOUNT · S
- **Notice.** A town that is hungry this season can petition, and can rise; a town that has eaten does neither on the
  strength of a shortage years ago.
- **Run.** The V2 trial: towns and provinces emptied of grain, duchies left full, three worlds: today 43 crowds
  hungry, 0 may riot, 1 may petition; and in ordinary play 3 crowds that are fed count as short. After: every hungry
  crowd may petition, and no fed one counts as short. **Read deaths beside it**: heads at seasons 12 and 16 with
  crowds only, against the unchanged tree, because an older trial that let villagers know made them riot sooner and
  die sooner.
- **Owns.** `queries/world_q.py::short_here`, `::uprooted` (both ask whether the crowd itself went short this season,
  not whether a claim about some store is remembered).
- **Waits for.** HEADCOUNT (same file, and it changes who is hungry).
- **Wrong if.** Heads fall further than on the unchanged tree by more than a tenth at season 16. If so the card does
  not land alone: it lands with RISING's rule that a town asks before it rises, and says so.
- **Rests on.** The critic's change 5; B3 and B4 as corrected; ED-SE-0076; V2 row 2.
- **Rows.** `FOOD-005`, `BND-014`, `FOOD-052`. **Moves:** yes.

### WAR'S HEIRS · track: war record · M
- **Notice.** When whoever declared a war dies or loses the seat, the war passes to whoever takes the seat. A war with
  nobody left to wage it closes. The list of troubles and the question "are they at war?" agree.
- **Run.** World 0, season 2, both wars open: close by hand the seats of those waging them. Today "are they at war?"
  says no and the list of open troubles still holds a civil war, which blocks both endings. After: the heir is at
  war, or, where no heir takes the seat, the war is closed in both. Control: a war whose declarer keeps the seat is
  unchanged.
- **Owns.** In `queries/world_q.py`: `_war_closes`, `_war_commit`, `troubles` (the war strand only), `at_war`,
  `war_between`.
- **Waits for.** Nothing.
- **Wrong if.** A succession switches a war off while its record stays open; or two declarations stand for one pair;
  or the same person leaves the same war twice.
- **Rests on.** The critic's change 3 and its reading of A-20 (the war passes to the successor); Jordan's ruling
  ED-FA-0101; V1 row 7, V2 row 7. The heir's being asked at once whether to make peace, when the war was over a wrong
  done to the dead person, is in WAR AND PEACE.
- **Rows.** `WAR-009`, `WAR-114`. **Moves:** yes, where a war's people change.

### EVEN SIDES · track: battle · M
**Replaced by UNIT SIZE in part 11 (`ED-MB-0190`).**
- **Notice.** Two equal armies on the same plan are an even fight, whichever is handed to the battle first.
- **Run.** Two copies of the 5,200-man mixed army on the plain line plan, open ground, each battle fought with the
  armies handed over both ways round: on `main` the army handed over first lost 47 of 60 in one reading and 35 of 48
  in another. After: 35 to 65 in 100 of decided fights, the same answer both ways. Control: one-kind mirrors
  (spearmen, light horse, archers), fair today, stay fair; and BENCH's nine battles do not move for the worse.
- **Owns.** `modules/mass_battle/hierarchy/units.py::_relax_bodies` (men pressing on one another are pushed apart one
  pair at a time down a list in which the first army comes first: no answer may depend on which army is listed
  first; settling it in both orders and averaging works and doubles that step's time, so find a cheaper way with the
  same property); the shock a broken unit raises in `resolve_engagements` (the broken shake nobody);
  `systems/mass_battle/sim/mirror_probe.py` (run on a mixed army too: it reads clean today because it uses one body
  of heavy foot).
- **Waits for.** BENCH.
- **Wrong if.** The mixed mirror is fair and a one-kind mirror no longer is; or, over all decided battles of the
  card's table, the army named first still wins more than chance allows (decision A found 277 to 240 after its cure
  and says to look for a second, smaller cause).
- **Rests on.** Decision A, question 8, final (the last two rows of its table of causes); V1 row 4. A plain fault.
- **Rows.** `WAR-007`. **Moves:** yes, every stored battle of mixed arms.

### UNIT SIZE · track: battle, after EVEN SIDES · L
**Replaced by UNIT SIZE in part 11 (`ED-MB-0190`).**
- **Notice.** An army holds as long as it has steady, fresh men to put in front, and breaks when there are none left
  to put in and more of its line has given way than still stands. Cutting the same men into more units gives a
  commander more orders to give and never makes them hold longer. A unit still breaks of its own losses, between 15
  and 30 in 100, and nobody stands beyond 30. A unit of 70 men no longer runs untouched.
- **THE GATE. Nothing of this card lands on `main` until the same men in six units against three stay between 35 and
  65 in a hundred, for heavy foot, for spears and for levies, both ways round.** Decision A's own trial does not pass
  it (34 to 22, 16 to 36, 26 to 30 of 60 each; and with bodies of 1,200 to 1,800 the force cut in three still does
  worse than the same force whole). If the builder's does not either, the keeping of a line (the first part of card
  FRONT: units in a line keep the line instead of shoving forward one at a time) comes forward into this card, and the
  gate is tried again. The track is one session from here to RANKS so that this is possible.
- **Run.** Decision A's table, every battle both ways round, on its trial patch (`open_rulings/trials/a_war_battle/`
  on the decision's branch) and then on the card's own branch: the same men in six units against three; in two
  against three; ten units of 70 spears against two of 350 (on `main` 0 to 12 in two steps); equal heavy foot, pikes,
  spears, levies and light foot; the mixed armies; foot with horse against foot; three in line and one held back
  against four in line; Cannae at today's opening and at 240 metres. Beside it, BENCH's nine battles. Control: every
  row on `main`.
- **The bar** (decision A, question 8):

| case | what should happen |
|---|---|
| equal lines | near even; decided past the first clash; rarely undecided |
| the winner's losses | about 3 to 10 in 100 |
| the loser's losses, flight included | about 10 to 20; half or more when ridden down or trapped |
| two to one | the larger side usually, not always |
| foot with horse against foot | wins more often than not |
| the same men in more or fewer units | near even, 35 to 65 in a hundred |
| the same two armies handed over the other way round | the same answer |
| equal pikes | decided more often than not; nobody stands beyond 30 in 100 lost |

  Cannae and the reserve are judged at later cards (FRONT, RESERVES), not here.
- **Owns.** Under `modules/mass_battle/`: `hierarchy/units.py::broken_cell_share`, `::derive_rout`,
  `::propagate_cell_breaks`; `core/state.py::_stochastic_break` (the unit's own point between 15 and 30 in 100, which
  the held branch deleted, comes back from `main`, and the same draw is made for each column of men);
  `orchestration.py::stand_draw`, `stand_strain`, `support_strain` (strain is the share of the unit's men actually
  struck), `stand_sites` and `_contact_face` (each struck cell judges front, flank or rear from where its own men
  look, by `_cell_arcs`; half a cell ahead is the front); in `config.py`: `CELL_BREAK_ROUT_FRAC`, `ROUT_CASCADE_FRAC`
  and `UNIT_ROUT_FLOOR`, all three deleted; and `DEPLOY_GAP` in `armies.py` (none for a close line). It starts from branch
  `claude/mb-standing`, from `_cell_arcs` on `claude/mb-standing-wip`, and from decision A's trial patch.
- **Its parts, in the order of decision A's table of causes.** (1) A unit has one breaking point of its own, and each
  column has the same. (2) Columns give way; a unit is gone when all its columns are; an army breaks when more than
  half its men stand in columns that are gone, and it has no formed unit that has not fought or a lull has gone by
  since. (3) The floor of 80 men is deleted. (4) Units ordered to stand in line stand shoulder to shoulder. (5) Sides
  are judged by place. (6) Strain by the share of men struck. (7) The once-a-clash roll for spent men with nobody
  fresh behind them. (8) A first fitting of the killing figure, once for unarmoured and light foot and once for
  heavy; if one figure cannot serve both, what armour is worth in a press comes down from what it is worth in a duel.
- **Before anything is built.** Branch `claude/mb-standing` takes `main` in by a merge, for the count fix that came
  with BENCH; its army totals drift otherwise.
- **Waits for.** EVEN SIDES.
- **Wrong if.** In a hundred equal battles of any one kind of foot more than one in ten is undecided at the last lull,
  or either side wins fewer than 35 or more than 65 of those decided; a unit loses a third of its men and stands; one
  small company kept back holds a broken army past the next lull; or a deep unit always loses to a wide one of the
  same men.
- **Rests on.** Decision A, question 8, final, as the critic corrected it; Jordan's rulings ED-MB-0167 (each cell in
  contact rolls) and ED-MB-0031 (routs from 15 in 100 of losses, 30 the upper bound: **this stays, whatever any text
  says**); ED-MB-0018 (being fought on two sides is worse than half); decision A9, step 1. Decision A gives itself
  "medium to low" on the rule in full and calls it "a direction to build in and not a thing to ship".
- **Rows.** `WAR-008`, `WAR-015`, `WAR-044`, `WAR-103`, `WAR-104`, `WAR-109`, `MBS-1`. **Moves:** yes, every stored
  battle, when it lands.
- **If the gate cannot be passed.** If it still fails at point 2 with the keeping of a line brought forward, the
  track stops and Jordan is told. EVEN SIDES, ARMS and DUELS land regardless. RESERVES, GROUND, FRONT, RANKS and BATTLE
  TIDY wait, and SWITCHES leaves only the commanders' setting open. Finishing the cell-by-cell rolling Jordan ordered
  (ED-MB-0167) waits with it.
- **If it is late.** Point 1 does not wait for it. Its stored results are re-recorded at whichever point follows its
  landing. TOWN WALLS and what follows it run on the battle as it stands on `main`.

### SECOND READING · two readers, change nothing · M
- **Does.** On the merged tree: every first reading of this wave taken again by someone who did not build it; the
  long run again; and one page for Jordan, per fault, of before and after in three worlds, with the list of stored
  results that would move and which card moves each. One reader also follows by hand, in one world, each chain that
  wave 2 will build, and writes down where it stops today, so that wave 2's first readings are taken on a tree with
  the nine faults gone.
- **Also.** The 183 items of the carried list recorded as fixed or overtaken and not yet checked (part 7) are checked
  against the merged tree; each found still present is given to the card that owns it.
- **Wrong if.** A fault is reported repaired on its builder's word alone.
- **Then.** On Jordan's word, the coordinator re-records the stored results in one commit, saying plainly which moved
  and that the code they cover moved.
