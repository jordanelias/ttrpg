# The season as a container of time: brief for a discussion session

## Status: PROPOSED, NOT RATIFIED. Merging this file ratifies nothing. Reference only.

**Opening brief only; overtaken in part on 24 December.** Days, the two caps of five and free orders are now ruled (R8 to
R15 and R23 on PR #769, parts 2 and 9). The text below is as written on 23 December.

Purpose: to carry one open design discussion into its own session. Jordan, 2026-12-23: "This time
discussion should become its own session for interrogation." Nothing here is built.

**What it would change in `engine/season/`:** how a season is divided, what a `Scene` records, what
`decision/choose.py::pack_scenes` prices and releases, and `loop/deliberate.py`'s duplicate filter.

## 1. Jordan's words

Verbatim in `registers/editorial_ledger_in.jsonl`, `ED-IN-0516`, items (1) to (5). Read that row
first; it governs over any paraphrase here. In short: (1) a working definition of "doing a thing";
(2) paperwork is free but capped; (3) and (4) time budgets and days, both open; (5) the requirement:
a season that contains everything, sequences with no time conflict or duplication, and no spam.

Earlier rulings that bear on it: 2026-09-02, five scenes per character per season
(`engine/season/state/carriers.py`, the `Scene` docstring); `ED-IN-0360` (A-104), management orders
cost no scene budget.

## 2. What the loop does now (read in the code, 2026-12-23)

| subject | behaviour | where |
|---|---|---|
| container | calendar and matter run once a season, then five rounds of decide, resolve, encounter, witness | `loop/driver.py::season` |
| budget | 5 scene points, less body and travel penalties, floor 1; one scene released per person per round | `decision/budget.py`; `data/fixtures.py` `scene_budget`, `scenes_per_lap` |
| scene | up to 3 acts; more than one slot costs 2; records the person who started it, no other participant, no place | `state/carriers.py::Scene` |
| cost | only the person who starts a scene pays | `loop/deliberate.py` |
| duplicates | a successful act is not repeated on the same subject and counterparty that season; a precondition refusal bars a retry until news arrives; a lost contest may be retried | `loop/deliberate.py::_drop_what_was_already_done`, `_closed_by_refusal`; `data/verbs.py::opportunity_key` |
| paperwork | `rosters.yaml: management_orders` is empty, so every order costs a scene; once filled, `pack_scenes` releases every free order ranked, with no cap | `decision/choose.py::pack_scenes` |
| days | none: the season is the smallest unit of time | search of `engine/season` for days and durations |
| two people claiming one thing | ordered by content hash (`rival_precedence: hash`; a drawn arm exists and is off) | `loop/resolve.py` |

How often one person is the object of several scenes in one round was measured later: PR #769 part 2 §7.

**Options a person weighs** (one season, realm seed 0, 381 ranked lists, crowds included; the low median is the crowds, and
the 46 characters alone have 105 to 144 at a middle choice): median 2, 75th percentile
98, 90th 256, largest 2,536. The largest unranked set was 5,987: `tell` 1,926 (76 subjects, 9
listeners, 107 things said), `lie` 1,314, `covenant` 1,120, `issue` 490. An option is verb, subject,
addressee and content, which is why options far outnumber the verbs.

## 3. What was proposed in the originating session (Claude's, not ruled)

1. The season is a fixed calendar; each activity takes a span of it. Each activity carries two
   numbers: days you must attend, and days until it finishes.
2. A scene names everyone present and the place, and books the span for all of them. Where two claim
   one person, the precedence draw picks; the other waits for a free span or lapses.
3. One matter, one record: a petition, accusation or muster is open until answered, cannot be filed
   again while open, and is answered once.
4. Limits: five consequential scenes a season, and a cap on paperwork.

| activity | your days | finishes after |
|---|---|---|
| paperwork (capped) | 0 | when it arrives |
| a scene | 1, plus travel | same day |
| ordering a muster | 0 | about a week; free unless you lead it |
| personal training | about 30 | about 30 |
| an event that comes to you | 1 if answered | ignoring it has its own consequence |

The day figures are illustrations taken partly from Jordan's examples; none is ruled.

Draft paperwork list (Claude's; the list is Jordan's, `CL-MGMT`): petition, open_case, issue, warrant,
confer, revoke, establish, dispatch, requisition, create_record, recruit, assign_troops, form_unit.
Calling a sitting is paperwork; the sitting is a scene.

Costs and risks: booking other people's time is the largest new work and moves every seeded hash. Days
alone allow dozens of one-day scenes for each of 100 people, so little is scarce and the run probably
slows (not measured).

## 4. Precedents (search summaries only; the pages were not read)

- [King of Dragon Pass](https://a-sharp.com/kodp/tips.html): two actions of your own a season; events arrive regardless.
- [Blades in the Dark](https://roll20.net/compendium/BITD/Downtime%20activities): two downtime activities, more at a price; ordinary conversation is not limited.
- [Persona 5](https://samurai-gamers.com/persona-5/daily-activities/): a calendar where some activities use a slot and others do not.

A search on Ars Magica and Pendragon did not confirm a usable rule.

## 5. Open questions as of 23 December (1, 2 and 4 are answered: R11; R8 and R23; R1, R2 and R13)

1. When someone else draws you into a scene, does it use one of your five? (Proposed: yes if you are
   a principal, with the right to refuse at a cost; no if you are only present.)
2. Do days replace the five-scene limit or sit alongside it? (Proposed: alongside.)
3. Are attendance and lead time two numbers, or one?
4. Which verbs are paperwork, and what is the cap?
5. Does a fieldwork phase that stores conversations cost anything? [ASSUMPTION so far: no.]
6. Is "doing a thing" satisfied by a solitary act (training, research, building), which the working
   definition excludes and the time budget seems to include?
7. A long work: does it block the person, or only take some of their days while running?
