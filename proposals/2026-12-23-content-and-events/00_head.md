# Content the game lacks, how content reaches play, and the order to fill it

## Status: PROPOSED (2026-12-23). Lane: IN, touching all. Reference under CLAUDE.md §0.05; it builds nothing. The v16 plan is spent (`registers/handoffs/HANDOFF_IN.md`), so this is input to the next plan. Merging it ratifies neither its order of work nor its card design.

| file | holds |
|---|---|
| this file | the finding, how content reaches play, the order of work, the decisions that are yours |
| `01_events_and_decks.md` | events no character causes, the card deck, strife, counts |
| `02_gaps.md` | what is missing, system by system, with its owner file, scale and step |
| `03_verbs.md` | what each of the 75 verbs lacks |
| `04_first_content.md` | a first set of actual cards, offences, orders and occasions |

## 1. The finding

The season loop has working machinery for courts, orders, war, news and office. It has little content
that tells the world when to use that machinery or what follows. Three cases:

- Several kinds of hearing are written and work when set up by hand. No court sat in the runs.
- Each harvest records how good it was, and people in the place learn it. A failed one gives nobody a
  reason to do anything.
- A deck of six cards ships. One is drawn as the world is made; a review found the drawn card changed one
  act in 972 in one run and none in 995 in another.

## 2. How content reaches play

A piece of content counts when all six hold:

1. **Written** in a data file the game reads, or one place in the code.
2. **Loaded.**
3. **Called up** by something in the world.
4. **Used** by a character, a group or a world step.
5. **Carried forward:** the result is written and something later reads it.
6. **Met:** the character a player runs, who is usually not a ruler, can hear of it, ask about it and do
   something of their own about it.

### Where content enters

| entry | what it can add by data alone | what it cannot do without new code |
|---|---|---|
| **world build** (`boot/realm.py`) | people, places, sites, offices, stores, ties, documents, aims, the six tensions | anything that happens later |
| **the world's own step each season** (`loop/matter.py`) | change to harvest, stores, building condition, bodies and travel | a new letter, office, tie, opinion or date: the write table (`write_matrix.yaml`) forbids it |
| **characters' choices** (`decision/`, `loop/resolve.py`) | verb rows, weights, hearing types, and reasons to act built from facts the game can already read | a new effect, or a reason built on a fact nothing reads yet |

### What turns news into an act

News reaches a person who was there, who holds the thing that changed, who is bound to someone involved,
whose office covers it, or who lives within the announced reach of that kind of event. On its own, news
raises only the general acts a person would consider anyway. A particular answer needs an **occasion**: a
row in `rosters.yaml: occasion_answers` saying that a person who holds this kind of fact has a reason to do
these verbs. Most content is wired to play by such a row. In a trial, a louder "harvest failed" event told
77 people over two seeds and not one act cited it.

## 3. How a step is judged done

Each step is read against a control: the same seed with only the new row removed. It passes when, in 2 of 3
seeds:

- the act is about the affected person or place;
- its actor held the new fact;
- it was carried out and not refused;
- it does not happen in the control;
- something it changed is read in a later season.

The number of refused attempts is reported beside it. That an act cites an event is not enough: an act
carries whatever event raised the question, so a citation can arise by accident.

## 4. Order of work

| step | builds | needs | done when |
|---|---|---|---|
| 0. **Two repairs** | `restore` and `revoke` are chosen again (both work when chosen and are always outscored, `verb_premise_check_part11.md`, PR #770; the fix belongs with that verb work); sending a person on an errand no longer creates a warrant for that person | the verb work, for the first | a worn building is restored by its holder; an errand yields no warrant |
| 1. **A bad year is foreseen and answered** | the `dearth` occasion: a harvest failed and the stores will not last | nothing | the holder moves or buys grain, or the residents petition, before the stores run out |
| 2. **A case is heard** | the case's own judge has a reason to call a sitting; the accused and witnesses learn the date; the court is chosen by the judge's seat; one source for the sentence; then the offence list | a bench that hears its sitting has met (PR #770, finding 3); a sitting that can be called and held in one season (PR #769, part 4 item 6) | a case opened in play is decided at a dated sitting and the sentence limits what the convicted can do next season |
| 3. **Orders name deeds** | order kinds; remission of dues | 0 | an order is obeyed as the deed it names, and a refusal is recorded as a refusal of that deed |
| 4. **Aims, old wrongs and starting strife** | one home for aims; a card effect that puts a fact in someone's head | nothing | a character acts on a wrong seeded at the start, and does not in the control |
| 5. **Season cards** | weather, then disease, then foreign instructions, then the Southernmost's places and the tear | 1; 0 for the tear | each drawn card is followed by an answering act |
| 6. **Counts and war endings** | bands that change what people may choose; terms of peace | 2, 3 | a band crossed leads to an act that was not available before; a war ends by characters' acts |
| 7. **Offices, allegiance, kin** | local officials; a side for each group; families | 3 | a group takes a side; a local office decides something |
| 8. **Goods, works, armies** | making and carrying; works declared in play; armies that fight | 3 | a good made in one place is used in another |

Steps 1, 2 and 4 open the three routes the rest uses: an occasion, a sitting, and a seeded fact.

The first thing to measure in step 1 is how often its condition is met at all. In three runs, hunger was
seen 20, 13 and 14 times, and 0, 1 and 0 of those were in a territory whose harvest had failed that season.
If full stores nearly always cover a single bad season, the occasion will seldom arise, and the drought
card (step 5), which lasts a year, is what gives it force.

## 5. Decisions that are yours

| question | what differs in play | recommendation |
|---|---|---|
| Should each world start with an old strife wrong? | With: each world opens with a different grievance that people act on from the first season. Without: strife starts only when someone does something, and some kinds never start | yes, as starting cards; no strife cards during play |
| Does weather by itself unsettle the realm? | If yes, a famine raises turmoil even where nobody acts, and counts twice where people riot. If no, only what people do about it counts | no |
| How does a settlement group answer a charge? | The groups are more than half of all actors and cannot be tried | they are not tried; once local offices exist, the place's leader answers for them |
| Do foreign powers act through envoys and trade, or also with armies? | Armies need a commander, a place to stand and a way to raise them, none of which exist for them | envoys and trade for now |

All other content is drafted, shipped switched on, marked as an assumption and listed for you to correct, as
the spent plan provided (§1.2 pt 2 of v16).
