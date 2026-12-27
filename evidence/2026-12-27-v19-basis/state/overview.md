# Valoria on 26 December 2026: what works, what is broken, what is missing, what is decided and not built

For the planner of workplan v19. It plans and ranks nothing. Each statement points to a row in `issues/` (the letters
name the file: `WAR-001` is in `issues/war.md`). "Works" is narrower than the rest: the collection gathered faults, so
what works is only what its rows happen to show, and most of it was seen in one season at one starting world. A
reference beside "works" often points to a fault row whose note records the part that now works.

**The game as a whole.** It runs, repeats exactly from a seed, and breaks none of the eight checked invariants over 24
seeds. The nine requirements read 3 met, 5 partial, 1 not met, from readings taken on 18 December. The single widest
fault is that acts seldom lead to the next thing: a death, a defeat, a lost town or a found plot prompts nobody
(KNOW-005), agreements stop short of the other party (BND-006), and news stops short of the person it concerns
(CRT-001, WAR-002).

**First to fix, by verification (V1, run):** a town is read as occupied, and may be taken or burned in peacetime from any distance, because one resident belongs to another faction; it happens on day 1 (WAR-006). Its next nine head the files they belong to; next among them: agreements never bind (BND-006), battles turn on which side is listed first and on how men are grouped (WAR-007, WAR-008).

**And the other verification's first (V2, run):** a season's letters are filled without asking whether the person wants the act, so people throw away about half of all aims in one season; one changed line kept about nine in ten at three seeds (CHO-002).

**Ruled for v19:** strife research and event decks are to be built; seventeen cards and their additions are prepared (`proposals.md` section 0; faults found: BND-015, WLD-010, WLD-011, WLD-012). The 42 decisions A (war), B (land, food,
unrest), C (people and power) and D (season and seat) are decided and challenged: 22 carry a correction that governs
(`rulings.md` section 7).

## War and battle (`issues/war.md`)
- **Works:** each cell in contact rolls its own casualties (WAR-023); marching cells keep their unit's facing (WAR-067); the army verbs and marshalling are offered (WAR-065).
- **Broken:** grouping and one guard decide battles more than numbers do (WAR-008, WAR-012); most towns have no defender and many armies have nobody in units (WAR-004, WAR-001); a march takes everyone unasked, and a ruler at a duchy gathers nobody (WAR-016, WAR-003); the lord is not told (WAR-002).
- **Missing:** no commander acts during a battle (WAR-054); no prisoner is taken and no person of name dies (WAR-038, WAR-043); surrender cannot work (WAR-062).
- **Decided, unbuilt:** per-cell standing, on a branch only (WAR-044); most of the movement landings (WAR-046, WAR-027). Decisions A (challenged): towns defend themselves; a war names what it wants; armies meeting on a road fight; a unit breaks when more of its line has given way than stands, and still on its own losses of 15 to 30 per cent; only a power's head commits it to war. Attackers are not at a loss by being attackers (A, run on `main`).

## Duels, health and bodies (`issues/duels.md`)
- **Works:** a fight to a yield or first blood no longer kills (DUEL-013); challenges lead to duels (DUEL-021).
- **Broken:** a duel nobody dies in can cripple for life (DUEL-001); duels always run to a yield (DUEL-002).
- **Missing:** a player does not fight their own duel (DUEL-006); winning gains nothing (DUEL-004); no styles or weapon choice (DUEL-025).
- **Decided, unbuilt:** A (challenged): a wound improves one step each season, and at most one lasting mark.

## Offices, petitions, courts and custody (`issues/courts.md`)
- **Works:** warrants and charges now reach their addressee (older wording under CRT-010); the King now decides some requests, from about season 6 (CRT-040).
- **Broken:** courts almost never rule and arrests do not happen (CRT-010, CRT-014); a refused appointment reads as filled and news of an empty post is missed (CRT-011, CRT-001); heirs are never offered lands (CRT-002); a court can be called with no case and its accuser is not summoned, and a winning ruling can be refused with no reason (CRT-010, CRT-025).
- **Missing:** no court jails or bans (CRT-013); nothing can cost a ruler the throne (CRT-020); elected posts are not elected (CRT-029).
- **Decided, unbuilt:** the widow-regent ruling (CRT-034). C (challenged): a house's officers claim a heirless seat; a wronged member of Parliament may move against the King. D: a court is called for a matter and all it concerns are told.

## Orders, unrest, bonds, peace, factions (`issues/bonds.md`)
- **Works:** open refusal of an order raises turmoil and can cost an office (BND-047); regard affects obedience, almost as a switch (BND-035).
- **Broken:** rulers only offer homage and nothing is handed over (BND-006, BND-009); orders can say little (BND-001); pledges to built factions are always refused (BND-005).
- **Missing:** a plot unlocks no deed (BND-002); a riot costs no ruler anything (BND-003); friendship changes little (BND-031).
- **Decided, unbuilt:** consequences for silence as refusal (BND-038). C (challenged): a ripe plot is a motion to remove; a faction's head admits; ties are never broken by list order. B (challenged) decides what riots take and cost.

## Food, goods, places and travel (`issues/food.md`)
- **Found by the decision session on food:** soldiers are taken off the fields rounded up to whole heads of 10,000, so 225 soldiers take 10,000 farmers (FOOD-004); it calls this the largest single cause of hunger.
- **Works:** towns are fed by rule; food can be offered for sending (FOOD-028).
- **Broken:** with nobody acting the realm goes hungry and shrinks, worn fields go unrepaired and storms can wipe out a harbour (FOOD-002, FOOD-003, FOOD-006); hungry towns are given the wrong reason (FOOD-013).
- **Missing:** no act draws a new building plan (FOOD-001); most goods have no use (FOOD-027).
- **Decided, unbuilt:** making goods is switched off (FOOD-027). B (challenged): soldiers counted truly, growth on a year's store, 48 grain.

## Events, strife, story, ending (`issues/world.md`)
- **Works:** the driver returns an ending (WLD-020); land bound by a treaty counts toward it (WLD-023).
- **Broken:** one life can be won before the first turn and the realm victory is out of reach in runs (WLD-001, WLD-005); troubles never end (WLD-032).
- **Missing:** no defeat (WLD-018); no newcomers (WLD-019); named people's wants are software requirements, not aims (WLD-008).
- **Ruled, unbuilt:** strife research and event decks (`proposals.md` section 0); events from outside the realm and Thread events (ED-IN-0517); the ending told from where each person stands (R30).

- **Stories:** speech has no content (WLD-003); little follows from others' acts (CHO-007, CHO-008); some sample-arc steps fail even forced (WLD-014); a case cannot name its court, which blocks the most (CRT-006).

## Knowledge, speech and inquiry (`issues/knowledge.md`)
- **Works:** what is told changes who is offered what and who knows what (`what_runs.md`, the chain question); a case can be won, though hardly (KNOW-006).
- **Broken:** forging is free and swells (KNOW-002); lies that a living person is gone stick (KNOW-009); argument ignores its subject (KNOW-003); most questions are put to someone who is not there (CHO-001).
- **Missing:** great events prompt nobody (KNOW-005); liars are never publicly caught (KNOW-049).
- **Decided, unbuilt:** D (challenged): public news travels by rider and everyone present hears it.

## How people choose (`issues/choice.md`)
- **Works:** feelings toward a person drive first choices (CHO-041).
- **Broken:** many attempts are turned away and some common acts nearly always fail (CHO-001, CHO-003); goals barely steer (CHO-012); many choices are exact ties, mostly one act toward different people (CHO-017).
- **Missing:** no way to do nothing (CHO-002); many acts are never prompted (CHO-025).
- **Decided, unbuilt:** C (challenged): private wants count for more than office. A season's computing time is in hand with another session.

- **Switched off with no ruling (v19 turns on or deletes):** four settings (CHO-023).

- **Forgetting erases grudges,** against ED-IN-0320; not yet reached in play (BND-019).

## The player's seat and Godot (`issues/seat.md`)
- **Works:** a person can be seated and is offered acts with chances (SEAT-001); each pick is reported back (pull request 927).
- **Broken:** offers bound to be refused, a list that runs to thousands, and a record that cannot be read (SEAT-006, SEAT-004).
- **Missing:** no scene of the player's own opens; many acts are never offered (SEAT-007); there is no character creation (second wording under CHO-010); no Godot client.
- **Decided, unbuilt:** D (challenged): start from a page showing the place you are in; show what the character believes they can do; the game back within ten seconds of Continue.

**No decision covers:** how a lord gets grain (FOOD-066); the Church raising men (WAR-137); who acts for a captive or dead head (WAR-138); the new power that rises from lost land (WLD-071).

## Away from the player
Faults in tests, instruments and tooling (`issues/tools.md`), code tidiness (`issues/tidy.md`) and record-keeping
(`issues/records.md`) are kept apart. Thinning the tests and explaining the 28 failures on `main` is in hand elsewhere.
