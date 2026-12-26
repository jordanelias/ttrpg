### 2026-12-24T10:50:06.255Z
Fix-main-checks done. Branch claude/fix-main-checks, head f067eb834, PR #817 (ready, not merged, not subscribed): https://github.com/jordanelias/ttrpg/pull/817
    
    FIXED: export_names --check + 3 names tests; freshness_gate; engine-imports-no-module (4); degree-ladder single owner (3 test files registered as planting degrees, which exempts them); import cycles (notice.py, 4 harness leaf modules, ROLE_OF to registry.py; pure moves); oracle pins (5; ED-GO-0041; only slice1 function lists differ from main); canon_coverage ui_ux row.
    LEFT: export_mb_contact (3): re-measure is owed but the record (H-1325) does not say it is safe now, so not done. mass_battle_partition (5): calibration, H-1523. shift-invariance test (1): fsum fixes it but then S03 Cannae seed 1 ends with no casualties, so reverted; needs investigation. test-lane ratchet: season_loop 47 over cap from your sessions' merged tests; their authors need warrants in references/test_lane_caps.yaml or retirements. Report-only left: mechanics_index_gen paths, quantity vocabulary, lanchester 3/8.
    NOT VERIFIED: engine/season/tests lanes never run to completion (only files touching moved code: same ids as base). PR CI not read.
    FOR OTHER SESSIONS: epistemic.notice/notice_on are now engine/season/notice.py; arc/chronicle/strife/valley pieces moved to consequence.py, act_render.py, strife_codes.py, valley_world.py. oracle_pins.json conflicts whenever main re-records it: take either side, rerun tools/export_oracle_pins.py --build.

### 2026-12-24T11:00:29.042Z
PR #817: PASS block is in the body. Head f067eb834, base b3752b9b1, pushed, nothing uncommitted. No conflict with main df6dcab04 (trial merge only; nothing run on it). PR CI not finished: unit tests, sim regression, compliance, season shards still queued/running; blocking validators, golden, syntax green. Remaining reds all also red on base. Leaving export_mb_contact to L2. Not merging. The session got a PR subscription event I had not asked for; I unsubscribed.

### 2026-12-24T14:06:53.814Z
COMPLETE: PR #817 head da9613f80, main 51b2399fd merged, mergeable=true. L4's _location_closed carried into notice.py; names.json re-exported; pins rebuilt (slice2/surface equal a clean build of main, so main's own pins are stale and this PR refreshes them). Passed: blocking validators, engine/tests, golden, compliance, the names/imports/ladder/cycle/notice tests. Red on base too: test-lane ratchet season_loop 4297&gt;4172. PASS block updated. tests/valoria still running; I will message again only if it shows anything beyond the known 9.

### 2026-12-24T15:48:27.769Z
COMPLETE: PR #844, head 2f19aa7bb, from main 20036d598. One file, engine/engine_params/names.json (event.pardon.denied dropped). export_names --check passes; test_names_chain.py 15 passed. Not merged.