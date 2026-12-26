### 2026-12-25T06:08:10.531Z
COMPLETE claude/close-inst #914 47afb5fd69c12d12c4b94741447ab19fc3e173c5 (not merged; merges clean into main 389e403b; https://github.com/jordanelias/ttrpg/pull/914)
    Instruments group closed as one change: blind predictor, premise runs, 6 reviewers, 1 antagonist, /code-review, simplification read, Layer-1 check, 1 terminal critique. All reviewers Opus at xhigh.
    Play is unchanged: 3 seasons at seeds 0, 1, 2 hash EQUAL to f025f3f1. Covering test files pass; the one red (in62 cast_stratum_pursuit_share) also fails on f025f3f1. Full suites not run; head is [skip ci].
    
    LOOSENED TESTS: yes, five places, none hiding a proven game fault, all tight again: #781 in62 null; #776 surveil helper; #817 three files exempt from the degree-ladder sweep; #867 third-faction King and the restart of the quiet count; #823 unrelated captive. Left as they are: #776's notice_off in test_recovery (see NOTICE) and #793's activity floor 200 to 150 (moved by Jordan's ruling).
    FIXED, each reproduced on main first: giving up any commitment restarted the ending's quiet count; a dead declarer's war vanished, so the game could end at once; treaties did not count toward the ending (R21; #867 left that for ACCORD); governance_spine ended a season early; a capture after the peace reopened the war; a ruler's conversion cut no regime (R5); a commander who arrived and razed in one season was stranded.
    
    MERGE ORDER: #914 conflicts with these closes, all small.
    - #910 (goods): its accord_parties is the key set of my accords_in_force; keep one. I left the occupation readers to #910 and #911, which also rewrite the same functions as each other.
    - close-people: my faction-only filter in _settled covers its new clause there. After the merge, check that a word given again on an accord's terms does not restart the count.
    - #911: world_q.py. close-content: one note in rosters.yaml, then re-export season_registries.json.
    FOR OTHERS
    - #910/#911: _occupation_opens reads a dead commander's faction as none, so that occupation still vanishes; use seat_faction(rd.w, a.via).
    - WAR: troubles() keeps a war standing after its declarer loses the seat, though at_war says there is none; that blocks the ending.
    - NOTICE: a natural recovery is noticed as a covert deed, so a healed person can still be believed wounded. Fixing it moves play.
    - PROMPTS: failed_harvest_at (DTH-1) still has no caller. PINS: 3 new season_loop tests; oracle_pins.json was already stale on main.
    #857 IS NOT ON MAIN, only on days-spine. For DAYS, read at 7027f461, not run: (1) calendar.py work_due calls reach_query without the sittings, so a judge at long work silently loses a judgment on an absent party; (2) a sitting attended without acting does not lengthen the work; (3) _set_to_work does not ask about custody on the last day, so work lands though its doer was arrested that day; (4) test_g2_token no longer sees work_due's token.
    #895: no ledger row lost, 0 citation violations. It also carries #769's CLAUDE.md rule (critique before Jordan sees a proposal), which its body does not mention.