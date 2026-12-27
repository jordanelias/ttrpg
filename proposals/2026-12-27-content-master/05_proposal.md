# What to write and build, in order

## Status: PROPOSED (27 December 2026). Reference; resolves nothing at runtime. Nothing here is ruled, and no v19 file has been changed.

Seven steps. Each amends a card v19 already has; none adds a session. Numbers in brackets are entries of the register
(`02_register.md`). Capitals are v19 card names. The rule throughout is Jordan's: as small and simple as possible without
losing robustness (`ED-IN-0601`), and what moves people is how someone *reacts* and what they then *do* (`ED-IN-0600`).

**If only one step is taken, take step 1. If three, take 1, 2 and 3.** Steps 1 and 2 are the two missing pieces of form; the
rest is mostly writing that has no effect until they exist, or rows.

| step | what a player gets | amends | wave | write / build | size | entries closed |
|---|---|---|---|---|---|---|
| 1 | what is said is judged by what people believe | ARGUMENT, MATTERS, LAWS | 3, first on the talk track | both | M | 1, 2, 8, 10, 91 |
| 2 | what is done is judged by whom it was done to, and over what | SWITCHES, ORDERS, RISING | 3, orders track | mostly build | M | 12, 25, 26, 34, 43, 75, 93; 37, 38 after decision 1 |
| 3 | people want and believe what is written about them | WANTS, MATTERS, LEVERAGE | 2 for wants, 3 for the rest | mostly write | M | 5, 6, 7, 9 |
| 4 | the past was done by someone, to someone | TELLING, MATTERS | 3 | write | M | 4, 56, 58, 65, 79 |
| 5 | some things last, are inherited, or are lifted | AFTERMATH, PENALTIES, MEMORY | 3, and 4 for memory | small build | M | 13, 15, 33, 80 |
| 6 | a quarrel, war or plot says what it is for | DUELS, FORMS, WAR AND PEACE, MOTION, TROUBLES | 3, after 1 and 2 | small build | S to M | 27, 49, 82, 92 |
| 7 | the Church hunts forbidden teaching, not vows; a court can cast out | LAWS, PENALTIES | 3, with them | write | S | 11; 16 and 17 in part |

The other entries: 45 stay with the v19 card that has them; the notes those cards' sessions need are in section 9. Eleven are left out with the cost stated,
three are held, two wait on Jordan.

---

## 1. One list of questions, and what each one bears on

**What it is.** One file, `engine/season/claims/questions.yaml`. It is the "one new file" MATTERS already plans. Each row is a sentence
people can be for or against, and a short map: which of the game's twenty existing loyalties and pursuits it touches, and which way.

```yaml
- id: q_einhir_schooling
  says: "Einhir children may be taught their own heritage"
  tenet: einhir                      # optional: which of the five standing tenets it is a line of
  bears: {einhir_restoration: 1, solmund_orthodoxy: -1, community: 0.5}
```

**This is the one owner.** Everything else holds a pointer and a side, never a map of its own: a speech, a charge, a law, a remembered past,
a charter, a trouble. One function in `queries/world_q.py` follows the pointer and returns the map.

| reader | where | what changes |
|---|---|---|
| **hearers** (the one that matters) | `queries/person_q.py::regard_parts` | hearing someone take a side moves what you think of them, by what you hold |
| courts | `seam/wrappers/sigma.py::proceeding_input`, the line `bears: dict = {}` | judges have a stake. One line; expect it to change few verdicts (two measurements agree) |
| charges | `queries/person_q.py::charge_offence`, by LAWS | speech on a forbidden question can be charged |
| strife cards | the trouble's matter (step 6) | a card can say what the quarrel is over |
| the era, if Jordan takes it up | a sum over the list | no second list |

Not owners: ARGUMENT's row ("the want the speech appealed to") is a claim on this and has no carrier; MATTERS writes questions and no maps; the era
paper's mark on events is the same thing. Free speech stays unmarked: only speech for or against a written question carries a side, so no text is ever read for meaning.

**Write, smallest first.** Eight rows: MATTERS' three named questions (Einhir schooling; whether the See's lands owe tax; whether a lord may levy in a
hungry year) and five the canon already disputes (tabled in `slices/faith.md`). Point the fifteen existing accounts of the three great events at them. More rows only after the run below passes.

**The run that would show it wrong.** `runs/judged.py`, through the real code: one speech, a season each, three worlds. Wrong if an orthodox and a
Restoration hearer do not move apart, or if what they *do* to the speaker is the same as for a sermon on obedience. **The control that matters: the same rows with
their maps shuffled among the questions.** If shuffled maps part the hearers as well, the list is decoration. It is not tested by who wins the argument; that test has buried it twice.

**What is known already** (prototype, in memory, on the AIMS branch; six seasons an arm):

| what the game is given | churchmen's opinion of her | the sympathiser's | hostile acts by the two churchmen, each season | seasons with a fight | with a heresy case |
|---|---|---|---|---|---|
| nothing (as shipped) | -3.6 and -5.1 | 0.1 | 1 to 2 | 0 of 6 | 0 of 6 |
| judged by creed only | -7.6 and -7.5 | 2.5 | 3 to 4 | **6 of 6** | 0 of 6 |
| chargeable only | -3.6 and -5.1 | 0.1 | 2 to 5 | 0 of 6 | **6 of 6** |
| both | -7.6 and -7.5 | 2.5 | 3 to 4 | 6 of 6 | 6 of 6 |
| both, and she preaches obedience instead | 0.4 and -2.7 | -2.3 | 0 to 1 | 0 of 6 | 0 of 6 |

So the two do different things, and a heresy needs both: belief brings the blow, the law brings the trial. This step gives the first; step 7 and LAWS give the second.
**Not shown:** the friends' side. The sympathiser likes her more and does nothing more for her in any arm. The build session should look for why before calling the step done. The shuffled control has not been run.

**In the card.** ARGUMENT keeps its first half (winning moves the listener on the thing argued) and loses "and on the want the speech appealed to" until this lands. MATTERS keeps
its questions and changes its test to this one; "a third of arguments are on a written question" can pass with nobody caring.

## 2. A deed weighed by whom it was done to, and over what

People already *remember* most of a deed: a witness to an appointment holds who was given which post, and often who gave it. Nobody *weighs* it. Appointing your friend or your enemy
moves you exactly alike.

**There is a switch for this, and turning it on is not the answer.** `deed_counterparty` covers twelve minor kinds of deed and no appointment. When its rule is stretched
to cover one (`runs/towhom3.py`), it runs **backwards**: it was written for injuries, so an appointment that favours your enemy raises your opinion of the appointer. With the sign put right it is still
too weak to notice: an ordinary strong dislike (4 on a scale of 25; the median feeling at the start) shifts the result by 0.04. It only scales how much a person minds
*appointments in general*.

**Build, smallest first. Stop after (a) if its run fails.**
- **(a)** One term, added and not multiplied: what I feel about the person it was done to, with the sign of the deed: for a kindness, along with the feeling; for an injury, against it. Start at about a quarter of the feeling, so that an ordinary dislike moves an opinion by a full point; that figure is a guess for the run to settle. Every act already says
  whom it is for (`verb_table.yaml: beneficiary`, `counterparty`), so nothing is hand-listed. It replaces `deed_counterparty`. *Size S; not yet prototyped in this form.*
- **(b)** A row of judging values for a post lost, which today is blank, so the dismissed person minds nothing (`rosters.yaml: tables.alignment`; WANTS' session owns that table).
- **(c)** Three events get the doer they lack: a riot put down (the officer on the spot, not the rioters); a verdict (what was charged and how it came out, today nowhere in anyone's memory); a hungry town (joined to the
  levy its people remember, if there was one).
- **(d)** One pointer on what a witness saw: *over what*, meaning the order, the charge, or the question of step 1. A refusal is then judged by what was refused and who was defied.
- **(e)** After decision 1 only: leaving a house and breaking a sworn word name both sides. Today 39 to 44 people know that a tie closed, 5 to 9 who left, and none which house.

**The run that would show it wrong.** `slice_offices_p1.py` (friend or foe appointed: identical today; wrong if still identical), `slice_offices_p2.py` (a sacked marshal's
opinion of the King: 4.000 before and after), `slice_offices_p4.py` (15 of 46 think better of someone for refusing, the defied lord included). Control: the person it was done to, replaced at random.
Also wrong if a gift or a kindness comes to read below a lie or sabotage across the cast; that is the check on which the old switch was withheld.

**In the cards.** SWITCHES must leave `deed_counterparty` to this step: turned on it is backwards, and deleted before (a) exists, the only record of the need goes with it. ORDERS puts the kind of order
on the paper; (d) puts it in what people judge. RISING counts soldiers; (c) names the officer.

## 3. Plug in what is already written about people

**What is there and unread:** 72 sentences saying what a person believes; 23 second aims; seven secrets and private doubts. And 68 aims that load about the *wrong person*. Re-run in world 0: "Keep Elske safe" is
about Njal Torberg, and "Keep the King's person safe" is about Kolbrun Thale.

**Write.** For each aim, whom or what it is about, for or against. For each belief, which question of step 1 it takes a side on, or none. The seven secrets, each held by the
person whose it is. A dread for each of the 46 comes last and is invented: held back.
**Build.** `boot/realm.py` takes the first of a person's `goals:` and hangs it on whoever their old test tie names; it should read every aim with its own subject, and a belief as a sworn side.

**In the cards.** WANTS says its aims come from the want column of `npcs.yaml`. The game does not take them from there: they are read from `references/npc_registry.yaml` (`boot/realm.py`, near line 2551). **Built
as written, that part of WANTS would change nothing.** Its session should be told before wave 2 reaches it. MATTERS: seed these seven secrets before inventing a dozen. LEVERAGE: there is no fear in the data to name until this is written.

**The run that would show it wrong.** `slice_choosing_aims.py`: is each aim about the person its sentence names. Then two people of opposite written beliefs hear one speech and must differ. Control: the same beliefs dealt at random.

## 4. The past as things done by someone to someone

**Today** 47 histories are held by people in 188 copies, and none of them leans anyone, proves anything or can be charged. Each is a place, an event and a year: "a family taken, S-027, 219". Nobody took them.

**Write.** The 32 town histories again, with a doer and a sufferer (invented, held back; decision 2). Four to eight disputes from canon that nobody in the world holds. Six past verdicts. One custom of its own for each duchy,
and names for six to eight of the 41 places of worship, so that a law has something to take. Each points at a question.
**Build.** One change to `data/claims_seed.py`: a history may be a deed with a doer and a sufferer, and a town may hold it. The game's ordinary judging of deeds then reads it.

**In the cards.** TELLING promises that the histories come up in talk. Without this they do, and mean nothing: spreading "a family was taken" gives nobody anyone to blame.

**The run that would show it wrong.** `runs/kinds.py` (0 of 47 today) and `slice_places_past.py`. Wrong if a descendant thinks the same of the taker's house with and without the row. Control: doers and sufferers swapped at random.

## 5. What lasts, and what comes back

**Today** every memory in the starting world has faded to nothing by the twentieth season (68 of 68), heirs inherit land and no quarrel, and a sentence marks a name for life even after a pardon.

**Build three small things.** A town keeps what was done to it above a floor. An heir takes up the dead person's one or two strongest grievances with the estate. A pardon or a reversed ruling lifts the mark.
**Write** four rows: kin of the condemned may plead; whoever passed sentence may lift it; news of a riot put down, and of a capture, reaches the lord and the next town.
**In the cards.** AFTERMATH covers a death, a battle and a lost town; add capture and a riot put down. PENALTIES: amends lift the mark. MEMORY (wave 4) keeps a person's opinion and says nothing of a town or an heir.

**The run that would show it wrong.** `slice_war_2.py`: a razed town holds nothing at season twenty. **And wrong the other way:** after twelve seasons in three worlds, every town hates every house. Control: the row removed.

## 6. A reason for the conflict

Once people do only what they lean to, most of today's feuds, razings and wars disappear (reported to this session from the AIMS build; not run here). They were filler. This is what would make someone want each.

| conflict | what makes anyone want it today | what would |
|---|---|---|
| feud | a wrong that fades, held by one person | whom it was done to (2); an heir and a town who keep it (5); a named taker in the past (4) |
| duel | any deed the challenger's creed frowns on, done to anybody: 1 of 32 rested on a hurt to the challenger | only a wrong to oneself or one's own, said aloud (6) |
| war | disliking a rival; four in ten are on powers with no land | a named wrong as the cause, and the other side's account of it (6) |
| plot | disliking whoever holds a seat | the wrong they did (2, 6); wanting the seat (6) |
| rising | hunger, and in a season's count no riots | someone to blame for the hunger (2); a custom taken (4) |
| heresy hunt | aims against anyone who ever kept a vow: 36 named, 29 of them churchmen | a forbidden teaching and someone who taught it (1, 7) |
| case at law | the newest listed wrong anyone heard of | a wrong to me or mine (2) |
| refusing an order | creed alone, which rewards every refusal | what was ordered, and who was defied (2) |
| seizing land | a war aim, a levy | a claim from a charter or an old taking (1, 4) |
| betrayal | **nothing**: leaving costs and gains nothing | a word known to be broken (2e); a second aim that pulls against the first (3) |
| rival claim to a seat | **nothing**, unless a great house has no heir | wanting a seat (6) |
| persecution by descent | **nothing acts on it**: a small bias in opinion | a practice under a standing ban (4, LAWS) |
| desertion | **nothing** | nothing proposed; soldiers kept too long is STRAWS' |
| razing | **nothing** | nothing proposed: it should be rare, and step 5 makes it costly |

**Build.** Pointers only. A challenge needs a wrong done to the challenger or to someone they are tied to, and says which (`queries/person_q.py::holds_dispute`). A declaration of war, a plot and a trouble each name the wrong or question they are about.
**Write.** For the dozen people whose aim already mentions a seat, that they want that seat.
**In the cards.** DUELS and FORMS both rest on "only for a reason" and neither changes what counts as one. WAR AND PEACE has an aim (a place) and no wrong. MOTION has a vote and no charge.
TROUBLES has kind, place and sides, and no matter.

**The run that would show it wrong.** Call-outs that rest on a wrong to the challenger or theirs: under half after a season in two worlds. And counts of feuds, wars and plots with AIMS on: wrong if near zero, **equally wrong if back at the old
rate**. Fewer, and each one sayable in a sentence by a stranger (RETELLING's test). Control: the pointers filled at random.

## 7. Missing wrongs and sentences, as rows

**Write.** The Church's aim against heretics points at speech on a forbidden question, not at "a deed that touches a vow". In LAWS' offences, heresy names a question of step 1. One more offence, sheltering the hunted. In PENALTIES' sentences, exile and
excommunication (decision 4), each a ban that others are seen to keep or break.
**Build.** Nothing beyond LAWS and PENALTIES.
**In the cards.** LAWS starts with no doctrine to offend against, so as written heresy can be charged and there is nothing heretical to say. Its example law, "no rite outside a church", forbids an act the game does not have; drop it unless decision 3 adds one.

**The run that would show it wrong.** `slice_faith_heresy.py`: after a season the Senior Inquisitor's list still names people who only kept a vow. Control: the season in which she preaches obedience names nobody.

---

## 8. What not to write or build

- **No new strife card.** Steps 1, 2 and 5 make the same situations out of people (`04_strife_deck.md`).
- **No mechanism** for a martyr, caste, honour, charity, rumour theories, councils, belongings, debt, a calendar, literacy, appeal, or a leader of risings. A martyr is a sentence remembered with its charge, judged by creed, kept by a town.
- **No more histories in the form place, event, year;** no rumour without a holder; no more than eight questions before step 1's run has passed.
- **Delete** the kinds of speech and manners of speaking that nothing reads, under "nothing ships inert" (`02_register.md`, entry 62).
- **ENDING**'s line about towns "holding their southern Einhir lower" reads a thing no field records. Defer it.

## 9. Notes for the sessions building v19 now

| card | note |
|---|---|
| **WANTS** (wave 2) | aims load from `references/npc_registry.yaml`, not `npcs.yaml` (step 3). The most urgent note here |
| **SENTENCE** (wave 2) | says it carries v17's SIG-1, which is the empty `bears` line; its work, files and test never mention it, and part 7 sends the same item to COURT as "signature places". Neither will build it. Step 1 takes it; strike it from both |
| **ARGUMENT** | row `KNOW-045` (a believer resists no more than anyone) has no carrier in this card; it moves to step 1 |
| **SWITCHES** | leave `deed_counterparty` to step 2; do not turn on or delete it |
| **RISING** | says the lord is told of a riot; its files include no row that would tell them (step 5) |
| **INQUIRY, HELD PAPERS** | nothing can be found that points to the wrong person, so an inquiry cannot go wrong (entry 21) |
| **FIELDS** | a failed harvest gives nobody an occasion until people are already short (entry 76) |

## 10. What was not checked

- Step 2(a) in its added form, step 1's shuffled control, and all of steps 4 to 6 have not been prototyped.
- The prototype is one speaker, one speech, one room, in three worlds.
- Slice readers' runs were re-run here for appointments, dismissals, refusals, walking out, hunger and the wrong aims. The others (the inquisitor's list, memories at twenty seasons, the 32 challenges) are one reader's run each.
- The build sizes are judgments from reading the code, not from building.
