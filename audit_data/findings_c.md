# Audit C — "Orders, obedience, loyalty, unrest" and "Bonds, pledges, peace and factions"

Audit only; no game code changed. Code audited: snapshot 99fcb21e. Data: the saved runs (seeds 0 to 3 and the stress runs) plus small forced
worlds of my own (seed 0, 1 to 3 seasons). Status: premise check done; NERS review to follow.

## Short answer to the extra point C

**Why is no peace ever made?** The first step fails: nobody ever chooses to offer one. A seat that may draft a pledge is shown every kind
(homage, farm, tribute, wardship, capitulation, peace, peace by letter) for the same person and the same subject, all scoring exactly the same, and
the tie is broken by the order of the list, where homage comes first. One season of seed 0: 781 peace offers and 781 peace letters were on
people's lists; in 6,329 of 6,329 groups the scores were equal and homage was ranked first. Saved run seed 0: 987 pledges offered, 987 homage.
The later steps work when done by hand (`tests/test_peace.py`, 11 passed, including "a war ends when both heads have accepted and released").
Two further things stand in the way (B3, B4 below).

**Why do almost all offers of a tie fail?** Mostly the offer should never have been on the list: the other person is not there, or is a guard
company rather than a person (table B5).

## Orders, obedience, loyalty, unrest

**Premise:** someone with authority tells someone under them to do a thing; that person learns of it and obeys or refuses; obeying gets the
thing done and refusing has consequences; the wronged grumble, plot or riot, and unrest can change who rules.

**Verdict: fails from the second half on.** Orders travel, arrive and are answered. But an order can say nothing except "go there", obeying a
decree does nothing anyone can see, plots never turn into a deed, and riots change nothing about who rules.

| slice | direction | test | severity | what a player would see | evidence (all seen on 99fcb21e) | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| O1 Orders | top-down | premise, R | breaks play | A ruler cannot order anyone to send grain, mend, attend or muster. A decree's "terms" are a faction's name or a stray sentence; obeying it performs nothing. The only order with content is "go to this place", and nothing happens on arrival. | `issue` writes only the paper; `comply` writes only the journey and a duty-to-the-seat (`loop/effects_migration.py:208-261`). `order_kinds.yaml` lists five deeds; only `send_grain` is read, and only as an errand (`decision/options.py:84`). Seed 0 decree subjects: "Church Of Solmund" 26, "Restoration Movement" 22, "Valorsmark" 22, "Yrsa Vossen tenure.opened 1" 17. | Food, War, Places | no |
| O2 Orders | top-down | premise, S | weakens play | Of the kinds of order a seat can write (charter, land grant, march, staple, immunity, commission) none is ever written; every decree is the blank one. | Same tie as B1: seeds 0, 1, 2: 689 decrees, all with no form; 692 of 692 groups tied with "blank" first. Lines: `decision/choose.py` sampling order, `decision/options.py:2268-2296`; same on main and wave 3. | Offices, Bonds | no (a plain fault) |
| O3 Plots | bottom-up, diagonal | premise, R | breaks play | People plot, and then only talk. A plot never ends in a blow, a seizure, a dismissal or an uprising. | Seeds 0 to 2: plots on 12, 13, 16 targets; plotters' later acts on the target are tell, lie, utter, tie, interview, train, tend, forgive; hostile: 9 challenges (seed 1), none elsewhere. `_eff_conspire` writes a belief and two pledges only (`loop/effects_information.py:2050-2092`). | Combat, Courts, Offices | yes: should a ripe plot unlock a deed (more backers, better odds, a named day) or stay a matter for the courts? |
| O4 Plots | horizontal | R, E | weakens play | The same invitation is made again and again to someone already in the plot. | Of 466 refused invitations where every listed condition held (seeds 0 to 2): 295 invitee already in, 139 plotter already plotting against someone else. | — | no |
| O5 Plots, orders | top-down | premise, S | weakens play | Choices that cannot succeed are offered and taken: inviting a guard company into a plot; ordering someone the seat does not command. | `plot.refused` with "not a single person" 652 (seeds 0 to 2); `issue.refused` "does not command" among 223 of 833 decrees refused. | Offices | no |
| O6 Unrest | bottom-up, vertical | premise, R | breaks play | A riot, if it comes off, damages a building in the rioters' own town or does nothing; if it fails the rioters are hurt. No ruler loses a town, a seat or standing. | `_eff_riot` writes building condition or the rioter's body (`loop/effects_economy.py:189-222`). Seeds 0 to 2: 154 put down, 23 made of which 15 changed nothing (Partial). Only further reading: a town with signs of unrest puts its governor before the townsman as someone to act on (`queries/world_q.py:8840-8860`). | Food, Offices, Places | yes: what should a successful riot take from the ruler? Without an answer unrest is scenery. |
| O7 Unrest | diagonal | R | weakens play | Give everyone six grievances against the King: no rising, no extra plot, no trial. | stress.md, GrievanceFlood: plots laid 21 vs 18, riots 0 vs 0, wars 4 vs 4. | Knowledge, Courts | no |
| O8 Loyalty | horizontal | premise, R | weakens play | Loyalty is fixed at the start: it colours how someone leans, but nothing a ruler does raises or lowers "loyalty" as such, and nobody ever changes sides. | Loyalty rows are written only at world build (`boot/realm.py:1644-1660, 2247-2261`); later stance writers are grudges and warmth toward persons. No faction gained a member in any run (B6). | Factions | no |
| O9 Obedience | vertical | S, E | weakens play | More than half the time someone who means to obey fails to; someone who means to refuse fails more often than not. | Long runs: `compliance.failed` 544 vs given 399; `defiance.failed` 176 vs withheld 124. Ruled as a draw, marked an assumption for Jordan (`verb_table.yaml`, comply `governing_note`). | Dice | yes: is failing to set out, or failing to say no, what you want a roll to mean? |

**Holds:** an order is learnt only after the road days (premises.md P12); obey, defer, withhold and ignore all occur (P14); a person obeying a
"go there" order really travels (`travel.ordered` 121, `travel.moved` 118); a ruler turns to dismiss someone who defied more often than someone
who obeyed (revocations per pair later in the run 2.7 against 1.0, seeds 0 to 2; not a controlled test).

## Bonds, pledges, peace and factions

**Premise:** people befriend and promise one another, pledge to causes, hire followers and forgive; factions are made of those pledges; a war
can be ended by a peace its sides agree to; these ties change what people do to one another.

**Verdict: fails.** Pledging, leaving and forgiving work. Peace is never chosen, factions can be left but never joined, and nearly every offer
of friendship or service is aimed at someone who cannot accept it.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| B1 Peace | all | premise, N, S | breaks play | No war is ever ended by agreement; no tribute, farm, wardship or surrender terms are ever offered. Only homage. | See "Short answer" above. My runs: `p1` and `p5` (one season, seed 0); saved runs 987 of 987. The sort is `keyed.append((-(score/tau+g), verb, subject, -g2, c))`, identical on main:1013 and wave 3:1013; the form is in neither key. | War, Offices, Orders | no (a plain fault) |
| B2 Pledges | lateral | premise, E | weakens play | "Homage" is offered on the terms of a war, so doing homage and joining a war are one act. | Seed 0: 51 homage offers whose terms are "the war declared by …". | War | no |
| B3 Peace | vertical | R | weakens play | When a peace is forced onto people's lists, it goes to their own side or bystanders; no offer to the other side's war leader was formed. | Forced runs (`p2`, `p4`): 2 seasons, rows to a member of a warring faction: 3 pairs, none to a pledged enemy; e.g. a spymaster offering a peace on a Church–Guilds war to a third person. Short runs: a longer one might form more. | War, Knowledge | no |
| B4 Peace | horizontal | E | small | Accepting a peace only withdraws the accepter; the war goes on until the offerer separately gives up their own pledge. | `_eff_commit`'s peace branch; `tests/test_peace.py::test_a_war_ends_when_both_heads_have_accepted_and_released`. | War | yes: should an accepted peace end the war for both, or is two steps intended? |
| B5 Ties | lateral | premise, E, S | breaks play | Offers of friendship, service and conspiracy mostly go to people who are not in the room or to a company of guards, and are refused. | Seeds 0 to 2 refusals: tie, partner absent 741; tie, already tied 64; retain, partner absent 57, a company 55; conspire, a company 652, absent 156. Long runs: tie 45 done of 1,533, retain 2 of 180. | Offices, Places | no |
| B6 Factions | horizontal, bottom-up | premise, R | breaks play | Factions only shrink. People leave; nobody ever joins one. | 0 joins across all 15 saved runs; seed 0 pledged members 43 to 29 over 16 seasons (Church 7 to 2, Crown 11 to 8). Joining needs an "admission" sentence that a head seat has pledged to (`queries/world_q.py:3252-3286`, same on main and wave 3); no run made one. `commit` to a faction refused "not admitted". | War, Offices, Loyalty | yes if the admission step is meant to stay: who proposes a new member, and why would they? |
| B7 Ties | horizontal | N | weakens play | "Knot" (the deepest bond) does not exist in play. | Never offered; forced, it raises "not specified" (premises.md P4). | — | yes: build it or cut it |

**Holds:** forgiving works and rewrites how the forgiver regards the other (28 moved in seed 0, failures are ruled draws); leaving a pledge
always works and is witnessed; a word given twice is refused; the peace mechanism itself, by hand, ends a war.

## Leads from the other session that fall here

- 8, "no agreement was ever joined": for peace, confirmed and explained (B1). Homage and other words are accepted (`commitment.made` 910), so
  the wider claim is wrong on this snapshot.
- 9 is about visits; the same pattern shows for ties, service and plots (B5).
