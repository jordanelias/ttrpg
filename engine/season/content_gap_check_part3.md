# Missing content in the season loop, part 3: characters and events

## Status: COMPLETE. Reference only. Head: `content_gap_check.md`.

The built realm at seed 0 has 100 people: 46 named, 51 settlement groups ("the people of X") and 3 guard
groups, with 34 posts, all filled at the start.

## Characters, worst first

| what is missing | consequence | where it goes |
|---|---|---|
| **Motives.** Each named person's "want" is a line from the test corpus ("a single leader must be able to face several independent ... pressure sources"). All 46 contain "must" or "engine". For 34, the person it concerns was picked by a filler rule. | The King's want is about a neighbour's legal adviser. The text itself is read by nothing (H-185); only the person it names moves behaviour. | `npcs.yaml` `want:` and `concerns:`; a reader for what is wanted in `queries/world_q.py` |
| **19 written personal goals** in the character registry (for example "protect Southernmost practitioners") | written and never loaded | `data/cast.py`, `boot/realm.py` |
| **New people.** No birth, coming of age, marriage or arrival. A newcomer is created only if someone sends for a person who does not yet exist, which did not happen. | Named people can only become fewer. | `loop/matter.py` or `loop/census.py`; who they are, in `cohorts.yaml` |
| **Family.** Only 5 people, all royal, have kin. | For 41 named people no heir exists for lands or papers. | `references/npc_registry.yaml` `kin:` |
| **Local officials.** No mayor, magistrate, community leader or family head for any of 38 settlements. The 9 posts that may judge are all realm, duchy or territory. | There is nobody to hold a local court. | `offices.yaml` |
| **Command and healing.** Nobody holds either. | The marshal, commanders and jarls all act untrained; no one can tend well. | registry `capabilities:`, `rosters.yaml: lifepath_templates` |
| **The 54 groups have no allegiance,** skill or goal, and are all aged 35. | Most of the population belongs to no side. | `cohorts.yaml` (the loader has no faction field) |
| **Attributes.** 81 of 460 named people's attribute values are written. | The rest are redrawn for each world: the King's Reason differs by seed. | registry `stats:` |
| **Past history.** Nobody starts with knowledge of any past deed. | No old wrong, secret or rumour to bring to court at the start. (Judgment.) | a new row type in the registry, seeded in `boot/realm.py` |
| **Refilling posts.** Several posts (the Confessor and the Duke of Varfell among them) can be filled by appointment only from the King's seat; elected posts have no election; posts founded in play stayed empty; Altonia's two can never be refilled. | Vacancies accumulate. | `offices.yaml`, `decision/options.py` |
| **The Southernmost Wardens** have no faction, post or shared goal. (Partly ruled: not everyone must belong to a faction.) | (Judgment.) | `rosters.yaml`, `offices.yaml`, `goals.yaml` |
| **Age** is read only by illness. | A 13-year-old holds a post and acts as an adult. (Judgment.) | `loop/predicates.py` |
| Speech style and manner | written for 18 and 10 of 46 | registry |

## Events

**Events caused by people** are broadly in order: whatever is witnessed becomes something a person knows
and may respond to. **Events the world raises by itself** are thin.

| what is missing | state | where it goes |
|---|---|---|
| Fixed occasions: court days, parliament, councils, elections | none; a date exists only if someone convenes, and a date that has passed never recurs | `offices.yaml` or `arrangements.yaml`, `loop/calendar.py` |
| "Convene when X happens" | the architecture names it; the game stores a yes/no flag and never checks a condition | `loop/calendar.py` |
| Church influence and turmoil | tracked and fed by 28 rules, read only by test tools | a reader in `queries/world_q.py` |
| Famine and schism as eras | listed, but no code recognizes either (H-1149) | `queries/world_q.py` |
| Invasion or outside pressure from Altonia or Schoenland | foreign people act only on their own goals (H-233) | `goals.yaml`; the clocks table |
| Revolt growing into a new faction (a canon constraint) | not built (H-186) | a reader on uncontrolled territory |
| Births and marriages | none | `loop/matter.py` |
| Fire, flood, drought, epidemic | none; illness strikes people one at a time (judgment) | `loop/matter.py` |
| Festivals, rites, coronations | none (judgment) | the calendar |
| Road danger, random wear | written and switched off | `data/fixtures.py` |
| Caught spying, sabotaging or destroying a record; soldiers or subjects refusing an order | the event happens and gives nobody a reason to accuse or discipline | `queries/world_q.py`, `rosters.yaml: occasion_answers`, `strife_kinds` |
| Confessions | recorded, not read as evidence | `rosters.yaml` |

Of 300 kinds of event the game knows, 155 did not occur in two short runs (87 of them not refusals).
Short runs cannot show that they never will. Two cannot occur at all: `coherence.changed` and
`condition.attached`.

## Ruled this way, so not counted as gaps

- A death is known only to those who saw it (A-33). The consequence: an heir who was elsewhere does not
  claim the estate. In a forced test the widow took the crown and the dead King's lands did not follow.
- Endings are reported and nothing in the world reacts to them (#457 D6).
- Individuals keep no food store (`ED-IN-0255`).

[CONFIDENCE: medium — runs longer than about seven seasons were not completed, so slow effects of deaths
and vacancies are unmeasured]
