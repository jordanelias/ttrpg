### 2026-12-26T01:58:36.133Z
COMPLETE: FEED/1, PR #925 (head 30e52101, base 4c12e344), ready for review, not merged. Full PASS block and readings in the PR body.
    
    FOR A PLAYER: levies ask for next season's need instead of one unit (up to 46 in an acting run); crowds grow by a draw per head, not all in season 4, and not in hungry towns (seed 0, no acts, heads 110→112 over 4 seasons; base jumps to 136). The famine reading is NOT improved: 30 of 37 towns starve by season 4 with no acts (base 31), and with no acts population falls 157→133 by season 8. No levy succeeds yet with acts (all unlicensed or refused): waits on HEAR.
    
    STORED VALUES MOVED, not re-recorded: two tests pinning the old stake 0.5 (test_obstacle_form:574, test_vm_mat_b_stores:366, now red); runs/results.json (test_w15, shipped_pin); oracle_pins.json (season_registries hash; lists the deleted quiet_since); arc seed-0 hash 82bf1b6a→cc1f73f1; season_loop lane count +3.
    
    NOT DONE / NOT ESTABLISHED: whole season_loop lane not run. test_field_scene two-policies failed once in a 739-test parallel run; passes alone and file-serial on both trees; cause unknown. Once HEAR licenses levies, each larder is asked the whole need, so a lord with many larders can over-take: check that in the merge.
    
    ONLY JORDAN: growth_rate 0.02/head/year (drafted); stakes_ob.requisition 0.1 (drafted). Even so only lords with pool 11+ succeed more often than not; pool 7–8 still fail over 60%, which only the verb's base difficulty (outside my card) would change.

### 2026-12-26T02:06:36.630Z
FEED/1 correction applied; PR #925 head 1fd39ced, body updated, not merged.
    (3) dropped: stakes_ob.requisition back to 0.5, H-428 back to base; the two stake-pin tests pass again.
    (1) unchanged and matches "from the fall between stores: claims", with two additions: it takes the largest want of the past year (a single last fall under-asks after a levy is eaten), and counts a shortfall claim when the store ran dry.
    (2) new test: two crowds grow at the shipped 0.02 within 8 seasons, in different seasons. In the realm itself growth is very small: seed 0, no acts, 2 heads born in 8 seasons (seasons 2 and 4), none once famine sets in.
    7 covering files: 186 passed; no further suite run; this last commit was not reviewed.
    CI: the PR was auto-subscribed and check failures arrived for the earlier heads (Validators, Validator Unit Tests, Season Loop rest shards). I unsubscribed and did not read them, so whether they are only the moved stored values is not established.
    Stored values still moved: runs/results.json (test_w15), oracle_pins.json, arc seed-0 hash 82bf1b6a→cc1f73f1, season_loop lane count.

### 2026-12-26T02:29:34.249Z
Both repairs on #925 done; head f4462416, body updated, not merged.
    1. Stake: already reverted in 1fd39ced (0.5); test_obstacle_form and test_vm_mat_b_stores pass unedited. Levy odds as they stand (65 lord–larder pairs, season 1): fail 57% asking a third of a larder or less, 64% two thirds, 71% all.
    2. Over-take: each larder now asks only its share of the one need (licensed first, then id order); no share = no levy. Test with four larders. In play (seed 0, 5 seasons) every lord's season total was at or under the need. A first, stock-ranked order over-asked (68 vs 57) and was replaced.
    Two things the amount branch cannot do: (a) net off what he already asked, so news of an earlier larder falling mid-season can push the total past need by that fall (not seen after the order change); (b) several officers levy for the SAME store (terr_T1), each toward its whole need, so together they can ask several times it. That needs a decision or a different owner than the amount branch.
    Checks: 229 passed across 9 levy/pin files, then 54 after the order change. These commits were not reviewed; no whole-lane run; no CI read.