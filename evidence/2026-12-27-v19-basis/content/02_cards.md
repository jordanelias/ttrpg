# The cards worth building in v19

Prepared 26 December 2026 for the planner of workplan v19. Nothing here is built. Read against `origin/main` at `303638db5`
(paths are under `engine/season/`).

**How many.** Seventeen new cards: seven old quarrels, one of which a world may start with, and ten that fall during play (three weather, one sickness, three torn ground, three foreign). They join the
thirteen live today: six tensions, two old quarrels, three weather and two sickness. Section 6 lists all thirty.

**What a card is here.** Data read by one shared mechanism (`data/tensions.py`, `loop/matter.py::draw_cards`). It changes one thing in the world, or puts one thing in somebody's hands or memory. It never says what anyone does about it. A card that falls in play
names a *kind* of place or an *office*, never a person or a particular town. An opening quarrel may name people, as the two live ones do.

**Two kinds, and why the line matters.** Quarrels between the peninsula's own people come only from its people, so they are planted at the start (ED-WR-0077) and never drawn later. Weather, sickness, the torn ground and foreign powers come from outside anyone's choice, so
they are drawn each season (ED-IN-0517).

**Additions named here** (ROADS, PAPER, ASKS and so on) are described in `03_machinery.md`. "Today" means the present mechanism can hold the card as written.

---

## 1. Old quarrels: one at the start of each world

All seven parse under today's loader; I wrote them out as data and loaded them. Each plants the wronged person's memory of what was done, **the other side's different account of the same thing**, and one aim. They are written to be about one relationship
each, so nine such cards give nine different opening pairs. In every one the aim belongs to an *office*, so if its holder dies the next holder inherits the quarrel.

What all seven need to bite: **ASKS**, so that the person can put the wrong on paper and ask for something. Today each gives an aim and a memory and nothing to file (`complaints_held` accepts only a shortage, a hidden deed, or a refused council). The measured difference is in section 5.

### 1.1 The toll at the ford
- **Situation.** The river toll at Goldenfurt was raised to mend the crossing. The crossing was mended years ago. The toll never came down.
- **Presses.** The Guild's Comptroller, whose town it is, against the Crown's Lord Steward. The Comptroller remembers it as money for the Crown's chest; the Steward remembers it as upkeep.
- **Who can answer, and how.** The Comptroller can ask the King to dismiss or judge the Steward, or to free the town of levies for a year; can carry the town's own petition; can tell others. The Steward can explain, give way, or press back. The King can grant part.
- **How it can end.** An exemption on paper, which may later be broken; the Steward out; the Guild refused and looking for other friends; dropped.
- **How the player meets it.** Standing in Goldenfurt, in talk. As the Steward or the King, as a letter. In the chronicle, as a quarrel with a name.
- **Source.** *Historical catalogue*, the toll cards (the Sound Dues); *Goldenfurt town deck*, the toll petition (G102); `claims/histories.yaml` (toll raised, 241); typology page, exactions.
- **Holds it:** it loads today, but plants no ill will until one line is changed (section 5). Better with ASKS.

### 1.2 Grain in the short year
- **Situation.** In the lean year of 242, grain left Feldmark for Hafenmark while Feldmark went short.
- **Presses.** The Guild Leader, who lives there, against the Duchess of Hafenmark. One says it was taken by order. The other says it was bought at a fair price.
- **Who can answer.** The Guild Leader can ask the King for judgment. The Duchess can produce a bargain, if there was one, make amends, or refuse. Both can win over the towns.
- **How it can end.** A judgment, an apology with something given, a lasting breach between the Guild and the Duchess, or silence.
- **How the player meets it.** In Feldmark's memory. It becomes urgent by itself if Feldmark goes hungry, and one of the six tension cards makes that likely.
- **Source.** *Historical catalogue*, famine family (grain exported in dearth: the Irish and Deccan cards); `claims/histories.yaml`; typology page, subsistence with an administrative failure.
- **Holds it:** it loads today, but plants no ill will until one line is changed (section 5). Better with ASKS.

### 1.3 The family from Skogheim
- **Situation.** Five years ago the Church's officers took an Einhir family from a forest hamlet. Nobody was told what became of them.
- **Presses.** The Senior Jarl of the Western Highlands against the Senior Inquisitor. "Without a judge," says one; "on a sworn charge," says the other.
- **Who can answer.** The Jarl can ask the Cardinal of Justice, the Confessor or the Duke for a hearing, go in person, call the Inquisitor out, or take it to the Restoration. The Inquisitor can show the charge, refuse, or open a case against the Jarl.
- **How it can end.** A hearing; the Inquisitor censured; the Jarl pushed towards the Restoration; a duel to a yield; the Church giving no answer, which is itself remembered.
- **How the player meets it.** As a question asked of them by the Jarl, or as an entry in the See's papers.
- **Source.** *Tensions design*, the Einhir cards; `claims/histories.yaml` (family taken, 240); typology page, religion and custom. The family stays unnamed and unfound on purpose: the card does not say they live.
- **Holds it:** today. Better with ASKS (*judge*, *release*).

### 1.4 The Church's boundary
- **Situation.** The See's lands were freed of tax two generations ago. The lands it calls its own have grown since.
- **Presses.** The Lord Treasurer against the Confessor. "Land it never named," against "as every Confessor has read it". The charter itself exists in the Confessor's keeping (`claims/charters.yaml`).
- **Who can answer.** The Treasurer can ask to see the charter, have it read again (`construe`), bring it to court, or steal or copy it. The Confessor can show it, hide it, or answer that the Crown has no right to ask.
- **How it can end.** A narrower or a wider charter; a forged one; the Crown and Church estranged; the Treasurer replaced by someone quieter.
- **How the player meets it.** The document: something to read, want and steal.
- **Source.** *Grounded deck*, "Perpetual Endowment" and "Estates' veto"; *historical catalogue*, trade privileges; `claims/histories.yaml` (exemption confirmed, 201).
- **Holds it:** it loads today, but brought no act in a season (section 5): hold it for ASKS (*give up the paper*, *confirm our right*).

### 1.5 The jarl who was passed over
- **Situation.** When the last Duke of Varfell died, one of the jarls had the better following and did not get the seat.
- **Presses.** The Military Jarl against the Duke. "Against the jarls' count," against "with their consent".
- **Who can answer.** The Jarl can sound out the other jarls, plot, or let it lie for something in return. The Duke can give office, marry the quarrel away, or watch closely. The King may find either useful.
- **How it can end.** A bargain; a motion against the Duke, if C3 is built; open war in Varfell; the Jarl's death, which passes the quarrel to the next holder of the seat.
- **How the player meets it.** As the Duke: a commander whose loyalty has a price. As the Jarl: a memory nobody else mentions.
- **Source.** *Historical catalogue*, succession family (brothers and rivals after a death); typology page, disputed succession; `claims/histories.yaml` (the Duke took the seat, 230).
- **Holds it:** it loads today, but was forgiven on day 1 in the season run (section 5): hold it for ASKS.

### 1.6 Whose walls
- **Situation.** The Order has held the fortress of Ehrenfeld since the Secession. The Crown's Marshal thinks it was lent.
- **Presses.** The Royal Marshal against the Grand Master: "on loan from the Crown," against "by right of the oath". The Order's sworn paper is in the Grand Master's hands already.
- **Who can answer.** The Marshal can order, ask, or march men there. The Grand Master can show the oath, offer a garrison in common, or shut the gate. The King must choose which of two loyal people to disappoint.
- **How it can end.** Shared keeping; the Marshal overruled; the Order's loyalty spent; a siege nobody wanted.
- **How the player meets it.** As a letter from two people who are both right.
- **Source.** *Conflict architecture*, the garrison friction at Ehrenfeld; *early ignition analysis*, the Order's exercises, without its calendar.
- **Holds it:** today.

### 1.7 Shut out of the Guild
- **Situation.** The small trades of Hafenmark may work but may not join the Guild, or set a price.
- **Presses.** The Commune's representative against the Guild's Comptroller: "to keep the price," against "to keep the standard".
- **Who can answer.** The representative can ask the Duchess for a charter for the small trades, speak in Parliament, or make common cause with whoever else dislikes the Guild. The Comptroller can admit some, offer the leader a place, or have the licence read out.
- **How it can end.** A second body with a paper of its own; the leader bought off, which their own people will remember; the Duchess forced to choose.
- **How the player meets it.** A speech in the market at Gransol; a petition with many names.
- **Source.** Typology page, rank and work (Ciompi); *historical catalogue*, guild privileges; *early ignition analysis*, Guild Schism.
- **Holds it:** it loads today, but plants no ill will until one line is changed (section 5). Better with ASKS (*confirm our right in writing*).

---

## 2. Weather

The three live cards stay. Two changes come from decision B1: the storm takes a fifth of the harbour, and townspeople may mend it.

### 2.1 Hard winter
- **Situation.** Snow closes the roads. Journeys that would take three weeks take six.
- **When.** Winter only. Any territory in the peninsula.
- **Changes.** Every journey that begins, ends or passes there that season takes twice its days: travellers, letters and armies alike.
- **Who can answer.** Whoever must travel sets out early, sends a rider, goes round, waits, or has work to do at home. A lord whose army is out must choose between keeping it out and bringing it back late.
- **How it ends.** With the season. What it leaves is what did not arrive: a summons that came too late, a siege unrelieved, an answer that crossed with an insult.
- **How the player meets it.** Before setting out, the days shown are doubled and the reason is given. On arriving, they are told why they were late.
- **Source.** Content plan CN 04 section 1; *historical catalogue*, climate family. Left out of v17 only because no road had days then; now each has.
- **Needs:** **ROADS**, and the condition *winter*.

### 2.2 The river is up
- **Situation.** The ford is under water, or the bridge is gone. Travellers sit in the inn and wait.
- **When.** Spring or autumn. One settlement.
- **Changes.** A journey through that town takes a leg longer. This is the delayed traveller of the older plans, told from the place and not from the person, so that it falls on whoever happens to be on that road.
- **Who can answer.** The traveller waits, or goes another way if the map has one. Whoever is stuck in the same town may be met there: strangers under one roof with days to spend.
- **How it ends.** With the season.
- **How the player meets it.** Kept in a town they did not choose, with the people who are there.
- **Source.** CN 04 section 1, the traveller delayed; *board deck*, "Flood Season"; `claims/histories.yaml` (Königsbrück's bridge, the drownings at Goldenfurt).
- **Needs:** **ROADS**.

### 2.3 The river takes the low fields
- **Situation.** The banks go, and a fifth of the good ground is under silt.
- **When.** Spring, in a farming territory.
- **Changes.** One field in it loses a fifth of its condition. Unlike drought, this does not pass with the year: the harvest stays short until hands mend the ground.
- **Who can answer.** The people there mend it as part of their work (B1). Their lord can order it, or send the men home from the army to do it. If it is neglected and the town goes hungry, "mend it" is the thing the petition asks.
- **How it ends.** When it is mended.
- **How the player meets it.** The field is seen spoiled; as the lord, a choice between the wall and the war.
- **Source.** *Historical catalogue*, water family (the St Elizabeth's flood, the drained fens), without its story of stolen dike money: if somebody neglects the bank here, a person did that.
- **Needs:** **ANY SITE** (the storm's effect made general). B1 already plans that change for the storm.

---

## 3. Sickness

The two live cards stay.

### 3.1 Fever on the road
- **Situation.** Someone came home from a sick town, and now the house has it.
- **When.** A household where somebody at home was, last season, in a *town* where a sickness card had then fallen.
- **Changes.** Everyone at home there is lowered one step, as *hearth fever* does. Nobody is killed by it.
- **Who can answer.** Neighbours and healers tend them. Those still well may leave, which is how it goes further. Next time, people may think twice about whom they visit.
- **How it ends.** Bodies mend. It spreads only as far as people carry it, so it dies out by itself where nobody travels.
- **How the player meets it.** They or their host fall ill, and they know who brought it.
- **Why it is worth having.** It turns one season's card into a trail with people in it, with no follow-on written into any card: the only thing that carries it is where people have been.
- **Source.** *Historical catalogue*, plague family (the grain ship, the army's road home) and the chain "a muster spreads the plague"; *world-event rows*, plague in ports.
- **Needs:** the condition *a guest from a sick place* (part of **CONDITIONS**).

---

## 4. The torn ground, and foreign powers

### 4.1 The same crack in two places
- **Situation.** Beside the ruined south, stones that were sound last year are splitting. Someone who has stood in two such places sees that the pattern is the same.
- **When.** A territory bordering ground that is broken.
- **Changes.** Nothing. The ruin itself is spreading by its own rule, already planned as SPR-1. The card makes somebody notice.
- **Who can answer.** Whoever has seen both places can examine, look in old records, tell the Church, or keep quiet. An officer of the Church can open an inquiry or preach on it. A practitioner can try to mend it, at a cost.
- **How it ends.** Mended at the source; blamed on someone; or ignored, and then it is in the next province.
- **How the player meets it.** One line that joins two things they have already seen.
- **Source.** v17's SPR-1 and CN 04 (*failing together*); *board deck*, "Thread Tremor".
- **Needs:** SPR-1 as planned, with its prompt **TWO PLACES**.

### 4.2 The crop that comes up wrong
- **Situation.** One field near the south gives grain that is the wrong colour, or tastes of nothing. People will not eat it.
- **When.** A farming territory bordering broken ground. At the start only Stillhelm qualifies; more will if the ruin spreads.
- **Changes.** A tenth of the grain in the fullest store there is thrown away.
- **Who can answer.** Some call it a judgment and some call it the wound. A priest may preach either. A scholar may examine it. The people there may take it as the last straw against whoever they already blame.
- **How it ends.** It is explained, by someone, to somebody's advantage. The store is short either way.
- **How the player meets it.** They are shown what it looks like, and told two different things about it in the same day.
- **Source.** *Goldenfurt town deck*, "the forgotten field"; typology page, omens as a trigger; *the miraculous event*, for the way three powers read one wonder differently.
- **Needs:** one line that lets the store effect fall on a farming territory (part of **ANY SITE**). It is worth more after **LAST STRAW**.

### 4.3 The road that took too long
- **Situation.** A traveller through the southern marches arrives days late and cannot say where the days went.
- **When.** A territory bordering broken ground.
- **Changes.** Journeys through it that season take a leg longer, and **nobody is told so beforehand**. Travellers learn it by arriving.
- **Who can answer.** The traveller may examine, tell, or say nothing for fear of being thought mad or marked. Someone waiting for them has to decide what to believe.
- **How it ends.** With the season; what is left is a person with a story.
- **How the player meets it.** Their own calendar. They set out expecting fourteen days, and it is the twenty-first.
- **Source.** *Goldenfurt town deck*, time slipping in the forgotten field; *board deck*, the Order's patrol that saw something it could not explain; CN 04, the traveller delayed.
- **Needs:** **ROADS**.

### 4.4 The Emperor asks for the Prince's schooling
- **Situation.** A letter reaches the Altonian envoy: the young Prince of Valoria should have tutors chosen in the Empire. See to it.
- **When.** The envoy's seat is filled and its holder is free.
- **Changes.** A sealed instruction is put in the envoy's hands. Nobody else knows.
- **Who can answer.** The envoy can bring the demand, soften it, sit on it, or show it to someone. The King, the Queen and the Prince can accept, bargain (the game has a form of agreement by which a ward goes to live with another power), stall, or refuse. Anyone may learn of the letter by watching or stealing it.
- **How it ends.** An agreement; a refusal the envoy must report as a failure; the Prince abroad; the letter in the wrong hands.
- **How the player meets it.** As the envoy, an order they may not like. As the Crown, a courteous visitor with a request that is not one.
- **Source.** v17's DEC-4; `canon/03_canonical_timeline.md`; *board deck*, Altonian Ultimatum, without its deadline.
- **Needs:** **PAPER**, and the prompt *instructed* (v17's OCC-1).

### 4.5 The envoy is told to win a duke
- **Situation.** A second kind of letter: one of the realm's dukes is unhappy, it says; be their friend.
- **When.** As above. The letter names one of two *offices*, Varfell or Hafenmark, picked when it falls.
- **Changes.** The instruction in the envoy's hands.
- **Who can answer.** The envoy pays court, offers terms, or warns the duke. The duke listens, uses the offer to get something from the King, or reports it. Whoever sees them together may draw a conclusion, true or not.
- **How it ends.** A secret understanding; a public scandal; a duke rewarded for loyalty they made a show of.
- **How the player meets it.** As a duke, by being flattered. As the King, by hearing where the envoy has been.
- **Why it keeps to the rules.** ED-WR-0079 gives foreign powers envoys and trade and no armies. The card promises nothing on Altonia's behalf that an envoy cannot do. The strife master has foreign nations as spoilers (R16).
- **Source.** *Board decks*, "Altonian Mission" and "Schoenland Proxy Arms Deal"; strife mechanics page, outside backers.
- **Needs:** **PAPER**, *instructed*.

### 4.6 The ship from Schoenland is late
- **Situation.** The quay has been swept, the barrels stand empty, and there is no sail.
- **When.** One harbour town of the peninsula.
- **Changes.** What that harbour brings in is halved for the season. Nothing is broken, so nothing is there to mend.
- **Who can answer.** The factor may know why and may say, for something. The town's lord can bring salt from elsewhere. Those who can wait, wait.
- **How it ends.** The next ship.
- **How the player meets it.** An empty quay, and everyone in the inn with a theory.
- **Source.** v17's DEC-4; *historical catalogue*, late convoys and blockades; *world-event rows*, route severed.
- **Needs:** **LANDINGS**. **Watch:** the audit measured salt running down across the realm. This card should not be loaded before decision B5 settles what the land yields.

*Counted, this is ten in play: 2.1, 2.2, 2.3, 3.1, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6. A foreign trade order for ore was drafted as an eleventh and cut (section 7).*

---

## 5. What the old quarrels do today, measured

**World 0 as it opens**, built once with each new quarrel and nothing else changed:

| quarrel | wronged person's regard for the other (0 is none) | may plot against them | can petition about it | prompts that name the other |
|---|---|---|---|---|
| toll at the ford | **0** | no | no | 1 |
| grain in the short year | **0** | no | no | 1 |
| shut out of the Guild | **0** | no | no | 1 |
| family from Skogheim | -3 | no | no | 1 |
| Church's boundary | -3 | no | no | 1 |
| passed-over jarl | -4 | yes | no | 3 |
| whose walls | -6 | yes | no | 3 |
| *live today: unpaid garrison* | -4 | yes | no | not counted |
| *live today: old forgery* | -4 | yes | no | not counted |

Two things follow. Three of the seven plant a memory and an aim but no ill will, because of how a goal's dislike is passed on; `03_machinery.md` item 1 has the one-line repair. And no quarrel, new or live, can be put on paper today.

**One season of world 0 with each quarrel**, against the same season with none:

| quarrel | acts by the wronged person that name the other: with it | without it |
|---|---|---|
| **family from Skogheim** | **10**: questions the Inquisitor, then five others about them; says aloud what was done; challenges them, and is refused; tries to forgive; hides a trace | 0 |
| *live: old forgery* | 5, one of them trying to forgive | 1 |
| *live: unpaid garrison* | 3: a plot, a forgery, trying to forgive | 2 |
| whose walls | 1: a plot | 0 |
| grain in the short year | 1: says it aloud | 0 |
| toll at the ford | 0 | 0 |
| Church's boundary | 0 | 0 |
| passed-over jarl | 4, of which the first, on day 1, is to **forgive, and it works** | 5 |
| shut out of the Guild | stopped before it finished | 0 |

What this shows, on one seed only:

- **One of the six new quarrels I could run makes a story today**, two make a single act, two make nothing, and one is forgiven on its first morning.
- Ill will alone is not enough: the Church's boundary has it and brought no act. That is the case for ASKS, which gives each of these people something to do that fits the wrong.
- **Forgiving comes too early.** In four of the six seasons that opened with ill will, the wronged person tried to forgive in that season, though nothing had been said, given or answered. It is an open act and costs them little. Recommended with ASKS: a wrong may be forgiven once *something has happened about it since* (an answer, a meeting, a gift, a judgement, the other's death), and not before. It is one more test in the act's own conditions, for every wrong and not only these.
- **Load order.** Load *family from Skogheim* and *whose walls* at once; the other five with ASKS.

---

## 6. The whole deck after v19

| family | when | cards | live today |
|---|---|---|---|
| tension | one at the start | royal crisis, Feldmark famine, a Cardinal's independence, Guild fracture, Einhir incident, ministry crisis | all six |
| old quarrel (`grievance`) | one at the start | unpaid garrison, old forgery, **toll at the ford, grain in the short year, family from Skogheim, Church's boundary, passed-over jarl, whose walls, shut out of the Guild** | two |
| weather | in play | drought, rot in the granary, storm on the quay, **hard winter, river is up, river takes the low fields** | three |
| sickness | in play | hearth fever, camp flux, **fever on the road** | two |
| torn ground (`tear`) | in play | **same crack in two places, crop that comes up wrong, road that took too long** | none |
| foreign (`outside`) | in play | **Prince's schooling, win a duke, late ship** | none |

Thirteen live, seventeen new, thirty in all.

---

## 7. Every older card left out, and why

"Covered by" means its situation is already in a card above or runs in the game without one.

### 7.1 The historical catalogue (94 cards, 12 chains; `research/historical_concerns_action_catalogue_v1.md`, full cards at `cadf9c756^`)

| cards | reason |
|---|---|
| SUCC-01 to 08 (rival emperors, brothers, pretenders, elections) | a contest for a seat is people's doing and runs in play; the lesser quarrel is covered by *passed-over jarl* |
| BLOC-01 to 04, 06, 08, 10 (decrees, dues, passes, embargoes of trade) | somebody's order, so an act and not a card; the toll is covered by *toll at the ford* |
| BLOC-05 (tribute bought from raiders), BLOC-07, 09 (naval blockades) | need a foreign fleet, which ED-WR-0079 withholds |
| SIEGE-01 to 05, 07 to 10 (sacks, relief, treason at the gate) | outcomes of war, which the war rules decide |
| SIEGE-06 (soldiers lodged in homes) | an order nobody can give yet |
| QUAKE-01, 03, 04, 07, 08 (great earthquakes) | nothing in the setting's south-born ruin fits them; the torn ground does this work |
| QUAKE-02, 06 (volcanic years without summer) | drought already sets the poor year |
| QUAKE-05 (turning the lava on a neighbour) | an act somebody would choose |
| QUAKE-09 (warnings ignored) | covered by *same crack in two places* |
| WATER-01, 07 (failed rivers) | drought |
| WATER-02, 05, 06 (floods and failed banks) | covered by *river takes the low fields* |
| WATER-03 (a harbour silting up) | same loss as the storm, only slower; wear already does it |
| WATER-04, 08 (a mine failing; mining law) | ore has no use yet |
| WATER-09 (a water office), WATER-10 (salted land) | an institution to found; a decline over centuries |
| FAM-01, 03, 05, 08, 09 (great famines) | hunger runs in play from drought, wear and war |
| FAM-02, 06 (grain doles, price riots) | food reaches towns by itself; there is no price |
| FAM-04, 07 (grain exported in dearth) | covered by *grain in the short year* |
| PLAGUE-01, 05, 08 (refuge crowding, quarantine and its waiver) | nobody can shut a town |
| PLAGUE-02, 04, 09 (sickness carried by army and ship) | covered by *fever on the road* |
| PLAGUE-03, 06, 07 (empire-wide plagues) | a card must not empty the realm |
| CLIM-01, 02, 07 (fleets lost to storms), CLIM-08 (treasure fleet) | no fleets; the storm and the late ship cover the coast |
| CLIM-03, 04, 05, 06, 09 (long bad climate, drought) | a slow decline nobody caused, refused by decision B7; or drought |
| COIN-01 to 03, 06 to 10 (debasement, defaults, paper money) | there is no coin in play |
| COIN-04 (soldiers paid in bad coin) | covered at the start by *unpaid garrison*; see *pay* in `03_machinery.md` |
| COIN-05 (the debt that called the Estates) | a council called for a reason runs in play |
| TRADE-01, 02, 04 to 08, 10 (privileged foreigners, bought elections, seized trade) | need foreign merchants with standing in the realm; the late ship is as far as the cast goes |
| TRADE-03, 09 (secret routes, merchant spies) | nothing in the game holds a secret route |
| THR-01 to 12 (the twelve chains) | each writes the next event down in advance; two survive as state left behind: *fever on the road* and *river takes the low fields* |

### 7.2 The grounded deck (58 cards; `proposals/grounded_event_card_deck_v1.md`)

Only nine have full text. The rest survive as a number, a citation and a phrase, so they were judged on that.

| cards | reason |
|---|---|
| CLIM-01 to 09 | duplicates of the catalogue's weather |
| GEO-01 to 09 (foreign moves, pretenders, arrears, denouncing a treaty, a cut-off enclave) | foreign armies, or people's acts; arrears covered by *unpaid garrison* |
| ECON-01 to 08 (debts, bankers, the Estates' refusal) | need coin and credit |
| XSCALE-01 to 08, with *Paper Storm* | two or three systems at once by script; its own critique calls the deck too full of crises |
| GOVFRIC-01 to 09 (guildhall rising, forged seal, a clerk acting for the governor) | forgery, office and guild quarrels run in play; the rest is people's doing |
| COURT-01 to 08, with *Banked Claim* and *The Protégé's Move* | court intrigue: acts and memories, not events |
| OPP-01, 03, 07 (*Aqueduct*, *Perpetual Endowment*, *Turnpike Charter*) | offers with nobody making them; the endowment lives on in *Church's boundary* |
| OPP-02, 06, 08 (*Rival's Games*, *Confraternity Rises*, *Relic Redeemed*) | someone must decide to hold, found or buy them |
| OPP-04, 05 | no text |

### 7.3 The Goldenfurt town deck (28 cards, and its rewrite for the engine)

| cards | reason |
|---|---|
| G101, *Only Sons*, and G501, the son who comes home bitter | a widow asking for her son back is ASKS (*send our people home*); the engine models no households of children |
| G102, the trader against the Guild's toll | covered by *toll at the ford* |
| G103, G402 (relief begged for, famine) | hunger runs in play; food reaches towns by itself |
| G201, G202, G203, G205 (levy, harvest tithe, shut the stone circle, lodge an envoy) | orders somebody must give; tithe and lodging do not exist |
| G204, G603 (the curate keeps order, then the chapel becomes a church) | acts of a priest over years |
| G301, the harvest fair | changes nothing anybody could lose |
| G302, G303 (a sergeant seeks service, an alliance offered) | someone's own offer |
| G401, *Conscription Riot* | a riot is never a card |
| G403, G404 (black market, raid at the ford) | crimes and raids are acts, and there is no market |
| G502, G503, G504 (*Orsk's Whisper*, the letter to the Inquisitor, a favour called in) | letters and rumours are acts; **SPOKEN OF** gives the person whispered about an answer |
| G505, *The Magistrate's Brother* | a secret in one named family of another cast; the best of the deck, and worth writing as a starting claim, not as a card |
| G601, G602, G604, G605, G606 (bids, the charter gambit, the river economy, the public rite, *The Bailiff's Report*) | fired by progress counters that no longer exist |
| G701, the stone circle stirs | waits on the ruin in the south reaching that far |
| G702, the forgotten field | covered by *crop that comes up wrong* and *road that took too long* |

### 7.4 The Tensions design, the conflict architecture and the early ignition analysis

| cards | reason |
|---|---|
| The six Tensions | live already |
| Disputed Succession, Feldmark Famine, Heresy at Himmelenger, Guild Schism, Einhir Cultural Ban | the same strains under older names, live as tensions |
| Border Incident at Ehrenfeld, Löwenritter Exercises | covered by *whose walls*, without a calendar |
| Altonian Ultimatum | covered by *Prince's schooling*, without a deadline |
| The first king's death, 218 | who killed the first Almqvist is left open by canon; a card would have to decide it |
| Restoration footholds in the south; Church against Crown in the capital | live as goals of those factions |
| Niflhel provocations | the faction was dissolved |
| The Prince's name day, the harvest accounting, the winter council | dates on a calendar, refused by the card rules |

### 7.5 The miraculous event and the world-event rows

| cards | reason |
|---|---|
| A great mending near the south, and *Miracle or Method*, *Sovereign Grace*, *Southern Knowledge* | ground mends only when somebody mends it (AX-5, B1). The idea is excellent and belongs to *that act's news*: the first mending of broken ground should be heard of across the realm and read three ways. Recommended to SPR-1, not to the deck |
| `we.crop_failure`, `we.plague`, `we.route_severed` | drought; *fever on the road*; *hard winter* and *river is up* |
| `we.altonian_pressure` | the two envoy cards |

### 7.6 The board-game decks (v0.14, batch E, v04, the arc register)

| cards | reason |
|---|---|
| T-, C-, I- cards (15), and every card fired by a clock reaching a number | their clocks are retired |
| Harvest Failure, Famine Season, Plague | drought, hunger, the sickness cards |
| Bumper Harvest | the year's own draw can already be a good one |
| Flood Season | *river is up* and *river takes the low fields* |
| Thread Disturbance, Thread Tremor, the Order's patrol report | the three torn-ground cards |
| Thread Quiet | nothing happens |
| Altonian Envoy, Mission and Trade Mission; Diplomatic Rumour | the envoy cards |
| Schoenland Shift, Proxy Arms Deal, Trade Boom, Trade Dispute | the late ship; the rest needs trade that does something |
| Assassination Attempt, Military Desertion, Bandit Uprising, Conscription Crisis, Restoration Rally, Einhir Heartland Rising, Guild Strike, Heretic Scholar, Judicial Confrontation, Parliamentary Crisis, Succession Rumour, Guild Price Fixing, Debt Called, Border Skirmish, Himlensendt's Sermon, the Klapp card | each is people's doing and may not be drawn |
| Mine Collapse | ore has no use yet |
| Einhir Ruins Discovered, Einhir Artefact Surfaces | a clue placed at the start (`claims/`) does this better than a card |
| Practitioner Surfaces, Riskbreaker Notice, Löwenritter Audit, Niflhel Exposure, Restoration Memory, Church Favour, Einhir Festival | acts, or changes to a score that no longer exists |
| Co-movement cards (20 to 25 in each deck) | they moved clocks together |
| Arc cards, collisions A to J, BG-CV-01 to 05 | a carrier for arcs was refused (ED-IN-0225) |

### 7.7 Drafted here and cut

| card | reason |
|---|---|
| A foreign order to buy ore | gives ore a use, but only one bargain with one officer, and the envoy's desk already has two cards |
| Fire in a dry summer | a building's condition changes almost nothing today |
| A fat year | the year's draw already gives one |
| The broken stones of Grauwald | the two who remember it hold no office, and the *Einhir incident* tension covers the place |
| The salt toll at Saltbrück | the same quarrel as the ford |
| A soldier's body kept past its term | not a card; it is a fact the game can read (**SOLDIERS' TERM**) |
