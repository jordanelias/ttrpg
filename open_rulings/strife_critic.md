# Critic's verdict on part 8 (the strife deck and the tilt), tree at `c29c6e721`

## Verdict: ADOPT WITH CHANGES. Thirteen required changes.

The shape is right: troubles are read from the world and never stored, the trouble calls the card, people do the
rest, and every tilt has a run that could show it does nothing. No ruling of Jordan's is broken by what is built.
But the thresholds call the wrong place in this realm, the test cannot pass or fail as written, and one ruled thing
(the Church taking land) drops out. All can be mended on the cards. No new card is needed, and three can go.

Paths are under `engine/season/` unless they start with another folder. "My run" is world 0, 1 or 2, one season,
everyone acting, Python 3.11, hash seed 0.

## Required changes, worst first

**1. DENSITY: "at least a third" sends one hungry town to the province, and two to the King.**
Counted in world 0 as built: 18 territories, none with more than 3 towns (3 have one, 7 have two, 8 have three). So one
town is always a third, and every territory counts as dense at its first trouble. Three duchies hold 4, 6 and 4
territories, so two affected territories make a duchy dense; one duchy of three makes the realm dense. Two hungry
towns in two territories of one duchy therefore call the King, and by the card's own rule the towns' and provinces' cards are then not called. The card contradicts
itself: its Run says hunger in one town of three calls the town's card.
Two territories also sit directly under the realm, in no duchy, and "the duchies of the realm" leaves them out.
Section 5 disagrees with 1.2 as well: rows SIEGE-10, FAM-04/07 and THR-01 to 12 say **two** kinds call the
saturation card, and 1.2 says three. A war has no place in the table, so "hunger with an army abroad" never meets in one town.
*Edit.* 1.2 and DENSITY: "in more than half of a larger place's parts, and in at least two of them; the realm's
parts are its duchies and the territories under no duchy." TROUBLES' candidate shares become a half, two thirds, all.
Correct the three rows in section 5 to three kinds.

**2. RETELLING: the test cannot do its work as written.** Five faults.
- *The placebo is not fair.* It already exists (`harness/arms.py:321, 344`): the row's answers become `tend`. But
  `tend` can only be formed on a wounded person (`verb_table.yaml:2794`). On a prompt about a town, a seat, a war or a
  plea it can never be chosen, so placebo and "row removed" are the same world.
- *SIDES fails on its first season.* The rule fails a tilt when more than one named person in ten is prompted. In my
  runs 32, 25 and 22 of 100 named people belonged to a house at war or lived in an occupied town by the end of
  season 1, and 29, 25 and 19 of them already held news of a war declared. Existing rows are past the line too (`occupation` was
  put to 27, 32 and 29).
- *The noise is measured wrongly.* "More than the spread between worlds" compares different worlds. The share of
  acts that follow another person's act was 15, 19 and 18 in 100, so a real effect of three points would read
  "undecided" for ever.
- *Two of the three counts rise by construction*: the row pays for exactly the acts being counted.
- *"Undecided … the row ships at its control value"* ships something switched off (CLAUDE.md §0.2, Jordan, 14 December).
*Edit.* Placebo: "an act that can be formed on the same subject; the reading is void unless the placebo is taken on
at least half as many prompts as the real row." Prompt limit: "one in ten **by this row alone**, in the median season; for SIDES
count only those with an office, a home or kin in the trouble, not everyone in the house." Noise: "the same world
replayed with other draws (`storybar --draw-seeds`, built), compared seed by seed." Pass: "stories that close and the
retold season must both rise; the other two are reported." Undecided: "not merged." "Noticeably less": a number.
The two sessions of the retelling are not told which arm they hold. Say that the row-removed arm and the placebo exist
and only the shuffle is new. Add to Waits for: STRAWS (it narrows the stamp the first run may delete). Add
RETELLING to Waits for on STRIFE DECK, SIZE and CHRONICLE, whose runs use it.

**3. TROUBLES and STRIFE DECK: the Church's reach has no place, and its ruled ending is lost.**
1.1 reads "the Church's standing **in a place** … the existing count". That count (`queries/world_q.py:6076`,
`rosters.yaml:7265`) is one number for the whole realm: start 28, bands at 40, 55, 60, 65 and 80, at most 5 a season;
it read 33 after one season in all three worlds. So there is no "Church's officer there", no "land's holder" and no
dense form. And `ED-IN-0343` is Jordan's: "a theocratic attempted seizure occurs and the church begins taking land".
`proposals/2026-12-24-coordination/13_content.md` W06 says "the Church's occasion to **seize** is a called card". Part 8 builds
an occasion to ask, "seize nothing", while part 5 strikes the seizure from what LAST WORD carries.
*Edit.* 1.1: "one count for the realm; each band once; the Church's head is given the occasion, and names the ground."
Delete *The Church's province*. At the 60 band the card's acts include claiming and taking land, as the Church's
own choice. If that is not wanted in wave 3, leave the seizure on LAST WORD's list and say so.

**4. STRIFE DECK: nothing says what the gathering hears.** COURT is "wrong if any court sits with an empty list"
(part 3, line 134), and a court with an empty list closes (line 130). A lord who has answered every plea "no" and
is then called on hunger has nothing on the list. The card stops at "the holder has the occasion". This is the step
between trouble and story, and the weakest link in the part.
*Edit.* STRIFE DECK, Notice and Owns: "The trouble itself is entered on the gathering's list as one item, naming its
place and its sides; what can be decided on it is the card's 'what each asks'." Name the function that enters it. Add to the
Run: "the gathering meets, the item is heard, and one decision is made by hand for each kind." Wrong if: "a called
gathering meets with nothing on its list."

**5. ANSWERS pays twice for the same wrong.** The rule in the code (D-8, `decision/choose.py:552`) is that an occasion
whose worth regard already carries, "`disputes_held`, `plot_targets`, `wounded_with`", is **never** given a paid row.
Regard already counts wrongs done to kin (`kin_bond` 0.5 is on, `data/fixtures.py:1702`; `person_q.py:991`), so the
card's own example, going to law over a wounded sister, is paid already. "Only for an act that cites the
deed" does not help: the deed is what moved the regard. The precedent for a prompt without pay is `faction_seat`, `steps: 0` (`rosters.yaml:5797`).
*Edit.* Cite D-8. Split the wrong into two rows. Acts ill feeling already raises (go to law, challenge) carry the
prompt and the citation at `steps: 0`. Worth is paid only for what ill feeling does not raise: petition a superior,
say it aloud, offer a settlement, forgive; and for a wrong to my town or my lord, which regard does not carry. This
also favours endings over feuds. Kindness: check the same way before paying.

**6. STRIFE DECK and SIDES: the sides are given the occasion in three different ways. Fold SIDES into STRIFE DECK.**
1.1 gives the sides occasions; STRIFE DECK gives one only to the holder (the sides "learn that it has been
noticed"); SIDES gives it a wave later. A town not given up would prompt nobody in wave 3. "One row … answered by the
side's acts on that kind's card" cannot be written: a row in `occasion_answers` has one list of acts, one slot and
one worth. And many sides have a paid row already: `field`, `occupation`, `heir`, `complaint`, `peace_offered`.
*Edit.* One row per kind and part (holder, side), all built by STRIFE DECK, with a side's row only where none exists. The side's
rows get their own three arms, and go if they fail. What is lost: nothing; the test is the same.

**7. STRIFE DECK: acts would live in two places.** Two lists of acts per card in `deck/strife.yaml`, beside
`occasion_answers`, the one owner of what answers what. GATHERINGS (adopted, part 4, line 94) says the card file
carries "the sentence people are told and nothing else".
*Edit.* "The card carries kind, level and sentence. Its acts are the `occasion_answers` rows." Change 1.3 to match.

**8. SIZE contradicts NEWS. Fold it into CHRONICLE.** SIZE changes how far riders carry and is wrong if more than one
in ten hear what does not concern them. NEWS is wrong if **fewer than three in four** hold an emptied-seat news in
thirty days (part 3, line 347), and by A-32 everyone hears of offices changing. Both cannot pass. The new thing in SIZE is ordering.
*Edit.* Drop `loop/post.py` and the reach test. CHRONICLE owns `event_size`; PAGE's digest reads it.

**9. TROUBLES: "a rising" misses the slow kind.** 1.1 reads only a riot. RISING builds one reading, `risen`, for refusal and
riot alike (part 3, line 71), and refusal is its main road. A refusing town would be missed, or listed under "an order or due refused".
*Edit.* "Read from `risen`"; the order-refused row leaves out risen towns.

**10. TROUBLES touches the era, which is held.** The era's list of conditions takes **every** kind standing
(`world_q.py`, `_eras`, the `Era(…)` line, about :11985); `harness/spans.py:158` and `harness/chronicle.py:416` print
it. A dozen new kinds would appear in the era's name. "Read exactly what they read today" is true of the ending and
the cut, not of this. Also, `contested` is major by kind, so a duchy's disputed seat under that name would change the ending.
*Edit.* Filter that line to major troubles. Hunger, the only minor kind today, is already left out, so nothing moves. Give a duchy's disputed seat its own, minor kind.

**11. GRADES cannot do what it says. Fold it into ANSWERS.** The loader would order only the new rows. The strife
rows already there, `field` and `occupation`, stand at 6 against a common 4.5, so in war a trouble would still outweigh
a fresh wrong at the common worth. The weight of an aim is in another file and another unit, so the loader cannot compare it. "Wrong
if" speaks of bringing `aggrieved` into the order, which Owns leaves out.
*Edit.* ANSWERS sets the worths: every existing row marked with a scale or "none"; `aggrieved` marked "a standing grievance, no
scale" and left at 2.0; the aim's weight compared by the run, not by the loader.

**12. Strike the question to Jordan** (part 1, page 1, item 5; SIDES, "For Jordan"). See question 8 below.

**13. Small corrections.**
- 1.1 offers acts nobody can do: "offer to mediate" (no such act), "remit a due" (`order_kinds.yaml` says nothing
  performs it), "shut the gates by order (ORDERS)" (ORDERS' kinds are go, send, mend, attend, muster, hold).
  Remove them, or add the kind to ORDERS by name. *The fever town* leans on the last.
- An empty seat: read the world, not `vacancies`, which is one person's belief. Leave out posts never filled: three stand
  empty in worlds 0 and 1 as built and would call a card in season 2.
- "Again each fourth season" (a town not given up) breaks rule 2 of 1.4, "written once". Choose one.
- "Foreign pressure" has a line in 1.1, no card in 1.3, and is not among the kinds said to have none. Say "no card,
  by design": it is a secret, like a plot.
- SIDES should learn that a trouble is over from the person's own memory. Read from the world's table, people would
  stop caring before the news arrives.
- The limits table cites only the first row of `ED-IN-0352`. Its last row (12 November) governs and adds that a
  draw may read a strife level where Jordan rules it; the first is A-68.
- Section 5, four rows: see question 5.

## The eight questions

**1. Does it do what was asked?** With changes 1, 4 and 6, yes. In every world wars and an occupation stood
by the end of season 1, so troubles do arise. The player would see them named, see who is looked to, and see how they
ended. Weakest link: STRIFE DECK, at the step from "you are looked to" to "this was heard and decided" (change 4). It is
also the largest card (18 kinds of trouble and a new stamp). Missing: only what is listed above.

**2. Collisions with adopted cards.** SIZE with NEWS (8); GATHERINGS on what a card holds (7); RISING (9); COURT (4);
STRAWS, order only (2). AFTERMATH and STRAWS fold cleanly into ANSWERS if its limits stay theirs. None of the wave 1
cards named is redefined. Their order (WAR'S HEIRS, TAKEN TOWN, AGREEMENTS, FORMS first) is right.

**3. Rulings.** *Is a row's worth a "weight inside choose" that needs Jordan?* **No.** `ED-IN-0352` (4) names one
thing, CR-105: a weight for people who do **not** hold the trouble. It breaches the axiom because the person decides
from what they do not know. A row in `occasion_answers` is a reason stamped from the person's own memory
(`occasion_of`: "Reads the person's own ledger only"). Rows at 2, 4.5 and 6 have shipped that way with no amendment. The holder's prompt
is safe for the same reason (rule 7 of 1.4). *Does ANSWERS pay twice?* Yes (5). *Does GRADES overturn the 2.0?*
As worded it might, but it is not Jordan's number: `ED-WR-0025` (2) is a decision on delegation, marked as an
assumption for Jordan to correct. J-6 is Jordan's, and the re-run paired test keeps it. Leave the 2.0 alone (11).

**4. The 23 kinds and 33 cards.** Both counts are right. None names a person, place or outcome; names in the Notices are
examples. Readings opened: hunger, dearth, civil war, foreign war, occupation, the realm's disputed seat (all read today, as said);
pleas (`petition_ignored_by`, :9093, takes one paper at a time, and after one season named an addressee for every
petition, 16, 18 and 14, so only the two-season line gives it meaning); cases (`matters_awaiting`, :8248, waiting cases without a date
only); a grant broken (`breaches`, :8170, is one party's own judgement of a paper still in force, not a grant ended
early, so STRAWS must land first, as said); empty seat (13); the Church's reach (wrong: 3); a rising (partial: 9); captives (nothing ties a prisoner to a
war, so "in part" is fair). Unreachable as written: *The Church's province*, and every town's card that has a dense form (1).

**5. Section 5 against its sources.** I opened 21 rows of the historical catalogue at `cadf9c756^`: SUCC-04, 06, 07,
08; SIEGE-02, 06, 10; QUAKE-05, 09; WATER-01, 05, 09; FAM-02, 04, 06, 07; PLAGUE-01, 08; COIN-04, 05; CLIM-04. The table covers all 94
once. Fourteen are fair. SIEGE-10 and FAM-04 and 07 have the two-kinds error (1). Four are not fair:
- PLAGUE-01 is crowding after a town **takes in** refugees. Shutting the gates is not its answer. Refused, or relief.
- SIEGE-06: a lord's own soldiers lodged on a town is not "a refused due", and nobody can order it. Adapt only for
  another's soldiers.
- QUAKE-05: no hardship here can be turned onto a neighbour. Refused.
- WATER-09: no trouble in 1.1 is about shared water, so nothing calls it. Refused.

**6. Can the thresholds and the test show it wrong?** Counting crossings before setting lines is right, and is the
best thing in TROUBLES. The rest: changes 1 and 2. The shuffle arm is the honest control and should be kept.

**7. Is it lean?** Ten cards can be seven: SIDES into STRIFE DECK, SIZE into CHRONICLE, GRADES into ANSWERS. Keep
DENSITY apart: STRIFE DECK is already the largest. TROUBLES, CLOSINGS and RETELLING each do something no adopted card does.

**8. The one question.** **Precedent answers it. Do not ask.** Jordan allowed the reach to the unaware on 8 November and ratified the
wording that would amend the axiom. `ED-IN-0352` (4) makes it wait for one thing, the measurement CR-103, and part 8 itself says RETELLING
is that measurement (plan v11, part 16, D5: "answered by Jordan's waiver, gated by measurement").
*Edit.* Strike it in both places and write: "Built for those who have heard. If RETELLING's first run shows that the
route already on does nothing, the version for those who have not heard is built under the wording Jordan ratified on
8 November, and passes the same test or goes."
For the record: *with it*, a whole town turns to a trouble before the riders come, so the realm feels as if it has a mood. You will
sometimes see someone act on a trouble with no reason they could give. *Without it*, everyone acts only on what they
have heard, and can tell you why. Distant places stay calm until the news arrives.

## The steelman of what it rejects

- *The drawn decks.* Their best case is that a written situation gives a choice with a price on each side at once, where a called
  card may read as a notice. That is a real strength, and change 4 is how the deck gets it: the item heard, with two
  things that cannot both be granted ("who eats first" is the best line in 1.3). Their dates, scores and
  written sequels are rightly refused.
- *The stored pressure score.* Its case is one number a player can watch. One number for hunger, creed and war says nothing about what to do.
  Rightly refused.
- *The tilt on the unaware.* See 8. Its cost is the thing Jordan asked for, legible reasons, so it should come last.

## What held, and how it was checked

- The ending, the era cuts and the court's strife level read only what part 8 says (functions read), except change 10.
- Two rows never both pay one act: `occasion_of` returns the first match (`choose.py:521`).
- The figures quoted from commit `8fcf42bde` are as the commit says. They predate the days model of 24 December.
- The order trouble, own want, fresh deed agrees with R25 and with part 12, B6.
- 4,652 of 4,950 creed pairs, and 1,953 and 14 of 4,246 acts, match part 12. "0 to 36 in 100" matches `CHO-007`.
  "4,100 of 4,170" matches `WLD-041`, whose own state is "not checked": say so on SIDES.
- Era and regime: nothing else waits on them. Only change 10 touches them by accident.
- Reading the whole table takes under a tenth of a second after one season. Read it once per round, not per person.

## Not checked

- No run past one season, so no line was tested at two seasons or more, and no card was called in play.
- No test suite. No trial of the filter in change 10.
- Section 5.2 to 5.6 against their sources, beyond the grounded deck's index lines and the earlier disposal in `02_cards.md` section 7.
- Whether regard already rewards a kindness as fully as it punishes a wrong.
- I changed no file in the tree and made no git write; `git status` is clean. Six ignored `__pycache__` folders are
  there, probably from my first runs.
