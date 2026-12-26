### 2026-12-24T09:17:50.430Z
STOPPED MAP-1 (nothing pushed): X agreed no flag for an unpeopled place, so S-101..103 would get buildings (venues type), dwellings, a garrison and harvest sites from boot/realm.py, and T15 has no site_endowment row. Question: may MAP-1 add `unpeopled: true` to those three geography rows and edit boot/realm.py::build_realm so such a place gets no quarters, buildings, garrison, training or endowment Sites (SIT-1(b) then endows the three ruin kinds)? Carrying on with PLC-1..4 and SIT-1(a).

### 2026-12-24T09:46:52.797Z
STOPPED PLC-1..4 (pushed: claude/content-places, -plc2, -plc3, -plc4; no PRs yet): may I update 3 tests that don't read venue fragments: test_cr106_church_sites::cr106_3 and cr106_4, and test_governance_build::24d_i_the_realm_mint_adds_sites (count/strip fragment `site:` rows too)? Without that the site rows must go. (test_endowment uniform Site-id digest also moves: a stored result, left red under failing:. Separately, S-031 keeps its Royal Court: a block can only add; say if PLC-3 may add `drop:` to _settlement_block.) SIT-1(a) PR follows.

### 2026-12-24T11:00:29.042Z
STOPPED MAP-1 (pushed claude/content-places-map1): the ruins make T15 a "settled" territory nobody holds, so peninsular sovereignty can no longer be reached. May MAP-1 (a) exclude `unpeopled` places from the `settled: true` selector in queries/world_q.py (SPANS' ending code, ~3 lines), and (b) skip unpeopled rows in the settlement loops of test_endowment (3 tests) and test_cr106_church_sites::cr106_3? Without (a) I advise not merging it.

### 2026-12-24T15:25:06.325Z
COMPLETE SIT-1 842 508c1ad5fc964eedd7a4a180f9a7bb43be4c2824 (part a only; part b waits on MAP-1). PLC-1..4 and MAP-1 are built and pushed; their tests are running.

### 2026-12-24T15:38:01.746Z
COMPLETE PLC-2 843 1f3540ce2ae042ee34242b954f8b1759e9446f4e (merges cleanly into current main).

### 2026-12-24T16:26:54.136Z
COMPLETE PLC-3 848 b05bd66d1ebf59405969a9183b4e8918a79ee4dd (merges cleanly into current main).

### 2026-12-24T16:26:54.136Z
COMPLETE PLC-1 849 29b1ebb7ca49a9f8638c1b7bd7f17f9709f531fb (merges cleanly into current main). PLC-4 and MAP-1 are testing.

### 2026-12-24T17:34:30.207Z
COMPLETE PLC-4 859 65d1d67d45000beb70f22cf47d078e6758a27cf8 (merges cleanly into current main). MAP-1's wider tests are done; measuring it, PR next.

### 2026-12-24T17:45:47.748Z
COMPLETE MAP-1 860 4612b7ac6e675aa42ea8dffa22a1d366d9434970 (merges cleanly into current main). All of MAP-1, PLC-1..4 and SIT-1(a) are now up: 842, 843, 848, 849, 859, 860. SIT-1(b) waits on 860 merging.

### 2026-12-24T17:55:05.179Z
Stacked and pushed: PLC-1 (#849) 29b1ebb7ca49a9f8638c1b7bd7f17f9709f531fb · PLC-2 (#843) ec9ae4dc9794c170a4be786807d62548b1834a52 · PLC-3 (#848) 2181aae09fb7e6d5a279ac75cf360051990928f1 · PLC-4 (#859) c5d797a7e59355a0e940ce1d1353160deaa4423a. Merge in that order; only season_registries.json conflicted, re-exported. SIT-1 #842 fix next.

### 2026-12-24T18:14:55.545Z
COMPLETE SIT-1 842 f0af6f2414aa56f9b797871951cbf2a43a444b39 (main 7a84f3c7 merged). Cause: my S-008 override took away Tiefental's seam, which pays GOODS' court dwelling; the override is dropped. test_in45 passes, no test loosened there. In the files run, only the stored build hashes and the go07 census fail (the census also fails on base). PR body figures being re-measured.

### 2026-12-24T18:33:54.033Z
#842's description now matches head f0af6f24. SIT-1 part (b) is built on claude/content-places-sit1b (0faf8053, stacked on MAP-1; 65 passed in the files run); no PR until #860 merges. No full cover run or review on (b) yet. Tell me when #860 is in.

### 2026-12-24T20:07:37.132Z
Re-stacked on main 872b084d, merge in this order: PLC-1 #849 cbcf767a3d927f20cad5c88d402776f720afcc87 · PLC-2 #843 15cd21d910b439769123b9eb18d3a08f42190f1e · PLC-3 #848 f578412a5d5957b90cdc46ff3f8bf94c6f4c044b · PLC-4 #859 96dd8730177d1b0bde942d99d19b5d7b032c8394. Fixes: each card's test now leaves out only its own fragment; test_uniform_mints_todays_site_ids keeps the stored digest on the type-row world and asserts the shipped ids are exactly that plus the fragments' Sites. On the PLC-4 head, 12 files covering the cards: 149 passed, 1 failed (governance 24d_i_a_dwelling, failed on base before; not re-run on 872b084d).

### 2026-12-24T21:48:02.926Z
PLC-1..4 still merge cleanly over a39b9021 (stacked head merged there: exporter --check OK); shas unchanged. SIT-1(b) is merged with main; testing and one review now, PR in about two hours.

### 2026-12-24T22:47:14.377Z
COMPLETE SIT-1(b) 883 483d32cd88d4601e8af496739110cfd8bb53ab44 (main a39b9021 merged; 10 failures on the branch, the same 10 ids on main). All my cards are now up: #849, #843, #848, #859 (merge in that order) and #883.