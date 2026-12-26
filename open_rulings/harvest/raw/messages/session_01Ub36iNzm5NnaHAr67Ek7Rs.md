### 2026-12-24T23:51:31.616Z
COMPLETE claude/premise-news 63f157d5c4e674a6a67bcb627acde422ac21b719
    PR https://github.com/jordanelias/ttrpg/pull/884 (into main, not merged).
    
    VERDICTS
    NEWS/1 follows. #786's "no observable effect" note on forgery quality is wrong for the built realm's pools (7-16): better forgeries are harder to detect there. At pools of 4 or less the ceiling flattens it.
    NEWS/2 follows. NEWS/3 follows when run by hand and when offered; never handed to the concerned person in one seed, 2 seasons.
    NEWS/4 DEPARTED at a rally; fixed. NEWS/5 follows for a same-season sighting only.
    NOTICE/1, 2, 3 follow. OFFER/6 tell: the preference for fresh news in #838's title is not on main (taken out before merge). INST-5: same hash with the cache on and off; speed not re-measured.
    Slice: a deed reaches someone absent and changes what they are offered, and the realm's acts differ with telling on. There is no disbelief.
    
    FIXED
    A rally now leaves the argued point with exactly the hearers it moved. Changes rally outcomes only; the 2-season realm hash is unchanged on seeds 0-2. No pin or stored hash edited.
    
    NOT FIXED
    An earlier-season sighting does not expose a lie; an honest teller with old news is flagged (claims carry no observation time); a report from a hated teller is believed if nothing contradicts it; stale interview notes, and interview's `said` is read by nothing. hole_register.yaml not edited.
    
    QUESTIONS FOR JORDAN
    1. Restore tell's preference for news the hearer did not witness? It moves test_r7_m6's total control arm 90 -&gt; 124, past the shipped 120.
    2. Should a report from a discredited or hated teller be disbelievable with nothing to the contrary?
    3. Whom does an account of a deed concern: the person done to (now), the doer, or both?
    4. Should claims record when they were observed?
    
    TESTS: season_loop lane 4333 passed, 1 xfailed, 16 failed; the same 16 fail on main a39b9021 with identical assertion lines. Full tests/valoria suite not run.