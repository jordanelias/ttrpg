# What Godot 4.7 supplies, subsystem by subsystem, and what the Python model should therefore not build

## Status: PROPOSED (2026-12-25). Lane: GO. Reference under CLAUDE.md §0.05: it changes no code, resolves nothing at runtime and ratifies nothing. Merging it ratifies nothing in it (held back, said in the pull request). One read-only critic attacked it once; its corrections are applied and were not themselves reviewed (§12).

Written at Jordan's request, relayed by the coordinating session: *"have Fable interrogate each subsystem in terms
of Godot capabilities: we do not necessarily need to design/build in Python what is already provided for in Godot,
eg how to do a 2D map, which means we need to ensure that what we build is commensurate with what Godot can
actually supply for us without us coding it all bespoke"*.

**What it changes in `engine/season/`: nothing now.** It names work to leave unbuilt, seven things the Python
model must hand out that it does not yet (§9), and one reading for Jordan to correct if it is wrong (§10).

---

## 1. The answer

**The Python model is not, on the whole, building what Godot supplies.** Nothing in `engine/` or `modules/` draws,
lays out, animates, plays sound, keeps a wall clock or writes a save file. What it builds is rules, and for rules
Godot 4.7 supplies almost nothing the oracle can use: its pathfinder states no order among equal paths, its random
generator's algorithm is "an implementation detail", its physics "is not deterministic", its vectors are 32-bit,
its sort is not stable, and it has no BLAKE2b. Each of those is quoted from the 4.7 pages in §5.

**The mismatch runs the other way.** Godot can draw the map, the menus, the battle and the journal with no bespoke
engine work, but only from data the Python model hands it, and the model hands out very little: the one channel a
client has (`play_surface.serve`) carries a person's situation and offer, and no decision inside a fight, a battle
or a sitting can cross it. So the finding is less "stop building X in Python" than "build nothing for display in
Python, and expose seven things" (§9).

**No card of workplan v18 is made unnecessary by Godot.** Two (INST/2, INST/3) have a printing half that should
stay small, and the cards on roads, news and days are rules that stand.

**Where Godot does make other planned or standing work unnecessary** (detail in §8):

1. **The 2D map needs no Python at all.** The geography file is already a 1920 by 2880 canvas of polygons, points
   and polylines, and already sits whole in an export. Godot's `Polygon2D`, `Line2D`, `Area2D` and `Camera2D` draw,
   pick and pan it as it stands.
2. **The older free-movement march design should stay unbuilt**: a hex grid with A* over a terrain-cost field, with
   pixel vision ranges and march budgets. Three blocks of the geography file exist only for it and no code reads
   them. Godot's grid pathfinder has no hexagonal cell, so that design would need bespoke search on both sides. The
   settlement graph the code did build needs 26 lines. This rests on one reading of a ruling (§10).
3. **The route search need never be ported.** There are 1,560 ordered pairs of settlements; their paths and costs
   can cross as a table.
4. **No player-facing display belongs in the three Python viewers** of fights and battles. They stay what they
   are, instruments Jordan has ruled from, until the seat can play the same streams.
5. **No Python writer of `.tres` files.** Godot reads the exported JSON directly, and where Layer 1 wants generated
   resources Godot's own `ResourceSaver` can write them from that JSON (§6.5).
6. **One registered module that was never built, and half of another** (`scene_timer`; the zoom half of
   `game_director`) describe what Godot's `Timer` and scene switching do. They should not be built in Python.

**What must stay in Python as the rule**, whatever Godot offers: who borders whom and what a road costs; the days of
a journey and where an army is on each; every position on a battlefield, since position decides contact, casualties
and rout; every draw; the season and the day; the log and its causes; the snapshot that is the save; and what the
player may know.

**Not found:** `claude/mb-movement`. No branch of that name was on the remote at 04:55 UTC on 25 December, and no
claims row names it. §8 says what its likely subject is, what `claude/army` and the ninety-day branch build, and
gives the test to put to the movement work when it is pushed.

---

## 2. What was read, and how far each claim is checked

- **Godot documentation.** Only the 4.7 branch of the official documentation (`docs.godotengine.org/en/4.7`, and
  the same text as source at `github.com/godotengine/godot-docs`, branch `4.7`). I opened 21 pages myself; every
  unmarked quotation in §5 is from those. Two readers fetched about 110 further pages and returned quotations; one
  checked its 123 quotations by program against the rendered pages, the other did not. Their quotations are marked
  **(r)**.
- **This repository** at `ff0896b6` (the tip of `main` when the session started), after `git fetch --unshallow`.
  Line numbers are of that tree unless a branch is named. I opened the functions cited in §6.1, §6.2, §6.6, §6.7
  and the trace switch in §6.3. Figures for the battle module's internals, the event log and the loaders came from
  one reader's inventory and are marked **(r)**: I did not open those functions.
- **Branches.** `origin/claude/fable-next-steps` at `3aee53aa0` (workplan v18: its head and the nine cards cited);
  `origin/claude/days-spine` at `7027f4614` (I opened `route`, `road_days`, `army_days` and the player's notebook in
  `play_surface.py`; the rest is a reader's report, **(r)**); `origin/claude/army` (a reader's report only).
- **The implementation repository** `jordanelias/valoria-game` at `9aa6f35`, cloned read-only.
- **Rulings**: the Godot ledger rows, `ED-IN-0285`, `-0302`, `-0303`, `-0306`, `04_CODE_ARCHITECTURE.md` §C.12,
  `holonic_ARCHITECTURE.md` §45 to §51, the port decision record, and the ratified suspension design for playable
  combat. A reader swept `.audit/`, `.designs/`, `proposals/` and `evidence/` for earlier Godot research; what it
  found that bears on this report is cited where used.
- **Nothing was run.** No Godot binary is in this container, so no claim about GDScript speed is measured.

`[SKIPPED: the design references behind eleven CURRENT.md rows (the faction set, clocks, threadwork, scale
transitions, player agency, articulation, NPC behaviour, propagation, decision policy) — heads only or unopened;
they are quarantined reference, and those rows of §7 rest on what exists in code]`

---

## 3. The rulings that bound the answer

None of these is re-opened here.

| ruling | what it fixes | where |
|---|---|---|
| The engine is the Godot 4.7 series | the version every page below was read at | `ED-GO-0002` |
| Python stays the oracle; the seat is a Godot view client on a pipe; the engine port comes later, layer by layer, each proved hash-equal on seeds 0, 1 and 2 | Godot is for presentation until the port; "View layer only; no game rule in GDScript" | `ED-GO-0010`; `FORK:bab31c2c7:evidence/2026-12-14-state-of-the-union/godot_decision.md` §7 step 8 |
| The port's hash: BLAKE2b written in GDScript first; "if BLAKE2b proves impractical: the oracle's mix moves to SHA-256 at the next slice boundary" | the one place Godot's missing facility touches the oracle is already decided | the same record, §7 step 4 |
| The port's data loaders read `season_registries.json` and `sim_params.json` | JSON is the form the registries cross in | the same record, §7 step 10(a) |
| A port never corrects its oracle | a disagreement is fixed in canon and re-exported | `ED-1050`; CLAUDE.md §6 |
| No number reaches the port out of prose | values cross through typed exports | CLAUDE.md §5 |
| The contract is frozen | a change to the encoding, the hash, the draw, the pins' format, the offer digest or the entry point writes an `ED-GO-` row | `ED-GO-0011` |
| Five Godot idioms are rejected | `World` is no autoload; carriers are no `Node`; the log is not signals; no global generator; a refusal is a typed value | `04` §C.12 |
| Godot's words name Godot's things; a playable module is a scene; nodes live only in `game/` | where the scene tree may be used | `ED-IN-0302`, `ED-IN-0303`; `holonic` §45 |
| What the player plays: as minigames, "personal combat, personal combat on tactical grid, mass battle, mass battle on strategic map, social contests, fieldwork and investigations"; as management spaces, "governance, faction management, character sheet (as interactable)"; and a world surface, "where a player interacts with the world directly where they can encounter NPCs and events". The season loop calls each scene and handles what it returns; a contest between non-players "does not call forward a playable scene" | which parts get a Godot scene, and that the computed path never needs one | `ED-IN-0285` items 13, 16, 18; `engine/season/rosters.yaml: module_kinds` |
| A playable fight is a call out to a scene that returns the same typed output as the computed one; equal choices give an equal world hash | a combat scene may not decide an outcome by its own means | `proposals/2026-10-07-grid-mode-suspension.md` (RATIFIED; it designs personal combat's call) |
| The army menu is a Python list of lawful options; "no Godot screen now" | menus are data first | `ED-IN-0306` |
| The snapshot is the save; replay is a test device | what a save file holds | `holonic` §50 |
| The interface shows only what the character holds | what any map or tooltip may display | `04` §C.11 |

`valoria-game` today holds `project.godot` (features `"4.7"`), a CI file pinned to `4.7.1-stable`, a README and six
empty asset folders: no script, scene or resource. Nothing is built there, so nothing below collides with work done.

---

## 4. The test that divides the work

**A thing is a rule if some seed exists for which removing or changing it changes `World.content_hash()`, or if it
decides what the player may know (`04` §C.11).** Everything else is presentation, or an instrument an agent reads.
Godot's facilities then fall into three kinds.

| kind | Godot facilities | use |
|---|---|---|
| **Presentation** | `Control` and its containers, `Polygon2D`, `Line2D`, `TileMapLayer`, `Camera2D`, `Tween`, `AnimationPlayer`, audio players and buses, signals inside `game/`, `InputMap`, translation, `ConfigFile` | Use freely. Build none of it in Python. |
| **Carriage** | `JSON`, `FileAccess`, `OS.execute_with_pipe`, export filters | Use. The Python side must emit shapes that survive them (§6.5). |
| **Computation that could decide a rule** | `AStar2D`, `AStarGrid2D`, `Geometry2D`, `RandomNumberGenerator`, `Array.sort`, `hash()`; and, differently, physics, collision, `NavigationServer2D`, `Timer` | Not for a rule while the oracle stands. For display only. |

The third kind fails in two different ways, and the difference matters.

- **`AStar2D`, `RandomNumberGenerator`, `Array.sort`, `Geometry2D`** are repeatable inside one build of Godot (the
  generator's page: "A given seed will give a reproducible sequence of pseudo-random numbers"). What they break is
  *agreement with the oracle*: the documentation does not say which of two equal paths is returned, which
  algorithm the generator uses from one version to the next, or how equal elements are ordered. Hash equality with
  the Python model is the port's only proof (`ED-GO-0010`), so a rule computed by one of them cannot be proved.
- **Physics and the navigation server** break *replay itself*: the pages say physics is not deterministic and that
  navigation settles on the physics frame, optionally on another thread. A rule computed by them is not the same
  twice.

**After the oracle is retired**, if it ever is (the port decision's step 12), agreement with Python stops
mattering, and the ported search, hull and draw would then be bespoke code beside native facilities. That is the
moment to weigh replacing them, at the price that saves and replays then depend on the Godot version. Until then
the first group is unusable for a different reason from the second, and only the second is unusable for good.

---

## 5. What the 4.7 documentation says about determinism

Unmarked rows were opened by me. `C/x` is `https://docs.godotengine.org/en/4.7/classes/class_x.html`; `T/x` is
`https://docs.godotengine.org/en/4.7/tutorials/x.html`.

| facility | the page says | page | consequence |
|---|---|---|---|
| `AStar2D` | Its one determinism sentence is about the nearest point: "If several points are the closest to `to_position`, the one with the smallest ID will be returned, ensuring a deterministic result." Nothing is said of the order among equal-cost paths. | `C/astar2d` | The oracle breaks ties by sorted ids (`geography.py:54`). Godot's choice among ties is unstated, so it cannot be proved equal. Whether two real routes tie was not checked. |
| `AStarGrid2D` | Cell shapes are `CELL_SHAPE_SQUARE`, `CELL_SHAPE_ISOMETRIC_RIGHT`, `CELL_SHAPE_ISOMETRIC_DOWN`. No hexagon. | `C/astargrid2d` | A hex grid gets no help from it. |
| `TileSet` | Tile shapes include `TILE_SHAPE_HEXAGON`. | `C/tileset` | Hexes can be drawn; they cannot be path-searched natively. |
| `NavigationServer2D` | "Most NavigationServer2D changes take effect after the next physics frame and not immediately." A map's synchronisation can use "an async process that runs on a background thread." | `C/navigationserver2d` | Its answers depend on frame timing. Display only. |
| `RandomNumberGenerator` | "It currently uses PCG32." "The underlying algorithm is an implementation detail and should not be depended upon." "A given seed will give a reproducible sequence of pseudo-random numbers." | `C/randomnumbergenerator` | Repeatable within a build; not a contract across versions; not the oracle's keyed draw. No draw of the game may come from it (§C.12 rejection 4 already says so). |
| `HashingContext` | `HASH_MD5`, `HASH_SHA1`, `HASH_SHA256`. | `C/hashingcontext` | No BLAKE2b, which every draw and every state digest of the oracle uses (§6.7). |
| `int` | "Signed 64-bit integer type… When it exceeds these bounds, it will wrap around." | `C/int` | 64-bit mixing is possible in script, with care over sign. |
| `float`, `Vector2` | `float` is "a 64-bit double-precision floating-point number". `Vector2`: "By default, these floating-point values use 32-bit precision, unlike float which is always 64-bit." | `C/float`, `C/vector2` | No game quantity may pass through a `Vector2`. The map's coordinates are whole numbers up to 2,880, which 32 bits hold exactly; distances computed from them are not. |
| `JSON` | "Numbers are parsed using `String.to_float()`". "converting a Variant to JSON text will convert all numerical values to float types." | `C/json` | Every number arrives as a float: a whole number at or above 2^53 changes value, and the difference between 1 and 1.0 is lost for all of them (§6.5). |
| `Dictionary` | "Dictionaries will preserve the insertion order when adding new entries." | `C/dictionary` | Matches the oracle's assumption; `holonic` §49 still says to sort by a content key. |
| `Array.sort` | "The sorting algorithm used is not stable." | `C/array` | Python's sort is stable. Wherever the oracle orders by a key that can tie, the port may order differently. Not in the port decision's hazard list. `[GAP: the oracle's sort sites were not audited for keys that can tie]` |
| `OS.execute_with_pipe` | Returns `"stdio"`, "FileAccess to access the process stdin and stdout pipes (read/write)". "It will not terminate when Godot terminates." "This method is implemented on Android, Linux, macOS, and Windows." | `C/os` | The pipe the seat is planned on exists in 4.7 (the port decision had this unverified). The client must end the engine process itself. Not the web. |
| physics | "Physics in Godot, regardless of physics engine, is not deterministic". **(r)** | `T/physics/physics_introduction` | No contact, collision or overlap computed by Godot may decide anything. |
| rounding, remainder | `round`: "halfway cases rounded away from 0". `%` on negatives "use[s] truncation instead of rounding towards negative infinity." **(r)** | `C/@globalscope`; `T/scripting/gdscript/gdscript_basics` | Both differ from Python. The frozen contract already carries vectors for each (`ED-GO-0011`). |

---

## 6. By topic

Each topic answers the same six questions: what the Python model builds or plans; what Godot supplies; what should
not be written in Python; what must stay as the rule and why; what the model must expose; and what would be lost.

### 6.1 Map and geography

- **Python has.** One authored file, `systems/settlements/valoria_geography_v30.yaml` (952 lines): a canvas of
  1920 by 2880 with the origin at the top left; 17 provinces, each with an anchor point and a polygon; 40
  settlements with coordinates; 26 territory borders; 60 settlement links; 20 terrain polygons; a river as a
  polyline, a lake as an ellipse, two bridges; a terrain cost table. The world itself holds no coordinates: places
  are rungs in a containment tree, built from this file at boot. No code draws a map.
- **Godot supplies.** `Polygon2D` (a closed polygon from points), `Line2D` (a polyline), `Area2D` with
  `CollisionPolygon2D` for picking (`input_event`: "Requires `input_pickable` to be true" **(r)**), `Camera2D`
  (zoom, limits, smoothing), `CanvasLayer` for panels over the map, custom drawing through `CanvasItem._draw`, and
  `TileMapLayer` with square, isometric, half-offset and hexagonal tiles if a tile map is wanted.
- **Do not write in Python.** A renderer of any kind; zoom levels; hit-testing; label placement; a hex overlay;
  fog drawn from pixel radii. Do not redraw `systems/settlements/valoria_map_v30.svg` (518 lines) or
  `systems/world/adjacency_map.jsx` (214 lines) to keep up with the file: each is a second copy of coordinates that
  no game code reads, and an earlier note already records the picture as stale
  (`proposals/2026-12-23-content-and-events/11_geography_and_threadwork.md:18` **(r)**). The SVG is pinned in
  `references/canonical_sources.yaml:91` and hashed by the freshness gate, so retiring it means removing its pin.
- **Stays in Python, and why.** The borders (`adjacent_territories`), the settlement links, the terrain of each
  settlement's ground and the river test. They are rules: borders couple neighbouring sites' wear
  (`loop/matter.py:225`), links and terrain price a journey, and anchor, polygon and river choose a battle's
  terrain (`modules/mass_battle/terrain.py` **(r)**).
- **Must expose.** Nothing new for the static map: the whole file is already copied losslessly into
  `engine/engine_params/season_registries.json` under its own path, and its ids (`T1`, `S-001`) are the ids the
  world's rungs are built from. What is missing is the *state* to colour it with (§9, item 2).
- **Lost if Godot owned it.** If the map were painted or edited in the Godot editor, the editor's file would
  become a second owner of coordinates that price routes and choose battle terrain, and the oracle would have to
  import from the other repository, against CLAUDE.md §5. So the YAML stays the head and Godot generates its nodes
  from the export; art sits beneath as a texture on the same canvas. The cost Jordan would notice: a border cannot
  be dragged in the editor; it is moved by editing numbers in the file.
- **Polygons or tiles.** No ruling decides it. The data is polygons, so a polygon map needs no conversion; a tile
  map would need the canvas rasterised by a tool nobody has written and would give the rules nothing.

**Blocks of the geography file that no game code reads** (searched `engine/`, `modules/`, `systems/*/sim`, `tools/`
and the tests):

- `scale_anchors`, `vision_range`, `march_budget`, `forgetting_zone`, `altonian_passes`, `poi_catalog`: read by
  nothing; each occurs only in the export. `scale_anchors` (`hex_grid_size_px`, `strategic_to_tactical_zoom`,
  `settlement_scene_radius`) are view constants and belong to the Godot project. `vision_range` and `march_budget`
  are in pixels and belong to the unbuilt design in §8 item 2.
- `radiation_bands`: read by one test, as the independent control of the border reading
  (`engine/season/tests/test_in35_lattice_coupling.py:78`; `data/geography.py:145` says why the game code does not).
- `bridges`: deliberately unread, and marked as an assumption for Jordan to correct
  (`modules/mass_battle/terrain.py:40`, `:241`): a bridge does not cancel a river crossing because honouring one
  "needs either a route model… or a snapping distance no source states". That is a rule awaiting a decision, not
  view data. The route model it asks for now exists as the settlement graph.

### 6.2 Pathfinding and routes

- **Python has.** One graph search in the whole tree: `shortest_path`, a Dijkstra of 26 lines over 40 settlements
  (`engine/season/data/geography.py:54`), with `route_over` (`:92`) pricing each step by the terrain of the
  settlement entered; a mountain may not be entered. Ties go to the path whose ids sort first. On `main` its two
  consumers ship switched off (`route_pricing="off"`, `road_hazard="off"`, `data/fixtures.py:2178`, `:2291`). On the
  ninety-day branch it is live: `road_days` and `army_days` (`queries/world_q.py:4158`, `:4170` there) turn the
  cost into days at 7 a leg for a traveller, 3 for a rider and 10 for an army **(r)**.
- **Godot supplies.** `AStar2D` (weighted points, one-way links, overridable cost), `AStarGrid2D` (square and
  isometric grids), `NavigationServer2D` with agents and avoidance; and for showing a route, `Line2D`, `Path2D`
  with `PathFollow2D` ("The distance along the path, in pixels" **(r)**) and `Tween`.
- **Do not write in Python.** A*, heuristics, a grid, a navigation mesh, steering, a position part-way along a
  road, or any smoothing of a marker's motion. The 26 lines are enough for 40 settlements.
- **Stays in Python, and why.** The route and its days. They decide what a journey costs a person's season, when a
  letter or a rider arrives, and when an army reaches a town. `AStar2D` could compute a shortest path over the same
  graph, and an overridden cost with no two paths equal would even remove the ties; but the proof that it agrees
  with the oracle would still have to be made pair by pair, which is the table below.
- **Must expose.** While the seat is a client: the path the oracle chose, as the list of settlement ids, with the
  day of departure and of arrival, on anything shown moving. For the port: **the route table itself**. A route is
  a function of two settlements and the file, so all 1,560 ordered pairs, each with its path and cost, can be
  exported once behind a `--check`. The port then looks a route up and ports no search at all. If play ever closes
  a road (v17 lists `bar the road` as not built, `workplans/valoria_workplan_v17_part4.md:429`), the 26 lines are
  ported then and the table becomes their proof.
- **Lost if Godot owned it.** Proof of agreement with the oracle wherever two routes tie.

### 6.3 Mass-battle movement

- **Python has.** A full tactical simulation in continuous space: a square field (`BATTLEFIELD_SIZE = 387`), units
  of cells of 50 to 100 men each holding a float position, formation footprints, facing with front, flank and rear
  arcs, reach and body overlap, a time-of-impact clamp, body separation, and a convex hull for envelopment
  (`modules/mass_battle/hierarchy/units.py`, 2,849 lines; `geometry.py`, 421; `perimeter.py`) **(r)**. A bout is up
  to 18 ticks. Movement inside a battle is straight goals and waypoints; there is no search. The season calls
  `resolve_field` (`massbattle.py:912`), which returns shares, rout and concession and no positions. A commander's
  orders enter at windows: `decide(view)` "is read at each window of each bout" and returns an action
  (`massbattle.py:998`). At the strategic level an army is a record; on `main` a march relocates it within the
  season, and on the ninety-day branch it takes 10 days a leg and "stands nowhere until arrival" **(r)**.
- **Godot supplies.** In kind, much of this: `Area2D` and physics bodies for contact, `NavigationAgent2D` with
  "RVO collision avoidance" **(r)** for units keeping apart, `Geometry2D.convex_hull` and
  `is_point_in_polygon`, `MultiMeshInstance2D` to draw thousands of men in one call. The module's own hull and
  point-in-polygon do duplicate `Geometry2D`; both feed outcomes, so by §4 they stay.
- **Do not write in Python.** Any player-facing display of a battle or a fight. Three viewers exist as
  instruments: `systems/mass_battle/sim/workbench/` (`server.py`, 181 lines; `trace.py`, 157; `static/index.html`,
  535), `systems/mass_battle/sim/walkthrough_template.html` (648) and `systems/combat/combat_engine_v1/workbench/`
  (`server.py`, 143; `static/index.html`, 318). Jordan ruled from the walkthrough on 1 November (`ED-MB-0081`, "on
  walkthrough ticks 8 to 11"), so they are in use and are not to be frozen. What should not happen is their growth
  into the player's view of a battle: that is the seat's, and it reads the same streams.
- **Stays in Python, and why.** All of the motion. Positions decide who touches whom, on which arc, and therefore
  casualties and rout. Godot's physics is documented as not deterministic and its navigation settles on the
  physics frame, so a battle moved by Godot could not be recomputed at all. This is the largest body of
  engine-like code in the tree and none of it can be handed over.
- **Must expose.** The engine already emits per-tick `positions` snapshots inside a `tracing()` block
  (`modules/mass_battle/resolution.py:21`), which the workbench replays. The season's path opens that block with
  `spatial=False` (`massbattle.py:778`), so a field fought in a season yields none. To show a battle the seat needs
  that stream for the one battle the player watches, sent up to each window so that he decides on what he has
  seen: per tick, each unit's cells, facing and state. Godot then plays it with `MultiMeshInstance2D` and `Tween`.
  Recording it must not move the world hash; the block is already documented as observing only.
- **Lost if Godot owned it.** Every pin and every season hash that contains a fought field, and with them the
  property that a battle the player watched is the battle the realm had.

### 6.4 UI and menus

- **Python has.** No interface. `decision/sheet.py` (671 lines) is the person-side data: `Situation`, `Offer`,
  account, stories, portents, recap. `harness/play_surface.py` (579 lines) holds `board`, text printers
  (`deliberation_lines`, `transcript`), the JSON form (`wire`, `deliberation_message`) and the pipe (`serve`,
  `:408`). `harness/military_menu.py` lists lawful army options as data, as `ED-IN-0306` ruled.
- **Godot supplies.** `Control`, "Base class for all UI-related nodes" **(r)**; containers that place their
  children; `Tree` ("The tree items can be selected, expanded and collapsed. The tree can have multiple columns"
  **(r)**); `ItemList`; `RichTextLabel` with formatting and clickable spans (`meta_clicked`); `TabContainer`,
  `PopupMenu`, dialogs; `Theme` for styling; focus neighbours for keyboard and controller; tooltips; `InputMap`
  for rebinding; translation through `tr()` and `tr_n()` from CSV or gettext files; and screen-reader support
  ("Godot uses the AccessKit library for screen reader integration" **(r)**, with the caution that "significant
  amounts of work are required").
- **Do not write in Python.** Layout, wrapping, paging, colour, menus, prompts, sorting and filtering controls,
  collapsible groups, tooltips, key handling, or sentences meant for the player. The text printers are instruments
  for an agent to read a run; keep them at that.
- **Stays in Python, and why.** What is offered, in what order, at what odds and cost, and what the person knows.
  Those are the decision layer's outputs, and what he knows is a rule by §4's second clause: the marker, the
  portents, the recap and the reveal write nothing to the world and are still not Godot's to compute.
- **Must expose.** §9 items 1, 3, 4 and 6.
- **Lost if Godot owned it.** Nothing, provided a control only ever sends back a pick. One caution from the
  pages: the built-in focus actions "should not be used for any gameplay code" **(r)**.

### 6.5 Data loading

- **Python has.** One YAML reader that refuses a duplicated key, one `load_all`, boot refusals, and exporters with
  a `--check` round trip writing fourteen files under `engine/engine_params/` (the largest,
  `season_registries.json`, is 1.5 MB and copies 21 authored files losslessly) **(r)**.
- **Godot supplies.** `JSON.parse_string`, `FileAccess.get_as_text`, custom `Resource` classes saved as `.tres`,
  `ResourceLoader`, `ResourceSaver`, and export filters ("non-resource files such as .txt, .json and .csv" must be
  named to be exported; "Files and folders whose name begin with a period will never be included" **(r)**).
- **Do not write in Python.** A writer of Godot's `.tres` text format, or any second serialisation of a registry.
  Layer 1 allows "`Resource` (`.tres`) or JSON, **one loader**" for the registries (`04` §C.12) and plans generated
  resources for authored world data: `data/` is "GENERATED .tres only — never hand-authored" (`holonic` §45), and
  venues, doors and matter kinds are "Res + generated `.tres`" (§46, `:1782`). The port decision then settles the
  registries: its loaders read the JSON exports (§7 step 10(a)). Neither needs a Python emitter. Where JSON
  serves, nothing is generated. Where a resource is wanted, `ResourceSaver` ("save resource data to text-based
  (e.g. .tres or .tscn) or binary files" **(r)**) writes it from the exported JSON in a headless Godot script, so
  the format stays Godot's to maintain.
- **Stays in Python.** The authored heads and the exporters (CLAUDE.md §0.05, §5).
- **Must expose.** §9 item 5. JSON is not free of work on the Godot side: every number arrives as a float, so the
  reader needs to be told which are whole numbers.
- **Lost if Godot owned it.** A registry authored as a `.tres` in the other repository would be a fact the oracle
  cannot read.
- **Testing.** "GDScript does not feature an integrated unit testing framework" **(r)**. The parity proofs do not
  need one: a script run with `--headless --script` that prints the hashes is native (`holonic` §45.2 plans it).

### 6.6 Save and load

- **Python has.** A snapshot codec: `encode` and `decode` (`engine/season/state/world.py:450`, `:584`) over a
  tagged canonical encoding with floats as their bits, and `resume` (`harness/scenarios.py:161`), which finds for
  itself which of a scenario's settings a snapshot was made under. Nothing outside tests calls `encode`: no file
  is written, and the pipe has no message for it.
- **Godot supplies.** The file side only: `FileAccess` to `user://` ("when the game is running, the project's
  file system will likely be read-only" **(r)**), compression, `open_encrypted_with_pass`, and `ConfigFile` for
  settings. Its own persistence (`ResourceSaver`, or the tutorial's group of nodes written as JSON lines) saves
  nodes and resources, which §C.12 keeps the world out of. `var_to_bytes` is documented with no promise of a
  stable form **(r)**, so it cannot be the format a hash is taken over.
- **Do not write in Python.** Slots, file names, an autosave schedule, settings storage, compression, thumbnails
  or a save menu.
- **Stays in Python, and why.** The snapshot itself. It is the encoding the world hash is taken over, and Layer 1
  rules that the snapshot is the save.
- **Must expose.** §9 item 4.
- **Lost if Godot owned it.** There is nothing Godot could own here: it has no access to the world's state.

### 6.7 Randomness

- **Python has.** A draw that is a function of its key and nothing else: `H(seed, tick, subject, purpose)` is
  BLAKE2b at 8 bytes (`engine/season/state/ids.py:17`), re-mixed per ordinal (`engine/dice_engine/draw.py:38`), the
  uniform taken from the top 53 bits. There is no generator object. State digests are BLAKE2b at 16 bytes
  (`state/world.py:442`, `:2002`). Those four are the only BLAKE2b sites in game code.
- **Godot supplies.** `RandomNumberGenerator` and the global `randi()` and `randf()`; `randfn` for a normal
  deviate; SHA-256 through `HashingContext`.
- **Do not write in Python.** Nothing further. The kernel's vectors are already exported as text
  (`engine/engine_params/kernel_vectors.json`).
- **Stays in Python, and why.** Every draw that can change the world. Godot's generator may still be used for
  what changes nothing: particle scatter, idle variation, which of three footstep sounds plays
  (`AudioStreamRandomizer` does that itself **(r)**).
- **Lost if Godot owned it.** Agreement with the oracle, and stability across engine versions by the
  documentation's own warning.
- **BLAKE2b.** Godot has none. The port decision already rules on it (§3): write BLAKE2b in GDScript and prove it
  on the vectors; if that proves impractical, move the oracle's hash to SHA-256, which Godot computes natively.
  Three facts for whoever runs that step. The fallback edits the four sites above and moves every seeded result:
  the same odds, different happenings at each seed. A later review found the fallback had no owner in the plan
  (`evidence/2026-12-15-v15-integration/reports/S-R09.md:95` **(r)**). And v18 re-records stored results three times
  (PINS/1, PINS/2, PINS/3, "the same card" after each wave), so the fallback could ride any of them, though the
  PINS card excludes "the hand-built encoder vectors… the combat and threadwork goldens", which a change of hash
  would also move.

### 6.8 Time and turns

- **Python has.** `w.tick` is a season. On `main` a season is five laps. On the ninety-day branch a season is 90
  days in five stretches, acts and events carry a day, dated things fire in the stretch that holds their day, and
  two queues hold what is under way (letters, journeys and long work) **(r)**. All of it is hashed state.
- **Godot supplies.** Only wall time and frames: `_process`, `_physics_process` ("a fixed rate, 60 times per
  second by default" **(r)**), `Timer` ("An unstable framerate may cause the timer to end inconsistently" **(r)**),
  `SceneTree.create_timer`, `Engine.time_scale`, and pausing through each node's process mode. For the port, one
  thing that is native and already named by Layer 1: `WorkerThreadPool.add_group_task` over persons for
  DELIBERATE (`holonic` §51), so no thread pool is written.
- **Do not write in Python.** Pacing, a speed control, pause, or the delay between showing one event and the
  next. These are how fast the client asks for and plays back what the oracle already resolved.
- **Stays in Python, and why.** The season and the day. Godot has no game calendar, and §C.12 rejection 2 exists
  to keep a node's clock from becoming a fourth clock.
- **Must expose.** The day on everything the player is shown, so a stretch can be played back in order.
- **Lost if Godot owned it.** A world whose time depends on frame rate.

### 6.9 Events

- **Python has.** `Event` and an append-only log that checks causes, receipts and order (`state/log.py` **(r)**).
  Consumers pull from it. There is no bus, no subscription and no listener, and none is wanted.
- **Godot supplies.** Signals: "Signals allow all connected Callables… to listen and react to events, without
  directly referencing one another" **(r)**. The pages read do not state the order in which a signal's listeners
  are called.
- **Do not write in Python.** An observer registry, a notification queue for the interface, or callbacks on
  append for a client.
- **Stays in Python.** The log (§C.12 rejection 3).
- **Must expose, with one reading of §C.12 made explicit.** §C.12 says to emit one signal per appended event at
  the `game/` boundary. The play surface adds a rule that narrows it for a seated player: "A PLAYER-FACING
  PRESENTATION IS TRIGGERED BY AN `AccountRow` OF THE SEATED PERSON, NEVER BY A LOG EVENT"
  (`harness/play_surface.py:60`), because the log is the whole world and the player holds only what one person has
  learned (`04` §C.11). So what crosses to the seat is the seated person's new account rows, and the signal is
  raised on those (§9 item 1).
- **Lost if Godot owned it.** Causes, order and receipts, as §C.12 says.

### 6.10 Animation and audio

- **Python has.** Nothing, and should build nothing.
- **Godot supplies.** `AnimationPlayer`, `AnimationTree`, `Tween` ("more suited than AnimationPlayer for
  animations where you don't know the final values in advance"), `AnimatedSprite2D`, particles; `AudioStreamPlayer`,
  buses with effects, and streams that sequence, layer, randomise or cross-fade music; WAV, Ogg Vorbis and MP3
  import **(r)**.
- **Stays in Python.** Nothing, with one guard for the Godot side: the end of an animation
  (`animation_finished`, a tween's end, a method-call track) may release the next message already resolved; it may
  never write to the world or choose an outcome.
- **Must expose.** Only what §9 already lists.

---

## 7. By subsystem

One row for each row of `CURRENT.md` (some share a row), then two rows for what `ED-IN-0285` rules playable and
`CURRENT.md` has no row for. "Do not build" means in Python. Rows 9, 11 to 17 and 22 rest on what exists in code,
not on their design references (§2).

| # | subsystem | Python builds or plans | Godot supplies | do not build | stays the rule | must expose |
|---|---|---|---|---|---|---|
| 1 | The season loop | the driver, the five steps, the registries | the frame loop, `Timer`, the scene tree; `WorkerThreadPool` for the port | pacing, pause, a frame-driven step, a thread pool | the season, the day, the order of a fold | a step a client can drive (it has one: `serve`); day stamps; decision windows (§9 item 6) |
| 2 | The code architecture | text | n/a | n/a | n/a | n/a. §6.5 and §6.9 each note one place where its Godot rows are read together |
| 3 | The plan | v17 active; v18 proposed | n/a | see §8 | n/a | n/a |
| 4 | Strife flows; the narrative engine | readings over the log: `storybar`, `chronicle`, `strife`, `arc` | `RichTextLabel`, translation tables, clickable spans | sentences for the player; a templating engine | which troubles exist and who is in them | rows and message keys, not finished sentences (§9 item 3) |
| 5 | Character model, decision layer | pursuits, axes, the chooser, the sheet | `Control` widgets for a sheet | a sheet layout; a creation screen | every choice and its scoring | the `Situation` (sent today); the creation rows |
| 6 | Personal combat | a duel between two bodies on continuous range; no grid | `AnimationPlayer`, `Tween`; `TileMapLayer` if a grid of named persons is built | timing windows, reactions keyed to frames, any player-facing display | the fight, and any position that changes reach or arc | the fight's trace, which exists (`CombatOutcome.trace`, "the scene's events, for a viewer", `queries/inputs.py:974`), and its decisions as windows (§9 item 6) |
| 7 | Mass battle | §6.3 | §6.3 | player-facing display | all motion and contact | the positions stream for the watched battle; its windows |
| 8 | Social contest | the roll, the proceeding, the evidence | `Control`, `RichTextLabel`; no dialogue system is built in | a dialogue interface | the roll and the proceeding | the board, the sitting and the case file as data; its windows |
| 9 | Faction, political | a faction is a resolved view, never stored | map fills by `Polygon2D.color`; panels | a faction screen | the view's computation | the view as the seated person holds it |
| 10 | Settlement, territory | `modules/settlements/`; the geography file | §6.1 | §6.1 | borders, links, terrain, yields | §9 item 2 |
| 11 | Clocks and tracks | folds over the log (`queries/clock.py` **(r)**) | `ProgressBar`, `TextureProgressBar` | a clock widget; a timer | the fold | each clock's value as the person holds it |
| 12 | Threadwork | an oracle under `systems/threadwork/sim/`, unwired | shaders, particles, `Line2D` | any visual | the leap and operation rolls | nothing until it is wired |
| 13 | Fieldwork, investigation | finding covert trails (`modules/fieldwork/`) | a walkable scene: `TileMapLayer`, `NavigationAgent2D`, `Area2D` triggers | a room, movement in it, or what a trigger looks like | what is found, by the roll | the lawful acts at a place, as offers. A trigger in the scene may only send a pick. |
| 14 | Scale transitions | design reference only | scene switching, `Camera2D` zoom, `SubViewport` | zoom levels, transition effects, the `scale_anchors` constants | which scene the loop calls (`ED-IN-0285`) | the scene to open and its typed input |
| 15 | Player agency | design reference only | `InputMap`, `Control` | input handling | what a pick may be | the offer |
| 16 | Articulation | design reference only | translation, `RichTextLabel` | player-facing wording | n/a | message keys |
| 17 | NPC behaviour | the decision layer (row 5) | `NavigationAgent2D` for walking about a scene | idle movement, schedules for show | every decision | n/a |
| 18 | Wrapper doctrine (archived); propagation | no code | n/a | n/a | n/a | n/a |
| 19 | Dice, resolution | the keyed draw, the float rules, the degree ladder | SHA-256; nothing else usable | n/a | all of it | vectors (exported) |
| 20 | Board game (evacuated); campaign driver (retired) | nothing | n/a | n/a | n/a | n/a |
| 21 | Godot conversion | the frozen contract and the pins | everything in §4's first two rows | a `.tres` writer; a dependence on a test plugin for parity; a port of the route search | the oracle | §9 |
| 22 | Decision policy | a draft | n/a | n/a | n/a | n/a |
| 23 | The world surface (`ED-IN-0285` item 18; `module_kinds`: "DELIBERATE's player mode, unbuilt") | nothing yet | the most of any scene: rooms from `TileMapLayer`, walking by `NavigationAgent2D`, `Area2D` to notice who is near, `Camera2D`, dialogue in `Control` | rooms, walking, collision, where an NPC stands in a room | who is at the place (containment: a person is at a rung, never at a coordinate), what may be done toward each, what is learned | whom the seated person finds where he stands, and the offer keyed by counterpart. Walking up to someone is how the player picks a row. |
| 24 | Management spaces (governance, faction management, the character sheet) | lists of lawful options as data (`military_menu.py` is the precedent) | `Control`, `Tree`, `TabContainer`, `OptionButton` | any screen | which options are lawful, and their effect as season acts | the option lists; the account |

---

## 8. Bespoke work, planned or in flight, that Godot makes unnecessary

**No card of workplan v18 is made unnecessary.** What Godot removes is listed first; what stands, with the points
each v18 card should carry, follows.

1. **Any map display in Python, and upkeep of the two drawings.** Not carded in v17 or v18; said here so it is not
   carded. The static map is a view of an export that already exists (§6.1).
2. **The hex march layer.** The archived design `march_layer_v30.md` specifies "A* shortest-path over the
   terrain-cost field" on a "60×90 hex grid at full zoom" **(r)**, and the geography file still carries its
   `march_budget`, `vision_range` and `hex_grid_size_px`. The code went another way (a settlement graph, then days
   on the ninety-day branch), and Godot's capabilities argue for leaving it there: `TileMapLayer` can draw hexes but
   `AStarGrid2D` cannot search them, so a hex march would need a hand-built graph of some 5,400 cells in Godot and
   a matching search in the oracle. No v17 or v18 card builds it. `ED-IN-0285` rules "mass battle on strategic map"
   playable; this report reads that scene as armies moving town to town by whole days (§10).
3. **A port of the route search.** Planned by implication in the port's layers; avoidable with the route table
   (§6.2).
4. **A Python writer of `.tres` files** for `holonic` §45's `data/`. Not built, not carded. Do not build it:
   `ResourceSaver` writes resources from the exported JSON (§6.5).
5. **`scene_timer`, and the zoom half of `game_director`.** Both are rows of `references/module_contracts.yaml`
   (`:477`, `:456`) with `sim_module: none` and `wiring.build: deferred`, carried over from the retired Key
   vocabulary. `scene_timer` is a "wall-clock sidecar… advances no game clock": Godot's `Timer`. `game_director` is
   a "season-loop + zoom-stack orchestrator": its first half is the Python driver that exists, its second is
   Godot's scene switching. Neither should be built as a Python module. (`scene_slate`, beside them, is slate
   generation, a rule; it is not a Godot matter.) `[CONFIDENCE: medium — I read the rows, not every reader of them]`
6. **Player-facing display in the three viewers** (§6.3). They stay instruments.

**What stands, with what each should carry.**

- **v18 INST/3, "the player is shown choices, not rows".** It stands. The grouping is data and is exactly what a
  Godot `Tree` consumes. One constraint the card does not state: a pick names a row by its index (`sheet.py:330`,
  "`[i]` is the index a pick names"), `serve` checks picks against the flat list (`play_surface.py:432`) and the
  frozen surface digest is taken over the rows (`:355`; `ED-GO-0011`). So the groups have to be a separate field
  over unchanged rows, and adding it to the wire writes an `ED-GO-` row. Collapsing, expanding, sorting and
  filtering are the `Tree`'s; `deliberation_lines` need print no more than the card's falsifier reads.
- **v18 INST/2, "the chronicle tells the wars and the famine".** It stands, printing included: the printed text is
  the card's own falsifier. The reader beside `tell` should return rows (kind, place, sides), because those rows
  are what the seat will show, with its own words from Godot's translation tables so that a name can be a
  clickable span. A sentence composed in Python can be neither translated nor clicked.
- **v18 WAR/2, "armies whose roads cross meet"**, and **KNOW/3, "public news rides"**. Rules on whole days over the
  oracle's own route. The card already fails if two armies "swap towns without a field". What it leaves to its
  builder is *where* the field is when the two pass on one link and share no settlement on any day. A marching
  army stores no place on the branch, so that answer has to be a rule on the graph (the link, or one of its ends).
  Two markers overlapping on a Godot map may show the meeting; they may not be it.
- **The ninety-day branch as a whole** (v18 DAYS/1). Days, stretches, the calendar and the queues of things under
  way are hashed state. Godot has no counterpart.
- **The player's notebook on that branch** (v17 M.D10, built): `Kept`, `noted`, `calendar_rows`, `stop_reasons` in
  `harness/play_surface.py`. It stays in Python. `noted` is "the one place the host reads the world for it"
  (`:431` on the branch), and `stop_reasons` decides whether he is asked at all (`:614`), which can move the
  world. The client displays the calendar, what was sent and what is kept; it holds none of it.
- **`claude/army`** (five commits ahead of `main`): retreat thresholds, and the battle order read for the place
  marched on **(r)**. Rules.
- **v17 MAP-1** (three ruined places with coordinates and links). Content. The coordinates serve both the route
  price and the Godot map, authored once.

**`claude/mb-movement`.** Not on the remote and named by no claims row when this was written, so it could not be
read. Its likely subject is Jordan's ruling of 25 December, about 04:40 UTC
(`proposals/2026-12-24-coordination/10_decisions.md:158`): "fatigue and movement speed penalty for a unit that
carries multiple weapons". That is a rule inside the battle module; it stays in Python and nothing in Godot
replaces it. The test for anything else on that branch, from §4: movement that changes who fights whom, where or
when belongs in the oracle, as whole days and settlements (strategic) or as the battle module's own positions
(tactical). A route search beyond the existing 26 lines, a position between settlements, steering, smoothing or
anything meant to be looked at is Godot's and should not be written.

---

## 9. What the Python model must expose that it does not yet

Each is small beside what it unlocks. Items 1 to 4, 6 and 7 change the frozen contract's entry point and item 5
its pins and wire, so each writes an `ED-GO-` row when built (`ED-GO-0011`). None is built here.

1. **What the seated person has learned since the last message**, as account rows with their day. Today `serve`
   sends `situation`, `offer` and `digest` (`play_surface.py:393`) and, on the ninety-day branch, the calendar. The
   marker, stories, portents and account that `sheet.py` computes, and the board, are not sent **(r)**.
2. **The map as the seated person holds it**: who he believes holds each territory and settlement, the armies and
   journeys he knows to be under way with their paths and days, and the troubles he knows of. Bound by `04` §C.11.
   Without it a Godot map can only be the bare geography.
3. **Rows and message keys instead of sentences**, wherever text is meant for the player: `(key, arguments)`
   pairs that the Python instruments format with `telling.yaml` and Godot formats with `tr()`.
4. **Snapshot out and resume in**, as two messages on the pipe. `resume` already finds which of a scenario's
   settings a snapshot was made under; a world saved under any other swept settings is refused, by value.
5. **Numbers that survive Godot's JSON.** Two defects, one cause. (a) `engine/engine_params/oracle_pins.json`
   carries 73 bare JSON numbers at or above 2^53 (two seeds, such as 9223372036854775808, and 71 quotients), which
   a GDScript reader gets as different values, although the exporter's own contract says "Integers are decimal
   strings: a JSON number is a float in some readers" (`tools/export_oracle_pins.py:120`). `kernel_vectors.json`
   writes such values as text and has none. (b) Every JSON number reaches Godot as a float, while the oracle's
   canonical encoding writes a whole number as `i<digits>;` and a float as `f<16 hex digits>`
   (`state/world.py:207`, `:210`). So a client cannot re-encode an offer to check its `digest`, which is the
   digest's stated purpose (`play_surface.py:396`), and a registry loader cannot tell 1 from 1.0. The wire and the
   exports must mark which numbers are whole, or the reader must carry a schema.
6. **A message at each decision window inside a scene.** `serve` runs the season with no host
   (`play_surface.py:364`: `d.season(choose, None, …)`), though a host with deciders exists and the scenario
   runner passes one (`harness/scenarios.py:225`). So no decision inside a fight, a battle or a sitting can cross
   the pipe, and none of the scenes `ED-IN-0285` rules playable can be played from Godot through it.
7. **The streams a scene plays back**: the positions of a watched battle up to each window (§6.3), and a fight's
   trace, which exists.

For the port only: the route table (§6.2).

---

## 10. Consequences for Jordan to weigh

**No question survives CLAUDE.md §0's five tests.** The one this report first meant to ask, BLAKE2b or SHA-256,
is answered by the port decision (§3, §6.7).

**One reading to correct if it is wrong.**

`[ASSUMPTION: "mass battle on strategic map" (ED-IN-0285 item 16) is played as armies moving from town to town by
whole days — that is what the ninety-day branch builds (a march by legs at ten days a leg) and what v18's A5 ("Should
armies whose roads cross meet? yes") presupposes]`

If Jordan meant free movement across the map, the consequences are these. The hex march layer of §8 item 2 would
have to be built after all; Godot would draw it but not search it; the oracle would need a search over some 5,400
cells in place of 40 settlements; and vision and march budgets in pixels would become rules. Nothing in this
report can be undone by that reading being wrong, since nothing here is built.

**Consequences of rulings and of the code as it stands.**

- The map cannot be edited by hand in the Godot editor; the geography file is its head (§6.1; CLAUDE.md §0.05,
  §5).
- In a battle the player gives orders at windows, and what moves between windows is the engine's. That is how the
  code is built (`massbattle.py:998`), not a ruling: `ED-IN-0285` rules the battle a playable scene, and the
  ratified suspension design covers personal combat's call. Steering units in real time would need the motion in
  Godot, which §6.3 shows cannot be recomputed.
- While the engine runs as a Python process beside the client, the game runs where `OS.execute_with_pipe` does:
  Android, Linux, macOS and Windows by the 4.7 page, and not the web. The port decision already defers the
  shipping form to the port's opening.
- The player sees what one person has learned, on the day he learned it. A map of the true world is the end
  reveal's and nothing else's (§6.9).
- `bridges` (§6.1) is an assumption already marked for Jordan in the code. The route model its note waited for
  now exists.

---

## 11. Not verified

- GDScript's speed at anything. Nothing was run in Godot.
- Whether the oracle's sorts ever rely on stability (§5), and whether any two real routes tie (§6.2).
- The battle module's internals, the event log's checks, the loaders and most of the ninety-day branch: reported
  by readers and marked **(r)**, not opened by me.
- Quotations marked **(r)** from one of the two documentation readers were not checked by program against the
  rendered pages; the critic could not check three of them (`var_to_bytes`, `AudioStreamRandomizer`, the
  screen-reader caution).
- `claude/mb-movement`, `claude/content-places` and `claude/war`: named in the request or the claims table, not on
  the remote.
- No CI result was read (CLAUDE.md §11).

## 12. The critic's pass

One read-only critic, a separate agent that was given this document and not its author's reasoning, attacked it
once against the tree, the fetched documentation sources and the branch extracts. It found the central claim
holds: it looked for Python that duplicates a Godot facility a rule could use and found two (the battle module's
convex hull and point-in-polygon), both feeding outcomes. It confirmed the counts, the code citations and the
unmarked quotations. Its eighteen findings are applied above and were not themselves reviewed. The ones that
changed a conclusion:

- The hash question was already decided by the port decision; §10 no longer asks it.
- `Kept` and `stop_reasons` on the ninety-day branch read the world and decide whether the player is asked, so
  they stay in Python; the draft had called them client state.
- `resume` finds a snapshot's settings itself; the draft had said a loader must know them.
- The draft said using Godot's pathfinder or generator loses "same seed, same world". Within one Godot build it
  does not; what is lost is agreement with the oracle. Only physics and navigation lose replay (§4).
- `ED-IN-0285` rules more playable than the draft listed: the strategic map, management spaces and the world
  surface (§3, §7 rows 23 and 24, §10).
- `radiation_bands` is read by a test and `bridges` is a marked assumption, not view data; the SVG is pinned.
- `scene_slate` is a rule, not a Godot facility.
- Every JSON number reaches Godot as a float, not only the large ones (§9 item 5).
- `serve` passes no host, so no scene's decisions cross the pipe (§9 item 6).
- A third viewer exists, and Jordan has ruled from one of them; the draft had said to stop work on two.
- INST/3's grouping must leave row indices unchanged; WAR/2's card already forbids the swap of towns.
- The route search need not be ported: the answers can cross as a table (the critic's steelman, adopted).

It could not check anything run in Godot, the remote branches' state, or most figures marked **(r)**.
