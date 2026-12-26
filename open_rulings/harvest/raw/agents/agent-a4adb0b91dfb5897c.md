### 2026-12-26T06:10:38.841Z
TASK (start): You are the one adversarial steelman a design choice must pass before the owner, Jordan, sees it (CLAUDE.md section 0). Read-only. Repo: read the code at /tmp/claude-0/s/129124329607/scratchpad/int2 (the integration tree: main plus the food ruling and the battle-movement change).

The situation. Jordan ruled, verbatim: "Characters should not need to actively feed the town. Either there is enough food in town or there isn't." "It will interact with cohort size" "any land not cut off is fine". That is built (ED-SE-0097, ED-SE-0098). Measured with nobody acting, seeds 0/1/2: the realm still dies out by about season 44 to 47 (a season is a quarter year). Causes measured: producing places (fields, harbours) wear out and nobody repairs them (75-80% condition at season 16, 61-64% at season 24), which cuts harvests; and towns eat salt as well as grain, so salt runs out too. Fewer people then means fewer hands and smaller harvests.
Heads left at season 48 (start about 109): today's yield about 0; both foods x1.25: 6/10/0; x1.5: 34/52/25; x2: 125/142/122 but 27-32 of 37 towns hungry with stores nearly empty; x1.5 with ordinary wear switched off: 127/144/130, first hungry season 48/48/37; ordinary wear off at today's yield: hungry from season 6/15/6. Halving hands per harvest does not help lastingly. War still starves cut-off towns at every value; at x2, three failed harvests in a row starve nobody. NOT measured: what happens when people do act (repair, trade, move), and self-repair as 

REPORT:
{"message": "**Verdict:** the draft (C) stands in substance, but reword it as D below. Do not present x1.5 as settled. I ran nothing. Paths are under /tmp/claude-0/s/129124329607/scratchpad/int2/ unless given in full.

**1. Existing rulings**
- I found no ruling by Jordan on wear, repair or yield. Both numbers are registered guesses (engine/season/hole_register.yaml:130-141, 1015-1026).
- The nearest is ED-SE-0053, ratified as intent only. Its document says a place's condition rises only by a person's act (proposals/2026-09-17-governance-and-holdings-r2/04_MATTER_AND_WORKS.md:1661). \"Places repair themselves\" conflicts with that; \"worked places don't wear\" does not.

**2. The options**
- **A, leave it.**
  - For: neglect is a story, and people do repair.
  - Against: lords would feed towns by the back door. In the runs with people acting, Hafenmark's ruler, Inge Baralta, repeatedly mends a mine herself. The game would also misreport the cause: hunger from worn-out fields reads \"more mouths than food\" (engine/season/queries/world_q.py:2520-2529).
- **B, x1.5 only.**
  - For: it is the simplest change.
  - Against: it only buys time. Unrepaired wear reaches zero in 25 years at any yield, and even x2 ends with most towns hungry.
- **C, x1.5 plus self-repair.**
  - For: it has the best measured result.
  - Against: the test stopped as hunger began. Unchecked 2% yearly growth turns 109 heads into about 138, and C gave 127-144. So food had barely limited anyone, and what follows is unknown.
- **D, a fully worked place does not wear.** Short-handed, it wears in proportion; empty, it wears at today's rate. Storm and war damage stays until someone mends it.
  - For: it follows Jordan's feeding ruling and keeps repair meaningful. It reuses the hands count that already sets harvests (world_q.py:2137-2157).
  - Against: hunger weakens hands, so wear returns in a famine. Limit it to food, salt and mining places, because that count reads \"fully staffed\" everywhere else.

**3. Recommendation: D, plus a higher yield**
- Ask Jordan about the rule, not the number. Use the smallest yield that holds; x1.25 without wear was never tried.
- It is wrong if, over 100+ seasons with nobody acting, heads fall below the start or half the towns stay hungry for years. It is also wrong if failed harvests never hurt anyone.
- Before showing him, read the average condition from the saved runs with people acting (/tmp/claude-0/s/129124329607/scratchpad/sim/runs/seed0 to seed2). If repairs already hold condition up, wear matters less and yield is the main fix.

**4. Facts to correct**
- **\"Nobody repairs them\"** is true only of the idle test. With people acting, seeds 0/1/2 show 46/46/66 repairs in eight seasons, some of them to a cathedral (/tmp/claude-0/s/129124329607/scratchpad/sim/chronicle_seed0.md, chronicle_seed1.md and chronicle_seed2.md; a snapshot from before the food ruling). Whether that is enough is unmeasured. hole_register.yaml:8002, which says nobody tries, looks out of date.
- **Wear is not the whole loss.** It takes 1 point in 100 a season (engine/season/rosters.yaml:2647-2663), leaving 84% at season 16 and 76% at season 24. You measured 75-80% and 61-64%. With nobody acting, the only other cause I found is the storm card, which hits harbours, the only source of salt. A second storm drops a harbour from under 80% to about 10% (engine/season/loop/matter.py:731-744).
- **\"Being emptied ruins them\"** is overstated: at today's rate it takes 25 years. That is too slow for abandoned land and too harsh for worked land.
- **Today's salt yield has almost no slack.** It was set so that a quiet season just makes the salt eaten (rosters.yaml:5982).
- **Year against season:** I found no mismatch. Harvest, need and wear are all per season."}