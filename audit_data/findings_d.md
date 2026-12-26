# Audit D: knowledge, rumour, records, secrets; argument and social contest

Snapshot audited: branch `claude/audit-data-1798254000` (game code 99fcb21e). `origin/main` compared at cfdf0bdd.
Audit only. No game code changed. Status: IN PROGRESS.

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

**Verdict: the premise holds for concealing and for carrying news, then breaks: what is passed on is mostly not news,
and what is written or forged mostly goes nowhere.** Depth: seen in seeded seasons with no hand in it, unless said.

| link | what was run | verdict |
|---|---|---|
| K1 tell | 2 seasons of the realm, seed 0; saved runs | fails: the hearer standing there usually does not get it |
| K2 lie | same, plus a control with lying switched off | the hearer believes it (35 of 36); what is said is nearly always "that person does not exist" |
| K3 conceal | engine tests (76 passed across four files) and code | holds on a hand-built world; 88 of 217 succeed in saved runs |
| K4 research, surveil, survey, reconstruct | counted what each success actually added | mostly nothing |
| K5 interview, interrogate | saved runs, 2 seasons | visits mostly go to someone who is not there; interrogate cannot happen |
| K6 create, destroy record | saved runs | holds: papers are made, held, read by their holder, burned |
| K7 forge | 15 saved runs, 2 live seasons | fails: forging is constant and has almost no use |
| K8 thread read | settings | switched off |

| # | direction | test | severity | what a player would see | evidence (commit 99fcb21e; same code on origin/main cfdf0bdd where stated) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| K-1 | horizontal, diagonal | premise, E, R | breaks play | Rumours say living people do not exist. "The King is no more" spreads by ordinary lying, people are told it about themselves, and those who believe it drop that person's requests and stop looking for them. | Saved runs, all seasons: lies of this kind are 972 of 1,148 (seed 0), 470 of 506 (seed 1), 664 of 712 (seed 2); told to the person himself 92, 40, 40 times. Live 2 seasons seed 0: 134 such lies, 97 about a living person; hearer holds the false value in 35 of 36 lies; 55 pairs of a person and a living person they had heard was gone (37 still believed it at the end), 4 about themselves. Control: with `lie` switched off, 0 people believe a living person gone after 3 seasons (19-20 with it). Cause: a lie negates one held fact (`queries/person_q.py::lie_said_of`, same on main) and most held facts are "this person exists"; `heard_dead` reads the false value as a death. | How characters choose; Offices and succession | Yes, one choice: may a lie claim someone is dead? If yes, it should be rare and never told to the person himself. If no, lies lose most of their present volume. |
| K-2 | lateral, horizontal | premise, N, E | breaks play | Forging is the commonest thing anyone does, and nothing comes of it. A character spends day after day forging copies of two papers, naming one person after another, and keeps them all. | 15 saved runs: 12,524 forged papers, 5 ever handed to someone else, no paper ever thrown out as forged (no such event in any run), 6 cases opened whose filing mentions forgery. Live 2 seasons: 215 forged, 210 still held by the forger. One character: 48 forgeries from 2 originals naming 28 people, one a day. Why so often: it is something done alone taking one day (the five written pieces a season do not limit it), needs nobody present, cannot be refused, costs nothing, each paper-and-name pair counts as new, and every forgery is a new paper to copy (1,603 of 7,662 forgeries in seed 0 copied a forgery). Days, not any purpose, are the ceiling. | How characters choose; Petitions and courts; Time and turn order | Yes: (a) forging forms only when the forger has a use for it (someone to hand it to, a matter to file it in): rare and pointed; or (b) it stays free but is limited like other writing: less noise, still no purpose. |
| K-3 | vertical, lateral | premise, S | breaks play | You tell the person beside you something and more often than not they simply do not hear it. | Live season 1 seed 0: plain `tell` 31 heard, 42 not; 38 of the 42 hearers hold nothing from the teller. Saved runs: 1,422 of 3,115 tries lost the roll and 628 were refused; 789 done, 269 partial. Passing news is rolled like a contest the hearer resists. | Bonds; Orders | Yes: should plain telling need a roll? Without one, news travels and only belief is contested; with one, as now, the realm learns little. |
| K-4 | bottom-up | premise, R | weakens play | "Research: finding made" nearly always finds nothing. | Live 2 seasons seed 0: 54 successful researches, 3 added a fact the searcher did not have; 17 successful watches, 5 did; 2 examinations, 0. Research takes ten days. The success line is logged whether or not anything is there (`modules/fieldwork/find.py`; the verb row's `emits`). | Places; Courts | No: say "nothing found" when nothing is, and do not offer a search with nothing to find. (A search for hidden deeds must not reveal in advance that there are none; only the report changes.) |
| K-5 | lateral | premise, E | weakens play | People keep going to question someone who is not there. | Saved runs: interviews refused 872 of 1,049 (seed 0), 560 of 678, 798 of 922. Live 2 seasons: the refusals are for absence (`with:` / `clause:present`). Argument has the same fault (A-6). When the asked person is present it works: 10 of 12 asked went on to answer. Lead 9 of the brief, confirmed. | How characters choose | No. |
| K-6 | top-down | premise, R | weakens play | Nobody is ever questioned in custody, and "thread reading" does not exist in play. | `interrogate`: 0 offers in every run, because no arrest ever succeeds (auditor B's slice). `thread_read`: switched off (`data/fixtures.py: withheld_verbs`, same on main), 0 offers. | Courts | No new one: the project rule is that a switched-off action is justified or deleted. |
| K-7 | diagonal | E, S | small | A liar is never seen to be caught. | No event kind for a lie or a forgery exposed appears in any saved run. The code does lower a teller's credit with a hearer who has seen otherwise (`person_q.record`, `record_gain` 0.5), silently; not run by this audit. | Bonds | No. |

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding K-6 | holds: orders and decrees are learned by those present and by letter (`news.told`/`news.untold` in every run) | holds: one route for telling | finding K-6 | finding K-3 |
| bottom-up | finding K-4 | holds: reports to seat-holders happen (`tell` after ignored orders) | finding K-4 (success line with nothing in it) | finding K-4 | finding K-3 |
| vertical | finding K-3 | holds: telling carries a chain of who said it | finding K-3 | holds: asked persons answer (10 of 12) | finding K-3 |
| lateral | finding K-2, K-5 | finding K-2 (cutting forge would cost almost nothing now) | finding K-2, K-5 | finding K-2 | holds: claims from every other slice reach this one (7,778 cross-slice prompts, `by_slice.md`) |
| horizontal | finding K-1, K-2 | finding K-2 | finding K-1, K-2 | finding K-1 | finding K-2 (grows each season: 76 forgeries season 1, 288 season 7) |
| diagonal | finding K-1, K-7 | does not apply: no separate object to cut across level and subject | finding K-7 | holds in one place only: a forged paper is sometimes cited in a speech (70 speech results name a forged paper in seed 0: 27 moved the matter forward, 36 turned it, 7 held); no court or army outcome traced to one | finding K-7 |

### Extra question D: why is forging the most tried action, and does a forgery ever change anything?

Why: see K-2 (cheap, solitary, unrefusable, never repeats by the game's count, and feeds itself). Does it change
anything: almost never. 5 of 12,524 forged papers reached another person, none is recorded as thrown out. The one use
seen is the forger citing their own forgery while speaking to a matter; this audit did not show that any matter was
decided differently because of one.

## Slice 2: Argument and social contest

**Verdict: the premise holds as far as a contest being rolled between two people and something moving; then it breaks:
what moves is not the thing argued, more often than not it is the arguer who moves, and the other side rarely gets a
word.** Seen in seeded seasons with no hand in it, unless said.

| link | what was run | verdict |
|---|---|---|
| A1 argue is a contest | saved runs, 2-3 live seasons | holds: rolled against the hearer; 1,988 decided in seed 0 |
| A2 the result changes the hearer in the direction argued | the same function called with two different subjects; control with `argue` switched off | breaks: the subject is not read; a loss moves the arguer |
| A2b the hearer is left with the point | code (`witness.py::_argued_point`) | holds on reading; not run |
| A3 speak moves a matter | saved runs | holds: a matter is carried, advanced, held or turned; more often turned |
| A4 move | verb table | the word means travel here, not a motion |
| A5 the other side answers | every sitting of one live season | mostly not |

| # | direction | test | severity | what a player would see | evidence (commit 99fcb21e; `_eff_argue`, `_argued`, `_eff_speak` identical on origin/main cfdf0bdd) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| A-1 | lateral, diagonal | premise, E, R | breaks play | I argue that the market should change hands and I win. My listener becomes a somewhat different person in general (more like me); their view of the market is not what moved. Arguing for a thing and against it do the same. | `loop/effects_information.py::_argued` receives the subject and its note says it is "read by nobody"; called live with two different subjects it returns the same change. | How characters choose; Petitions | Yes: (a) winning changes the listener's stand on the thing argued (arguments matter to what happens); or (b) it stays a slow change of character, and then the name "argue" oversells it. |
| A-2 | bottom-up, horizontal | premise, R | breaks play | You argue, you lose, and you come away agreeing with your opponent more. That is what arguing mostly does. | Saved seed 0: 1,235 lost, 546 won, 207 held (62% lost). On a loss the arguer moves toward the hearer by the full step (`argue_backstep` 1.0). | How characters choose | Yes: (a) keep: rash arguing is self-defeating, so say so to the player before they try; (b) a loss leaves both where they were; (c) a smaller backward step. |
| A-3 | vertical | premise, R, S | weakens play | A speaks, B says nothing, it is over. | Every sitting of live season 1, seed 0: 141 of 172 had one exchange only. The scripted hearing (`battles.md` 3): 192 of 431 conversations one exchange, 382 of 431 ended because the turns ran out. | Petitions and courts | Yes: should the person argued with always get one reply? It costs playing time and makes a contest of it. |
| A-4 | horizontal | premise, N | weakens play | Over seasons people's outlooks drift together through talk. | Mean distance between characters' outlooks, seed 0: starts 0.448; after 3 seasons 0.418 with arguing, 0.450 with `argue` switched off (the control). Three seasons only; where it ends was not measured. | Bonds; How characters choose | Yes if unwanted: should talk converge the realm, or should some arguments drive people apart? |
| A-5 | horizontal | E, R | weakens play | The same person makes the same argument to the same listener again and again. | Saved runs: up to 32 times (seed 0), 9 (seed 1), 20 (seed 2); 2,264 arguments to 662 distinct listener-and-subject pairs in seed 0. | How characters choose | No: an argument already made to a person should not be offered again until something new is heard. |
| A-6 | lateral | premise, E | weakens play | Half of all attempts to argue are aimed at someone who is not there. | Saved seed 0: 2,085 of 4,109 refused. Live 3 seasons: every `argument.refused` (63 of 63) is the listener being elsewhere. Same fault as K-5. | How characters choose | No. |
| A-7 | vertical | R | small | Speaking up for your own matter turns it against you more often than it carries it. | Saved runs: `matter.turned` 159 of 319 (seed 0), 133 of 233, 142 of 306; turning it also bars the papers cited. Odds are the owner's to tune. | Petitions and courts | Yes (tuning): is speaking meant to be that risky? |
| A-8 | top-down | E | small | "Move" is grouped with talk but means walking somewhere, and over half the journeys tried are blocked. | `verb_table.yaml: move` writes `Person.under_way`; saved seed 0: `travel.blocked` 267 of 508. Cause not examined by this audit (Places slice). | Places | No. |

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding A-8 | holds: a sitting called by a seat is where matters are heard | holds: one contest rule serves talk, speech and hearing | finding A-7 | holds: a called sitting produces speeches (`speak` 903 tries) |
| bottom-up | finding A-2 | holds: talk is the main way outlooks move (control A-4) | finding A-1 | finding A-2 | finding A-1 (what is argued below does not reach what is decided) |
| vertical | finding A-3 | holds: speaking writes the case papers a bench reads | finding A-3 | finding A-3, A-7 | finding A-3 |
| lateral | finding A-1, A-6 | holds: a won argument leaves the point with the hearer, which telling then carries | finding A-6 | finding A-1 | holds: uttered words from the Bonds slice are what gets argued |
| horizontal | finding A-4, A-5 | finding A-4 | finding A-5 | finding A-4, A-5 | finding A-4 |
| diagonal | finding A-1 | does not apply: no separate object here | finding A-1 | finding A-1: no argument changed an office or a war in any run (`by_slice.md`, seen as "nothing observed") | finding A-1 |

## What was not done

- One seed (0) for every live probe and control; controls ran 3 seasons.
- Whether a matter was ever decided differently because of a forged paper or a particular speech was not traced.
- The hearer keeping the point of a won argument (A2b) and a liar losing credit (K-7) were read, not run.
- `tell`/`lie` odds were not stress-tested as a draw (that is `resolution-diagnostic`'s work).
