**Verdict: the premise holds at EXECUTES, at module scale and at season scale, as far as the speaker's skill, standing and the evidence moving an argument or a telling; it holds to link 9 and then breaks at FORMS at season scale. In the seeded realm (seed 0, 1 season) nobody is ever offered `speak` or `determine` (0 of 86), so a hearing never sits and no verdict is reached by play. Where a verdict is hand-built it EXECUTES but binds only by an `oblige` edge.**

Premise [ASSUMPTION, from CURRENT.md's "Social contest"]: "A person argues, pleads, tells or testifies before others: how it goes depends on their skill, standing and the evidence; a hearing reaches a verdict; and the verdict binds those it concerns." Scope: SLICE (entry `argue` / `tell` / `petition` / `speak` / `determine`; exit Event log, ledgers, pursuits, disposal edge). O was written before reading any note or code. Fixtures are not canon: `probes.tiny_world`, `governance_spine.build_hearing`, and one `populated.build_realm(0)` season (n=1 season, 1 seed, so FIRES counts are an instance, not a rate). I ran the realm for one season instead of two because the shared machine could not finish two inside the timeout.

## Link table, season scale (`seam/wrappers/sigma.py:1758 resolve`, `loop/effects_information.py`)

| # | link | O predicted | N says | C observed | verdict · cause | file:line |
|---|---|---|---|---|---|---|
| 1 | speaker present, with the hearer | stranger or absent hearer refused, visibly | `requires_typed` `hearer` conjunct | hearer elsewhere, or no such proposition: `argument.refused`; absent hearer: `tell.refused`; non-holder: `tell.refused` | FOLLOWS (EXECUTES) | verb_table.yaml:115 `argue`, :2322 `tell` |
| 2 | one act with author, time, trace | an Event per act | emits per band | `argument.won/held/lost`, `news.told/untold`, same seed twice gives the same `content_hash` | FOLLOWS | verb_table.yaml:115, :2322 |
| 3 | reaches a definite audience | one named hearer, or a cohort | `proceeds` conversation or rally | one hearer for both verbs; the rally (cohort) arm I did not run: unverified | FOLLOWS (one hearer) | verb_table.yaml:122-124 |
| 4 | skill raises odds | monotone | `capability` | `argue` rank 0,1,2,3,5: won 32,34,38,42,59 of 150; hearer rank 0,2,4: 38,34,31 | FOLLOWS (weak) | pool.py:129 `faculty` |
| 5 | standing raises odds | monotone | `_power` by seat | arguer holding `off_duke`: won 46 vs 41 of 150, lost 88 vs 97; hearer holding it: 35; `off_dicastery` identical to none; hearer stance -5/none/+5 at n=400: 18.0/21.2/26.3% won | FOLLOWS (weak) | sigma.py:2004 `_power` |
| 6 | evidence raises odds | monotone | `evidence.standing` to `leverage` | hearing world, n=120 per arm, `determine` carried (Partial or better): no items 40, 3 for 65, 3 against 29, 3 and 3: 50 | FOLLOWS | evidence.py:61, roll.py:190 |
| 7 | belief moves toward what was told | told claim deposited, nothing without the act | `told` channel | Success or Overwhelming: hearer holds `stores:grain=8` (faithful), conf 80, chain `(teller,)`; Partial: value garbled (4..12); Failure: only `news.untold`; no-act control: 0 claims | FOLLOWS | witness.py:139 `_told_items` |
| 8 | someone with standing opens a hearing | non-holder refused | `remit:determine` | `open_case` by the Duke `case.opened`; by `via=None` `case.unauthorized` | FOLLOWS | effects_information.py:433 |
| 9 | the hearing sits and hears | parties speak, evidence filed | `speak` files stages | EXECUTES in `build_hearing`; **in the realm `speak` formed by 0 persons, `determine` by 0** | **INERT at FORMS** · BEHAVIOUR | effects_information.py:870; H-944 (hole_register.yaml:9404) |
| 10 | verdict is one Event by a decider | `matter.determined` | `_eff_determine` | hand-built, strong judge: 40 of 40 `matter.determined`; shipped judge n=60: 35 determined, 25 `matter.dismissed` | FOLLOWS (EXECUTES only) | effects_information.py:611 |
| 11 | verdict binds the concerned | penalty on the party, in the verdict's direction | A-37 | party gets a live imposed `oblige` to the seat, degree = band, term lapses at MATTER; he cannot `release` it. Nothing else in `decision/` or the fold reads it for his conduct (`restrained` is read for `ban` and `detain` only). | **DEPARTS (thin)** · COMPOSITION, held by B27.26 | options.py:334-339; predicates.py:515-521, :560 |
| 12 | visible with causes | log names who, whom, why | G4 | one Event; every person, even `p_king` outside the duchy, deposits `matter.determined` | FOLLOWS | witness.py |
| 13 | refusing costs something | a sentence can be defied or appealed | VRES | no defiance path; `reverse` and appeal held (B27.13) | ASSERTED, WAITING | workplans v12_part31.md:43 |

## Link table, module scale (`modules/social_contest/roll.py`, `proceeding.py`, called directly)

| # | link | C observed (n, seeds keyed `pc_sc/i`) | verdict |
|---|---|---|---|
| M1 | skill | `roll`, pool 1,2,3,4,6 against opposition 3: P(Success+) 0.009, 0.070, 0.173, 0.301, 0.490 (n=2000 each) | FOLLOWS, monotone |
| M2 | opposition | opposition 1,3,5,7 at pool 3: 0.294, 0.173, 0.054, 0.011 | FOLLOWS |
| M3 | standing (leverage) | -1.5 to +1.5: 0.020, 0.086, 0.173, 0.340, 0.587 | FOLLOWS |
| M4 | evidence | 2 exhibits for 0.340, 1 for 0.247, none 0.173, 1 against 0.116, 2 against 0.086; 2 and 2 equals none (0.173); 2 "for" items with the roller on "against": 0.086 (mirror flips) | FOLLOWS |
| M5 | the sitting | `proceed`, bench of one, n=300: judge lean -1/0/+1 carried 0.21/0.26/0.35; "for" rank 0,2,4: 0.27/0.36/0.39; "against" rank 0,2,4: 0.30/0.26/0.24; reason 2,4,6: 0.20/0.27/0.34 | FOLLOWS |
| M6 | verdict binds | the module returns `Outcome.verdicts` (margins) and binds nothing; `act_band` and the effect are the host's | DELIBERATE (A-25) |

Identical sides are not even by design: the roll is against an obstacle, centred so an even argument carries about one time in four (A-79; n=300 centred `argue`: 74 won, 186 lost, 40 held).

## Play-back
The arguer puts a case to a neighbour, and most of the time the neighbour is unmoved and it is the arguer who drifts toward the neighbour's view (17 lost against 6 won in the realm season, 28 arguments). A telling lands, or comes out garbled, or is lost. A duke, hand-given a matter on his docket, rules and the party is entered on his staff; everyone hears of it. In the realm, though, nobody ever convenes the hearing, so the "verdict" half of the premise is never played.

## Findings, worst first
1. **INERT at FORMS, no holder (`determine`, `speak`)**: `formed_by` 0 for both, `open_case` formed by 8 and attempted 0 (seed 0, 1 season). The hearing's board, case file, `evidence.standing`, `social_contest.bench_read` (0 entries, `read_sign`) and the sentence all sit behind it. `H-944` names it "a batch of its own"; `grep -rl H-944 workplans/` finds nothing. B27.13, .18, .26, .28, .29 and .33 are held on this trigger (v12_part31.md:36-50). B50 builds a council route to a determination (v14_part3.md:19) but no row says it makes `determine` form: unverified.
2. **The 23 `fold_*` settings are read by nothing**: every `fold_*` key in `data/fixtures.py:1914-1927` (24) has no reader outside `fixtures.py`, `sim_params.json` and the hole register, except `fold_rig_price` (`decision/options.py:730`). Their only named readers are B27.28 and B33.51, and B27.28 waits on finding 1.
3. **DEPARTS (thin binding)**: in the default (computed) arrangement a sentence is an `oblige` edge; the party's own offers change only by losing `release`. A lost argument costing the arguer (62% at the centre) is DELIBERATE (B27.07).
4. [GENRE] A hearing with no evidence convicts 40 of 120 (a judge's roll is the baseline); a Failure dismisses, and no verdict "for the accused" exists. A losing arguer against a hearer who holds no pursuits still moves (39 of 39 Failures): an EDGE candidate, unproposed.
5. Out of slice: `hole_register.yaml` carries `H-943` to `H-946` twice (lines 9313-9339 and 9391-9430).

## Proposed fixes (read-only; none applied)
- Give H-944 a holder: one chooser batch that dockets a matter for a person who would take it, then un-hold B27.13/.18/.26/.28; the failing probe is `aperture 2 --seeds 0 1 2` reading `determine` formed above 0.
- If no holder is named, delete the held B27 positions and the 23 `fold_*` fixtures with their H-915..938 rows, rather than keep them.
- Renumber the duplicated `H-943..946`.

## Inert / waiting / delete
- INERT, WAITING on B27.28 (held on H-944): `fold_*` x23; `bench_read`; sentence consequences (B27.26); appeal (B27.13).
- INERT, no holder: `determine` and `speak` forming (H-944); pleading to a hearing (`petition` 1 attempt, `open_case` 0) is B50's route, held.
- DELETE-CANDIDATE if H-944 stays unowned: the held B27 items, the 23 `fold_*` keys, `social_contest.bench_read`.

Skill friction: the brief's recipes `test_aperture.py` and `_lost_or_won_tell` do not exist; I used `test_in12_step9.py`, `test_u7_remit.py` and `test_sc_hearing_admission.py`.
