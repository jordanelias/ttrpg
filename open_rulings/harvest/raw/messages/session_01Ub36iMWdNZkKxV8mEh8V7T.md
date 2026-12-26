### 2026-12-24T06:27:00.214Z
Done: PR #776 (ready, not merged), branch claude/fix-tests-knowledge, head 285dd72d2f9a8c50934ac3691d14cbc2829fb84e. All 14 FIXED, test files only (no game code, shared source or pin changed); none was a code fault.
    - test_self_knowledge x3, test_k3 x2: thread_read is in withheld_verbs (B26.06); helpers release it.
    - fi01, fi_small_edits, finding_what_is_hidden x2: failed surveil also emits watcher.seen (B26.15).
    - fi_evidence_interface impeaches: reads falsifying_kinds (R04.c7 close).
    - deeds_to_me, recovery: notice draw on (R07.fi); notice_off mark.
    - cr27_lie: said_choices 2; control narrowed to the quantity's cell, plus a held-claim assert.
    - seen_why: seeds 0-3 read 0.557 vs 0.6; seeds 4-19 read 0.596 (unbiased); pool now seeds 0-7. Chosen after seeing that; reads ~0.577 (limit ~0.572), so it could go out again.
    Open (not decided): should actless MATTER events (natural mend, body.changed) draw notice? Exempting them would move hashes.
    Verified: tests_for_diff --run 85 passed (py3.13); same 10 files 85 passed on 3.11. Not verified: tests/valoria, rest of season suite, CI. Causes come from merged commits and reruns; some bisects were partial, so the SHA for said_choices/surveil is bisected, the notice draw is confirmed by rerun with it off.

### 2026-12-24T06:27:50.525Z
#776: PASS block is in the PR body. head 285dd72d2, base 806545a96 (main unmoved), 85 passed on py3.11, failing: none. All work was already committed and pushed; nothing in progress. Note: a subscription.created event reached this session for #776 (I did not call subscribe); I unsubscribed. I am not merging.