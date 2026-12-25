# Events no character causes, and the deck that carries them

## Status: PROPOSED (2026-12-23). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

## 1. What is ruled

- A change to peninsular human society comes from a character's choice. Weather, powers outside the
  peninsula and tears in the substrate are events that act on the world (your ruling of 2026-08-31,
  `proposals/_session_provenance/2026-08-31-fable5-review/v2/THE_PARTITION.md:1-4`).
- Events that no character causes are needed, with event decks, and perhaps a strife deck (ED-IN-0517,
  which also strikes the October 2026 "no").
- Each world starts with an old grievance, at the start only (ED-WR-0077).
- A card never chooses or acts for a character (ED-IN-0517, recorded there as an assumption).
- Some starting state is drawn, small and bounded (A-50). The past runs five years before play (A-51).
  New business may be dealt to a seat when it convenes, once a test shows that start cards run dry (A-52).
- Stored counts belong to the game; they gather events and bring about behaviour (ED-IN-0343, ED-IN-0345).

## 2. What the game does today

| | state |
|---|---|
| the deck | `engine/season/tensions.yaml`: six cards, one drawn as the world is made. A card can give named people an aim or raise or lower one territory's harvest, and nothing else |
| harvest | drawn for each territory each season, with a regional good or bad spell lasting a year. The result is recorded and residents learn it. Nothing gives anyone a reason to act on it |
| disease | each person has a chance of illness each season, higher when hungry. No outbreak in a place |
| the tear | the spread of breakage to neighbouring territories is written and switched off (`wound`, `lattice_coupling`). Its source is a single broken harbour standing in for the whole Calamity site. Switched on in a trial, decay reached two bordering territories within four seasons and no one responded |
| foreign powers | Altonia has three characters in the realm, among them a frontier governor (the Katepano); Schoenland has one, with no office. Neither has an army |
| counts | Church influence and turmoil are calculated from the record of events; only test tools read them. Triggers built on them were removed on 2026-12-17 because they shipped switched off (commit `245bd401d`) |

## 3. How a card reaches play

1. **Written** as a row in the one deck file.
2. **Drawn** as the world is made, or in a season by the step that already makes the changes no character
   makes, using the world's seed so the same seed gives the same draw.
3. **Changes** only a physical or outside fact, one the write table permits that step to change.
4. **Learned:** the change is announced as a named kind of event, so the usual rules put it in the heads of
   those who could know. An announcement must change something or point to the event that did.
5. **Answerable:** an occasion row turns that knowledge into a particular act.
6. **Met:** an ordinary character in the place can hear it, ask someone about it, and has at least one act
   that is theirs: tell, petition, give, tend, leave.

A card lacking any of these is refused when loaded or fails its test (`00_head.md` §3).

## 4. The families

| family | drawn | may change | who can answer |
|---|---|---|---|
| **tension** (the six that ship) | as the world is made | aims; harvest strength | those whose aims it sets |
| **strife start** | as the world is made | what someone knows of an old wrong, and their aim about it | that person, then whoever they tell |
| **weather** | season | the year's spell; stores; a building's condition; how long a journey takes | the holder of the place (`transfer`, `exchange`, `restore`); residents (`petition`, `migrate`) |
| **disease** | season | bodies; numbers in a group | kin and households (`tend`, `move`); a captain (`discharge_troops`) |
| **tear** | season | building condition and bodies near a broken site | those who see it (`examine`, `research`); the Church (`utter`, `open_case`) |
| **outside** | season | instructions reaching a foreign power's person in the realm; stores where a cargo arrives or fails to | the envoy, who may deliver, soften, delay or sell them (`tell`, `issue`, `conceal`); those addressed; anyone who meets the envoy |

The harvest is not a card: it is drawn already, and a second drought on top would count one bad year twice.
A drought card changes the year's spell and leaves the harvest to the draw.

A foreign power acts through its people, who can be met, bribed, watched or arrested. Instructions that
reach the envoy alone need a way for an event to inform one person; whether the current news rules allow
it is the first thing that card must show. Foreign powers get no armies for now (ED-WR-0079).

**Limits.** At most one season card in a territory and three in the realm each season; a card does not recur
in a territory for eight seasons; the card's name is written into the record of the change, so recurrence is
read from the record. A family drawn k times a season needs at least k² eligible cards, so a family drawn
once needs one `[ASSUMPTION; medium; all these numbers are yours to correct]`.

**Rules for a card.** A season card names a kind of place or person and never a particular one. A start card
may name a faction or office and is marked as doing so. Degree of severity uses the one four-band scale.
The text of a tear card describes what is seen and gives the substrate no will or answer.

**Sources for subjects and text.** `research/historical_concerns_action_catalogue_v1.md` (about 94 sourced
cases and 12 chains: drought, famine, plague, earthquake, blockade, siege, coinage, succession, trade);
`proposals/grounded_event_card_deck_v1.md` (about nine full cards survive of 58 claimed); the 28-card
settlement deck in `.designs/`; `.audit/2026-07-12-governance-compendium/`. Their situations carry over.
Their effects were written for numbers the game no longer keeps and must be rewritten.

### The Southernmost, where the tear is

The Calamity is the site of a former populated region (ED-WR-0076): the Southernmost, Askeheim on the map,
where the Einhir ran the network of sites whose failure it was, some two centuries before play
(`canon/03_canonical_timeline.md`). Their cities still stand in its ground, and nobody lives in them.

| ground | what is there |
|---|---|
| **locked** | becoming has stopped: whole cities, bodies undecayed, nothing changing with time (`canon/philosophy/08_history.md` §8.5) |
| **snapped** | things crumble when touched; being there does harm |
| **oscillating** | breakage that keeps forming; the source of what spreads north |

It is entered from two gates, Oastad (Varfell) and Stillhelm (Crown); the sea approach is closed. A visitor
without the sight keeps little of what they saw: an expedition, its stages and this forgetting are designed
in the first compilation (`compilation/stage4_southernmost.md`, at commit `98be85367`) and in
`southernmost_v30.md`, set aside as reference. The southern Einhir, mostly in Varfell's lands, carry the
blame for it.

So the source of the tear is these places, not one building. The game needs them on the map, something a
person can find there and bring back as knowledge, and the spread starting from the oscillating ground.

## 5. Strife

Strife is read from what happens: taxes refused, fields fought, rival claims. The season loop already uses
it, to order what people attend to and to colour contests between the parties. No card should raise strife
during play; that would do by draw what characters do by choice.

Some kinds of strife can never begin, because their occasion does not exist in a freshly made world: a
people under a burden, a servile population, an unpaid army. Each world therefore starts with an old
grievance (ED-WR-0077). The design for it is a **strife start card**: one is drawn beside the tension, and gives a named person a wrong they already know of and an aim about it. An aim
alone is not enough; the person has to hold the fact.

It needs:

- the nine categories of strife written as data (they exist only in prose);
- a card effect that puts a fact in someone's head;
- one draw per family, so strife cards do not crowd out the tensions;
- a check against the grievance trigger, whose threshold was set on the footing that no starting state
  trips it.

Endings are needed with openers. Seven strife threads opened in a four-season run and none concluded.
Terms of peace, pay for soldiers, relief and a suppressed riot that counts as an ending belong to steps 1,
3 and 6.

## 6. Counts and thresholds

A count reaching a band is an event of its own, learned and answered like any other. For Church influence,
the Church's officers gain the occasion to seize; nothing seizes for them. The removed triggers can be
recovered from the commit before `245bd401d`, with their tests, and each ships switched on with the act it
makes possible. Which events feed which count, and where the bands fall, are not ruled.

Weather does not move turmoil by itself; what people do about it does. Changes in peninsular society come
from characters' choices (§1), and the world's own step "may not sour a town's mood"
(`architecture/holonic_ARCHITECTURE.md` §25).

## 7. One deck

Widen the tensions file and its loader (`engine/season/data/tensions.py`) into the one deck. A second file
beside it would be a second owner of the draw. The card shape already designed is reused (family, who is
eligible, what it attaches to, roles, weight;
`proposals/2026-11-12-subsystem-audit-suite/proposals/21_PROCEDURAL_D_world_cards_and_churn.md`), and the
dealing of business at `convene` (A-52) reads the same file.

The five-year past (A-51, `21_PROCEDURAL_C_prologue_and_case_seeds.md`) is the fuller way to give a world
its old wrongs; strife start cards are the small first form of it. The v16 plan deferred both designs
(B39), so the next plan has to take them up.

## 8. What must change elsewhere

- `architecture/meta/01_AXIOMS.md` AX-5 lists three ways the world moves by itself. It needs a fourth:
  events drawn from a deck, resting on ED-IN-0517. Drawn events never act on peninsular society.
- The write table needs the season step's new changes and a kind of event for each.
- The deck loader needs two new effects: seed a fact; set a year's spell.
