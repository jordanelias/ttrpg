# Claims: who holds what

## Status: WORKING RECORD, written only by the coordinating session.

The coordinator is `session_01Ub36iMCum4EvtmubSDHb6d`. A successor resumes from this file, `00_register.md`,
`04_operations.md` and the pushed branches. Session ids below drop the `session_` prefix.

| handle | session | branch | holds (write set) | state |
|---|---|---|---|---|
| fix military | `01Ub36iP3dDkh8YSttH6JWUP` | `claude/fix-tests-military` | 8 season test files and their causes | running |
| fix works | `01Ub36iMoNCU3RKCK9eB1aXD` | `claude/fix-tests-works` | 8 season test files and their causes | running |
| fix knowledge | `01Ub36iMWdNZkKxV8mEh8V7T` | `claude/fix-tests-knowledge` | 10 season test files and their causes | MERGED: PR 776 at 285dd72d2 (merge 029d83ed9); no separate close, coordinator read the test diff |
| fix decision | `01Ub36iPx9bFkctSHXcSDbAG` | `claude/fix-tests-decision` | 9 season test files and their causes | MERGED: PR 781 at a48e26599; 12 fixed, 5 left red (known_reds.md); no separate close, coordinator read the test diff |
| fix people | `01Ub36iNyZPpDx4aE16jnLsX` | `claude/fix-tests-people` | 17 season test files and their causes | running |
| fix checks | `01Ub36iLdExjxJPE5v7N7ne6` | `claude/fix-main-checks` | failing checks outside the season lane | running |
| L1 speed | `01Ub36iMdTdoJFF4iej44cZL` | `claude/l1-faster-season` | `world_q.py::practice`, `sigma.py::odds_of`, `state/containment.py`, `queries/cache.py`, `person_q.belief_contradicts`, `present_confidence` | MERGED: PR 783 at 7d336c105; oracle_pins.json rebuilt in PR 785, merged; the 05:52 widening was not done, INST-5 takes it |
| L2 contact table | `01Ub36iM8weGJTdsRYjZz8xv` | `claude/l2-contact-table` | the contact table and both files its exporter writes | running |
| L3 pass conditions | `01Ub36iPKCLaxVZ4aNBxF7So` | `claude/l3-pass-conditions` | `harness/decision_spread.py`, `aperture.py`, loser's write | MERGED: PR 784 at 888af66a6 (harness only); no close run, coordinator read the diff |
| L4 migration | `01Ub36iPJywYhDBr9yrQadvD` | `claude/l4-migrate-needs` | `WorldReader`, `_ch_witness_key`, a few lines of `notice`, `_opening_set` | running; merge held |
| L5 orders | `01Ub36iQ4V6EeunqHyUmip45` | `claude/l5-order-delivery`, `claude/l5-obedience` | order delivery and obedience sites | running; merge held |
| L6 heir, pardon | `01Ub36iMwWLaxKtfzitwi5Q2` | `claude/l6-heir-pardon` | `_eff_succeed`, `_eff_pardon` | running; merge held |
| L8 span report | `01Ub36iPx9aq3kdzYzsJNcub` | `claude/l8-span-report` | new module under `harness/` | MERGED: PR 779 at d73424fa3 (merge a8bbaa5c0); lane cap warrant owed by PINS: season_loop +1 (L8) |
| B1 season counts | `01Ub36iQ5AXBC6ti3iC8tq4S` | `claude/b1-split-scene-budget` | `scene_budget` split: `fixtures.py`, `driver.py`, `probes.py` | running |
| X content schema | `01Ub36iPSvfyukBPnJqdz4BA` | `claude/x-content-schema` | `data/files.py`, the family loaders, two new data files | running; content tracks wait on it |
| NAM-1 | `01Ub36iPuDE8U4CfwkWNuDRe` | `claude/nam-1` | card NAM-1 | running |
| PAR-1 | `01Ub36iM96a9MdUHMaVj7zL8` | `claude/par-1` | card PAR-1 | running |
| REA-1 | `01Ub36iM3etkg5twf3rn6zod` | `claude/rea-1` | card REA-1 | running |
| DTH-1 | `01Ub36iLCiaGpG1BviLRPop4` | `claude/dth-1` | card DTH-1 | MERGED: PR 780 at 08a4455fc; OCC-1 must add the caller; PINS owes season_loop +8 (DTH-1); hole id H-2276 used |
| PROMPTED | `01Ub36iMDZhofyPxZx2N4mmS` | `claude/prompted` | v17 part 2 | running |
| ARCH | `01Ub36iLp7Z7W4c9p6FuLxVy` | `claude/arch-days` | v17 part 2 | done: PR 775 at 63d50f75f; HELD for Jordan and for ED-IN-0518 |
| SPANS | `01Ub36iP1agCZtJZaqgoEuQg` | `claude/spans` | v17 part 2 | running |
| HARDSHIP | `01Ub36iPqJLPnwh6PQyQwFu5` | `claude/hardship` | v17 part 2 | running |
| DAYS-DATA | `01Ub36iLE7vFYjXprHyar5LF` | `claude/days-data` | v17 part 2 | running |
| BONDS | `01Ub36iLVRuYmEBMckREnsRP` | `claude/bonds` | v17 part 3 | running |
| NEWS | `01Ub36iQcLzjXv9YE2rzwsAt` | `claude/news` | v17 part 3 | running |
| ORDERS | `01Ub36iPYqt1jrtQPtDdAaRk` | `claude/orders` | v17 part 3 | running |
| ARMY | `01Ub36iLZo6BXGPyehh7cL6P` | `claude/army` | v17 part 3 | running |
| WAR | `01Ub36iPMz254sBMgW6bSSqH` | `claude/war` | v17 part 3 | running |
| GOODS | `01Ub36iNGGCxiVXwvV8UQ9YD` | `claude/goods` | v17 part 3 | running |
| OFFER | `01Ub36iLG9x3myKRHNBvJdLT` | `claude/offer` | v17 part 3 | running |
| PROMPTS | `01Ub36iPDoPaNPKL9AqbCU9F` | `claude/prompts` | v17 part 3 | QUEUED, start refused for a limit; restart order 5 |
| READ-2 | `01Ub36iPkSPRyk5zZiNT4HJd` | `none (reads only)` | v17 part 5 | QUEUED, start refused for a limit; restart order 6 |
| COURTS | `01Ub36iLV5KVoghvEej79vJe` | `claude/courts` | v17 part 3 | QUEUED, start refused for a limit; restart order 7 |
| REFUSE | `01Ub36iMv2neLEzR29yLScWj` | `claude/refuse` | v17 part 3 | QUEUED, start refused for a limit; restart order 8 |
| NOTICE | `01Ub36iMkjS1A2AURSThKVGf` | `claude/notice` | v17 part 3 | QUEUED, start refused for a limit; restart order 9 |
| CHOOSE | `01Ub36iLjCtTh9ZHJGWDCegn` | `claude/choose` | v17 part 3 | QUEUED, start refused for a limit; restart order 10 |
| INST | `01Ub36iQVFMKjvFDGeYcwapV` | `claude/inst` | v17 part 5 | QUEUED, start refused for a limit; restart order 11 |
| FIX-1 | `01Ub36iM1EYouRpFFRYiNyKU` | `claude/fix-rally-test` | v17 part 5 | QUEUED, start refused for a limit; restart order 12 |
| DAYS-CORE | — | `claude/days-spine` (not created; this session creates it from `main`) | v17 part 2 | not started; after B1 merges |
| DAYS-ROADS | — | `claude/days-roads` | v17 part 2 | not started; after M.C |
| DAYS-ANSWER | — | `claude/days-answer` | v17 part 2 | not started; after M.C |
| DAYS-WORK | — | `claude/days-work` | v17 part 2 | not started; after M.C |
| PEOPLE | — | `claude/people` | v17 part 4 | not started; waits on X (NAM-1 and PAR-1 are running) |
| EVENTS | — | `claude/events` | v17 part 4 | not started; waits on X |
| READ-1 | — | `none (reads only)` | v17 part 5 | not started |
| PINS | — | `claude/pins` | v17 part 5 | not started; after a group closes (head §5.2) |

Held merges (L4 to L6) wait for the reconciled verb design.

Queued sessions start only when sent one message after another session ends: one restart per COMPLETE, in the order above. Never create a second session for the same track.

Open, from the knowledge repair: a natural mend at MATTER (`body.changed`, no act behind it) is put through the notice draw like a deed. A design call for NOTICE; not Jordan's.

Tell on merge: ORDERS (01Ub36iPYqt1jrtQPtDdAaRk) when L6 reaches main (ORDERS/2 built at claude/orders-2 f3ac41d3).

Merged: ORDERS/1, PR 790 at 61f4c555d. Owed by whoever next edits `queries/world_q.py` near line 10653: its comment still says a revocation's ban earns `tenure.closed`.

Merged: NEWS/1, PR 786 at 4d8c318e1. Item 4 (harder forgeries) has no effect: the obstacle cap hides it. PINS owes two stored results it moved: `test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events`, `test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control`, and `test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash`.
Sent back: PRs 787, 788, 789 (NEWS/2, /3, /5) over two behaviour tests.

State at 2026-12-24 08:35 UTC (from sessions' own reports unless marked merged):
- Being tested by the coordinator, together: PRs 791 and 792 (X content schema), 795 (B1), 796 (L3 follow-up), 797 (military test repair).
- Waiting: 793 (L4), then 777 and 778 (L5), 782 (L6): each lane run incomplete; re-test on main after B1 lands. 794 (NEWS/4): stacks on 787. 798 (HARDSHIP): after SPANS/1. 799 (PAR-1): card holds it open until VD 8.
- Asked to start again: PROMPTS, REFUSE, NOTICE, CHOOSE, INST, FIX-1.
- Findings for Jordan, not decided (PR 797): a field fought by levies opens no strand for their faction; at seed 0 two of four world-gen army mints are spoiled. (PR 793): a razed town's people may leave but know of no settlement, so are never offered `migrate`.

Merged: SPANS/1, PR 800 at b44778b95. PINS owes season_loop +5. Stale court-reads-era text left for owners of sigma.py, fixtures.py, arrangements.yaml, hole_register.yaml H-1148/H-1154.

Merged since the last note: PRs 791, 792 (X), 795 (B1), 796, 797, 806 (FIX-1).
Started 09:06 to 09:08 UTC:

| track | session | branch | holes | state |
|---|---|---|---|---|
| DAYS-CORE (opus) | 01Ub36iP2vJ1RMnoYncKUgHB | claude/days-spine | H-2321..2335 | running |
| content: draw (DRW-1, DRW-2, DEC-2..4) | 01Ub36iLRCfg4FysG35SuX79 | claude/content-draw | H-2241..2245 | started or queued |
| content: ROY-1 | 01Ub36iLYEpbmrkn1opfj5aV | claude/content-roy | H-2201..2205 | started or queued |
| content: people and seats | 01Ub36iPKqXpydZjqb8RYf4i | claude/content-people | H-2206..2210 | started or queued |
| content: places and map | 01Ub36iMgQVRnbT5kSBadWYz | claude/content-places | H-2246..2250 | started or queued |
| content: law, orders, claims | 01Ub36iMk3mVW7xt4fMxi7Ek | claude/content-law | H-2251..2255 | QUEUED |

Merged 09:25 UTC after one combined run (554 passed; the 3 failures are stored results NEWS moved): PRs 787, 788, 789, 794 (NEWS/2, /3, /5, /4), 803 (people and boot test repair), 804 (WAR/2). PINS owes: `test_claim_fade_as_read` fade count, `test_strife_credit` realm hash, `test_task_draw` arm-off hash.

09:48 UTC Dec 24. Merged: PRs 807 (PROMPTED, S2), 808 (BONDS/1), after 758 passed and 6 stored results moved or already red. PINS owes, added: `test_go07_canonical_digest` control, `test_scene_sequence` hash, `test_scene_store` realm hash, five `test_oracle_pins` registry digests.
DAYS-DATA/1 and /2 are complete and inside `claude/days-spine` (PR 802 closed). DAYS-CORE steps 1 to 4 pushed: seed 0, one season, about 2,900 acts in play against about 410, about 2.5 minutes of machine time against half a minute.

For Jordan, found by sessions and not decided:
- DAYS-CORE assumption: the computed chooser does an act that spends neither five only if it scores above zero, and gives one order per matter per stretch.
- DAYS-DATA: "beneath" means a seat the giver may dismiss, so the King acting as King does not order his Spymaster, Royal Marshal or Steward.
- BONDS/1: a declined offer judges nobody and is held against the one who asked (assumption).

12:35 UTC Dec 24. Merged since the last note: PRs 798, 805, 809, 810, 811, 812, 828. Under attribution (full run of 5,345 on df6dcab04 plus eight branches: 57 failed, 47 of them also on base): PRs 793, 814, 819, 820, 821, 822, 823, 818.
READ-2 final at 806545a9: R-01.a holds in neither form (seed 0: 90 of 97 arcs; two-of-three: 94 of 97, ARC-43, SCN-03 and SCN-13 failing); R-05.a and R-06.a do not hold.
Open gap, not fixed: `tie` binds its target from the referent, so no absent-person filter reaches it.

15:50 UTC Dec 24. Merged since the last note: PRs 793, 814, 819, 820, 823, 818, 817, 815, 782, 833, 834, 835, 825, 837, 832, 840.
Held back by a red test, with its session: 836 and 838 (hearing replay not byte-identical; two more), 830 (unregistered body write), 839 (pardon test with 782), 826 (conflict).
In the next full run: 777, 830, 822, 821, 824, 816, 831, 842, 841. 816 merges only after 778.
Started from the days branch (head 80be7efa8): DAYS-ROADS 01Ub36iMySfX8EhS67HCXsWL (M.D1, D2, D6), DAYS-ANSWER 01Ub36iLKytLyuV8MfQgZK5c (M.D3, D4, D5, D9), DAYS-WORK 01Ub36iPsBh587jG73DQofQS (M.D8, D7, D10).
PROMPTS 01Ub36iPDoPaNPKL9AqbCU9F never provisioned (container limit, 07:31 and 09:29); asked again 15:38.
L2 is still measuring the battle contact table (1,409 of 1,842 cells at 14:09; expected about 17:00).
`export_names --check` is red on main (a row removed by 782); a fix is with the check-repair session.

18:55 UTC Dec 24. Merged since the last note: PRs 844, 826, 777, 821, 831, 841, 824.
In the full run started 17:36: 778, 830, 855, 853, 850, 858, 836, 838, 849, 843, 848, 859. PROMPTS provisioned at about 15:40 and has delivered 854, 856, 863.
Days: 847, 857, 845, 846 are merged into claude/days-spine; seeds 0 to 2 run two seasons without a crash (acts 4,330 to 4,918, 4 to 5 dead). Suites on the merged tree unfinished.
To bring to Jordan: with M.D8 fewer works land (built, founded and restored places over two seasons 4 to 1, 4 to 3, 7 to 5); the ninety-day season takes about 8 minutes a seed with three side by side.

20:05 UTC Dec 24. Merged since the last note: PRs 830, 855, 853, 850, 858, 836, 838 (main 872b084d).
Held: 778 (two heritage-regard tests), 849/843/848/859 (endowment ids; the places tests fail on one another), 851, 852, 856, 863, 867 (conflicts, each back with its session).
In the full run started about 20:00: 839, 822, 854, 860, 842, 862, 865, 866.
To bring to Jordan: SPANS S8 changes a result already seen (an ending is counted after a quiet stretch, never drawn); with every office holder out of reach of a passing word (the default of X8) news told in one season falls from 110/111/150 to 60/49/44 at seeds 0 to 2 (M.D9, PR 868).

21:30 UTC Dec 24. Merged since the last note: PRs 778, 839, 822, 854, 860, 842, 866 (main a39b9021).
Held: 862 (three card tests red), 852 and 869 (conflicts). In the full run started 21:30: 867, 863, 856, 872, 851, 849, 843, 848, 859, 816, 827.
Days, 21:00 reading (DAYS-CORE, spine c3404bfbb): all three seeds finish two seasons; acts attempted 4,492/4,492/4,953 against 524/532/515 on main; deaths 3/2/7 against 0/0/0, 11 of 12 under `accept`; season 2 costs over twice season 1, cause not yet looked for. The spine stays out of main: PR 813 is held for Jordan's approval of the architecture wording.

21:50 UTC Dec 24. Jordan asked for premise checks of the new mechanics, each alone and as subsystem slices, with corrections. Eight fresh sessions, each with its own branch and one PR; report due 02:00 Dec 25.
| Slice | Session | Branch |
|---|---|---|
| news, notice, telling | session_01Ub36iNzm5NnaHAr67Ek7Rs | claude/premise-news |
| offers and prompts | session_01Ub36iQTmKJ3mcd7a94j5uT | claude/premise-offers |
| orders, law, courts | session_01Ub36iLM19zdsyUqJtpP7ur | claude/premise-orders |
| bonds, pledges, succession | session_01Ub36iLXMFRZieGVzN7kowR | claude/premise-bonds |
| war and occupation | session_01Ub36iNJeL4cLFUMJ21zhjL | claude/premise-war |
| hunger, work, troubles, endings | session_01Ub36iLrUSVncRzqw8kBTgP | claude/premise-hardship |
| card draw, places, people | session_01Ub36iNAjZxrS7uVtzTeUVs | claude/premise-world |
| the ninety-day season (into the spine) | session_01Ub36iMmmhcQbXF3h3nMe84 | claude/premise-days |

00:50 UTC Dec 25. Merged since the last note: PRs 851, 849, 843, 848, 859, 867, 856 (and 865 inside 867).
Held or dropped: 863 (PROMPTS/7a would be inert once its five red tests are fixed; not to be merged), 827 (stored report test red), 852, 869, 873, 880 (conflicts, back with owners), ARMY/3 and ARMY/4 (their wrong-if fires; on claude/army or not pushed).
In the full run started 00:50, split over three containers (this one and two runner sessions 01Ub36iM97KDf2G7KVJdA6XN, 01Ub36iPiXnY76bcgbtZQwsZ): 856, 872, 816, 862, 875, 876, 884, 885, 878, 879, 881, 882, 883.

01:50 UTC Dec 25. Merged since the last note: PRs 872, 816, 875, 876, 884, 885, 878, 879, 881, 882, 883 (and 856 before them); main f8f35640.
In the run started 01:50 (three containers): 880, 852, 869, 873, 862, 888. Waiting: 827 (conflicts with 880/852/869; back with REFUSE).
Days spine (PR 887 in, all days items in) stays out of main.
Premise checks done: news, offers, orders, bonds, war, hardship, card draw and places, days, choosing and refusing. Their questions for Jordan go in the final report.
