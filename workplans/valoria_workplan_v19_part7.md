# Valoria workplan v19, part 7: tools, tidiness, records, and what earlier plans left

## Status: ADOPTED 2026-12-27 (see part 1). Resolves nothing at runtime.

The 313 rows of `issues/tools.md`, `issues/tidy.md` and `issues/records.md`, and the 350 items of
`issues/carried.md`, placed by the same rule as part 6. A tidiness row placed on a game card rides with that card
(part 2, rule 12): its session takes it if it sits in lines the card is changing, and otherwise leaves it for SEASON
TIDY or BATTLE TIDY, which take whatever is left.

**How far the carried list can be trusted.** Of its items recorded as fixed or overtaken, 40 were drawn at random and
checked against `main` by one reader, mostly by reading the code or by finding the fixing commit in `main`'s history.
35 were right, 2 were wrong and 3 were right in part. The five are corrected in section 3. At that rate about one in
eight of the other 183 is wrong in whole or part; SECOND READING checks them in wave 1.


## 1. Rows about tools, tidiness and records, by card

### TESTS (27)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TOOL-016 | Some tests and probes cannot fail for the reason they name: a probe arm that can no longer fail, a function compared with a copy of … | Tests that cannot fail or silently skip. |
| TOOL-017 | The per-role entry-count test skips on Python 3.11, which CI runs, so it is silent in the gate. | Tests that cannot fail or silently skip. |
| **TOOL-020** | 28 tests fail on main (run by the coordinator on the tree merged as #937: 5,823 pass, 28 fail, all failing before it). Their names and … | Named on the card. |
| TOOL-022 | No tested value of choice_temperature passes its rule; 0.1 is kept, and the pursuit-share and loyalty tests are left red. | Red or order-dependent tests around choice temperature. |
| TOOL-023 | A planted change to choice_temperature turned no lane test red, and several tests depend on order or hash seed, so a green lane can … | Red or order-dependent tests around choice temperature. |
| TOOL-024 | Much was merged after a reduced close and without the full suite on the merged head, so merged behaviour is less verified than the … | The card names every failure on merged main, which is the check the reduced closes skipped. |
| TOOL-030 | The test meant to show that seat power works cannot tell a seat from any person (the two-policy test). | Thin tests that cannot see their subject or do not run the shipped settings. |
| TOOL-031 | The tests for inquiry endings passed 17 of 17 with three of the ending observers deleted, so they cannot see an inquiry failing to end. | Thin tests that cannot see their subject or do not run the shipped settings. |
| TOOL-032 | About twenty test files force the old settings by fixture and 49 run under flat_fold, so a green test does not show the shipped game. | Thin tests that cannot see their subject or do not run the shipped settings. |
| TOOL-037 | The test lanes are over their caps: season_loop 4,774 against 4,172 and mass_battle 430 against 424. | Lane caps and missing tests are test-thinning matters. |
| TOOL-038 | An empty pick and the dead-seat end line have no test of their own. | Lane caps and missing tests are test-thinning matters. |
| TOOL-048 | The test that an absent battle decider equals no decider only asserts that decision windows were reached, so it would pass if orders … | The test would pass if orders had no effect. |
| TOOL-050 | Test debt: one assertion only counts 15 arrangements, _kinds is copied 19 times and the field_path fixture 5 times, with unused draw … | Test debt that the thinning addresses. |
| TOOL-060 | Tests print measurements that nobody reads. | Tests that observe nothing the game does. |
| TOOL-062 | Tests of the test machinery and self-controls are kept in the gate against the run-once rule; the audit chose not to delete them. | Tests that observe nothing the game does. |
| TOOL-069 | Tests write the private settings dict (DEFAULT_FIXTURES._v) at 14 sites in 12 files, skipping the closed-arm check that sweep applies, … | Tests that bypass the settings check can pass on a mistyped arm. |
| TOOL-074 | Some tests are very slow: oblige forms 99 min, cr87 violence band 45, seen_why 40, rumour 32, field_scene 28, choose_watch 22, … | Very slow tests. |
| TOOL-079 | The card that makes a question a reason to answer changes rank and not rate (in the hand-built world the asked person answers 33 of 33 … | The card's own test is too weak to show a difference. |
| TOOL-089 | One field-scene test (two policies end in different bands) failed once in a parallel run of 739 tests and passes alone; the cause is … | Flaky, loosened or thin tests. |
| TOOL-090 | Several assertions are weaker than before: five loosened tests (including the notice_off change of #776 and the activity floor lowered … | Flaky, loosened or thin tests. |
| TOOL-091 | Two checks rest on one or too few events: the enmity test got exactly one fight, and the forgive verb has 9 tries against a floor of … | Flaky, loosened or thin tests. |
| TOOL-094 | A lost argument was never checked for a NaN reaching the roll, and has no arm with a truthful lie control. | A missing control arm in the tests of a lost argument. |
| TOOL-098 | ONE_INTERACTION_SEASON_1 read one digest standalone and another under pytest, unexplained and separate from the Python version … | Unexplained or unmeetable red tests for the card to name. |
| TOOL-101 | Pull request 754 left 10 tests red whose floors (400 readings or more) a set of 276 readings cannot meet. The harvest does not say … | Unexplained or unmeetable red tests for the card to name. |
| TOOL-114 | 30 season tests assert only inside loops; 5 were opened and held and 25 were not opened. | Thin or costly tests. |
| TOOL-115 | Two tests in tests/valoria check little that matters or cannot be rebuilt: one reads its own source for a comment word near a string, … | Thin or costly tests. |
| TOOL-116 | Two test-upkeep costs: one seeded combat test needs a hand re-scan after any change to the draw stream, and a loader for a skill … | Thin or costly tests. |

### MEASURE (7)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TIDY-088 | Two different functions are both called fought_fields and return different shapes. | One of the two clashing functions is in harness/arms.py, which the card owns. |
| **TOOL-006** | No tool can say whether one act changed the odds of the next. | Named on the card. |
| **TOOL-009** | Arguing rewrites a person's pursuits and records no cause, and the need question carries none by design, so the propagation instrument … | Named on the card. |
| TOOL-013 | No instrument can show a scar deciding a choice, because scar is not one of the named score terms, so scars may be universal and … | It is an instrument for cause and effect: nothing can show a scar deciding a choice. |
| TOOL-040 | No committed instrument redraws chance on an unchanged game, so a change in a count cannot be told from noise. | A redraw-chance instrument is what tells a change from noise. |
| TOOL-088 | The arms instrument does not refuse the uprooted parity setting, so a fake control is possible. | The arms instrument is owned by the card. |
| TOOL-104 | The lists of choices differ in 396 of 478 consecutive pairs and no control run can attribute this to the prior scene, so we cannot … | It needs a control run that shows whether events steer choices. |

### SECOND READING (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-005 | Pull request 911 was closed unmerged; its occupation, prisoner-licence, under-80-man unit loop and laughed-off call-out fixes are … | Whether the war repairs of closed pull request 911 are on main is traced once. |

### WANTS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-030 | The want column of npcs.yaml has had no reader since #851 although its header and exporter still describe it. | The card replaces the want column of npcs.yaml, so its header and exporter note change with it. |
| TIDY-139 | A character's aim has three or four homes, 19 goals in the character registry are read by nothing, and the two affiliation columns … | The card rewrites the want column of npcs.yaml, the main one of the homes of a character's aim. |

### WORDS (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-042 | Two story items were never settled: whether a retry is read without regard to the verb (BR-4), and whether papers carry content (BR-5). | Whether a paper carries its content is settled where claims gain content. |
| TOOL-085 | The chronicle focus printout asks for questions without the flows argument, so it can differ from what play asks. | The chronicle printout is in harness/chronicle.py, which the card owns. |

### FIRST QUARRELS (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-011 | The header of the Tensions deck says the deck is off by default, but the realm builder has it on, so a builder reading the file would … | The card takes the stale comment in tensions.yaml. |

### QUARRELS (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-021 | A comment in the weather deck says winter and delayed travel have no value, although roads now have days. | The card takes the stale comment in deck/weather.yaml. |

### ARGUMENT (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-043 | The size of the backstep (H129) was left as a value for Jordan, and no such question is in the working list. | The card deletes the argue_backstep value, which answers the size question. |

### INQUIRY (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **REC-033** | Notes about interview in the verb table and queries are stale and mislead builders; #922 removed the unread claim and the remaining … | The card owns interview in the verb table, where the stale notes are. |

### LONG PLAY (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| **TOOL-112** | The story measures (share of acts with an antecedent, where chains end, persons who recur, endings per run, later acts citing earlier … | Named on the card. |

### THE NINE (10)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-034 | Requirement 1's pass rule (one run or two of three) is still unruled. | The pass rule of requirement 1 is a condition to put to Jordan. |
| **TOOL-001** | The count of requirements did not pass at v16: 3 of 9 met (R-01 2 of 3, R-04 5 of 9, R-05 not met with 31 verbs never attempted). This … | Named on the card (and on FIRST LONG RUN), which runs the nine conditions. |
| **TOOL-003** | Petitions, lies, forgeries, defiance and charges are carried out but can never count as built out. | Named on the card. |
| **TOOL-007** | The pass conditions mostly do not measure their requirement's sentence, and the register that reports them runs nothing. | Named on the card. |
| TOOL-039 | The open condition of requirement 8 asks that every tie be between equal scores, which is not what the sentence asks. | The condition of requirement 8 is one the card lists for Jordan to reword. |
| TOOL-049 | Giving to a band records a gift and cedes a rung, and founding needs a remit change, so both are counted as not built out although … | It is the built-out count behind a requirement reading. |
| **TOOL-070** | The count behind "all verbs built out" is out of date and too low. | Named on the card. |
| TOOL-077 | How much of the dispatch counts (7, 10, 6) comes from the arm that also errands a sworn person home was never measured, so the one met … | It asks whether the one met governance line rests on a side effect. |
| **TOOL-099** | R-08.a has no instrument for tied choice scores, the 55-setting sweeps were never run, and GO step 9 is owed. | Named on the card. |
| **TOOL-109** | R-03.a reads "yes" on three tests whose support is narrower than its wording; whether anything in the realm makes an overdue Date is … | Named on the card. |

### SEASON TIDY (86)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TIDY-001 | The world build names factions literally (exactly three duchies, and a branch that skips the holder Schoenland instead of reading the … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-002 | The central files and functions keep growing (world_q.py from 8,758 to 12,516 lines; build_realm, witness, matter and _opening_set … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-005 | The event log accepts a second event with the same id and setdefault keeps the first. The act store beside it refuses a duplicate. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-006 | A hold over a place is read by two readers written for offices. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-007 | About 0.9 thousand lines of game code were judged safely removable (ceiling 3 thousand of 55.7 thousand); 41% of lines are comments, … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-009 | write_optional still lists speak, so a hand-built empty speech is still announced (removing it breaks about 20 tests), and the stamp's … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-010 | The function that counts days between two places returns 0 for two empty ids and None for an id that is not a settlement, so a caller … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-014 | Code with no caller in the game is still present (engine/reference/degree-sweep, the piety track in conviction.py, fieldwork knots.py, … | Code with no game caller; delete it, noting knots.py sits near held threadwork. |
| TIDY-015 | All but one of the 24 fold settings for proceedings (heard, witness, accuser, legitimacy, strife ease and others) are read by nothing … | Unread proceeding settings in data/fixtures.py are deleted as dead dials. |
| TIDY-018 | A write made through a closure skips the no-change check that the Change path applies. The docstring records it. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-019 | The obstacle terms branch on referent_class against named classes, which may be a special case written in code; the audit judged it a … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-020 | Change history, ruling provenance and experiment logs are written into code, settings, tests, CI files and the verb table, so the live … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-021 | Type annotations in the season loop name types that are never imported (383 undefined-name findings) and use two dialects, so effect … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-022 | Unused imports and variables remain in the loop, decision/, harness and mass-battle oracle scripts, and decision/ has untyped fx … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-023 | Several files mix several domains or cannot be understood from their head: the two effects files (three domains each), rosters.py, … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-027 | Closed sets of game facts (BENCH, SEAT_BODY, RESIDENTS, the hearing sets) live in the module registrar with a mirror in rosters.yaml, … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-030 | A module-level list (CORPUS_DEFECTS) grows on every repeated build_realm call when the corpus has a defect, beside a second kind of … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-032 | The resolver name d_sigma is typed as a literal at four sites beside its constant, so one typo reads as a refusal. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-033 | The most important registries are read with no encoding given, so decoding depends on the machine locale. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-034 | The data loaders are hard to learn and partly unproved: a row shape can only be read from a loader of over 100 lines with a … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-035 | Stage tuples are read by position number and a tagged union in the sitting inputs is told apart by width, so a new stage kind could … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-036 | About 90 underscore-private names are imported across modules, so a reader cannot tell the contract from an accident. Rows AUD-L01a-02 … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-037 | The write gate compares only the entity fields a Change names. A write that also changes an unnamed field is neither refused nor … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-038 | _in_parallel_map is set true and false by hand with no try/finally in three steps. A raise currently ends the season, so this is … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-039 | The four draw-count checks are bare asserts, which python -O removes. | The social contest module the season loop runs; no card owns these lines. |
| TIDY-040 | The attribute step 3.0 is typed four times with no dials row, so a tune can miss sites. The cited sc2/engine.py does not exist. | The social contest module the season loop runs; no card owns these lines. |
| TIDY-042 | 2.0 * sigma_level(...) sets how much a seat modifier adds to power, with no setting row. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-043 | "The sovereign's faction" is derived two ways: from the static seat rows, and live from realm-rung seats in civil_war. They can part … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-044 | "Office" is still typed inline beside _TITLE_CLASS, and army window kinds and role names are hand-listed in loaders, so a new member … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-045 | A goal object kind that is rostered but has no branch is accepted unchecked. Only orientation does that today, on purpose. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-046 | An empty geography file becomes {} and fails later as a bare KeyError; nothing checks its shape, and the matrix loader indexes … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-049 | live_channels says arm names are data and then compares literals; tenure kind "hold" is bare in many places beside named constants. An … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-050 | Tenure and rung kinds are compared as bare strings (about 280 comparisons by a rough pattern), and HUNGER_KIND and SETTLEMENT_KIND … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-051 | loss // 1000 sits beside PER_MILLE, and a march with no target returns the placeholder rung "R" that the same file says was replaced. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-052 | Three predicates (release, dispatch, convene) still answer a bare bool while the others answer Answer, so the fold branches on the … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-053 | The generic write path still special-cases two cells by name, and the refusal table repeats the same three law texts twice, keyed on … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-054 | Tests patch names on the world_q module in about 74 lines across 43 files (rough count), so splitting that file would make some … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-059 | World.boot, World.manifest and check_roles are reached only by probes and tests. A Layer-1 row names the boot step, so removal needs a … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-060 | world_q has 73 TRACE.query lines (the audit counted 62), a fabricated home_of row in place_of, and comments about a runs/TRACE.txt … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-061 | SCAR_CRISIS = 3 in the old oracle repeats the engine's SCAR_CRISIS_AT; only two tests and the fieldwork oracle reach it. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-072 | The p_<slug> person id is spelled inline many times in the realm builder; there is no person_id_of. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-073 | The pursuit-weighted sum is still written in several places and the decider calls align_choice directly. The score_parts.py copy is … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-074 | The Success edge (floor - 0.5) / MARGIN_SCALE is written twice. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-075 | World-only and required stems are still two hand-typed sets (31 and 48 members, 28 in both). | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-076 | The loader still checks each setting against its roster with its own block. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-077 | Each loader keeps its own lazy cache. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-078 | Counts are typed into messages ("34 ids", "SEVEN forms"), both right today, and there is an f-string with no field. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-079 | There are now 15 copies of the "class name must be in the roster" check (audit: 10). | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-080 | The pointer branches of roster() each repeat the same resolve-or-refuse. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-081 | Load-time refusals use SystemExit, ValueError and Unspecified, and OWN_STATE_STEMS is re-typed as a literal set for its check. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-090 | _fold is 305 lines, resolve 216, _scar_witnesses 163; _fold's inner functions read variables bound later. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-091 | _eligible and _apply_write never use self yet are bound as driver methods. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-092 | Steps still poke private World attributes. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-093 | The loop reaches into private World members in many places, with no owner methods. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-094 | Several modules still set w.step and w.frozen by hand. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-095 | Comments and docstrings are still about 61% of gate.py, 55% of epistemic.py, 47% of world.py. A blocking check reads some comment tags. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-096 | The authority rules still live in gate.py (2,363 lines). | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-097 | _opening_set is now 746 lines. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-098 | Underscore names are still imported across decision modules (_AXIS_W, _AXES) and there is a public forwarder for _sample_order. The … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-099 | _held_at, CAPABILITY and EDGE are still imported through sigma by the other wrappers. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-100 | _load_verb_table is 707 lines. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-101 | Openers are still derived by reading effect source and imported by private name across the tree. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-102 | Unused and duplicate imports remain in the header; DETAIN_KIND now has test readers. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-103 | queries/cache.py imports seam wrappers inside functions to dodge a cycle. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-109 | The sigma wrapper still reaches about ten proceeding functions through the module object, not composition rows. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-111 | pool.py and edge.py still sit under seam/ and are imported late from below. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-112 | sides.py is still not a leaf of the loop (same move as L16-01). | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-113 | Citations of the architecture file by line number remain (about 136 lines in 48 files) and some are stale. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-114 | Very large files remain (sigma.py 3,226, boot/realm.py 2,719). | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-133 | The grouping loop of the story reader is unbounded as described. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-134 | The conclusion loop of the story reader is unbounded as described. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-135 | sworn_holdings no longer changes what forms because another path (B23.17) covers it; keep or cut was asked and not answered. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-137 | Who a person names as holder is worked out in two places. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-138 | The work verb has no existence clause, so a hand-built act naming a rung passes and is refused at the write. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-140 | Some state is stored and never read (Rung.yield, Proposition.support, Act.reads, Rung dates, sites and records, Scene.decided), so it … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-141 | How deep a contest may nest has no default and is taken from the caller as an assumption. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-143 | The Church is a role no other faction can take, and six instrument files import one another in a ring. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-144 | Whether a setting is a member of its roster or in range is checked again at a dozen or more read sites instead of once at load. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-146 | The write gate window object records four fields, and its docstring says mint checks them, which is not true of the fields. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-147 | Conventions differ from place to place with no observed defect: module constants and caches in the engine and seam, and what an … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-148 | A roster member exists that no cell can use and no class implements, and a message cites a state that is false. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-149 | The same logic is kept more than once in world_q.py: the set of occasion terms in three places held together by a run-time refusal, … | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-150 | A three-setting argument bundle is passed by hand at eight call sites. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-151 | About 850 lines of strife readers used only by a harness study and one stamp sit in world_q.py, which the Godot port must carry. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TIDY-154 | The claim that one owner holds every path is false for 3 of 18 registries, so moving a path would break them silently. | Season code no card owns as a whole, settled by editing the owner or deleting. |
| TOOL-021 | Verb rows' emits lists lack kinds their effects write (31 verb and kind pairs at seed 0, for example oblige to scar.taken), so what … | The incomplete emits lists are in verb_table.yaml, season data no card owns as a whole. |

### BATTLE TIDY (34)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TIDY-003 | build_army pops the keys it knows and never looks at what is left, so a mistyped key (the audit used tropps_typo) builds a default … | Battle or duel code outside any battle card's functions. |
| TIDY-004 | A KeyError or TypeError inside an army command is turned into an ordinary refusal; fielded returns None on any ValueError; volley … | Battle or duel code outside any battle card's functions. |
| TIDY-008 | Some mass battle code still reasons by grid column or label after positions became continuous (the file ledger, uneven opening when … | Battle or duel code outside any battle card's functions. |
| TIDY-011 | INTENT_DEFENSE_D is defined and exported and read by no code line. | Battle or duel code outside any battle card's functions. |
| TIDY-012 | _UNIT_POWER is written twice as literals, so a tune to one copy has no effect on the other. | Battle or duel code outside any battle card's functions. |
| TIDY-013 | hierarchy/units.py still has 34 getattr or hasattr lines and order trigger kinds are loose strings, so shape drift can hide missing … | Battle or duel code outside any battle card's functions. |
| TIDY-016 | A combatant object with no tradition attribute may use every ability; the code calls this case a test stub. | Battle or duel code outside any battle card's functions. |
| TIDY-024 | Further functions are too long to read or test in parts: the duel engagement (469 lines, blow sequence repeated four times), … | Battle or duel code outside any battle card's functions. |
| TIDY-025 | Combat functions take up to 18 positional arguments and six social obstacle functions take eight, which invites transposed arguments. | Battle or duel code outside any battle card's functions. |
| TIDY-026 | Naming and layout make code hard to read: run_battle(unit_a, unit_b) takes armies, naming varies between data loaders and the matrix … | Battle or duel code outside any battle card's functions. |
| TIDY-028 | Army composition tables and muster numbers are literals in Python and not in a data file. | Battle or duel code outside any battle card's functions. |
| TIDY-029 | The combat config dictionary takes three optional keys from a second source. | Battle or duel code outside any battle card's functions. |
| TIDY-041 | Grab weights and the defence-mode coefficients are literals inside functions, which the constants exporter does not collect, so the … | Battle or duel code outside any battle card's functions. |
| TIDY-056 | The equipment package (265 lines) is used for little beyond loadout_for and the armour tiers, and its docstring says resolution does … | Battle or duel code outside any battle card's functions. |
| TIDY-057 | Tradition set/mode fields are read by nothing, fight_round accepts deciders that no round consults (its docstring now says so), and … | Battle or duel code outside any battle card's functions. |
| TIDY-058 | Two scene loops remain; wrapper.fight is used only by the workbench and tests. | Battle or duel code outside any battle card's functions. |
| TIDY-062 | calibrate_generics.py and narrate.py (510 lines) have no importer; state_graph.py points at a proposal file that does not exist. | Battle or duel code outside any battle card's functions. |
| TIDY-063 | Two ungated legacy entries stay in EXPECTED, and comments cite a byte-exact test file that does not exist. | Battle or duel code outside any battle card's functions. |
| TIDY-069 | Battle step constants sit at module scope in orchestration, 45.0 is retyped where geometry owns the arc, and the tick cap 18 is typed … | Battle or duel code outside any battle card's functions. |
| TIDY-070 | ANCHOR_MAP is identical in bat.py and the workbench trace.py; tests/sim/gauge_mb.py has a third, larger copy. | Battle or duel code outside any battle card's functions. |
| TIDY-082 | _engaged_cols still has a twin expression in update_stamina; replacing it saves about one line and costs a call. | Battle or duel code outside any battle card's functions. |
| TIDY-104 | Star imports and very long __all__ lists remain. | Battle or duel code outside any battle card's functions. |
| TIDY-105 | Order triggers are a list of prefixes, re-split on each check. | Battle or duel code outside any battle card's functions. |
| TIDY-106 | The battle_loop and orchestration cycle remains, declared and held by a test. | Battle or duel code outside any battle card's functions. |
| TIDY-107 | The troop-file validators (roughly 300 lines) still ship in the runtime module. | Battle or duel code outside any battle card's functions. |
| TIDY-108 | check still defaults combat_weapons by reading the combat export, and the exporter does not pass it. | Battle or duel code outside any battle card's functions. |
| TIDY-145 | Closed sets in personal combat are named constants in places and bare strings elsewhere, so a misspelled value falls through without … | Battle or duel code outside any battle card's functions. |
| TIDY-152 | The mass-battle variant module departs from the Layer-1 specification; its own docstring declares the departure. | Battle or duel code outside any battle card's functions. |
| **TOOL-005** | The mass-battle workbench, the one tool for looking at a battle, adds a stale path to sys.path and does not start … | Named on the card. |
| TOOL-036 | Landing 1 (count strain by hand off live fields, no game code) is not done. | The hand strain count is a battle instrument in systems/mass_battle. |
| TOOL-052 | The regression test for per-subunit morale runs in no gate; it is the hand-run instrument for open defects. | A hand-run battle instrument under systems/mass_battle. |
| TOOL-096 | The battle instruments can read the wrong game: check_linear and the matchup tests fight one bout, where 0 of 400 even fields are … | Battle instruments and the battle workbench. |
| TOOL-097 | Retreat and shock instruments cannot attribute results: the envelopment-shock roll is an unkeyed battle-stream draw with no … | Battle instruments and the battle workbench. |
| TOOL-102 | The workbench applies the deployment column of ANCHOR_MAP whichever side holds the shape, so asymmetric formation results in it may be … | Battle instruments and the battle workbench. |

### TOOLS (94)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TIDY-017 | Five exported constants are used by nothing and the port would copy them (SCAR_DESTABILISE, SCAR_SEASON_CAP_THREAD, … | Unused constants that the exporter would hand to the port. |
| TIDY-047 | The validator lists ledger files itself three ways, with a current-folder-relative glob, although ci_common owns the list. | Tool or test-file upkeep the card carries. |
| TIDY-048 | The game-constants exporter still carries hand-copied values 5 and 1.5 and opens JSON without closing it. Both values match their … | Tool or test-file upkeep the card carries. |
| TIDY-055 | The dice skill still codes its own die faces, mu and sigma and rolls on the global random instead of the engine owner. The stale 6/7/8 … | Tool or test-file upkeep the card carries. |
| TIDY-064 | The pending_tenth sentinel is still exported as null; the empty unimplemented block the audit also named is gone. A test pins the … | Tool or test-file upkeep the card carries. |
| TIDY-065 | pathres.py still carries its scan and pipeline code (file is 639 lines) with no importer. A person may run it by hand. | Tool or test-file upkeep the card carries. |
| TIDY-066 | Unused Path import (confirmed by ruff), a __getattr__ that only raises, and _REPO alias remain. | Tool or test-file upkeep the card carries. |
| TIDY-067 | ripple_audit.py and workbench.py (1,176 lines) remain with no CI caller. The skill file cites tests/valoria/test_ripple_audit.py and … | Tool or test-file upkeep the card carries. |
| TIDY-068 | reverse_pair_symmetry.py says test_gauge_invariants.py reads it; that test does not exist. Whether anyone runs it by hand is not … | Tool or test-file upkeep the card carries. |
| TIDY-071 | pair_profile defaults to a literal 200 although CONTROL_SHUFFLES = 200 is defined just below it. | Tool or test-file upkeep the card carries. |
| TIDY-083 | The restructure-ledger regex and prefix logic are re-implemented beside pathres. | Tool or test-file upkeep the card carries. |
| TIDY-084 | Two more copies of that regex. | Tool or test-file upkeep the card carries. |
| TIDY-085 | Each of the eleven exporters hand-writes its own --check body; some read with no encoding. | Tool or test-file upkeep the card carries. |
| TIDY-086 | quantity_registry parses names_index.yaml itself and swallows errors. | Tool or test-file upkeep the card carries. |
| TIDY-087 | No shared run_season; SeasonDriver( appears about 31 times outside probes.py. | Tool or test-file upkeep the card carries. |
| TIDY-089 | Tests still write resolve-then-witness by hand instead of calling scenarios.step. | Tool or test-file upkeep the card carries. |
| TIDY-110 | One gate imports another for get_all_repo_files. | Tool or test-file upkeep the card carries. |
| TIDY-115 | About 213 of 398 season test files import helpers from other test files, so one cannot be renamed or retired alone. | Tool or test-file upkeep the card carries. |
| TIDY-116 | The same defect seen from the helper side: _gov_fixtures.py is 81 lines and under-used. | Tool or test-file upkeep the card carries. |
| TIDY-117 | The same defect seen from test_u7_remit.py (1,464 lines), which still serves as a library. | Tool or test-file upkeep the card carries. |
| TIDY-118 | _spy, _chooser and _holds_on are still defined in several files each. | Tool or test-file upkeep the card carries. |
| TIDY-119 | _kinds is defined in 19 files, _fold in 33, _recording in 6 (by name; not every body was compared). | Tool or test-file upkeep the card carries. |
| TIDY-120 | The "grain does not spoil" patch is still copied across test files through a private roster dict. | Tool or test-file upkeep the card carries. |
| TIDY-121 | plant_band still lives in a test file and also sets the outlay. | Tool or test-file upkeep the card carries. |
| TIDY-122 | The loaded-files probe is repeated in five module tests; _fresh_process.py says three use it, and eight import it. | Tool or test-file upkeep the card carries. |
| TIDY-123 | The same settings dict is patched twice under two names. | Tool or test-file upkeep the card carries. |
| TIDY-124 | The test still narrates history and asserts a count that the line above already forces. | Tool or test-file upkeep the card carries. |
| TIDY-125 | Half fixed: the unused hash pin is gone, and _RETEST_TICKS is still defined and never read. | Tool or test-file upkeep the card carries. |
| TIDY-126 | Unused imports and locals remain in season tests (ruff: 213 in the folder). | Tool or test-file upkeep the card carries. |
| TIDY-127 | test_season_shape.py still repeats a block of imports. | Tool or test-file upkeep the card carries. |
| TIDY-128 | Unused sibling-test imports remain. | Tool or test-file upkeep the card carries. |
| TIDY-129 | Five identical field_path fixtures. | Tool or test-file upkeep the card carries. |
| TIDY-130 | The same five, plus two imports of the fixture from another test file and a hand-rolled toggle. | Tool or test-file upkeep the card carries. |
| TIDY-131 | Unused imports remain (ruff: 42 in tests/sim, 40 in tests/valoria). | Tool or test-file upkeep the card carries. |
| TIDY-136 | Dead code and stale text remain from the cleanup: need_terms and need_display have no caller and several tools and comments were not … | Dead code and stale text in harness and tools. |
| TIDY-142 | No linter or type checker runs on the game code, and few functions there are annotated. | A linter over the game code is a CI and tooling matter. |
| TIDY-153 | About 3 MB of tracked JSON has no declared reader but the other repository. | Exported JSON with no local reader belongs to the export for Godot. |
| TOOL-002 | The valley scenario is lost under the automatic policy and its pass condition still reads yes. | The valley harness passes on a lost scenario and its test must be repaired or deleted. |
| **TOOL-004** | oracle_pins.json holds 73 whole numbers of 2^53 or more, which Godot reads as different values. | Named on the card. |
| **TOOL-008** | The port export holds the venue fragments and not venues.yaml, which they amend, so the Godot side would get half the venues. | Named on the card. |
| **TOOL-010** | A save digests the fixtures only, not the rosters or the verb table, so an old save loads silently under new rules, a renamed verb … | Named on the card. |
| TOOL-011 | CI neither sets nor varies PYTHONHASHSEED while roster() defaults to a frozenset, so order-dependent nondeterminism can pass every … | A tool or CI repair that the card carries. |
| TOOL-012 | Smaller tool drift: helper scans left in pathres, a second YAML loader, the markdown-sweep hook still naming a Key-type registry, … | A tool or CI repair that the card carries. |
| TOOL-014 | The mass-battle target bands in tests/sim/gauge_mb.py gate nothing, so a balance regression merges unnoticed. | A tool or CI repair that the card carries. |
| TOOL-015 | The delta tool compares a committed file with itself unless the report is regenerated first and still prints a reassuring result; only … | A tool or CI repair that the card carries. |
| TOOL-018 | Run from another folder, the register-size check prints "Checked 0 files. All register sizes within limits." and exits 0 (reproduced … | A tool that reports success or loses the cause is repaired by the card. |
| TOOL-019 | The replay check catches every Exception and records only r4 = False, so the cause is lost. It errs in the safe direction. | A tool that reports success or loses the cause is repaired by the card. |
| TOOL-025 | Running the roster exporter with build would blank want and concerns for people with no aim and drop hand-written ages. | The roster exporter's build path is repaired under tools. |
| **TOOL-026** | Standing noes and claims held in the scene store are not saved, so a loaded game plays differently from an unbroken one. | Named on the card. |
| TOOL-027 | Python 3.11 and 3.13 gave different season-0 field outcomes, although the same seed must give the same game everywhere. | A difference between Python versions is a determinism fault in the build. |
| TOOL-028 | Authored cases do not play out and their gates were left red: NPC-088 never copies (0 of 2), NPC-087's beat never fires, three cases … | Authored cases and their red gates sit with the harness instruments. |
| TOOL-029 | Proof that a clean-up preserves behaviour is weak: 11 of 13 seeded pins failed, CI skips all 13, and the milestone instrument never … | The milestone instrument and pins are tool work. |
| TOOL-033 | Renaming a test suite makes the suite marker select nothing, with no error, so a lane run can pass while testing nothing. | The lane picker and suite markers are repaired under tools. |
| TOOL-034 | The lane picker chooses test files by name and misses tests that do reach the season loop, so a lane run can miss a break. | The lane picker and suite markers are repaired under tools. |
| TOOL-041 | decision_spread.read_persons and other readers call World._rehome, which writes, so a read-only instrument can change the world it … | A harness or exporter repair the card carries. |
| TOOL-042 | The aperture instrument's graded column reads zero and it can undercount losing-side grudges; half of its pass condition was never run. | A harness or exporter repair the card carries. |
| TOOL-043 | The storybar instrument still prints that an era turning cannot be counted (n/a), although eras have been built since. | A harness or exporter repair the card carries. |
| TOOL-044 | The field scenario's builder holds illness, ageing and mending at their controls, because with spells on play_surface and field_scene … | A harness or exporter repair the card carries. |
| TOOL-045 | Instruments count any war.declared as a war, although since WAR/1 a head with no soldiers only calls for one. | A harness or exporter repair the card carries. |
| TOOL-046 | tools/export_season_registries.py has no argument parser, so any argument but --check, including --help, overwrites the generated file. | A harness or exporter repair the card carries. |
| TOOL-047 | The strife instrument marks the move for a leader dying a natural death as having no route, on the ground that the age and illness … | A harness or exporter repair the card carries. |
| TOOL-051 | The first harness command a reader copies fails, and 31 mentions of a PLAN.md that is gone remain. | Tool and harness upkeep. |
| TOOL-053 | Tests and tools depend on editing sys.path: the combat oracle and sim directories are imported that way (one relative to the working … | Tool and harness upkeep. |
| TOOL-054 | Small tool faults: a vestigial filename heuristic in the fabrication check and an invalid escape sequence that a future Python will … | Tool and harness upkeep. |
| TOOL-055 | The design corpus the vector audit reads is mostly unratified proposals. | Tool and harness upkeep. |
| TOOL-056 | Test docstrings cite plan files and documents that do not exist, including retired workplans (9 of 21 cited paths are missing). | Test-file upkeep that outlives the thinning. |
| TOOL-057 | Test headers, failure messages and counts are stale: headers describe far less than the files hold, messages point at orchestration.py … | Test-file upkeep that outlives the thinning. |
| TOOL-058 | Test names mislead or cannot be decoded: a cr_24 spelling that a pattern misses, 542 names with work-item prefixes, a gated-off test … | Test-file upkeep that outlives the thinning. |
| TOOL-059 | Test files and bodies are too large or dense to work with: test_season_shape.py (10,579 lines, no stated subject), … | Test-file upkeep that outlives the thinning. |
| TOOL-061 | Hash pins have a second home outside the goldens file. | Test-file upkeep that outlives the thinning. |
| TOOL-063 | In aperture, a mistyped seasons or seed argument silently becomes 1 season or seed 0, so a run can measure something other than what … | Silent-failure repair in a harness or tool. |
| TOOL-064 | Probe f1 calls a proposition immutable on any exception at all, so an unrelated error would pass the check. | Silent-failure repair in a harness or tool. |
| TOOL-065 | A validator listed in the local runner but missing from disk is skipped without a word. | Silent-failure repair in a harness or tool. |
| TOOL-066 | A malformed line in an active editorial ledger is dropped with no count or warning; the archive branch warns. | Silent-failure repair in a harness or tool. |
| TOOL-067 | Four loaders return an empty result on a missing or broken file, so an audit can report "nothing found" after reading nothing. | Silent-failure repair in a harness or tool. |
| TOOL-068 | read_file returns None on any error, which callers read as "file not there"; the vacuous-assertion check likewise swallows errors and … | Silent-failure repair in a harness or tool. |
| TOOL-075 | Fight digests from this container differ from GitHub's even on old main, so the golden-modes check cannot be judged here. | An instrument that cannot judge or see its subject. |
| TOOL-076 | The instrument that counts how acts close cannot see most closes (no game behaviour reads it). | An instrument that cannot judge or see its subject. |
| TOOL-078 | A guard's capture cites the failed fight, so the attendance instrument counts the capture against the fight. | The attendance instrument miscounts a capture. |
| TOOL-080 | The arc stress test counts one act as an arc and there is no realm line for conviction moving, so arcs cannot be measured. | The arc stress instrument cannot measure arcs. |
| TOOL-083 | CI lines for the kernel-vector and oracle-pin export checks were never added, so the port's reference vectors are not gated. | CI export checks and a strife instrument are tool work. |
| TOOL-084 | The strife instrument counts a strand as dropped only when concluded, while play also drops it when lapsed. | CI export checks and a strife instrument are tool work. |
| TOOL-086 | Story counts read zero for famine, succession and verdict with no planted control, so those zeros are untested. | An instrument repair on a planted positive or deletion. |
| TOOL-087 | Two instruments disagree: the null-scene reading still counts the world's building and labels a lost roll as neither. | An instrument repair on a planted positive or deletion. |
| TOOL-095 | The corpus run takes about an hour, eight cases that have setup and no prehistory still end the whole run if their build is refused, … | The corpus run is a harness instrument. |
| TOOL-100 | The oracle pin check showed 76 values that had drifted on main, and the season pins at seed 2 with the arm off are unrecorded, so the … | The oracle pin export for the port. |
| TOOL-103 | Stories are counted three different ways (chronicle chains, strife strands, B36.14 shapes) although one owner was asked for. | An instrument or CI item the card carries or deletes. |
| TOOL-105 | The "own-line" figure (3.0 percent against 2.6 percent) has no code owner or instrument. | An instrument or CI item the card carries or deletes. |
| TOOL-106 | Five CI items were deferred because no workflow was edited without Jordan's word: a generation-consistency check still runs, … | An instrument or CI item the card carries or deletes. |
| TOOL-107 | Some balance readings were never taken: dose grids, re-selection of shipped pinned values and the leaving-the-field checks. | An instrument or CI item the card carries or deletes. |
| TOOL-108 | The temperature measure held a fixed two-verb set, so it tunes randomness without seeing what is chosen between. | An instrument or CI item the card carries or deletes. |
| TOOL-110 | The "2-of-3 field line" reading asked for at a close was never shown (the other readings in the same line are fixed or recorded). | An instrument or CI item the card carries or deletes. |
| TOOL-111 | The case overlay cannot bind a restated need to a clock or an ending, and a case world cannot seat a crowd, so some arcs cannot be … | The case overlay is harness work, though its cohort seating touches boot/realm.py. |
| TOOL-113 | A root ledger exempts live constants from the fabrication check on provenance that nobody can open. | The verification ledger belongs to the fabrication check. |

### RECORDS (34)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-001 | The blocking citation validator, run on the IN ledger, reports violations on main (rows citing as a basis rows whose status is ruled). | A ledger, evidence or time-model record the card settles. |
| REC-002 | The code audit's final report (AUDIT_v2.md), its meta-analysis and its challenge were never committed; only the 12 critic files are on … | A ledger, evidence or time-model record the card settles. |
| REC-003 | The seven 'say if wrong' choices in part 12 of the time model are not rulings, and the built game follows the plan where they differ … | A ledger, evidence or time-model record the card settles. |
| REC-004 | The corrected nine-requirements evaluation, the names of the 78 failing season tests and both audit findings exist only on a private … | A ledger, evidence or time-model record the card settles. |
| REC-006 | Movement audit landing 0 (retire the old multi-unit envelopment plan) is not done. | A stale or missing document the card corrects. |
| REC-007 | The architecture text disagrees with itself: holonic section 25.1 says three licensed clocks are exhaustive, and the card draw added … | A stale or missing document the card corrects. |
| REC-008 | registers/handoffs/HANDOFF_MB.md is out of date in four places (army verbs withheld; ED-MB-0167 to build; two red tests; a levy line … | A stale or missing document the card corrects. |
| REC-009 | Two old evidence directories are still in the tree although one was to be deleted, neither has its exception written in CLAUDE.md, and … | A stale or missing document the card corrects. |
| REC-010 | Code and proposals cite proposals/2026-12-23-season-time-model.md, which is not on main; only its parts 2 to 12 are, and the first … | A stale or missing document the card corrects. |
| REC-012 | The in_loop flags in the register's scale notes are stale or false, and nothing reads them. | A register, comment or document that says the wrong thing. |
| REC-013 | Hole register row H-340 still says a grudge makes forgiving rank near last, although the forgive row's liking sign is now 0; a builder … | A register, comment or document that says the wrong thing. |
| REC-014 | The settlement_layer contract row says it has no sim module although modules/settlements holds ten live roles. | A register, comment or document that says the wrong thing. |
| REC-015 | The header of the gate registry says nothing in it is about the game while several rows are marked as game. | A register, comment or document that says the wrong thing. |
| REC-016 | README.md still points to a deprecated folder that does not exist. | A register, comment or document that says the wrong thing. |
| REC-017 | The ledger row for pardoning a computed sentence still reads open and waiting for Jordan, although a later ruling lifted the hold on … | A register, comment or document that says the wrong thing. |
| REC-018 | Docstrings, comments and headers in game code and exporters state things that are no longer true: a test file that does not exist and … | A register, comment or document that says the wrong thing. |
| REC-019 | Tool, CI, registry and reference texts are wrong or out of date: comments claim pins by deleted tests, a registry row says eight … | A register, comment or document that says the wrong thing. |
| REC-020 | The hole register (2.0 MB, about half citation text) is read only by the corpus grader. | A register, comment or document that says the wrong thing. |
| REC-023 | The list of feedback loops is not complete and nothing can say how incomplete. | A register, note or display-string record. |
| REC-024 | The verb_table.yaml notes still say a resolution must be held, although hearing of it is now enough. | A register, note or display-string record. |
| REC-025 | A hole register row still says nobody tries repair, which is possibly out of date. | A register, note or display-string record. |
| REC-027 | Architecture text still names things the code deleted (entrenchment, the competence input to AX-7, the gathering exception), so a … | A register, note or display-string record. |
| REC-028 | About 50 paths in the mechanics index are dead and the quantity vocabulary check fails in report-only mode. | A register, note or display-string record. |
| REC-029 | Comments and notes are stale or contradict the code in many places, among them venues.yaml (timber yield and first workshop), … | A register, note or display-string record. |
| REC-031 | One hole row has only two sweep points and another none, short of the three-point rule. | A register, note or display-string record. |
| REC-032 | About 314 display strings, the case setups and many shipped values from #696 to #716 were drafted for Jordan's correction and no … | A register, note or display-string record. |
| REC-036 | The date of the conquest conflicts: 122 years before Solmund in early lore and about 50 after in canon. | A canon-record, archive or docstring matter. |
| REC-037 | Jordan's wiki export is wanted as the root source of the world; the site refused automated reading and that is not to be worked around. | A canon-record, archive or docstring matter. |
| REC-038 | The IN ledger archive was at 236,300 of 250,000 tokens, so the next trim will hit the cap unless the uncapped dated fragments are used. | A canon-record, archive or docstring matter. |
| REC-039 | Small drift: belief_denies still filters faded claims by hand, the tenure_extent docstring is stale, and several successions notes are … | A canon-record, archive or docstring matter. |
| REC-040 | Single items from the unadopted 24 December plan have not been checked against code: salt work is buildable but not done; the screen … | The unchecked items are each given to the card that owns them or closed. |
| REC-041 | Work orders from the governance stress test have no record of being done: B1 and B2 (who fills an emptied seat), C1 (relief read by … | Work orders with no record of being done are a record to close or carry. |
| TIDY-031 | Docstrings and canonical tags cite the retired params/core.md, and the stale string is copied into a typed artifact. | Docstrings and a typed artifact cite a retired file. |
| TOOL-093 | Four points in the architecture amendment were read from code and marked as the builder's, not ruled: a claim's day is held in the … | Four unratified points in the architecture text are a record to settle. |

## 2. Left out, each with its reason

### Not in v19: real, left out, and carried by name by LAST WORD (3)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-026 | The valoria-game repository still owes a preamble clause. | The preamble owed in the other repository goes with the port. |
| REC-035 | Almud's Thread Sensitivity is 28 in npc_registry.yaml and 0 in canon/03. | Thread Sensitivity is threadwork, held. |
| TOOL-092 | The port decision already rules the hash fallback (BLAKE2b or SHA-256, step 4, not to be reopened), but no card in the plan owns it: … | The hash fallback belongs to the port, which waits on the count. |

### Dropped: recorded as fixed (5)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| REC-022 | The deleted modules/settlements/exposure.py had no row in the restructure ledger. | The restructure-ledger row arrived with merge 303638db5. |
| TIDY-132 | For the game path this is fixed: a drawn Tension's goals now ride the world's own settings, and boot/realm.py no longer plants them. … | The row records it fixed for the game path: drawn goals ride the world's own settings. |
| TOOL-071 | Two tests were red: the larger side losing more often by seed, and a lost army costing the home cohorts their bodies. | Both tests passed when run; the fixing commit was not traced. |
| TOOL-072 | The main requirements instrument (corpus_run) stopped on one authored case. | Fixed as recorded by #904. |
| TOOL-073 | The mass-battle contact table is stale, so the export check for it fails and battle numbers may be off. | export_mb_contact.py --check passes on 303638db5. |

### Dropped: closed as false by a run (1)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TOOL-035 | A failed founding or an ignored decree still counts as a clean execution when the game counts built-out acts. | Closed as false: failed acts do not count as built. |

### Dropped: asks for a check on the repository's own process, which CLAUDE.md §0.1 pt 5 forbids (2)

| row | what is wrong, in short | what happens to it |
|---|---|---|
| TOOL-081 | The test that bars self-scheduling checks only part of the deny list, so a ruled setting can drift unseen. | It asks for fuller coverage by a test that guards the agent's own deny list. |
| TOOL-082 | The harness subscribed a session to pull request activity, which CLAUDE.md section 11 bars and the deny list does not cover on that … | It concerns which deny entry should stop a session subscribing to pull requests. |

## 3. The items of `issues/carried.md`

That file is not a table of row ids. Its section 3 lists cards of workplan v17 that were not built, its section 4
items carried by the lanes, and its section 5 rows that were already recorded as fixed or overtaken when the state
was collected. Each item is listed once, by the label the file gives it.

### Given to a card, or left out of v19 (117)

| item | where it goes | why, or what happens |
|---|---|---|
| PINS | SECOND READING | Stored results are re-recorded at the wave points, starting with this card's page. |
| READ-1 | SECOND READING | The wave-0 readings are taken again here. |
| READ-2 | THE NINE | The nine are read again. |
| the final reading (read the nine) | THE NINE | The card runs the nine conditions. |
| ADJOURN (M.B4) | COURT | The card calls a court on a named day for a waiting matter. |
| COURTS/2 rest | COURT | Presence at the court is in the card. |
| COURTS/3 | COURT | The sitting is in the card. |
| COURTS/4 | COURT | A sentence that fits its charge is in the card. |
| CRT-2 | COURT | Carried by the card. |
| SIG-1 | COURT | Placed here on the plan's hint, though a later source describes it as signature places. |
| NEWS/6 | INQUIRY | A lie can be about who did a deed. |
| CHOOSE/2 | OFFERS | A refusal is remembered into the next season. |
| WAR/3 sieges | SWITCHES | Besieging is written and off; SWITCHES turns it on once towns defend themselves. Siege engines and the like stay out of v19. |
| WAR/4 a march needs men | TOWN WALLS | Nobody without men is offered a march. |
| ARMY/4 | ARMIES | Each power starts with the army written for it. |
| GOODS/3 a teacher's skill | not in v19 | Dropped by the 26 December list; lessons must first matter (ARGUMENT). |
| GOODS/4 craft (#909) | MATERIALS | Closed with pull request 909: the making act turned counted ore into arms, and Jordan's ruling removes the counting; a smithy offers arms where its territory has iron. |
| PROMPTS/4 (#863) | not in v19 | Tried, with no effect, and by the approval of 25 December nothing inert ships; nothing replaced it. |
| PROMPTS/7a (#863) | not in v19 | Tried, with no effect, and by the approval of 25 December nothing inert ships; nothing replaced it. |
| OFFER/3 concealing half | OFFERS | The card settles what is offered and folded away. |
| ORD-1 | ORDERS | Was the order obeyed: an order's record carries its kind. |
| COH-1 | not in v19 | Sides for the crowds broke 20 to 45 tests when tried; it needs its own design. |
| SEA-1 | not in v19 | Nothing acted through the magistrate's seat in two seasons; dropped by its own rule. |
| DEC-4 | SITES | The card adds paper_to and the envoy's sealed instruction. |
| CLM-3 | INQUIRY, after HELD PAPERS (part 9, proposed) | INQUIRY builds the finding and, with part 9, writes the clue rows. It stopped under v17 because nobody is offered research on a paper nobody holds, which HELD PAPERS removes. |
| SPR-1 | TORN GROUND | Torn ground spreads. |
| KNW-1 | not in v19 | Known by standing: not built, and no card turns on it. |
| GRADES | WANTS | Placed on the plan's hint. |
| HARDSHIP/2 | LONG PLAY | The reading of how often hardship begins and ends. |
| RUN-1 | FIRST LONG RUN | A first long reading of the act mix is what the card takes. |
| RUN-3 | LONG PLAY | The long run again with the eight readings. |
| ED-IN-0351 (combat input faculty design held) | not in v19 | Held with duel styles and schools. |
| ED-IN-0403 (attributes for every person) | RECORDS | The row reads resolved yet is still flagged for Jordan, so its flag is to be answered or closed. |
| ED-IN-0405 (its second call) | RECORDS | Traced and answered or closed. |
| ED-MB-0103 (army ration units; reserve split) | SUPPLY | The card replaces field provisioning with eating from the lord's stores; the reserve split is not covered. |
| ED-MB-0166 (movement questions) | FRONT | The card rebuilds how a unit moves and turns. |
| ED-PC-0064 (length of a duel) | DUELS | Read with the card. |
| ED-SC-0056 (may a pardon lift a sentence) | RECORDS | The row is to be closed or confirmed against the later ruling. |
| ED-SE-0065 (remaining settlement calls) | RECORDS | Traced and answered or closed. |
| IN: check R3 is a one-seed boolean | THE NINE | It is how requirement 1 is read. |
| IN: ED-FA-0059 | ORDERS | Consequences for not obeying. |
| IN: H-1422 | SWITCHES | The refusal switch the hole row warns about is settled there. |
| IN: 29 season reds from #671 | TESTS | The card names each failure on main. |
| IN: choice temperature draft | TESTS | The red tests around it are named by the card. |
| IN: faction heads' remit and the widow regent (ED-IN-0357) | SUCCESSION | The card owns the widow regent's office and title; the heads' remit is not named. |
| FA: B43 remainder | RECORDS | The row does not say what remains; traced and closed or given a card. |
| FA: B21 acceptance not met (R-04.a, R-04.c2) | THE NINE | These are requirement conditions. |
| FA: foreign faction seats and Schoenland demand (ED-IN-0298) | not in v19 | Content beyond the three envoy cards. |
| FA: insurgency and vassalage | not in v19 | The power that rises from unheld land (GD-3), and vassalage, are carried by name. |
| FI: six inquiry dials assumed (H-948 to H-955) | INQUIRY | The dials belong to the inquiry chain. |
| FI: inquiry endings unreachable at two seasons (H-497) | INQUIRY | The card takes an inquiry to an accusation. |
| FI: oblige floods the act mix (H-493) | FORMS | Same as CHO-026: binding oneself is narrowed and the way of the act is still not chosen. |
| FI: telling settings unshipped | SWITCHES | Shipped-off settings are settled there. |
| SC: the proceedings residue | RECORDS | Not described; traced and closed or given a card. |
| SC: calibration clause "no decider" | RESERVES | Commanders decide at a lull. |
| PC: three golden tests red on unarmed | TESTS | The card names red tests on main. |
| PC: arrest has no producer of a Person warrant | COURT | The card makes an absent convict wanted and lets an officer arrest. |
| PC: the duel's certain matchups | ARMS | The card remakes the duel sweep and its contact table. |
| PC: fight length against the yield roll (ED-PC-0064) | DUELS | Read with the card. |
| PC: season reaches little of the combat engine | not in v19 | Listed item: duel styles, schools and choice of weapon. |
| MB: see the mass-battle rows (HANDOFF_MB partly stale, X-12) | RECORDS | The stale handoff is corrected by the card. |
| SE: B12c and B12a residue | RECORDS | Not described; traced and closed or given a card. |
| SE: works have no producer (A-P2) | BUILDING | A plan can be drawn in play. |
| SE: MW-11 nothing raises a body | WOUNDS | The body pass mends a step a season. |
| WR: constants bridge to the Godot repository is stale | TOOLS | The export for Godot is the card's. |
| WR: era and strife residue | RECORDS | Not described; traced and closed or given a card. |
| GO: the port gate | not in v19 | Listed item: the Godot client and port. |
| GO: the port is not scheduled | not in v19 | Listed item: the Godot client and port. |
| M1-053 adds to: ARMY/4 and WAR/3 (section 3) | ARMIES | Missing armies; a march needs men is TOWN WALLS'; besieging is SWITCHES'. |
| M2-018 adds to: ARMY/4 | RESERVES | Mainly that nothing ever commits a reserve. |
| P2-076 adds to: IN (section 4) | THE NINE | The one-seed check behind requirement 1. |
| P4-029 adds to: PC (section 4) | ARMS | Contact-table certainties go with the remade duel sweep. |
| E4-021 adds to: FI | INQUIRY | An inquiry never yields an accusation. |
| E4-024 adds to: FI | FORMS | Seat news flooding oblige, the same matter as H-493. |
| E3-064 adds to: FI | FORMS | H-493, the oblige flood. |
| E3-154 adds to: FI | INQUIRY | H-497, unreachable inquiry endings. |
| E3-162 adds to: FI | THE NINE | Built-out conditions read unmet (H-948). |
| E3-169 adds to: SE | WOUNDS | A body only falls; the card mends it. |
| E3-225 adds to: WR | not in v19 | Listed item: threadwork design. |
| B1r-032 adds to: AUD-L03-02 | SEASON TIDY | Follows TIDY-097, the long options function. |
| B1r-065 adds to: AUD-L07a-05 | TOOLS | Follows TOOL-063, argument parsing in aperture. |
| B1r-078 adds to: AUD-L09a-10 | BATTLE TIDY | Follows TIDY-104, star imports. |
| B1r-083 adds to: AUD-L09a-10 | BATTLE TIDY | Follows TIDY-104, star imports. |
| B1r-137 adds to: AUD-L14c-12 | TOOLS | Follows TIDY-122, repeated test probe. |
| B1r-151 adds to: AUD-L14a-07 | TOOLS | Follows TIDY-115, tests importing tests. |
| B1r-162 adds to: AUD-L15a-08 | TOOLS | Follows TIDY-131, unused test imports. |
| M3-050 adds to: ORD-1 (section 3) | ORDERS | With ORD-1. |
| M3-079 adds to: OFFER/3 concealing half (section 3) | OFFERS | Conceal offered with nothing to hide. |
| P3-057 adds to: COH-1 (section 3) | not in v19 | With COH-1. |
| P4-060 adds to: ORD-1 (section 3) | ORDERS | With ORD-1. |
| P4-061 adds to: OFFER/3 concealing half (section 3) | OFFERS | Goes with the concealing half of OFFER/3. |
| P5-031 adds to: OFFER/3 concealing half (section 3) | OFFERS | Goes with the concealing half of OFFER/3. |
| M1-034 adds to: DEC-4 (section 3) | SITES | The missing paper_to effect of DEC-4. |
| M1-037 adds to: SIG-1 (section 3) | TORN GROUND | It concerns worn places and the spread, not courts. |
| P3-100 adds to: SEA-1 (section 3) | not in v19 | With SEA-1. |
| P4-075 adds to: DEC-4 (section 3) | SITES | Goes with DEC-4. |
| P4-095 adds to: PINS (section 3) | SECOND READING | Goes with PINS. |
| M1-060 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1 | RECORDS | A source note for six cards, each placed on its own line. |
| M2-037 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1 | RECORDS | A source note for six cards, each placed on its own line. |
| P1-060 adds to: FI | INQUIRY | An inquiry does not end. |
| P2-004 adds to: FI | INQUIRY | Investigation does not end in play. |
| P4-049 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1 | RECORDS | A source note for six cards, each placed on its own line. |
| P5-015 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1 | RECORDS | A source note for six cards, each placed on its own line. |
| B1-026 adds to: OFFER/3 concealing half | OFFERS | Goes with the concealing half of OFFER/3. |
| B1-028 adds to: PROMPTS/4, PROMPTS/7a (#863) | not in v19 | With PROMPTS/4 and 7a: tried with no effect; nothing overtook them. |
| B1-038 adds to: IN | THE NINE | The one-seed R3 check. |
| G2-007 adds to: CHOOSE/2 | OFFERS | With CHOOSE/2. |
| G2-018 adds to: ADJOURN (M.B4) | COURT | Goes with ADJOURN. |
| G2-052 adds to: OFFER/3 concealing half | OFFERS | Goes with the concealing half of OFFER/3. |
| E1-024 adds to: FI | INQUIRY | An inquiry never ends. |
| E1-051 adds to: FI | FORMS | The oblige flood with H-1596 remaining, as CHO-026. |
| E1-062 adds to: WR | not in v19 | Listed item: threadwork. |
| E1-063 adds to: GO | not in v19 | Listed item: the Godot client and port. |
| P5-085: overtaken in part by #926 and #933; refusals for want of lea | LEVY | Checked: a levy is still refused for want of leave; this is LEVY's row CRT-009. |
| P5-086: fixed for the readers (#899); the lattice caveat is in the h | RECORDS | Checked: the readers are fixed, but no register row names the three kinds of ruined ground; the row is written. |
| B1-086: summary of pull request 688; blocks built, F4 ruled, the nin | TESTS | Checked: of the nine old failures four tests in two files still fail; TESTS names them. |
| E1-045: Fixed: the fold_* settings are now all referenced. | SEASON TIDY | Checked and found wrong: 23 of the 24 fold settings are read by nothing; they are deleted. |

### Dropped: recorded as fixed (148)

These were recorded as such by the collection, from its sources; none was checked again in code for this plan.

| item | as recorded |
|---|---|
| INST-5 | Its commit is on main (merged as pull request 840); the collection's note that it was not done is corrected by RECORDS. |
| B1-030 adds to: PAR-1 | members_of came in with #926. |
| M2-022: Fixed by pull request 937: the battle tests turned red on pu | Fixed by pull request 937: the battle tests turned red on purpose and the goldens were re-recorded. |
| M2-065: Fixed: fit_term sets self-regard to 0 when seating oneself. | Fixed: fit_term sets self-regard to 0 when seating oneself. |
| M2-069: Fixed by pull requests 928 and 930 (ED-SC-0097). | Fixed by pull requests 928 and 930 (ED-SC-0097). |
| M2-074: Fixed at wave 5; the rebuild rule is in the exporter. | Fixed at wave 5; the rebuild rule is in the exporter. |
| M2-077: Fixed: the seen_why pool was doubled to 16 seeds. | Fixed: the seen_why pool was doubled to 16 seeds. |
| M2-078: Fixed: the three days-branch faults are repaired. | Fixed: the three days-branch faults are repaired. |
| M3-010: Fixed by pull request 907: only a commit by a muster holder | Fixed by pull request 907: only a commit by a muster holder makes a war. |
| M3-020: Fixed by pull request 814: a laughed-off challenge counts as | Fixed by pull request 814: a laughed-off challenge counts as answered. |
| P1-011: Fixed by v17 F2: the arrival now takes the entry draw. | Fixed by v17 F2: the arrival now takes the entry draw. |
| P3-081: Fixed by 3d4a23344. | Fixed by 3d4a23344. |
| P4-026: Fixed by pull request 880. | Fixed by pull request 880. |
| P4-028: Fixed or no longer reproducing: the named test passed when r | Fixed or no longer reproducing: the named test passed when run now on this checkout (one run). |
| P5-075: Fixed by pull request 937. | Fixed by pull request 937. |
| E4-004: Fixed: the chronicle prints the subject, chain ends are coun | Fixed: the chronicle prints the subject, chain ends are counted the right way and there is a journal (B36.06, B36.08). |
| E4-006: Fixed in part: defiance is now judged in rosters.yaml alignm | Fixed in part: defiance is now judged in rosters.yaml alignment; the riot gathering is in the hole register. |
| E4-007: Fixed: the weather arm now differs from the shipped value an | Fixed: the weather arm now differs from the shipped value and dearth is emitted. |
| E4-013: Fixed: a refused opportunity stays closed until news arrives | Fixed: a refused opportunity stays closed until news arrives (S-R03.01, #712). |
| E4-014: Fixed: a Date now fires when due_at <= tick (loop/calendar.p | Fixed: a Date now fires when due_at <= tick (loop/calendar.py). |
| E4-015: Fixed: aim_gain ships 2.0. | Fixed: aim_gain ships 2.0. |
| E4-025: Fixed: a writ can no longer be both obeyed and defied in one | Fixed: a writ can no longer be both obeyed and defied in one scene (decision/choose.py). |
| E4-026: Fixed (read now): march is formed only on a Field place, whi | Fixed (read now): march is formed only on a Field place, which means a war target, a claim or grievance, or unheld land (queries/world_q.py::fields_in_reach); war offered on rumours is row E-WR9. |
| E4-030: Fixed: recruit is no longer withheld; whether lords now rais | Fixed: recruit is no longer withheld; whether lords now raise armies is for the audit figures. |
| E4-031: Fixed: the loser's grudge now names the victor (B23.18). | Fixed: the loser's grudge now names the victor (B23.18). |
| E4-032: Fixed: the dead friction control arm is gone from modules/ma | Fixed: the dead friction control arm is gone from modules/mass_battle (B19.68). |
| E4-035: Fixed: refusing a challenge is now judged (B28.06). | Fixed: refusing a challenge is now judged (B28.06). |
| E4-036: Fixed: recovery, illness and ageing ship on. | Fixed: recovery, illness and ageing ship on. |
| E4-040: Fixed: the unused settings are deleted. | Fixed: the unused settings are deleted. |
| E4-051: Fixed: the four regard signs are -1 and the other weights an | Fixed: the four regard signs are -1 and the other weights and notice are on. |
| G4-018: Fixed: claims carry a chain, hearers discount by teller and | Fixed: claims carry a chain, hearers discount by teller and copies can be lossy. |
| G4-031: Fixed (B14.11, B18.08) as the harvest gives it; row F-Combat | Fixed (B14.11, B18.08) as the harvest gives it; row F-Combat F11 still reports that the season fills no tradition or technique, which a later reader should reconcile. |
| G4-032: Fixed: generic abilities were generated for the empty levers | Fixed: generic abilities were generated for the empty levers and traditions; one regime is left empty on purpose. |
| G4-033: Fixed: the opposing obstacle and the TN 7 rule are in code w | Fixed: the opposing obstacle and the TN 7 rule are in code with a test. |
| G4-034: Fixed: authored characters are loaded and the territory and | Fixed: authored characters are loaded and the territory and settlement mismatch is closed. |
| E3-001: fixed; the two stale register rows are gone (harvest). | Fixed; the two stale register rows are gone (harvest). |
| E3-004: fixed; body_mend ships on. | Fixed; body_mend ships on. |
| E3-007: fixed; the contact table check passes (harvest). CI still ha | Fixed; the contact table check passes (harvest). |
| E3-008: fixed; armies are made when the world is built. | Fixed; armies are made when the world is built. |
| E3-009: fixed by the harvest reading of the code (B20.14); not run. | Fixed by the harvest reading of the code (B20.14); not run. |
| E3-016: fixed for scoring; whether a realm now founds, builds or lev | Fixed for scoring; whether a realm now founds, builds or levies was not checked. |
| E3-017: fixed in part (crowds can migrate and food travels by itself | Fixed in part (crowds can migrate and food travels by itself); no further fault named. |
| E3-031: fixed; the scar settings ship on. | Fixed; the scar settings ship on. |
| E3-038: fixed; the storybar seat-impact reading exists (not run). | Fixed; the storybar seat-impact reading exists (not run). |
| E3-039: fixed; the journal and recap exist. | Fixed; the journal and recap exist. |
| E3-042: fixed; the play surface serves JSON lines. | Fixed; the play surface serves JSON lines. |
| E3-043: fixed according to the ledger; the other repository was not | Fixed according to the ledger; the other repository was not readable. |
| E3-053: fixed; the unused stores and rows are deleted. | Fixed; the unused stores and rows are deleted. |
| E3-058: fixed; the duplicate ids were renamed. | Fixed; the duplicate ids were renamed. |
| E3-116: the register row says the determination degree is now produc | The register row says the determination degree is now produced; the leftovers named in its cite cell were not re-checked. |
| E3-171: fixed (read now): the tend row in verb_table.yaml has a fed | Fixed (read now): the tend row in verb_table.yaml has a fed conjunct, so a hungry crowd cannot be rested back to health. |
| E3-172: fixed (read now): hunger_loss ships per_head. | Fixed (read now): hunger_loss ships per_head. |
| B1r-011: FIXED: the contact-table check passes (same subject as row H | FIXED: the contact-table check passes (same subject as row HV6-10). |
| B1r-090: FIXED: export_mb_contact.py --check passes. | FIXED: export_mb_contact.py --check passes. |
| M1-010: Resisting arrest charged by nobody: fixed. | Resisting arrest charged by nobody: fixed. |
| M1-011: A captive charged with unlawful holding for their own captur | A captive charged with unlawful holding for their own capture: fixed. |
| M1-018: Visits offered to someone found absent: fixed for acts that | Visits offered to someone found absent: fixed for acts that ask the subject to be with the actor (excluding strangers would break 04 section C.3). |
| M1-025: Refusals forgotten on save and load: fixed (loop/driver.py:: | Refusals forgotten on save and load: fixed (loop/driver.py::_noes). |
| M2-049: Official acts free or counted: overtaken, they count among t | Official acts free or counted: overtaken, they count among the five. |
| M2-057: A peace sent by letter could not be accepted: fixed (#852, # | A peace sent by letter could not be accepted: fixed (#852, #880). |
| M2-059: Laying a plot was no offence: fixed. | Laying a plot was no offence: fixed. |
| M3-052: Reading an order your own way beside obeying it: fixed (#918 | Reading an order your own way beside obeying it: fixed (#918). |
| M3-053: Five arrest, custody, conspiracy and news faults: fixed (#91 | Five arrest, custody, conspiracy and news faults: fixed (#918). |
| M3-054: Judges offered only people their seat may hear: fixed (#813) | Judges offered only people their seat may hear: fixed (#813). |
| P1-034: Judge offered cases off their own bench: overtaken (#935). | Judge offered cases off their own bench: overtaken (#935). |
| P1-035: Jordan's J1 option B (a town eats only up to the nearest sea | Jordan's J1 option B (a town eats only up to the nearest seat): overtaken by ED-SE-0097 and ED-SE-0098. |
| P1-056: Gathering and defiance shipped inert: fixed (deleted at e42b | Gathering and defiance shipped inert: fixed (deleted at e42b2df33). |
| P2-014: case.accuser had no reader: fixed. | Case.accuser had no reader: fixed. |
| P2-016: A denied pardon left a claim: overtaken (#782). | A denied pardon left a claim: overtaken (#782). |
| P3-052: Order kinds, offences and Church reach read by the game: fix | Order kinds, offences and Church reach read by the game: fixed. |
| P3-053: Unlicensed requisition refusals: overtaken (#935). | Unlicensed requisition refusals: overtaken (#935). |
| P3-069: Lost asks retried each season: fixed (#808). | Lost asks retried each season: fixed (#808). |
| P4-062: tie offered on an absent person: fixed (#873, #928 in #931). | Tie offered on an absent person: fixed (#873, #928 in #931). |
| P5-036: Negotiation with a counterparty in another town: fixed (#887 | Negotiation with a counterparty in another town: fixed (#887). |
| P5-037: Unanswered peace read as consent for passage: fixed (#911 in | Unanswered peace read as consent for passage: fixed (#911 in #910). |
| P5-038: No forgiveness ever succeeded: fixed (#928, #930). | No forgiveness ever succeeded: fixed (#928, #930). |
| M1-064: fixed: territory-wide cards now reach settlement residents. | Fixed: territory-wide cards now reach settlement residents. |
| M1-065: fixed, per the builder's own note; not re-checked. | Fixed, per the builder's own note; not re-checked. |
| M3-089: fixed by #933: growth needs a town with nobody short, and fa | Fixed by #933: growth needs a town with nobody short, and famine now takes bodies. |
| P2-033: fixed: the uncalled confliction query was deleted. | Fixed: the uncalled confliction query was deleted. |
| P3-033: fixed: liking no longer counts where the conferrer is the ac | Fixed: liking no longer counts where the conferrer is the actor. |
| P3-090: fixed: ruled and landed (#793). | Fixed: ruled and landed (#793). |
| P3-091: fixed (#810, #824); that work runs in only one seed of three | Fixed (#810, #824); that work runs in only one seed of three is recorded in hole row H-1348. |
| P3-093: fixed: a dearth now ends when a settlement is emptied or raz | Fixed: a dearth now ends when a settlement is emptied or razed (#798). |
| P3-095: fixed: territory cards reach settlement residents. | Fixed: territory cards reach settlement residents. |
| P3-096: fixed: content rows are now written at build. | Fixed: content rows are now written at build. |
| P3-097: fixed (DRW and DEC cards); the two outside cards remain unde | Fixed (DRW and DEC cards); the two outside cards remain under DEC-4. |
| M1-040: road_hazard and its ladder are deleted (no hits in engine/se | Road_hazard and its ladder are deleted (no hits in engine/season, read now). |
| M3-033: Fixed by #813: negotiating with an absent person is refused. | Fixed by #813: negotiating with an absent person is refused. |
| M3-034: Fixed by #813 and #937: the ride, save and reload, letter po | Fixed by #813 and #937: the ride, save and reload, letter position and territory court faults. |
| M3-117: Fixed: the module contracts fingerprint pin matches and the | Fixed: the module contracts fingerprint pin matches and the exposure.py row is present. |
| M3-118: Fixed: the requirements.yaml line on test_fi03_trail is corr | Fixed: the requirements.yaml line on test_fi03_trail is corrected. |
| M3-119: Fixed by #937: movement to a territory court, the arms-contr | Fixed by #937: movement to a territory court, the arms-control test helper and the interactions-log test. |
| M3-120: Fixed or pending in #897 as the harvest gives it; P5-113 rec | Fixed or pending in #897 as the harvest gives it; P5-113 records #897 as fixed. |
| P1-040: Fixed by #711 (read on hand-built worlds only). | Fixed by #711 (read on hand-built worlds only). |
| P2-081: Fixed: boot no longer imports an instrument (boot/army_prese | Fixed: boot no longer imports an instrument (boot/army_presets.py). |
| P2-082: Fixed: the AX-5 amendment and the ED-IN-0518 row are in plac | Fixed: the AX-5 amendment and the ED-IN-0518 row are in place. |
| P2-083: Fixed: the test_seen_why band uses 16 seeds. | Fixed: the test_seen_why band uses 16 seeds. |
| P3-022: Fixed: the restructure row for exposure.py is present. | Fixed: the restructure row for exposure.py is present. |
| P3-023: Fixed by #813: each verb carries how it reaches. | Fixed by #813: each verb carries how it reaches. |
| P3-039: Fixed in ce3f52d5f. | Fixed in ce3f52d5f. |
| P3-040: Fixed by #815 (freed and robbed shown by unit test only). | Fixed by #815 (freed and robbed shown by unit test only). |
| P3-041: Fixed by #790. | Fixed by #790. |
| P4-010: Fixed: marches take road days (#870) and letters can be take | Fixed: marches take road days (#870) and letters can be taken. |
| P4-100: Fixed: world_q.custody_seat. | Fixed: world_q.custody_seat. |
| P4-101: Fixed by #873: the drop applies to every with operand. | Fixed by #873: the drop applies to every with operand. |
| P5-006: Fixed: rosters.yaml has the Worn row and _opening_of prefers | Fixed: rosters.yaml has the Worn row and _opening_of prefers the row's class, so restore has a cause to name (read now; not run). |
| P5-113: Fixed by #897. | Fixed by #897. |
| B1-034: days-data landed through pull request 813. | Days-data landed through pull request 813. |
| B1-047: missing math import is fixed (modules/mass_battle/orderofbat | Missing math import is fixed (modules/mass_battle/orderofbattle.py). |
| B1-056: frontal contact read as a side strike, and the untraced shoc | Frontal contact read as a side strike, and the untraced shock, are fixed. |
| B1-058: envelopment shock and high-ground questions ruled (ED-MB-011 | Envelopment shock and high-ground questions ruled (ED-MB-0115, ED-MB-0116). |
| B1-059: personal combat blocks A, B, C and E built; the nine unbisec | Personal combat blocks A, B, C and E built; the nine unbisected tests were taken by workplan v16. |
| B1-060: reach weapons against the arming sword ruled, reach kept (ED | Reach weapons against the arming sword ruled, reach kept (ED-PC-0074). |
| B1-063: a spoken lie now carries the false word into a sitting. | A spoken lie now carries the false word into a sitting. |
| B1-069: BR-2 and BR-7 are fixed. | BR-2 and BR-7 are fixed. |
| B1-073: deaths are now observed. | Deaths are now observed. |
| G1-076: Fixed: the packer now takes each opportunity once per stretc | Fixed: the packer now takes each opportunity once per stretch. |
| G2-005: Fixed (37de86858 and NEWS/5); the committed verb premise rep | Fixed (37de86858 and NEWS/5); the committed verb premise report still states the old verdict. |
| G2-011: Fixed (OFFER/1): people already found absent are not approac | Fixed (OFFER/1): people already found absent are not approached. |
| G2-012: Fixed (REFUSE/1 and /2): an impossible act is refused. | Fixed (REFUSE/1 and /2): an impossible act is refused. |
| G2-013: Fixed (CHOOSE/1): liking counts only where it is a reason. | Fixed (CHOOSE/1): liking counts only where it is a reason. |
| G2-014: Fixed (PROMPTS/2): being asked is a reason to answer. | Fixed (PROMPTS/2): being asked is a reason to answer. |
| G2-015: Fixed (PROMPTS/1, /5, /6, /8): the four prompts are built. | Fixed (PROMPTS/1, /5, /6, /8): the four prompts are built. |
| G2-023: Fixed (NOTICE/1, ED-FA-0059, NOTICE/2): the people affected | Fixed (NOTICE/1, ED-FA-0059, NOTICE/2): the people affected now learn. |
| G2-024: Fixed in another shape: rows for waiting cases, parties and | Fixed in another shape: rows for waiting cases, parties and uncounted levies call sittings. |
| G2-025: Fixed (OFFER/2, COURTS/2, WAR/5): charges, warrants, arrest | Fixed (OFFER/2, COURTS/2, WAR/5): charges, warrants, arrest and capture have preconditions. |
| G2-026: Fixed (#935 HEAR/2). | Fixed (#935 HEAR/2). |
| G2-027: Fixed (COURTS/1): the petition court is no longer chosen fro | Fixed (COURTS/1): the petition court is no longer chosen from where the carrier stood. |
| G2-032: Fixed (ORDERS/3, WAR/1 and the ignored-order count). | Fixed (ORDERS/3, WAR/1 and the ignored-order count). |
| G2-033: Fixed (ORDERS/1, PROMPTS/6); how often dismissal follows def | Fixed (ORDERS/1, PROMPTS/6); how often dismissal follows defiance is unchecked (see X-11). |
| G2-034: Fixed (OFFER/4, ORDERS/2, L6). | Fixed (OFFER/4, ORDERS/2, L6). |
| G2-035: Fixed (BONDS/2, BONDS/3): bonds need both sides. | Fixed (BONDS/2, BONDS/3): bonds need both sides. |
| G2-036: Fixed (BONDS/4): peace can be offered by letter; weakness re | Fixed (BONDS/4): peace can be offered by letter; weakness remains as C-B4, C-C1 and C-C2. |
| G2-041: Fixed (WAR/2, ARMY/2, ARMY/3, WAR/1 cards). | Fixed (WAR/2, ARMY/2, ARMY/3, WAR/1 cards). |
| G2-047: Fixed (uprooted rows); the homeless residue is A-P3. | Fixed (uprooted rows); the homeless residue is A-P3. |
| G2-048: Fixed (GOODS/1 to /3, REFUSE/3 and /4). | Fixed (GOODS/1 to /3, REFUSE/3 and /4). |
| G2-055: Fixed (L6, ARMY/2, GOODS/2, NEWS/1, OFFER/5). | Fixed (L6, ARMY/2, GOODS/2, NEWS/1, OFFER/5). |
| G2-056: Fixed (NEWS/1 to /3, NOTICE/3 and /4). | Fixed (NEWS/1 to /3, NOTICE/3 and /4). |
| G2-058: Fixed: the army presets moved to boot. | Fixed: the army presets moved to boot. |
| E1-016: Fixed: the spear now ranks above the arming sword, with a te | Fixed: the spear now ranks above the arming sword, with a test that fights each pair. |
| E1-017: Fixed: body_mend ships True, so wounds heal (the lasting cei | Fixed: body_mend ships True, so wounds heal (the lasting ceilings in row A-P1 are a different fault). |
| E1-018: Fixed by the ruling of 16 December on the grudge after a man | Fixed by the ruling of 16 December on the grudge after a man is struck (S-R07.02; not re-run). |
| E1-035: Fixed: transfer now requires the keeps relation, so not anyo | Fixed: transfer now requires the keeps relation, so not anyone can give away a granary. |
| E1-036: Fixed: famine_loss ships 250. | Fixed: famine_loss ships 250. |
| E1-044: Fixed: Overwhelming on an inquiry now shows why. | Fixed: Overwhelming on an inquiry now shows why. |
| E1-058: Fixed: build_realm(tensions=True) draws the tension deck. | Fixed: build_realm(tensions=True) draws the tension deck. |
| E1-085: Fixed: score_parts.py, the Key-graph code and about 30 other | Fixed: score_parts.py, the Key-graph code and about 30 other dead items are deleted. |

### Dropped: overtaken (72)

These were recorded as such by the collection, from its sources; none was checked again in code for this plan.

| item | as recorded |
|---|---|
| PAR-1 | Its function came in with #926 and #799 is closed. |
| IN: held pardon, surrender, succeed rows | Lifted since by ED-FA-0080. |
| IN: restore and revoke regressions (X-11) | X-11 reads that dismissal now succeeds and sites are repaired. |
| IN: risk_gain draft | The risk term and its setting were deleted on 17 December as a setting shipped off (row in the ledger of retired files). |
| E4-058 adds to: IN | The same: the risk term was deleted on 17 December; danger entering choice is not in v19. |
| P3-068 adds to: PROMPTS/4, PROMPTS/7a (section 3) | PROMPTS/7a was tried with no effect. |
| P5-034 adds to: PROMPTS/4, PROMPTS/7a (section 3) | PROMPTS/4 and 7a were tried with no effect. |
| M3-067 adds to: PROMPTS/4 (section 3) | PROMPTS/4 was dropped for having no effect. |
| M3-068 adds to: PROMPTS/7a (section 3) | PROMPTS/7a was tried with no effect. |
| B1-027 adds to: PROMPTS/4, PROMPTS/7a (#863) | PROMPTS/4 and 7a were tried with no effect. |
| G2-008 adds to: PROMPTS/4, PROMPTS/7a (#863) | PROMPTS/4 and 7a were tried with no effect. |
| E1-046 adds to: IN | The same: the risk term was deleted on 17 December. |
| M2-064: Overtaken by pull request 813: a fight to a yield or first b | Overtaken by pull request 813: a fight to a yield or first blood now kills nobody. |
| M3-098: Overtaken in part: want has had no reader since pull request | Overtaken in part: want has had no reader since pull request 851, so only the placeholder text remains. |
| M3-105: Overtaken: yield and first blood no longer kill since pull r | Overtaken: yield and first blood no longer kill since pull request 813. |
| P1-012: Overtaken: the contact table was re-measured, and export_mb_ | Overtaken: the contact table was re-measured, and export_mb_contact.py --check passes now (read now, run). |
| P2-045: Overtaken: export_mb_contact.py --check passes now with fing | Overtaken: export_mb_contact.py --check passes now with fingerprint a42db1e31d15 (run now). |
| P3-079: Overtaken: export_mb_contact.py --check passes now (run now) | Overtaken: export_mb_contact.py --check passes now (run now). |
| P3-085: Overtaken: the harvest says the counts have since changed, a | Overtaken: the harvest says the counts have since changed, and the audit reads many duels. |
| E4-045: Overtaken (read now): engine/season/requirements.yaml has no | Overtaken (read now): engine/season/requirements.yaml has no R-06.c conjunct and does not name conviction_spread. |
| E4-056: Reading notes only; the close-cost figure is overtaken (abou | Reading notes only; the close-cost figure is overtaken (about 2.5 CPU minutes a season) and the scale-map note is carried by E4-039. |
| E4-064: Overtaken: management_orders is deleted. | Overtaken: management_orders is deleted. |
| E4-067: Cut and moot: the requisition cost helper. | Cut and moot: the requisition cost helper. |
| E4-069: Overtaken by ED-SE-0097 and ED-SE-0098: food reaches a town | Overtaken by ED-SE-0097 and ED-SE-0098: food reaches a town or it does not. |
| G4-019: Overtaken: the old decision audit described a superseded eng | Overtaken: the old decision audit described a superseded engine; choice now has several terms. |
| G4-027: Overtaken: the season edge now reads a typed field outcome a | Overtaken: the season edge now reads a typed field outcome and the per-battle friction draw was deleted (ED-MB-0118). |
| G4-035: Overtaken: Keys were retired (ED-IN-0232) and the old engine | Overtaken: Keys were retired (ED-IN-0232) and the old engine deleted. |
| E3-021: overtaken by ED-IN-0515, which keeps the verb rows. | Overtaken by ED-IN-0515, which keeps the verb rows. |
| E3-025: overtaken (read now): covenant_in_force has callers in queri | Overtaken (read now): covenant_in_force has callers in queries/world_q.py, so the covenant is read. |
| E3-033: overtaken; the plan is retired. | Overtaken; the plan is retired. |
| E3-057: answered by rule (CLAUDE.md 0.2 and the realm lines in later | Answered by rule (CLAUDE.md 0.2 and the realm lines in later plans); history only. |
| E3-112: the register row says it was retired at B09.01; no damping c | The register row says it was retired at B09.01; no damping cycle exists to derive. |
| E3-173: overtaken by the season in days, where travel takes days (ha | Overtaken by the season in days, where travel takes days (harvest and HV4-14; not re-run). |
| B1r-009: OVERTAKEN: the except TypeError in the roster loader falls t | OVERTAKEN: the except TypeError in the roster loader falls through to a typed refusal, so it is not a fault. |
| B1r-010: OVERTAKEN: runs/results.json was rebuilt (729607c72). | OVERTAKEN: runs/results.json was rebuilt (729607c72). |
| B1r-037: OVERTAKEN: the helper-testing lines are no longer in the fil | OVERTAKEN: the helper-testing lines are no longer in the file. |
| B1r-059: OVERTAKEN: loop/matter.py now uses hunger. | OVERTAKEN: loop/matter.py now uses hunger. |
| M1-019: tie has no absent filter: overtaken; the tie cell now has a | Tie has no absent filter: overtaken; the tie cell now has a 'with to' conjunct, so decision/options.py line 769 drops absent people (read now). |
| M2-052: tie escapes the absent filter: overtaken for the same reason | Tie escapes the absent filter: overtaken for the same reason as M1-019 (read now); the ruling it asked for is no longer needed for this cause. |
| M3-078: forgive never winning: overtaken by ED-SC-0097; effect unche | Forgive never winning: overtaken by ED-SC-0097; effect unchecked. |
| M3-059: overtaken: a per-tick memo for fight estimates exists; the s | Overtaken: a per-tick memo for fight estimates exists; the share of season time was not re-measured. |
| M3-090: overtaken by #933: food now travels by open roads. | Overtaken by #933: food now travels by open roads. |
| P5-083: overtaken by #933 and #925. | Overtaken by #933 and #925. |
| P5-084: overtaken: #933 removed the next-season sizing of levies. | Overtaken: #933 removed the next-season sizing of levies. |
| M3-023: Overtaken: an act now stores whom it was sent to and letters | Overtaken: an act now stores whom it was sent to and letters_sent reads it. |
| P1-022: Overtaken: road_hazard no longer exists in engine/season (re | Overtaken: road_hazard no longer exists in engine/season (read now). |
| P1-026: Overtaken: ED-SE-0097 removed the hungry band. | Overtaken: ED-SE-0097 removed the hungry band. |
| P1-067: Overtaken: the premise findings were folded into v16, itself | Overtaken: the premise findings were folded into v16, itself retired by v17; the live residue is in other rows. |
| P2-084: Overtaken: #775 landed with #937. | Overtaken: #775 landed with #937. |
| P2-085: Overtaken: the gathering thresholds and mechanisms were dele | Overtaken: the gathering thresholds and mechanisms were deleted at #763. |
| P2-086: Overtaken: the audit reads hundreds of duels. | Overtaken: the audit reads hundreds of duels. |
| P2-087: Overtaken: the slice was deleted and a PC tradition suite pr | Overtaken: the slice was deleted and a PC tradition suite proposal exists. |
| P2-088: Overtaken by v17 and #813. | Overtaken by v17 and #813. |
| P3-024: Overtaken: #813 replaced the laps and budget. | Overtaken: #813 replaced the laps and budget. |
| P4-050: Overtaken: #873 and #928 drop absent people from every with | Overtaken: #873 and #928 drop absent people from every with operand. |
| B1-014: season-time brief overtaken by rulings R8 to R15 and R23 and | Season-time brief overtaken by rulings R8 to R15 and R23 and pull requests 769 and 813; its open questions were not answered by name (unchecked). |
| B1-019: primary-attribute proposal overtaken by the 16 October attri | Primary-attribute proposal overtaken by the 16 October attribute derivation and the registry. |
| B1-029: premise-offers was replaced by pull request 915. | Premise-offers was replaced by pull request 915. |
| B1-033: s-r05-verb-proposal superseded by the v17 verb work and ED-F | S-r05-verb-proposal superseded by the v17 verb work and ED-FA-0080. |
| G3-041: Overtaken by reading, not run: conspire now requires the per | Overtaken by reading, not run: conspire now requires the person to be there (BONDS/3) and covenant's reach is "person"; utter may go in writing. |
| G3-055: Overtaken by the adopted v17 plan and later rulings; read no | Overtaken by the adopted v17 plan and later rulings; read now, management_orders is gone from engine/season and order_kinds.yaml exists, so no list is still to be drafted there. |
| G1-051: Overtaken: dismissal now succeeds sometimes (X-11), and the | Overtaken: dismissal now succeeds sometimes (X-11), and the earlier successes were refused attempts. |
| G1-085: Overtaken by the 90-day clock; choosing at the start of a st | Overtaken by the 90-day clock; choosing at the start of a stretch remains as FA-17. |
| G1-093: Overtaken: v17 part 5 carries the deselected tests and the p | Overtaken: v17 part 5 carries the deselected tests and the proceeding run; the Godot rows are unchecked. |
| G2-006: Overtaken: declaring now reads the head seat (WAR/1). | Overtaken: declaring now reads the head seat (WAR/1). |
| G2-022: Overtaken, on a reading of 303638db5: sittings_before now al | Overtaken, on a reading of 303638db5: sittings_before now also admits a court the judge heard called; not run. |
| G2-049: Overtaken by the day-based season; late arrivals are D813-Q1 | Overtaken by the day-based season; late arrivals are D813-Q10. |
| E1-029: Overtaken: v17 deletes management orders along with the orde | Overtaken: v17 deletes management orders along with the order relation. |
| E1-030: Overtaken: Jordan ruled that convening is allowed at any pla | Overtaken: Jordan ruled that convening is allowed at any place. |
| E1-032: Overtaken: ED-SE-0097 and ED-SE-0098 let food reach a town w | Overtaken: ED-SE-0097 and ED-SE-0098 let food reach a town with nobody moving it, and it is built (world_q._beyond_towns, read now; rulings list says Built); grain sent for other reasons is covered by |
| E1-043: Overtaken: ruled (D-45) that a badly done look never mislead | Overtaken: ruled (D-45) that a badly done look never misleads. |
| E1-057: Overtaken: v17 says winter changes nothing and adds no setti | Overtaken: v17 says winter changes nothing and adds no setting (a later proposal to give winter values is already in the proposals list). |

### Dropped: closed as false by a run (12)

These were recorded as such by the collection, from its sources; none was checked again in code for this plan.

| item | as recorded |
|---|---|
| E4-075: Moot: procedure notes and things that are not defects. | Procedure notes, not defects. |
| M3-066: a finding that overtakes an earlier 'no effect' note (better | The row says it names no fault. |
| M3-121: Table header of the quotations section; no content. | A table header with no content. |
| P3-114: Table header of the quotations section; no content. | A table header with no content. |
| B1-012: a control that held (same results across hash seeds and repe | A control that held, not a fault. |
| B1-031: close-war holds nothing needed; its commit 02ab84d59 is in m | Holds nothing needed; its commit is in main. |
| B1-032: close-inst has nothing that is not in main. | Has nothing that is not in main. |
| B1-035: wip and checkpoint branches of 16 and 17 December; the harve | Checkpoint branches with no substantial code missing. |
| G3-039: A list of claims the harvest rejected (no event deck, three | Claims the harvest rejected. |
| G3-040: More rejected claims (nobody learns of a bad year, the tear | Claims the harvest rejected. |
| G3-048: Rejected or withdrawn claims about time and strife; correcti | Claims rejected or withdrawn. |
| G3-054: The coordinator's withdrawn readings; the verdicts govern an | Withdrawn readings with nothing to fix. |

### Dropped: threadwork, held by Jordan (ED-IN-0515); nothing is deleted (1)

These were recorded as such by the collection, from its sources; none was checked again in code for this plan.

| item | as recorded |
|---|---|
| WR: three threadwork design calls (held) | Threadwork is held by ED-IN-0515. |
