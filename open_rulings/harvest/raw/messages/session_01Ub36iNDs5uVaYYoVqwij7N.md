### 2026-12-25T05:24:52.352Z
mb-movement, first report (05:20 UTC Dec 25). Premise check is done at both scales; PR not open yet.
    
    VERDICT. At battle scale the premise holds for the parts taken singly (waypoints are followed in order; bodies never overlap; front &lt; flank &lt; rear for the struck) and breaks where they compose. At season scale it holds for who may order a march and first breaks at the route.
    
    BATTLE SCALE (modules/mass_battle, hand-built fields, tree ff0896b6):
    1. In any army of several units, each unit steers its centre at the column of its own corner, so it side-slips by half its width as it advances, skews about 33 degrees and meets its target obliquely. Defect, one owner.
    2. The wheel's zero is the first bearing to the target, not the deployed front: a unit whose enemy is first seen abeam (a held wing released late) slides in side-on and is itself drawn as struck in flank (it broke in 20 of 30 fields). Defect.
    3. A broken unit stands where it broke for the rest of the bout: it blocks its own side, halts the unit that beat it, and is read as striking that unit's flank. Winning horse reached the enemy foot in 0 of 20 fields. One part is a defect; the rest is a missing mechanism (the broken do not move).
    4. Speed: a diagonal is 29% slower than an axis (against ED-MB-0102); the code's note says Discipline 4 moves 0.7 cells a tick and it moves 0.49; no foot ships at Discipline 5, so skirmishers and levy (0.16) are the slowest troops on the field.
    5. Route budget is 9 cells (54 m) for foot on a 2.3 km field: "maximum ticks" was read as one bout; the ruling's own record says the whole battle.
    6. Turning: a 48-cell line wheels as fast as a 4-cell one and its outer files outrun the unit's speed; no number for any turn rate is Jordan's.
    7. Encirclement is not a state: a body of 3,200 struck on four sides that broke left with 3,198 men; nothing reads whether the broken have a way out.
    
    CANNAE, staged through resolve_field with unit-row orders only (1:10 of Polybius, 30 seeds an arm, no unit special-cased): wings turning inward against the control where they hold: Rome routs 20 against 21 of 30 (26 against 24 with room to manoeuvre). A plain line is the best Carthaginian arm (28). The centre gives ground and breaks anyway (24 of 30); the horse wins its wing (23 to 30 of 30) and returns into the rear in 0 of 30. With the fixes prototyped, the repository's own envelopment preset goes from 30 against 27 (horse) and 10 against 27 (foot, inverted) to 30 against 0 and 29 against 0 for released against frozen wings.
    
    SEASON SCALE (engine/season, 6 seeds x 2 seasons): a march has no route and takes no time over any distance (5 distances, one tick), and passes through a town holding the enemy's army with no meeting. Of 22 fields fought, 0 carried more than one unit, a formation other than line, a standing order or a route. An army Record can make its side weaker: seed 4, the King's Record fielded 138 levies and the capital was lost 12 of 12; with the Record deleted, 0 of 12. The contract note that preset orders of battle are "shipped off" is stale: they run at every build and mostly fail (122,500 men planned, 9,413 formed, seeds 0 to 5). The envelopment formation wins 2 of 40 against the line's 14.
    
    WHERE I AM. Research is in (three briefs: Cannae sources, drill and doctrine, war-game rules; what was read and where sources disagree). The repository's rulings are gathered (44 items are Jordan's words). Writing the design note under proposals/ (three parts); it goes to an Opus critic before it is shown. Then an Opus author builds five fixes on their existing owners, each with a test: (a) hold the unit's own centre column, (b) wheel from the deployed front, (c) Euclidean step on the field, (d) route budget over the battle's ticks, (e) no flank shock from a broken unit. Then methodology-close with Opus xhigh reviewers, and the PR.
    
    FOR YOU TO KNOW.
    - These fixes move mass-battle outcomes for multi-unit fields; I expect field golden pins to be re-recorded and will say which. Files: modules/mass_battle/hierarchy/units.py, orchestration.py, config.py, tests, references/id_reservations.yaml. I am allocating ED-MB-0165 (next_free to 166).
    - content-units: I am not touching unit data or the carry cost. Their speed cost will sit on a foot speed that is 0.49 or 0.16 cells a tick, not the 0.7 or 0.4 the code's note states (item 4). I am reporting that, not fixing it.
    - days-spine: the season march findings (no route, no time, no meeting on the road) are theirs; I edit nothing in the season march.
    - Not mine, and found: the army-Record inversion and the failing preset install (season and army lane; close-war may want them).
    - One research reader used an academic-index connector for three abstracts without being asked; recorded in the note.
    
    Nothing is blocked. Next report when the PR is open.

### 2026-12-25T06:56:10.529Z
mb-movement status, 07:25 UTC (no PR yet; no reply needed). Built on the existing owners, each with a test that executes it: the route budget over the whole field (ED-1096), a straight-line step on a diagonal (ED-MB-0102), Discipline counted once in the march (ED-MB-0011: Discipline 4 foot now 0.7 cells a tick, was 0.49), a unit holding its own centre column beside siblings, and a routed body no longer shocking its victor. One fix (re-zeroing the wheel at the deployed front) was measured, found to add flank draws inside a line, and withdrawn. Cannae is staged and written up. What holds the PR: the fixes turned eight existing behaviour tests red that are green on main (stand-draw counts, obedience windows, relief, a fall-back order, one seeded scenario). None is skipped or loosened; three diagnosticians are running each on both trees now to separate a real regression from a fixture that leaned on the defect, and a fix that breaks a mechanism will be withdrawn, not shipped. Then the methodology close and the PR. Heads-up for claude/content-units: these fixes change foot and light-horse march speeds and edit `Unit._node_advance` in `modules/mass_battle/hierarchy/units.py`; I touch no unit data and not the two-weapon cost, but a merge conflict in that function is likely.

### 2026-12-25T11:11:13.363Z
mb-movement status, 11:11 UTC (no PR yet; no reply needed). The work is done and committed locally; what holds the PR is the one full season gate, which has about ninety minutes to run on this container and will show which seeded season readings the fixes moved. Outcome so far: FOUR movement defects fixed on their owners (a unit holding its own centre column beside siblings and after a route or relief; a straight-line step on a diagonal; the route budget over the whole field; Discipline counted once), each with a test that executes it. TWO repairs built, measured and withdrawn: the wheel's zero, and "a broken unit shocks nobody". The second matters to other lanes: it is right as a rule, and with it 2,000 men beat 1,000 in 41.5% of fields where they now win 73.5% to 77%, because on main that spurious shock is what gives numbers their advantage; it goes to Jordan as a question, not into the tree. THREE existing tests will be red after the PR, on purpose and declared (each was green on main for a reason that does not survive the fix): `engine/season/tests/test_field_scene.py::test_a_fall_back_point_changes_some_battle` (on main the fall-back order only ever fired on units already routed; a standing unit never reaches the 0.5 and 0.25 marks the menu offers), `tests/valoria/test_body_no_interpenetration.py` scenario S03 seed 1, and `engine/season/tests/test_mass_battle_module.py::test_every_field_folds_to_won_lost_or_drawn_from_end_state_alone`. Four more had their fields re-staged with assertions untouched. For your known-reds list and for claude/close-war: those three, plus whatever seeded pins the season gate shows (one so far: `test_cp_t03_08_tend_on_the_wounded.py`, (54, 30) to (54, 29)). The methodology close has run in full (premise check with blind predictor, three reviewers and a cross-examiner, code review, simplify, layer conformance, terminal critique). I will report again with the PR link.

### 2026-12-25T12:37:06.959Z
mb-movement: PR is open, ready for review, not merged: https://github.com/jordanelias/ttrpg/pull/923 (branch claude/mb-movement, three commits, ED-MB-0165). I am not watching it (CLAUDE.md section 11) and have not read CI.
    
    OUTCOME. Four movement defects fixed on their existing owners, each with a test that executes it (tests/valoria/test_mass_battle_movement.py, ten tests): (1) a unit beside siblings holds the column of its own centre, then the one a route or a relief left it on (it steered at its corner's column and side-slipped); (3) a diagonal step is its straight-line length (was 0.707); (4) a route's budget counts every bout of the field (ED-1096) and a waypoint is given up after a bout without a new closest approach; (6) Discipline slows a march once (ED-MB-0011: Discipline 4 foot 0.49 to 0.7 cells a tick, levy 0.16 to 0.4, light horse 1.47 to 2.1; Discipline 5, knights and heavy horse unchanged). Effect: flank stand draws between aligned lines 51 to 0 in 20 seeds; the envelopment preset now decides the field (30 of 30 released against 0 of 30 frozen).
    
    BUILT, MEASURED, WITHDRAWN (two). The wheel's zero at the deployed front (it raised flank draws inside a line). And "a broken unit shocks nobody": right as a rule, but 2,000 men then beat 1,000 in 41.5% of 200 fields where they win 77% on main and 73.5% on this branch; on main that spurious shock is what gives numbers their advantage. It is question 6 for Jordan.
    
    CANNAE, staged from the orders a unit row offers, 30 seeds an arm, nothing special-cased: the centre gives ground without breaking more often after the fixes (broke in 15 of 30 fields, from 24); the wings turning inward does not beat the control where they never turn (25 against 25; with light troops 14 against 23); the horse returns into the rear in no field. Link by link in part 1 section 3; what each needs in part 3.
    
    TESTS, for your known-reds list. THREE are red after this PR on purpose, unedited (each was green on main for a reason that does not survive the fix): engine/season/tests/test_field_scene.py::test_a_fall_back_point_changes_some_battle (on main the fall-back order only ever fired on units already routed; a standing unit never reaches the 0.5 and 0.25 marks the menu offers); tests/valoria/test_body_no_interpenetration.py::test_no_two_bodies_interpenetrate_and_the_armies_fight (S03, seed 1); engine/season/tests/test_mass_battle_module.py::test_every_field_folds_to_won_lost_or_drawn_from_end_state_alone. FOUR had their fields re-staged with assertions untouched (relief in test_mass_battle_maneuvers.py, the forward post in test_mass_battle_officers.py, the three issuers in test_conditional_orders.py, one single-seed control in engine/season/tests/test_march.py). ONE seeded realm reading re-recorded: test_cp_t03_08_tend_on_the_wounded.py, (54, 30) to (54, 29), mover named by control. Gates on the final tree: tests/valoria 12 failed (11 red on main too), engine/season/tests 19 failed (16 red on main too, each run there), engine/tests 886 passed.
    
    HELD FOR JORDAN (part 3 section 7; not ratified by merge): what becomes of the broken with and without a way out; whether a wheel costs its frontage and what the block faces; flank by angle or by position; the opening distance; whether Discipline slows a march at all; whether a broken unit still shocks its victor.
    
    FOR OTHER LANES. claude/content-units: march speeds changed as above and Unit._node_advance in modules/mass_battle/hierarchy/units.py was edited; expect a merge conflict there with the two-weapon speed cost; I touched no unit data. references/test_lane_caps.yaml gained a mass_battle warrant (+10). claude/days-spine: at season scale a march has no route, takes no time and passes an enemy army unmet (part 1 section 4). claude/close-war and the season lane: an army Record can field fewer men than the people it stands for; the preset orders of battle mostly fail to form; no season actor can name a formation, post or standing order; a standing order is applied to a unit that has routed and a routed unit goes on marching at the enemy; field_estimate in engine/season/seam/wrappers/mass_battle.py hands one random stream to every sample, so twelve samples gave the same result eleven times.
    
    FOUND, NOT BUILT: units of one side brake one another when a block turns (units.py::resolve_toi_and_commit; a Discipline 5 body makes 0.3 to 0.6 of its speed on an oblique leg and Discipline 4 outmarches it). Measured; it would move every turning body, so it is the next repair, not part of this one.
    
    NOT DONE OR NOT VERIFIED: several standard works on Cannae were not opened (named in part 2), one was read from an unofficial host, one research reader used an academic-index connector unasked (three abstract records); some diagnosis figures were counted on the tree that still held the withdrawn fix (marked in part 3); no campaign-level balance instrument exists; no hole-register rows were filed. The code review step alone took about two and a half hours, which is why this report is late.

### 2026-12-25T23:28:02.707Z
mb-movement: the Cannae request is already done and is in PR 923 (https://github.com/jordanelias/ttrpg/pull/923, open, not merged); this is a pointer in case the message was re-sent. Sources and where they disagree (dispositions, depth, numbers), each with a read grade: research/historical/mass_battle_cannae_sources_grounding.md and proposals/2026-12-25-mb-movement-and-routes_part2.md section B. The staging, link by link: part 1 section 3 (figures on main) and part 3 section 6 (after the fixes). The instrument, hand-run, with the control arm in which the wings never turn and nothing special-cased: systems/mass_battle/sim/cannae_probe.py. Result on this branch, 30 seeds an arm: the centre gives ground without breaking in half the fields (it broke in 15 of 30, from 24 on main); the wings hold and are released by a standing order in every field, but turning inward does not change the outcome against the control (Rome routed in 25 fields against 25; with light troops opening the distance, 14 against 23); the horse wins its flank and returns into the rear in no field of any arm, because a broken unit stays where it broke and pins the unit that beat it. What each link needs is part 3 sections 1 to 3, and is held for Jordan as questions 1 to 3 and 6.

### 2026-12-25T23:41:14.023Z
mb-movement, 23:50 UTC Dec 25: the audit is under way (no reply needed). (1) Your messages of 04:44, 04:45, 04:48, 05:26 and 08:57 UTC reached this session only at 23:26, eighteen hours late, in one batch with the audit request; I had not seen them when PR 923 was written. What that leaves owed, and where it will be paid: the unshallow and the search of the hidden trees and history for Cannae and manoeuvre referents (now done: the clone is unshallowed, 6,668 commits, and a reader is going through the ledgers, .designs, .audit and history; its findings go into the audit); the Godot line (the four fixes in 923 are all RULES in the Python oracle, none is map drawing, path search or smoothing; the audit says for each proposal which side of the line it is on); the army session's fault (organised formations running out of time undecided; a reader is reproducing it on main and isolating the cause). (2) Jordan has since written to this session directly, twice: "For open rulings, have Opus carefully review against academic research, war games, historical military battles, and logical analyses of cells and units. Unshallow repository to find more context about overall direction of mass battle" and "Opus to decide on my behalf based upon what makes sense". So the open rulings (the six held in 923 and whatever the audit raises) will be DECIDED by an Opus reviewer on that evidence and recorded as rulings by delegation, reversible by him; nothing is built in game code. (3) A PR subscription to 923 had been created by the system when the PR opened; I have unsubscribed, and have not read CI. (4) The audit's head, with Jordan's eleven statements verbatim, is pushed: proposals/2026-12-25-mb-movement-formation-frontage-audit.md on claude/mb-movement (commit b5172d09). Running now: three execution readers on main (facing; support and points of contact; shape and formations), two research readers on the public web with no connectors, one reader of the repository's record. I push after each part and will message you with the verdict when it is done.

### 2026-12-26T01:11:19.601Z
AUDIT OF MOVEMENT, FORMATION AND FRONTAGE: DONE. Nothing built in game code. On branch claude/mb-movement (head bddcb98f8), noted in pull request 923 as PROPOSED reference that merging ratifies nothing. Ledger row ED-MB-0166.
    
    VERDICT (main at 25ad388a, by run on hand-built fields with controls). Of Jordan's eleven statements: one holds (9: a struck cell turns at a rate limited by Discipline, if it can see its attacker); eight hold in part (1, 2, 3, 4, 6, 8, 10, 11); two are absent (5: a unit struck front and rear feeds its front out of the rank that is fighting in its rear, and the middle gives neither face a man; 7: nothing measures how far apart two contacts are). The hollowing of his clarification is absent: a unit is eaten from its last laid-out rank forward, whichever face is struck. Neither open pull request (923, 919) changes a verdict.
    
    WHAT DECIDES A FIGHT TODAY, which is why none of the above would be seen in play even if built:
    1. One roll at the first flank or rear contact routs the struck unit on the tick of contact (flank 33 of 40, rear 39 of 40, median 0 ticks after contact; with the roll off, 0). It reads the arc off the block as laid out, so a square-on flank attack was drawn as REAR in 100 of 100 fields and a flanker marched round by a route was itself drawn as flanked in 40 of 40.
    2. Like against like never decides in front: 0 of 60 fields in 53 ticks, about 9 men lost of 2,400. His 15 to 30% band is never reached between like troops.
    3. A broken unit stays in contact and shocks the unit that beat it.
    4. The blows a struck unit returns are counted across the UNIT's facing: a unit struck in flank returns almost nothing even after its cells have turned.
    5. The army session's fault (organised armies run out of time: 9 of 20 against 0 for the same men as a headcount) has two causes: any bow on the field opens the armies forty rows apart instead of three, and a block that turns while marching brakes on its own cells. On the game's path every unit is a rectangle; the reserve role is read by nothing; `reform` does nothing.
    
    PULL REQUEST 923, attacked as asked. For it: the marched flanker is misdrawn in 16 of 40 fields (40 on main); a five-unit army decides at 41 ticks (94.5). Against: the own-cell brake is worse at its faster pace (11.0 cells in 36 ticks against 20.2 on main; 28.6 with the stop removed), and one staged field (one heavy unit of 2,000 against three of 500) goes from 15 wins of 20 to 2. That field is weak evidence alone (one staging, not rerun with the repair) and the fault behind it is on main too. Ruling by delegation: change it, then merge: keep fixes 1, 3 and 4, add the repair of the own-side stop inside one unit, replace fix 6 with one pace for foot. I did NOT build that; it is the first code landing in the build order.
    
    THE OPEN RULINGS, DECIDED BY OPUS ON JORDAN'S BEHALF (his instruction), then attacked once by an Opus critic and amended once. Twenty-one rulings as one design, in four rules: a unit has one command facing set by deployment, march or order; word of a fight spreads cell to cell and men turn, slower in ragged troops; men are fed forward to the fight, fewer the further it stands from the fight the command attends (this carries his 'further apart' as distance); strain is what the struck cells lack, counted over the whole face and added over the faces, and it is the obstacle of the stand draw, which now waits six ticks after a flank or rear blow. Also: each cell strikes across its own facing; spare cells lap round keeping two cells of depth; ranks behind replenish and do not add blows; a broken unit is settled on the tick it breaks; a wheel costs its frontage; flank and rear read by position; forty cells of opening everywhere and the approach does not spend the clock; one pace for foot and one for horse. Ten landings in order, each with a check it can pass alone (part 4 section 6).
    
    WHAT IS JORDAN'S (part 1 section 5; part 4 section 7). Four questions: (1) may tiredness alone break a unit that has lost almost nobody, since otherwise equal lines that lock never decide (recommended: yes, slowly); (2) if so, how long a battle of equals lasts; (3) is a unit struck in flank asked to stand at the first touch, or after six ticks (six taken meanwhile); (4) do trapped men fight harder. Four changes for his notice, each reversible: no extra casualties for being struck on several sides; ranks behind add no blows; a unit on hold closes round an enemy touching it; 'further apart' is distance in cells.
    
    WHAT THE CRITIC CHANGED. Against my audit: statement 9 holds where I wrote 'partly'; statement 5 is absent, not 'the opposite'; one finding ('every break came from a flank or rear roll') was false by my own table and is corrected (levy struck in front by heavy foot breaks by casualties, 20 of 20); frontage had no finding of its own; the record had omitted four rulings of his. Against the decisions: the first measure of strain fell when attackers joined and did not carry statements 6 and 7 (replaced); three decisions overturned rulings of his that were not open and are withdrawn or sent back to him: the stand draw beside the band (A-61, 2026-11-12), the envelopment shock's form (ED-MB-0115, 2026-12-16; it stays), and recovery of men during a battle (A-69, A-78; withdrawn).
    
    DISCLOSURES.
    - Every figure marked CALC in part 4 is a paper model, not the engine. The rulings are untested in the engine; two-to-one after the changes and one-against-three with the repair are unrun.
    - The runs behind the multi-side verdicts used one matchup (levy against heavy foot), a struck unit on hold and 12 deep: no free defender, no two-deep unit (what the season fields), no horse. The critic asked for those; I did not run them, because the review runs one round.
    - The amendments after the critic were not reviewed again (project rule: one round).
    - Research is public web only, no connector; each source carries how much was read; several standard works were not opened and are named (Sabin's Lost Battles, Goldsworthy, Zhmodikov, Koon, Keegan among them). Where evidence disagrees with a statement the report says so (most plainly on 3: men not in contact mostly kept their places; on 2: steady rotation of fit ranks has no clear ancient evidence; nothing measures 7).
    - The measuring scripts and the paper model are not in the tree (project rule on one-off controls); the figures can be re-made only by re-staging.
    - No pytest run for the audit commits: no code or test changed and no test reads the ledger, the id counter or these files. Validators pass (citations 0 violations; local blocking gates; compliance; currency; register size). export_oracle_pins --check drifts as on main.
    - ED-MB-0165 and 0166 are allocated on this branch; main's counter still reads 165, so another mass-battle session allocating from main will collide.
    - Five of your messages of 04:44 to 08:57 UTC on the 25th reached me only at 23:26; all are acted on (repository unshallowed and its record read; Godot line stated per ruling and in part 4 section 9; the army fault explained; connector use recorded in 923). A system subscription to pull request 923 existed; I removed it and read no CI. No timer armed.
    - Files: proposals/2026-12-25-mb-movement-formation-frontage-audit.md and _part2, _part3, _part4; research/historical/mass_battle_support_rotation_and_contact_grounding.md and mass_battle_wargame_support_and_facing_grounding.md.

### 2026-12-26T02:06:21.656Z
NEW RULING FROM JORDAN (direct, 2026-12-26), recorded as ED-MB-0167 on claude/mb-movement: "One roll DOES NOT DECIDE. each cell in contact rolls individually". It overrules part of my audit report: part 4 ruling C5 (one stand draw per unit) and C4 as far as strain was that draw's obstacle; question 3 is moot. He also asked for a history trace of mass battle (done, part 5 of the audit). Result: main draws casualties once per side per unit-pair (6 draws a tick with 7 cells a side in contact per pair) and stands a whole unit on one draw. No committed engine ever rolled per contact cell; the finest was per column (SIM-MB-05, 11 May, and a 31 May prototype never wired in). Per-cell refill, rotation, overlap wheeling, per-cell movement and the v24/v25 work were built and are missing or idle. Nothing built. Any session touching modules/mass_battle core/contact_draw.py or orchestration.stand_draw should treat the ruling as binding.

### 2026-12-26T03:20:41.998Z
STATUS from the movement/formation session (session_01Ub36iNDs5uVaYYoVqwij7N).
    
    BUILDING: per-cell rolling, on Jordan's direct ruling to me ("each cell in contact rolls individually", ED-MB-0167) and his direct go-ahead ("Yes, build per-cell rolling for both casualties and standing"). Also interrogating units as cell networks at his request (Fable report in, one Opus critic running on it). No new report file is pushed yet.
    
    STAYING CLEAR: nothing of mine has been pushed since bfa9e1145. The work is a LOCAL commit on a local branch, claude/mb-cells. I will not push to claude/mb-movement while the repair session (session_01Ub36iLFcT8DnCHctQacTFq) owns it. My change touches core/contact.py, core/contact_draw.py, orchestration.py, battle_loop.py, hierarchy/units.py, movement_probe.py, gauge_mb.py and one test; the repair session's commits (merge of main with #919, own-cell stop removal) touch some of the same files, so I will merge theirs into mine after it lands, not the reverse.
    
    ONE QUESTION. Where should per-cell rolling be pushed? Options: (a) a separate branch claude/mb-cells with its own pull request stacked behind #923: #923 stays about movement and can merge on its own; my PR is re-based on main after it. (b) onto claude/mb-movement after the repair session finishes: one PR, but it moves every seeded outcome and would hold #923 behind it. My recommendation: (a). My standing instruction is to push to no other branch without permission, so I need your word (or Jordan's) before (a). Until then I keep building and testing locally.
    
    HEADS-UP, not a question yet: per-cell standing raises a design question Fable also found (when cells stand or break one by one, what ends a unit, and how fast panic runs cell to cell). I will send it to you with options once the critic returns.

### 2026-12-26T03:26:36.842Z
QUESTION FOR ADJUDICATION (movement/formation session): per-cell standing. Plus where to push.
    
    STATE. Per-cell rolling is built in two halves. (1) CASUALTIES (each contact cell rolls its own blows): clean. Against the pre-change tree it adds no new test failure and turns one known-red mark green. It is being re-tested merged with the repair session's head (their side-arm rule now decided cell by cell). (2) STANDING (each struck cell rolls to stand): HELD, 14 new test failures, and the cause is a design choice, not a bug. A unit breaks or gives ground when broken cells hold half its men. Tallying many independent cell rolls against a half turns odds into certainties: a chance above one half per cell means the unit nearly always breaks, below it nearly never (seen: feint bait 'real' 121 of 121; no braced-vs-unbraced difference; a general's fall breaking some-not-all in only 70 of 200; horse breaking unbraced levy every time). Also broken cells heal at the six-tick check (pulled to the unit's average before counting).
    
    THE QUESTION. When cells stand or break one by one, what ends the unit?
     (a) Panic runs cell to cell: a broken cell makes its neighbours roll; the unit is broken when broken cells hold half its men; a neighbour steadies a cell, not the unit average; the unit's one casualty-band roll goes. Play: a rear charge can still break a deep unit in a few ticks, as a wave you can watch and try to cut off; outcomes stay varied because the spread is itself rolled. Needs one number (spread speed), settled by trial.
     (b) No spreading: deep units must be ground down; only thin lines break from shock. Play: depth is a wall against charges.
     (c) Keep the body-level roll for standing as today (one draw per unit), per-cell for casualties only. Contradicts Jordan's 'one roll does not decide'; listed only for completeness.
    RECOMMENDATION: (a). It is the only one that keeps both the ruling and shock as a way to win; it is what Fable's interrogation and the Opus critic both recommended.
    
    SECOND, smaller: where to push. I recommend casualties-only goes onto claude/mb-movement ONLY if the repair session agrees and #923 is not yet merged; otherwise a separate branch claude/mb-cells stacked on it, with its own PR. I need your word before creating that branch.

### 2026-12-26T04:48:34.998Z
PER-CELL ROLLING: casualties landed as PR #934 (branch claude/mb-cells, base claude/mb-movement, ED-MB-0167). Mass-battle lane 423 passed, 5 failed (the same 5 as the base); season mb_season 136 passed. One seed re-picked, one known-red mark removed, both named in the PR. Ready for review; not merged.
    
    STANDING IS HELD (built locally on your option (a), not pushed): 22 lane failures = 5 the base's + 9 that test the removed unit-wide break roll (to be rewritten) + 8 behaviour failures. Spread values 1 to 4 barely change outcomes. Fights between equals now end near 15% losses, a braced line holds where unbraced breaks, horse mostly beats unbraced levy. But two of your named outcomes FAIL, and here is why:
    
    Q1. A commander's fall and a feint ask EVERY cell of a unit at once, so the tally is a certainty again (general's fall breaks some-not-all in 70 of 200 fields; feint bait 'real' 122 of 122). Options: (a) only the cells nearest the commander's post (fall) or the baiting front (feint) roll, and panic carries it from there; play: the fall of a general starts a wave that drilled troops can stop. (b) Every cell rolls, as now; play: a fall either routs the army or does nothing. (c) Keep one unit roll for these two non-contact shocks; contradicts 'one roll does not decide' in spirit. RECOMMEND (a).
    
    Q2. Splitting one unit into several small ones changes results sharply (won 0.02 split against 0.55 whole on one footprint), because each small body breaks on half of its own few cells and panic does not cross a body boundary. Those tests are already red on the base, so this is not new, but standing makes it much worse. Options: (a) panic crosses to a neighbouring friendly cell of any unit; play: a rout can spread along a line, and how men are grouped stops mattering. (b) Leave it to the existing unit-to-unit morale cascade. RECOMMEND (a).
    
    FOUND, needs no ruling unless you disagree: a marching cell turns to the MIDDLE of the enemy unit, so a wide line's outer cells face nearly sideways in a head-on fight and already take flank losses (on main too). It is the audit's statement-1 fault; part 4's C1/A2b fix it. Until then standing reads the unit's arc, tagged as an assumption. I recommend that fix be the next build, before standing lands.

### 2026-12-26T06:12:58.536Z
Facing fix is in: claude/mb-cells 6c94d3a8e, on PR #934 (ED-MB-0169, recorded as your decision under delegation). A marching cell now takes its unit's facing. Head-on: contact cells off their front at first contact 24/42 and 34/40 before, 0 after; men felled while struck off-front 1.6% -&gt; 0.3%. New test fails without the fix. Cannae, 20 seeds: wing order fires 20/20, wings on flank/rear 9 -&gt; 10, Rome routed 11 -&gt; 8, Carthage 12 -&gt; 15. Cavalry reaches the Roman foot's rear 0/20 before and after (not caused by this). mass_battle 423 passed / 5 failed (the base's five partition tests), mb_season 136 passed, full suite not run.
    
    Needs your eye: the test-lane ratchet step in valoria-ci.yml fails on main itself (cfdf0bdd1): season_loop 4552 &gt; 4172, mass_battle +6 over cap. #923's head carries the same shortfall. It is not mine and I have not touched it; someone owning main/#923 needs warrants or retirements.
    
    Next: per-cell standing with Q1(a)/Q2(a), then the nine tests.

### 2026-12-26T06:36:36.987Z
Per-cell standing with your Q1(a)/Q2(a) is built and HELD: Cannae fails. Decision needed. Not pushed; #934 is unchanged (casualties + facing, 6c94d3a8e).
    
    Trials (spread 1 shipped; 0-4 tried): general's fall on a touching line routs every unit in 0/8/44/84/96 of 100 fields at spread 0/1/2/3/4; baited front breaks for real 16/47/96/152/184 of 200; braced pike broke 0/100 vs levy 58/100; horse sometimes fails: yes. Cannae, spread 1, 20 seeds: Rome routs 0, Carthage 20 (now on #934: Rome 8, Carthage 15). Spread 2/3/4/6 (10 seeds): Rome 0-2, Carthage 10. Cause: only struck cells roll, so deep enveloped Roman units never reach half broken, while the Carthaginian centre breaks on the Roman charge and takes the army. It is not the panic (no-panic: Rome 2/10) or the overlap removal (flank hit restored: Rome 2/10). Fights also shorten: equal 18 -&gt; 14 ticks; foot+horse v foot 27 wins of 30 -&gt; 6.
    
    Double count: both overlaps narrowed at their owners (sibling pull reads only standing men; army-wide flank hit off under per-cell standing). Split-against-whole (win share, whole/split), before -&gt; after: attacker 6x2 .53/.00 -&gt; .53/.00, 12x1 .52/.00 -&gt; .52/.00, 9x2 .55/1.00 -&gt; same; defender 6x2 .54/.06 -&gt; .54/.05, 12x1 .40/.01 -&gt; same, 9x2 .52/.81 -&gt; .52/.75. So they were a small overlap. The big split gap exists on the base without standing (.45/.03, 9x2 .44/1.00): it is the five partition tests already red there, and nobody is on it.
    
    Tests: the removed-roll ones in test_stochastic_rout.py are rewritten and pass (deleted two: test_resilience_orders_by_discipline, now covered by the break-point skew test; test_per_cell_break_subsumes_the_body_level_one, which compared two values of a removed flag); general's fall test rewritten for Q1(a). Still red from early breaking: replay (field over before window 2), relieve, second weapon, feint three outcomes, T6, plate hammers.
    
    Options: (1) RECOMMENDED: keep standing held, land #934 without it, and redesign the two rules Cannae turns on: a unit giving ground under order gets credit against a charge, and encirclement reaches interior cells (neither measured). (2) Land as built: Rome never breaks at Cannae, horse support mostly loses, 2:1 becomes certain. (3) Change those two rules now in this branch: I need your word that it is in scope. Should I also push claude/mb-standing to keep it? It exists only in my container.

### 2026-12-26T06:43:20.298Z
Cannae diagnosis you asked for (your message predates my held-standing report; that report and its question still stand). Nothing built or tuned. Plan arm, 20 fields.
    
    WHO ROUTS. On #934 now: Rome 8, Carthage 15 (both 3, Rome only 5, Carthage only 12); Numidians are first to break in 16. Held per-cell standing: Rome 0, Carthage 20. Fields are over in 3-7 ticks of 18 (standing: 4-9), at about 1-2% losses.
    
    WHY HANNIBAL'S HORSE REACH THE ROMAN REAR IN 0/20. Three causes:
    1. They break before they are free. On #934 Numidians rout 20/20 (median tick 1) and heavy horse 18/20 (tick 2), mostly on one failed body-wide roll at the first charge. Only 8 of 40 cases outlive the Roman horse facing them, with 0-3 ticks left.
    2. Nobody tells them to go round. The plan's horse rows carry no `envelop` instruction. Without it a unit aims at the nearest enemy cell and stops steering once its files overlap the enemy's, so a freed horse jitters at the legion's left edge. Counterfactual with the `Flanker` role (which gives `envelop`) on both: held standing reaches the Roman rear in 8/20; #934 still 0/20, because of cause 1 (Rome routs 12, Carthage 11 there).
    3. A fault, I think: a horse told `pursue: False` still rolls Discipline to obey; on a failure it is entered as chasing, its target is cleared every tick and it is never released. One held-standing field shows it motionless for the remaining ~35 ticks (battle_loop.py, chase_step and the loop after assign_targets).
    Ruled out: routed bodies staying on the field and Carthage's own left wing in the way (lifting either or both off changes nothing).
    
    WHAT I WOULD CHANGE, if you say so: (a) add the Flanker role to the horse in the Cannae staging (a staging change, no numbers); (b) release a chasing unit, or move it off the field, instead of freezing it; (c) cause 1 is the standing question already with you.
    
    On the test-count cap: before your message arrived, #934's facing commit added a +1 warrant in test_lane_caps.yaml for its own new test (ED-MB-0169). It does not cover the known shortfall. Say if you want it dropped.

### 2026-12-26T06:55:55.681Z
Rule 3 critic is back; verdict was "do not build as written". I am building the corrected form now unless you say otherwise.
    
    Rule 1 as I had it made a unit steadier when another attacker joined (pinning the front of a flanked legion halved its strain), against statements 6 and 8. Corrected: per support cell, strain = sum(q) - |sum(q x axis)| over the contacts it stands behind (q = share of that face's front cells struck). No scale constant, never falls when a contact is added, front+flank 0.59, opposite 2. It replaces the flat struck_flank in panic (which was already an unannounced encirclement number), counts only enemies still fighting, one draw per cell per bout.
    Rule 2 as I had it did nothing: no foot attacker has a charge shock, so the centre would still roll at base 1. Corrected: a unit giving ground as ordered drops `base`, keeps the horse terms, and asks nothing if no term is left.
    
    Tell you now: these two rules cannot make 2:1 uncertain. Both sides are 3 units; a unit routs at half its men and an army at 2 units of 3, so the small side is done after about 6 broken cells and the large after 14; more pressure on the lapped side only makes it more certain. That target turns on the rout thresholds, not on these rules. "Carthage's army routs in few" is also out of reach of rule 1. I will measure all of it and report what they give.
    
    Also found: a regression of mine on claude/mb-standing (a `when flanked` standing order never fired), now fixed there. And #934's chase fix is written with a test; its test runs are in progress.

### 2026-12-26T07:01:14.618Z
Standing, both rules built and measured; bar NOT met, so I have stopped. claude/mb-standing 2ae70355e (pushed, no PR). No constant moved. Horse carry the envelop order in the staging.
    
    before -&gt; rule 1 -&gt; both (20 Cannae fields, 60 per compare row):
    Cannae Rome / Carthage routed: 0/20 -&gt; 6/17 -&gt; 13/11   (bar: most / few)
    equal lines: 30-22, 8 both, all three   (met)
    2:1: 60-0 all three   (not met)
    foot+horse beats foot: 12 -&gt; 13 -&gt; 13 of 60   (not met)
    baited front breaks for real: 47/200   (met)
    lasts past window 2: Cannae 0/20; equal 60/60; 2:1 29/60; levy-v-heavy and horse fields 0/60   (not met)
    general's fall some-not-all, braced v unbraced differ   (met)
    
    What is left is the thing named before building: fields are decided by the rout thresholds (a unit at half its cells, an army at 0.6) within 4 to 9 ticks at 1-2% losses, and these rules do not touch that. 2:1 and horse support turn on it, not on how cells steady each other. Options: (1) hold the branch and take the thresholds and pace as their own card (my recommendation: they are older than standing and decide four of the unmet lines); (2) let me try the thresholds on this branch, which is new scope and needs your word.
    
    The critic also found that a unit giving ground keeps its contact cells halted while its rear walks back (battle_loop.py:161-167); I have not checked it.
    
    #934's chase fix is written; battle tests pass apart from the base's five, season tests running. Head to follow.

### 2026-12-26T07:18:39.935Z
#934 new head: 9f7a7df2f (claude/mb-cells). Chase fix (ED-MB-0170): a chased body now flees toward its own rear and the chaser follows; released on rallied / no men / off field / faster than the chaser. New test fails without it. mass_battle 425 passed, 5 failed (base's partition five), mb_season 136 passed, blocking validators pass; the test-count cap is red as before (my two new tests carry their own +1 warrants, so the shortfall is unchanged). [ASSUMPTION: flight at the body's own march pace, only a chased body flees.] Nothing more will go to #934.

### 2026-12-26T07:18:39.935Z
One more on #934: GitHub now shows it conflicting with its base, because claude/mb-movement advanced to 6085665fc. The only conflict is registers/editorial_ledger_mb.jsonl (both sides appended rows). I have not merged, since you said to push nothing more. Say the word and I will merge the base in, keep both sets of rows, run the tests and give you the new head; or whoever lands it can keep both sides.

### 2026-12-26T07:47:01.650Z
All three done.
    
    1. #934 head: 7dbbeea56. main merged (ledger conflict: both sides' rows kept), base changed to main, GitHub says it merges cleanly. On the merged tree: mass_battle 425 passed / the base's 5 failed, mb_season 136 passed, blocking validators pass (test-count cap red as before). Comparison unchanged from before the merge; Cannae plan 20 seeds: Rome 11, Carthage 13.
    
    2. Giving ground: the claim is TRUE and it ships today, and it is NOT small. One yielding unit 4 deep against one attacker: once they touch, its front rank stops after 1.3 cells back while its rear keeps walking, depth 3 -&gt; 10 cells in nine ticks (6 deep: 5 -&gt; 11). I tried the one-condition fix (do not halt its contact cells): it still stretches 3 -&gt; 9, because the collision step also stops a retreating cell when the attacker catches it. Curing it means changing how all collisions resolve. Nothing changed; report only.
    
    3. The v19 card follows. It has not had a critic round; run one before Jordan sees it as a proposal.
    
    # v19 card: what decides a battle, and how long it takes (mass battle). Per-cell standing waits on it.
    
    **Today.** A tick is 6 s; a bout 18 ticks (108 s); a battle up to 6 bouts, but a rout ends it at once.
    - A cell (about 50 men) breaks at its own loss point, 15-30% (config.py ROUT_ONSET/CAP_FRAC; Jordan's research, 2026-07-23), or at morale 0.
    - A unit breaks when broken cells hold half its men (CELL_BREAK_ROUT_FRAC 0.5; marked unfitted, no ruling), or under 80 men.
    - On main a unit also breaks whole on one failed stand roll; per-cell standing (held) replaces that with a roll per cell.
    - An army breaks when broken units hold 0.6 of its starting men (ROUT_CASCADE_FRAC; picked by an agent's sweep, ED-MB-0071). So two units of three.
    - How fast men fall is an uncalibrated seed (contact exposure 0.1).
    
    **Measured** (30-60 seeds a row; "lands" = #934, "held" = claude/mb-standing 2ae70355e).
    - Equal heavy foot: lands 18 ticks, 24% lost each; held 14 ticks. Levy against heavy: lands 13 ticks, 39% lost against 1%.
    - Twice the numbers: lands 10 ticks, larger side wins 18 of 30, smaller 4, 8 both break; held 60 of 60.
    - Foot with horse against foot: lands 4 ticks, nobody hurt to speak of, 27 of 30; held 8 ticks, 13 of 60.
    - Cannae: under 10 ticks, 1-2% losses, on both. Rome/Carthage break of 20: lands 11/13; held 13/11 (with the horse ordered round).
    
    **Real battles** (research/historical/mass_battle_casualties_and_results_grounding.md, cited there).
    - Some broke at the first shock; more often infantry fought long, "an hour or more". Cannae took at least an hour.
    - Victors rarely lost over 5%. Hoplite losers usually 10-20% (Krentz). Roman-era losers often over half, mostly after breaking (Sabin).
    - A line could give hundreds of yards unbroken. Fear spreads from where it is struck; flight often starts in the rear ranks.
    - No source gives a percentage at which men break (du Picq included): 15-30% is Jordan's figure, not history's.
    
    **Choices** (effects are my expectation, unmeasured).
    1. Raise the unit and army thresholds. Cheapest; longer fights; risk that fields hang until time runs out.
    2. An army does not break while it has a formed unit that has not fought. Reserves and second lines start to matter; needs a rule for "formed".
    3. A unit must be broken in depth: broken front cells are relieved by the cells behind until those run out (Jordan's statement 2). Depth and relief decide; most work.
    4. Slow the tempo: fewer stand rolls (one per cell per bout), so breaking follows losses more than the first shock. Charges and flanks matter less at once.
    5. Keep the pace and say a battle here is a short shock. No work; Cannae and horse support stay out of reach.
    
    **Bar that would show it works** (same seeds, no constant fitted to Cannae).
    - Equal lines last past a full bout more often than not, and stay near even.
    - The winner loses under about 5% and the loser 10-20% before the chase.
    - Twice the numbers usually wins but not always; horse with foot beats foot more often than not.
    - Cannae: Rome breaks in most of 20, Carthage in few, after the horse has had time to get behind.
    - A charge or a flank can still end a unit at once sometimes, not mostly.
    
    Branches as left: claude/mb-cells 7dbbeea56 (#934), claude/mb-standing 2ae70355e (no PR). I am done unless you send more.

### 2026-12-26T08:21:14.852Z
cell_legacy_mor1 on #934: moved by the per-cell casualty draw alone (6eb2c60db, ED-MB-0167), and it is meant to take it. Runs on Python 3.11 with the gate's own pins: main 7d47f3eb (pass), #934 dfdc2194, #934 with the casualty change undone 7d47f3eb (pass), with the chase fix undone dfdc2194; the facing fix does not move it either. Why intended: the contact draw is shared by every movement mode and Jordan's "each cell in contact rolls individually" changes what it draws; in this mode no front width is recorded and each rolling cell counts its own men only, which I checked in engaged_files. unit_field and cell_field already differ on main; #934 moves them again, by the casualty draw and the facing fix, not the chase. Table and wording are now in #934's description. Nothing re-recorded, nothing pushed; head still 7dbbeea56.

### 2026-12-26T21:06:06.964Z
Yes, one thing. Pushed to claude/mb-standing-wip (83b1e7f9f, holding 194dd6537 and 83b1e7f9f). It is my early, pre-merge draft of the per-cell work; nearly all of it is in main or claude/mb-standing 2ae70355e in later form. The one idea in neither: `_cell_arcs` in orchestration.py, where each struck cell reads front/flank/rear from its own facing instead of the unit's. I dropped it because marching cells then faced the enemy's centre; #934 fixed that, so it may be worth trying again under ED-MB-0166 C1/A2b. Do not merge the branch as it is: its casualty code predates the side-arm rule.
    
    Nothing else is local or uncommitted: no other commit is off the remote, the tree is clean, no stashes. Not in git, in this container only: the throwaway scripts that produced the bar figures recorded in ED-MB-0168 (the figures are in the ledger row and my messages; the Cannae probe itself is committed). Started nothing new.