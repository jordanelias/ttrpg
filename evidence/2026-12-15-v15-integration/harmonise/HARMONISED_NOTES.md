# HARMONISED notes: counts, the ten that decide whether v15 reaches a game, and the critique of APPROACH_v16_r2

**Coverage.**
- 466 data rows across the four files are covered, each exactly once (0 missing, 0 duplicated, 0 unknown ids):
  - rows_683: 64 rows plus 9 notes (N683-1..9)
  - rows_684_687: 63 rows plus 11 notes (N684-1..11)
  - rows_685_686: 41 rows plus 10 notes (N685-1..10)
  - rows_reports: 268 rows
- Note ids are numbered in file order below each file's `#NOTES` line.
- I checked this by script: build/gen.py imports c1.py to c4.py and writes the TSV.
- There are 247 clusters. 244 cite rows; H245 to H247 are Jordan clusters with source `none`, which the coverage check skips.
- The count is above the 120-200 aim. 466 rows held about 120 single-observable text and falsifier defects that share no owner function, and merging them would break the dedupe key.

**Counts per disposition:**

| disposition | clusters |
|---|---|
| CONDITION-ON-POSITION | 60 |
| TEXT-CORRECTION | 57 |
| FALSIFIER-REPAIR | 45 |
| READING | 24 |
| POSITION-NEW | 16 |
| DROP | 14 |
| REGISTER-ROW | 8 |
| ROW-MOVE | 8 |
| RULING-FOR-JORDAN | 7 |
| OBSERVER-REPAIR | 5 |
| THREADWORK-HELD | 3 |

- **Jordan's rulings in the #NOTES:** the J1 ruling (N683-1) is carried in H091 as a REGISTER-ROW, because the ruling is made and only its ledger row is owed.
- **The seven RULING-FOR-JORDAN clusters, after the ladder:**
  - H094: v15 §7 held items H-261 and decree precedence.
  - H100: the plot terminal, BR-6.
  - H202: the `_bond` grudge.
  - H237: #686's F-1.
  - H245: threadwork hold or delete.
  - H246: the B3 closure rule (v15 §1.5 marks P8 as (J)).
  - H247: scope beyond the nine.

## The ten clusters most consequential for whether v15 reaches a game

1. **H212 + H217: S-R08's slate repair.**
   - Oblige floods the slate: median 50 candidates, about 29 of them oblige, from seat news told to everyone at build.
   - The writ is answered twice: B43.11's own falsifier fails on its edit (1 of 8, RUN).
   - Every R04 track merges behind this repair, so until it lands the chooser cannot show any other verb.
2. **H200: the regard observer.** Regard is computed when read (person_q.py:990), and 769 of 7,310 pairs move. The S-R07 lines read stance.moved, which only forgive declares, so the grudge and relationship slice cannot observe success.
3. **H001 + H002: T0.02's base.**
   - read_arcs with on_thrust=None reads false for everyone, so the arc base is 0 and every closer's delta is vacuous.
   - The legibility (D-table) reader is absent from the tree.
   - T0 is the base every close quotes against.
4. **H108 (with H048, H098, H107): the merge-order cycles.** These are cross-track DEPENDS ON cycles. The row moves (B51.21, B38.71, B51.13, B51.14 to R01.motion; B41.06 to R04.c1; B37p.01 to R04.c2; B28.03 to R04.c3) clear them, with c3 before motion. Without the moves the merge train has no valid order.
5. **H159 + H092 + H160 + H163: hunger and relief.**
   - Nobody sends grain (transfer.made 0 in 102 runs).
   - The town eats only from its own home until J1B's third walk value is built.
   - The c6 falsifier counts any transfer.
   - famine_loss's control is inverted.
   - Together these mean the town's fate does not depend on its seat.
6. **H112 + H117: courts.** open_case is offered outside the bench's scope (4 of 4 refused as unauthorized), and an inquiry never ends (0 concluded claims against 63 conclusion.reached). R-04.c3 and c7 cannot show a case reaching a verdict.
7. **H101 + H103: deaths and succession.** No seeded death occurs (age_step and illness_rate ship 0), and succession.claimed fires only if one authored king dies. Inheritance, estates and the S-R07 survivor rows wait on these.
8. **H140 + H135: war and the retreat.**
   - war.declared is already above 0, so the v15 control is false.
   - The beaten side does not leave, and no position builds the retreat (v15:417 says "built in B22.29", which has none).
9. **H009: id blocks.** track_blocks has not landed, and every v15 block starts at the live next_free. The adopting commit itself would collide (CONTRADICTIONS.md X-22).
10. **H190 + H219: vectorless guard cohorts.** Three guard cohorts choose by the dice. They make up all 11 zero-tied slates (every one picks oblige), and they break R-06.e's "n of n". The pursuit chooser and S-R08's repair both read through them.

## What is wrong or incomplete in APPROACH_v16_r2.md

1. **Decision (7), B98.08 row 9, is answerable at ladder step 1.** v15:336 ships the flip on, and Jordan adopted v15 (ED-IN-0411). W3's repair round with revert follows, listed for overrule. #685 states that assumption itself (N685-8). See X-11.
2. **Decision (6) is answerable for F-2.** High ground is an authored value: §1.2 pt 2 and D-19 (v15:35) draft it and mark it. Only F-1, a choice among three models, survives the ladder. See X-16.
3. **B2 moves B37p.05 (named persons mend) into T0, against T0's Outcome.** T0's Outcome reads "Nothing new happens in the realm" (v15:252), and named persons mending is new behaviour in the realm (R-S-R04d-4: today the realm hash is equal with body_mend on and off). Either keep it in c5 or rewrite T0's Outcome. See X-18.
4. **B5 says "H-944 two rows". The tree holds four duplicated ids, H-943 to H-946** (hole_register.yaml :9300 to :9339 and :9391 to :9430). APPROACH (3) routes "H-943" without noting that the id names two rows. See X-21.
5. **The order of work and C-8 omit the id-block collision.**
   - id_reservations.yaml has no track_blocks.
   - next_free is MB 105, IN 412, SE 66, SC 57 and WR 26, exactly the first id of each v15 block.
   - The adopting commit's own J1, threadwork and ED-MB rows therefore need the blocks landed first. See X-22.
6. **The handle collision is missing.** D1a and BR-6 both take S-R04.c2.04. See X-15.
7. **B4's re-cut edge list omits SCPC-2's same-file edge on sigma.py** (proceeding_input :2193/:2218 and `_items_of` :2086/:2152). Its direction is free, so the result (c3 before motion) holds, but the serialisation is not in the printed partial order. See X-04.
8. **The famine_loss inversion is absent.** The word "famine" does not occur in APPROACH. The c6 deaths line reads in the wrong direction (R-S-R04d-10, -19). See X-08.
9. **A1's wrong owner file is not carried.** `_eff_comply` is in loop/effects_migration.py:82, not effects_governance.py, and APPROACH never names effects_migration.
10. **B7's list of unowned clauses misses three things**, none of which APPROACH mentions:
    - the retreat after a won field (H140);
    - R-04.c5 (iii)'s grid of named persons, where test_squad_field.py is absent and B30 is deferred under a condition that is now met (H156);
    - the vectorless guard cohorts (H190).
11. **Decision (4), track count, needs no ruling.** Jordan's ruling (nine slices = nine requirements) fixes the slices, B4 already keeps v15's tracks plus row moves, and the track count is a code-architecture choice (ladder step 5).
12. **Decision (3), H-943, is not Jordan's yet.** APPROACH itself routes it to S-R03.01's design item first, so it should not sit in the decisions list until that item has run.
