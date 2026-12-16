# R04.c2 designs: a route to GD-1's ending (S-R04.c2.03, B44.R2) and how a plot ends (S-R04.c2.06)
## Status: PROPOSED (design only; nothing is built from it before a ruling or a track that names it). Reference, not a mechanism (CLAUDE.md §0.05).
## Lane: FA. Track: R04.c2 (workplan v16 §7.4).

## 1. S-R04.c2.03: a route to the ending, design first

**What exists** (read, `engine/season/rosters.yaml: endings`, `queries/world_q.py::endings_reached`, `H-176`). The vocabulary and the step are built:
`peninsular_sovereignty` selects every settled territory under a realm rung and asks that one faction holds all of them; `SeasonDriver.season`
reports it. No ending is shown reachable in computed play (H-176, graded `absent`). The reason it records: no verb opens a `hold` on a territory
(`_seize_rung` refuses the territory kind; `march_target_kinds` is `[settlement]`; `confer` names offices only), and `terr_T15`, which has no settlement,
is unheld at build (H-186).

**Default by architecture (the plan's own default; ladder step 5).** A territory's holder is DERIVED from who holds its settlements. No new verb, no new
stored edge. Settlements already change hands by `march` and `seize` (R04.c4w's `seize_place` lands more of it). So:
- `holder_faction_of(territory)` (read-only, `queries/faction_q.py`) answers the one faction under which every settlement of the territory is held, else none.
  The `endings` row's `holds: {rung_kind: territory, settled: true}` reads it instead of a territory `hold` edge.
- The ending is then reachable by play exactly as far as war and seizure are: a faction that takes every settlement of every settled territory ends the game.
- Nothing is stored; the derivation is a fold of the settlements' holds, so a settlement lost un-holds its territory in the same season.

**What it changes in `engine/season/`:** one reader (`holder_faction_of`'s territory arm) and the `endings` row's selector; no verb, no write class,
no Fixtures setting. T-b (an act among the crossing's antecedents) keeps its meaning with the settlement's opening act as the antecedent.

**Falsifier a build would carry.** Planted: a hand-built world where one faction holds every settlement of every settled territory: `endings_reached`
returns `peninsular_sovereignty`; control: the same world with one settlement held by another faction returns `[]`. Realm line: none expected above 0 at
two or four seasons in the shipped realm (no faction can hold all fifteen); the design claims reachability, not frequency.

**B44.R2** (a life won or lost, and a realm ending, read at the narrative horizon) is a reading and waits on this route and on `determine` in the inquiry
row (B44.02); it reads, it builds nothing.

**Not decided here** (held for Jordan, not a block): GD-1's other clauses (Accord, Political Stability, two sustained seasons) stay uncarried, as the
`assumption_note` of the row says.

## 2. S-R04.c2.06: how a plot ends (§11 C7 is ruled)

**Ruling in force.** A plot ends in `succeed` or `revoke` on the seat it was laid for, its commits read in B32.14 (workplan v16 §11 C7: the bloodless form).

**What exists.** `conspire` executes about one act in ten (97, 87, 101 in two seasons at seeds 0 to 2) and nothing reads its product
(`loop/effects_information.py::_eff_conspire`): the plotter's `commit` to a `plot:<seat>` Proposition whose subject is the target holder, and a backer's
`commit` per recruit. The commits are the plot's strength, and ambitions (`world_q.ambitions`) already turn every backer's attention to the target.

**Design.**
1. A plot is laid for a seat (`plot:<seat>`, `target_seat`). Its end is not a new verb: the plotter ends it by an ordinary act on that seat.
   - the seat is held by the target, and the plotter holds the authority to strip it: `revoke` (the plot's backers are the audience B32.14's `revoke` term
     reads: `_recall_resisted` sums the regard of the persons sworn to the stripped seat, so a plot with many committed men sworn to the plotter's side
     is a room that does not resist);
   - the seat is vacant (the target died or was stripped) and the plotter holds a `successions` title: `succeed` (B32.14's claim room reads the holders
     on the rung and the sworn men; the plotter's backers who hold seats there add their regard).
2. The plot's commits are what B32.14's rooms already read as `legitimacy`/stance, so no new term is invented: a plot lays the ground (`commit` edges,
   attention) and the seat acts resolve on it. A plot whose seat is never stripped or claimed simply lapses with its commits (`commit` has its own close).
3. Nothing is added to `conspire`'s row; its `plot.laid` and `plot.joined` events stay the record that the room was prepared.

**Falsifier a build would carry.** Planted: two worlds identical except that in one the plotter holds a plot with three committed backers sworn to the target's
seat: his `revoke` is resisted less often (or his `succeed` opens more often) than in the control with no plot, over 400 seeds. Realm line: `revoke`/`succeed`
executed by a person who holds a plot for that seat above 0 in 2 of 3 seeds at 2 seasons (control: parent sha reads 0 `succeed` formed in the shipped realm).

**Open, not a ruling:** whether `succeed` after a plot needs the plotter to hold a title at all (the claim path today requires a `successions` title,
`state/gate.py::may_claim`); the design keeps that gate (REVOCATION_RULES and `may_claim` are not widened), so a plot against a seat the plotter has no
title to leaves only `revoke`.
