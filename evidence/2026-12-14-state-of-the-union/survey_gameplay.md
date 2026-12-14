# Survey: Valoria gameplay as it runs, versus intent, and what remains
Tree: `81e389745` (main, 2026-12-14). Instruments run here, one at a time: `m1_acceptance --summary`, `register --requirements`, `aperture 2 --seeds 0 1 2` (3 min a seed), `chronicle`, `strife 2 0 --strands`, `storybar --null-scenes`, `play_surface`, and my own 4-season probe (scratchpad `probe.py`, seeds 0). Failed: `corpus_run --seasons 2` hit the 600 s timeout with no output, so no corpus numbers. Everything below is observed unless marked unverified. Seed counts are small (aperture: 3 seeds x 2 seasons; probe: 1 seed x 4 seasons).

## 1. What a run produces
Realm at build: 86 persons, 33 seated (aperture header, all seeds); `m1_acceptance` reports 76 offices and 244 persons across its 26 test realms. Four-season probe, seed 0:

| season | events | of which `claim.deposited` | acts resolved (cumulative) |
|---|---|---|---|
| 0 | 13,160 | 12,280 | 515 |
| 1 | 17,434 | 16,558 | 975 |
| 2 | 21,446 | 20,516 | 1,409 |
| 3 | 21,074 | 20,084 | 1,867 |

About 95% of the log is witness bookkeeping; the world's own happenings are ~900 events a season. Persons stay at 86 throughout: `person.died` 0, no births. Over four seasons: `office.established` 8, `tenure.opened` 5, `tenure.closed` 59, `scar.taken` 372, `war.declared` 2, `march.declared` 3.

Verb mix (aperture, attempted acts, 2 seasons): seed 0 1,063 acts over 36 of 72 verbs; seeds 1+2 2,171 acts over 39 verbs. `oblige` is 48% (seed 0) and 55% (seeds 1+2) of all acts, and 74% and 83% of those lose their contest (`duty.refused`, graded loss). Then `conspire` ~9%, `argue` 5 to 8%, `move` 4 to 8%, `covenant` 3 to 4%. The probe's four-season list agrees: oblige 972 of 1,867, conspire 173, argue 157, move 107.

What the log reads like (`chronicle --seed 0 --seasons 3`, the deepest cause chain, 3 links, from 1,597 acts):
```
1. season 0 | the guard of Duke oblige | emitted duty.probation (rolled: obstacle 6.2 = even 2.4 + difficulty 0.8 + opposition 2 + rank_gap 1 ... pool 11, net 6.22, margin 0.0233) (decided by: draw) | opens the chain
2. season 1 | Magnus Vaynard establish | emitted office.established (rolled: obstacle 4.8 ... margin 1.15) (decided by: draw) | answers 1. the guard of Duke oblige
3. season 1 | the people of Saatfeld oblige | emitted duty.taken (... margin 2.85) (decided by: stance) | answers 2. Magnus Vaynard establish
```
It is an audit trail of rolls, not narrative text. No prose renderer exists in the tree (unverified beyond the plan grep: no batch names a "Portrait", "Scene Slate" or prose-rendering position).

## 2. "A verb offered and never attempted" (plan V13 §3.2, v14 §16)
Plan numbers: `move`/`migrate` formed 21 to 26 and attempted 0; `establish`, `confer`, `revoke`, `requisition`, `dispatch`, `convene` offered and attempted 0 at seeds 0 to 2; `march` offered 6/6/3, attempted 0; `accept` never chosen. B48 landed 6 Dec (`b9bfa3800`), B49 on 13 Dec (`0e4737694`).

I ran a control: `git archive b9bfa3800^` (the tree before B48) and the same `aperture 2 --seeds 0`, against HEAD. One seed, so a direction, not a rate. Formed / attempted / executed:

| verb | before B48 | HEAD |
|---|---|---|
| move | 26/0/0 | 82/82/2 (41 refused `travel.blocked`, 39 wrote nothing) |
| migrate | 26/0/0 | 82/3/0 |
| establish | 3/0/0 | 3/14/14 |
| confer | 4/0/0 | 3/11/4 (7 refused, 4 `across_chains`) |
| revoke | 4/0/0 | 4/1/0 |
| convene | 8/0/0 | 11/2/2 |
| march | 6/0/0 | 12/1/1 |
| requisition, dispatch, retain | 0 attempts | 0 attempts (offered 10, 3, 4) |
| pardon, accept, succeed | 0 / 0 / 0 | 0 / 0 / 0 (pardon offered 8) |

Offered-but-never-attempted verbs: 22 of 55 before, 18 of 54 now. Seeds 1+2 at HEAD (no control run): establish 20 attempted, 20 executed; confer 35/11; revoke 3/0 (`revoke.unauthorized`); convene 23 offered, 0 attempted; requisition 19 offered, 0 attempted. The B49 close recorded 8-season soak counts (confer 13/15/6, establish 14/9/9, revoke 1/4/6 attempted at seeds 0/1/2) and read `succeed` and `requisition` still at 0 (commit `0e4737694` body). Both agree with mine.

So B48/B49 moved it: five of the eight named governance verbs are now attempted, where all were attempted 0. Three remain dark (`requisition`, `dispatch`, `accept`). Cost: the total act count fell (1,352 to 1,063) and `oblige` rose from 24% to 48% of acts. I did not test whether that share is a B49 effect or an earlier B12 effect; the control spans both B48 and B49. `move` is now chosen but still mostly fails (2 of 82 execute), so the finding has changed shape from "never attempted" to "attempted, blocked". The `requirements.yaml` reading is explicit that confer/establish "BUILT OUT" is still not met (`one` no).

## 3. THE NINE (`register --requirements`)
Today: 3 met (R-01, R-02, R-03), 5 partial, 1 not met; 20 of 37 conjuncts held. The count has not moved: every commit touching `requirements.yaml` since 10 Nov reads 3/1/5 at the row level (31 commits since 14 Nov, scripted count); the plan's 20 of 37 equals today. B49 wrote readings into R-04.a and R-04.c2, and neither changed status. Of the 17 unmet conjuncts, 4 read `no` and 13 read `unread` (never measured since a rewrite, or deferred to B99). "Unmet" therefore overstates how much has been shown to fail.

| row | held | unmet, in player terms |
|---|---|---|
| R-04 strategic and management actions at all scales | 2 of 9 | `no`: not every seat-gated verb executes (`requisition`, `determine`, `convene`, `dispatch` read 0 at all three seeds; confer/establish execute but are not "built out"); grand strategy play does not close (`governance_spine play 0 8 --world realm`: ordered 9, answered 12, vacated 2, filled 2, `closed False`). `unread`: character creation/chronicling, mass battle, duel plus grid combat, settlement building, investigation. |
| R-05 all verbs built out | 0 of 3 | all three `unread`, left to B99. Aperture today: built out in at least one seed 20 of 72 (seed 0), 24 of 72 (seeds 1+2). |
| R-06 characters with goals, convictions | 2 of 5 | `no`: not every offered candidate carries a conviction term; five verbs have no celled axis (`conceal, interview, sabotage, tend, train`), recorded 23 Nov. |
| R-07 memory, feeling, imperfect knowledge | 2 of 4 | a fought field writing losers' stance, and a feeling changing a decision, are `unread`. |
| R-08 not omniscient or perfectly rational | 2 of 3 | tie-breaks between equal nonzero scores `unread`. |
| R-09 probabilistic chains | 4 of 5 | two actors rolling at different pools `unread`. |

`m1_acceptance` verdict: NOT MET, one failing row (the nine). Its other rows pass: 0 stub invocations, same-seed hash equal, 0 invariant violations over 24 headless seeds.

## 4. The player's surface
B34 landed 27 Nov (`dd2333bd8`). What exists is a text transcript runner, `play_surface --seed S --person P --seasons K`. I ran it on `p_npc_003` for one season (25 s, 890 lines): per deliberation it prints a Situation (body, budget, holdings), the questions asked, and an Offer of ranked options with per-term scores, for example:
```
[0] issue fac_restoration_movement ... through off_restoration_leader · pursuit -0.10 stance +8.00 fit ...
[1] conspire p_npc_038 subject=p_npc_038 to=p_npc_087 · pursuit -0.04 stance +8.00 fit +0.00 aim +0.00 risk +0.00 duty +0.00 occasion +0.00
...  ENDING unfinished drawn
```
The seat is filled by `take_ranked` (a scripted pick: the printed pick is `[0, 1, 2, ... 60]`); no human input loop was exercised here. A seat can be handed to a callback (`dispatching_chooser`), and `scene` runs a module scene alone (`scene combat.fight --fixture fight_headless`, per the B34 commit). Stubs: the duel scene builder was retired unbuilt (H-580, B34 commit body); no Godot project exists in this repo (`find` for `*.gd`, `*.tscn`, `project.godot` returns none; `godot/` holds 7 docs, flagged STALE in CLAUDE.md §6); the port gate B41 is unbuilt. CLAUDE.md says the implementation repo `jordanelias/valoria-game` is separate: I did not read it (unverified).

## 5. Modules: reached by the loop?
From the aperture "ENGINES" block (composition rows entered, two seeds pooled), not from declarations:
- Personal combat (`modules/combat/`): `combat.fight`, `.round`, `.resolve` entered in 2 of 2 seeds (seed 0 counts: fight 2,700, resolve 14,913). The `fight` verb itself is attempted 0 times at every seed and `challenge` 2 to 4, so what drives those entries is unverified (likely contest and believed-odds calls).
- Social contest: `roll`, `proceeding`, `p_carried`, `obstacle`, `proof_levels` entered 2 of 2; `bench_read` 0. Executes.
- Mass battle: `resolve_field` entered in 1 of 2 seeds (seed 0 one field, lost); all `army*` and `terrain_type_at` rows 0 of 2. The module is reached only through `march`, which executed 1 to 2 times.
- Settlements: `subsist`, `produce`, `housing`, `larder_draw`, `fabric` entered in 2 of 2; `found`, `build`, `work` formed once each, attempted 0. The world's hunger runs; building does not get chosen.
- Fieldwork: `fieldwork.find` entered 10 times (seed 0), 2 of 2 seeds.
- Faction/politics: not a module (no `modules/faction`); it is the season loop's governance verbs, which run (section 2).

## 6. Emergent narrative without a player
Weak evidence for, strong evidence of limits.
- Propagation (`chronicle --seed 0 --seasons 2 --propagation`): persons' acts move 318 pursuits, 5 stores, 2 stances, 2 seat holds against a no-actor control; 54 executed cross-person answers. Of 14 `news.told` events, 1 was answered by another person's act; of 5 `tenure.closed`, 0.
- `strife 2 0 --strands`: 4 of 40 strife moves observed, 8 unobserved, 25 kind-only, 3 with no route (natural shock, religious sanction, "trouble persists"). 2 strands, 1 era, 0 concluded.
- No deaths: `person.died` 0 in four seasons; the tool reports "age_step and illness_rate ship 0.0" (strife output). No shocks: `season_factor_draw ships ()`. No happenings, eras or arcs reach the log (kind counts 0), since B37 (happenings) and B38 (narrative regimes) are unbuilt.
- What does generate churn: 59 `tenure.closed` in four seasons (mostly `oblige` releases per the B49 close) and 372 `scar.taken`. That is turnover and injury, not a story a reader could retell.

## 7. Largest remaining capabilities
Carried by an open batch (v14 §8.1, §14):
1. **A world that happens by itself**: deaths, illness, shocks, happenings (B37), eras and strife regimes (B38, B51; B51's design ratified 14 Dec), kin and births (B37p). Without these the world is a static cast of 86.
2. **Governance verbs built out and the chooser's balance**: B45 (settings), B43 residue, B32/B23/B33 (institutions, land, economy), B50 (council licence), B28 (social verbs). R-04 depends on these.
3. **Military at cell scale**: B20 (in progress), B22 armies, B30 nested, B31 loadout. Today mass battle fires about once per two seasons.
4. **Settlement building and material verbs**: B12c (closed part-finished; B12c.10 and .17 HELD), B11F1.
5. **Fieldwork and investigation**: B26, B44f (B25 landed 13 Dec).
6. **Generated cast and scenarios**: B39 procgen, B40 scenarios, B39a case runner; B36 story instruments (the chronicle's "tells" claim).
7. **Retake and re-pin**: B98 dials (95 positions, 48 BLOCKED), B99 nine-retake. R-05 and 13 `unread` conjuncts resolve only here.
8. **Port gate**: B41 (the Godot contract and pins).

Carried by no batch (plan grep: zero hits in any workplan for "Portrait" or "Scene Slate"): the Portrait Retirement ending and chronicling as a player-facing record; a narrative-text layer (the log has no prose); the Scene Slate / triage surface (4 to 9 opportunities against 3 to 5 scene actions) as a UI; any Godot client beyond the gate, including a human input loop. Not verified: whether those live in the separate `valoria-game` repo.

Open item for the designer: `HANDOFF_IN.md` records 29 `engine/season/tests` reds on main after B49 (pins recorded before B12c merged), left to B49's owner. I did not run them (CLAUDE.md §0.4), so unverified here.
