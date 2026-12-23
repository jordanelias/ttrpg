# Missing content in the season loop, part 2: verbs and actions

## Status: COMPLETE. Reference only. Head: `content_gap_check.md`.

All 75 rows of `verb_table.yaml`, each listed once. "Never tried" and similar figures are from
`verb_premise_check.md` (three seeds, four seasons) or from one four-season run at seed 0.
Behaviour findings about individual verbs are in that report; this part records what content each lacks.

## Missing content stops or empties these (43)

| verbs | what is missing | where it goes |
|---|---|---|
| `issue`, `dispatch`, `comply`, `evade / defy` | No list of things an order can require. `rosters.yaml: management_orders` is empty and marked as blocked on content. An errand has no task. | `rosters.yaml: management_orders`, `instruments.yaml` |
| `warrant`, `arrest`, `seize` | No offence, and nothing that tells a warrant from an errand: any order whose terms name a person serves (`world_q.warrants_for`), and `dispatch` writes the sent man's name there. A proper `warrant` is not on the list of papers whose content is announced, so its officer learns it exists and not whom it names (`verb_premise_check_part7.md`). | `rosters.yaml: record_kinds` (a kind of order), `rosters.yaml: proclaimed` |
| `open_case` | No offence list. | see the tribunal table |
| `convene`, `determine`, `speak` | No calendar, and no standing reason to do any of the three (`rosters.yaml: occasion_answers` has no row). `determine` and `speak` need a dated sitting. | see the tribunal table |
| `interrogate`, `pardon` | Need someone detained or restrained; no verdict or arrest produces one in play. Nothing a computed sentence does can be pardoned. | follows from the courts |
| `petition`, `carry` | A petition says what it is about and never what is asked; there is no grant or refusal. `carry` names no recipient, so a household's petition reaches no bench. | `queries/world_q.py`, `loop/effects_information.py` |
| `examine`, `research`, `surveil`, `reconstruct` | Nothing is hidden to find: no clues, no archive, no hidden places (`World.hidden_places` is empty). Only other people's covert deeds can be uncovered. | records and places seeded in `boot/realm.py` |
| `forge` | A forgery can change one name only, never what a paper orders or says. | `rosters.yaml: forged_key` |
| `march`, `recruit`, `form_unit`, `assign_troops`, `disband_unit`, `discharge_troops`, `order_unit`, `marshal` | Which factions have an army is decided by a dice roll when the world is made (`harness/army_presets.py`): seed 1 gives one faction an army, seed 3 three. The knightly order gets none. | authored armies written directly by `boot/realm.py` |
| `surrender` | Needs a siege; the only march posture written is `storm`, so none is ever laid. | `rosters.yaml: march_postures` |
| `confer` | Nine elected posts have no electorate and no ballot; their only other route is a sitting, which never happens. | `offices.yaml`, an election arrangement |
| `requisition` | 49 of 50 refused for want of a licence; only a verdict of a council creates one, and no council sits. | follows from the courts and calendar |
| `give`, `transfer`, `exchange` | `give` moves papers and places only: no goods, coin or gifts to a person. `transfer` and `exchange` are offered and never taken up. | verb rows; the choosing weights in `rosters.yaml: tables.alignment` |
| `work`, `build`, `craft` | Only the 5 works written at the start can ever be worked or built; play cannot write a new one. No mint or smithy; only coin and arms recipes, and crafted arms arm nobody. | `boot/realm.py`, `rosters.yaml: recipes` |
| `tend` | Nobody has the healing skill. | `references/npc_registry.yaml` |
| `train` | Can raise skills, but seven verbs depend on `command`, which nobody holds at the start. | `references/npc_registry.yaml`, `rosters.yaml: lifepath_templates` |
| `migrate` | No reason to move is written anywhere (H-168), yet it is a quarter of all acts. | the person's decision weights |
| `covenant` | Terms can be any stated ought, often a creed; no terms written for peace, cession, marriage or passage. Dues are payments that never happen. | `instruments.yaml`, `rosters.yaml` |
| `thread_read`, `knot` | Withheld, or with no effect and no partner named; the seven listed thread operations have no verb. Held by ruling (the thread lane). | held |

## Content is present; the game rarely or never chooses them (11)

`capture`, `fight` (both need a war, crime or duel, and those rarely arise), `raze`, `retain`,
`forgive` (H-340), `sabotage`, `destroy_record`, `conceal` (posing as someone never happens: nothing
names whom to pose as), `revoke` and `restore` (recorded as broken by earlier changes and owed a repair,
`ED-IN-0515`; that is a fault, not missing content), `succeed` (only 3 of 34 posts pass by inheritance, and nobody
died in the four-season run).

## They run, and little or nothing follows (5)

| verb | what is missing |
|---|---|
| `argue` | the proposition argued for is read by nothing |
| `construe` | the reading binds nobody |
| `found` | the founded house has no members |
| `conspire` | a plot of one, with a target and no plan |
| `create_record` | what gets written is mostly that a person exists; it cannot write a works or an army |

## No content gap found (16)

`commit`, `tie`, `oblige`, `challenge`, `accept` (there is no verb to decline), `declare`, `establish`,
`seize_place`, `release`, `riot` (names no grievance, a judgment), `survey`, `tell`, `lie`, `utter`,
`interview`, `move`. Some of these have behaviour faults recorded in `verb_premise_check.md`.

## Actions the design documents name that have no verb

The design documents are reference only, so this is intent, not a requirement. "Already deferred" means
an earlier decision or proposal parked it; those are not reopened here.

| action | state |
|---|---|
| Thread operations (leap, weave, pull, lock, dissolve, mend and the rest) | already deferred |
| Proclaim a decree to a place | already deferred |
| Move a motion: censure, embargo, blockade, outlawry, ratify a treaty | a parliament is written; no verb opens a motion |
| Truce, peace, alliance, trade treaty | `covenant` could carry them; none of the 11 written forms is one of these |
| Gift or bribe of goods to a person | no verb |
| Put down unrest; sponsor a festival, market or shrine | `riot` exists, nothing answers it |
| Marriage with terms; adoption | no verb creates a family tie |
| Church excommunication | a court is written; no act names it |
| Flee or decline | no verb |
| Steal | already deferred |

[CONFIDENCE: medium — why `transfer`, `exchange`, `marshal`, `reconstruct` and `warrant` are offered or
possible yet unused was not traced in every case]
