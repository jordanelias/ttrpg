# What to write and build, in order

## Status: PROPOSED (27 December 2026), after one critic (verdict: adopt with changes; the changes are made). Reference; resolves nothing at runtime. Nothing here is ruled, and no v19 file has been changed.

Six steps. Each amends a card v19 already has; none adds a session. Numbers in brackets are entries of the register
(`02_register.md`). Capitals are v19 card names. The rule throughout is Jordan's: as small and simple as possible without
losing robustness (`ED-IN-0601`), and what moves people is how someone *reacts* and what they then *do* (`ED-IN-0600`).

**If only one step is taken, take step 1. If three, take 1, 2 and 3.** The rest is mostly writing that does little until they exist.

| step | what a player gets | amends | wave | write / build | size | entries it supplies |
|---|---|---|---|---|---|---|
| 1 | what is said is judged by what people believe, and forbidden teaching can be tried | ARGUMENT, MATTERS, LAWS | 3, on the talk track; the charge with LAWS | both | M | 1, 2, 8, 10, 11, 91 and part of 4 |
| 2 | what is done is judged by whom it was done to, and over what | **OWN DEED**, ORDERS, RISING | parts a and b in 2, the rest in 3 | mostly build | M | 12, 14, 25, 26, 34, 35, 43, 75, 93; 37, 38 after decision 1 |
| 3 | people want and believe what is written about them | WANTS, MATTERS, LEVERAGE | 2 for wants, 3 for the rest | mostly write | M | 5, 7, 9; mends 6 |
| 4 | the past was done by someone, to someone | TELLING, MATTERS | 3 | write | M | 4, 56, 58, 65, 79 |
| 5 | a pardon clears a name; an heir takes up a quarrel | PENALTIES, AFTERMATH | 3 | small build | S | 13, 33 |
| 6 | a challenge needs a wrong done to you or yours | DUELS, TROUBLES | 3, after 2 | small build | S | 27, 49, 92 |

The other entries stay with the v19 card that has them (section 8 has the notes those sessions need), are left out with the cost stated, are held, or wait on Jordan. Steps 1 and 2
together also give entries 67 (caste) and 68 (a death becomes a cause) without anything built for them.

---

## 1. One list of questions, and what each one bears on

**What it is.** One file, `engine/season/claims/questions.yaml`: the "one new file" MATTERS already plans. Each row is a sentence
people can be for or against, and a short map: which of the game's twenty existing loyalties and pursuits it touches, and which way.

**The first eight.** The sentences are from MATTERS or from canon. The maps are invented here, and held back until Jordan has read them.

| question | bears on | from |
|---|---|---|
| Einhir children may be taught their own heritage | Einhir restoration +1, orthodoxy -1, community +0.5 | MATTERS |
| The See's lands owe tax to the Crown | orthodoxy -0.5, justice +0.5, wealth +0.5 | MATTERS |
| A lord may take grain in a hungry year | community -1, justice -0.5, stability +0.5 | MATTERS |
| Solmund is God, and God does not change | orthodoxy +1, inner tradition -0.5 | canon, doctrine |
| The southern Einhir brought the Calamity | Einhir restoration -1, orthodoxy +0.5 | canon, disputed; five accounts already written |
| The conquest was a bargain that kept the faith | orthodoxy +1, Einhir restoration -1, Altonian civics +0.5 | canon, disputed; five accounts already written |
| The crown is the Almqvists' by birth | stability +1, family +0.5 | canon: a presumption that can be rebutted |
| A southern Einhir may hold any post a northerner may | justice +0.5, Einhir restoration +0.5, stability -0.5 | canon's second class |

No more until the run below passes. Entry 10's other doctrines wait for that too.

**One owner.** A speech on a written question, a law, a remembered past or a heresy charge holds the question's name and a side, never a map of its own. **Ordinary charges need no question:**
`offences.yaml` already gives each a `tag` meaning "the pursuit a sitting about it bears on", and nothing reads it. A killing keeps its tag. So: the tag for ordinary wrongs, the list for things people argue about, and
nothing carries both.

| reader | where | what changes |
|---|---|---|
| **hearers** (the one that matters) | the hearer's own memory of the speech carries the question and the side, put there when they witness it; `queries/person_q.py::regard_parts` reads that and the static list | what you hear moves what you think of the speaker, by what you hold |
| courts | `seam/wrappers/sigma.py::proceeding_input`: `bears: dict = {}`, and the empty `{}` a few lines above that picks who opposes | judges have a stake. Expect few verdicts to change (two measurements agree) |
| charges | `queries/person_q.py::charge_offence`, by LAWS | heresy names a question; speech for the forbidden side can be charged |
| strife cards | the trouble's matter (step 6) | a card can say what the quarrel is over |
| the era, if Jordan takes it up | a sum over the list | no second list |

The reader sits in the hearer's memory because `person_q` may not look at the world (`architecture/meta/04_CODE_ARCHITECTURE.md`). Not owners: ARGUMENT's row ("the want the speech appealed to") is a claim on this and has no carrier; MATTERS writes questions and no maps.
Free speech stays unmarked, so no text is ever read for meaning.

**The charge is part of this step, because without it little happens** (table below). In LAWS' offences, heresy names one of the eight. The Church's aim against heretics points at speech on that question, not at "a deed that touches a vow". LAWS starts with no doctrine to offend
against, so as written heresy can be charged and there is nothing heretical to say.

**What has been run** (prototype in memory, on the AIMS branch; six seasons a row; the full table is in `01_account.md`):

| what the game is given | sympathiser calls her out | tried for heresy | cardinal fights her |
|---|---|---|---|
| nothing | 3 of 6 | 0 | 0 |
| judged by creed, at the weight of a deed | 0 | 0 | 0 |
| judged by creed and chargeable, at the weight of a deed | 0 | 6 | 0 |
| the same, at the weight of a killing | 0 | 6 | 6 |
| control: she preaches obedience | 6 | 0 | 0 |
| control: another question's map on her speech, at the weight of a killing | 0 | 0 | 0 |

**Start at the weight of a deed (0.5).** At the weight of a killing a sermon gets its preacher assaulted every time, which is a filler rate.

**The run that would show it wrong.** The same rows through the real code. Judge it on *acts* only: opinions are arithmetic on the weight and cannot fail. Wrong if the acts toward her are the same for the two sermons, or if shuffled maps bring the same trials. And wrong
if **the words never leave the room**: at the end of these seasons at most two people who were not there held them. A heresy seven people know of is a private quarrel; someone who was not there must come to hold what was said, and act on it. That half is TELLING's and
NEWS', and step 1 is not finished until it is seen.

**In the cards.** ARGUMENT keeps its first half and loses "and on the want the speech appealed to" until the file exists; the file lands with ARGUMENT, before MATTERS. MATTERS adds who stands where, and changes its test to this one: "a third of arguments are on a written
question" can pass with nobody caring.

## 2. A deed weighed by whom it was done to, and over what

People already *remember* most of a deed. Killings, wounds, arrests and sentences are also already *weighed* by what the onlooker feels for the victim. Posts, favours, refusals and takings are not. **OWN DEED (wave 2, first landing) owns this place**
(`queries/person_q.py::regard_parts`) and two of its rows, `CRT-119` and `BND-032`, ask for exactly this. So its session should have this section before it closes.

**There is a switch, and turning it on is not the answer.** `deed_counterparty` covers twelve minor kinds of deed and no appointment. Its rule was written for injuries. Stretched to an appointment (`runs/towhom3.py`) it runs backwards:
a post given to your enemy raises your opinion of the giver.

**Build, smallest first.**
- **(a) A post taken away.** Give a dismissal its own kind of event, as a dismissal withstood already has (`revocation.resisted`), with judging values, and let the existing injury rule read it: the victim already counts as their own full ally. That mends the sacked marshal. *Not* a
  value on "a tenure closed", which is shared by appointments, successions, killings and any tie let go.
- **(b) A kindness.** One term, added: what I feel about the person it was done for. It needs a short list written by hand, because no column in the verb table says whether the second party is helped or hurt (`confer` lists the *seat* as the one who benefits). Begin with a post given.
  Leave out every kind already weighed by its victim, or it counts twice.
- **(c)** Three events get what they lack: a riot put down (the officer on the spot is the doer, not the rioters); a verdict (what was charged and how it came out, today in nobody's memory); a hungry town (joined to the levy its people remember, if there was one).
- **(d)** One pointer on what a witness saw: *over what*, meaning the order, the charge, or the question of step 1. A refusal is then judged by what was refused and who was defied.
- **(e)** After decision 1 only: leaving a house and breaking a sworn word name the other side.

**The run that would show it wrong.** `slice_offices_p2.py` (a sacked marshal's opinion of the King: 4.000 before and after) for (a); `slice_offices_p1.py` (friend or foe appointed: identical) for (b); `slice_offices_p4.py` (15 of 46 think better of someone for refusing) for
(d). Each is wrong if unchanged. Control, to be added: the person it was done to, replaced at random. Also wrong if a kindness comes to read below a lie or sabotage across the cast; the old switch was withheld on that check.

**In the cards.** OWN DEED: do (a) and (b), and retire `deed_counterparty` with them. ORDERS puts the kind of order on the paper; (d) puts it in what people judge. RISING counts soldiers; (c) names the officer. [GAP: none of (a) to (e) has been built or tried.]

## 3. Plug in what is already written about people

**What is there and unread:** 72 sentences saying what a person believes; 23 second aims; seven secrets and private doubts. And of 68 written aims 45 load, each attached to one person; only 12 of the 46 people are tied to the person their sentence names. Re-run in world 0: "Keep Elske safe" is
about Njal Torberg, and "Keep the King's person safe" is about Kolbrun Thale.

**Write.** For each aim, whom or what it is about, for or against. For each belief, which question of step 1 it takes a side on, or none. The seven secrets, each held by the
person whose it is. A dread for each of the 46 comes last and is invented: held back.
**Build.** For *whom* an aim is about, nothing: the game already reads the `concerns` column of `npcs.yaml`, and about 34 rows there are filler. Correcting them is writing. Code is needed only for "for or against", for the second aims, and to load a belief as a sworn side.

**In the cards.** WANTS says each want is a row in the want column of `npcs.yaml`. The *sentence* in that column is not read back: the game takes it from `references/npc_registry.yaml` (`boot/realm.py`, near line 2551). Its *person* is read from `concerns` in the same file. So WANTS'
session should correct `concerns` and the registry, and not write new sentences in a column nothing reads. MATTERS: seed these seven secrets before inventing a dozen. LEVERAGE: there is no fear in the data to name until this is written.

**The run that would show it wrong.** `slice_choosing_aims.py`: is each aim about the person its sentence names. Then two people of opposite written beliefs hear one speech and must differ. Control: the same beliefs dealt at random.

## 4. The past as things done by someone to someone

**Today** 47 histories are held by people in 188 copies, and none of them leans anyone, proves anything or can be charged. Each is a place, an event and a year: "a family taken, S-027, 219". Nobody took them.

**Write.** The 32 town histories again, with a doer and a sufferer (invented, each held back until Jordan has read it). Six past verdicts. One custom of its own for each duchy,
and names for six to eight of the 41 places of worship, so that a law has something to take. Each points at a question.
**Build.** Little. A history whose subject is a person and whose event is a deed already loads and is judged like any other. What `data/claims_seed.py` lacks is the *sufferer*, and a town as holder.

**In the cards.** TELLING promises that the histories come up in talk. Without this they do, and mean nothing: spreading "a family was taken" gives nobody anyone to blame.

**The run that would show it wrong.** `runs/kinds.py` counts how many histories lean anyone (0 of 47 today). The second half has no script yet: wrong if a descendant thinks the same of the taker's house with and without the row. Control: doers and sufferers swapped at random.

## 5. What lasts, and what comes back

**Today** heirs inherit land and no quarrel, and a sentence marks a name for life even after a pardon. Grievances fade; opinion of a person who did a thing does not.

**Build two small things.** A pardon or a reversed ruling lifts the mark. An heir takes up the dead person's *one* strongest grievance with the estate. (WAR AND PEACE already passes a war to the heir, and STRAWS the dead lord's unanswered pleas.)
**Write** two rows: news of a riot put down, and of a capture, reaches the lord and the next town. AFTERMATH covers a death, a battle and a lost town.
**Left to MEMORY** (wave 4), which already keeps an opinion after the deed is forgotten: that a *town* keeps what was done to it. A town is where the second war should come from.

**The run that would show it wrong.** A person sentenced and then pardoned: their name still marked (`slice_courts_e.py` has the first half). An heir who thinks of the family's enemy as a stranger would. **And wrong the other way:** after twelve seasons in three worlds, every house
is somebody's inherited enemy. Scripts for the last two are to be written.

## 6. A reason for the conflict

Once people do only what they lean to, most of today's feuds, razings and wars disappear (reported to this session from the AIMS build; not run here). They were filler. This is what would make someone want each.

| conflict | what makes anyone want it today | what would |
|---|---|---|
| feud | a wrong that fades, held by one person | whom it was done to (2); an heir who takes it up (5); a named taker in the past (4) |
| duel | any deed the challenger's creed frowns on, done to anybody: 1 of 32 rested on a hurt to the challenger | only a wrong to oneself or one's own, said aloud (6) |
| war | disliking a rival; four in ten are on powers with no land | WAR AND PEACE already asks for a place or a wrong as the aim. What it lacks is the attacked side's own account of it, which can wait |
| plot | disliking whoever holds a seat | the wrong they did (2); wanting the seat (3) |
| rising | hunger, and in a season's count no riots | someone to blame for the hunger (2); a custom taken (4) |
| heresy hunt | aims against anyone who ever kept a vow: by one reader's count 36 named, 29 of them churchmen | a forbidden teaching and someone who taught it (1) |
| case at law | the newest listed wrong anyone heard of | a wrong to me or mine (2) |
| refusing an order | creed alone, which rewards every refusal | what was ordered, and who was defied (2) |
| seizing land | a war aim, a levy | a claim from a charter or an old taking (1, 4) |
| betrayal | **nothing makes anyone want to**. Breaking a pledge is judged by those who see it, but not whose house was left | the house named (2e); a second aim that pulls against the first (3) |
| rival claim to a seat | **nothing**, unless a great house has no heir | wanting a seat (3) |
| persecution by descent | **nothing acts on it**: a small bias in opinion | a practice under a standing ban (4, LAWS) |
| desertion | **nothing** | nothing proposed; soldiers kept too long is STRAWS' |
| razing | **nothing** | nothing proposed: it should be rare, and a town that remembers (MEMORY) makes it costly |

**Build.** One thing: a challenge needs a wrong done to the challenger or to someone they are tied to, and says which (`queries/person_q.py::holds_dispute`). Once step 1 has passed its run, a trouble also names the wrong or question it is about; until then TROUBLES stands as written.
**Write.** For the dozen people whose aim already mentions a seat, that they want that seat (with step 3).
**In the cards.** DUELS and FORMS both rest on "only for a reason" and neither changes what counts as one. MOTION has a vote and no charge, which SENTENCE's list of offences can supply.

**The run that would show it wrong.** Call-outs that rest on a wrong to the challenger or theirs: under half after a season in two worlds. And counts of feuds, wars and plots with AIMS on: wrong if near zero, **equally wrong if back at the old
rate**. Fewer, and each one sayable in a sentence by a stranger (RETELLING's test).

---

## 7. What not to write or build

- **No new strife card.** Steps 1 and 2 should make the same situations out of people (`04_strife_deck.md`). That is a judgment, not a run.
- **No mechanism** for a martyr, caste, honour, charity, rumour theories, councils, belongings, debt, a calendar, literacy, appeal, or a leader of risings. A martyr is a sentence remembered with its charge and judged by creed.
- **No more histories in the form place, event, year;** no rumour without a holder; no ninth question before step 1's run has passed.
- **No row for pleading for a condemned relative:** STRAWS' "a friend speaks for them" covers it.
- **Delete** the kinds of speech and manners of speaking that nothing reads, under "nothing ships inert" (`02_register.md`, entry 62).
- **LAWS'** example law, "no rite outside a church", forbids an act the game does not have. Drop it unless decision 2 adds one.

## 8. Notes for the sessions building v19 now

| card | note |
|---|---|
| **OWN DEED** (wave 2, first) | the most urgent, with WANTS. Step 2, parts (a) and (b), belong here. Do not flip `deed_counterparty`: for a kindness it runs backwards |
| **WANTS** (wave 2) | write aims in `references/npc_registry.yaml` and correct `concerns` in `npcs.yaml`; the want column's sentences are not read back (step 3) |
| **SENTENCE, COURT** (wave 2) | SENTENCE says it carries v17's SIG-1 and never describes it; part 7 gives it to COURT "as signature places". v17's own text reads "What the case is about matters to those who judge it": it is the empty `bears` line. Smallest fix: SENTENCE fills it from the offence's `tag`, two lines. Step 1 adds questions later |
| **ARGUMENT** (wave 3) | "the want the speech appealed to" and row `KNOW-045` have no carrier until step 1's file exists |
| **RISING** | says the lord is told of a riot; its files include no row that would tell them (step 5) |
| **INQUIRY, HELD PAPERS** | nothing can be found that points to the wrong person, so an inquiry cannot go wrong (entry 21) |
| **FIELDS** | a failed harvest gives nobody an occasion until people are already short (entry 76) |

## 9. What was not checked

- Steps 2 to 6 have not been prototyped. Step 1's prototype is one speaker and one speech in one room, in three worlds, patched in memory and not through the real code.
- Re-run by this session: appointments, dismissals, refusals, walking out, hunger, the wrong aims. **One reader's run each, not re-run:** the 32 challenges. **A reader's figure with no script kept:** the inquisitor's list (36 names, 29 churchmen); treat it as unverified.
- That feuds and wars nearly vanish on the AIMS branch was reported to this session, not run by it.
- The sizes are judgments from reading the code.
- The critic read and did not run. Its corrections were checked at the code or by re-running, except its count of thirty-four filler rows, which agrees with v19's own.
