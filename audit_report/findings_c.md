# Audit C — "Orders, obedience, loyalty, unrest" and "Bonds, pledges, peace and factions"

Audit only; no game code changed. Code audited: snapshot 99fcb21e. Data: the saved runs (seeds 0 to 3 and the stress runs) plus small forced
worlds of my own (seed 0, 1 to 3 seasons). Status: complete. One NERS review (a separate reader) scored both slices and tried to break each finding;
its corrections are applied below. Findings C1 to C9 are its own observations, which I have not rechecked.

## Short answer to the extra point C

**Why is no peace ever made?** The first step fails for computer-played people: nobody ever chooses to offer one. A seat that may draft a
pledge is shown every kind (homage, farm, tribute, wardship, capitulation, peace, peace by letter) for the same person and the same subject,
all scoring exactly the same, and the tie is broken by the order of the list, where homage comes first. In 6,329 of 6,329 groups the scores were
equal and homage was ranked first; all 3,666 pledges offered in ten saved runs are homage. A player can offer a peace: steered by hand on both
sides, the King's peace letter was accepted and the war ended. Behind the first step stand three more: a computer-played enemy held two offers,
kept marching and never accepted (one seed, nine seasons); whoever starts a war is mostly not shown a peace for it (C1); and an attacked leader
who never pledged to the war can accept nothing (C2).

**Why do almost all offers of a tie fail?** Mostly the offer should never have been on the list: the other person is not there, or is a guard
company rather than a person (table B5).

## Orders, obedience, loyalty, unrest

**Premise:** someone with authority tells someone under them to do a thing; that person learns of it and obeys or refuses; obeying gets the
thing done and refusing has consequences; the wronged grumble, plot or riot, and unrest can change who rules.

**Verdict: fails from the second half on.** Orders travel, arrive and are answered. But an order can say nothing except "go there", obeying a
decree does nothing anyone can see, plots never turn into a deed, and riots change nothing about who rules.

| slice | direction | test | severity | what a player would see | evidence (all seen on 99fcb21e) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| O1 Orders | top-down | premise, R | breaks play | Obeying a decree performs nothing. A travel order can carry "send grain", but that is not written on the order's paper and seldom leads to grain moving. No order to mend, attend or muster is ever given. | A decree writes only the paper; obeying writes only the journey and a duty to the seat (`loop/effects_migration.py:208-261`). 92 of 211 travel orders carry "send grain" (seeds 0-2); seeds 0-3: 98 grain orders, 60 travelled, 10 then moved goods (`loop/effects_governance.py:49-64`). Decree subjects are a faction's name or a stray sentence. | Food, War, Places | no |
| O2 Orders | top-down | premise, S | weakens play | Of the kinds of order a seat can write (charter, land grant, march, staple, immunity, commission) none is ever written; every decree is the blank one. | Same tie as B1: all 1,808 decrees in ten runs are blank; 692 of 692 groups tied, blank first. `decision/choose.py` sampling order, `decision/options.py:2268-2296`; same on main and wave 3. | Offices, Bonds | no (a plain fault) |
| O3 Plots | bottom-up, diagonal | premise, R | breaks play | A plot does not make anyone more hostile: it is talk, and ends in nothing of its own. | Plotters' hostile acts on the target: 24 in 403 pair-seasons before joining, 22 in 1,116 after (no control). Some do challenge the target after joining (10, 7, 7 times). The plot writes a belief and two pledges only (`loop/effects_information.py:2050-2092`). | Combat, Courts, Offices | yes: should a ripe plot unlock a deed (more backers, better odds, a named day) or stay a matter for the courts? |
| O4 Plots | horizontal | R, E | weakens play | The same invitation is made again and again to someone already in the plot. | Of 466 refused invitations where every listed condition held (seeds 0 to 2): 295 invitee already in, 139 plotter already plotting against someone else. | — | no |
| O5 Plots, orders | top-down | premise, S | weakens play | Choices that cannot succeed are offered and taken: inviting a guard company into a plot; ordering someone the seat does not command. | `plot.refused` with "not a single person" 652 (seeds 0 to 2); `issue.refused` "does not command" among 223 of 833 decrees refused. | Offices | no |
| O6 Unrest | bottom-up, vertical | premise, R | breaks play | A riot, if it comes off, damages a building in the rioters' own town or does nothing; if it fails the rioters are hurt. No ruler loses a town, a seat or standing. | `loop/effects_economy.py:189-222`. Seeds 0-2: 154 put down, 23 made of which 15 changed nothing. Only 4 acts were prompted by a riot. A town changed holder in 2 of 110 town-seasons with a riot, 15 of 1,027 without. | Food, Offices, Places | yes: what should a successful riot take from the ruler? Without an answer unrest is scenery. |
| O7 Unrest | diagonal | R | weakens play | Give everyone six grievances against the King: petitions and attempted trials pour in, every trial is refused as not allowed, and nothing rises. | stress.md, GrievanceFlood: petitions 135 vs 2; attempts to try the King 13 vs 4, all 13 refused; plots 21 vs 18; riots 0 vs 0. | Knowledge, Courts | no |
| O8 Loyalty | horizontal | premise, R | weakens play | Loyalty to a creed is fixed at the start. Sworn service does move, and a few leave their faction, but no ruler's deed raises or lowers loyalty as such. | Creed loyalty is written only at world build (`boot/realm.py:1644-1660, 2247-2261`). 80 oaths taken and 177 lapsed in the saved runs; one churchman left the Church for a new party (seed 0). | Factions | no |
| O9 Obedience | vertical | S, E | weakens play | A single try to obey fails more often than it succeeds; so does a try to refuse. People retry, so most orders are answered in the end. | Tries: obey failed 544, succeeded 399; refuse failed 176, succeeded 124. By order (746): 399 obeyed, 124 refused, 223 neither. The roll is marked an assumption for Jordan (`verb_table.yaml`). | Dice | yes: is failing to set out, or failing to say no, what you want a roll to mean? |
| C5 Orders | vertical, top-down | E, S | weakens play | "Your decree was ignored" appears the day you write it, before anyone has read it, and the person often then obeys. | It is the writer's own failed roll (`verb_table.yaml:1230`). 249 of 249 dated the writing day; 137 (55%) later obeyed, against 71 of 151 (47%) that "took". Real silence: 2 of 569 orders. | Knowledge | no |

**Holds:** an order is learnt only after the road days (premises.md P12); obey, defer and withhold all occur (P14; "ignored" is not what it says, C5); 567 of 569 orders were answered; a person obeying a
"go there" order really travels (`travel.ordered` 121, `travel.moved` 118); a ruler turns to dismiss someone who defied more often than someone
who obeyed (revocations per pair later in the run 2.7 against 1.0, seeds 0 to 2; not a controlled test).

## Bonds, pledges, peace and factions

**Premise:** people befriend and promise one another, pledge to causes, hire followers and forgive; factions are made of those pledges; a war
can be ended by a peace its sides agree to; these ties change what people do to one another.

**Verdict: fails.** Pledging, leaving and forgiving work. Computer-played people never choose a peace, the built factions can be left but never
joined, agreements do not reach the person they would bind, and most offers of friendship or service are aimed at someone who cannot accept.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| B1 Peace and accord | all | premise, N, S | breaks play | Computer-played rulers never offer peace, tribute, farm, wardship, surrender terms or the accord (the ruled way the game ends). Only homage. A player can. | 6,329 of 6,329 tied, homage first; 3,666 of 3,666 offers in ten runs are homage. Steered by hand: peace accepted in season 4, accord in force in season 2. The form of agreement is in neither sort key (`decision/choose.py`, same line on main and wave 3). | War, Offices, Orders, Ending | no (a plain fault) |
| B2 Homage | lateral | premise, E | weakens play | "Homage" on the terms of a war is the way to call in an ally, and it never completes: the paper is not handed over. | 51 such offers in seed 0; 0 of 21 handed over in the reviewer's count (`queries/world_q.py`, side_in). | War | no |
| B4 Peace | horizontal | E | weakens play | Accepting a peace only withdraws the accepter; the war goes on until the offerer separately gives up their own pledge. See C2. | The peace branch of pledging (`loop/effects_information.py:2143-2147`); `tests/test_peace.py`. | War | yes: see C2 |
| B5 Ties | lateral | premise, E, S | breaks play | Offers of friendship, service and conspiracy mostly go to people who are not there or to a company of guards, and are refused; the same ones are repeated. | Seeds 0-2 refusals: tie, partner absent 741 (718 already elsewhere at season start; 256 repeats, up to 20 by one person to one partner); already tied 64; service, absent 57, a company 55; plot, a company 652, absent 156. Tie 45 done of 1,533; service 2 of 180. | Offices, Places | no |
| B6 Factions | horizontal, bottom-up | premise, R | breaks play | The built factions only shrink. People do found new parties (11, winning 4 pledges), but nobody joins an old one. | 0 joins across the saved runs; seed 0 pledged members 43 to 29 over 16 seasons (of 27 lost in the reviewer's count, 8 died and 19 left). Why: C4. | War, Offices, Loyalty | see C4 |
| B7 Ties | horizontal | N | weakens play | "Knot" (the deepest bond) does not exist in play. | Never offered; forced, it raises "not specified" (premises.md P4). Already with the owner (workplan v17 part 3, section 7). | - | already asked |
| C1 Peace | vertical | premise, S | weakens play | Whoever starts a war is not shown a peace for it, only "give up the war". | Seeds 0-2: 0 of 10 declarers shown one in season 1, 1 of 10 by season 2. People do not count their own acts as news (`queries/world_q.py:7367`). The Löwenritter's Grand Master declares wars but has no right to write at all (`offices.yaml:610`). | War | no |
| C2 Peace | vertical | R | weakens play | If the attacker offers peace and the attacked leader accepts, nothing happens; and an accepted peace binds nobody afterwards. | Accepting only withdraws your own war pledge. No attacked head pledged to any war in seeds 0-3, so the game answers "refused". | War | yes: should acceptance end the war for both and bar new attacks for a time? If not, a peace can be broken the next day. |
| C3 Homage | top-down, horizontal | premise, N | breaks play | Rulers do homage business all season and nobody ever owes anything. | Seeds 0-2: 674 offered, 1 paper handed over, 38 ever accepted. Seed 2 after two seasons: 54 papers, 0 in force. Steered King: handing over was never offered in 5 seasons. | Offices | no |
| C4 Joining | bottom-up | premise, R | breaks play | "Pledge to the Church" is offered to outsiders and always fails, for a player too. | 0 of 1,913 such lines could succeed; 487 tries, 0 successes. The admitting sentence cannot be formed (`decision/options.py:921`); heads' 153 creed offers to outsiders were all void. | Offices, War | already asked (v17, "who admits a joiner") |
| C6 Pledges | bottom-up, diagonal | premise, E | weakens play | People pledge themselves to pieces of news, not causes. Outsiders pledge to wars and count for neither side. | Seeds 0-2: 631 of 848 pledges are to plain reports, 15 to a goal. Seeds 0-3: 126 of 156 war pledges by members of neither side. | War, Argument | yes: may one pledge to a report? If not, pledges fall by three quarters but mean something. |
| C7 Friendship | lateral | N, R | weakens play | A friend is treated like anyone else. | A friendship is read once, for how far you believe what the friend tells you (`queries/person_q.py:3928`). Share of lies in what is told: 45% to friends, 45% to others (no control). | Knowledge | yes: what should a friend do or refuse to do? |
| C8 Agreements | top-down | E | weakens play | A ruler's list of choices is swamped by near-identical agreement lines. | 2,560 lines per decision where offered; 42% of all lines in the game. | Player seat | no |
| C9 Parties | bottom-up | S | small | The founder of a party does not belong to it. | 11 founders: 0 pledged, 0 tried. | Factions | no |

**Holds:** peace offers to an enemy leader do form (King to Lisbeth Ehrenwall, seed 0; King to Vaynard, seed 1; an earlier finding here saying
otherwise was wrong and is withdrawn). Forgiving works and rewrites how the forgiver regards the other (28 moved in seed 0, failures are ruled draws); leaving a pledge
always works and is witnessed; a word given twice is refused; the peace mechanism itself, by hand, ends a war.

## Leads from the other session that fall here

- 8, "no agreement was ever joined": for peace and accord, confirmed and explained (B1). Plain pledges are accepted often; homage rarely (C3).
- 9 is about visits; the same pattern shows for ties, service and plots (B5).

## Coverage

### Orders, obedience, loyalty, unrest

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding O1 | holds: cut the travel order and no ruler can send a named person anywhere | finding C5 | finding O2 | holds: an order is read only after the road days |
| bottom-up | finding O6 | holds: riot is a town's own answer to hunger | holds: emptied stores gave 92 riot tries | finding O6 | finding O7 |
| vertical | holds: 567 of 569 orders answered | holds: cut the answer and nobody could refuse | finding O9 | holds: refusers face 0.62 dismissal attempts per pair-season, obeyers 0.08 (11 and 50 pairs, no control) | finding C5 |
| lateral | holds: 1,610 acts elsewhere set off from here | holds: most of those are reports or lies about orders | finding O5 | finding O3 | finding O1 |
| horizontal | finding O4 | finding O8 | finding O4 | finding O3 | holds: sworn duties lapse, they do not pile up |
| diagonal | finding O3 | finding O3 | finding O7 | finding O7 | holds: hunger reaches unrest (14 riots made with stores emptied, 0 in the control) |

### Bonds, pledges, peace and factions

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding C3 | finding C3 | finding C8 | finding B1 | finding C3 |
| bottom-up | finding C4 | holds: cut pledging and no war or party can exist | finding C6 | holds, narrowly: 11 parties founded from below, 4 pledges won | finding C9 |
| vertical | finding C1 | holds: peace is the attacked side's only way to ask for an end; worked by hand | finding B4 | finding C2 | finding C1 |
| lateral | finding C7 | finding C7 | finding B5 | finding C7 | finding B2 |
| horizontal | finding B6 | holds: after forgiving, hostile acts fall from 0.59 to 0.29 per pair-season (no control) | finding B5 | finding B1 | holds: leaving a pledge works and marks the leaver |
| diagonal | finding C6 | finding B7 | finding C6 | finding C6 | holds: one letter between two men ended a war (steered run) |

## NERS scores

| | Orders, obedience, loyalty, unrest | Bonds, pledges, peace and factions |
|---|---|---|
| Necessary | narrowed: travel orders and answering are needed; little dies if decrees are cut; cutting plots removes only a crime for the courts | narrowed: pledging, leaving, forgiving, peace and accord are needed; homage as played could be cut; "knot" does not exist |
| Robust | fails: orders have one kind of content, plots and riots have no outcome | fails: one kind of agreement is always chosen, and joining is impossible |
| Smooth | mixed: road days and answers work; "ignored" contradicts what follows | fails: papers do not reach the person they would bind |
| Elegant | fails: the player cannot foresee the result, because the message is false and the outcome absent | fails: seven kinds of agreement score the same, and the one chosen does nothing |

Smallest repairs, worst first: break ties between kinds by chance; let an agreement reach its addressee as a peace letter does; let a head's
offer of the creed count as the admission (subject to the pending answer on who admits a joiner). Whether breaking the tie by chance would make
computer-played rulers make peace is not tested.

## Counts and what was not checked

Findings: 8 break play, 15 weaken play, 1 small.

Not checked: peace with computer-played people on both sides beyond one pair, one seed, nine seasons; whether the steered accord goes on to
complete the ending; what farm, tribute, wardship or surrender terms do once accepted; why Vaynard was never shown a peace in Altonia's war on
him (seed 0); the before-and-after figures for forgiving, friendship, plotting and dismissal have no control run; the six world-start "tension"
cards were read, not run; the data's war and hunger figures were taken as given.
