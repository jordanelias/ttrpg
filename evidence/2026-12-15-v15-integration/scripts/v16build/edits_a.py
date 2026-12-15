"""Edits to v15 §1.4.9 to §1.5 and §2 (the verb ledger)."""
from lib import rep, app, ins_after, land

S19 = '§1.4.9'
# ---- §1.4.9 conflict table
rep('H052,H059', "| `data/fixtures.py` | one `Fixtures` field per setting | the track whose position names it | 20 tracks | distinct fields; S-R05.01 deletes only fields no other track names |",
    "| `data/fixtures.py` | one `Fixtures` field per setting | the track whose position names it | 20 tracks | distinct fields; S-R05.01 deletes only fields no other track names; `rival_gain` is R07.ch's (B98.16 keeps it on; it leaves S-R05.01's list) [from H187] |\n"
    "| same | `withheld_verbs` (one key) | R04.c4 | R04.c6 (`craft`), R04.c7 (B26.06, .10, .13) | each track removes only its own verbs, one unmerged splice at a time; S-R05.06 deletes the key once empty [from H111] |", S19)
land('H187', S19)
rep('H109', "| `decision/choose.py`, `decision/options.py` | `OCCASION_NARROWS`, `opening_set`, temperature, scoring | S-R08 | choose: R01.motion, R02, R03, c3, c5, c6, R06; options: R01.motion, c2, c3, c4, c4w, c5, c6, c7 | **S-R08 merges first**; then function-level |",
    "| `decision/choose.py`, `decision/options.py` | `OCCASION_NARROWS`, `opening_set`, temperature, scoring | S-R08 | choose: R01.motion, R02, R03, c3, c5, c6, R06; options: R01.motion, c2 (S-R04.c2.02 narrows formation), c3 (S-R04.c3.06), c4, c4w, c5, c6, c7 | **S-R08 merges first**; then function-level; `opening_set` takes one unmerged splice at a time, in §1.4.3's order [from H109] |", S19)
rep('H099,H109', "| `loop/calendar.py` | `Date` due test | R03.in | R05.del (`Date.fired`) | **R03.in merges before S-R05.06 deletes `Date.fired`** |",
    "| `loop/calendar.py` | `Date` due test | R03.in | R05.del (`Date.fired`) | **R03.in merges before S-R05.06 deletes `Date.fired`** |\n"
    "| `loop/effects_governance.py` | `_eff_succeed` | R04.c2 (B37p.03) | R07.ch (B32.33) | **R04.c2 merges first** (one function, two tracks) [from H099] |\n"
    "| `loop/effects_combat.py` | `_eff_march` | R04.c6 (B22.07) | R04.c4 (B22.04), R04.c4w (B23.09) | one function, three tracks: **c6, then c4, then c4w** (the direction B22.11's and B98.55's `DEPENDS ON` set) [from H110] |\n"
    "| `loop/effects_information.py` | `_eff_give`; `_eff_create_record`, `_eff_forge` | R04.c3 (B28.02) | R04.c4w (B23.17); R04.c7 (B26.07, .09) | function-level; **c3, then c4, then c4w and c7** [from H109, H134] |\n"
    "| `loop/matter.py` | `matter()` | R04.c5 (B37p.05, about :833) | R04.c2d (B37.10, about :870) | one function: **c5 merges first** (B37.16's `DEPENDS ON` B37.14 sets the direction) `[CONFIDENCE: medium; B37.10's hunk not opened]` [from H104] |\n"
    "| `seam/wrappers/sigma.py` | `contest_input`; `proceeding_input` | R04.c3 (B28.02, B28.03, B32.26) | R04.c2 (B32.14), R04.c5 (B28.06), R04.c1 (B22.13); R01.motion (B51.01, B51.06: `proceeding_input`) | function-level, **c3 first**, then the others one unmerged splice at a time; S-R04.c3.07 (`_items_of`, `proceeding_input`) lands inside c3 and R01.motion merges after it [from H109, H127] |\n"
    "| `queries/world_q.py`, `queries/person_q.py` | `field_defender`; `legitimacy`; `reception` | R04.c4 (B22.29); R04.c3 (B33.51); R04.c3 (B28.05) | R04.c4w (B23.10); R04.c2 (B32.07); R04.c2 (B32.14) | **the owner merges first**, then function-level [from H109] |\n"
    "| `rosters.yaml` | `strife_kinds.lists` | R01.motion | R04.c3, R04.c4w | a kind appended once by the track that emits it; moving a kind between lists is R01.motion's [from H031] |\n"
    "| `rosters.yaml`, `verb_table.yaml` | `graded_tasks` (5 tracks), `referent_classes` (4); the `surveil` row | — ; R04.c6 (B12c.10) | the tracks §1.4.11 lists; R04.c7 (B26.15) | append-only blocks, keep both on conflict; `surveil`: c6 first [from H109] |\n"
    "| `references/npc_registry.yaml` | `manner:` keys | R06.ch (S-R06.01) | R07.ch | **R06.ch merges first** [from H198] |\n"
    "| `harness/storybar.py` | `removal_arm` | R01.readers | R05.del (S-R05.03 deletes it: test-called only, `--remove` runs `_removal_run`) | R01.readers merges first; the deletion after [from H049] |", S19)
rep('H048', "| `harness/storybar.py`, `harness/strife.py` | `strands_block`, `SHAPES`, `ARMS` | R01.readers | R01.motion | **serialise: R01.readers merges first** |",
    "| `harness/storybar.py`, `harness/strife.py`, `harness/arc.py`, `harness/arms.py` | `strands_block`, `SHAPES`, `ARMS`; B38.71's census; B51.13's `arms.py`, B51.14's `--threads` | R01.readers; R01.motion (B38.71, B51.13, B51.14, moved) | R01.motion; R01.readers | **serialise: R01.readers merges first** [from H048] |", S19)
rep('H200', "| `queries/person_q.py` | functions | R01.readers `journal`; R01.motion `believed_holder`, `era_known`, `aggrieved_toward`, `_deed_grievance`; R04.c2 standing; R04.c3 the proceeding writes; R04.c7 the inquiry reads; R05.thread coherence; R06.ch `stands_for`, `confliction`; R07.ch `dues_unmet`, `regard`, `_bond` | — | function-level; R07.ch merges after R01.motion (B38.07 reads B38.04's `believed_holder`) |",
    "| `queries/person_q.py` | functions | R01.readers `journal`; R01.motion `believed_holder`, `era_known`, `aggrieved_toward`, `_deed_grievance`; R04.c2 standing, `_bond`'s kin edge (B37p.01); R04.c3 the proceeding writes, `false_items` (S-R04.c3.07); R04.c7 the inquiry reads, `_concluded`; R06.ch `stands_for`, `confliction`; R07.ch `dues_unmet`, `regard`, `_bond` (HELD: R05.thread's coherence) | — | function-level; R07.ch merges after R01.motion (B38.07 reads B38.04's `believed_holder`) and after R04.c2 (`_bond`) |", S19)
rep('H106', "Pairs that must serialise: T0 before every track; S-R08's slate repair before every track touching `choose.py`, `options.py` or `questions_for`; S-R05.01 to .04 before any other track's second merge of `fixtures.py`; R01.readers before R01.motion's and R04.c1, c2d, c3's harness edits; R01.motion before R07.ch (`person_q.py`) and before R04.c1's `View` items (`state/carriers.py`); R03.in before S-R05.06 (`Date.fired`); R04.c2 before R04.c4w (`state/gate.py`); R04.c4 before R04.c4w (`marshal`, `surrender`, `seam/wrappers/mass_battle.py`); R09.mb before R04.c4 (`references/troops.yaml`); S-R04's close before S-R07's close; GO.02 before every other `valoria-game` track.",
    "Pairs that must serialise (each is an arrow of §1.4.3's printed order, or implied by one): T0 before every track; S-R08's slate repair before every track touching `choose.py`, `options.py` or `questions_for`; S-R05.01 to .04 before any other track's second merge of `fixtures.py`; R01.readers before R01.motion's and R04.c1, c2d, c3's harness edits; R04.c3 before R01.motion; R01.motion before R07.ch (`person_q.py`) and before R04.c1's `View` items (`state/carriers.py`); R03.in before S-R05.06 (`Date.fired`); R04.c2 before R04.c4w (`state/gate.py`); R04.c4 before R04.c4w (`marshal`, `surrender`, `seam/wrappers/mass_battle.py`); R09.mb before R04.c4 (`references/troops.yaml`); S-R04's close before S-R07's close; GO.02 before every other `valoria-game` track. **The cross-track `DEPENDS ON` edges v15 left unenforced** [from H106], each now an arrow: R04.c6 before R04.c4 (B22.11 on B22.06, .08; B98.55 on B98.33); R04.c6 before R04.c1 (B22.13 on B22.09); R04.c3 before R04.c5 (B28.06, .37 on B28.02, .05); R04.c1 before R06.ch (B39.37 on B39.12); R01.motion before R04.c6 (B98.28 on B47.08); R04.c3 before R01.motion (B51.15 on B51.20, B50.02; B51.52 on B32.01, .05); R04.c3 before R09.engine (B98.92 on B98.02, .58); R04.c3 before R04.c6 (B28.14 on B28.13); R01.readers before R06.ch (B38.03 on B38.02); B41.08, .09, .14 (THE COUNT) on R04.c1's B41.03, .06, .13 are met by THE COUNT's opening. The rest of v15's unenforced edges became same-track by the row moves (§6).", S19)
rep('H211', "| permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs | — | each track appends | all | append-only, own ids only, keep both |",
    "| permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs | — | each track appends | all | append-only, own ids only, keep both |\n"
    "| `data/fixtures.py` (hot keys not on a card in v15) | R02.ch: `scar_lean_floor`, `scar_vindication`, `scar_hold`, `scar_primary_mass`; R07.ch: `deed_counterparty`, `rival_gain`, `stance_polarity`, `sentence_gain` | the track named | — | distinct fields; none deleted by S-R05 while its track names it [from H052, H211] |", S19)
land('H052', S19)

# ---- §1.4.10: one added failure mode
rep(None, "| several tracks writing one file blind | §1.4.9: named functions and keys, serialised pairs; §1.4.11 |",
    "| several tracks writing one file blind | §1.4.9: named functions and keys, serialised pairs; §1.4.11 |\n"
    "| a falsifier whose reader could not see the thing it counted (the arc base read 0 for everyone; a stance counter read the wrong label) | §1.1 observer; §1.2 pt 4's observer-repair round |", '§1.4.10')

# ---- §1.4.11 write sets
W = '§1.4.11'
rep('H004,H005,H144,H200', "| `T0` | `.github/workflows/valoria-ci.yml`, `conftest.py`, `engine/engine_params/mb_contact.json`, harness/arc.py (T0.02), `hole_register.yaml`, `references/id_reservations.yaml`, `references/mb_contact/duel_grid.json`, `tests/_realm_goldens.py`, `tests/test_cr27_lie.py`, `tests/test_cr37_deposition.py`, `tools/calibrate_mb_contact.py`, `tools/ci_golden_modes_check.py` |",
    "| `T0` | `.github/workflows/valoria-ci.yml`, `conftest.py`, `engine/engine_params/mb_contact.json`, harness/arc.py (T0.02), harness/regard.py or `harness/aperture.py` (T0.04: the home is chosen at the open), `hole_register.yaml`, `queries/person_q.py` (the `telling_hearers` docstring only), `references/mb_contact/duel_grid.json`, `tests/_realm_goldens.py`, `tests/test_cr27_lie.py`, `tests/test_cr37_deposition.py`, `tests/test_scene_sequence.py`, `tools/calibrate_mb_contact.py`, `tools/ci_golden_modes_check.py` (`references/id_reservations.yaml` left the row: the adopting commit lands the blocks, §8) |", W)
rep('H048', "| `R01.readers` | `harness/aperture.py`, `harness/arc.py`, `harness/arms.py`, `harness/chronicle.py`, `harness/storybar.py`, `harness/strife.py`, `queries/person_q.py` |",
    "| `R01.readers` | `harness/aperture.py`, `harness/arc.py`, `harness/chronicle.py`, `harness/storybar.py`, `harness/strife.py`, `queries/person_q.py` (`harness/arms.py` moved with B51.13) |", W)
rep('H048,H108', "| `R01.motion` | `arrangements.yaml`, `boot/realm.py`,",
    "| `R01.motion` | `harness/arms.py` (B51.13), `harness/arc.py` (B51.14), `arrangements.yaml`, `boot/realm.py`,", W)
rep('H059,H053', "| `R02.ch` | H-456 and H-317 carriers [ENTRY], `data/fixtures.py`, `decision/choose.py` |",
    "| `R02.ch` | H-456 and H-317 carriers [ENTRY], `data/fixtures.py`, `decision/choose.py`, `queries/world_q.py` (`attention_key`, after S-R08 for `questions_for`) |", W)
rep('H078', "tools/export_oracle_pins.py (new), `verb_table.yaml` |\n| `R04.c2` |",
    "tools/export_oracle_pins.py (new; B41.06, moved from THE COUNT), `verb_table.yaml` |\n| `R04.c2` |", W)
rep('H087', "| `R04.c2` | `data/fixtures.py`, `decision/options.py`, `loop/effects_governance.py`, `loop/predicates.py`,",
    "| `R04.c2` | `data/fixtures.py`, `decision/options.py`, `loop/effects_governance.py`, `loop/predicates.py` (`_req_confer`, S-R04.c2.04),", W)
rep('H083', "| `R04.c3` | `arrangements.yaml`, `data/__init__.py`,",
    "| `R04.c3` | `loop/effects_migration.py` (`_eff_comply`, B28.03), `queries/person_q.py` (`false_items`), `arrangements.yaml`, `data/__init__.py`,", W)
rep('H097', "| `R04.c4` | `boot/realm.py`, `data/fixtures.py`,",
    "| `R04.c4` | `loop/effects_founding.py` (`_eff_raze`, B22.31), `boot/realm.py`, `data/fixtures.py`,", W)
rep('H140', "| `R04.c4w` | `data/fixtures.py`,",
    "| `R04.c4w` | `loop/effects_combat.py` (`field_aftermath`, `_withdrawal`: S-R04.c4.05), `data/fixtures.py`,", W)
rep('H157,H156', "| `R04.c5` | `data/fixtures.py`,",
    "| `R04.c5` | `tools/export_engine_params.py` (B98.38's `--check`), B30.01, .04 to .07's `WHERE` files [ENTRY: read at `81e389745`], `data/fixtures.py`,", W)
rep('H169,H092', "| `R04.c6` | `boot/realm.py`, `cohorts.yaml`,",
    "| `R04.c6` | `harness/scarce.py` (S-R04.c6.03), `modules/settlements/larder.py` and `queries/inputs.py` (`LarderInput`: S-R04.c6.05), `boot/realm.py`, `cohorts.yaml`,", W)
rep('H123', "| `R04.c7` | `data/fixtures.py`, `data/verbs.py`,",
    "| `R04.c7` | `harness/scenarios.py` and `queries/person_q.py` (`_concluded`: S-R04.c7.05), `data/fixtures.py`, `data/verbs.py`,", W)
rep('H182', "| `R05.del` | `architecture/meta/04_CODE_ARCHITECTURE.md`, `conftest.py`, `data/fixtures.py`,",
    "| `R05.del` | the reader sites S-R05.01 and .02 edit: `decision/choose.py`, `loop/witness.py`, `queries/person_q.py`, `pool.py`, `seam/wrappers/mass_battle.py`, `seam/wrappers/sigma.py`, `proceeding.py`, `loop/matter.py`, `loop/effects_information.py`, `rosters.yaml` [from H182]; `architecture/meta/04_CODE_ARCHITECTURE.md`, `conftest.py`, `data/fixtures.py`,", W)
TH = "| `R05.thread` | `boot/realm.py`, `data/files.py`,"
import lib
t = lib.TXT['t']; i = t.index(TH); e = t.index('\n', i)
lib.TXT['t'] = t[:i] + "| `R05.thread` | HELD (threadwork; §7 item C1): its v15 write set stands at `FORK:` of v15 and is not claimed while held |" + t[e:]
land('H179', W)
rep('H198,H193,H190', "| `R06.ch` | PC tradition suite [ENTRY], `cases/exercises/ARC-47.yaml`, `data/fixtures.py`, `data/rosters.py`, `decision/choose.py`, `goals.yaml`, `npcs.yaml`,",
    "| `R06.ch` | PC tradition suite [ENTRY], `cases/exercises/ARC-47.yaml`, `data/fixtures.py`, `data/rosters.py`, `decision/choose.py`, `goals.yaml`, `references/npc_registry.yaml` (S-R06.01's `manner:`, replacing `npcs.yaml`), `harness/decision_spread.py` (S-R06.ch.03), `boot/realm.py` (`seat_cohorts`: S-R06.ch.04),", W)
rep('H224', "| `R08.in` | `data/fixtures.py`, `decision/choose.py`, `decision/options.py`, `decision/score_parts.py`, `queries/world_q.py`, `rosters.yaml` |",
    "| `R08.in` | `data/fixtures.py`, `decision/choose.py`, `decision/options.py`, `modules/social_contest/roll.py` (`obstacle`, S-R08.05), `queries/world_q.py`, `rosters.yaml` (`decision/score_parts.py` dropped: no production code imports it) |", W)
rep('H229', "`tests/sim/gauge_mb.py` (repo root), `tools/ci_golden_modes_check.py` |",
    "`tests/sim/gauge_mb.py` (repo root), `tools/ci_golden_modes_check.py`; and B19.68's `WHERE` files: the goldens, `_conservation.py`, its tests, `engine/engine_params/sim_params.json`, `hole_register.yaml`; `modules/mass_battle/orchestration.py` (`_arc_of`, `_compute_atom_sides`, `_nearest_face`: S-R09.mb.02) and `battle_loop.py` (S-R09.mb.03) |", W)
rep('H228', "| `R09.engine` |",
    "| `R09.kernel` | `valoria-game`'s kernel files; **and, only if GO.04's SHA-256 fallback is taken, this repository's `engine/season/state/draw.py` and `state/ids.py`**, a MOVER of every seeded hash, re-recorded at the next close in its union [from H228] |\n| `R09.engine` |", W)
rep('H078', "| `COUNT` | `data/fixtures.py`, engine/engine_params/oracle_pins.json (new), harness/port_oracle.py (new), `harness/scenarios.py`,",
    "| `COUNT` | `data/fixtures.py`, `harness/scenarios.py` (the oracle-pins files moved to R04.c1 with B41.06),", W)

# ---- §1.5 rules carried
rep('H246', "| **P8 stopping rule (J)** | carried, plus §1.2 pt 4; the `shipped_pin` deselection stays in blocking CI until THE COUNT, with the report-only job beside it (§1.3 (a)) | P15 amended |",
    "| **P8 stopping rule (J)** | carried, plus §1.2 pt 4 with one addition (an observer is shown to read once; a 0 from one not yet shown gets one observer-repair round first); the `shipped_pin` deselection stays in blocking CI until THE COUNT, with the report-only job beside it (§1.3 (a)) | the addition is the maintainer's; a stronger rule is drafted for Jordan (§7 C2) |", '§1.5')
rep(None, "| one open batch per lane; waves; v14 §8.1 to §8.3 | dropped: tracks with named functions and keys (§1.4.9), the merge train | Jordan, 2026-12-14 |",
    "| one open batch per lane; waves; v14 §8.1 to §8.3 | dropped: tracks with named functions and keys (§1.4.9), the merge train; v16 adds no wave 0 (T0 absorbs only EQUAL observer repairs) | Jordan, 2026-12-14; relayed for this draft |", '§1.5')

# ======================= §2 the verb ledger =======================
V = '§2'
rep('H174', "All 72 rows of `engine/season/verb_table.yaml` (names read from the file). State is `trace_verbs.md`'s (seed 0, two seasons, at `454f262b2`): formed / attempted / executed. **Deletion test, for every row not LIVE:** S-R05's closer reads each row at 4 seasons × seeds 0, 1, 2; a row executed at 0 seeds in 2 of 3 is deleted in S-R05's closing deletion group (`ED-IN-0409` (5) as the R-05.b ruling), unless §7 holds its design for Jordan. A LIVE row that reads 0 at a close is reported by that closer and owned by the track that last touched it.",
    "All 72 rows of `engine/season/verb_table.yaml` (names read from the file). State is a **seed-0 snapshot**: `trace_verbs.md`'s (seed 0, two seasons, at `454f262b2`), matched at seed 0 on `a5271c2`: formed / attempted / executed. **At seed 1 (two seasons, `a5271c2`) nine rows cross the LIVE line:** five LIVE rows execute 0 (`commit`, `convene`, `march`, `surveil`, `train`) and four rows below execute (`give` 1, `research` 2, `restore` 1, `tie` 1); 29 of 72 rows execute at seed 0 and 28 at seed 1; seed 2 was not read [from H174]. **Deletion test, for every row neither LIVE nor HELD:** S-R05's closer reads each row at 4 seasons × seeds 0, 1, 2 (never on seed 0 alone); a row executed at 0 seeds in 2 of 3 is deleted in S-R05's closing deletion group (`ED-IN-0409` (5) as the R-05.b ruling), unless §7 holds its design for Jordan. A LIVE row that reads 0 at a close is reported by that closer and owned by the track that last touched it; it is not deleted [from H178]. **HELD rows** (`knot`, `thread_read`, and `tie` while S-R05.05 is held) are exempt until Jordan answers hold-or-delete (§7 C1). The test cannot see a verb that executes and whose product nothing reads (`conspire`, `covenant`, `create_record`): that is the consequence row's shape (`fable_rewrite.md` §C), not this ledger's [from H177].", V)
land('H178', V); land('H177', V)
rep('H127', "`interview`, `issue`, `lie`, `march`", "`interview`, `issue`, `lie` (a spoken lie's false item reaches the sitting: S-R04.c3.07, R04.c3), `march`", V)
rep('H134', "`examine`, `forge`,", "`examine`, `forge` (a false copy of a held paper: B26.09, R04.c7),", V)
rep(None, "`surveil` (1 of 8: R04.c7)", "`surveil` (1 of 8: R04.c7; 0 at seed 1)", V)
rep(None, "`train` (B22.13: R04.c1)", "`train` (B22.13: R04.c1; 0 at seed 1)", V)
rep('H148', "| `accept` | formed 1, attempted 0 | R04.c5 | S-R04.c5.01 (its price paid); S-R08.03's `challenge → accept` row |",
    "| `accept` | formed 1, attempted 0 (seed 0; above 0 at seeds 1, 3, 4 by seasons 2 to 5) | R04.c5 | S-R04.c5.01 (its price paid; the one owner of its effect); S-R08.03's `challenge → accept` row cross-references it |", V)
rep('H108', "| `arrest` | unformed | R04.c3 | S-R04.c3.02 (warrant row); B51.21; B37.11, .12 |",
    "| `arrest` | unformed | R04.c3 | S-R04.c3.02 (warrant row); B37.11, .12; B51.21 (its reach row, R01.motion) |", V)
rep('H112', "| `open_case` | attempted 2, refused 2 | R04.c3 | B28.36; B51.20; S-R04.c3.03 (no self-case) |",
    "| `open_case` | attempted 2, refused 2 (`case.unauthorized`: outside the opener's scope) | R04.c3 | S-R04.c3.06 (declined at formation outside the bench's scope); B28.36; B51.20 |", V)
rep('H140', "| `give` | formed 2 | R04.c3 | B28.02, .33; B23.17 (a place, R04.c4) |",
    "| `give` | formed 2 (executed 1 at seed 1) | R04.c3 | B28.02, .33; B23.17 (a place, R04.c4w) |", V)
rep('H179', "| `knot` | formed 86, offered 0 | R05.thread | B35.30, .28, .24 |",
    "| `knot` | formed 86, offered 0 | HELD (R05.thread) | B35.30, .28, .24 (HELD; exempt from the test) |", V)
rep('H179', "| `thread_read` | formed 4 | R05.thread | B35.07, .17; B36.10 |",
    "| `thread_read` | formed 4 | HELD (R05.thread) | B35.07, .17; B36.10 (HELD; exempt from the test) |", V)
rep('H180', "| `tie` | attempted 13, executed 0 | R05.del | S-R05.05 (revert B25.19, .20, .28 under P8, Opus D3 (e)); then the deletion test |",
    "| `tie` | attempted 13, executed 0 (executed 1 at seed 1) | R05.del, HELD | S-R05.05 HELD with threadwork (it would revert the `tie / knot` split the B35 rows build on, and names no separable commit); exempt from the test until §7 C1 is answered |", V)
rep(None, "| `research` | formed 5 | R04.c7 | B26.12 |", "| `research` | formed 5 (executed 2 at seed 1) | R04.c7 | B26.12 |", V)
rep(None, "| `restore` | attempted 2, executed 0 | R04.c6 |", "| `restore` | attempted 2, executed 0 (executed 1 at seed 1) | R04.c6 |", V)
rep('H137', "| `recruit` | unformed, withheld | R04.c4 | B22.21, .23 |",
    "| `recruit` | unformed, withheld | R04.c4 | B22.21, .23 (`army.recruited` above 0 is their line) |", V)
rep('H134', "| `destroy_record` | unformed, withheld | R04.c7 | B26.10 |",
    "| `destroy_record` | unformed, withheld | R04.c7 | B26.07, .09 (papers carry content) first, then B26.10 |", V)
rep('H112', "**New rows** a position adds face the same test at S-R05's close: `riot` (B38.84, R01.motion), `seize_place` (B23.04, R04.c4w), `weave`, `lock` (B35.11), `mend` (B35.14), `ward` (B35.19) (R05.thread), and the warrant row (S-R04.c3.02).",
    "**New rows** a position adds face the same test at S-R05's close: `riot` (B38.84, R01.motion), `seize_place` (B23.04, R04.c4w), and the warrant row (S-R04.c3.02). `weave`, `lock` (B35.11), `mend` (B35.14), `ward` (B35.19) are HELD with R05.thread and are not added while held.", V)
land('H179', V)
rep('H111', "`withheld_verbs` (`engine/season/data/fixtures.py`) is emptied by R04.c4 and R04.c6's positions above, then deleted by S-R05 (Opus Decision 3).",
    "`withheld_verbs` (`engine/season/data/fixtures.py`) is emptied by R04.c4's, R04.c6's and R04.c7's positions above (B26.06, .10, .13 edit it too), then deleted by S-R05 (Opus Decision 3).", V)
