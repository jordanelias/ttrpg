# Valoria workplan v19, part 13: every card built, and able to come into play

## Status: ADOPTED 2026-12-28 (`ED-WR-0123`, Jordan: "Overall, I want the cards to all be built and possible to come into play. Create PR. Have coordinator figure out how best to deploy"). The order, the owners and the bar below are the coordinator's. Resolves nothing at runtime.

The list is `proposals/2026-12-28-card-master/` (three parts and `all_cards.tsv`): 113 cards, 15 live, 47 adopted, 51 new.
Its wording, answers and callers are drafts the build may correct. Refused cards stay refused. This part overtakes part
11's line "a new strife card" under *Not written or built*, and nothing else there.

---

## 1. What "able to come into play" means, and how it is shown

A card is built when the first three hold, shown by its builder. The fourth is a reading, made by REACH, and gates nothing.

1. **Called by the world.** From an ordinary starting world, a chain of acts people can really do (or a draw) brings its
   moment about, with nothing written into the world by hand. The test plays that chain.
2. **Told rightly.** The right people get it and nobody else; a private card is in no one's hearing but theirs; the sentence
   names the person or the wrong it rests on.
3. **Answerable.** At least two different answers are really offered to those people, given what their post can do.
4. **Seen.** Whether it is called in the long reading. For one that is not, the reading says which link stopped it, and a
   link that no world can pass is mended or brought to Jordan.

**Rules for every card.** It never chooses for anyone or writes an outcome. A card about a letter, order, offer or plea
that already prompts its holder (C02, C09, C16, O09) is stamped ahead of the ordinary prompt, so it wins and nothing pays
twice. No card is
called by a list of names or places: by post, tie or condition only. One private card at a time to a person, the nearest
tie first: kin, friend, sworn lord, faith [the coordinator's, on the list's proposal; Jordan to correct]. No new act is
built for a card unless it is named below.

## 2. Who builds which

| group | cards | goes into | waits for |
|---|---|---|---|
| private, first | C01 C02 C03 C06 C09 C12 C15 C16 | PRIVATE CARDS (new, below) | nothing: start |
| offices | O01 O02 O03 O04 O07 O09 O10 O11 O12 O14 | OFFICE CARDS (new, below) | PRIVATE CARDS; PROVINCES part 3 for O04 and O07 |
| drawn, adopted | hard winter, the river (two), fever on the road, torn ground (three), the two sealed letters, the late ship | SITES, ROADS, TORN GROUND, as they stand | SITES and ROADS: start; TORN GROUND: SITES |
| drawn, new | W01 W04 W09, then W06 W07 W10, then W02 W03 W05 W08 | FAR SHORES (new, below) | SITES; W06 W07 W10 for TORN GROUND (its `instructed` prompt); W02 for BUILDING; W03 and W08 for the questions list (ARGUMENT) |
| opening quarrels | the five adopted; Q01 | QUARRELS | PLEA, WANTS |
| strife, other sentences | S01 S08, then S02 to S07, S09 | STRIFE DECK, as second sentences of its cards | with STRIFE DECK; each of the later ones with its own source: PLEA (S02, S03), LAWS and ORDERS (S04, S05), STRAWS (S06), SUCCESSION's claims (S07), PENALTIES (S09) |
| strife, new kinds | S11 S12 S13 | three rows of TROUBLES' table, three cards of STRIFE DECK | TROUBLES |
| private and office, later | C04 LEVERAGE · C05 and C11 ANSWERS · C07 SWITCHES · C08 WANTS · C14 ARGUMENT · C17 PLEA · O08 HELD PAPERS and ARGUMENT · O15 DEPUTIES · O17 SUCCESSION | each is one more row of PRIVATE CARDS' kind, added by the session that lands the thing named | the thing named |

The thirty-two adopted strife cards stay with STRIFE DECK and DENSITY.

## 3. Three new cards and a shorter way to the deck

### PRIVATE CARDS · track: prompts · L
- **Notice.** Someone sworn to two enemies, ordered against their own, holding a secret about one they love, or courted by
  two rivals, is told that this is their position, and turns to it before their ordinary business.
- **Owns.** No new file. For each card, what carries every prompt today: a term in `queries/world_q.py::OCCASION_TERMS` with
  its reader in `questions_for` (over the person's own memory, ties and papers); a row of `rosters.yaml: occasion_answers`,
  with one new key naming the tie it rests on; its sentence in `telling.yaml: occasions`. One rule, in one place, for one
  card at a time. The page shows the sentence; the chronicle says it was the occasion.
- **Run.** Each of the eight by hand, called and not called (the same world with the tie cut). Then three worlds, four
  seasons: how often each is called, to whom, what they did, and how that differs from the same people without the card.
- **Wrong if.** Anybody else hears it; one person holds two; a card adds a second prompt for one paper; the same answer is
  given four times in five; or a season takes a tenth longer.
- **Moves:** yes.

### OFFICE CARDS · track: prompts, after PRIVATE CARDS · L
- **Notice.** What only a post brings: two of your own at odds, one of yours charged, two hungry towns and grain for one.
- **Owns.** Ten more of the same rows, called by the post and never by who holds it. Answers offered are those the post's
  powers allow; where the list's answer needs a power the holder lacks, it is left out for them.
- **Run and Wrong if.** As PRIVATE CARDS; and a card that follows the person after they leave the post.

### FAR SHORES · track: deck, after SITES · M
- **Notice.** Failed herring, sickness off a ship, a star with a tail, crates of forbidden books, a bargain from Schoenland,
  a demand from the Empire.
- **Owns.** Rows in SITES' two new files and the weather and sickness files, and the least each lacks, in
  `data/tensions.py` and `loop/matter.py`: a building's share, not a harbour's alone (W02); one telling to the whole realm
  (W03); a crowd arrives (W05); a harbour town that is short, as a condition (W09); sealed instructions not yet acted on
  lapse, and a card that falls once in a world (W10). W06's letters may reach a foreign person with no post.
- **Wrong if.** Any card brings soldiers from abroad (`ED-WR-0079`); the arriving crowd is fed by nobody and counted by
  nobody; or a drawn card falls so often that seasons are about the weather.

**The shorter way.** STRIFE DECK carries most of the strife cards and stands behind six others. TROUBLES only *reads*
troubles and moves no world, so it starts on what can be read, after PLEA, and STRIFE DECK takes each further kind as its
source lands:

| kinds | come in with |
|---|---|
| hunger, dearth, war, occupation, empty seat, disputed seat, plea, case; S11, S12 | the first landing |
| sickness and captives, read in part today | the first landing for the part that reads; the rest with AFTERMATH's and WAR AND PEACE's later parts |
| a child in the chair (S13) | SUCCESSION's guardian |
| refused orders, broken grants, long musters, risings | ORDERS, STRAWS, RISING |
| town not given up | TAKEN TOWN, after PROVINCES part 3 |
| torn ground | TORN GROUND |
| the Church's reach; creed | their readings in part 8; *The disputation* is DISPUTATION's (part 10), not this card's |

GATHERINGS stays a landing of its own, its five kinds first, built by the same session just before STRIFE DECK: it is what
the deck falls back to. LAWS and TROUBLES wait for it as they do now. RETELLING needs from STRAWS only the narrowing of one
stamp; that line moves to TROUBLES' session, and RETELLING's holders' and sides' arms, on the first kinds, gate the first landing
under the rule STRIFE DECK already has.

### DECKS · track: strife, after STRIFE DECK's first landing · M (`ED-WR-0128`; the lines of other cards it changes: that file, section 2)

- **Notice.** A trouble is told as one of nine kinds of strife: what it is over, which seat must answer, what that seat stands to lose and by
  when, what would help, and who gains. For hunger and for pleas left unanswered, a place shows what is likely there before anything opens. A
  province lord or an officer who leaves a strife alone past its deadline has their duke asked about them.
- **Owns, first landing.** Nine rows naming the decks, each with the seat's right, the acts that help and their step, its signs, its warning
  card and its road. The two gauges that work. The hand-over of `proposals/2026-12-30-strife-decks/31_framework.md`, section 2, with a person's own reading of troubles and the
  reading of which way a hungry town is cut off. The superior's question. The strife's entry on the page.
- **Owns, after, each only if it passes its test.** Two answer rows: those near; the lord of a town that has risen or turned. The mark on a
  seat's existing matter. Last, and only if the events test asks for it, the narrowed stamp of fields for a pressed holder.
- **Not built.** A gauge for the seven other decks: each shows a sign in words or its warning card and nothing more. A hand-over or an act for
  those who gain: they are named on the card.
- **Waits for.** PRIVATE CARDS; TROUBLES; STRIFE DECK's first kinds; WORDS. For anything that prices: the feeling design's changes A and E.
- **Wrong if.** Section 4 or 5 of `proposals/2026-12-30-strife-decks/33_build_order.md` kills it. Or: a likelihood is shown for a deck whose count does not support one; a card prints a threat no road
  carries (a post at stake for a duke, the King or the Confessor); urgency is shown where no deadline runs; somebody who has not heard
  is handed anything; the superior's question is counted from anything but the superior's own news; a lord is asked about for a remedy their
  seat does not hold; an office is offered something it could not do yesterday; an act that ends a strife is closed; a season takes a tenth longer.
- **Moves:** yes: the superior's question; later the near row, the mark and the closing. The deck, the readings and *over* move nothing, and
  must leave every world's fingerprint as it was.

### REACH · the reader session · M
- **What it is.** One script and one reading, no guard. Eight worlds, eight seasons; two of them carried to fourteen, since
  the heir is thirteen; each of the ten old quarrels planted once. Every card, how often called, to whom,
  and what they answered; for each never called, the first link that stopped it. Read once when the private and drawn
  cards are in, and again when the strife deck is.
- **Then.** A link no world can pass is mended by the card's owner; if mending it needs a new act or a fact about the
  world, it comes to Jordan with what it would take.

## 4. Order

1. **Now:** PRIVATE CARDS; SITES and ROADS, then TORN GROUND.
2. **As they clear:** TROUBLES after PLEA; OFFICE CARDS; FAR SHORES; QUARRELS after WANTS.
3. **Then:** STRIFE DECK with GATHERINGS, first kinds; REACH's first reading.
4. **Then:** the rest of the strife kinds, DENSITY, the later rows, REACH again.

**Landing order where sessions share `occasion_answers` and `questions_for`:** PLEA, PRIVATE CARDS, TORN GROUND, RISING, OFFICE
CARDS, STRAWS, GATHERINGS, STRIFE DECK, DECKS, ANSWERS. Each merges `main` before its last run.

WANTS and REASONS stay ahead of the strife deck: a card calls people who have something to answer with.

## 5. For Jordan to correct

The invented facts: who ordered the search at Grauwald (Q01), that the Emperor dies (W10), that forty people may come
ashore (W05). The age of majority, drafted at sixteen (O17, S13). One private card at a time. A new burden or a persecution still calls no card of its own on the day it is
imposed (`ED-WR-0122`). The older secrets in the list's section 8.2 are not cards, and stay held until read.
