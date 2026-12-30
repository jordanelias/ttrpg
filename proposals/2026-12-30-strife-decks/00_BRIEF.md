# Strife decks: the brief

## Status: PROPOSED, work in progress. A brief for a design session, not a design. Lane WR.

## 1. What Jordan has ruled (30 December 2026, verbatim)

1. "we not only need strife primitives, but the framework around them. We have primitives and then we have things like
   category A, B, C etc under which the different kinds of strife are discussed. so this strife system not only needs all
   of these primitives/cards, but it needs a way to understand those cards as being part of decks ie categories of
   strife. so if we have strife cards about succession , then we want the game to understand the overall framework of
   succession strife so that we can exert our probabilistic bias and help construct narrative legibility a priori"
2. "Yes, there is card/primitives overlap among decks"
3. "Yes, multiple decks/categories of strife can co-exist alongside each other"
4. "Probabilistic bias as top-down influence in terms of what gets presented for choosing for characters and offices such
   that they are gently funneled into participating within these decks"
5. "Thresholds based on game state, which can occur from clear cut events, trigger the "playing" of a strife card such
   that the strife is made known to the world and pulls those within its vicinity towards itself"
6. "This means that the game needs to keep track of game states concerning the different strife decks. for example tracking
   subsistence/famine over time, successors when a death/resignation/coup occurs for a line of succession etc"
7. "Interrogate each deck for game state candidates to be used for calculating thresholds. Ensure you look at all rungs of
   play as well as all faction capabilities and settlement logistics"

The next three came later the same day, relayed by the coordinating session:

8. On whether decks that only help a player understand are worth having: "Easier to follow = more legible narrative."
9. "We can use the categories that gauge events and indicate likelihoods of what kind of strifes are developing"
10. "Strife needs to be biasing what possibilities are available and possibly even gating it. Strife should have an URGENCY
    associated to it--characters with seats are typically compelled to handle it as fast and as well as possible lest their own
    positions let alone their faction be jeopardized"

Ledger row: `ED-WR-0126` holds 1 to 7. A row for 8 to 10 is owed; its wording is in the pull request. They are settled: do not ask
them again. Ruling 10 overrules any line in these files that says no option is ever taken away.

## 2. Two deliverables

**A. The deck states (ruling 7).** First an inventory of every state the game can read, at every rung: person, crowd,
house, office, settlement, territory, province, duchy, realm, outside powers. All faction capabilities, faction by
faction. All settlement logistics: food, stores at each tier, land and works, levies and dues, people, roads and news,
walls and garrisons, order. For each: where it is held or worked out, whether its course over several seasons survives,
whether it varies in play. Include what unmerged branches add. Then take each deck in turn against the whole inventory,
not only the obvious rows: candidate states at each rung; for each, held, can be worked out, or missing; whether it builds
slowly or is crossed by one clear event; which cards it would play; what a player would be told. Rank the candidates and
reject weak ones with the reason.

**B. The framework.** A deck as something the running game knows: opening, carriers, cards by stage, branches, endings,
decks it passes into; the position of an open strife; how a card is played, becomes known, and draws in those near it (place,
then ties); the lean on what is presented to characters and offices; how several open decks combine; how it reads to the
player. Succession worked through in full, with one card crossed by slow build-up and one by a single event.

## 3. The decks: the strife study's nine categories, by its names

A first placement of the 44 cards, by the coordinating session, from what each card says. Correct it freely.

| deck | main cards | also draws on |
|---|---|---|
| A. Subsistence and environment | The empty granary, Bread at the gate, The hungry province, The lean year, The realm goes short, Whose granary is full, The fever town, The fever road, The spreading ruin | The town in arms, Petitioners at the gate |
| B. Succession and dynastic disputes | The vacant chair, Seats unfilled, Two claimants, By blood or by deed, A child in the chair | Blood between two houses, The oath given back |
| C. Fiscal and monetary grievances | The dues withheld, The uneven levy | Whose granary is full, The writ defied, The long muster |
| D. Governance, privilege and constitutional conflict | Petitioners at the gate, The province unheard, The assize, The circuit, The writ defied, The charter broken, The officer they want gone, The ruling nobody keeps, The oath given back, Blood between two houses, The failing town, The failing province | Two claimants, The dues withheld |
| E. Foreign rule, conquest and territorial contest | Under another's banner, A province held, The town not given up, What the garrison did, Terms sought, The council of war, The prisoners of the war | The town in arms |
| F. Religion, doctrine and communal identity | The Church asks for ground, The Church takes ground, The disputation | The ruling nobody keeps |
| G. Social order, servitude and status | The town in arms, The province in arms, The plea of those held lower, The town that remembers a death | The uneven levy |
| H. Military mutiny and unpaid or overextended armies | The long muster, The company will not march | What the garrison did, The council of war |
| I. Persecution, coercion and civic purity | none of its own | The ruling nobody keeps, The plea of those held lower, The town that remembers a death |

Keep all nine and their names. Thin: I has no card of its own; C has two, though it is the study's largest category, with
nothing on debt or unpaid soldiers; H has two; The disputation waits on its reader.

## 4. What holds, and what must be faced

- `ED-IN-0352` ruling 3 stands: a lean acts on what is offered, never on an outcome, an obstacle or a draw. No option a
  person would otherwise have is taken away. J-6: never lean towards revolt. No written chains (v19 part 8, 5.1).
- `ED-WR-0124`: nobody is moved by a trouble they have not heard of. The played card is the news.
- `ED-WR-0122` counts only troubles opened by an event, bar three exceptions. Ruling 5 is wider: say in one sentence how it is
  amended. Whether private grievances are among the states summed: recommend from `ED-WR-0118` and J-4.
- A value is worked out from the record, and stored only where its history would otherwise be lost. No single score for all
  strife; each state is named, so the player can be told why ("three hungry seasons and an empty store").
- An earlier pull of this kind, the "within your strife" mark, moved almost nothing (v19 part 8, section 0). Say why this would.
- The aggrieved gathering and the lord's defiance (7 December design) were built, never fired in three worlds and were deleted
  at `e42b2df33`. Do not rebuild them unexamined.
- The study finds its categories mostly alike in the middle: only A and B have distinctive moves. They differ in occasion,
  carrier and ending. Say which parts of a deck rest on it and which are our design.
- What a first look found: a town's hunger has a beginning and an end in the record (`world_q.hunger_since`), and no trend was
  seen; an heir is worked out only after a death (`gate.heir_of`); no act named for resigning or a coup was found.
  Succession is being built on `claude/v19-joining`: do not plan it twice.
- `ED-IN-0601`: as small and simple as possible without losing robustness.
