# What is missing, where it goes, and whom it must reach

## Status: PROPOSED (2026-12-23). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Characters" are the 46 named people; "groups" are the 54 settlement and guard cohorts. Scales: **H**
household, **C** community, **S** settlement, **T** territory, **D** duchy, **R** realm. Play figures are from
the built realm at seeds 0 to 2 over one to four seasons; they show what did not happen in those runs.
"Step" is the step of `00_head.md` §4 that fills the row.

## A. Justice

| missing | owner | scale | who acts | step |
|---|---|---|---|---|
| **A reason to hold a sitting.** A case waits without a date. Given only a general reason to convene, sittings happened at the wrong bench and no case was heard. The reason must go to the case's own judge, or to a seat above where that judge cannot convene | `rosters.yaml: occasion_answers` | S to R | the judge (`convene`) | 2 |
| **A bench that hears its sitting.** When the date comes, most benches do not learn of it (PR #770, finding 3). Calling and holding a sitting in one season would also make cases faster; without it, complaint to verdict takes about three seasons (PR #772, `03`, `convene`) | the news and time rules; the verb and time work | all | the judge | before 2 |
| **Notice and evidence.** The accused is not told and no witness is summoned | `loop/effects_information.py` | all | accused, witnesses (`speak`, `tell`) | 2 |
| **The court for a case.** A case opened in play names none, so the written hearings are never used. An unbuilt design chooses it by the authority of the judge's seat | `proposals/2026-12-07-strife-triggers-and-context-inputs/02_computed_case.md`; `rosters.yaml` | S to R | the loop | 2 |
| **Sentences carried out.** A case opened in play can end only in an oath of service. Surety, adjournment, precedent, loss of office or standing and acquittal are promised and not performed. Two sources give the sentence for a degree of success and disagree at Partial (`arrangements.yaml: disposal`; `data/arrangements.py::kind_at`) | `loop/effects_information.py::_eff_determine` | all | the loop | 2 |
| **A list of offences** and a sentence for each. A case now charges whatever the accuser happens to hold (all three at seed 0: that the accused arrived somewhere) | a table in `rosters.yaml` (`04_first_content.md` §2) | all | the judge, the wronged | 2 |
| **Wrongs reaching a bench reliably.** A witness who notices a covert deed can petition (not for spying), and a judge who learns of it can open a case; few petitions name a person (0, 1 and 1) | `queries/world_q.py` | S, T | the wronged | 2 |
| **Appeal, and which court has a place** by who holds the land | the offence table; `offices.yaml` | T to R | the convicted | 7 |
| **A court with guild authority**, though a constitution weighs one | `arrangements.yaml` | S | guild | 7 |

Already written to draw on: the excommunication tribunal and heresy investigation (`social_contest_v30.md`
§7, set aside as reference); the Venetian offence-and-court table and the 14-stage heresy procedure
(`research/social_contest_procedures/`).

## B. Orders, dues and officials

| missing | owner | scale | who acts | step |
|---|---|---|---|---|
| **An errand separate from a warrant.** Any order naming a person licenses that person's arrest | `rosters.yaml: warrant_sourced`, as designed in PR #772 (`03`, `arrest`) | all | the sender, the officer | 0 |
| **One-off tasks an order can require.** Over half of orders carry a standing form with duties; complying performs nothing | a new list `rosters.yaml: order_kinds`, kept apart from the player's order menu (`management_orders`, an open question of the plan) | H to R | `comply`, `evade / defy`, by characters and groups | 3 |
| **Dues, their remission in a bad year, unpaid wages** | the same list, and a due on the place | S, T | holder, payers, soldiers | 3 |
| **Local officials.** No mayor, magistrate or head of household for any of 38 settlements; no office on any community or household | `offices.yaml` | H, C, S | the holder | 7 |
| **Audit, removal, replacement.** Heirs are named for three offices; elected offices have no voters; some can be filled only from the King's seat | `offices.yaml`, `rosters.yaml: successions` | S to R | `confer`, `revoke`, `succeed` | 7 |

Research: term limits, paired inspectors and audit at end of term
(`research/fa_se_historical_precedent_research_v1.md`, `research/governance/`); kinds of order
(`.audit/2026-07-12-governance-compendium/43_directive_types.md`).

## C. Characters and groups

| missing | owner | scale | step |
|---|---|---|---|
| **Aims of their own.** Each named character's "want" is a line from the test suite; 19 written personal goals are never loaded; aims live in three files. Groups have none | `goals.yaml`, alone | all | 4 |
| **Past deeds, secrets and rumours at the start** | strife start cards first, then the five-year past (`01_events_and_decks.md` §7) | H to R | 4 |
| **Attributes:** 81 of 460 written, the rest redrawn for each world | `references/npc_registry.yaml` | H | 4 |
| **Who knows of whom by standing** (ED-IN-0334) | `queries/person_q.py` | all | 4 |
| **A side for each group:** none of 54 has a faction | `cohorts.yaml` (its loader has no such field) | S | 7 |
| **Kin:** 5 of 46 have any | registry `kin:` | H | 7 |
| **Command and healing**, which nobody holds | registry skills; role templates | all | 5 (healing), 7 |
| **Guilds** have no leader, template or land; **Schoenland** one person and no office | `rosters.yaml`, `offices.yaml` | S, R | 5 (Schoenland), 7 |
| **Arms and fighting styles:** traditions and techniques are never filled | registry, `cohorts.yaml` | H, S | 8 |

The absence of births is not a gap: the cast is closed at 46 named people for now (ED-WR-0011).

## D. Factions, war, religion

| missing | owner | scale | step |
|---|---|---|---|
| **Church influence and turmoil bring about nothing;** the theocratic ground for war always answers no | `queries/world_q.py`; bands in `rosters.yaml: clocks` | R | 6 |
| **The four powers' ratchet toward breakdown** (ED-IN-0339, 0341) | the same counts and their aims | D, R | 6 |
| **Ending a war.** Peace is each committed person releasing their own commitment (ED-IN-0288); no war was seen to end and no form is a truce | `instruments.yaml`; `covenant`, `release` | T to R | 6 |
| **Envoys; alliance, trade and marriage forms** | `instruments.yaml` | R | 6 |
| **Religion:** preaching, conversion, tithe, consecration. 41 church sites are used for upkeep alone | `verb_table.yaml`; uses for church sites | S, T | 6 |
| **A revolt becoming a faction** | `queries/world_q.py` | S, T | 7 |

Whether office duty and faction creed shape what officers choose (ED-IN-0335, 0338), beyond the built
refusal of some duties, has not been checked.

## E. The Southernmost

The Calamity site is a former populated region, and the game holds nothing of it: Askeheim has no
settlement and, at most, one stand-in broken harbour (`01_events_and_decks.md` §4).

| missing | owner | scale | who acts | step |
|---|---|---|---|---|
| **The place:** locked cities, snapped and oscillating ground, the two gates | Askeheim's row in `systems/settlements/valoria_geography_v30.yaml`; site kinds in `rosters.yaml` | T | travellers, the gate holders | 5 |
| **Reasons to go and things to learn:** records and knowledge of the Einhir, and what the Church would suppress | records and places seeded at world build; `modules/fieldwork/` | T, H | `move`, `examine`, `research`, `tell`; the Church `open_case` | 5 |
| **Forgetting:** what a visitor keeps of what they saw | the rule that records what a witness learns (`loop/witness.py`) | person | the visitor | 5 |

## F. Goods, works, forces, inquiry

| missing | owner | scale | step |
|---|---|---|---|
| **Goods made and moved** (0, 5 and 2 transfers or takings); grain falls 28 to 47% while ore trebles | `rosters.yaml: recipes`; verb rows | S, T | 8 |
| **Coin** | recipes, a mint | R | 8 |
| **Works and armies declared in play;** the buildings nine troop types need | `venues.yaml`, `boot/realm.py` | S | 8 |
| **Works that blunt a disaster:** granary, sea wall, dredging, quarantine (costed in `research/proactive_governance_scale_research_v1.md`) | `venues.yaml`, the deck | C, S | 8 |
| **Army upkeep:** zero for every troop type and read by nothing | `references/troops.yaml`, `loop/matter.py` | T, D | 8 |
| **Armies that fight:** 19 marches and 9 fields at seed 0, all between characters, no army | how a march gathers its force | T | 8 |
| **Inquiry with depth:** a search is one roll that returns a find | `modules/fieldwork/` | H, S | 8 |

## G. What each scale and module receives

| scale | today | gains, at step |
|---|---|---|
| household | ties for five people | fever and tending (5); old wrongs (4); kin (7) |
| community | no office, order or card | camp disease (5); barring a road (3); leaders (7) |
| settlement | most events; no officials | the bad year (1); cases (2); weather (5) |
| territory | harvest; holders | the Southernmost and the tear (5); dues (3); armies (8) |
| duchy | dukes; little else | hard winter (5); counts (6) |
| realm | crown, Church, foreigners | foreign instructions (5); thresholds (6) |

| module | receives from this content |
|---|---|
| social contest | dated cases (2); dues and terms (3) |
| settlements | weather and disease (5); works (8) |
| bodies | disease and wounding (2, 5) |
| combat | arrests resisted and violent wrongs (2) |
| mass battle | armies made in play (8); no card reaches it before then |
| fieldwork | forgeries and covert offences (2); the Southernmost and the tear's pattern (5) |

## H. Content that loads and is never chosen

Worn buildings are not restored, and news alone raises general acts. A row above is finished only when its
verb is carried out by someone who had the reason, by the test in `00_head.md` §3.
