# Missing content in the season loop

## Status: COMPLETE. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9` (`main`), 2026-12-23. It asks of each verb, character, event and system: is the
content written, does the game load it, does the world bring it into play, does anyone use it, and does
the result change anything afterwards. Verbs are also judged, one at a time, by
`verb_premise_check.md` (branch `claude/verb-premise-check`, PR #770); this report does not repeat that.

Parts: this file (the answer, the tribunal, the causes that recur, the choices that are Jordan's),
`content_gap_check_part2.md` (all 75 verbs, and actions with no verb),
`content_gap_check_part3.md` (characters and events),
`content_gap_check_part4.md` (systems, what held up, what was not checked).

## The answer

Court procedure and verdicts are written and work when a case is set up by hand, but no court sits in
ordinary play. The tribunal itself can never be chosen: nothing the game does on its own names it.
The same pattern holds widely: the machinery is there, and what is missing is the content that tells the
world when to use it and what follows from it.

In a run of the built realm (seed 0, four seasons) the only proceedings held were conversations and
rallies. Three cases were opened; none was heard and none was decided.

## How content has to travel

A piece of content counts only if all five hold:

1. **Written** in a data file the game reads, or in one place in the code.
2. **Loaded.** No failure was found here: what is written for the loop is loaded, with the exception of
   the characters' registry goals (part 3).
3. **Called up** by something happening in the world.
4. **Used** by a person or a world step.
5. **Carried forward:** the result is written down and something later reads it.

## The tribunal, step by step

| step | what exists | what is missing | where it goes |
|---|---|---|---|
| An act counts as an offence | Nothing. A judge may open a case against anyone the judge holds a wrong against, in the judge's own view. | No list of offences, no sentence per offence. All three cases in the run charged the accused with having arrived somewhere (`travel.ended`), because the charge is whatever fact the accuser holds about them. | a new table in `rosters.yaml`, read where cases are opened (`queries/world_q.py::accusables_held`, `loop/effects_information.py::_eff_open_case`) |
| A complaint arrives from the world | Petitions can be put on a judge's list if they accuse a person (`loop/matter.py::dock_petitions`). | Household petitions are about shortages, so none arrive. Being caught in sabotage, spying or destroying a record raises no accusation. | `queries/world_q.py` (what gives someone a reason to act); `rosters.yaml: occasion_answers` |
| The right court is chosen | The tribunal and five other hearings are fully written in `arrangements.yaml`: who sits, what is admitted, what proof is needed, what the court may impose. | A case opened in play names no court, so none of them is ever picked. A design for picking by the judge's authority exists (`proposals/2026-12-07-strife-triggers-and-context-inputs/02_computed_case.md`), is not built, and would pick `legal_trial` or `inquisition_hearing`, never `tribunal`. | the effect that opens a case, plus one table |
| The court sits | A sitting needs a date, and only the `convene` verb makes one. | No calendar and no regular court days. A judge has no standing reason to convene. When a date does arrive, those who would sit do not hear of it (`verb_premise_check.md`). No case in the run got a date. | `loop/calendar.py`, `offices.yaml` (which seats sit and how often), `rosters.yaml: occasion_answers`, `loop/witness.py` |
| The hearing is held | Moves, faults and proof standards are written, and the hearing runs by hand. | The evidence is only what the accuser already says. Nothing summons a witness; the accused is told only if someone hands them the summons. | `loop/effects_information.py`, `seam/wrappers/sigma.py` |
| A verdict is given | By hand it works: of 40 trial runs, 16 dismissed, 5 partial, 12 successful, 7 overwhelming. | Nothing, once a sitting exists. | (none) |
| The world changes | A verdict bars the party from new posts and oaths within the reach of the court's seat. | The court's table also promises surety, adjournment, precedent, a contested office, gains and losses of standing, and a recorded acquittal. Only the ban, the court's record, one witness claim and adjournment on a deadlock are carried out. At a partial result the code imposes the full ban where the table says surety and adjournment. The ban does not remove a post already held, has no end date, and means little for a commoner. | `loop/effects_information.py::_eff_determine` |

The plan's own records already note that the court chain has nothing feeding it
(`hole_register.yaml` H-1601, H-1249 and H-951); the workplan is spent and these rows are unbuilt.

## What the design documents already say about a tribunal

Reference only: none of this is in the code. It is in `social_contest_v30.md` (quarantined) §7.

- **Excommunication Tribunal** (§7.1). The Church files it, and only with enough Church influence and
  standing, plus one of: evidence from an earlier heresy investigation, a broken obligation, or two
  earlier convictions. The accused gets no supporting witness. Success costs the target's faction
  standing and can be lifted by an act of contrition. Parliament can halt it for a season (§10.1).
- **Heresy investigation** (§7.3) comes first: filing, two to four seasons of questioning, a verdict,
  with rules for what ends it early.
- The two sections differ on how long the hearing runs (1 to 3 exchanges in §7.1, 1 to 5 in the general
  Church Tribunal table).

In the game's file the row named `tribunal` is a secular court. The Church hearing described above is
closest to `excommunication_deliberation`, which has no prerequisites and no preceding investigation.
Heresy is the one offence found designed in any detail.

## Causes that recur across the game, worst first

1. **Orders do not say what to do.** After four seasons there were 36 written orders: the "terms" of 19
   were a faction's creed, of 14 a person, of 3 a document. Obeying one amounts to swearing to the seat
   that issued it. Because a warrant and an errand are the same paper, sending a man on an errand hands
   the sender a valid warrant for that man's arrest.
2. **Nothing happens on a date.** There is no calendar. Courts, parliament, councils and elections are
   written, but the world never schedules any of them.
3. **Results are written down and not carried out.** Sentences (above), a construed reading, an argued
   proposition, made goods and a declined petition have nothing that reads them.
4. **The people have no motives of their own.** The personal "ought" each of the 46 named people holds is
   a sentence from the test suite describing what the engine must do (part 3).
5. **The world cannot grow.** No births, marriages or arrivals; only 5 people have kin; no new works or
   armies; no mint or smithy.
6. **Written and not in play.** Church influence and turmoil are read only by test tools; famine and
   schism never change the era; road danger and distance cost are switched off; crafting and reading the
   threads are withheld. CLAUDE.md §0.2 (nothing ships switched off without a justification) bears on
   each switch.
7. **Whole areas have no content:** religion, ending a war, treaty terms, moving goods (part 4).

## Choices that are Jordan's

These change what game this is, and no ruling found settles them. Nothing has been built on any of them.

1. **What is against the law, and what does it cost?** (Only heresy has a design to start from.) And is the court chosen by the offence, or by who
   is judging (the design above takes the second)?
2. **Do courts and councils sit on fixed days,** or only when someone calls them?
3. **What can an order require a person to do?** (Already open in `hole_register.yaml` H-951.)
4. **Are people born, married and newly arrived during a game,** or is the cast fixed and shrinking?
5. **Are religion and diplomacy part of the season game?** Neither has content today.

[ASSUMPTION: "missing content" means anything a feature needs in order to happen and matter in ordinary
play, including a rule or a data row, not only story text — Jordan's tribunal example]
[CONFIDENCE: medium — most play figures are one seed of four seasons; they show what did not happen in
that run, not what never can]
