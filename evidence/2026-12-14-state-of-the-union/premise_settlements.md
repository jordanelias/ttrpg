**Verdict: the premise holds to "its people work to grow and make things / feeds its people / a hungry place suffers", then breaks at trade and at "a lord can found or build". Depth: EXECUTES at module scale (modules/settlements/) and at season scale on the valley fixture; FORMS for transfer, exchange, migrate (formed and offered, attempted 1, 1 and 3 times); found, build and work FORM for one person each and are never chosen; FIRES only for yield, stores and hunger body-loss. Tested on fixtures and one realm seed, so the FIRES counts are NOT OBSERVED, not INERT.**

Premise [ASSUMPTION, from CURRENT.md's name "Settlement / territory"]: *a settlement has people, stores and works: its people work to grow and make things, the place feeds its people and trades with others, a hungry place suffers and may empty, and a lord can found or build new works.* Scope SLICE, verbs work, tend, found, build, exchange, transfer, requisition, migrate; exit = stocks, population, Event log. O (appendix) was written before any note or code was read. N = verb_table notes, HANDOFF_SE, hole_register, v14 plan.

Runs: `valley.build(0)` hand-built acts (n=16 per arm, fresh world, varied act ids); module calls on hand-built records; `valley.run` seed 0 (ended `emptied`, 3 seasons); `build_realm(0)` + shipped chooser, 4 seasons, content_hash 8fec2267fe73; `harness.aperture 3 0`. Scratch: pc_settlements/.

## Link table, module scale (`modules/settlements/`, direct calls)
| # | link | O | N | C observed | verdict | file:line |
|---|---|---|---|---|---|---|
| 1 | people, stores, works exist | headcount, stock, works list | housing/fabric | housing pop 4/cap 2; floor 3 with no dwelling | FOLLOWS | housing.py:29-36 |
| 2 | work makes things | output scales with fabric and hands | produce | field cond 1000/500/0 gives 40/20/0 grain; weather 0.5 x hands 0.5 gives 10 | FOLLOWS (EXECUTES) | produce.py:46-60 |
| 3 | feeds people | eating drains stock; short means harm in proportion | subsist | fed: no fall, stock 100 to 80; short 30 units: body 700; 10: 850 | FOLLOWS | subsist.py:75-131 |
| 4 | zero/empty bounds | no weight, no hunger | -- | weight-0 eater: no fall | FOLLOWS | larder.py:77 |
| 5 | works ceiling | 2 of 3 terms gives 2/3 | fabric | 666 | FOLLOWS | fabric.py:30-35 |

## Link table, season scale (loop/ + MATTER)
| # | link | O | N | C observed | verdict · cause | file:line |
|---|---|---|---|---|---|---|
| 1 | state exists | -- | -- | valley and realm hold rungs, sites, cohorts | FOLLOWS | -- |
| 2 | people grow things | yield each season | automatic yield x hands (`labour_mode on`) | realm 4 seasons: `yield.taken` 145, `stores.changed` 373 | FOLLOWS at FIRES | matter.py:902-956 |
| 3 | `work` | labour makes goods | raises a works' fabric toward its ceiling, grows nothing | on a built site (cond 0, ceiling 666): `site.worked` 2 of 8, `work.failed` 6 of 8; rises 67 and 134; on a full site 0 | DEPARTS · WORD: "work" yields nothing; farming is automatic, not an act | effects_economy.py:26-111 |
| 4 | `work` chosen | a farmer works | -- | realm: formed 1, attempted 0; valley: miller's `work` 2, both `work.unavailable` (cause inferred: site 1000 above works ceiling 0) | INERT at FORMS-to-choice · COMPOSITION | world_q.py::ceiling; valley.yaml |
| 5 | feeds people | stock drains by headcount | -- | valley: field town holds grain 103, salt 0, band `starving`, body 930 | DEPARTS · WORD: `starving` fires on one missing kind (salt); grain-only: body falls 100 per season (module run) | rosters.yaml:2686-2688; world_q.py:2771 |
| 6 | hungry suffers | harm tracks shortfall; logged with cause | -- | seam cohort (no food): body 1000, 400, dead, `person.died` season 2 (whole weight-2 cohort at once) | FOLLOWS at EXECUTES/valley; realm: `body.changed` 15, deaths 0 (4 seasons) NOT OBSERVED | matter.py:787-826 |
| 7 | may empty | place marked empty; people leave or die | -- | valley ending `emptied` (3 seasons); band `empty` read by valley + harness only | FOLLOWS (valley); hunger band is a report the loop never reads | world_q.py:2783; valley.py:265 |
| 8 | hungry people have an exit | flee, or be relieved | migrate | seam cohort's acts: `tend` on itself refused (tend needs a ration); no `migrate` by it; migrate by a sworn man refused (`room`, harbour 4/4); no `transfer` formed in 3 seasons | INERT at FORMS · COMPOSITION (a state with no exit) | verb_table `tend` fed clause |
| 9 | thinning, regrowth, mend | cohort thins before dying; fed place regrows | famine_loss, regrow_seasons, body_mend | shipped 0, 0, False; a cohort dies whole at body 0 | INERT (shipped off), WAITING | fixtures.py:727, 741, 748 |
| 10 | trade (`exchange`) | two-way, conserved | holder's regard "NOT BUILT"; consent `offer` HELD | reeve (holds harbour): `exchange.made` 4 of 16, `.failed` 12; conserved (store sums equal) | FOLLOWS at EXECUTES | effects_economy.py:332-389 |
| 11 | trade chosen | neighbours trade | -- | realm: exchange formed 26, attempted 1, refused (`stores`); made 0 | FORMS, FIRES 0 in n=3-4 seasons | aperture funnel |
| 12 | standing | only the holder moves his stock | eligibility `own \| remit \| hold:<store>` | hand-built `transfer` of the territory granary by `p_miller` (no seat, no hold): `transfer.made` 9 of 16; same for `exchange` of the harbour's salt: 7 of 16; control via seat 4 of 16 | DEPARTS · COMPOSITION: `own` is always true, so the other two alternatives never bind; only the person-side `_giving_rungs` guards computed acts | resolve.py:299-315; world_q.py:6284 |
| 13 | requisition | a lord takes stores under authority | council licence | no seat: `.unauthorized`; seat, settlement target: `.unlicensed` (no council `resolution` exists in valley/realm); P-control not reached | N-controls FOLLOW; P UNREACHED; realm formed 10, attempted 0 | verb_table licence; rosters.yaml:3288 |
| 14 | found/build refuse the stranger and the unfunded | refused, visible | -- | `build.refused` for stranger and for no timber at the works' rung (16 of 16) | FOLLOWS | effects_founding.py:49-120 |
| 15 | lord builds | cost paid, site exists, produces later | build at cond 0 | with timber planted (PROXY): `site.built` 2 of 16, `build.failed` 14 (Failure-band loses the stake) | FOLLOWS at EXECUTES, FIRES 0 | effects_founding.py:251-320 |
| 16 | lord founds | new hearth under his hold | -- | not re-run (realm build too slow); `test_in45_planned_works.py:145` is the existing EXECUTES; realm funnel: found formed 1, attempted 0 | FORMS only; FIRES 0 | aperture; plan v14.md:324 |
| 17 | built works then yield | new dwelling raises capacity, new field yields | -- | valley's own works is unpayable (timber sits in the seam; nothing `transfer`s it) | UNREACHED beyond link 15 | valley.yaml; ED-SE-0065 |
| 18 | calendar/weather | winter lean | season_terms | weather draw ON (0.5/1/2 table); `season_terms` all 1.0; `season_spell_draw` `()` | weather FOLLOWS; calendar INERT (shipped off) | fixtures.py:566, 573; rosters.yaml:2728 |
| 19 | the "census" | seasonal hunger census | -- | `loop/census.py` only individuates a person a `person.demanded` names; the hunger census is `harness/populated.py::census` | WORD: the step's name misleads | census.py:1-30 |

## Play-back
Valley, control chooser: the seam village has no food. Its two-person cohort loses most of its strength the first season and is gone by the second; nobody carries grain from the granary, and nobody leaves. Meanwhile the field town sits on a hundred measures of grain and is called "starving" for want of salt. The miller keeps being offered to `work` a field that is already at full strength and is told it is unavailable; his cohort's "tend yourself" is refused for lack of a meal. The lord is offered to requisition one measure of grain and is told he has no licence. The valley ends "emptied", as it was built to. Premise says a lord can found or build; the log shows him failing to requisition one grain. Surprise: the one verb that would have saved the village (transfer from the granary, or the cohort moving) is never formed in three seasons.

## Proposed fixes (read-only run; none applied)
1. Link 12: make a transfer/exchange `from` the actor's own or a held/remit rung in the effect (or typed cell), as `release` does (predicates.py:486-507). Executes test: the p_miller arm above must give `transfer.refused`. [INTENT UNDETERMINED]
2. Link 5/WORD: rename the `starving` band for a single short kind, or drop salt from the necessity weights; Jordan's value, so a rename only.
3. Link 3/WORD: say in the verb row that `work` raises a works' fabric (it is `restore`'s twin); the premise's "grow" is MATTER.
4. Link 8: a cohort short of a kind should be offered migrate/transfer before `tend`; test = seam cohort acts in the valley, 3 seasons.
5. Link 19: rename `loop/census.py`'s step doc or move the hunger census out of the harness name.

## Inert / waiting / delete
- WAITING: found, build, work chosen (R-04.c6, B12c close-remainder; `found` "may stay unattempted", v14.md:324); `craft` formed 0 (needs a built workshop); exchange `offer` consent (B12c.17, HELD); requisition P-path (B12c.34, then B50); famine_loss/regrow_seasons/hunger_loss (B98.31, v12_part29_cont.md:386); body_mend (B37p.05, part34_cont.md:261); `season_terms` calendar (B98 row 36, part44_cont.md:87-90); hunger-band reader (HZ-B, v14.md:284).
- INERT, no holder found: `world_q.hunger` has no loop reader (only valley and harness); `season_factor_draw`'s table entries "read by nothing" (fixtures.py:563-566); `rosters.yaml: consent_acts` "read by no effect" (rosters.yaml:3290-3292); link 12's two dead eligibility alternatives.
- DELETE-CANDIDATE (if Jordan holds to "no inert"): the entries of `season_factor_draw` (keep the switch as a bool); `hunger_band_floors` bands if HZ-B does not take them (unverified).

## Appendix: O, written first
1 place has a headcount, a stock, a works list. 2 work adds to stock; none, none. 3 eating drains stock by headcount, once a season. 4 trade is two-way and conserved, distinct from gift and seizure. 5 shortfall harms in proportion, logged. 6 emptiness reached at zero people, with a trace. 7 only a holder founds or builds; cost paid from stores; a new work shows next season. 8 the decision layer offers these to actors unaided.
