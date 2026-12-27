# What is missing, why it keeps coming back, and what mends most of it

## Status: PROPOSED, HEAD ONLY (27 December 2026). The one page for Jordan is written last. Section 2 is run and checked.

## 2. The worked example: one heresy, end to end

Run on world 0 at `babcddcd`, by hand where the game cannot do a step itself; scripts in `runs/` (`heresy.py`,
`heresy2.py`, `judge.py`, `argue.py`). Yrsa Vossen, who leads the Restoration, stands in Himmelenger before the
Confessor, Cardinal Klapp, Maret Uln and the King, and says one of two things. In one world it is "teach the forbidden
Einhir schooling". In its control it is "obey the See in all teaching". Same speaker, room and dice.

| step | what the game does | holds? |
|---|---|---|
| it exists | 73 propositions stand when the world opens: aims, and each house's creed. None is a teaching. Four are aims to hunt heresy, and nothing says what heresy is. The Church's goal reads it as anyone who has done a deed that touches a vow, keeping one included | no |
| somebody knows it | everyone present remembers *that* she spoke. No memory holds what she said, whether the room believed her or not | no |
| it is told | what can be passed on is "she spoke" | no |
| it is judged | the four think exactly the same of her after the heresy as after the sermon on obedience. The Confessor thinks *better* of her after either (-4.00 to -3.74) | no |
| it is used | a case resting on her words is refused: speech is no offence. A case with no charge at all is accepted, once a court is named by hand | no |
| it changes something | in the room, creed and interest count for exactly nothing in all seven people; only who likes whom counts. A judge given the opposite creed decides the same (19 of 24 against, either way) | no |
| it comes back | those told learn that she was judged. The case file has no charge and no offence, so nothing says what may not be taught | no |

**What was then tried, and what it showed.** The court already has a place for "what this matter bears on". It is empty
in every sitting. Filled by hand, creed and interest appear in the judges' minds at once (from 0 to between 0.4 and 1.0).
**That alone does not change who wins**: 40 arguments each to a Church cardinal and to a Restoration sympathiser moved by
three at most. Two reasons were found by running: a listener is treated as an opponent whose hostility has a floor, which
cancels whatever they believe; and with that floor lifted the difference was still within chance at 40. So the missing
subject is necessary and is not enough, and any card for it has to be tested on what people *think and do next*, not only
on who wins the argument.


## 3. The same hole, found six times, and why it was dropped each time

The place is one line: `engine/season/seam/wrappers/sigma.py`, `proceeding_input`, `bears: dict = {}`. Two more places want the same
thing: how a person judges a deed (`queries/person_q.py::deed_valence`, by the kind of deed alone) and what a charge is about
(`offences.yaml: tag`, which nothing reads).

| when | who found it | what became of it |
|---|---|---|
| 6 October | the draft on creeds, kept as a note in `rosters.yaml` (`affiliation_engagement`): what is *said* offends a creed by its content, "which needs a tag on the Proposition or Record ... No such tag exists" | written down beside the table it limits. No plan item. |
| 7 November | the premise-check of persuasion (pull request 578), hole H-268: a believer resists an argument no more than anyone | handed to the hearing redesign of mid-November, which built the empty place and left "what tags a matter bears on" undecided for a later item, B27.05. That item built the argument's direction and passed the subject along "read by nobody" |
| 6 December | the v13 review, row SC-08, which also measured it: with random subjects **no verdict of 41 moved**; at the most extreme, 6 did | marked "after longer hearings", as low yield. Never scheduled |
| 17 December | `ED-SC-0067`: "decided, still open", waiting on the missing piece, "nothing ships inert for it" | waited |
| 24 December | the content session, first in its order of work ("the channel is shown to work; nothing feeds it"). Became K06 | split in two for v17. The tags on offences were written (LAW-1). The one line that reads them (SIG-1, size S) was never built |
| 27 December | v19 | SIG-1 is named as "carried" by SENTENCE, whose work, files and test never mention it. Part 7 sends it to COURT, noting that a later source "describes it as signature places": two things had the same name. The 7 November row sits on ARGUMENT, which does not own the place |

**Three reasons, in order of weight.**
1. **It was always tested by who wins the argument, and by that test it looks worthless.** December read 0 of 41. This session read 3 of
   40 at most. Both are right. What it changes is what the listeners *do next*, and nobody had asked.
2. **It belongs to no part of the game.** Courts, talk, faith, war and the deck each met it, wrote it on their own list, and waited for
   another part to supply it.
3. **It was split into data and the line that reads the data**, and the halves went to different sessions.
