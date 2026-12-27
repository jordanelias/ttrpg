# Did an older edition do what we need, and did we lose it?

## In plain words
No older edition passed every trial. Three things did work and were lost or buried.

1. **The order of the two armies in the list did not matter from 14 May to 31 October.** I ran the same step twice, with the armies listed one way and then the other. In the trials from v21 (805f5f2d3) to just before 1 November, the bodies moved to the same places (one deliberate slip on 1 July was put right the same day). On 1 November, #540 (6db8fbdd0) began pushing overlapping bodies apart one pair at a time, first army first. That broke it. The commit does not mention the change of order, so I read it as a side effect.
2. **Six small units against three large ones has not been right since 22 July. #657 (2846ea9dc, 30 November) turned the fault round; #540 did not touch it.** From b476949a6 the three large units won almost every time (59 of 60, then 80 of 80). A luck draw made once per army, switched on by default on 29 July (94bb90224), then hid this. The best reading, 29 of 80 to the six just before #657, is that luck: with the draw off, the six win 0 of 78. From #657 the six win 56 of 61. #657 gave each unit one roll to stand or break when struck on its side or rear. With that roll off, today's code no longer lets the six run away with it, but almost nothing is decided (7 of 80).
3. **#657's own test for this was already failing when it was merged, and still fails.** Five of its six checks fail on main today (hist/partition.log). The test says a force's result must not depend on how many units it is grouped into. The batch was later closed "as is" (ED-MB-0104).

The two faults are separate. Working every push out from one frozen set of positions cured the list bias in #657's mirror battle (first-listed won 50 of 53 decided, then 21 of 36). It did not cure six against three (59 to 2 in #657; 44 to 10 on main).

## Is it the same fault coming back?
Partly. The list-order fault is one fault that returned by three different routes (v20, 1 July, #540). The place faults and the six-against-three fault have other causes.

## Lineage
"Frozen" = one step taken twice from the same state with even dice, armies listed each way; "yes" = same result. Contact, damage and breaking are compared only on steps where movement agreed. "How it moves" columns are from reading the code; frozen columns are from running it.

| edition | how it moves | facing | contact / support | kept from overlapping | breaks by | believed then | frozen: move / contact / damage / break |
|---|---|---|---|---|---|---|---|
| v5, 0121e84af | squares, one army then the other | fixed | same squares | halt before enemy | shared army losses and morale | - | NO (4 squares) / yes / yes / yes |
| v6, b8e652f22 | as v5, wing rows faster in a Horseshoe | fixed | as v5 | as v5 | as v5 | Horseshoe wraps | NO (4) / yes / yes / yes |
| v12, 643176996 | each cell keeps its file | movement vector (v11) | support counted down the file behind the contact (v8) | halt | as v5 | - | NO (3) / yes / yes / yes |
| v20, e15e3bc05 | as v12, faster cell keeps the square | movement vector | as v12 | contention for squares | as v5, wearing down | "order bias fix" | NO (3) / yes / yes / yes |
| v21, 805f5f2d3 | targets fixed before anyone moves | as v20 | as v20 | as v20 | both armies' losses, then both armies' breaking | simultaneous | yes / yes / yes / yes |
| v24, 4b957cb96 | cells relative to the unit | movement vector | as v20 | equal cells may share a square, ripple | as v21 | no bias | yes / yes / NO only with a unit behind the enemy (8 of 50 steps) / yes |
| v25, f8f2390b8 | as v24, ties by coin | movement vector | as v24 | coin | as v21 | - | yes (when the coin names the same body) / yes / yes / yes |
| 538ab4a30, 31 May | as v25, per-cell wrap (off) | movement vector | as v24 | squares | as v21 | mirror fixed | yes x4 |
| 303b87ac6, 1 July | true positions; second army sees the first already moved | movement vector | stand-off distance | stop at distance | as v21 | co-location fixed | NO / NO / NO / yes (on purpose, message says so) |
| fa701691e, 1 July | both see frozen positions | same | same | same | same | mirror bias fixed | yes x4 |
| 674e77dab, July | exact moment of contact from both paths | same | same | stop at touch | same | no skew | yes x4 |
| 584c683a5, July | same | same | box reach | stop at box touch | per-cell morale | - | yes x4 |
| 5cbec4856, just before #540 | same | same | box reach, cell labels rounded | stop at box touch | losses, one luck draw per army | - | yes / 1 step in 60 / 4 to 6 steps, tiny / yes |
| 6db8fbdd0, #540 | same, then pushed apart | cells turn to attackers | round body | **pushed apart pair by pair** | same | no overlap | NO (up to 2 cells) / yes / yes / yes |
| 28044a573, before #657 | same | same | same | same | same | - | NO / yes / yes / yes (8a1c6eab3, run in its place: same code for movement) |
| 2846ea9dc, #657 | same | same | measured duel table | same | **one stand-or-break roll per unit** | partition test red | NO (up to 3 cells) / yes / yes / yes |
| 9dd9455b7, #659 | same | same | live positions, support along the line of attack | same | same | deployment mirrored | NO (7.9 cells) / yes / 1 step / yes |
| eabe4eebd, main | same | unit's way (ED-MB-0169) | same | same, second pass | same | - | NO (0.016 cell, six v three only) / yes / yes / yes |
| 7d89a27e2, even-sides, not merged | same | same | same | pairs sorted by place | same | - | yes x4 |

Also run: reversing the order of units inside each army. v21 to 5cbec4856: no change. 6db8fbdd0: movement differs in 10 of 60 steps; 28044a573: 7 of 20 (up to 2 cells). main and 7d89a27e2: none.
The branch mb-standing (2ae70355e, not merged) differs on 57 of 60 steps in six v three, up to 5.5 cells.

### Which commit broke each stage after v21
- **Movement:** 303b87ac6 on purpose, repaired the same day by fa701691e; then 6db8fbdd0 (#540). Still broken on main.
- **Contact:** no lasting break. From 94bb90224 (29 July) cells on a rounding edge can change label (1 or 2 steps in 60). Not intended as far as I can see. Not seen from 6db8fbdd0 on.
- **Damage:** v24 (4b957cb96) in one trial only; cause not traced. Also 1 to 6 steps at 5cbec4856 and 1 at 9dd9455b7. Not seen on main.
- **Breaking:** never seen to depend on list order in this check. Few steps contain a break, so this is weak evidence.

## Win counts
X = first-named force. n is per cell. Decided counts.

### Six against three, same men
| edition | six / three (undecided) | six's share |
|---|---|---|
| v5 | 39 / 105 (56) | 27 |
| v6 | 137 / 22 (41) | 86 |
| v12 | 84 / 63 (53) | 57 |
| v20, v21 | 99 / 70 (31) | 59 |
| v24 | 106 / 66 (28) | 62 |
| v25 | 121 / 41 (38) | 75 |
| 0dea67d12, 538ab4a30 | 55 / 43 (2) | 56 |
| 674e77dab | 29 / 22 (9) | 57, but the south place won 48 of 51 |
| e6d8bd10d and 4591f2807 (n 40) | 0 / 1 (39) | - |
| b476949a6, 22 July | 1 / 59 | 2 |
| 584c683a5 | 0 / 80 | 0 |
| e3eab09f7, 4 Aug | 25 / 55 | 31 |
| 5cbec4856 | 19 / 61 | 24 |
| 6db8fbdd0 (#540) | 17 / 63 | 21 |
| bc1397322 | 16 / 64 | 20 |
| 8a1c6eab3 and 28044a573 | 29 / 51 | 36 |
| 2846ea9dc (#657) | 56 / 5 (19) | 92 |
| 9dd9455b7, ee146e678, 3a0643594 | 63 / 0 (17) | 100 |
| 7426e50c0 | 57 / 2 (21) | 97 |
| eabe4eebd (main) | 46 / 8 (26) | 85 |
| 7d89a27e2 | 48 / 5 (27) | 91 |
| main, stand roll off | 2 / 5 (73) | - |
| 2846ea9dc, stand roll off | 43 / 20 (17) | 68, and the first-listed won 53 of 63 |
| 2846ea9dc, frozen pushes | 59 / 2 (19) | 97 |
| main, frozen pushes | 44 / 10 (26) | 81 |
| 5cbec4856, luck draw off | 0 / 80 | 0 |
| 28044a573, luck draw off | 0 / 78 (2) | 0 |
| spearmen: 28044a573 | 22 / 38 | 37 |
| spearmen: 2846ea9dc | 47 / 0 (13) | 100 |

### Equal armies, three against three (decided wins)
| edition | first / second listed | place | undecided |
|---|---|---|---|
| v5 (one unit each) | 90 / 108 | 168 / 30 | 2 |
| v19 (one unit each) | 49 / 51 | 55 / 45 | 0 |
| v20 (one unit each) | **197 / 3** | 101 / 99 | 0 |
| v21 (one unit each) | 107 / 93 | 117 / 83 | 0 |
| v25 | 96 / 88 | **49 / 135** | 16 |
| 0dea67d12 | 49 / 50 | 45 / 54 | 1 |
| 674e77dab | 32 / 26 | 27 / 31 | 2 |
| 584c683a5 | 43 / 26 | 25 / 44 | 11 |
| e3eab09f7 | 37 / 42 | 36 / 43 | 1 |
| 5cbec4856 | 37 / 42 | 37 / 42 | 1 |
| 6db8fbdd0 | 33 / 47 | 33 / 47 | 0 |
| 28044a573 | 36 / 43 | 39 / 40 | 1 |
| 2846ea9dc | **50 / 3** | 29 / 24 | 27 |
| 2846ea9dc, frozen pushes | 21 / 15 | 19 / 17 | 44 (39 both broke) |
| 9dd9455b7 to main, and 7d89a27e2 | 0 / 0 | 0 / 0 | **all 80** |

### Two to one (large / small)
v5 150/13, v6 183/3, v12 196/2, v20 93/92, v24 7/188, v25 198/0, 0dea67d12 and 538ab4a30 53/47, 674e77dab 60/0, 584c683a5 80/0, e3eab09f7 46/34, 5cbec4856 46/33, 6db8fbdd0 42/38, 28044a573 46/34, 2846ea9dc 46/1, 7426e50c0 35/22, main 36/23.
The fall between 584c683a5 and e3eab09f7 is most likely the luck draw: with it off, 5cbec4856 gives 78/2.

### Losses
Up to 28044a573 the loser lost roughly 20 to 50 men in 100. From #657 both sides' average loss in six v three is under 1 in 100: heavy foot break almost at touch.

## Why #657 did it (seen in a trace)
Equal battle, three against three, every die set to its middle value, 2846ea9dc: up to step 5 the two list orders agree. At step 6 the push leaves bodies under a thousandth of a cell apart from where the other order leaves them. Whichever army is listed first then breaks the whole other army at that step. #657's own handoff notes that a head-on line can be read as a flank strike because it sits exactly on the dividing line. I think that is how a hair becomes a whole battle, but I did not isolate that line.

## What was lost
| what | commit | why it went | could it come back? |
|---|---|---|---|
| Movement worked out from one frozen state | made 805f5f2d3, again fa701691e; gone 6db8fbdd0 | side effect of pushing bodies apart | Yes. hist/jac.py is a trial version of the push; it ran in 2846ea9dc. It is not tested for overlaps left behind. |
| Result not depending on how men are grouped (`_convergence_scale`, ED-MB-0004) | made e6d8bd10d; gone 2846ea9dc | replaced on purpose by sharing each cell's men between contacts | The old piece fits the old damage sum, not today's. The need is for the stand roll to act on men, not once per unit. |
| Equal battles that get decided | present up to 2846ea9dc; none decided at 9dd9455b7 (#659) | side effect, likely: #659 lined the armies up exactly, so nobody is struck on the side and nobody rolls to break; not traced | Needs losses or breaking that work head-on. The old luck draw is not the answer: it hid the faults above and was deleted on a ruling (ED-MB-0016). |
| Bodies stopping at first touch, so no pushing between enemies | 674e77dab, b476949a6; box version deleted in 6db8fbdd0 | on purpose, because turning square bodies overlapped | The moment-of-contact step is still on main (`resolve_toi_and_commit`). The push runs after it and moves bodies again. |

**Not lost:** support counted along the line of attack is in today's code (`_pair_troops`). Cells following the movement vector were changed on purpose (ED-MB-0169).
**Cannae "without being told":** I did not find it. In v6 and v24 the wrap is written for the Horseshoe shape by name. In my one trial (v6, equal men) the Horseshoe lost to a Line 5 to 95; Line against Line was 46 to 52.

## Every bias "fix" since May
| date | commit | fix | carried on? |
|---|---|---|---|
| May | v6 b8e652f22 | place bias of v5 | yes |
| 13 May | v20 e15e3bc05 | "processing order bias fix" | it brought in a 197 to 3 list bias; v19 was 49 to 51 |
| 14 May | v21 805f5f2d3 | targets, losses, breaking from one state | yes, to 31 October |
| May | v25 f8f2390b8 | removed a halt that favoured one side | new place bias 49 to 135; not in 0dea67d12 |
| 31 May | 855b61919, 7261a2c20, 538ab4a30 | wrap detection; claimed, withdrawn, fixed again | shipped off; no wrap result measured here |
| 16 June | 8d3ec3cb1 | smoother dice pool | not measured here |
| 1 July | fa701691e | frozen positions again | yes, to 31 October |
| July | 8cfe05d64 / 674e77dab | exact moment of contact | yes, still on main |
| 24 July | 5f1afc77e | diagnosis only, 54-point side swing | no fix |
| 2 Dec | 9dd9455b7 | deployment mirrored on the true centre | yes; equal lines then never decide |
| 24 Dec | 09e273a05 | exact centre sums | reverted the same day, 3c636ae74 |
| 27 Dec | 1f6d40b9a (#944) | push pairs sorted by place | not merged |

## Flank attack (heavy foot, 1000 + 1000 against 2000; n 60)
| edition | second unit beside the enemy | both units side by side (control) |
|---|---|---|
| 5cbec4856 | 24 / 35 | 22 / 38 |
| 28044a573 | 19 / 41 | 23 / 37 |
| 2846ea9dc | 52 / 2 | 44 / 4 |
| main | 49 / 3 | 47 / 0 |

No clear gain from the flank in any of them. The control is itself two units against one, so the grouping fault may be hiding a gain. In May, one unit behind the enemy won 142/47 (v6), 45/145 (v12), 174/22 (v24), 68/128 (v25).

## Not checked
- Units in the May to July editions share one pool of men, so their unit-count results are not like for like with later ones.
- Two harnesses: 584c683a5 and e3eab09f7 were placed three rows apart to match October's deployment. The other May to July editions use their own start rows.
- The luck draw was switched off for 5cbec4856 and 28044a573 only. Heavy foot throughout, spearmen for two editions only. No levy, no horse, no mixed armies.
- Two to one, equal armies and flank were not run on every edition in the lineage table.
- 5f1afc77e six v three and the per-cell wrap of 31 May were not run. 8d3ec3cb1's bias fix was not run.
- #657 is one squashed commit; I could not split it further. The stand roll was tested by switching it off, not by finding a line.
- The horseshoe trial failed to run on v24 and v25.
- The frozen push was not checked for bodies left overlapping.
- The frozen check uses even dice. It covers list order, not place.
- Early on I paused and resumed programs by name. Another agent's program with a matching name could have been paused for a minute or two; results would not change, only timing.
