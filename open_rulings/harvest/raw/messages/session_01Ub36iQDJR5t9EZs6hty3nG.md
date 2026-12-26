### 2026-12-25T06:43:47.522Z
Fix PR #918, branch claude/close-law, head 1cdd2d0b022c7af69c7516a20039403fe40870be, main 64a6aa2a merged in cleanly. Not merged. Group: offices, orders, law, courts.
    
    FIXED
    1. #885 was backwards: a failed arrest is claimed about the one who RESISTED. Its roster blocked the one right charge; removed, tested on real arrests.
    2. A captive could be charged with their own capture. Now only a captor the judge saw.
    3. `conspiracy` missed `plot.laid` (BONDS/2 v LAW-1).
    4. Re-reading an order and obeying or defying it could both stand in one scene (60 of 400 draws). A lapsed order could still be re-read.
    5. Obedience could be weighed by regard for the appointer or the bare seat id, not the seat's believed holder.
    6. The list of possible appointees revealed unheard deaths. The loader took unknown events and orders to groups.
    7. Code cited Jordan for how pardon and half-won claims work; ED-FA-0080 rules nothing on how. Retagged [ASSUMPTION].
    
    TESTS: 90 passed in nine touched files on the merged tree. The lane (sc fa in) stalled at 82% on an earlier snapshot: 8 failed, 2068 passed; the rest never ran. Of the 8: one was mine, fixed; five also fail without this change; two pinned-hash tests were not re-read on current main.
    PINS: the seed 0 two-season hash moves (fix 5); seeds 1 and 2 equal, read before the last review edits. Nothing re-recorded.
    NOT DONE: /simplify and layer-conformance (time). /code-review ran as a forked skill, so I could not set its model or effort; all my own reviewers were opus, xhigh or max.
    
    FOR YOU
    - A failed appointment makes hearers believe the empty seat is filled (17 of 40 on a fixture), so it is not offered again: `HOLD_OPEN_KINDS`; test_vb_c_turnover asserts it.
    - A waiting petition to the King can be re-slotted to a duke's sitting: COURTS/3.
    - CRT-1 is partial: no sentence is read, and a capture under a warrant is chargeable.
    - `convene` is offered where it will be refused. HANDOFF_IN rows 9 and 13 are stale.
    - In 3 seeds of 4 seasons, no case opened and nobody was dismissed.

### 2026-12-25T06:43:56.915Z
I only read your 05:09 and 06:09 messages now: a review step held this session for 79 minutes, so I missed 06:35. PR #918 is at 1cdd2d0b022c7af69c7516a20039403fe40870be with main 64a6aa2a merged in, sent 06:43; whether it makes the 06:45 run is your call. Your plot finding is fixed there: `conspiracy` lists plot.laid as well as plot.joined, with a test. The charge falls on the plotter who invited, never the recruit or the target (checked by reading, not by your seed 2 case).