### 2026-12-24T09:28:12.179Z
STOPPED claude/army ARMY/1: may I add ~8 lines to engine/season/harness/field_scene.py (outside the card)? The quarter-strength armies turn 4 test_field_scene tests red (green on base); the fix (each scene commander sets war footing and musters) passes all 10. Pushed at d13a35b1, PR not yet open.

### 2026-12-24T10:50:06.255Z
COMPLETE claude/army 822 292484a57d27474060cd9831f804dea0da24d0e0 (ARMY/1; harness/field_scene.py is outside the write set, as you allowed; PR notes a likely defect: NPC commanders may not re-offer order_unit for ~20 seasons, needs an owner)

### 2026-12-24T15:05:39.111Z
COMPLETE claude/army 822 bce0c75788070c88165c77016da585ce10adb46a (ARMY/1, main e02f62a2 merged incl. #817). Drain guard fixed (world built with no army, no assertion changed). go07 old digest, cr81 step-off and sc02 wrapper are the BUILD[0] pin, mover this item: 3f30ee6e -&gt; baa6847e. go07 world-did-not-move is red on main too.

### 2026-12-24T17:55:05.179Z
COMPLETE claude/army 822 4739003038d5c8f10954dcd2caefb67c7ee1e12d (ARMY/1; both guard reds fixed, no guard edited). tests/valoria: 15 failed, 1128 passed; 14 are red on main too. The one that is mine: test_oracle_pins::test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes (stored result, same build mover as the BUILD[0] pins).

### 2026-12-24T18:33:54.033Z
REPORT army the test_g2_token fix is built and tested locally (13 pass, build hash unchanged, test unedited), not pushed: this session may push only claude/army, which is PR 822's branch. Tell me when 822 merges and I open it from there at once; or say to add it to 822.

### 2026-12-24T18:53:44.803Z
COMPLETE claude/army 822 b77f05557975458964502452009b28115666174b (token fix added as its own commit, named in the body; main 7a84f3c7 merged; test_g2_token + the two guards + army_record 56 passed; nothing else re-run on this head).

### 2026-12-24T22:08:05.647Z
STOPPED claude/army ARMY/4 (pushed 1c2164ea, no PR): card's wrong-if fires. Seed 0, Crown attacks from s_001, 6 field seeds vs Altonia and vs a Church territory: main with armies Lost 6/6, ARMY/4 Drawn 6/6, no army Won 6/6 and 4/6. Likely cause: levy takes role Reserve and never closes (registry ROLE_OF, outside the write set). May I change that role (or what?), or ship ARMY/4 as is (whole armies, every able faction; 21 tests pass)?

### 2026-12-24T22:47:14.377Z
COMPLETE claude/army 882 6988c14298cafcb9698e307174db64ccda7287a8 (ARMY/2; 541 passed, 6 failed, all red on main; hash equal). ARMY/3 is the last card I can do without ARMY/4: I am building it locally and will push when 882 merges.

### 2026-12-24T22:57:15.032Z
STOPPED claude/army ARMY/3: its wrong-if fires. The order is now read for the target and reaches army units (25 tests pass, hash equal), but a 0.5 fall-back never changes a field I tried: units rout at about 10% losses at most. Ship the read path as is (PR after 882 merges), or hold it? Not pushed: claude/army holds 882.

### 2026-12-24T23:15:38.142Z
REPORT army ARMY/3 held, not pushed. The two numbers: a unit part breaks at 15-30% losses (drawn per part; your 2026-07-23 ruling); a marshal's fall-back order fires only at half strength (50% lost) or a quarter (75% lost), so it comes after the break and never happens. Choice A: fall back earlier, e.g. at 90% or 75% strength (10% or 25% lost): units leave the field in good order before breaking; at 75% only in bloodier fields than I saw (a side lost at most about 10%; single units not measured). Choice B: keep the shares and make units break after 50% losses: every battle runs longer and far bloodier, against that ruling. I suggest A. Stopping here.

### 2026-12-25T03:03:59.414Z
REPORT army claude/army pushed at 65ddf116: the held ARMY/3 commit only (on top of merged #882), no PR; ARMY/4's work is at 1c2164ea in main's history (added then reverted).

### 2026-12-25T03:49:19.539Z
COMPLETE claude/army 894 878b4a2dc5240e0ed18945e3e7b5fc2585ba39f6 (ARMY/3, choice A 0.9/0.75, "approved for now"; wrong-if no longer fires; 283 covering tests pass, hash equal; full suites not run and no methodology-close).

### 2026-12-25T04:48:03.804Z
REPORT army ARMY/4 not rebuilt: its wrong-if still fires (seed 0, 6 battle seeds per field: attackers with an army won 7/36, without 15/36).
    Army attacks run out of time undecided (about 3% losses each, 108 ticks) where the same unorganised attack routs in 10; levy role Reserve or plain line gives identical results.
    The fault is in how army formations fight, outside the card. Now running the close on #894; sha to follow.

### 2026-12-25T05:24:52.352Z
COMPLETE claude/army 894 aa29a356705984741b120b2f978e15412fce155d (ARMY/3 after methodology-close with opus xhigh reviewers; 298 covering tests pass, hash equal). Caveats in the body: 0.75 never changes the defender's battle (6 seeds); an attacker can seldom write an order. ARMY/4 stays unbuilt, wrong-if fires (my REPORT).