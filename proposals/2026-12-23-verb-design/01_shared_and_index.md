# Shared repairs, and every verb on one line

## Status: PROPOSED. Merging this ratifies nothing; every item is held back. No game code changes.

Parts 03 to 05 were designed separately and found several of the same faults. Each is settled here once. Where a part says otherwise, this file and `02_choice.md` govern. Paths are under `engine/season/`.

## Shared repairs

| | fault | one owner, and the repair | verbs | settled between |
|---|---|---|---|---|
| S1 | Acts done face to face are offered on people who are absent or unknown | `decision/options.py::opening_set`: every person a row requires `with` the actor must be among those the actor believes present. Revises B11.69, which kept strangers on purpose | interview, tie, argue, train, tend and others; parts add the `with` cell to conspire, retain, arrest, speak | `02` §2.2 |
| S2 | The person an act is done to is treated as a bystander who must notice it | `epistemic.py::notice`: excuse whoever is at either end of a changed edge, and the named counterparty. The same owner covers the holder a paper is seized from and the townspeople of a razed town | confer, revoke, pardon, dispatch, determine, declare, seize, raze, interrogate | `03` shared cause 1; `04` seize; `05` raze |
| S3 | The dice are thrown before the act is checked for being possible | **Per row, move the test the effect already makes into the row's precondition**, one function read by both (03 §B.3, `architecture/meta/03_VERBS_AND_LOOPS.md`). The choice step can then decline it too. Not taken: asking every effect "would you do anything?" after a lost roll. It is one edit, but it relies on no effect having side effects, which was not verified | arrest, capture, carry, seize, forgive, reconstruct, survey, the six army verbs, raze, sabotage, craft, restore, exchange, requisition, give | `03` cause 4; `04` cause 4; `05` cause 1 |
| S4 | A reported success writes nothing, or a half success does more harm than a full one | Each effect: a success kind is earned only by a write, and Partial never takes more than Success | succeed, speak, discharge_troops, requisition, create_record, assign_troops | each part |
| S5 | A bond or duty lands on someone who has not consented or does not know | It opens only in their presence, or by their own later act | conspire, retain, covenant, exchange, comply, evade / defy | `04` cause 5; `05` exchange |
| S6 | A stamped situation gives nobody a reason | `rosters.yaml: occasion_answers`, one row at a time (ED-FA-0057) | the 10 never chosen for want of a reason | `02` §2.1 and §2.9, which take, hold or overrule every row the parts proposed |

S3 and S1 change which acts happen, so they move seeded results; S3 should not be mixed with another change that does.

## Every verb

*Work:* what the verb itself needs; shared repairs are not counted against it. *Why:* from the runs in PR #770 and `02_choice.md` §3; blank where nothing odd was seen. *Part:* where the design is.

| verb | subsystem | premise fit | work | why rarely or oddly chosen | part |
|---|---|---|---|---|---|
| `petition` | Debate and hearings | fits | leave |  | 03 |
| `carry` | Debate and hearings | fits after change | code | rare: paper already docketed | 03 |
| `open_case` | Debate and hearings | fits after change | code |  | 03 |
| `convene` | Debate and hearings | fits after change | code | never: offered, too little reason | 03 |
| `speak` | Debate and hearings | fits after change | code | never: no sitting held | 03 |
| `determine` | Debate and hearings | fits after change | code | never: no sitting held | 03 |
| `argue` | Debate and hearings | fits after change | code | often: people absent | 03 |
| `construe` | Debate and hearings | fits after change | code | never: no order that reads otherwise | 03 |
| `interrogate` | Debate and hearings | fits | leave | never: no prisoner | 03 |
| `utter` | Debate and hearings | fits after change | code |  | 04 |
| `tell` | Debate and hearings | fits | code |  | 04 |
| `lie` | Debate and hearings | fits after change | new code |  | 04 |
| `give` | Debate and hearings | fits | leave | rare: papers addressed to nobody | 05 |
| `examine` | Investigation and papers | fits | code |  | 04 |
| `research` | Investigation and papers | fits | leave |  | 04 |
| `surveil` | Investigation and papers | fits after change | code |  | 04 |
| `survey` | Investigation and papers | fits | data | liked places draw it | 04 |
| `reconstruct` | Investigation and papers | fits after change | code | never: known, not offered | 04 |
| `interview` | Investigation and papers | fits after change | code | often: people absent | 04 |
| `create_record` | Investigation and papers | fits after change | code |  | 04 |
| `forge` | Investigation and papers | fits | data |  | 04 |
| `conceal` | Investigation and papers | fits after change | code | often: drawn by liking | 04 |
| `destroy_record` | Investigation and papers | fits | leave | never: rightly rare | 04 |
| `issue` | Orders, offices and custody | fits | leave | rare: little to order | 03 |
| `dispatch` | Orders, offices and custody | fits after change | code |  | 03 |
| `comply` | Orders, offices and custody | fits after change | code |  | 03 |
| `evade / defy` | Orders, offices and custody | fits after change | code |  | 03 |
| `warrant` | Orders, offices and custody | fits after change | code | rare: few cases reach the right seat | 03 |
| `arrest` | Orders, offices and custody | fits after change | code | never: no heard warrant | 03 |
| `pardon` | Orders, offices and custody | fits after change | code | never: nobody held | 03 |
| `release` | Orders, offices and custody | fits | code |  | 03 |
| `confer` | Orders, offices and custody | fits | code |  | 03 |
| `revoke` | Orders, offices and custody | fits after change | code | never: offered, too little reason | 03 |
| `succeed` | Orders, offices and custody | fits after change | code | never: no seat fell empty | 03 |
| `establish` | Orders, offices and custody | fits | leave |  | 03 |
| `restore` | Settlements and goods | fits | data | never: offered, too little reason | 05 |
| `build` | Settlements and goods | fits | data |  | 05 |
| `found` | Settlements and goods | fits | leave |  | 05 |
| `work` | Settlements and goods | fits after change | data |  | 05 |
| `craft` | Settlements and goods | fits after change | new code | never: held back by a switch | 05 |
| `transfer` | Settlements and goods | fits after change | code |  | 05 |
| `exchange` | Settlements and goods | fits after change | code | rare: other side not asked | 05 |
| `requisition` | Settlements and goods | fits | code | often: no licence | 05 |
| `raze` | Settlements and goods | fits after change | code | never: rightly rare | 05 |
| `declare` | Factions, bonds and strife | fits after change | code | rare: mostly by the wrong people | 03 |
| `covenant` | Factions, bonds and strife | fits after change | code |  | 04 |
| `conspire` | Factions, bonds and strife | fits after change | code |  | 04 |
| `retain` | Factions, bonds and strife | fits after change | code | never: offered, too little reason | 04 |
| `oblige` | Factions, bonds and strife | fits | code |  | 04 |
| `commit` | Factions, bonds and strife | fits | code | often: not admitted | 04 |
| `seize` | Factions, bonds and strife | fits after change | code | never: paper not known wanted | 04 |
| `sabotage` | Factions, bonds and strife | fits | leave | never: holder not known | 05 |
| `riot` | Factions, bonds and strife | fits | leave |  | 05 |
| `recruit` | Armies | fits | code | never: offered, too little reason | 05 |
| `form_unit` | Armies | fits | code | never: offered, too little reason | 05 |
| `assign_troops` | Armies | fits | code | never: offered, too little reason | 05 |
| `disband_unit` | Armies | fits | data | never: offered, too little reason | 05 |
| `discharge_troops` | Armies | fits | code | never: offered, too little reason | 05 |
| `order_unit` | Armies | fits | code | never: offered, too little reason | 05 |
| `march` | Armies | fits after change | code |  | 05 |
| `surrender` | Armies | fits after change | code | rare: no sieges | 05 |
| `seize_place` | Armies | fits after change | code |  | 05 |
| `marshal` | Armies | fits after change | code | never: front not known | 05 |
| `fight` | Personal combat | fits | leave | rare: by design | 05 |
| `capture` | Personal combat | fits after change | code | never: no prisoner-taking situation | 03 |
| `challenge` | Personal combat | fits after change | code |  | 05 |
| `accept` | Personal combat | fits | code | rare: few challenges heard | 05 |
| `tend` | Persons' own lives | fits | code | often: food not there | 05 |
| `train` | Persons' own lives | fits after change | code | often: pupil absent | 05 |
| `forgive` | Persons' own lives | fits | code | rare: no making of amends | 04 |
| `move` | Persons' own lives | fits after change | code |  | 05 |
| `migrate` | Persons' own lives | fits after change | code | often: only option open | 05 |
| `tie` | Threadwork | held | held | often: partner absent | 04 |
| `knot` | Threadwork | held | held | never: held | 04 |
| `thread_read` | Threadwork | held | held | never: held | 04 |
