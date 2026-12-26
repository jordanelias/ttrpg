# Excess detail, playability and NERS: what to cut, what to keep, what to deepen

## Status: PROPOSED (2026-12-26). Lane: IN. Reference under CLAUDE.md §0.05: it changes no code and resolves nothing at runtime. Merging it ratifies nothing in it. Jordan's words quoted in §2 are rulings in the ledgers; everything else here is a recommendation.

**How it was made.** Six agents read the code by area and two researched precedents and playability practice. Fable
adjudicated. Opus then attacked the adjudication once, and its corrections are applied here without a further review.

## 1. The answer

The excess is real, and it is in three places.

1. **The economy counts things nobody decides on.** Ore and timber pile up by the unit, and the chain that was meant to
   turn them into weapons does not run.
2. **The player is shown the engine's raw output.** A king is offered 1,234 to 4,949 acts at a time; one copyist got
   544 new pieces of information in one season, as internal ids.
3. **Personality is fifteen numbers where about three matter.**

The detail you said you want, designing weapons and units, mostly exists underneath, and no player can touch it.

Two warnings that are not about detail. **If nobody acts, towns starve:** in two of three runs, 17 to 26 of 41 towns
are starving from the fifth or sixth season on. And **one dice roll still breaks a whole body of men**, which you have
already ruled against (ED-MB-0167) and which decides battles more than the troops do.

## 2. What you ruled while this ran

| ruling | your words |
|---|---|
| ED-SE-0105 | "I don't want to be concerned about how fast trees grow and how many there are or the ability to mine iron deposits when we can just say some territories have lots of wood and some have lots of iron." |
| ED-SE-0106 | "some territories have more arable land … weather/climate over seasons can have positive, neutral or adverse effects upon crop growth. We can respect seasonal cycles … We don't need to know about corn breeds or soil conditions." |
| ED-SE-0107 | "we can have trade among settlements, so surfeits and deficits can occur across both good stores as well as finances" |
| ED-FA-0106 | (hedged "likely") leaders need "supporting characters/staff/courts/bureaucracy that can filter and manage" so only the most critical demands reach them |
| ED-FA-0107 | "officials/officers at each rung below the faction leader … fan out with greater numbers at each rung … Real life political structures, basically." |
| ED-FA-0108 | (put as "could") institutions of many nameless people "represented by one or two named characters" |
| ED-FA-0109 | "settlements communities and hearths just have representatives" |
| ED-FA-0110, ED-FA-0111 | "we don't need a million random characters"; "hearths stay for named characters arc purposes and stuff, but they don't necessarily need characters" |

None of these is built.

## 3. The test for any detail

**A detail earns its place if, with it replaced by the nearest value the game already has, some person would act
differently or the player would be told a different story, and the player could say why.**

1. **Who decides on it?** The player, or a non-player person making a choice. "The arithmetic multiplies by it" is
   not a decision.
2. **Does swapping it change an act or a told event?** Run the swap. Anything that builds up or runs down (stores,
   soil, scars, grudges) must be run past its starting stock first; this review got food wrong until it was.
3. **Can the cause be said in one line?** "No iron here." "He will not lie."
4. **Do decisions multiply with places, units or people?** If so, decide at a higher rung, or design once and apply
   many times.

Where it is uncomfortable: **salt** changes who starves but the screen never says salt (keep it; name it).
**Fifteen personality weights** look like depth and mostly are not (cut the tail). **Cell-by-cell battles nobody
watches** fail the test, but you ruled each cell rolls (ED-MB-0167), and the ruling stands.

## 4. System by system, worst excess first

### 4.1 Raw materials: replace the counted chain with a territory level
**Today.** Mines yield counted ore and timber every season, wear out, need crews and have depth limits. A smithy is
meant to turn both into "arms". The making act is switched off, the five smithies can make nothing, no fight reads
"arms", and nobody holds any coin. Every mine yields ore and timber at a fixed five to one, so "iron but no wood"
cannot even be said.
**Do.** Each territory has a wood level and an iron level: none, some, lots. "Lots" means a surplus to trade, "some"
means enough for itself, "none" means it must trade. Nothing is mined or counted in the ground, and nothing grows or
runs out. A settlement may still hold goods it has traded for. Building something that needs iron requires iron at
home or a trade route that is not cut. The grain stake needed to found a new hearth stays.
**You get** a fact you can read on the map and fight over: war can cut off your iron. **Confidence** high.

### 4.2 Food: your grain, set and tested as one change
**Today.** Finer than you ruled in some places (fields wear toward nothing, a labour table scales the harvest by the
hands present, four weather grades) and coarser in one: **the yearly cycle is switched flat**, four equal harvests.
**Do.** Turn the year on with the same yearly total, the harvest in autumn. Show weather as good, neutral or adverse
(this replaces the four-step weather scale you chose on 12 November, A-54, as far as food goes). Keep the number of
fields as "how arable", the longer weather spell as climate, and 5% spoilage.
**Soil wear and the labour table** fail your grain, but cannot simply be deleted: the labour table is currently
what makes famine happen at all. With it, famine starts in season five or six in two runs of three; without it, never.
Remove it only with harvest size reset, checked over at least ten seasons. The one winter setting already in the code
starves 27 towns in the first winter. See question 2 in §10. **Confidence** medium.

### 4.3 The ruler's list of acts: choose whom, then what
**Today.** The King's list runs to thousands; nearly half is one act (swear an agreement) spread over every form,
subject, person and office; over a third repeats another row under his second title.
**Do.** Pick a person or place first, then one of about a dozen things to do there, then terms. The game picks which of
your offices does it and asks only when that matters. Group the 75 acts into about 20 intentions ("say" true or false,
to one or in public; "give an order"; "detain"). No act is removed. **You get** a list you can read. **Confidence** high.

### 4.4 The news feed: filter the screen, not the mind
**Today.** Most of what arrives is realm-wide news that some office or oath ended, and echoes of your own acts.
**Do.** Leave what people know alone, since you chose realm-wide news of office changes (A-32). Show the player only
what concerns them, grouped by what it asks of them; summarise the rest; never report your own act back as news; use
names. **Confidence** high.

### 4.5 Raising an army: one order
**Today.** Recruit one crowd at a time into a pool, form a unit, assign men to it, each step with a dice roll that can
half-succeed. At the start of a world 1,225 to 3,750 men per faction are left unassigned and cannot fight.
**Do.** "Raise a unit of this type and size from this territory." No roll on raising or disbanding (rolls stay for
orders given in battle). Keep the limits from population and training buildings, and keep where each unit came from so
its dead are that territory's dead. **Confidence** high.

### 4.6 Personality: two or three pursuits, shown as words
**Today.** About 38 numbers describe a person. Cutting each person's fifteen pursuit weights to the strongest two
changes about 4% of first choices; removing personality altogether changes about 12%. Regard for others changes about
half.
**Do.** Show and use the top two or three, as words. Keep the list of fifteen to draw from. Delete what nothing reads
(34 life paths, an unused goal axis). Switch on two ruled traits that sit off: the **scruple** ("he will not lie", the
one thing you could predict about a person) and the **crisis of faith**; each needs a number set first.
**Note.** Character barely steers conduct today. That is a weakness to fix, not an excess. **Confidence** high on the
trim.

### 4.7 Weapons and fights: keep the parts, show the results
**Today.** 51 weapons built from about 2,900 part measurements. Nobody chooses one; you carry the best thing stocked
where you live. In three runs, 20 of 21 fights were dagger against dagger.
**Do.** Keep the part records, which your weapon designer needs. Show a few results (reach, weight, cut or thrust,
effect on armour, hand protection). Treat stocks of arms as "available here or not". Part material does nothing today:
delete it or make it a design choice. Remove the two unused inputs and the two ways of sizing one wound.
**Keep** the small physics terms: they cost the player nothing, and battle damage is generated from these duels.

### 4.8 Battles
Keep troop types, formations, doctrines, orders in your windows and the odds of being obeyed. Fold the three "with a
sidearm" troop types into a choice on a unit, and the overlapping "posture" and "target" settings into role and
orders. Turn on carried fatigue (you ruled armies carry it). Replace the per-man return draws afterwards with a fixed
share returning next season. The odds display runs 400 whole battles: show the commander's own estimate instead.
Even that estimate is 40 imagined battles per march considered, about three minutes at 10,000 a side (arithmetic, not
timed), so **the estimate, not the battle, is the cost problem at your army size**.

### 4.9 Courts
Keep the moves, grounds, arrangements and offences: this is the best-built scene in the game. Delete duplicate and
unused trial procedures and columns that hold one value everywhere, and stop offering to forge one's own forgery again
(it made up most of one commoner's list).

### 4.10 Trade and money: the one addition
This is new machinery, required by your ruling, so it is not a cut.
**Today.** Food and salt already move between towns by themselves and stop at war. Trade by hand has never succeeded
in a run. Money has no source and no holder.
**Do.** Extend the movement that exists: goods go from surplus to shortage, money goes the other way at a price set by
need against stock. A person steps in to forbid, tax or strike an agreement. Each settlement shows food, wood, iron and
money as surplus, enough or short, **with the cause**: Battle Brothers replaced a single wealth number with visible
fields and mines because players could not tell why a town was poor.
That ordinary trade runs by itself is this report's choice, not your ruling.

## 5. Officials, institutions and the filter

**Today the tree is upside down.** Most territory offices are filled, many by court or church posts that merely sit
there; settlements, communities and hearths have almost none. Petitions have a route upward and almost nothing travels
it (18 filed, one carried, none decided, in one season). You said on 12 November what you wanted here (A-64):
"someone is trying to petition but can't get through to person meanwhile the petition content intensifies."

**Correction: older rulings, recorded after this was written** (pull request 939). The design below was drawn
without them. Every rung has a title, including a **province** under a count (ED-SE-0101, 2 September); the game treats a
province as something worked out from its territories and builds no unit for it. Kings, dukes, counts and lords may
assign others to govern their holdings, a council over a province among them (ED-FA-0104); that handing-over is not
built. So the council pattern below applies to provinces too, and handing a holding to a deputy or council is the way
you have already ruled for a leader to shed work. You also ruled for "a chain of generic NPCs with generic offices from
hearth to realm" (ED-SE-0103, 18 September), which today's hearth ruling narrows at the hearth.

**Design, from what exists.**

- **Territory:** the body is the lord's office (play already creates them: five appeared in one season), with that
  territory's crowds sworn to it and one or two named faces. It needs the power to judge local matters, or petitions
  walk straight past it. Appeals, war and appointments climb. Holders are authored by faction; expect a few new names,
  because the people without offices today include rebels and foreigners.
- **Duchy and realm:** swear the King's existing household (steward, marshal, treasurer, spymaster, clerk) to the
  crown, and the cardinals who hold offices to the Confessor. The smaller factions are not designed here.
- **Settlement and community:** each crowd (one entry standing for many common people) carries a spokesman's name. The
  spokesman becomes a full person only when you deal with them. Four settlements have no crowd and need one.
- **Hearths:** nothing to do. 21 of 263 are occupied and no code creates anyone to fill one.

**The filter is the people.** A village petition stops at its territory's lord, who decides by their own loyalties,
may sit on it, or may favour a friend. Of 753 items that reached the King in one season, 557 asked nothing of him and
about 25 were real decisions. **You still see** one line per official each season (heard, refused, passed up, waiting);
you may take any waiting matter yourself, order the official, or dismiss them. **A matter left waiting** lapses after
four seasons and must cost the petitioner's regard; whether it does today is unchecked.

**Headcount.** An official nobody is playing needs an office, a superior, a few loyalties, two or three pursuits and a
scruple. Equipment, skills and private memory matter only when you meet or become them. Every added person costs run
time. Also owed: your ruled extra answering slots for office-holders.

## 6. Where detail should grow

1. **Design a weapon** from a few parts (head, length, grip, guard) with the results shown as you change them. You
   asked for this on 14 December; a prototype exists under `proposals/2026-12-14-pc-sheet-and-battle-sim/` and the game
   does not use it. **Choose** weapon and armour from what your place offers; a smithy with iron offers more.
   Weapons must first stop being a ladder: spear nearly always beats longsword on open ground, and one agent found
   that the daggers and swords never cut in 1,200 test fights (not rechecked).
2. **Design a unit:** weapon, second weapon and armour, designed once and raised many times.
3. **Besiege.** It is written and switched off, so "surrender" is offered constantly and cannot succeed.
4. **Choose what you say**, above all what a lie claims, and see it before you send it.
5. **Play the court exchange and the duel**: both ask choices the player is never shown.

## 7. Playability

The five meetings and five written pieces a season are the best numbers in the game: small, ruled, visible. Show both.

| on screen only | changes to the game |
|---|---|
| whom first, then what; a short digest of news; names, not ids; good, neutral or adverse weather; "hungry: no salt"; loyalties and pursuits in words; odds with their two main causes | the game picks the office; acts grouped by intention; one raise-unit order; no re-forging; crowds spoken for and lords' courts |

**Precedents.** Hearts of Iron IV makes resources a flow that limits production, with nothing to stockpile
([developer diary](https://forum.paradoxplaza.com/forum/threads/hearts-of-iron-iv-24th-development-diary-11th-of-september-2015.881207/), seen as a search excerpt).
Crusader Kings III groups its trade goods into categories and moves basic goods for dukes automatically
([developer post](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502823661)).
No strategy game at this scale was found that asks the player to hand materials to a particular smithy. The risk runs
the other way too: Battle Brothers' wealth number was [replaced with visible sites](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/371903707728613582),
and a Mass Effect 2 producer said its inventory cut [may have gone too deep](https://www.videogamer.com/?p=33888)
(press report). Designers with few parts and a real budget work (Age of Wonders 4, Hearts of Iron IV tanks). There is
**no defensible maximum length for a list of options**: the two large reviews of choice overload disagree
([Chernev 2014](https://consensus.app/papers/details/w:7dc60da1-d6aa-47bf-9195-013959390c46/?utm_source=claude_desktop),
[Scheibehenne 2010](https://consensus.app/papers/details/w:f0cd1c81-9839-4802-a917-7b8062771055/?utm_source=claude_desktop);
consumer studies, abstracts read only).

## 8. NERS

| criterion | the game today | if this were built |
|---|---|---|
| Necessary | free cuts exist: the materials chain, unused life paths, duplicate procedures | what remains has survived the attack above |
| Elegant | thousands of rows, ids, causes never named | unjudged until there is a screen |
| Robust | no weapon, unit or character choice; money absent; year, siege, scruple switched off | unmeasured; money waits on you |
| Smooth | petitions do not reach a judge; settlements have no voice; one roll breaks an army; several ways of doing one sum | design only, unmeasured |

Everything in the second column is on paper.

## 9. Do not cut

Stores held by each settlement; hunger and the growth and loss of crowds; hearths; the weapon part records; the
separate mass-battle equipment list (you directed it, 30 June); battle damage priced from real duels; five meetings,
ninety days and travel time; appointment, election, succession and deposition; the fifteen court arrangements; seen
against heard; grudges that shift pursuits (your rule; one season cannot judge them); initiative in a fight; eras and
event decks.

## 10. Your call

**1. Where does a settlement's money come from?** If from **people** (a fed town pays each season), rich means populous
and famine is a money crisis. If from **trade** only, rich means well placed and a self-sufficient province is poor.
I recommend both: people pay, trade moves it, and a town that cannot pay still eats and goes into debt.

**2. When a town loses people to levy or plague, should its harvest shrink?** You said food "will interact with cohort
size" (ED-SE-0097). Today size sets how much is eaten, and the labour table also sets how much is grown. I recommend
keeping the second link as one named state, "short of hands", in place of the table. This suggestion came after the
critique and has not been attacked.

**Choices made for you, to reverse if wrong:** ordinary trade runs by itself; wood and iron are traded like food; a
village spokesman is a name until you deal with them; realm-wide news stays known and is only hidden from the screen.

## 11. What is and is not verified

**Run twice, by separate agents:** the food result and its control (seeds 0, 1, 2; ten seasons; nobody acting).
**Run once:** personality swaps; the dice roll that breaks a body of men (20 battles a side); empty smithies and coin;
seat and hearth counts. **One agent's run or count, not repeated:** offer-list sizes, the news counts, trade never
succeeding, weapon swaps, swords never cutting, unassigned men, interview refusals. **Not checked:** the Godot client;
whether a lapsed petition lowers regard; battle timing at full size; precedent claims beyond the sources linked, several
of which were read only as excerpts.

## Appendix: where each change lives (for whoever builds it)

| § | files and keys |
|---|---|
| 4.1 | `engine/season/rosters.yaml`: `matter_kinds`, `site_kinds`, `site_yield.seam`, `wear_per_season`, `site_crew`, `store_spoil`, `price_base`, `works_cost`, `recipes`, `band_floors`, `site_endowment`; `data/fixtures.py` `withheld_verbs`; verb `craft`; `loop/effects_economy.py`, `loop/effects_founding.py`, `queries/world_q.py::makeable`, `valley.yaml` |
| 4.2 | `rosters.yaml`: `season_terms`, `season_band_factors`, `wear_per_season`, `site_crew`; fixture `labour_mode` |
| 4.3 | `decision/sheet.py`, `decision/options.py`, `harness/play_surface.py` |
| 4.4 | `harness/play_surface.py` (display only; the `seat_news` setting stays) |
| 4.5 | `loop/effects_army.py`, `modules/mass_battle/armyrecord.py`, verbs `recruit`, `form_unit`, `assign_troops`, `discharge_troops`, `disband_unit` |
| 4.6 | `rosters.yaml` `thrust_axes`; `data/cast.py` lifepaths; fixtures `refusal_axis`, `crisis_arm`, `crisis_obstacle` |
| 4.7 | `modules/combat/weapons.py`, `seam/wrappers/combat.py`, `loop/effects_combat.py`, `boot/realm.py::seed_arms` |
| 4.8 | `modules/mass_battle/orchestration.py::stand_draw`, `references/troops.yaml`, fixtures `estimate_samples`, `believed_field_samples` |
| 4.9 | `engine/season/arrangements.yaml` (the theocracy row names `debate`: remove both together), `rosters.yaml` `knowledge_kinds`, `decision/options.py` |
| 4.10 | `modules/settlements/larder.py`, `queries/world_q.py::price_of`, `rosters.yaml` `amount_shares` |
| 5 | `queries/world_q.py::petition_venue`, `establishment_of`; `state/gate.py` `BENCH_BASIS`, `may_sit`; `boot/realm.py` |
