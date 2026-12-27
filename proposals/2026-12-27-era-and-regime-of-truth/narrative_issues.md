# Story and legibility: the issues, collated

> Its issue rows on era were written before the director corrected the meaning of era and regime. The director's words are at the end.

26 to 27 December 2026. Code read at 303638db (`engine/`, `modules/` unchanged on main since). Nothing built or changed.

## What was asked

- "collate all issues, organize, pass to Fable to adjudicate how to resolve all of these issues that are not covered by building out strife deck"
- "work from era regime strife arc story event modes alongside decision making and faction affiliations and ambitions"
- "probabilistic narrative biases at differing scales designed to harness narrative for legibility"

## Sources

| key | what |
|---|---|
| RUN | `narrative_report.md` (this folder): three unprompted runs of 6 to 7 seasons, 24 forced arc steps |
| DECK | the strife-deck check of 27 December and its Opus critique |
| REV | `audit_data/findings_story.md`, branch `claude/audit-story-1798254000` (older game code, 99fcb21e) |
| FC | `open_rulings/audit/findings_c.md`, branch `claude/open-rulings-1798319027` (older code) |
| ST | `open_rulings/state/issues/choice.md`, branch `claude/state-for-v19-1798319027` |

"v19" means the proposed workplan on branch `claude/v19-plan` (45254cf55): one critic has read it, it is with Jordan, it is not adopted, and nothing in it is built. "Card" is one of its pieces of work. A card named below was found by reading the card, not by running it.

**What the strife deck would cover** (season-and-time model part 12 B4, proposed, not ratified): a standing trouble (hunger, war, occupation, empty or disputed office, unanswered petitions or cases, refused orders, creed quarrel) gives the right office holder an occasion to call a gathering, and tells those the news rules reach. It never acts for anyone. It has no column for a death or a duel. v19 did not build it when this was collated; it added a card, GATHERINGS, at 03:33 UTC on 27 December (91cf2e8db). [CORRECTION: the trouble list it needs already exists, `world_q.troubles`]

## A. Event: a single thing happens

| # | issue | evidence | already answered by |
|---|---|---|---|
| A1 | News of a great blow does not reach the injured. A lord is not told their town is seized; a death reaches only those present or told | DECK forced test: Duke Vaynard heard nothing of march, arrival or seizure. REV faults 1; thread 6 | v19 NEWS (riders), AFTERMATH |
| A2 | Once told, there is nothing to do about it: no occasion answers a death, a defeat, a lost town or a discovered plot | `rosters.yaml: occasion_answers`; REV fault 1: of 65,236 acts none set off by a death or a plot | v19 AFTERMATH (death, defeat, lost town). A discovered plot: not found on a card |
| A3 | Outside a declared war a lord has no answer to a seizure | DECK critic: `queries/world_q.py:7341-7355` | v19 AFTERMATH, WAR AND PEACE (check) |
| A4 | A seizure *ends* the occupation trouble that would call a card | `queries/world_q.py:11744-11761` | none found |
| A5 | Events that set off any later act through memory: rulings 9 of 22, battles won or lost 7 of 32, duels yielded 3 of 54, seizures 1 of 20, deaths 0 of 4, all other events 5 % | RUN data | as A1, A2 |

## B. Story: one act answered by another

| # | issue | evidence | already answered by |
|---|---|---|---|
| B1 | Little follows from anyone else: 0 to 36 % of four leads' successful acts follow from another's act | RUN | partly AIMS, AFTERMATH, STRAWS |
| B2 | An act does not record what really prompted it, and the reason shown is often the die | RUN; REV fault 8 (chance decided 66 to 70 of 100 choices) | v19 WORDS records the deciding term |
| B3 | News mostly leads to passing it on: of acts answering another person's act, 62 to 69 % were set off by news, mostly telling or lying | RUN | none found |
| B4 | Few stories end; in none of the nine threads does the wrongdoer have to face the harm | REV question 1 | v19 COURT, SENTENCE, MOTION, RISING (ends for some chains) |
| B5 | Blows do not stick: the near-dead plot and duel within days | REV fault 6 | v19 WOUNDS |
| B6 | The dead are still spoken to and sworn to | REV fault 5 | not checked (v19 TELLING or LIES may) |

## C. Arc: one person or place over a long stretch

| # | issue | evidence | already answered by |
|---|---|---|---|
| C1 | Half of all aims are thrown away in one season to use up letters | ST CHO-002 | v19 AIMS |
| C2 | A person's own want can hardly be met or lost and carries almost no weight (about 1 choice in 80) | ST CHO-012, CHO-013; v19 WANTS | v19 WANTS |
| C3 | Sample arc steps that never happen even when forced: Baralta claims the throne (0 of 60, loses the draw), Vaynard releases Maret, Vaynard's understanding of the Thread | RUN | v19 re-forces them after wave 3 (WLD-014); no card changes them by design |
| C4 | No carrier for what the sample arcs turn on: cultural drift forcing a crisis, a constraint with several costs, a closing reserve, stages of knowledge, a loyalty gauge, violence interrupting a hearing | RUN | v19 leaves out: "designs nobody has ruled" (WLD-015) |
| C5 | Few people have a story of their own; a quarter of the cast do not read as themselves | REV question 2; v19 WLD-027 | v19 reads it over long play only |
| C6 | Nothing in the game reads arcs; arcs are read after the fact and given nothing of their own | part 10 table; ED-IN-0225 as cited there | none, by ruling |

## D. Strife: a trouble between people

| # | issue | evidence | already answered by |
|---|---|---|---|
| D1 | Strife threads open and do not conclude (7 opened, 0 concluded in four seasons) | content proposal `01_events_and_decks.md` §5 | v19 RISING, WAR AND PEACE (part) |
| D2 | A plot ends in nothing; a riot changes nothing about who rules | FC O3, O6 | v19 MOTION, RISING |
| D3 | Computed rulers never offer peace; agreements bind nobody | FC B1, C2, C3 | v19 FORMS, AGREEMENTS, WAR AND PEACE |
| D4 | War has no shape: walk in, no rally, no suit for peace | REV fault 7 | v19 TOWN WALLS, AFTERMATH, WAR AND PEACE |
| D5 | The trouble table and the called cards are unbuilt and in no plan | DECK | **the strife deck itself (excluded from this adjudication)** |

## E. Regime and era: who governs, and what the time is called

| # | issue | evidence | already answered by |
|---|---|---|---|
| E1 | [CORRECTION: first listed as unbuilt] The span reader exists (`harness/spans.py`, 24 December) and reports eras, regimes, strifes and arcs. Its story column is empty: it does not link the prompts acts record | run, seed 0, one season: 0 stories | none found for the story linking |
| E2 | The form of rule has no record, so a change of constitution cuts no regime | v19 WLD-022 | left out of v19 |
| E3 | Stakes run down: the first season is the most eventful; new wars and plots dwindle to nothing by season 11; this reverses the ruled ratchet | REV fault 2; ED-IN-0339, ED-IN-0341 | none aims at it directly; v19 wave 4 only reads long play |
| E4 | The ruler promotes the people making war on the Crown | REV fault 3 | not checked (MOTION, ORDERS do not obviously cover it) |
| E5 | The stage empties: nobody born, arriving or coming of age; seats stay empty | REV fault 12 | v19 SUCCESSION, JOINING |
| E6 | Eras may read as troubled from closed paperwork; quiet seasons miscounted | v19 WLD-050, WLD-066 | left to long play |

## F. Decision making

| # | issue | evidence | already answered by |
|---|---|---|---|
| F1 | Feeling toward a person dwarfs goals and office in what decides an act (1,953 against 14 of 4,246) | part 12 B6, quoting PR #772; ST CHO-012 | v19 WANTS (part) |
| F2 | About half of choices are exact ties; the form of an agreement or decree was picked by list order | ST CHO-017; FC B1 | v19 FORMS, DRAW |
| F3 | The same few gestures repeat: forging, "the King is dead" | REV fault 10; ST CHO-004 | v19 LIES, FORGERY (check) |
| F4 | A scruple never stops anyone (switched off) | ST CHO-014 | v19 SWITCHES |
| F5 | **Bias by narrative scale is half-built and never tested.** Permitted by ED-IN-0352 (weight decisions, never dice, targets, pools or draws); the thesis T1 ("Without probabilistic bias, we will likely struggle to have enough events cohere at both depth and breadth") is "kept as design intent, tested by CR-103, not ruled", and CR-103 is unbuilt. Built today: a stake in a strife orders which question is answered first (`flow_salience_gain=0.5`), and the credit given to what one is told shifts with shared affiliation (`regime_gain=0.5`). Part 12 B6 proposes an order of weights: era < regime (office) < strife < arc (own aim) < story (just done to me); not built | `registers` ED-IN-0352; `data/fixtures.py`; `proposals/2026-11-12-subsystem-audit-suite/audits/30_ERAS_REGIMES_STRIFE_AND_MOMENTUM.md` | none in v19 beyond C6's order inside WANTS |

## G. Faction affiliations and ambitions

| # | issue | evidence | already answered by |
|---|---|---|---|
| G1 | Built factions can be left but never joined | FC B6, C4 | v19 JOINING |
| G2 | People pledge themselves to pieces of news, not causes | FC C6; REV fault 11 | not checked |
| G3 | Loyalty to a creed is fixed at the start; no ruler's deed moves it | FC O8 | none found |
| G4 | A friend is treated like anyone else | FC C7 | none found |
| G5 | Most offers of friendship, service and plot go to people who are not there | FC B5; ST CHO-001 | v19 NEWS, OFFERS (check) |
| G6 | Some ambitions are met before play begins, or name places the person never heard of | v19 WANTS | v19 WANTS |

## H. Legibility: can a reader follow it

| # | issue | evidence | already answered by |
|---|---|---|---|
| H1 | What people say has no readable content | RUN ("Yrsa Vossen failed to forgive") | v19 WORDS |
| H2 | The chronicle shows one line in four seasons, blank names, raw ids, and does not follow cause | RUN; REV fault 4 | v19 WORDS, PAGE |
| H3 | Nothing marks a great event as larger than a small one | REV question 7 | v19 WORDS |
| H4 | A case opened in play cannot name a court, so royal findings and excommunication cannot happen unaided | RUN | v19 COURT NAMED |

## Limits

- [GAP: older code — REV and FC were run on 99fcb21e; their figures were not re-run]
- [GAP: scope — only issues bearing on story, legibility, choosing, factions and ambitions; v19 part 6 holds the whole game's list]
- [ASSUMPTION: v19 coverage is what the card's text claims; none is built]

## Your words on era, 27 December (not yet in the decision ledger)

- "we have previous discussions of eras throughout repository proposals. it is not supposed to be a binary labeling of peace vs war, but an overall long-term \"idea\" of the peninsula"
- "era impacts every single rung of play even if it's indirect or a light touch"
- "interrogate the word \"era\" in English"

These correct the era rows in this file and in `narrative_adjudication.md`, which treat era as a peace-or-war label or a single weight on choices.
- "and then we have \"regime of truth\" as per Foucault which is the sense we are using (this is difficult for you so use Opus carefully and do not pattern match)"
- "have Fable work top-down from era and regime (of truth), using these interrogations and etymologies and philosophy, and ensure that strife arc story are properly fitted within it followed by robust analyses of how these temporal systems of meaning/event interact with all rungs of play"
- On the recorded 24 December answer "regime is the government": "lol that probably wasn't me but doesn't matter. regime of truth!!!"
  So regime is read as Foucault's regime of truth. The same recorded line also answered three other questions (smaller spans hold harder; when a trouble is resolved; the game ends once peace has held), which are therefore doubtful until confirmed.
- "have Opus interrogate discourse, hegemony, antagonism in context of Foucault as well as post-marxist theorists like laclau and mouffe as supplement to regime of truth"
- "fable will then critique the Opus products on regime of truth alongside its supplements"
  Order: the two Opus reports; Fable's critique of both; Fable's top-down work from era and regime of truth; one Opus attack; then shown.
- "Yes, good. Ensure that you properly interrogate each scale against each rung as well as flows both upwards and downwards across rungs." (confirming the session's aim as stated back)
  Check for the Fable work: every one of the 5 scales (era, regime, strife, arc, story) against every one of the 8 rungs (person, hearth, community, settlement, territory, province, duchy, realm), 40 pairings, none left blank; for each scale, what moves up the rungs and what moves down, each with an example from play and whether the game has a way to carry it today.
- "furthermore, interrogate our game's sense of time--days, season, events--against these five scales."
- Ruling (verbatim): "hegemonic politics would be concerning faction ideologies across Einhir vs Altonian politics, Einhir caste, religion :)"
  Read as three contests in which factions' ideologies compete: the Einhir against the Altonian political order; caste among the Einhir; religion. It sits with the 8 November cohort ruling (settlements carry cohorts for caste, Einhir revival against the Church and the Altonian system, and faction allegiance), which is how these contests reach a settlement.
- Examples (verbatim): "antagonisms per laclau mouffe would represent discourses like the Einhir Revival Movement taking place in a territory that is church dominant for example or caste system social justice advocates"
  To test in the design: whether these are antagonism from the start or become it when the dominant order bars what they are (a rite forbidden, a caste closed), as against refusing a demand it could grant.
- The structure (verbatim): "discourses--the different realms of meaning upon which conflict foments as per religion/politics/identity alongside other ideas of how to order society, how a person should conduct themselves, how families should be, what ethics and duties demand, etc--are consequently a framework upon which you can have a faction regime of truth as well as the overriding thrust of all these collating en masse within an era"
  Points to test: a regime of truth held by a faction against Foucault's society-wide one; whether an era's thrust is what prevails in each realm of meaning or an average of them.
- "yes, people are subjected and subjectified through regime of truth"
  To test: subjected (what is required of a person and can be done to them) and subjectified (who they come to take themselves to be) as two separate effects; whether the second can work through what a person holds, so that no hidden weight on their choice is needed.
- "or within it indirectly, really,"
  A regime of truth reaches people directly and indirectly: through what is open to them, what those around them do and take for granted, and what never occurs to anyone, whether or not they know of it. Requirement: show both, at every rung.
- "era is likewise the overarching idea within which these regimes compete"
  So the era is both the frame the regimes compete inside and what their competition adds up to and can change. [ASSUMPTION] This answers the supplement report's third choice as one shared idea with rival meanings, not a separate age for each side.
- "eras aren't defined by \"winning\" regimes of truth so much as they provide the discourse place within which regime of truths contend for hegemony and influence, and the era is the absolute value sum of these--a weighting of two perfectly contradictory ideas doesn't equal 0 as it instead equals TWO since that would be the difference (if we use -1 to 1 tho) that would demonstrate the amount of discursive conflict and contest"
  To test: adding sizes (+1 and +1 gives 2, as +1 and -1 does) measures how charged a question is; only the gap between positions (0 against 2) measures how contested it is. The design should carry both, per realm of meaning, and say how each regime's reach weighs its position.
- "if both hold +1 then that is a static given thing that is not a contested aspect of an era, therefore it isn't a defining aspect of era as it is not a driver of change/turbulence/strife!"
  RULING: an era is defined by what is contested. Measure the gap between positions; agreement does not count toward it. Shared givens act on people through the regime of truth and enter the era only when someone breaks with them.
- "the phrasing \"now share\" indicates a change of state."
  So a belief newly shared is a change and does define the era. The gap alone is not enough: a closed contest and a thing never contested both read zero. The design must carry how each gap has moved over time (open now, opened, closed).
- "I am trying to say that eras are known for their major changes of state for principal fundamental hegemonic tenets of what it means to be within that era"
  RULING: an era is known by major changes of state in the principal, fundamental hegemonic tenets of what it means to live within it. Lesser contests belong to strife. [ASSUMPTION] The first candidates are the three contests named for hegemonic politics: Einhir against the Altonian political order, caste, religion.
- "I hope you have a better idea now of why era and regime of truth are so important and should be helping curate narrative from emergent events"
  Purpose: era and regime of truth curate narrative from events that emerge on their own.
- "yes" (27 December), to this account: the regime of truth decides what an event is; the era decides which events count; together they connect events; curating is choosing what is noticed, what it is taken to be, who must answer and what is remembered, while events still come from what characters do and the dice are left alone.

## Rulings, 27 December, answering the unified account's three choices (verbatim: "1 Replace / 2 Yes / 3 Public and carried")
1. Replace the ratified 4 November wording of "era" with: the space in which regimes contend, always present, known by changes in its tenets.
2. The game cannot end while a principal tenet is held shut by force against most of those ruled.
3. The era works only from what is public and what is carried to people: no adding up of private convictions, no unseen pressure inside a choice. [Assumption: town crowds are counted.]
- "pull existing code about these systems as well as character decision making / have Fable interrogate these based upon the work from this session in order to figure out how to rewrite code accordingly for the game so that we achieve the narrative influences we are desiring"
