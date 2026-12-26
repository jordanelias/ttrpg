# Audit D: knowledge, rumour, records, secrets; argument and social contest

Snapshot audited: branch `claude/audit-data-1798254000` (game code 99fcb21e). `origin/main` compared at cfdf0bdd.
Audit only. No game code changed. Status: complete.

"Four runs" means the saved runs of seeds 0 to 3 added together (the totals in `by_slice.md`). "Live" means a run made for
this audit. "Reviewer" marks what the one independent NERS reviewer observed; I did not re-run those.

**Corrections to the first version of this file** (commits before this one):
- Research was said to add something in 3 of 54 successes. Wrong: that counted hidden deeds only. 28 also gave the reader new paper contents and 37 told them who holds the paper (reviewer). The finding is withdrawn.
- "The other side rarely gets a word" was wrong: the 141 one-exchange sittings were tellings and lies, which are one speech by design. All 22 arguments had a reply (reviewer). That finding is replaced by A-3 below.
- Several counts labelled "seed 0" were four-run totals. Relabelled.
- Telling: the hearer often already knew. Severity lowered from breaks play.

## Premise sentences (written from the action names, before reading code)

**Knowledge, rumour, records, secrets.** People learn things by seeing them or being told; they can pass on what they
know, truly or falsely, hide what they do, watch and question others to find things out, and write papers, destroy them
or fake them; what they come to believe, true or false, changes what they then do.

**Argument and social contest.** A person can argue with another or speak in a sitting; who wins depends on who they are
and what they bring, the other side can answer, and the result changes what the hearer wants or what gets decided.

What a player would expect, link by link:

| # | link | expectation |
|---|---|---|
| K1 | tell | the hearer then knows the thing and can act on it |
| K2 | lie | the hearer believes something false; he can find out, and then the liar pays |
| K3 | conceal | what is hidden is not seen by those who otherwise would see it |
| K4 | surveil, research, survey, reconstruct | the actor learns something he did not know |
| K5 | interview, interrogate | a person asked may answer or refuse; an answer gives knowledge |
| K6 | create, destroy record | a paper carries what it says to whoever reads it; destroyed, it can no longer be read |
| K7 | forge | a fake paper is taken as genuine until found out; making one is rarer and riskier than writing a true one; found out, it costs the forger |
| K8 | thread read | some way of reading a hidden thing (the name suggests a special sense) |
| A1 | argue | a contest of two sides; the loser yields something |
| A2 | argue, result | the hearer's wants or conduct change, in the direction argued |
| A3 | speak | a speech in a sitting moves the matter's decision, for or against |
| A4 | move | proposing or shifting a matter (ordinary reading: put a motion) |
| A5 | answering | the other side can reply, refuse or counter, and the debate ends |

## Slice 1: Knowledge, rumour, records, secrets

**Verdict: the premise holds for concealing, papers, research and the spread of news, then breaks: most lies say a
living person is gone, and forging happens constantly and almost never reaches anyone.** Seen in seeded seasons with no
hand in it, unless said.

| link | what was run | verdict |
|---|---|---|
| K1 tell | live seasons; four runs | holds weakly: often fails, and usually carries what the hearer already knew |
| K2 lie | four runs; control with lying switched off | the hearer believes it (35 of 36); what is said is mostly "that person is gone" |
| K3 conceal | four runs; four test files (76 passed, on a hand-built world) | holds |
| K4 research, surveil, survey, reconstruct | live seasons | holds for papers; rarely finds a hidden deed |
| K5 interview, interrogate | four runs; live | visits mostly go to someone absent; interrogate cannot happen |
| K6 create, destroy record | saved runs | holds |
| K7 forge | 15 saved runs; live | breaks |
| K8 thread read | settings | switched off |

| # | direction | test | severity | what a player would see | evidence (commit 99fcb21e; lie rule, death reading and forge effect unchanged on origin/main cfdf0bdd) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| K-1 | horizontal, diagonal | premise, E, R | breaks play | Rumours say living people are gone, people hear it about themselves, and believers drop that person's requests and stop looking for them. | Four-run lies of this kind: seed 0 799 of 1,148, seed 1 366 of 506, seed 2 538 of 712, all about living people (reviewer's recount; a wider count including places and papers is 972, 470, 664). Live 2 seasons seed 0: hearer holds the false value in 35 of 36 lies; 55 pairs of a person and a living person they had heard was gone, 4 about themselves. Control, `lie` switched off, 3 seasons: 0 such beliefs, against 18 to 27 with it. `queries/person_q.py::lie_said_of` negates a held fact; `heard_dead` reads the negation as a death. | How characters choose; Offices | Yes: may a lie claim someone is dead? If yes, make it rare and never told to the person themselves. If no, lies lose most of their present volume. |
| K-2 | lateral, horizontal | premise, N, E, R | breaks play | Forging takes over the chronicle and nobody reads the copies. One character forges a paper a day from two originals. | 15 saved runs: 12,524 forged, 5 given to anyone, none recorded as thrown out, 6 cases opened whose filing mentions forgery. Live: 48 forgeries by one person from 2 originals naming 28 people. Reviewer: share of all acts in seed 0 rises from 7% (season 1) to 41% (season 16); four runs, 15,441 attempts set off 82 acts by anyone else. Cause: solitary, one day, not counted as one of the five written pieces, cannot be refused, costs nothing, each paper-and-name pair counts as new, and each forgery is a new paper to copy. | How characters choose; Courts; Time | Yes: (a) a forgery is formed only when there is a use for it (someone to hand it to, a matter to file it in): rare and pointed; or (b) limit it like other writing: less noise, still no purpose. |
| K-3 | lateral, vertical | premise, N, S | weakens play | People keep telling each other what both saw, and a telling often fails outright. | Live season 1 seed 0: 31 tellings heard, 42 not. Four runs: 1,422 of 3,115 lost the roll, 628 refused. Reviewer, seed 2, two seasons: the hearer already held the claim in 115 of 147 tellings (74 of 96 failed ones); 10 new things arrived. | Bonds; Orders | Yes: should plain telling need a roll, and should someone be able to tell what the hearer visibly knows? |
| K-4 | bottom-up, horizontal | premise, S | weakens play | Sigrid is told Hedda is gone, watches Hedda act weeks later, and still counts her gone. | Reviewer: `queries/world_q.py:6139` reads only the newest "exists" claim and ignores sightings; such beliefs outliving a later sighting: 25 of 35 (seed 1), 30 of 54 (seed 2). Removing the false claim raised the questions naming those people from 37 to 984. | How characters choose | No: seeing someone alive should settle it. |
| K-5 | lateral | premise, E | weakens play | People keep going to question someone who is not there. | Refused: 872 of 1,049 (seed 0), 560 of 678, 798 of 922; live refusals are for absence. Reviewer: 91% in seasons 1 and 2, 68% later. When present it works: 10 of 12 asked later answered. Lead 9 confirmed. | How characters choose | No. |
| K-6 | top-down | premise, R | weakens play | Nobody is ever questioned in custody, and thread reading does not exist in play. | `interrogate`: never offered; all three arrests tried in 15 runs were refused (auditor B's slice). `thread_read` switched off (`data/fixtures.py: withheld_verbs`, same on main). | Courts | No: the project rule is that a switched-off action is justified or deleted. |
| K-7 | vertical, diagonal | E, S | small | A liar or forger is never seen to be caught. | No public event for either in any saved run. It does work silently (reviewer): 18 people learned of another's forgery in two seasons; hearers marked the liar down after 29 of 47 lies (seed 1). | Bonds | No. |

Coverage (premise column: this audit; N, E, R, S: reviewer).

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding K-6 | holds: cut research and who holds a paper goes unlearned | finding K-6 | holds: tried "nobody ever uncovers anything"; 18 did | finding K-5 |
| bottom-up | holds: reports reach seat-holders | holds: 1,836 acts by others followed a telling or lie | finding K-3 | holds: tried "a rumour dies"; it is retold | finding K-4 |
| vertical | finding K-3 | finding K-6 | holds: better finds name the doer (code read) | finding K-7 | finding K-6 |
| lateral | finding K-2, K-5 | finding K-3 | finding K-1 | finding K-2 | finding K-2 |
| horizontal | finding K-1, K-2 | finding K-2 | finding K-2 | finding K-2 | finding K-4 |
| diagonal | finding K-1, K-7 | holds: private finds became 6 forgery cases | finding K-4 | holds: cover is followed by covert or violent acts (47 of 85) | holds: tried "lies cost nothing"; liars are marked down |

**What could be cut today with nothing lost** (reviewer): `interrogate` and `thread_read` (never offered);
`reconstruct` (24 tries, nobody else reacted); `forge` as it now plays, though its purpose, planting papers, is sound.

### Extra question D: why is forging the most tried action, and does a forgery ever change anything?

Why: see K-2. Cheap, solitary, unrefusable, never counts as a repeat, and feeds itself. Does it change anything: very
little. 5 of 12,524 forged papers were given to someone else; 82 acts by others followed from 15,441 attempts. The
forger sometimes cites their own forgery when speaking to a matter (seed 0: 70 speech results, 27 moved it forward, 36
turned it, 7 held). Whether any matter was decided differently because of one was not traced.

## Slice 2: Argument and social contest

**Verdict: the premise holds as far as a contest between two people in which each side speaks and something moves; then
it breaks: what moves is not the thing argued, mostly it is the arguer who moves, and winning settles nothing.**

| link | what was run | verdict |
|---|---|---|
| A1 argue is a contest | four runs; live | holds |
| A2 the result changes the hearer in the direction argued | same function with two subjects; control with `argue` off | breaks: the subject is not read; a loss moves the arguer |
| A2b the hearer is left with the point | reviewer | holds: 32 of 32 |
| A3 speak moves a matter | saved runs | holds; more often turns it |
| A4 move | verb table | means travel, not a motion |
| A5 the other side answers | sittings of live season | holds: one reply, never more |

| # | direction | test | severity | what a player would see | evidence (commit 99fcb21e; `_eff_argue`, `_argued`, `_eff_speak` identical on origin/main) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| A-1 | lateral, diagonal | premise, E, R | breaks play | I win an argument about the market and my listener becomes more like me in general; arguing for or against makes no difference to that. | `loop/effects_information.py::_argued` is passed the subject and does not read it; two subjects give the same change. | Petitions | Yes: (a) winning changes the listener's stand on the thing argued; or (b) it stays a slow change of character, and "argue" oversells it. |
| A-2 | bottom-up | premise, E, R | breaks play | You argue, lose, and come away agreeing with your opponent more. That is what arguing mostly does. | Four runs: 1,235 lost, 546 won, 207 held; seed 0 alone 599 lost, 285 won, 105 held. Reviewer, seeds 0-2: arguers moved 1,178 times, hearers 560, about twice the total distance (`effects_information.py:1275`). | How characters choose | Yes: (a) keep it and warn the player; (b) a loss leaves both where they were; (c) a smaller backward step. |
| A-3 | vertical | R | small | One line, one reply, over. | Reviewer: all 1,708 saved conversations had exactly one speech each; more turns depend on extra effort (`seam/wrappers/sigma.py:2479`), which none showed. | Petitions | Yes: should an argument ever run longer? It costs playing time. |
| A-4 | horizontal | premise, N | weakens play | Over seasons people's outlooks drift together. | Seed 0: spread 0.448 falls to 0.418 in 3 seasons, 0.450 with `argue` off (control). Reviewer: seed 1 reaches 0.381, seed 2 0.343 after 8 seasons (no control for those). | Bonds; How characters choose | Yes if unwanted: should talk ever drive people apart? |
| A-5 | horizontal | E, R, S | weakens play | The same quarrel, won again and again. | Same argument to the same listener up to 32, 9, 20 times (seeds 0-2). Reviewer: after 271 of 474 wins the same point was argued to the same hearer again. | How characters choose | No: do not offer it again until something new is heard. |
| A-6 | lateral | premise, E | weakens play | Half of all attempts to argue are aimed at someone who is not there. | Four runs: 2,085 of 4,109 refused. Live 3 seasons: all 63 refusals are the listener being elsewhere. | How characters choose | No. |
| A-7 | vertical | R | small | Speaking for your matter turns it against you half the time or more. | Turned: 50%, 59%, 51% of speeches heard (seeds 0-2). It also bars the papers cited. | Courts | Yes (tuning only): is speaking meant to be that risky? |
| A-8 | top-down, vertical | R, S | breaks play | Someone is summoned to a court at a province, cannot travel there, and the bench sits empty. | Reviewer: `decision/choose.py:1223` sends them to the province; `loop/effects_migration.py:77` refuses every province. Seed 0, three seasons: 7 of 7 such journeys blocked (the King among them), 4 of 4 to towns travelled; saved runs 98 of 98 blocked; provinces were 148 of 348 courts called. The road-to-court code is not on origin/main. | Petitions and courts; Places | No: it is a fault. |
| A-9 | top-down | E | small | Many other journeys are blocked too. | Four runs 267 of 508 blocked (seed 0: 114 of 201). Reviewer's causes: 98 to a province (A-8), about 86 to where the traveller already stood, 58 no route, 16 refused at the door, 9 other. | Places | No. |

Coverage (premise column: this audit; N, E, R, S: reviewer).

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding A-8, A-9 | holds: 28 of 57 matters spoken on were later ruled on | holds: tried "the speaker does not matter"; win rates run 5 to 48% by person | finding A-8 | finding A-8 |
| bottom-up | finding A-2 | holds: without arguing, outlooks barely move | finding A-2 | holds: the same win-rate test | holds: winner and loser move by one rule |
| vertical | finding A-3 | holds: speeches feed rulings | finding A-7 | finding A-3 | finding A-8 |
| lateral | finding A-1, A-6 | holds: 1,072 acts elsewhere followed | finding A-1 | holds: four kinds of appeal are used | holds: the argued point reaches the hearer, 32 of 32 |
| horizontal | finding A-4, A-5 | holds: outlooks shift over seasons | finding A-5 | finding A-4 | finding A-5 |
| diagonal | finding A-1 | holds: 38 plots followed an argument | finding A-1 | holds: the same 38 plots | does not apply: no argument-to-war handoff exists to test |

## What was not done

- Live probes and controls of this audit used seed 0; controls ran 3 seasons.
- The reviewer's findings (K-4, A-8, and its figures inside other rows) were not re-run, per the one-round rule.
- Whether any matter was decided differently because of a forged paper or a speech was not traced.
- Lie and telling odds were not stress-tested as a draw.
