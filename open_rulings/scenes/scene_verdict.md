# Verdict on "Carrying is free; a scene is an episode" (one critic, 27 December, main babcddcdf)

**Verdict.** The first half (letters, asking and telling spend no scene) is right and can be built now, but as the
test built it and not as the design words it. The second half should be rebuilt on what the game already has: a scene
is a refused or unanswered matter that somebody chooses to have out, not a pile of words that crosses a sum. Scenes
and strife cards share a shape and nothing else; section 8 is dropped.

How to read this: "run" is something I executed on this tree or on the test's own records; "read" is a line I opened.
My runs are small (one or two seasons, two or three worlds) and nothing of the corrected design has been played.

---

## 1. The trigger: what the test shows about weights

**The strongest case for weights.** A player can guess them. One column says what kind of act this is. They put a
number on Jordan's own distinction, "notable for itself versus what is simply in service to carrying plot".
**The strongest case for what the design rejects** (no sum at all: a person decides to have it out). Nobody has to
learn a number, a scene always has somebody who wanted it, and the game already asks the other for the day.

**Was his idea fairly tested? In part.**

- *The tested rule was not a graded weight.* It had two levels, 5 and 1, and only about 34 acts of 1,100 a season in
  a world were at 5. With 97 acts in 100 at the same weight, the sum is a count by arithmetic. Identical seasons in
  two worlds of three is what that must give; it is not a finding about weights in general.
- *The design's own table (0 to 3, line 3) was never tested.* Run on the same record: it calls about 117 times a
  season in a world, 74 in 100 of them on a single act, and what follows is what follows at random (1.16 against
  1.14). With forging at 3, as section 2.2 has it, about 329 calls, 90 in 100 on a single act. (My run
  adds up over the season on what was done; the design adds up over a stretch and counts silences. Near, not the same.)
- *Weights by "does this ask for an answer" were not tested either.* Run on the same record, one point each, line 4
  and 5: +2.4 and +4.0 over random acts, but only +0.5 [-1.3, 2.4] and +0.8 [-2.7, 4.7] over **the same kinds of act
  done elsewhere**. The kind of act carries it. The pile adds nothing I can see.
- *The test's own advice, "count, line 8", falls the same way.* Its random acts include lone ones (forging,
  research, copying) that lead to nothing. Against the same kinds of act done elsewhere, its excess drops from +4.4
  to +2.4 [-0.3, 4.9], and 30 groups of 80 beat their control. At line 5 there is nothing.
- *The yardstick cannot judge the idea fully.* "What follows" reads recorded causes, and an act records a cause
  mostly where the game has a rule saying what answers it. So the verbs that score are the ones with such a rule: a
  challenge 7.3, its acceptance 10.3, an order and a petition 2.3. Offers 0.3, oaths 0.1, plots 0.0 have none. This
  also means the test cannot prove that small things do not matter to a player.
- *Its scenes were a selected few, and forced.* 34 were held; 123 matters were blocked at the first try. Nobody was
  asked for the day and nobody could leave. "Scenes wander" is true of that shape, not of scenes.

**What survives of his weights:** the sort into notable and in service. That is what freed the budget. **What
survives of his threshold:** a line, crossed by something *standing* between two people (a no, or a silence), never by
how many things were said. That is his own phrase for cards, "summed game states", and a word is not a state.

**A defect in the design's own trigger.** It adds up what one person is about to do ("what A would do with B in this
stretch"). An offer and an argument by the same person cross the line at once. That is one person's list, and his
ruling asks how the *other* reacts.

## 2. A scene with one question and an end

**It exists already, and the design says it does not.** Section 1 says "no meeting today holds an answer: the share
of scenes where two people act is 0 by construction". Run, two worlds, one season: every argument and every drafted
agreement opens a two-sided sitting on one matter, each side choosing its own moves. In 68 of 68 both sides moved. It
ends when someone gives way, when neither has more to say, or when time is up (`proceeding.py::proceed`; the rows in
`verb_table.yaml` say `form: full`). What is wrong with it is length: at no extra effort each side gets **one** word.
Run, same two worlds, only the number of turns changed:

| turns a side | cut off by time | someone gives way | nothing left to say | agreements reached, of 28 |
|---|---|---|---|---|
| 1 (today) | 56 of 68 | 7 | 5 | 5 |
| 3 (the most the row allows) | 30 of 67 | 26 | 11 | 13 |
| 6 | 9 of 68 | 45 | 14 | 23 |

So a scene that stays on one matter and closes by itself needs one number moved, not a new kind of scene. The free-form
scenes of the test were cut off 29 times in 34. (Two worlds, one season; whether six makes agreement too easy is not
known. In the three I read in full, it was the one who came that gave way.)

The design's "switch" (short form if nobody watches) is used by no row in the game, so its first part would do
nothing for an argument.

**Why nobody reacts today.** Two different things happen when you put something to a person:

| the answer is | acts | what follows one of them |
|---|---|---|
| the other person's own act, because a rule says what answers it (`occasion_answers`) | challenge, petition, order | 7.3, 2.3, 2.3 |
| a roll inside your act | oath, plot, offer, bond | 0.1, 0.0, 0.3, 1.2 |

So what makes people react is a rule saying what answers what, and a moment to use it. v19 already builds the rules
(AGREEMENTS: a paper in your hands; STRAWS: spoken of, a broken grant; RISING: a refused plea; ANSWERS: a wrong done
to me). A scene needs only to let the other person use one there and then. That also keeps it on the matter, since
only an act that answers what was just done is allowed. The pointer from speech to a question and a side, if it comes,
adds a rule; nothing here waits for it.

**What this cuts from the design:** the change to `04` §B.9 (each answer is the answerer's own Scene and costs him
nothing, as R11 has it), the event `scene.closed` (causes already link the acts), the weights, the line of 3, the sum.

## 3. Scenes and cards: two mechanisms

**The strongest case for one:** zooming in and out would be one rule, and Jordan's words for cards ("summed game
states", "overall intensities") sound like one. **It fails on part 8's own numbers:**

- *It saves no number.* Every kind still needs its own line, written upside down: hunger's two seasons becomes a
  weight of 1.5, soldiers' five becomes 0.6, "standing at all" becomes 3. The Church's bands (40 to 80) and torn
  ground's second place are not lengths of time and do not fit.
- *Three kinds at once is not reproduced.* Hunger and unanswered pleas are both two-season kinds. At 1.5 each, two
  fresh troubles reach 3 in their first season. Part 8 says three.
- *The province is not reproduced, both ways.* Three towns, two of them hungry for two seasons: 3, 3 and 0, mean 2,
  no card; DENSITY calls one. One town hungry for six seasons: 9, 0 and 0, mean 3, a card for the province. That is
  DENSITY's own "wrong if: a single town's trouble calls a territory's card".
- *It grows with time without end,* so a trouble left alone climbs to the province and the duchy by itself. Part 8,
  rule 1.4 point 7: "There is no automatic graver card."
- *It counts one plea twice* (between the two people, and in the place), and it counts an intention ("about to do")
  as a state of the world.

The firing test has it right: count the **kinds** of trouble standing past their **own** line, once each, never
words. It is a list with one mark per kind, which is the vector he asked about, and how many are marked is the
intensity. It is one reader's logic, not played. The one thing it changes in part 8 is DENSITY's "three kinds
standing", which becomes "three kinds past their own line", so three fresh small troubles do not call the superior.
That belongs on DENSITY, not here.

What scenes and cards do share is already built: a line crossed gives somebody an occasion and chooses for nobody.

## 4. The first step

**Buildable now, alone, in the test's form: change what is charged, not how the act reaches.** The design's form
breaks something. It makes these acts "small" and deletes the rule for office holders. But the game asks the other
person for the day only when an act counts as a meeting (`world_q.py::approached`, `_settle_approaches`). As worded,
nobody would be asked any more: the duke could not say "another day", his number of callers would not count, and a
person's own no, the one reaction that exists (34, 32 and 48 a season in three worlds), would mostly vanish.

**Is it safe?** Nothing broke in one season in three worlds: no deaths, wars as before. Four things the report does
not say, all from its own records:
- Courts called doubled, up in every world (15 to 30 in total), and none had ruled on anything by the season's end.
  Calling one costs a scene, and scenes became plentiful. So it lands after COURT, which calls a court only where something waits, or
  courts keep their price in another way.
- Fewer decrees were issued in every world (`issue`, 71 to 44 in total) and fewer orders obeyed (`comply`, 73 to 51).
  Nobody has looked into why.
- The share of acts that answer another person's act fell a little in every world (23 to 20 in 100).
- 17 or 18 of 46 people now run out of small meetings, where 19 to 22 ran out of meetings. Most of the limit moved.

**What do the five mean then?** After this step alone, nothing: about 31 of 230 are used and nobody comes near five.
Days and the two small caps do the limiting. It should be said plainly and not hidden by lowering the number, since
R11 fixed five and the scenes that should fill it are not built yet. Once a matter can be had out: about 30 to 40
meetings a season in a world hold a plot, about 25 a fight, and each person is told a first no on 1.6 to 2.1 matters a
season (besides oaths of service, which are nearly all in the first season). That could fill two or three of the five for
most people and all five for a few. It is an estimate of what is on offer, not of what people will choose. **If, with
both cards in, nobody reaches five in three worlds over eight seasons, delete the count and let days do it.**

## 5. False or unsupported statements in the design

| it says | what is there |
|---|---|
| `oblige` is "a demand"; "three petitions unanswered, then a demand" | `oblige` is the actor swearing **his own** service to an office (`_eff_oblige`; the row's `beneficiary: actor`). The scene test in the SCENES card names an act that does not exist. No act makes a demand of a person; the nearest are `petition` and `dispatch` |
| `release` "hands something over" | it ends the actor's own pledge (part 8, CLOSINGS) |
| `tie` is "the largest single use of the five", "every friendship made costs a fifth of the season" (choice 1) | of 361 tries in three worlds 308 were turned away by a rule, most because the other was not there (OFFERS, part 3: "94 of 128"), and such a try gives its count back. **Four** bonds were made. OFFERS already removes such tries. The choice should not go to Jordan |
| "351 to 409 meetings, about 80% hold one act" | tries, not meetings: 113 to 150 were turned away by a rule and about 60 put off. Of 182 to 198 that were held, 65% hold one act, and agreements lead the list, not bonds |
| one line of 3 "reproduces part 8's three numbers" | it does not (section 3) |
| the first step "alone answers" his ruling | it removes the asking of the other person (section 4) |

Rulings: the retained cap, R2, R3, R11 and ED-IN-0517 are read correctly. ED-IN-0516 is quoted without its part (3),
"typically means that a subsystem has been called upon by a verb", which is nearer to what should cost a scene.

**One rule the corrected design bends.** Today a person's no closes the matter until there is news of it
(`deliberate.py::_closed_by_refusal`). Having it out is a second way to reopen it, once, at the price of a scene. I
found no ruling by Jordan on that rule, only assumption rows; the coordinator should confirm before the card goes in.

## 6. What stands, what falls

**Stands.** Carrying is free of the five. The cap on what is submitted stays. An answer to a no is the occasion for a
scene. The called person pays days and no scene. No meeting is ever forced. A scene ends by giving way, by nothing left
to say, or by time. A scene is told as one episode with what led to it. Defying an order and forging get their own line
in the telling and cost no scene.

**Falls.** The weight column, the line of 3 and the sum: they add nothing in his test or in mine, and the design's own
table calls a scene for single acts. "Count to 8": no better than chance against a fair comparison. Deleting `small`
and the office-holder rule: it silences the other person. Section 8 whole: it breaks part 8's numbers. The new scene
player, the event `scene.closed` and the change to `04` §B.9: the sitting that exists does the work. The question to
Jordan about friendships: it rests on tries that failed.

---

## THE CORRECTED DESIGN

**In one line.** Letters, asking, telling, offering and making friends are how things travel and cost no scene; when
someone tells you no, or never answers, you may go and have it out, and that is a scene.

**What you would see.** You offer Hedda terms. She says no. That cost you a day, not a scene. A week later you ride over
to have it out. You press; she answers for herself; it goes back and forth until one of you gives way, neither has more
to say, or the day is gone. Then she does something about it: signs, refuses to your face, challenges you, leaves. You
may do one thing in return. It is over, and the chronicle tells it as one story: what you asked, her no, what was said,
what each of you did. It cost you one of your five and her the day.

**What costs one of the five.** A fight or anything done by force; calling a court; laying a plot; pressing someone for
a confession; having a matter out. Nothing else.

**What stays limited.** Five letters a season, as now. Five small meetings a season, counted apart.

**When you may have it out.** Somebody told you no, or left you unanswered past the time the game already allows, and
you still want it. One no is enough. How many letters were sent or words said never matters. If they will not see you,
you lose the day and no scene. Once on the same matter in a season.

**Strife cards stay their own thing.** They read what stands in a place (hunger, an empty seat, a refused order), each
kind once when it has stood too long, never words. How many kinds stand past their line is how bad things are there.
Both only give someone a reason to act; neither acts for anyone.

**What the five mean meanwhile.** Until having it out is built, almost nothing uses the five: about 31 of 230 in a
season, nobody near the limit. Days and the two small limits do the work. The five stay five. If nobody ever reaches
them once both cards are in, the number goes and days alone decide.

### FREE WORDS · track: choosing · S
- **Notice.** Writing, asking, telling, offering, swearing service and making friends no longer use up a scene. The
  person you go to may still say no or another day.
- **Run.** Three worlds, one season, then eight. First reading: 19 to 22 of 46 people out of meetings, 148 to 150
  spent. In the test: nobody out of scenes, 29 to 34 spent. Control: every meeting marked as a scene, which is today.
- **Owns.** `verb_table.yaml`, the `reach:` block: one new mark on the rows that cost a scene (the nine done by force,
  `convene`, `conspire`, `interrogate`); `data/verbs.py::_apply_reach`; `state/carriers.py::Scene` (what it spends);
  `decision/budget.py::Allowance`; the count in `decision/choose.py::pack_scenes` and `loop/deliberate.py`; one setting
  (small meetings, five). **Not** `small`, `reach_query` or how a person is asked for the day.
- **Waits for.** Nothing to build. Lands after COURT; before it, about twice as many courts are called and rule on nothing.
- **Wrong if.** A person's own no (34, 32, 48 a season) drops by a third; courts that rule on nothing rise; decrees
  issued and orders obeyed stay a third lower over eight seasons (they fell in the test, unexplained: read this
  first); or acts that answer another person's keep falling (23 to 20 in 100).
- **Not tested.** Plots at the price of a scene: the test had them free.

### HAVE IT OUT · track: choosing, after FREE WORDS, AGREEMENTS, STRAWS and WAITING · M
- **Notice.** The example above.
- **Its parts, in order.** (1) *The reason to go:* a no from a person, or a silence on WAITING's list, reopens that
  matter once, at the price of a scene, asked for as any meeting is. (2) *The talk:* the sitting every argument and
  agreement already opens, at six turns a side where today it is one; a pressed plot, plea or oath would open the same one
  (untried).
  (3) *What each does about it:* the other first, then the caller, one act each, only from the acts already listed as
  answers to what just happened. Read play after (2) before building (3).
- **Run.** By hand, world 0: an offer refused, then had out; the same with nobody refused (no scene on offer); the same
  with the other unwilling to meet (a day lost, no scene). Then three worlds, eight seasons, against the same worlds
  with one turn a side and no reopening.
- **Owns.** `arrangements.yaml` (`turns` of `conversation` and `negotiation`); `sigma.py::_rite_of` (full length for a
  matter had out); `loop/deliberate.py::_closed_by_refusal`; WAITING's list, moved under
  `queries/` so that play and page read one owner; the `proceeds:` cells of the pressed acts; for part 3 one
  row of `rosters.yaml: occasion_answers`, its stamp in `queries/world_q.py::questions_for`, and the second asking on
  the same day. Whether that second asking needs a line in `04` §A.2 is for the builder to check first.
- **Wrong if.** More than a third are cut off by time; the same side gives way four times in five; nine in ten end in
  agreement; the other's act comes from a roll and not a choice; fewer than one named person in five has a matter out in
  an ordinary season; or a stranger given the record cannot say what the matter was and how it ended.
- **Guesses to correct.** Six turns; one no; five small meetings.

---

## Choices that are Jordan's

1. **One no, or two?** *One:* a quarrel can be had out the first time someone refuses you; each person has about two
   such chances a season, so most seasons hold a few and a busy person must choose between them. *Two:* confrontations
   are rare, about one for every five people in the first season, and feel saved up. Recommended: one.
2. **Is laying a plot one of your five?** *Yes:* plotting with someone is a thing you give up a fight or a confrontation
   for, and the game holds 30 to 40 such scenes a season. *No:* you may sound out several people a season and lose
   nothing but days. Recommended: yes.
3. **Is there a limit on small face-to-face meetings, or only days?** *A limit of five:* a person who has made five calls
   can still fight, plot, write and have a matter out, but pays no more visits; 17 or 18 of 46 reach it. *Only days:* you
   may call on as many people as you have days for, and may see a few busybodies who do little else. Recommended: keep
   five; without it nothing has been tested.
