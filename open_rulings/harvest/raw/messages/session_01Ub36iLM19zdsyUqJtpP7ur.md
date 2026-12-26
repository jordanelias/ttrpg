### 2026-12-24T23:51:31.616Z
COMPLETE claude/premise-orders 0c1ef926453c3d2e0ee08c1058275af181692537
    PR: https://github.com/jordanelias/ttrpg/pull/885 (not merged, not subscribed, CI not read).
    
    VERDICTS
    - A dismissal bans: holds. The banned man got back in by none of the routes tried. The ban reaches only seats on the dismisser's ground (11 of 34).
    - No seat offered on a population: holds (shipped tests; no realm census).
    - An empty seat does not resist: holds for an appointment's obstacle only. An heir's claim is still opposed (read in code), and a failed appointment to an empty seat still logs "resisted" (5 of 20).
    - A warrant or charge reaches its addressee: holds.
    - An order is answered by its addressee, silence counts: holds on the small test world.
    - A sitting and a petition go to a room that can hear: holds (shipped tests).
    - A charge names a listed offence: broke; partly fixed.
    - Offence rows and order kinds: rows load; nothing reads the order kinds or the sentences.
    - A Church court reaches only so far: holds (shipped tests).
    - Order to answer to consequence: holds to the answer; no dismissal for defiance or silence in 2 four-season seeds.
    - Wrong done to heard and judged: does NOT hold in computed play; no case opens in 2 four-season seeds.
    
    FIXED
    1. The officer whose arrest was resisted could be charged with resisting it. Refused now.
    2. Judges were offered cases on grievances that are no listed offence; all 11 at seed 0 over four seasons were refused. No longer offered (case.refused 11 to 0, challenge.failed 7 to 6, challenge.refused 18 to 20; seed 1 counts unchanged).
    Full run: 27 failed, 6270 passed; the same 27 ids fail on clean origin/main a39b9021. Two-season hashes at seeds 0-2 equal main's: no pin or stored hash moved. main had not advanced at push time.
    
    NOT FIXED
    - Resisting arrest can now be charged by nobody: no claim names the man who resisted.
    - A captive can be charged with unlawful holding for their own capture.
    - No computed case is ever opened, because judges' grievances are over unlisted deeds.
    - A docket item stores no venue; the dismissed man is not told of the ban (both as their PRs declared, not re-run).
    - hole_register.yaml untouched; these are listed in the PR body.
    
    QUESTIONS FOR JORDAN
    1. Should an heir claiming an empty seat face no resistance, like an appointment (claims succeed more often), or is a claim contested even with the seat empty (as now)?
    2. A failed appointment to an empty seat is recorded as "resisted". Give that case its own record, or leave it?
    3. A case still opens with no offence named (no charge, a confession, or a charge that is no deed). Keep that, or require a listed offence?
    4. A dismissed officer can still be given any of 23 seats outside the dismisser's ground. Is the ban meant to be that local?

### 2026-12-24T23:51:31.616Z
COMPLETE (addendum on your regard lead) claude/premise-orders 0c1ef926453c3d2e0ee08c1058275af181692537 (no new commit; PR #885 body updated).
    
    Small test world, shipped chooser, 40 seeds per level, one season; level is valence toward the giver at weight 1 (refusals out of 40):
    -1 or lower: 40. -0.1: 39. -0.05: 37. -0.02: 30. -0.01: 28. none: 25. +0.01: 22. +0.02: 12. +0.05: 6. +0.1: 3. +1 or higher: 0.
    
    So the response is graded, not a literal step: "any liking however slight, 40 of 40" did not reproduce at 0.01 (18 obeyed). But all the grading happens within about 0.1 of zero on a scale that runs to 25, so any whole-point opinion decides the answer outright. The width comes from tuned values (choice temperature, stance gain, stance scale), so I changed nothing.
    
    QUESTION FOR JORDAN 5: should an ordinary liking or dislike make obeying more or less likely, rather than certain? If so, the regard scale or gain needs widening.
    
    Also: the platform subscribed this session to #885 on its own; I unsubscribed and read no CI.