# Valoria workplan v19, part 12: nineteen towns and seven provinces

## Status: ADOPTED 2026-12-28 (`ED-SE-0112`, Jordan's "yes" to a map put with its costs). One critic read each of its two halves before Jordan saw them. Resolves nothing at runtime.

One card, and what it changes in others. Part 2's rules hold for it.

---

## 1. The map

| duchy | province, by its first town | places on their land (the town that takes them) |
|---|---|---|
| Valorsmark | Valorsplatz, Königsbrück, Ehrenfeld | Auerheim (Valorsplatz); Nordhain (Ehrenfeld) |
| | Kronmark, Goldenfurt, Lowenskyst | Saatfeld (Kronmark); Tiefental (Lowenskyst) |
| | Feldmark, Stillhelm | Erntehof, Spelzdorf (Feldmark); Aschenbach (Stillhelm) |
| Hafenmark | Gransol, Rendstad, Spartfell | Niedersol (Gransol); Holzbrück (Rendstad); Gelbgrund (Spartfell) |
| | Saltbrück, Halvarshelm | Erzbach, Schmiedhof (Halvarshelm) |
| Varfell | Sigurdshelm, Halvardshelm, Grauwald | Geirsvik, Yrnastead (Halvardshelm); Skogheim (Grauwald) |
| | Sundfjord, Oastad | Brynjard (Sundfjord); Salgrund (Oastad) |

Himmelenger is the nineteenth town, outside any province. Which town takes each place is the coordinator's reading (the
town of its old area; Auerheim, Niedersol and Brynjard by the road). With each place's roads passed to its town, every
province is joined by road: worked out from `settlement_adjacency` in `valoria_geography_v30.yaml`, 28 December.

**Why nineteen.** The strategic game needs enough towns to fight over; the personal game needs few enough to know. So a
town is the one thing that is held, and a village is somewhere a scene happens.

## 2. The card

### PROVINCES · track: land · L · beside SIDES
- **Notice.** War, grants and inheritance move one town and its land at a time. A lord who holds every town of a province
  has it whole; lose one and it is broken, and its Count's title with it. A whole province may have a Count, appointed by
  the head of the power that holds it, who governs all of it. A village is a place one goes, never a prize.
- **Its parts, in order; each lands alone.**
  1. **Split the reader; nothing changes.** `queries/world_q.py::enclosing_territory` answers two questions today. Give
     each its own name and send every caller to the right one. *The province's:* wood and iron, the endowment
     of fields, borders, temperament, season cards (`cards_per_territory`), word of hunger to sister towns, the march limit.
     *The town's own land:* holds, seizure, occupation, being cut off in war, victory. The weather's region stays the duchy.
     Shown by identical worlds.
  2. **Fold the seventeen.** Each becomes a place on its town's land, on the rung kinds that exist (`community`,
     `hearth`), its name kept. Moved by hand, never dropped: fields (they are granted by settlement in `rosters.yaml`;
     deleting the seventeen would halve them), crowds (`cohorts.yaml`), garrisons, works (`venues.yaml`), homes, roads,
     the goals and cases that name them. Shown by totals before and after: people, crowds, men under arms, mouths, fields,
     wood and iron, stores.
  3. **Move the land.** One `territory` rung to a town, seven `province` rungs over eighteen of them. Holds go to the
     territories. **No hold is ever written on a province:** the nearest hold above governs (`governing_hold`), so a lost
     town would still read as held. One hold and one march target to a place, never both a town's and its territory's.
     `provinces_of` reads the fixed list and asks for all of it. Each seat `offices.yaml` anchors to an old map area goes
     to that area's chief town, or to the province where it serves all of it; Königsbrück, Goldenfurt, Saltbrück and
     Sundfjord start with no lord of their own. Levies reach as far as they do today. `canon/04` GD-1's "all 15
     territories" becomes the nineteen towns here, not before.
  4. **Counts.** A seat for each province, live only while the province is whole. The head of the holding power appoints
     (`confer`). The Count governs all its towns, may put a lord over any, vets its town councils, hears pleas its lords
     refused, and raises its soldiers. Dismissing a lord steps over a province with no sitting Count
     (`state/gate.py::seat_on_parent_of`); otherwise a duke cannot dismiss his own lords. A Count hears as many callers as
     a lord until a run says otherwise. No new people: Björn Holdar is the first to try, in the province of Sigurdshelm;
     the rest are found among those already in the world, or the seat stands empty.
  5. **Somebody in every town.** Seven of the eighteen have nobody named living there: Lowenskyst, Stillhelm, Rendstad,
     Spartfell, Halvarshelm, Halvardshelm, Oastad. A lord given one lives there; existing people move before any is made.
- **Kept.** One march a season into each province, and into Himmelenger. Officials and priests by the province. One riot
  never takes a town from its lord.
- **Run.** Three worlds, four seasons, against the unchanged tree. Part 1: identical. Part 2: the totals, and nobody
  starves who did not. Part 3: take one town of three by hand; the province is broken, the other two still held, and the
  victory count is one short; give it back and it is whole. Part 4: a Count is appointed, governs, and loses the title
  when a town falls; made whole again, the seat is empty. Part 5: towns where nothing was done in a year, before and after.
- **Owns.** `valoria_geography_v30.yaml` (the towns, places, provinces and roads); `boot/realm.py` (rungs and holds);
  `queries/world_q.py::enclosing_territory`, `::provinces_of`; the anchors in `offices.yaml`; in `rosters.yaml` the march
  and occupation targets, the grants and the victory row; the moved rows of `cohorts.yaml` and `venues.yaml`.
- **Waits for.** TOWN WALLS on `main`.
- **Wrong if.** A power holds a province by any means but all its towns; a duke cannot dismiss a lord; people, food or
  soldiers are lost in the fold; more than one march a season enters a province; anybody can hold, tax or march on a
  village; or a season takes longer than before (it should take less).
- **Moves:** yes, from part 2.
- **For Jordan to correct.** Which town takes a place; who the Counts are; how many callers a Count hears. If four or five
  powers do not stay in play in long runs, Niedersol, Auerheim and Brynjard are the first to become towns again.

## 3. What it changes in other cards

- **TAKEN TOWN, ROAD AND HOME** wait for part 3: a taken town carries its own land, and only that.
- **RISING.** A town that wins a riot shuts the three doors; its land is lost only by the second way, two full seasons of
  refusal unanswered. The loss "at once" stays the province's, when every living town of it has won a riot. Himmelenger
  is never lost at once.
- **DEPUTIES.** "Hands one province to a deputy" means its Count's seat where the province is whole, or a town.
- **OFFICIALS, PARISH.** One set to a province, not to a town.
- **DENSITY.** A place's parts are the towns of a province; Himmelenger has none and is not counted this way.
- **SUCCESSION.** More holdings pass at a death; they go by the same rule.
- **The money work.** A purse to each of the nineteen towns; a Count's share is settled there, not here.
