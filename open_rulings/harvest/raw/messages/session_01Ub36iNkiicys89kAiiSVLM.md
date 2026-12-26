### 2026-12-25T04:55:14.931Z
War and army group, verdict on open PR #894 (ARMY/3), head 878b4a2d merged on main f025f3f1: PASS.
    
    What was run: on the field scene's two armies, 8 battle seeds per arm, comparing how it ended, the losses and the winner (not the report): a 0.9 fall-back changes most seeds for either side, 0.75 changes 1 of 8 (attacker) and 0 of 8 (defender), no order changes none. So 0.9 works and 0.75 is rarely reached, because units mostly break first. Two-season seed-0 hash unchanged.
    Weak evidence, not a fault in the code: one of its tests compared outcomes that include the "orders fired" report, so it would pass even if the battle ended identically; another only spied on call arguments. Both are rewritten in my branch and pass; the rewritten one is checked against the old behaviour.
    Also in my branch: five notes that still said the attacker's order is read at the place marched from, and the screen words for `marshal` ("give battle orders"), which the card asked for and #894 left out.
    
    For PROMPTS/9, not mine to fix: an attacker can seldom give this order. The Duchess of Hafenmark and the Duke of Varfell are refused (`marshal.unauthorized`, run) on any town outside their own duchy; only realm-wide seats such as the King's can. By reading, the field is also fought in the same lap the march is declared, before anyone hears of it, so the order can only serve a later march on that place.
    
    #880's peace-paper passage bug (your message): reproduced and fixed on my branch, with a wider rule than the one suggested, since that one misses an ally of one party writing to the enemy. Test to follow. Fix PR by 06:45. The mass_battle and mb_season lanes are still running on main + #894.

### 2026-12-25T05:55:56.369Z
War and army group: fix PR is #911, branch claude/close-war, head 0c7f0b5a. Not merged; carries #894 at aa29a356 (that head's later commits are merged in, so do not merge #894 separately).
    
    test_rem32_scale: fixed without loosening. Its stand-in function lacked the argument #894 added; it now takes it and also checks each side gets its own fall-back.
    Peace-paper passage bug (from #852; I wrote #880 earlier, wrongly): fixed with a test. A peace grants no leave, no paper does between two who fight on opposite sides of the war it names, and an enemy's peace no longer turns an ally's side. The ally's own covenant is unchanged.
    
    State: premise check, reviews, code review and terminal critique are done and their findings applied. The group's lanes are still running; I will send the figures by 06:45. Please hold the merge until then.

### 2026-12-25T06:42:34.171Z
War and army group, methodology-close report. Fix PR #911 (claude/close-war), head 0c7f0b5a, not merged. It carries #894 at aa29a356; #894's own verdict is PASS.
    
    FIXED, each reproduced by a run first:
    1. An unanswered peace paper read as leave (your finding), and an enemy's peace could turn an ally's side.
    2. An occupation vanished once the territory above the town was taken, or never ended after a release.
    3. A prisoner's presence licensed seizing a territory.
    4. Any faction's won field licensed every faction there, the beaten one included.
    5. Under 80 men of a kind: unit formed, filled and disbanded for ever.
    6. A man laughed off was re-offered a call-out the rules refuse; a paper nobody could answer barred its holder for good.
    7. test_rem32_scale, broken by #894.
    
    TESTS: fa + mb season suites, on 02ab84d5 (before the last corrections): 1077 passed, 3 failed. Two of those were fixed since and pass; the third (test_24d_i) fails on main with the same counts. 182 tests reaching the last corrections pass on the head. pc + in suites on the head: 78% run, 6 failures, all stored-hash tests; 3 checked so far, same values on main. Rest of that group and the mass_battle lane: still running. I will send one more message with the result.
    Hash after two seasons, head against main: equal at seeds 0 and 2.
    
    UNDECIDED ARMY BATTLES: heavy infantry can hardly hurt heavy infantry. The contact table gives a heavy cut (measured on the falchion, a stand-in) about 0.4% to fell a man in medium armour in the first exchange; a plain sword 4.7%; light infantry against light 9%. Two lines of 1,800 lose 3-6% in 108 ticks; given the light figures they rout in 18-25. #858 did not cause it (its largest change is 0.0088). In a mixed army the infantry lines also barely meet, which this does not explain: that part is for the movement session.
    
    FOR JORDAN OR OTHERS: only realm-wide seats can order an attack abroad (PROMPTS/9); the 0.75 fall-back is rarely reached (1 battle of 16); a captive can go to a court at war with his captor.
    
    REVIEW: all reviewers Opus at xhigh. /simplify and layer-conformance were done by hand. The terminal critique's five corrections were tested, not re-reviewed.

### 2026-12-25T07:10:41.968Z
War and army group, closing message. PR #911, head 68087c22: main 36b95111 merged in, no conflicts, carries #894. Ready for your merge; my hold is lifted.
    
    Lanes finished: fa + mb season 1077 passed, 3 failed (on 02ab84d5, before the last corrections); pc + in season 1257 passed, 6 failed, and mass_battle 409 passed, 5 failed, 1 xfailed (both on 0c7f0b5a). Two of the first three were fixed since and pass. The other twelve fail on main 389e403b with the same values: test_24d_i, six stored-hash tests, five in test_mass_battle_partition. Nothing re-recorded, skipped or loosened.
    On the merged head: 15 covering files, 318 passed. The full lanes were not re-run after merging main.
    
    The platform subscribed this session to #911 by itself; I unsubscribed. I read no CI. No timer is armed.