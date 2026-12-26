### 2026-12-26T01:03:47.600Z
WAR/1 done: PR #907 is updated (head 11ab41f4, GitHub says mergeable; CI not read; not merged).
    
    FOR A PLAYER: only a head declares war; a head with no soldiers can only call for it, and it begins when a muster-holder commits (A-20). The Confessor's own word no longer makes a war.
    
    FOR JORDAN: in play the Church can never go to war. The Confessor never chose to call one (4 seasons, seeds 0-2). With the call made by hand and 4 seasons of free play after, no Church lord committed at any seed; at seed 0 both Church judges who can muster had heard it and were offered commit. Making them answer is chooser work nobody has been given. Also his call: at_war additionally requires the committer to be a member of the party (already on main, narrower than A-20's words), so a Duchess who inherits the throne can declare for the Crown but not later re-commit or answer.
    
    STORED VALUES, not re-recorded: two-season seed-0 hash 82bf1b6a… (main) -&gt; 31273e09… (refused declarations); results.json _trace_counts via test_w15 (green on main, red here); test_cp_t03_08 (red on main too, reads differently here); oracle_pins registry hash; season_loop lane +5 tests. go07x2, task_draw, 24d_i, sc02, scene_sequence, scene_store are red as on main's list.
    
    Said in the PR: A-20 overrides A3/V6's "wrong if"; at_war's docstring and the test match.
    
    #915 is still open, and already conflicts with main (options.py, person_q.py, verb_table.yaml, season_registries.json). Whichever of #915 and #907 merges second needs main merged in and season_registries.json rebuilt.