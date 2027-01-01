# NERS audit of Valoria as it plays, 31 December 2026

Code audited: `main` at `b000c7fd`. A judgment about the game as it stood that day; it sets no work, resolves nothing and should be deleted once the game has moved past it.

## Verdict

Valoria today is a detailed, repeatable world simulation with no playable game on top of it. All six subsystem slices fail the player half of Robust and fail Elegant. Judged as any of the seven genres, it does not yet meet the genre's minimum: a player cannot read the situation, cannot tell what a choice will do, and in several central places the choice does not change the result. Its excess is all in one direction: simulation depth that never reaches the player.

No graphical interface has been built (the Godot client is not scheduled). "What the player sees" below means four text surfaces: a transcript in which the computer picks for the seated person, a JSON line protocol, and two typed terminal modes (scenarios, and a hearing). They are developer instruments, judged here because they are how the game currently plays.

## What was shown to work

- The same seed gives the same world, and 24 seeds over four seasons broke none of eight consistency checks (`tools/m1_acceptance.py`, run today). The nine requirements read 3 met, 5 partial, 1 not met.
- Each person holds their own beliefs, with source, confidence and who told them. Choices are offered from what the person believes, not from the truth.
- The world acts unprompted: about 1,750 acts in a first season among some 120 persons.
- Succession works: with the king and a duchess killed at the start, both seats were claimed and filled that season.
- Appointments, revocations, parliamentary motions and court sittings all run.
- In the open field, numbers matter: half strength lost 10 of 10 battles, double strength won 9 of 10. Given a war, computer lords march and besiege.
- Duels happen on their own, and their agreed terms matter (fights to a yield or first blood did not kill).
- The JSON client runs days until something needs the player, and reports whether each pick ran, waited or was refused.
- One terminal mode (`headless --world hearing --play`) lets the player argue, press, present an exhibit, concede or rest inside a hearing, and those moves changed the verdict. The player was asked at only 2 of 14 seeds, and the main client does not offer it. This is the nearest thing here to courtroom play.
- The chronicle tool can print real names and, sometimes, a true chain of cause: a petition, then a case, then a judgment.

## The ten worst problems, worst first

1. **The player cannot read the game.** None of the 46 authored names appears in about 48,000 lines of transcript from two seats (the start-up list pairs codes with names; they never appear again). One sitting offers up to 1,190 choices as a warden-chief and 3,276 as king. News arrives as raw data rows (`field.lost = True`, `body.changed = True`). The transcript states no goal; the JSON client buries goal sentences in its data. There is no save or load on either command line, and a mistyped number ends the run.
2. **Choices often carry no consequence or cost.** In the ready-made hearing, what the player did before the sitting did not change the verdict at four seeds. Winning an argument moves the listener's values the same way whatever the subject (the point itself is passed on as hearsay). Duels and battles ask the player nothing in any client. Orders cost no budget: a player king issued 75 in one stretch; 42 were only offers, and most of the rest were refused or resisted.
3. **Nothing large happens on its own.** Two worlds over three seasons each produced no declaration of war, march, battle, death, seizure, riot or hunger. With nobody acting, 24 and 16 seasons produced no hunger. No town grows by births: the test for a year's grain in store is taken just before harvest, when barns are emptiest.
4. **Cause does not reach consequence.** Most written orders fail their roll when written and so never move the person named (57 of 89 in season 3, seed 0); those answered are obeyed more often than defied (71 to 59). In season 2 of one world, 11 heard cases were thrown away because the judge had not also filed a separate speech. The other world reached no ruling in three seasons. One arrest occurred in six world-seasons.
5. **War is stuck.** No ruler starts with a ground for war. Against walls, an attacker with three times the men stormed and lost 6 of 6, and 20 of 23 towns are fully walled. The other route, siege, needs only more men than the defenders; computer lords pressed four in a forced war and none succeeded in three seasons (a player siege with superior numbers was not tested). No town changed hands and no peace was made. Commander skill 0 against 10 made no difference (tested without standing orders or in-battle commands). A player has no army menu and no battle prompts.
6. **The information game is noise.** Most lies say a person or thing no longer exists (156 of 178 in one season), including to the person concerned. Lies and honest news were each believed about half the time, though they were about different things, so the two rates cannot be ranked. A hearer who knows better trusts the liar less afterwards and may act on it, but neither is shown to the player, and a spoken lie carries no public exposure, offence or penalty.
7. **Printed chances mislead or are absent.** Most of a king's first offer (322 of 346 rows) shows no chance. Where shown, success in the 25-60% range is mostly overstated; arguing is understated (22% printed, 31% came in). A fight's figure is the chance the opponent is hurt and leaves out your own death: in one probed pair it read 25% while the attacker died 58.5% of the time.
8. **There are almost no levers over the realm.** A ruler's grain gift is one unit, against a town's need of 200 a season. Only military buildings can be newly planned. There is no tax, law or price control, no marriage, and coin buys nothing beyond carriage and army keep; idle coin rose from 1,350 to 20,520.
9. **Whole areas a player would expect are missing from play.** Casting magic (threadwork) is not connected to the game loop, though two supernatural event cards and slow damage to sites do run. Attributes are fixed; skills rise by training, one point at a time. There is no character creation, loot, equipment screen or party. The squad-scale battle cannot occur, because its march is refused. The fourteen event cards offer no choice. There is no written dialogue.
10. **It is slow, and getting slower.** With little else running, one world's first three seasons took about 1, 2.7 and 4.5 minutes to compute. Stored beliefs added per season rose from about 45,000 to about 89,000. No world was run past a third season, so no full year was observed.

## NERS by subsystem

Necessary: would play be worse without it? Elegant: is it simple and predictable for what it gives (scored last)? Robust: real choices for the player, and drama without one. Smooth: do the parts connect, pause and hand off.

| slice | Necessary | Elegant | Robust, player | Robust, world | Smooth |
|---|---|---|---|---|---|
| Player seat and choice | partly | fail | fail | not scored | fail |
| Politics, offices, courts | holds for offices, orders, succession, courts | fail | fail | weak | fail: order, refusal, case, sentence, arrest breaks mostly at the ruling |
| War and battle | squad and command layers cost nothing to cut as wired | fail | fail | fail | fail |
| Economy and settlements | food holds narrowly; coin barely | fail | fail | fail | findings |
| Personal scale (duels, character, inquiry, magic) | magic and fighting traditions cost nothing to cut as wired | fail | fail | mostly holds | findings |
| Story and knowledge | per-person knowledge holds | fail | fail | weak | findings |

Elegant fails everywhere for one reason: large apparatus, little that a player can see or predict. The battle module is about 21,400 lines and the duel module about 6,200; what reaches the player is a result word, a health number, a death or one point of a skill.

## Against genre standards

Comparisons rest on general knowledge of the named games, not on research done for this audit.

"In excess" below covers two different things. Simulation the player never chooses in (hearsay, battle cells, weapon physics, food moving between stores) costs code and computing time, and does not by itself make the game harder to play. The excess the player does meet is the set of actions and choices: 76 actions in the code, and one sitting of up to 3,276 rows.

### Grand strategy (Crusader Kings III, Europa Universalis IV, Victoria 3): not met
- **Lacking:** a map; names and portraits; a ledger of money, armies, holdings and relations; a diplomacy screen; marriage and dynasty moves; tax and law; armies that move and can be intercepted; war goals, war score and a peace screen; occupation turning into ownership; rival powers with visible aims; outside realms that act; alerts that rank what matters.
- **In excess:** per-person hearsay for about 120 people; a full battle and duel simulation under a strategy layer. Neither earns its cost until shown.

### Strategy (Civilization, Total War): not met
- **Lacking:** explained aims (scenario and personal wins exist but are not shown to the player; the realm victory is labelled "drawn"); visible progress; turns that take seconds; opponents with intent; treaties with clear effects; a battle you can watch or command; conquest as the result of winning.
- **In excess:** battle cells, facing, fatigue and delayed obedience for battles the player only reads about.

### City builder (Frostpunk, Against the Storm, Banished): not met, and furthest off
- **Lacking:** placing buildings; assigning workers; production chains; a town panel with people, stock and need; costs in goods or labour; rationing or laws; a mounting threat; visible growth and collapse. Towns appear as codes, and cannot grow.
- **In excess:** food moving up a ladder from household to realm, shared by proportion; a tithe split by creed. Invisible while nothing is ever short. Naming the cause of a hunger is better than the genre, and unused.

### Tactical RPG (Fire Emblem, XCOM, Final Fantasy Tactics, Battle Brothers): not met
- **Lacking:** the tactical layer as a whole: map, positions, turns, targets, roster, abilities, classes, levels, gear, a forecast for both sides, named injuries, choices during a fight.
- **In excess:** weapon physics, armour against damage type, reach and measure far deeper than Battle Brothers, none of it chosen or seen. Terms of yield and withdrawal are a good, unusual idea.

### RPG (Disco Elysium, Baldur's Gate 3): not met
- **Lacking:** character creation and visible growth; a readable sheet; checks that show which skill, dice and modifiers; written dialogue with choices; narrated results; companions; inventory; magic to cast; a quest log; save and reload.
- **In excess:** every person has the same attributes, body and rules as the player. This is rare and earns its cost for a living world.

### Political simulation (Suzerain, Democracy, Crusader Kings' court play): not met, though the material is closest here
- **Lacking:** a short list of decisions with stated stakes; authored dilemmas; a budget; faction demands and approval in the player's view; feedback on what a decree did; defiance that builds visibly toward revolt.
- **In excess:** thousands of near-identical choices; agreements drawn over whatever matter is in reach (a king leasing out "resist Altonia", a king swearing service to his daughter's seat). The demand, wait, petition and declare procedure before war, and multi-judge hearings with exhibits, are richer than usual; both earn their cost only once they conclude and are told in words.

### Visual novel and investigation (Ace Attorney, Pentiment): not met
- **Lacking:** prose scenes; speakers with distinct voices; spoken lines; presenting evidence and turning a verdict in the main client (one terminal mode does both, rarely); a truth to pin down; the opening premise (the game draws a tension and a grievance, then never states them).
- **In excess:** beliefs with sources, confidence and garbled retelling go well past the genre and would be a real strength if readable. 319 authored sentence templates sit behind a developer tool the player never sees.

## What this means, read across the genres

The design asks for all seven at once. Today the breadth is in the simulation and the depth does not reach the seat, so no one genre is carried. The gap nearest to closing is presentation of what already exists (names, sentences, the chronicle's telling, a short ranked list), since that code is partly written and not connected. The gaps that presentation cannot close are in play itself: choices that do not alter outcomes, a world where nothing large happens, and orders and courts that do not conclude. The hearing's in-room mode is the other piece that already works and is not connected to the main client.

## Limits of this audit

- Whole-realm runs are two seeds, three seasons. Nothing here speaks to a long game.
- Timings come from one four-core container and one world; runs made while other audit jobs shared the machine read up to four times slower and are not quoted.
- The ready-made battle was tested at one seed. In-battle commands and standing orders against walls were not tried.
- The workplan already has cards aimed at several of these problems. I did not check which have landed or whether they would fix what is described here.
- Six reviewers each took one slice and one critic then attacked the draft; their notes are not kept. Figures for lies, hearing verdicts, battles, duels and idle economy come from their probe runs.
- No player was watched playing. "Cannot read" and "cannot predict" are judgments from the output, not from testing with people.

## What would overturn the verdict

A player sitting at either client who can, without reading code, name who they are dealing with, say what they are trying to do, pick from a list they can read, and point to something that changed because they picked it. None of the four was observed.
