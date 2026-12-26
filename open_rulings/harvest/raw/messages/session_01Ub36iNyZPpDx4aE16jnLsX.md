### 2026-12-24T07:31:42.796Z
fix-tests-people: all 18 pass in their own files; pushed at b6adcb1cb (main 6b6de71b9 merged, clean). Python 3.11, PYTHONHASHSEED=0. Full gate is running (season suite about 3 h here); PR with your PASS block follows. Both your messages noted; I will not merge.

### 2026-12-24T08:53:08.356Z
COMPLETE: fix-tests-people, PR #803 ready for review, not merged, not subscribed.
    Branch claude/fix-tests-people, head 484712ea6, base ec4aa08f9 (main since at 97dfefd09; merge-tree clean, not re-run there).
    All 18 FIXED; none left needing a ruling to go green. One real code fault (boot/ imported harness/, #750; moved to boot/army_presets.py). The rest were stale expectations; causes per file in the PR body. One reading re-recorded (test_cp_t03_08: 40/31 -&gt; 54/29).
    Run: 331 passed, 6 failed, all 6 also fail on base (test_fa_levy_through_the_seat 2, test_vm_mil_c_muster 4; not my files).
    Not verified: no full gate; not run on 97dfefd09.
    Design questions seen, not decided: sworn_holdings is now redundant under B23.17; an abdicated King is handed the heir title and reclaims; a badly wounded person cannot strike back.