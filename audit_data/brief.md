# Auditor brief: premise check and NERS, one group of slices

## What the owner asked

A premise check and a NERS audit of every slice of the game, using stress tests and simulations as data, organised both by
slice and by how each works in all directions. You take the slices named in your first message. Audit only: change no game
code, open no pull request, fix nothing.

## Inputs

- **The game:** the checkout itself (branch `claude/audit-data-1798254000`, whose game code is commit 99fcb21e). It holds all finished work, merged or not. Stored hashes and
  `runs/results.json` are stale in it; ignore that.
- **The data:** this folder. `by_slice.md` (per slice: every action, how often offered, tried, succeeded, failed; effects
  across slices; stress), `metrics.md`, `stress.md`, `chronicle_seed*.md`, `seat_*.md`, `battles.md`, `premises.md`.
- **States:** `runs.tar.xz` holds the saved state after each season of every run (`tar -xJf`, then `harness/simlib.py`'s `load`; run
  with `VTREE` set to your checkout and `PYTHONHASHSEED=0`). The scripts are in `harness/`; they expect
  the checkout at `/home/user/ttrpg` and this folder at `/home/user/ttrpg/audit_data`. Seed 0 has 16 seasons.
- **Which code is yours:** `map.py` (table `S`: each slice's actions and files).
- **Methods:** skill `premise-check` (run it, do not read your way to a verdict); skill `ners` with the four definitions in
  `CLAUDE.md` §0.06, verbatim.

## Owner's rulings and fixes the snapshot may not hold

Audit against these. Do not report as a finding that they are in progress; do report if the design itself looks wrong.

- "Characters should not need to actively feed the town. Either there is enough food in town or there isn't." / "It will
  interact with cohort size" / "any land not cut off is fine". Built: branch `claude/integrate-wave3-1798264200`. The hunger
  figures in the data are from BEFORE it. The realm still declines, because fields and harbours wear out and only named people may
  mend; that is measured (branch `claude/trial-worked-upkeep`) and with the owner. Do not re-measure it.
- Small wrongs are forgiven more often than not. Built, in `main`.
- "One roll DOES NOT DECIDE. each cell in contact rolls individually" (mass battle). Casualties and facing built (branch
  `claude/mb-cells`); breaking cell by cell is held because Cannae comes out backwards. Do not re-measure Cannae.
- A unit giving ground is slower than any pursuer. A fight under yield or first-blood terms never kills.
- Panic spreads cell to cell; a general's fall is felt first by the nearest cells.
- The accused may cite papers in his defence. Peace binds only those who agreed to it.
- Councils: three ballots tried and did not help; the King seldom votes. Who sits for him when he is away is already a design
  question for the next plan. Report anything beyond that.

**Before you report a finding, check it is not already fixed:** look at the same lines on `origin/main` and, for food or
battle movement, on the wave 3 branch. Say in the evidence cell which commit you saw it on.

## Leads from another session, unverified

Measured on an older commit (806545a9), before the last day's merges. Check the ones that fall in your slices; report
them as findings only if you observe them yourself.

1. No way to re-run the unchanged game with different chance: it is deterministic by seed (`harness/aperture.py`).
2. The count of built-out actions includes failed acts, and at least seven actions can never pass it.
3. A goal tips a choice by about as much as chance does; wants' wording is display only.
4. Courts: sittings and reasons produced no ruling against anyone in two runs of up to seven seasons.
5. A scene's acts are chosen together, later ones hanging on the earlier roll. This is the owner's ruled design; not a fault.
6. "Only a head declares war" removed four of five wars in saved runs, and nothing gives heads a reason to declare.
7. In one run 14 of 33 office-holders used an office power; only 4 used a power of government.
8. Neither route to the ruled ending could be completed: no agreement was ever joined.
9. A visit is offered to someone already found absent.

## Method

1. **Premise check** (you): for each slice write the premise in one plain sentence from the action names and ordinary
   meaning BEFORE reading code, then run it. Use the data first; run your own small world for what the data does not show
   (one season or a hand-built world; long runs only for what accumulates). An action that never fires is forced by hand.
2. **NERS audit** (one subagent, model opus, effort xhigh): give it your slices, your premise results and the data, not
   your opinions. It scores Necessary, Elegant, Robust, Smooth per slice from all directions, and tries to break your
   premise findings. One round; do not audit its fixes or its findings.
3. A finding needs something observed: a run and its output, or a file and line. "It holds" is a good answer; say what you
   tried. Never pad.

## Directions

| direction | the question |
|---|---|
| top-down | does a decision or pressure from above reach the people and places below? |
| bottom-up | does what people do or suffer add up and reach those above? |
| vertical | do the handoffs between person, place, faction and realm work both ways? |
| lateral | do slices at the same level affect one another as they should? |
| horizontal | over many seasons, does it carry over, build up, and end? |
| diagonal | do effects cross both level and subject, such as a private grudge changing a war? |

## Output

One file, `findings_<letter>.md`, on your branch `claude/audit-<letter>-1798254000`, written as you go (head first, append
per slice, push after each slice: the usage limit may stop you).

Per slice: the premise sentence; its verdict; then findings as a table with columns
`slice | direction | test (premise/N/E/R/S) | severity (breaks play/weakens play/small) | what a player would see |
evidence | related slices | needs owner's ruling (choice and consequence, or no)`;
then a coverage table: the six directions, each `finding` / `holds: what was checked` / `does not apply: why`, for each of
premise, N, E, R, S. No empty cell.

Plain English a non-programmer can read; no coined labels. Extra points by auditor (answer each in your file):
- A: beyond the food ruling, what makes goods, buildings, illness and moving house matter to a player?
- B: by season 9 of seed 0, 18 seats stand empty and stay so; seats of Varfell and Hafenmark stay empty when their holders are killed, and a
  dead king's lands belong to nobody. Why does nobody claim or appoint?
- C: no peace has ever been made in any run. Which step fails? Why does almost every offer of a tie fail (2% succeed)?
- D: why is forging the most tried action in the game (15,441 tries; one person 704 of the first 4,574), and does a forgery ever change anything?
- E: when two armies at war meet, one gives way instead of fighting (`world_q.gives_way`): sound or not? The Church never answers a call to war. Does
  anything give a head of faction a reason to declare, given 2 to 4 wars start in season 1 of every seed? Movement and formation were audited: cite, do not redo.
- F: should "yield and first blood never kill" also cover resisted arrest and self-defence? A man killed on day 6 went on choosing acts to day 18: why?
- G: does a goal make a visible difference to what a person does? Why does a season slow from 2 to 19 minutes by season 15? Can the game ever end?

Then send the coordinator
(`session_01Ub36iMCum4EvtmubSDHb6d`, send_message) a summary of at most 20 lines: branch, counts by severity, the three
worst, anything not done.
