# Content each verb lacks

## Status: PROPOSED (2026-12-23). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

All 75 rows of `engine/season/verb_table.yaml`, each listed once. Behaviour findings about single verbs
are in `verb_premise_check.md` (PR #770); this file records the content each lacks. Play figures are from
the built realm at seeds 0 to 2 over four seasons, or seed 0 alone where one figure is given.

## Missing content stops or empties these (43)

| verbs | what is missing | where it goes |
|---|---|---|
| `issue`, `dispatch`, `comply`, `evade / defy` | No list of one-off tasks an order can require, such as assigning a person or raising an army (`02_gaps.md` B). Over half of orders name one of 11 standing forms with duties the code reads; complying opens an obligation and performs nothing. An errand has no task. | a new `rosters.yaml: order_kinds` |
| `warrant`, `arrest`, `seize` | No list of legal offences, and nothing that tells a warrant from an errand: any order whose terms name a person serves (`world_q.warrants_for`), and `dispatch` writes the sent man's name there. A proper `warrant` is not on the list of papers whose content is announced, so its officer learns it exists and not whom it names (`verb_premise_check_part7.md`). | `rosters.yaml: warrant_sourced` (PR #772, `03`, `arrest`), `rosters.yaml: proclaimed` |
| `open_case` | No list of offences in law and no sentence per offence. Who morally condemns which deed exists (`rosters.yaml: tables.alignment`). | `02_gaps.md` A |
| `convene`, `determine`, `speak` | No calendar, and no standing reason to do any of the three (`rosters.yaml: occasion_answers` has no row). `determine` and `speak` need a dated sitting. | `02_gaps.md` A |
| `interrogate`, `pardon` | Need someone detained or restrained; no verdict in play produces one. A case opened in play can end only in an oath of service. | follows from the courts |
| `petition`, `carry` | A petition says what it is about and never what is asked; there is no grant or refusal. `carry` names no recipient. A few petitions name a person and reach a judge's list (0, 1, 1 at seeds 0 to 2). | `queries/world_q.py`, `loop/effects_information.py` |
| `examine`, `research`, `surveil`, `reconstruct` | No clue, archive or hidden place is written (`World.hidden_places` is empty). Inquiries return findings (17 to 19 in four seasons); none is known to uncover something authored. | records and places seeded in `boot/realm.py` |
| `forge` | A forgery can change one name only, never what a paper orders or says. | `rosters.yaml: forged_key` |
| `march`, `recruit`, `form_unit`, `assign_troops`, `disband_unit`, `discharge_troops`, `order_unit`, `marshal` | Which factions have an army is decided by a dice roll when the world is made (`harness/army_presets.py`): seed 1 gives one faction an army, seed 3 three. The knightly order gets none. | authored armies written directly by `boot/realm.py` |
| `surrender` | Needs a siege; the only march posture written is `storm`, so none is ever laid. | `rosters.yaml: march_postures` |
| `confer` | Nine elected posts have no voters and no occasion for a vote, though an election hearing is written. A superior can fill them by appointment. | `offices.yaml`; an occasion to hold the election |
| `requisition` | Most are refused for want of a licence (49 of 50, 55 of 72, 57 of 66); only a verdict of a council creates one, and no council sits. | follows from the courts and calendar |
| `give`, `transfer`, `exchange` | `give` moves papers and places only: no goods, coin or gifts to a person. `transfer` and `exchange` are rarely taken up. | verb rows; the choosing weights in `rosters.yaml: tables.alignment` |
| `work`, `build`, `craft` | Only the 5 works written at the start can ever be worked or built; play cannot write a new one. No mint; a smithy exists only as one authored works; only coin and arms recipes, and crafted arms arm nobody. | `boot/realm.py`, `rosters.yaml: recipes` |
| `tend` | Nobody has the healing skill. | `references/npc_registry.yaml` |
| `train` | Can raise skills, but seven verbs depend on `command`, which nobody holds at the start. | `references/npc_registry.yaml`, `rosters.yaml: lifepath_templates` |
| `migrate` | No reason to move is written anywhere (H-168), though it is one of the commonest acts. | the person's decision weights |
| `covenant` | Terms can be any stated ought, often a creed. Forms cover tribute and surrender; none is written for peace, cession, marriage or passage. Dues are payments that were not seen to happen. | `instruments.yaml`, `rosters.yaml` |
| `thread_read`, `knot` | Withheld, or with no effect and no partner named; the seven listed thread operations have no verb. Held by ruling (the thread lane). | held |

## Content is present; the game rarely or never chooses them (10)

`capture` (needs war or crime), `fight` (war, crime, defence or enmity), `raze`, `retain`,
`forgive` (H-340), `sabotage`, `destroy_record`, `revoke` and `restore` (both work when chosen and are always outscored,
`verb_premise_check_part11.md`; `ED-IN-0515` records them as regressions to repair), `succeed` (only 3 of 34 posts pass by inheritance, and nobody
died in the four-season run).

## They run, and little or nothing follows (5)

| verb | what is missing |
|---|---|
| `argue` | the proposition argued for is read by nothing |
| `construe` | the reading binds nobody |
| `found` | the founded house has no members |
| `conspire` | plots recruit members; no plan or outcome is written |
| `create_record` | what gets written is mostly that a person exists; it cannot write a works or an army |

## No content gap found (17)

`commit`, `tie`, `oblige`, `challenge`, `accept` (there is no verb to decline), `declare`, `establish`,
`seize_place`, `release`, `riot` (names no grievance, a judgment), `survey`, `tell`, `lie`, `utter`,
`interview`, `move`, `conceal`. Some of these have behaviour faults recorded in `verb_premise_check.md`.

## Actions the design documents name that have no verb

The design documents are reference only, so this is intent, not a requirement. "Already deferred" means
an earlier decision or proposal parked it; those are not reopened here.

| action | state |
|---|---|
| Thread operations (leap, weave, pull, lock, dissolve, mend and the rest) | already deferred |
| Proclaim a decree to a place | already deferred |
| Move a motion: censure, embargo, blockade, outlawry, ratify a treaty | a parliament is written; no verb opens a motion |
| Truce, peace, alliance, trade treaty | `covenant` could carry them; no written form is a truce, peace, alliance or trade treaty |
| Gift or bribe of goods to a person | no verb |
| Put down unrest; sponsor a festival, market or shrine | `riot` exists, nothing answers it |
| Marriage with terms; adoption | no verb creates a family tie |
| Church excommunication | a court is written; no act names it |
| Flee or decline | no verb |
| Steal | already deferred |
