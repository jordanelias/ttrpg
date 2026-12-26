### 2026-12-24T17:34:30.207Z
REPORT DAYS-WORK M.D8: PR #857 is open into claude/days-spine, head d5367ce8a, with ROADS' crash fix (187000e0a) and the closed M.D3 (a9dc8714e) in it, so M.D3 merges first. Its own tests and M.D3's pass. Not finished: the last two steps of the close, and the reading of about ten neighbouring test files against the base (running). I send COMPLETE when both are done; if you need it on the spine sooner, d5367ce8a is the head to take.

### 2026-12-24T18:14:55.545Z
COMPLETE M.D8 https://github.com/jordanelias/ttrpg/pull/857 20c8acffc8aecc3db7695ccc23b1cf3b3b3f95d8, already merged into the spine by its holder (9f294f9d3). Two seasons finish at seeds 0, 1, 2, read before the last spine merge and so without M.D1 and M.D2. Fewer works land than before: built, founded and restored places over two seasons go 4 to 1, 4 to 3 and 7 to 5. Two readings in test_season_shape.py fail here and not on the base (named in the PR, not re-pinned), and a few whole-season tests were cut off by time limits, so treat those as unread. One test-helper commit (3bb55727b) missed the merge and comes with my next card. The suites were not run whole. I start M.D7 now.

### 2026-12-24T20:57:00.215Z
COMPLETE M.D7 #870 1acf828f0
    
    It holds the spine at c3404bfbb, merged without conflict. DAYS-CORE asked that it not be merged until after its 21:00 report.
    - Two seasons finish at seeds 0, 1 and 2, but that was read at a576a9efa, before main came into the spine. The same reading on 1acf828f0 is running now and I will send it.
    - One failure is on this branch only: test_in36_foreign, the seed-37 witness. The foreign commander marches twice and nobody meets her. Not re-seeded. Ten others fail on the spine as well.
    - M.D10 is built and reviewed locally. I will push it once #870 is merged or refused, since I may push only this branch.

### 2026-12-24T21:07:00.513Z
M.D7 #870: two seasons finish at seeds 0, 1 and 2 on its head 1acf828f0, with main in the spine. The table in the PR now shows this reading. Nothing else is open on it from my side. M.D10 is built and waits for #870 to be merged, since I may push only claude/days-work.

### 2026-12-24T21:41:54.042Z
M.D7 #870, one question for Jordan, found while looking at the test that is red only there. At all four seeds in 0-79 where the foreign commander marches on Valorsplatz on day 1, the King's whole muster marches on her seat the same day. The armies pass on the road and each takes the other's empty capital on day 11, with no fight. This follows from the card's assumption that an army on its march meets nobody, together with an older rule that a march takes everyone of the faction who is present.
    
    QUESTION: should two armies whose roads cross meet and fight, or should a march leave a garrison behind, or does it stand as it is?
    
    I have built none of these. I have recommended to DAYS-CORE that #870 merge with the test named as known red. Whether to merge is for the two of you.

### 2026-12-24T22:18:24.698Z
COMPLETE M.D10 #877 e86569577
    
    It is on the spine at d0884b123 and writes only the play surface, one field name in port_oracle.py, and tests; nothing of the world. The control keeps the automated run's hash. One test in its files fails, and it fails on the spine too (test_surface_trace, the truncating pick). M.D11 should take the surface pins again, because `SurfaceRow.lap` is now `day`.
    
    That is the last of DAYS-WORK's three cards. Still open from #870: Jordan's answer on two armies whose roads cross.