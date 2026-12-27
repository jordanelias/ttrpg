# Proposals written since 22 December 2026

Collected on 26 December 2026 against `main` at `303638db5`. **How status was judged:** from each document's status
line, the ledger, merged pull-request titles and the coordination records; a few items were opened in the code, and
those say "read". "Built" from a pull-request title is not proof that the behaviour happens in play; `issues.md` records
what was checked. Paths under `proposals/` are on `main` unless a branch is named.

## 0. Strife and decks: ruled in, v19 must build it

Jordan, 26 December 2026: "use the strife research and event decks in workplan v19". Everything in this section has
that status.

### The content prepared for v19

`open_rulings/content/` on `claude/open-rulings-1798319027` at `67a783aba`: `01_strife.md` (what sets strife off, its
forms and endings), `02_cards.md` (the cards, with their text), `03_machinery.md` (the additions they need),
`04_check.md` (the author's one attack on the three) and `openers.yaml` (the seven new quarrels as data; its sentences
are placeholders, and the ones in `02_cards.md` replace them). Read `03_machinery.md` first for the order of building.

**Nothing in it is built.** Its author loaded the seven quarrels with the present loader, ran one season of world 0
(one seed) with six of them, and ran the card draw alone. No play card, prompt or petition in it has been run.

**The cards.** Seventeen new, thirty with the thirteen live:

- Seven old quarrels, of which a world may open with one: the toll at the ford; grain in the short year; the family
  from Skogheim; the Church's boundary; the jarl who was passed over; whose walls; shut out of the Guild.
- Ten that fall in play: hard winter; the river is up; the river takes the low fields; fever on the road; the same
  crack in two places; the crop that comes up wrong; the road that took too long; the Emperor asks for the Prince's
  schooling; the envoy is told to win a duke; the ship from Schoenland is late.
- No card starts strife in play: quarrels between the peninsula's own people are planted only at the start
  (ED-WR-0077). `02_cards.md` section 7 gives a reason for every older card left out.

**Load order, in the author's words and figures.**

| | addition | what it does | needed by | waits on |
|---|---|---|---|---|
| 1 | OLD QUARRELS | seven data rows and one line so three of them plant ill will | the opening cards | nothing |
| 2 | DRAW | choose the card, then its place; a fallen card rests five seasons | every card in play | nothing |
| 3 | ANY SITE and CONDITIONS | storm-like harm on fields; three new conditions | low fields, wrong crop, fever, hard winter | 2; the storm half of B1; B5 before the two food cards |
| 4 | ROADS | a card can lengthen journeys for a season | hard winter, river is up, road that took too long | 2 |
| 5 | PAPER | a card can put a sealed instruction in an office-holder's hands | the two envoy cards | 3 (same file) |
| 6 | LANDINGS | a card can halve one harbour's intake for a season | late ship | 3; B5 |
| 7 | TWO PLACES and INSTRUCTED | the two prompts of OCC-1 | torn-ground and envoy cards | SPR-1; 5 |
| 8 | ASKS | a petition carries one to three concrete asks | the old quarrels; hunger petitions | B4, which is its first third |
| 9 | REFUSAL | a town or garrison refused may stop answering its lord | strife without a fight | B2; 8 |
| 10 | BROKEN GRANT | people can act on a promise taken back | endings that start the next quarrel | 8 |
| 11 | LAST STRAW | an unanswered wrong and a fresh event prompt somebody to act | all strife | 8 |
| 12 | SPOKEN OF | the person talked about is prompted | rumour, feuds | nothing |
| 13 | SOLDIERS' TERM | a body long under arms and away from home may ask to go back | mutiny in play | 8; 9 |
| 14 | SPEAKER, as adjusted | a town may ask to elect its mayor, and its lord may grant it; no town takes one | towns governing themselves | 8; 9; C4 |
| - | PAY | soldiers are owed something | arrears in play | **not in v19**: no coin is in play |

- Items 1 to 7 are the deck; 8 to 13 are the middle of strife, which the author rates as mattering more to play. If
  only four are built: DRAW, ROADS, ASKS, REFUSAL.
- Load the quarrels *family from Skogheim* and *whose walls* at once and the other five with ASKS.
- Load none of the food cards before B1 and B5; hold *late ship* for B5.
- Side by side: data (1), deck (2, 3, 5, 6), roads (4), petitions (B4, 8, B2, 9 in that order), prompts (7, 12, then
  10, 11, 13). `world_q.py` and `rosters.yaml` are shared by three of these. Give the storm part of B1 and item 3 to
  one builder.
- Each addition is to be judged against the same world and seed with only its row removed.
- SPEAKER is settled (next heading): a mayor may be asked for, never taken.

#### As adjusted by the critic (these govern over the content files)

- **Refusal is slower than riot.** A refusal shuts the same three doors as a won riot, but a province is lost at once
  only by won riots; by refusal, only when all its towns have refused for two full seasons unanswered. A refusal is
  offered beside carrying the plea higher or letting it lie, and passes the same check as before (J-6).
- **One rule for how a rising ends:** it ends when the ask that answers its cause is granted; the other asks stay open
  as complaints. For hunger that first ask is B4's one remedy. A petition carries only asks its reader can grant.
- **A mayor may be asked for, never taken.** "Let us elect our mayor" is one of the asks a lord may grant, with C4
  supplying the person. No town raises its own ruler on its own word (canon GD-3 sets when land nobody holds makes one).
- **Strike the rule that a quarrel never ends by a clock:** Jordan overruled it on 7 December (J-2).
- **Causes other than hunger** can raise a refusal; only hunger raises a riot. ED-WR-0024's "gathering by petition and
  riot" over other wrongs is replaced by refusal, and the new ledger row should say so.

**What it depends on** (the decisions are in `rulings.md` section 7: decided and challenged, with corrections; none built).

| | what it is | what here rests on it |
|---|---|---|
| B1 | worked land keeps itself; a storm takes a fifth of a harbour and townspeople mend it | ANY SITE; the food cards; the low fields |
| B2 | a town that wins a riot stops answering its lord (the "risen town") | REFUSAL, and through it SOLDIERS' TERM and SPEAKER |
| B4 | a hungry town's petition asks the remedy for its cause; who hears when the King is away | ASKS |
| B5 | towns grow a fifth more, after two repairs | the food cards, LANDINGS |
| C4 | new people of name can be raised from the crowds | SPEAKER |
| SPR-1 | v17's card: the ruined ground spreads; not built | the three torn-ground cards, TWO PLACES |
| OCC-1 | v17's two designed prompts, not built | TWO PLACES, INSTRUCTED |

The files also lean on B3 (riot stays a matter of hunger), B7 (no one act above a quarter), C3 (a ripe plot becomes a
motion) and J-6 (revolt possible, never favoured). If B4 falls, ASKS carries the whole load; if B2 falls, REFUSAL has
nothing to shut.

**Left uncertain by its author:** whether the five held quarrels act once ASKS exists; whether the new prompts pay for
the attention they take; how often any of it happens with everyone acting over years; every number (first values);
whether SPOKEN OF can name the teller.

**Faults it found**, now rows in `issues/`: forgiving comes before anything has happened about the wrong; no quarrel can
be put on paper; a private wrong can plant no ill will; cards are drawn place first; cards can fall on foreign ground;
a broken grant prompts and no act answers; a stale comment in the weather deck. Look up `CONT-1` to `CONT-7` in
`id_index.md`.

### The sources behind it, as collected before the content was prepared

| what | where | state on `303638db5` | conflicts or limits |
|---|---|---|---|
| Strife typology and case docket (grievances, triggers kept apart from grievances, forms of unrest, disputes, anchor cases) | Jordan's private claude.ai page; the coordinator's readers set out what it offers in `open_rulings/harvest/G4.md` | Named nowhere on `main` (the G3 harvest); nothing built from it | the repository is public: the page's text is not to be copied in |
| Mechanics of strife study | Jordan's private claude.ai page; its id is in the infrastructure ledger | Only its move codes are in the game, as an instrument (`engine/season/harness/strife_moves.yaml`) | same |
| Strife flows: the master and the kind list (ratified 4 November, ED-IN-0316) | `proposals/2026-11-04-strife-flows/00_MASTER.md`, `01_STRIFE_KINDS_DRAFT.md` | The reading instrument is built (`harness/strife.py`); spans and the ending read troubles (v17) | the strife instrument's note that a leader cannot die of age is stale (G3) |
| Events from outside the realm: a deck with an envoy's instruction and a late Schoenland ship (v17 card DEC-4) | `workplans/valoria_workplan_v17_part4.md`, DEC-4; `proposals/2026-12-23-content-and-events/04_first_content.md` | Not built: no `deck/outside.yaml`. Stopped because nothing ships goods in | ED-WR-0079 (no foreign armies); ED-IN-0517 asks for foreign events; waits on delivery work |
| Tears in the Thread: a tear card and its spread (v17 card SPR-1) | same, SPR-1; content parts 04 and 11 | Not built: no `deck/tear.yaml`; `wound` and `lattice_coupling` ship off | the threadwork verbs stay held (ED-IN-0515); with the wound on, decay reached two neighbouring territories and no act cited it (G3) |
| Hard winter and delayed-traveller cards | content part 04; header of `engine/season/deck/weather.yaml` | Not built: no value exists for either; journeys now exist (#813), so a delay has somewhere to act | the time model sets how long a traveller is held |
| Older decks: the event-card deck and the historical event catalogue (the richest), the Goldenfurt town deck, the archived tensions design, board-game decks, arc and conviction cards, the Miraculous Event, world-event rows, one card schema for all | locations in `open_rulings/harvest/G3.md` section A; `open_rulings/content/` holds what was drawn from them (above) | None in the game | several use retired designs (Key types, old clocks, the arc carrier refused by ED-IN-0225) |
| Faults the strife work has to meet (G3 harvest, carried into `issues.md`): no trouble ends in runs, so no era closes and the ending is out of reach; the "within your strife" stamp lands on nearly everyone; some strife categories have no opener or no ending; a strife's closing flaps on unrelated later arrests; no quarrel of creed or caste can be told apart; a failed harvest or disaster gives nobody a particular reason to act; crowds, Guilds and Schoenland cannot join a strife; a new card must be shown to change play against a control with only that row removed | `open_rulings/harvest/G3.md` rows 24 to 51 | measured in older runs or read; not re-run | |
| Decks that ship now, for the planner's baseline | `engine/season/tensions.yaml` (6, one drawn), `deck/weather.yaml` (3), `deck/sickness.yaml` (2), `deck/grievance.yaml` (2) | Built and on. A drawn card changed one act in 972 in one older run and none in 995 in another | the header of `tensions.yaml` wrongly says the deck is off (G3) |

### What the strife pages offer a writer, and what they find missing

From the coordinator's harvest of the private pages (`open_rulings/harvest/G4.md`), in the readers' own words. Ids are G4 table rows.

- Part 1 bullets: Offers the docket's frame of three separate things (a standing grievance in nine families, a trigger, and a form), with its limits: chosen anchor cases, no frequencies or ranking; 15 of 21 crushed, 3 won concessions, 1 compromise, 2 successes.
- Part 1 bullets: The author withdrew the escalation ladder, the ranked triggers, the "shock, legitimacy and organizer" formula and the claim that hunger matters less than profiteering; nothing should be built on them.
- Part 1 bullets: Opener, hunger arriving with an administrative failure (unpaid ration, labour levy, wage freeze, relief work that becomes a new burden).
- Part 1 bullets: Opener, legitimacy (disputed or extinct line, child's regency, double election, rival brothers, usurper or suspected impostor), with existing factions attaching to claimants.
- Part 1 bullets: Opener, a named fiscal exaction (head, hearth, salt or food tax, tithe, tribute, tax farming, forced loans, purveyance, labour levy, debased coin, debt bondage).
- Part 1 bullets: Opener, governance (corrupt or harsh minister, judicial abuse, foreign-born court, subsidy for the ruler's ambitions, charters or liberties withdrawn, castles and bailiffs, centralizing audits that squeeze officers).
- Part 1 bullets: Opener, foreign rule (garrisons, profaned holy places, a client kingdom annexed, another people's law, a lost war that leaves lords unable to protect anyone).
- Part 1 bullets: Opener, religion (forced liturgy, a burned preacher, heresy laws, iconoclasm, prophecy).
- Part 1 bullets: Opener, social order (serf dues, enclosure, shut-out workers, slavery, land concentration, refused franchise).
- Part 1 bullets: Opener, soldiers (arrears, length of service, ordered wintering abroad, bad coin).
- Part 1 bullets: Opener, custom (bans on language, dress, music or names, strict moral law, conscription abuses).
- Part 1 bullets: Triggers (rumoured tax or seizure, an omen, a ruler's death raising hopes of debt relief, an enforcement act, a single outrage against a person).
- Part 1 bullets: Demands as short concrete lists (pay grain owed, cancel debts and burn their records, dismiss named officials, commune's own priest, limited tithes, end of serfdom, commons restored, fixed rents, charters restored, tax bought out, citizenship).
- Part 1 bullets: Appeals to the ruler against the ruler's agents in tax and custom risings, absent where rebels had their own claimant or prophet (the page marks the absence as low confidence).
- Part 1 bullets: Twelve forms (walkout or secession of a body, riot, tax or debt revolt, peasant war, urban revolution, mutiny, officers' or magnates' revolt, war between claimants, deposing secession, millenarian rising, anti-colonial war, slave revolt); palace coups, tyrannicide, guard regicide and pogroms are kept apart.
- Part 1 bullets: Endings (partial delivery, grain guarantee, a new office for the aggrieved, tax bought out, debt cancelled, negotiated gain, treaty, concession later withdrawn, leaders executed after talks, charters revoked with public penance, privileges cut, new servitude, a people dispersed, mutiny bought off or absorbed, usurper raised by the army, new dynasty).
- Part 1 bullets: Twelve cases where historians disagree, usable as two in-world chronicles of one rising.
- Part 1 bullets: Missing, the tensions deck's six cards cover aims and a lean harvest with no fiscal, soldiers', custom or social-order grievance; the two grievance cards are an unpaid due and a forged charter.
- Part 1 bullets: The docket adds what people wanted, what set them off and what shape it took; the separate mechanics study supplies move codes and links, used only by an instrument that resolves nothing.
- G4-001: Missing, the docket was named nowhere on main at 303638db5, so a builder could not find it.
- G4-002: Missing, no trigger list in the strife design or content proposals, and no omen in the loop.
- G4-003: Missing, demands as lists; a petition carries only a subject.
- G4-004: Missing, no collective refusal of work or pay, no mutiny, no self-run camp or town takeover.
- G4-005: Offers a caution against tuning risings to succeed often.
- G4-006: Possibly missing carriers for costly endings (unchecked).
- G4-007: Missing, no running pay or due, so soldiers' grievances cannot start (H11-1).
- G4-008: Missing, more openers and endings; only two grievance cards are built and no thread had concluded in four seasons (HV3-55).
- G4-009: Missing, no riot has been seen to succeed (HV2-46).
- G4-012: Offers a cost to the teller for gossip and accusation, which would feed quarrels.
- G4-013: Offers a reply by the person talked about, giving a rumour a path to a feud.
- G4-017: Missing in play, rivalry discounting and confidences are built and set to zero (HV9-21).

## 0b. What Jordan's narrative session suggests for v19 (its own suggestions, not rulings)

From `open_rulings/narrative_session.md` (26 December; its full report was asked for on that session's branch and is
not merged here):

- Readable content for claims and decrees.
- A death, seizure, lost field or ruling becomes what the victims and their lord act on next.
- A case opened by the game may name its court. The session calls this the missing piece that blocks most: without it
  a case can only end in an obligation to serve, which blocks the royal finding against Baralta and the excommunication.
- The story tool prints place names and people's names in place of raw ids.

## 1. The plans

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| **Workplan v17**: tracks for the season in days, verbs, content, instruments | `workplans/valoria_workplan_v17.md`, parts 2 to 5 | Adopted (ED-IN-0519); the one active plan. Its round ended 25 December. Most cards merged; open ones are in `issues.md` section 3 | v18 and the next-steps report would replace it |
| **Workplan v18**: five sentences a player would say (a starving town gets fed; a wrong gets judged; a war ends; a defied order gets its answer; what I am told can be doubted). Cards with owners and a file split; approved-for-now choices A1 to A16 | `claude/fable-next-steps`: `workplans/valoria_workplan_v18.md`, `_part2` (#893, open) | Proposed, not adopted. Partly overtaken: DAYS/1, FOOD/1, WAR/1, INST/1 and others have since merged, and its first hunger cards predate ED-SE-0097 | v17; the next-steps report amends it; its FOOD cards against the fed-or-not ruling |
| **Assessment behind v18**: where the nine stand and why; six steps; four decisions for Jordan | same branch: `proposals/2026-12-24-coordination/31_next_steps.md` | Proposed; run on `main` of 25 December (`b13c5e1b`), now stale in its figures | |
| **Next steps after the round**: builds cards LAND, HEAR, FEED, DAYS, SEAT, WAR, PINS, then TRADE, CASE, PEACE, SEAT/2, SMITHS, LIES, FIELD, then DEFY, SENTENCE, MARCH, DOUBT, TRUTH, CHOICE; a disposition for every open v17 card; five questions | `claude/next-steps-1798244597`: `proposals/2026-12-26-next-steps.md` | Unadopted draft. **Built since:** LAND (#924, #928), HEAR (#926), FEED/1 (#925, part since retired by ED-SE-0097), DAYS/1 (#813), SEAT/1 (#927), WAR/1 (#907). **Not built:** PINS, TRADE, CASE, PEACE, SEAT/2, SMITHS, LIES and the third wave. Its author's later corrections (running list): READ/A items 3 and 5 stay open; strike FEED/1 step 3; the instruments `ns_arms.py` and `ns_supply.py` must be committed (they are not); LAND/2 blocks TRADE and PEACE | v17; v18 |
| **Next-plan draft** (stages A, B, C; 23 December answers) | `claude/bold-gauss-sswsdx`: `proposals/2026-12-24-next-plan.md` (#768, closed) | Superseded by v17 | |

## 2. The season, time and verbs

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The season as ninety days: five meetings or fights, five written pieces, travel, letters, orders; five spans (era, regime, strife, arc, story) and the ending | `2026-12-23-season-time-model_part2.md` to `_part12.md`; part 1 only on `claude/bold-gauss-sswsdx` | Rulings R1 to R33 recorded; the design's days built by #813; spans and ending built (v17 S-cards). Part 12 is the current statement and is otherwise proposed | parts 7 and 8 (turns) are superseded by days |
| Jordan's three kinds of act, adjudicated: keep them, make the slate a plan, no single reconciliation phase | `2026-12-24-season-idea-adjudication.md` | Answered and built with #813; rest proposed | |
| Making the 75 verbs work in play: 25 numbered changes (a court is called, a warrant reaches its officer, regard moves obedience, peace by letter) | `2026-12-23-verb-design/` (8 files) | Proposed input; taken into v17 parts 3 and 4; most cards merged | |
| Time, cost and wiring of all 75 verbs: one day column on the verb row; nine shared wiring faults; one question (are official acts free?) | `2026-12-24-verb-interrogation/` | Input to v17 and #813. The question was answered as free by the approved-for-now build | |
| Collation and adjudication for v17: rulings, verbs, planning inputs, content, time, days design, reconciliation, state for Fable, failures, known reds | `2026-12-24-coordination/00_` to `40_`, `claims.md`, `known_reds.md` | Records. `20_reconciled.md` settles clashes for v17 cards | |
| Ten questions of the ninety-day season, built at the recommended option | `open_rulings/pr813_days.md` | Built, approved for now; being decided (brief section D) | |

## 3. Content

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The content the game lacks, how it reaches play and in what order: event decks, hearings, institutions, orders and Parliament, settlements, custom, leaders, geography and threadwork | `2026-12-23-content-and-events/` `00_head.md` to `11_` | Proposed. **Built from it:** weather, sickness and grievance decks, the season's draw, charters and decrees, memories, seats and electors, names, three ruins (pull requests 860 to 900). **Not built:** threadwork and foreign-power events, the spread card (SPR-1), found things (CLM-3), known by standing (KNW-1), two outside cards (DEC-4) | ED-IN-0517 asks for threadwork events while the threadwork verbs stay held |
| Three open questions there: how far Parliament binds the sovereign; whether the Holy See is the head or above the Confessor; whether Hafenmark is on the sea | same, `00_head.md` section 5 | Open | the built rule (Parliament can block) against the early text |
| Unit roster: armoured foot, hammermen, light foot on the flank; a second weapon costs fatigue and speed | `2026-12-25-unit-roster.md` | Built in `references/troops.yaml` (read); everything an assumption for Jordan | |

## 4. The player's seat and Godot

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| **Gameplay read**: how a season plays from one seat; thirteen ranked gaps (fate of a pick silent; own scenes do not open; a king offered 1,275 to 2,818 rows; no readable names; no map) | `2026-12-25-gameplay-read.md` | Proposed reading. Gap 1 is closed in part by #927 (fates), gap 8 by #813 (days). The rest open | written before #813 and #927 |
| **Interface solutions**: seven rules of the interface; a season screen; person or place, then act, then terms; one scene shape for hearing, duel, battle and inquiry; the map as the person holds it; death and ending; what the engine must hand out; order of work | `2026-12-25-interface-solutions.md`, `_part2.md` | Proposed design; nothing built from it except what #927 overlaps | decision D10 (rooms or panels) |
| **Godot capability review**: what Godot 4.7 supplies by subsystem; rules stay in Python; bespoke work Godot makes unnecessary; seven things the model must send | `2026-12-25-godot-supply.md` | Proposed. Of its section 9 list: (1) what the person learned: **partly sent** since #927 (`account`); (2) the map as held: not sent; (3) keys instead of sentences: partly (#927 sends keyed rows); (4) snapshot and resume messages: not sent; (5) numbers Godot can read: **not fixed** (73 whole numbers of 2^53 or more in `oracle_pins.json`, counted); (6) a message at each choice inside a scene: not sent (`play_surface.py` calls `d.season(choose, None, ...)`, read); (7) streams a scene plays back: not checked | |
| Additive wire change for what a seat is told | ED-GO-0061; `open_rulings/pr927_seat.md` | Built (#927); three assumptions being decided (D8) | |

## 5. Mass battle and movement

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| Movement and routes: four defects; six held questions | `2026-12-25-mb-movement-and-routes.md`, `_part2`, `_part3` (ED-MB-0165) | Four defects built (#923); questions decided by delegation | |
| Movement, formation and frontage audit against Jordan's ten statements, with rulings by delegation and an order of ten landings; four questions held for Jordan | `2026-12-25-mb-movement-formation-frontage-audit.md`, `_part2` to `_part5` (ED-MB-0166, 0167) | Row 2 of part 4 section 6 built (#923), per-cell casualties (#934). Rows 3 to 10 not built. Part 5: what restoring per-cell work takes | ED-MB-0167 overrules part 4's C5 and part of C4 |
| The unit as a network of cells: three links, two new things a cell holds, five rules; four places the model says no | `2026-12-26-mb-cells-as-a-network.md` | Proposed; runs are from before per-cell rolling | distance between contacts and a pincer do not behave as the statements say in its paper model |
| **The v19 mass-battle card** (what decides a battle and how long): five choices (raise thresholds; army holds while a formed unit has not fought; a unit breaks in depth with relief; slower tempo; keep the short shock) and a bar to meet | `open_rulings/running_list.md`, "v19 CARD (mass battle)" | Open; being decided (A8). Needs one Opus critic before Jordan sees it | |
| Per-cell standing, built and held (ED-MB-0168) | `claude/mb-standing` | Held: see `unmerged.md` | rout thresholds; Cannae bar |

## 6. From the audits and the running list

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The repairs for the twelve most damaging faults, thirteen decisions for Jordan, and ten things "settled unless you object" | `open_rulings/audit/whole-game-audit.md` parts 2, 5, 6 | The decisions are being decided (brief); part 6 is question D13 | ED-WR-0079 (Altonia), A-125, A-20, A-55, A-75, A-81, A-103, A-116 (the critic's list v19 must respect) |
| Three changes that would most improve play; three for stories | `open_rulings/audit/findings_play.md`, `findings_story.md` | Proposed | the two disagree on wounds (audit part 7) |
| Land and food: a fully worked place does not wear, crowds may mend, no self-recovery, riot cost separate, each storm costs alike | running list "LAND TRIAL DONE"; `claude/trial-worked-upkeep` | Proposed from a trial; being decided (B1 to B3) | invented storm floors (H-08) |
| Food yields: both foods x1.5 and places keep themselves in ordinary repair | running list "Realm decline" | Proposed; the critic preferred a rule to a tuned number; being decided | |
| Who hears requests when the King is away: any member of Parliament whose seat covers the land sits for them (recommended) | running list "From HEAR/2" | Design card owed; being decided (B4). Later figures weaken the case (the King does decide in seasons 6 to 8 on the merged tree) | changes who holds power |
| Card owed: the same men as two units against one wins 0 to 5% or 100% depending on shape | running list "Per-cell standing HELD" | Owed; nobody on it | five red partition tests |
| Cards owed: R30 (ending told per person), R31 (terms accept sentences) | running list | Owed | |
| Jordan's answers owed a card: the accused may cite papers (and `world_q.proofs` reads 0 when the opponent is the actor); a peace binds only its parties; do not offer to hide nothing; do not tell a person what you know they saw; a battle on the road against one army turning back; do yields cover arrest and self-defence | running list | Owed (last two also being decided) | |
| Holonic 25.1 "three licensed clocks" disagrees with AX-5 since the card draw was built | running list | Text change owed | |
| Season speed: a v19 item | running list (#813) | Owed; being decided (D11) | |
| Test caps: retire or raise; one pruning pass | running list | Owed | Jordan's 23 November ruling |

## 7. The next-steps cards against `303638db5`

One reader, code reads plus one one-season run at seed 1 ("the one-season run").

| card | what it asked | already done on main (what, where: path::function, how checked) | stated fault still there? (yes/no/partly/not checked, how) |
|---|---|---|---|
| TRADE | Grain-rich and salt-rich duchies bargain and a refusal is a grievance; a row answering the stamp `market` with `exchange`, plus `_eff_exchange` and `markets_known`. | Nothing of the card. No `market` row in engine/season/rosters.yaml `occasion_answers`; engine/season/loop/effects_economy.py::_eff_exchange and engine/season/queries/world_q.py::markets_known are unchanged since 25ad388af (compared function by function). Its two forerunners are merged (the people merge and FEED/1). The premise has since moved for food and salt: ED-SE-0097 and ED-SE-0098 in registers/editorial_ledger_se.jsonl have them reach towns with nobody trading. | Yes for the missing reason to trade. In one season (build_realm(1), seed 1, chooser playing everyone; called "the one-season run" below) `exchange` was formed 592 times, attempted once, and no `exchange.made` Event was logged. Whether duchies still need each other for grain and salt under the new ruling was not checked. |
| CASE | A wrong can go to court and be judged: offer a case only where the office reaches and the deed is an offence, and none on a matter already docketed. | Partly, around it. The hearing work is merged: a charge now displaces the target's waiting request (engine/season/loop/effects_information.py::_eff_open_case with world_q.py::docket_holds), and the offence test is in engine/season/queries/person_q.py::charge_offence. world_q.py::accusables_held is unchanged, and engine/season/decision/options.py::_opening_set has no filter for a docketed matter (read and searched). | Yes. In the one-season run `open_case` was formed 53 times, attempted 3 times and refused all 3 times as `case.unauthorized` (the office does not reach). `determine` was formed 0 times. Four seasons were not run. |
| PEACE | A losing or starving side sues for peace and wars end; a new query beside `at_war`, a row answered by `covenant` in its peace form, and a war closing when its declarer loses the seat. | Partly. Peace and accord forms and their checks are merged (effects_information.py::_eff_covenant, _eff_commit). rosters.yaml has `peace_offered`, answered by `release`. No row answers `covenant`, and no query beside world_q.py::at_war names a side that should sue. A declarer who loses the seat stops counting (world_q.py::war_between), but another muster-holder's commit keeps the war alive. | Yes for the missing reason to offer peace (read of the rows). The one-season run logged 4 `war.declared`; it cannot show whether a war closes, and no longer run was made. |
| SEAT/2 | Your own duels, hearings and arguments open and ask you; an ending, an heir and the reveal reach you, on engine/season/harness/play_surface.py. | SEAT/1 is merged (play_surface.py::serve sends each pick's fate, the calendar and the sheet). A played hearing already exists outside the pipe (engine/season/harness/scenarios.py::played_host, reached by `headless --play`), and scenarios.py::_play re-seats an heir. | Yes. play_surface.py::surface_trace calls `d.season` with no `host`, and `serve` calls neither `carry_on` nor `reveal` (read and searched). played_host decides proceedings only, not duels. |
| SMITHS | Somebody works the forge and arms are made: placement in engine/season/boot/realm.py::build_realm, ore and timber reaching a smithy, then pull request 909. | Nothing. The placement in build_realm is unchanged (its diff touches claim dating only). The smithy works row in engine/season/venues.yaml was there before. The GOODS/4 commits (dd8153b75, ca80f85c8), taken to be 909, are not in 303638db5. | Yes. In the one-season run `craft` was formed 0 times. |
| LIES | People lie about who did a deed, so a court can condemn the wrong person: the `lie` row and its effect, and `_told_value`. | Nothing of the card. engine/season/loop/witness.py::_told_value changed only for what a person looks at themself; person_q.py::lie_said_of changed only to keep a false amount on its scale, and it still lies only about state cells, not deeds. | Yes. In the one-season run there were 53 `lie` acts: 51 said that a person, place or proposition does not exist, 2 said a person does, and none named a doer. |
| FIELD/1 | Do what the movement audit decides; its own tests and the five red partition tests resolved. | Partly. The movement and facing fixes are merged (pull request 936, ED-MB-0165 to ED-MB-0170), and the audit is on main (proposals/2026-12-25-mb-movement-formation-frontage-audit*.md). Whether every item the audit decides is built was not checked. | Yes for the partition reds: tests/valoria/test_mass_battle_partition.py fails 5 of its 6 cases (the flank case passes). For example, at two to one the smaller side won 0 of 100. |
| DEFY | Three seasons of defiance lose a man the office, shown in play; list order kinds on orders or delete engine/season/order_kinds.yaml. | Partly. The `recall` row (answered by `revoke`) is in rosters.yaml. engine/season/decision/options.py reads order_kinds only to confirm that `send_grain` exists; no order's paper carries a kind (searched engine/season/loop). | Partly. The order-kind fault is still there. A dismissal for defiance was not shown: the one-season run is too short (`revoke` attempted 7 times, causes not traced). |
| SENTENCE | A sentence fits its offence; a petition to the King is heard by the King. | Nothing for the sentence: the `civil` and `church` fields of engine/season/offences.yaml are read by no code (searched), and effects_information.py::_disposal still defaults to service. world_q.py::petition_venue changed for council counts only; no rule sends the King's petitions to the King. | Yes for the sentence. Yes for a petition about the King: engine/season/tests/test_staged_goals.py ARC-47 fails with `carry.refused`. For a petition addressed to the King about someone else, the realm has four bench holders at r_valoria, the King among them (built world); which of them hears it was not run. |
| MARCH | Hostile armies meet on the road; soldiers hold a town; a commander can be hurt; the fall-back line fires before a unit breaks. | Partly. Crossing armies are handled by the defender turning home (world_q.py::gives_way), not by a battle on the road. The fall-back line is done (878b4a2dc, in main; modules/mass_battle/massbattle.py::ORDER_RETREAT_AT is 0.9 or 0.75). | Partly. Soldiers: world_q.py::occupying_faction still counts person weights only, not army troops (read). Commander: effects_combat.py::_army_aftermath wounds cohorts only (read and searched). Fall-back: `marshal` was not formed in the one-season run, so it was not seen used. |
| DOUBT | A report carries its date and can be doubted; public news rides at a rider's pace. | Partly. A claim now has a `day` (engine/season/state/carriers.py::Claim), set from the Event it came from, so a telling carries the telling's day, not the sighting's. Proclaimed papers and letters ride (engine/season/loop/post.py::send). No floor on disbelieving a hated teller in witness.py. | Yes, partly by reading: world_q.py::contradicted_tellers still compares by season, not by when the thing was seen, and news that is no paper or answer is delivered at once (post.py::send). Not run. |
| TRUTH 1 | A failed appointment no longer fills the seat in people's minds. | Nothing. `appointment.resisted` is still in person_q.py::HOLD_OPEN_KINDS. | Yes. With two hand-made `appointment.resisted` claims (the seat and the candidate, same moment), person_q.py::holders_named returned the candidate as holder. Not reproduced through a played appointment (the one-season run logged 4 resisted). |
| TRUTH 2 | Natural healing is no covert deed. | Nothing. `body.changed` is still in rosters.yaml `covert_kinds`, and the mend in engine/season/loop/matter.py::matter writes it through `_write_body`. | Yes, in part by construction: a hand-made `body.changed` claim with no doer is returned by person_q.py::leads_held as a deed to look into. A lead from a real healing was not traced in a run. |
| TRUTH 3 | Hungry people whose own town still has a store may complain. | No change to the gate: world_q.py::short_here and complaints_held still need a shortfall claim about the town. The feeding rules under it changed (ED-SE-0098). | Not checked. The case was not reproduced, and the new feeding rules may have changed whether it arises. |
| TRUTH 4 | The King heads the faction, not its newest member. | Nothing: world_q.py::head is unchanged and still returns the last graded `commit` before the seat holder. | Yes by reading; `commit` now writes grades. In the built world, before any season, the head is still the King. Not reproduced after play. |
| TRUTH 5 | One seat for Parliament. | Nothing. A single Parliament membership exists (world_q.py::members_of), but the two places remain. | Yes: engine/season/venues.yaml puts Parliament at S-018 and engine/season/venues/crown.yaml builds its hall at S-001 (read). |
| TRUTH 6 | Correct the architecture's "three ways" text. | Not seen: the sentence still stands at architecture/meta/01_AXIOMS.md (near line 1256) and architecture/meta/05_ONTOLOGY.md (line 91). | Not checked. The card does not say what is wrong with the sentence, and I did not establish it. |
| TRUTH, added repair | `at_war` should apply A-20 as written, without also requiring the committer to be a member of the party. | Partly: the commit opened by the declaration counts without membership (world_q.py::war_between). | Yes: any later commit still needs membership (read of war_between). |
| CHOICE | Regard grades obedience; added: a lord who has heard a call from their head has a reason to answer it. | Nothing: the stance settings in engine/season/data/fixtures.py are unchanged, and no rosters.yaml row answers a call to war. | Partly checked. engine/season/tests/test_regard_unit.py still fails (acting against a strong loyalty 196 of 200). The cr17 and in62 tests did not finish within 580 seconds, so they were not read. |
| REQ | Add three conditions to the nine requirements that read the played realm. | Nothing: engine/season/requirements.yaml differs from 25ad388af by one sentence about a trail test; no condition was added. | Yes, the conditions are absent (diff read). |
| READ | Read the nine requirements and the five sentences again on the finished tree. | No reading of that kind found; it waits on the cards above. | Yes, not yet done. The register was not run. |
| PINS/1 | Re-record stored values once, write whole numbers of 2^53 and above as text, and list the true reds. | Partly: the merges re-recorded one fingerprint, three trial battles and engine/season/runs/results.json (1bb5cc6bb, 58f1f53f5). tools/export_oracle_pins.py changed by one line and does not write large numbers as text. | Yes. tests/valoria/test_oracle_pins.py fails 6 tests, and engine/engine_params/oracle_pins.json holds 73 bare numbers at or above 2^53 (counted). The other stored hashes and the lane caps were not run. |

## 8. Proposals and owed design cards from the harvest

From `open_rulings/harvest/`; ids are harvest table rows (G, E and B rows are numbered in table order). Not re-checked.

| what it proposes | from | status |
|---|---|---|
| Retry the dropped idea that each struck cell reads front, flank or rear from its own facing (_cell_arcs); the branch holding it is never to be merged as is. | M2-015 (NDs5u) | recorded, not built |
| For v19: have fresh readers predict first and then run, since builders reading their own card miss inert and broken things. | M2-079 ((coordination) MiRHh) | recorded, a method recommendation |
| Answer the questions waiting for Jordan: how far Parliament binds the sovereign, whether the Holy See heads the Church and who elects, and whether Hafenmark is on the sea. | M3-102 (P22j) | open, awaiting Jordan |
| Use the measured map of combat levers to design abilities and traditions; five levers carry nearly all the effect, and many drafted abilities need levers or gates that do not exist. | P1-016 (679.md (#679)) | all held for Jordan, nothing adopted |
| Adopt weapon and ability designers, knowing they copy the bake loops and placement rules, fit derivation rules to the roster and carry about 4 to 8 points of noise. | P1-017 (680.md) | proposal, not adopted |
| After merging a register or YAML file, run pytest --collect-only, since a duplicate key or interleaved rows can drop tests silently. | P2-072 (767 log) | a merge procedure held only in a pull request body; written down nowhere else |
| Say "regard", not "stance rows", when asking whether opinions move: regard moved for 769 of 7,310 pairs while the stored stance moved for 1 of 86. | E4-050 (S-R07) | a reading note; recorded in code (person_q.regard) |
| Print the composed obstacle so a player can see why equal sides are not even odds (the unequal odds are deliberate). | E4-068 (cluster H090; hole register H-288) | recorded; the printout is unchecked |
| Settle the calls held for Jordan in clusters H094, H100, H245 and H247 (their rows are E1-028, C-O3, WR and E1-087); H202 is ruled and built, H237 is ED-MB-0115, and the H246 stop condition that could never pass was overtaken by the v16 and v17 adoption. | E4-071 (clusters H094, H100, H202, H237, H245 to H247) | owed decisions; partly recorded |
| The Godot side of the reference vectors lives in valoria-game. | E4-079 (cluster H232; ED-GO-0010; v17 head section 6 item 9) | recorded; near row HV3-38 |
| Contradiction: a guard set and an inverted control (famine_loss shipped 0 with its control the wrong way round). | E4-084 (section 11) | fixed; ships 250 |
| Contradiction: one source narrowed revoke and another widened it; a revoke against peers or vacant seats should not form at all. | E4-085 (section 11; audit findings_b) | recorded; near row B-9 |
| Contradiction: high ground and envelopment were each drafted as open mass-battle calls. | E4-086 (section 11) | recorded (ED-MB-0116, ED-MB-0115) |
| Contradiction: hole-register ids H-943 to H-946 were used twice. | E4-087 (section 11) | fixed |
| Contradiction: two sources gave different owners for aim_gain, the war line, the accept-duel horizon and the flee row's placement. | E4-088 (section 11) | overtaken by v16 and v17 |
| Do not accept "count above 0" as done; ask for a rate against a control, a pair of worlds differing in one fact, or a chain read through causes[]. | E4-089 (section 12, FABLE and reviews, item 1) | advice for the next plan; whether v17 already answers it was not checked |
| Do not let an escape clause close a card whose outcome is false; keep it open or say in its title that it did not deliver. | E4-090 (section 12, item 2) | advice for the next plan; whether v17 already answers it was not checked |
| Count a feature as built only from a run in which it happened, not from the code existing (hole register H-1247 to H-1251). | E4-091 (section 12, item 3) | advice for the next plan; whether v17 already answers it was not checked |
| Give the next plan a success test in a player's terms (form a plan, carry it out, read why it failed); the nine requirements cover an engine and not a game. | E4-092 (section 12, item 4; audit findings_play) | advice for the next plan; whether v17 already answers it was not checked |
| Run every falsifier on the unchanged tree first and require it to read red. | E4-093 (section 12, item 5) | advice for the next plan; whether v17 already answers it was not checked |
| Prove each instrument on a planted positive before building against it, and allow one repair of the instrument. | E4-094 (section 12, item 6) | advice for the next plan; whether v17 already answers it was not checked |
| Require every test to assert that it asserted, since some passed with their observers deleted. | E4-095 (section 12, item 7) | advice for the next plan; whether v17 already answers it was not checked |
| State which tree a control is read on and re-read it after merges; controls can be inverted or hold only on one track. | E4-096 (section 12, item 8) | advice for the next plan; whether v17 already answers it was not checked |
| Never delete on the reading of a single seed; nine verbs flip between dead and alive. | E4-097 (section 12, item 9) | advice for the next plan; whether v17 already answers it was not checked |
| Date each reading with its commit and re-read it at adoption. | E4-098 (section 12, item 10) | advice for the next plan; whether v17 already answers it was not checked |
| Open every citation in a card, and make every dependency name a live card. | E4-099 (section 12, item 11) | advice for the next plan; whether v17 already answers it was not checked |
| Write ranges out in full, or test the dependency parser. | E4-100 (section 12, item 12) | advice for the next plan; whether v17 already answers it was not checked |
| Give each promised chain (hunger to petition, grievance to court, inquiry to accusation, one result to the next odds) to one card or one reader who follows it by hand. | E4-101 (section 12, item 13) | advice for the next plan; whether v17 already answers it was not checked |
| Check that the stop condition can be met in the planned merge order. | E4-102 (section 12, item 14) | advice for the next plan; whether v17 already answers it was not checked |
| Name which rule wins before a card starts when two collide (nothing ships inert against nothing ships while its control reads red), and take content calls to Jordan early. | E4-103 (section 12, item 15) | advice for the next plan; whether v17 already answers it was not checked |
| Give every ownerless item (own line, the season-scale chain reading, the pass option, the proceeding verbs' pool) an owner, or record the decision not to. | E4-104 (section 12, item 16) | advice for the next plan; whether v17 already answers it was not checked |
| Size the readings before running them and run the lane, not the suite; the merge queue and close tail took most of the time. | E4-105 (section 12, item 17) | advice for the next plan; whether v17 already answers it was not checked |
| Allocate ids before fanning out, and edit a generated plan's source and not its output. | E4-106 (section 12, item 18) | advice for the next plan; whether v17 already answers it was not checked |
| When a new plan retires v17, carry every unbuilt line by name, or write one sentence per line saying why it is dropped. | E4-107 (section 12, item 19) | advice for the next plan; whether v17 already answers it was not checked |
| Use the strife docket (nine families of grievance with cases, a trigger list, twelve forms, outcomes, disputed cases and the claims its author withdrew) as the content source for openers, demands and endings. | G4-001 (page D1AR7PTxqPthrH6bRaMrNt; also found by harvest G3) | ruled in for v19 per rulings.md; the harvest found it named nowhere on main at 303638db5; written down nowhere else |
| Keep triggers separate from standing grievances (a false or early rumour, an omen, a ruler's death, an enforcement act, one outrage), so that a long grievance breaks on a visible event the player can read, provoke or head off. The loop has rumour carriers but no omen. | G4-002 (page D1AR7, section J) | no trigger list in the strife design or content proposals; written down nowhere else |
| Make a demand a short list of concrete, checkable items aimed at a named official or at the record of what is owed, often appealing to the ruler against the ruler's agents, so that it can be granted in part, refused or broken later. A petition now carries only a subject (see rows B-17 and NR-6). | G4-003 (page D1AR7, sections C, D, M) | not recorded; written down nowhere else |
| Add forms of unrest short of battle: a walkout or secession by a whole body, a mutiny with its own elected leaders, a self-governing camp, a town taking over its own government. No verb lets a group refuse work or pay together. | G4-004 (page D1AR7, sections K, H) | the forms and the missing verb are written down nowhere else |
| Do not tune risings to succeed often: 15 of the 21 anchor cases were crushed. The cases were chosen as examples, so this is not a rate or a set of odds. | G4-005 (page D1AR7, section N) | not recorded; written down nowhere else |
| Give endings a cost that feeds the next strife: a tax bought out by the province, a concession later withdrawn, a collective penalty that strips a place's charter or privileges, a people dispersed. Existing revoke, requisition, raze and migrate cover parts. | G4-006 (page D1AR7, sections C, E, N and appendix A) | unchecked whether a carrier exists |
| Draw on the transferable shapes from about 150 games for growth and training: slots tied to a person or to an object, capacity budgets per category, capped inheritance from another school, a teacher who sets what can grow, learning by use or by manuals, per-person aptitude so a shared board does not make people alike, and clear advice on what a manual improves. Today train raises a skill by one up to a ceiling that is the same for everyone. | G4-011 (page 6PFRHgmKJUfMp8Mx1Zuzn6, sections 2 to 9) | the 20 November growth proposal covers only a part; written down nowhere else |
| Let a telling change what the hearer thinks of the teller (frequent negative talk lowers liking and standing with superiors), so gossip and accusation cost something. | G4-012 (page Ry6Vf4oSpitMtZPEBwG7Ud, O2 and E8) | no teller-side effect found by the harvest; unchecked in code; written down nowhere else |
| Give the person talked about a part: whether they learn of it, whether they learn who told, and a reply (mend, confront, retaliate), so a rumour can end in a feud. | G4-013 (page Ry6, gap 1) | not recorded; written down nowhere else |
| Have choosing whom to tell weigh the chance it travels back (the hearer's ties to the subject, shared friends), so confiding is a decision. | G4-014 (page Ry6, gap 5) | none found; written down nowhere else |
| Give some offices a duty to report and others a duty to keep confidence, with a sanction for silence or betrayal; willingness to report falls with fear for one's ties and with closeness to the wrongdoer. | G4-015 (page Ry6) | no such rule found; written down nowhere else |
| Keep the ten formation matchups (line, wedge, envelopment, refused flank, braced against charge, gapped line, column, pikes, Cannae and the rest) as a ready regression set. | G4-025 (page FXNgrqY3WMomt5quG4kfEh) | recorded in kind as the stress harness and probes in systems/mass_battle/sim |
| Use the cross-scale action catalogue, the personnel and muster plan and the systems integration comparison (design options from strategy and tactics games) as material for later plans. | G4-030 (pages Sx4nvNKn4HV8Pk173tUREV, 1ACTzxpCmLbfy7TzV6iHEz, LwsPnx7FRhYfyXJff1gYnx) | recorded under research/ |
| Decide later whether to retire the Python oracle, judged on code churn and the count of requirements, and add a GDExtension if a season takes longer than a ceiling that Jordan names. | E3-045 (state-of-the-union godot_decision.md section 7 step 12; ED-GO-0010) | recorded, open |
| Warning to planners: the position that a plan names as holding an element often only narrows a verb and does not start it (accept, determine), so a plan can look covered when it is not. | E3-055 (state-of-the-union analysis_fable.md issue 12) | design warning; written down nowhere else |
| Adopt or decline the proposed personal-combat traditions: 13 traditions and 52 abilities, 17 of them on nine levers that do not exist. | E3-059 (proposals/2026-12-14-pc-tradition-suite/; state-of-the-union batch_cards_4) | recorded as proposed |
| Answer the four design calls of the second premise round: whether words to an empty room are believed, whether hearers count as present or as known, what a charge is, and whether a case file names the accuser. | E3-026 (state-of-the-union batch_cards and gap triage; hole register H-954 (owner: Jordan)) | recorded, unanswered |
| Answer who may declare war; the present plan builds the default (only a faction head) so that it can be removed. | E3-224 (state-of-the-union decisions (v14 section 8.6); workplan v17 J5; same question as the B1-080 line already in proposals) | open |
| Before any refactor, make the before/after control reach run_battle, build_realm and combat and compare hash values, not the set of failing tests. | B1r-002 (code audit session mkLHnM, AUDIT_v2 §3.2; CHALLENGE "Priority changes") | open; written down nowhere else |
| Treat the long cite and source text in hole_register.yaml with the same care as comments when trimming, because it is often the second copy of a ruling. | B1r-004 (code audit session mkLHnM, CHALLENGE, WP13) | open; written down nowhere else |
| Before deleting code as dead, check string, seam and command-line callers and open handoffs; the review chain made at least four wrong dead-code claims. | B1r-006 (code audit session mkLHnM, AUDIT_v2 §8, §9) | open; written down nowhere else |
| Decide whether an ordered meeting should cost the officer one of their five (the default answer built was yes). | M1-023 (`agent:a41c…`) | approved for now; in v18 choice A13, unmerged |
| Build dismissal for defiance (verb design change 15, the DEFY card). | P2-020 (778, 772) | not built as a card; rulings.md says a giver can now dismiss after defiance, so it may be partly overtaken |
| Thirteen interface gaps and fourteen new things the engine would owe the screen. | P5-098 (917.md, #917) | proposed design, nothing scheduled (proposals/2026-12-25-interface-solutions.md) |
| Do not build in Python any battle display, hex march layer, route-search port, .tres writer or the two module rows for Timer and scene switching; the model must expose seven things to Godot. | P5-099 (903.md, #903) | proposed (proposals/2026-12-25-godot-supply.md) |
| Confirm that the world is walked in rooms drawn once per building kind, against the next-steps default of a panel. | P5-100 (917.md, #917; 912.md) | taken provisionally; two records disagree |
| Put the ten questions of #813, built as approved for now, to Jordan one by one. | P5-102 (937.md, #937) | standing assumptions; being decided |
| Settle that a place's condition rises only by a person's act (ED-SE-0053, ratified as intent) before deciding that places repair themselves. | M1-028 (agent a4ad; registers/editorial_ledger_se.jsonl) | The row exists; the connection to the wear decision is not recorded; written down nowhere else |
| Tune the drafted growth rate and levy stake. | M1-031 (FEED/1; hole register near line 7998) | Recorded as assumptions |
| Worked places do not wear (option D); a yield of x1.25 without wear was trialled. | M1-033 (agent a4ad; running_list; this collection) | Recorded |
| Choose the yield knowing that war still starves cut-off towns at every value, x2 nearly removes failed-harvest hunger and x1.25 needs one or two failures. | M3-087 (PNYk; running_list) | Recorded |
| Do not rely on labour as the lever: fewer hands per harvest does not help for long and mines start short of hands. | M3-088 (PNYk; running_list) | Recorded; the mines part unchecked |
| Answer the open content questions (Parliament, the cast, threadwork, castes) and supply the wiki export, which only Jordan can do. | M1-062 (content adjudication; 20_reconciled section 6); P2-067 (#771; ED-WR-0081) | Recorded; waits on Jordan |
| Decide whom an account of a deed should concern: the person done to (as now), the doer, or both. | M3-062 (Nzm5; #884; 30_state_for_fable) | Recorded |
| A rule that makes a person remember a refusal needs a short-lived claim: a first try stopped carers and tenders for up to 20 seasons after a restock. | M2-028 (Mv2ne; loop/witness.py); P3-032 (#827; a later try removed the preference) | Warning to a later builder; written down nowhere else |
| Give winter values of its own, a hard winter, and storms that hold up travellers. | P2-049 (#743); P4-076 (#872; content-and-events 13_content D10) | Never committed (winter values, written down nowhere else); the storm and winter content recorded |
| Review the provisional content (war occasions, ages, kin, succession, works, creed cells, enmity stages) against history. | P2-066 (#737, #739; hole register H-1641 to H-1688) | Recorded as assumptions for Jordan |
| Confirm the dearth thresholds (opens at half of peopled settlements, closes under a quarter). | P3-094 (#798; hole register H-2309, H-2310) | Recorded as assumptions |
| Confirm the deck frequencies (one card a territory, three a realm, eight seasons before a return, always something drawn). | P3-099 (#812; hole register H-2241) | Recorded as assumptions |
| Build winter roads with a value; they were left out because nothing ships switched off. | M1-041: agent reports on time; 11_time.md | recorded, not built |
| Draw among callers weighted by rank, so the order of the player's visits reflects rank (first-or-hash precedence ships). | M1-042: time reviews; 11_time.md; data/fixtures.py rival_precedence | recorded, not built |
| Carry the rest of the Godot session's items (supply to the port, export of venues and cohorts). | M1-078: Godot session; proposals/2026-12-25-godot-supply.md | recorded |
| Verify with fresh readers who predict first and then run the game, since they found what 45 builders did not and most faults appear only where two cards meet; builders' own reports are not proof. | M3-116: QXBS, Q7qF; v18 What to stop; #915 body. P5-112: #893 | recorded |
| Make passage_granted the one reading of leave and have it ask bound_to (WAR's lane). | P4-098: #869 | not built; written down nowhere else |
| Owed design answers: does a challenger who walks away mark the other as declining; is an occupation over when a rival seizes the town; should razing need the commander; should starting armies arrive whole or rolled (ARMY/4 covers this one); should an accord bind the seat or the person. | P4-099: #871, #878, #880 | unanswered; written down nowhere else (except the armies question) |
| Decide whom an account of a deed concerns: the one wronged, the doer or both (an offered account was never handed over in one seed). | P5-011: #884 | open question, recorded |
| Keep a war at no one rung and an occupation as one matter for each faction and town. | P3-103: #800; world_q.troubles | design choice, recorded |
| Assessment of the nine requirements (31_next_steps): requirements should measure the mechanism and not the sentence (ED-IN-0515, Jordan's to approve). It also reports that 180 of 303 event kinds never happened in 4 seasons. | B1-016 (coordination/31_next_steps.md, pull request 893) | Proposed, on an open branch only; some findings confirmed by reading |
| Workplan v18: approvals A1 to A16, owner items O1 to O6 and about 45 cards, including harbour salt, five untraced questions, stale sentences in the architecture texts, a revoke row for recalls, drought on the sea, armies crossing on the road, commander wounds, doubt of a disliked teller and unread order and offence fields. | B1-017 (valoria_workplan_v18 files, pull request 893) | Proposed, partly built since (FEED/1, DAYS/1, SEAT/1, WAR/1); march cap still 1, famine_loss still 0, recovery_step still 50 |
| Next steps of 26 December: second-wave cards TRADE, CASE, PEACE, SEAT/2, SMITHS, LIES, FIELD/1, DEFY, SENTENCE, MARCH, DOUBT, TRUTH, CHOICE, and owner questions (may the Confessor declare alone, may a fight to yield kill, rooms or panel in Godot, who hears a complaint against the King). | B1-018 (2026-12-26-next-steps.md, claude/next-steps-1798244597) | Unadopted; the second-wave cards are unbuilt; its instruments ns_arms.py and ns_supply.py were never committed (that part written down nowhere else) |
| P10, attunement fidelity: a misreading of who decides a matter deposits at the same confidence as a right one; the proposal would change that. The other ten proceedings remediations are built or overtaken. | B1-020 (20_REMEDIATION.md and part2 on the fable-conflict branch; 06_RESOLUTION.md) | Not built (no bench.holders found) |
| Parliament bottom-up and top-down designs, with acceptance properties AP-1 to AP-9 (outcome depends on operands; speech moves one motion both ways; a defeated motion leaves a trace; a seat at each rung). | B1-021 (resolution-design_bottom-up.md and _top-down.md, parliament-debate-proposal branch) | Overtaken by 2026-10-29-resolution-design.md, which is unbuilt; the acceptance properties remain a usable test list |
| Fully worked land does not wear and crowds may mend (13 lines); storm damage kills harbours at every yield unless crowds mend. | B1-025 (claude/trial-worked-upkeep; running list) | Trial held until the wear rule is ruled |
| Sabotage of a granary burns stored grain (share by band 9/10, 1/2, 1/10, 0) and emits store.sabotaged, so that a siege, raid or plot against food has an act. | B1-036 (worktree-agent-a05f679c963ecced2; ED-IN-0503) | Cut by a coordinator ruling and kept as reference; the code is only on the branch |
| Readers for arcs W1, W4 and W5 (what "arc" means, resistance to persuasion, a decision instrument that can fail) and W7. | B1-072, B1-083 (pull request 685) | W2, W3 and W6 built; W1, W4 and W5 unchecked; W7 not built |
| Lesson for the days and orders builders: in a trial with thirteen acts made free nobody gave an army order, warrant, dismissal or appointment, so freeing acts is not enough without a reason to choose them. | B1-075 (session tCZnwa, pull request 773) | Recorded in the season-time-model proposal parts |
| Three owner questions: may Parliament be overridden; is the Holy See the head of the Church and who elects; is Hafenmark on the sea. The author's wiki was never read. | B1-078 (session tsdjxRf) | Open; recorded only in the content proposal, with no register row |
| Owed design: tell the ending from where the player stands and let peace terms accept sentences (R30, R31). Also reported: only declared war ends an era of peace (famine or a disputed throne does not), and nothing names turbulent eras. | B1-079 (session qQbAJe, pull request 929) | First two recorded (v17, rulings.md); last two unchecked and written down nowhere else (the last may be contradicted, since rulings.md says the era reader names war, change and peace) |
| Confirm or change the writer's own call that only a faction head may declare war. | B1-080 (session QcpNpN; workplan v17 J5) | Recorded as an assumption |
| Inventory: the Tensions deck of world-build strains (6 cards, one drawn). | G3-001 (content-gap inventory) | In the game, on by default |
| Inventory: the season decks for weather, sickness and old grievances (3, 2 and 2 cards). | G3-002 (content-gap inventory) | In the game (v17) |
| Inventory: the planned deck of events from outside the realm (envoy's instruction, late Schoenland ship). | G3-003 (v17 part 4, DEC-4) | Not built |
| Inventory: the planned card for a tear in the Thread and its spread. | G3-004 (v17 part 4, SPR-1; content-and-events part 04) | Not built; wound and lattice coupling ship off |
| Inventory: hard winter and delayed traveller cards. | G3-005 (content-and-events part 04) | Not built; no value exists for them |
| Inventory: offences (11) and order kinds (5). | G3-006 (content-gap inventory) | In the game as data files; arrest, road-bar and remit-a-due kinds left out |
| Inventory: seeded charters (6) and seeded histories (47 rows). | G3-007 (content-gap inventory) | In the game |
| Inventory: goals, offices, arrangements, instruments, crowds, planned works and cast. | G3-008 (content-gap inventory) | In the game |
| Inventory: cast cases (5 files and a chain). | G3-009 (content-gap inventory) | Read at build |
| Inventory: the second small world, the governance spine and the telling names. | G3-010 (content-gap inventory) | Used by the harness only, not the loop |
| Inventory: goals for people in the character registry (19 rows). | G3-011 (content-gap inventory) | Not in the game; listed as unread keys |
| Inventory: the grounded event-card deck (58 claimed, 9 full bodies present). | G3-012 (proposals/grounded_event_card_deck_v1.md) | Not in the game; proposed, uses retired Key types |
| Inventory: the historical event catalogue, the richest body (94 cards, 12 ripple chains). | G3-013 (research catalogue; full cards in history and .audit) | Not in the game |
| Inventory: the Goldenfurt town deck, the only household-scale cards (28; 13 expressible now). | G3-014 (.designs slice; content architecture suite part 08) | Not in the game |
| Inventory: the archived tensions design with fuses and dated events. | G3-015 (.designs architecture reference) | Only the six aims survive |
| Inventory: older board-game decks. | G3-016 (repository history) | Not in the game; built on retired clocks |
| Inventory: arc and conviction event cards. | G3-017 (repository history) | Not in the game; the arc carrier was refused (ED-IN-0225) |
| Inventory: the Miraculous Event (1 event, 3 cards). | G3-018 (.designs world reference) | Not in the game |
| Inventory: four world-event rows. | G3-019 (greenfield suite part 11) | Not in the game |
| Inventory: one card schema for tension, set piece, strife and case. | G3-020 (subsystem audit suite, proposal 21) | Design only; no card file exists |
| Inventory: the strife study and the strife typology docket (102 cases with 40 move codes; 21 anchor cases). | G3-021 (Jordan's claude.ai pages) | Only the move codes are in the game, as an instrument |
| Inventory: research on courts, governance, succession and works. | G3-022 (research folders) | Reference only |
| Inventory: the Valoria wiki, root of the lore (ED-WR-0081). | G3-023 (external) | Not read at the time |
| Use the strife typology docket (grievances, triggers kept apart, forms of unrest, disputes, anchor cases, not a random sample) as ready content for how strife opens and ends. | G3-024 (content-gap page, R1 and R3) | Now named in open_rulings/state/proposals.md section 0 and ruled for v19; not on main; written down nowhere else |
| Give each category of strife (food, religion, unpaid army, tax and the rest) an opener and an ending, since seeding old wrongs at build leaves some unable to start or finish. | G3-028 (content-and-events parts 01 and 02) | Recorded as design; old-grievance cards built (ED-WR-0077) |
| Judge each content step against a control with only the new row removed, checking an act about the affected person or place by someone who held the claim, read later. | G3-030 (content-gap critique; coordination part 05) | Recorded |
| Add to courts and governance what the research has and the first report missed: appeal, jurisdiction by holder of the place, audit and rotation of officials, ways unrest ends, remission of dues, works that blunt disasters, lot, acclamation and electors. | G3-038 (content-gap page, R3; content-and-events parts 02, 05, 07, 08) | Recorded |
| Show the player, on the sheet, that the strongest motive (regard) takes no account of the odds, or decide knowingly that it should not. | G1-067 (D) | design idea; written down nowhere else |
| Replacement pass conditions that could be shown false for each requirement, for example a played seat offered two or more candidates at each scale where taking the second changes a cell by season end, every verb named by one scale row with every band folding once, and identical cast profiles giving zero difference with a scruple striking a choice. | G1-086 (S5, stage5/conjuncts.md on the private page) | owed design card for the next plan; written down nowhere else |
| A done test for the next plan: a nonsense swap changes the acts, and one contest is met and one lost. | G1-087 (FB-B) | proposal; written down nowhere else |
| Add a test that a person holding no office hears of events and can act, since the player may start without a seat. | G1-088 (FB-B, the sixth test of PR #771) | owed test, whether v17 carries it is unchecked; written down nowhere else |
| Lever for character mattering more: cutting the weight of liking and of circumstance together to a fifth was trialled (two seasons, two seeds); it brought no more new verbs than chance, cut forging sharply and raised refused oaths, so the verdict was livelier but less purposeful. | G2-002 (design/choice.md §6) | trial result, not adopted; written down nowhere else |
| How much character should matter: leave the weights and fix the prompts first (recommended), shrink liking and circumstance together, or let character scale what a circumstance is worth, which touches every verb and needs its own design. | G2-003 (design/choice.md §6) | open design choice; the third option is written down nowhere else |
| How to measure a later change to choosing: redrawing chance alone adds and drops several verbs, rows compete so test one at a time, compare a matched pair against redraws with a list of what is crowded out, and do not count hand-built tests for R-05. | G2-016 (design/choice.md, critique.md; VD 03_order §1, 04_choice §6) | recorded |
| Design the core political verbs held for Jordan: pardon, the peace offer, who may declare war, insult as grounds, theft and which decree takes precedence (H-261). | E1-028 (integration review H094; v16 section 11; v17 L6, BONDS/4, WAR/6, WAR/1) | owed design; recorded. Part has since been lifted (ED-FA-0080 covers pardon) |
| Design theft, and the making and losing of kit (B31), so there can be crime and supply. | E1-034 (v16 retirement message ("not scheduled then or now")) | owed design; recorded |
| Heed the graded judgement of the plan: it would repair an engine and not yield a game, it had no way to show that a ruler's choice matters more than a bystander's and it had no route to holding territory. | E1-052 (state-of-the-union reports/FABLE.md sections A, B.6 and G, via v16 text only) | design warnings; not checked against v17; written down nowhere else |
| Build the player's seat in Godot early, as a client driving the Python engine, as the cheapest way for Jordan to play and judge. | E1-064 (state-of-the-union godot_decision.md; registers/editorial_ledger_go.jsonl (ED-GO-0010)) | decision recorded; whether v17 schedules it is unchecked |
| Design what lies outside the nine requirements before calling the game shippable: saving, onboarding, character creation, procedural generation, endings, pause and zoom. | E1-087 (integration review H247; v16 retirement message; v16 section 11 (C3 ruling)) | recorded |
