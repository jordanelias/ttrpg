# What is missing, why it keeps coming back, and what mends most of it

## Status: PROPOSED (27 December 2026). Reference; resolves nothing at runtime. Nothing here is ruled.

## 1. The one page

**Put a woman who leads a banned movement in a room with the head of the Church, a cardinal, a quiet sympathiser and the King. Have her say that the children should be taught the old, forbidden ways. In the
game today, nobody minds.** The head of the Church thinks exactly what he would have thought had she preached obedience to the Church. The sympathiser is no warmer. Those present may remember her words, if they believed her, but nobody
weighs them, and by the end of the season at most two more people have heard them.

That is the pattern wherever we looked. The game has people, feelings, memories, courts, feuds and wars, and most of them work. What is missing is what any of it is *about*.

**Two things are missing. Between them they explain a fifth of the 97 gaps outright and play a part in nearly half.**

1. **Nothing says what a matter touches.** A speech, a law, a charge or an old story carries no mark of which beliefs it offends or serves, so nobody can be offended or served by it.
2. **For most deeds, nobody weighs whom it was done to.** A killing or an arrest is felt by the victim's friends. A post given to your worst enemy is not: you remember it, and think no differently of the King than if it had gone to your
   brother. A marshal thrown out of his post bears no grudge.

**Three smaller causes explain most of the rest.** Little lasts: an heir inherits land and no quarrel, and a pardon does not clear a name. Much is already written and never reaches the game: what each person believes,
their secrets, and aims attached to the wrong person. And for several kinds of conflict nobody has a reason to want one.

**Why the same gaps keep returning.** The first has been found six times since October and dropped each time. It was always tested by asking who wins the argument, and by that test it hardly matters. It belonged
to no part of the game, so each part waited for another. What it changes is what people do *afterwards*, and nobody had asked.

**We tried it, sixty seasons in all.** We gave her words the weight of any ordinary deed and let the listeners judge them by what they believe. The churchmen think worse of her, and the sympathiser, who otherwise often calls her out, never does.
But that alone brings no blow and no trial. When the Church may also bring a charge for such words, she is brought to court for heresy in every season. When she preaches obedience instead, that never happens, and the sympathiser
calls her out every time. If words are made to weigh as much as a killing, the cardinal attacks her every time; with no law against her words, *she* is still the one taken to court, for the fight.

**What fixes most, in order.**
1. One short list of the questions this world argues about, eight to begin with, and which beliefs each one touches; and a charge of heresy that names one of them.
2. People weigh whom a thing was done to, beginning with posts given and taken away.
3. Connect what is already written about people: their beliefs, their secrets, the right aims.
4. Rewrite the old histories so that somebody did them to somebody.
5. A pardon clears a name, and an heir takes up one quarrel.
6. A challenge needs a wrong done to you or yours.

No new session is needed; these change work already planned. Nearly half of all the gaps are already in that plan, and most of the rest is writing, not building. We propose no new cards for the strife deck: once people mind what is said and done, they
should make those scenes themselves. That last is a judgment, not something we have run.

**Four things are yours to decide.** They are on their own page: whether people learn *which* house a turncoat left; whether a forbidden rite can be held and broken up; whether a court can exile or kill; and whether there is love.

---

## 2. The worked example: one heresy, end to end

Run on world 0 at `babcddcd`, by hand where the game cannot do a step itself; scripts in `runs/` (`heresy.py`,
`heresy2.py`, `judge.py`, `argue.py`). Yrsa Vossen, who leads the Restoration, stands in Himmelenger before the
Confessor, Cardinal Klapp, Maret Uln and the King, and says one of two things. In one world it is "teach the forbidden
Einhir schooling". In its control it is "obey the See in all teaching". Same speaker, room and dice.

| step | what the game does | holds? |
|---|---|---|
| it exists | 73 propositions stand when the world opens: aims, and each house's creed. None is a teaching. Four are aims to hunt heresy, and nothing says what heresy is. The Church's goal reads it as anyone who has done a deed that touches a vow, keeping one included | no |
| somebody knows it | everyone present remembers *that* she spoke. What she *said* they keep only if the room believed her (it did in two of the three worlds) | in part |
| it is told | hardly. At the end of the season at most two people who were not there hold her words | no |
| it is judged | the four think exactly the same of her after the heresy as after the sermon on obedience. The Confessor thinks *better* of her after either (-4.00 to -3.74) | no |
| it is used | a case resting on her words is refused: speech is no offence. A case with no charge at all is accepted, once a court is named by hand | no |
| it changes something | in the room, creed and interest count for exactly nothing in all seven people; only who likes whom counts. A judge given the opposite creed decides the same (19 of 24 against, either way) | no |
| it comes back | those told learn that she was judged. The case file has no charge and no offence, so nothing says what may not be taught | no |

**What was then tried, and what it showed.** The court already has a place for "what this matter bears on". It is empty
in every sitting. Filled by hand, creed and interest appear in the judges' minds at once (from 0 to between 0.4 and 1.0).
**That alone does not change who wins**: 40 arguments each to a Church cardinal and to a Restoration sympathiser moved by
three at most. Two reasons were found by running: a listener is treated as an opponent whose hostility has a floor, which
cancels whatever they believe; and with that floor lifted the difference was still within chance at 40.

**So it was tested on what people do next.** For one season after the speech, on the branch where people do what they lean to: three worlds, two draws each, six seasons a row
(`runs/judged.py`, `runs/judged_table.py`). *Weight* is what one speech counts for: a witnessed deed counts for at most 0.5, a killing 1.0.

| what the game is given | opinion of her: Church's head, cardinal | sympathiser | heresy case | any case against her | cardinal fights her | sympathiser calls her out | offers her a tie |
|---|---|---|---|---|---|---|---|
| nothing (as shipped) | -3.6, -5.1 | 0.1 | 0 of 6 | 0 | 0 | 3 | 0 |
| judged by creed, weight 0.5 | -4.6, -5.7 | 0.7 | 0 | 0 | 0 | **0** | 1 |
| judged by creed, weight 1.0 | -5.6, -6.3 | 1.3 | 0 | 6, for wounding | 6 | 0 | 1 |
| can be charged, not judged by creed | -3.6, -5.1 | 0.1 | **6** | 6 | 0 | 3 | 0 |
| both, weight 0.5 | -4.6, -5.7 | 0.7 | **6** | 6 | 0 | 0 | 2 |
| both, weight 1.0 | -5.6, -6.3 | 1.3 | 6 | 6 | 6 | 0 | 2 |
| control: both, and she preaches obedience, 0.5 | -2.6, -4.5 | -0.5 | 0 | 0 | 0 | **6** | 0 |
| control: her speech, marked with another question's beliefs, 1.0 | -3.0, -4.5 | 0.7 | 0 | 0 | 0 | 0 | 1 |

What this shows, and does not. The opinion columns are arithmetic on the chosen weight and prove nothing; the acts are the result. The trial comes from the charge, not from creed. At an ordinary weight creed changes the
sympathiser's conduct and not the churchmen's. The blow depends on giving words the weight of a killing. The last control moves the sympathiser too, because she holds one of the beliefs it was marked with; it does not move the churchmen to act.
[CORRECTION: this session first told the coordinator that judging by creed produced the heresy case, and then that "belief brings the blow". The first is false. The second came from a weight of 2.0, four times a deed, and from a table that hid the cases for wounding
and left out the sympathiser. Both were the critic's finding and have been re-run.]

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

## 4. The other missing half: "to whom"

Killings, wounds, arrests and sentences are already weighed by what the onlooker feels for the victim (`queries/person_q.py`, the paired kinds). Most other deeds are not. It looked as if a switch for those were built and only turned off.

- A witness to an appointment remembers the post and who got it, and in about half the sightings who gave it. Their opinion of the giver moves the same for friend, foe or stranger (`runs/towhom.py`, `slice_offices_p1.py`).
- The switch (`deed_counterparty`) covers twelve minor kinds of deed and leaves appointments out.
- Its rule was then stretched to cover them (`runs/towhom3.py`). It runs backwards: it was written for injuries, so a post given to your enemy *raises* your opinion of the giver. With the sign put right, an ordinary strong dislike shifts the result by 0.04 on a scale of 25.

So injuries can use the rule that exists, and kindnesses need a term of their own. That is step 2 of `05_proposal.md`; neither has been built or tried.

## 5. How the 97 divide

| cause | entries |
|---|---|
| nothing says what a matter bears on, or a deed is not weighed whole, or both | 46 (19 wholly, 27 in part) |
| little lasts or comes back | 12 |
| neither: a missing act or thing, a person not loaded, a chain v19 already repairs | 39 |

"Nobody wants the conflict" cuts across all three; the table is in section 6 of `05_proposal.md`. The division by cause is one reader's judgment, entry by entry.

[GAP: the subject of this account is content, so how scenes are staged and when they are triggered was left to the session testing that.]
