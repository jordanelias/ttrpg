# What Godot 4.7 supplies, subsystem by subsystem, and what the Python model should therefore not build

## Status: PROPOSED (2026-12-25). Lane: GO. Reference under CLAUDE.md §0.05: it changes no code, resolves nothing at runtime and ratifies nothing. Merging it ratifies nothing in it (held back, said in the pull request). One read-only critic attacked it once (§12).

Written at Jordan's request, relayed by the coordinating session: *"have Fable interrogate each subsystem in terms
of Godot capabilities: we do not necessarily need to design/build in Python what is already provided for in Godot,
eg how to do a 2D map, which means we need to ensure that what we build is commensurate with what Godot can
actually supply for us without us coding it all bespoke"*.

**What it changes in `engine/season/`: nothing now.** It names work to leave unbuilt, five things the Python
model must hand out that it does not yet, and one decision for Jordan (§10).

---

## 1. The answer

**The Python model is not, on the whole, building what Godot supplies.** Nothing in `engine/` or `modules/` draws,
lays out, animates, plays sound, keeps a wall clock or stores a save file. What it builds is rules, and for rules
Godot 4.7 supplies almost nothing the oracle can use: its pathfinder states no order among equal paths, its random
generator's algorithm is "an implementation detail", its physics "is not deterministic", its vectors are 32-bit,
its sort is not stable, and it has no BLAKE2b. Each of those is quoted from the 4.7 pages in §5.

**The mismatch runs the other way.** Godot can draw the map, the menus, the battle and the journal with no bespoke
engine work, but only from data the Python model hands it, and the model hands out very little: the one channel a
client has (`play_surface.serve`) carries a person's situation and offer and nothing else. So the finding is less
"stop building X in Python" than "build nothing for display in Python, and expose five things" (§9).

**Where Godot does make planned or standing work unnecessary** (detail in §8):

1. **The 2D map needs no Python at all.** The geography file is already a 1920 by 2880 canvas of polygons, points
   and polylines, and already sits whole in an export. Godot's `Polygon2D`, `Line2D`, `Area2D` and `Camera2D` draw,
   pick and pan it as it stands.
2. **The older free-movement march design should stay unbuilt**: a hex grid with A* over a terrain-cost field, with
   pixel vision ranges and march budgets. Three blocks of the geography file exist only for it and no code reads
   them. Godot's grid pathfinder has no hexagonal cell, so that design would need bespoke search on both sides. The
   settlement graph the code did build needs 26 lines.
3. **Two battle viewers written in Python and HTML** (1,500 lines) are what the Godot seat replaces. Put no more
   into them.
4. **The printing halves of two v18 cards (INST/2, INST/3) and of the ninety-day branch's player calendar** are
   instrument text. Their data halves are what Godot consumes. Keep the printing to what an agent needs to read.
5. **No Python writer of `.tres` files.** Godot reads the exported JSON directly, and where Layer 1 wants generated
   resources Godot's own `ResourceSaver` can write them from that JSON (§6.5).
6. **Three registered modules that were never built** (`scene_timer`, `game_director`, `scene_slate`) describe what
   Godot's `Timer`, `SceneTree` and scene switching do. They should be struck from the contracts, not built.
7. **Hand-writing BLAKE2b in GDScript** is avoidable if the oracle's hash moves to SHA-256, which Godot has
   natively. That moves every seeded result once, so it is Jordan's (§10).

**What must stay in Python as the rule**, whatever Godot offers: who borders whom and what a road costs; the days of
a journey and where an army is on each; every position on a battlefield, since position decides contact, casualties
and rout; every draw; the season and the day; the log and its causes; the snapshot that is the save.

**Not found:** `claude/mb-movement`. No branch of that name was on the remote at 04:55 UTC on 25 December, and no
claims row names it. §8 says what `claude/army` and the ninety-day branch build instead, and gives the test to put
to the movement work when it is pushed.

---

## 2. What was read, and how far each claim is checked

- **Godot documentation.** Only the 4.7 branch of the official documentation (`docs.godotengine.org/en/4.7`, and
  the same text as source at `github.com/godotengine/godot-docs`, branch `4.7`). I opened 21 pages myself; every
  quotation in §5 is from those. Two readers fetched about 110 further pages and returned quotations; one checked
  its 123 quotations by program against the rendered pages, the other did not. Quotations in §6 that are not in §5
  are theirs and are marked **(r)**.
- **This repository** at `ff0896b6` (the tip of `main` when the session started), after `git fetch --unshallow`.
  Line numbers are of that tree unless a branch is named. I opened the functions cited in §6.1, §6.2, §6.6, §6.7
  and the trace switch in §6.3. Figures for the battle module's internals, the event log and the loaders came from
  one reader's inventory and are marked **(r)**: I did not open those functions.
- **Branches.** `origin/claude/fable-next-steps` at `3aee53aa0` (workplan v18, which I read in its head and in the
  eight cards cited); `origin/claude/days-spine` at `7027f4614` (I opened `route`, `road_days` and `army_days`; the
  rest is a reader's report, **(r)**); `origin/claude/army` (a reader's report only).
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
| Python stays the oracle; the seat is a Godot view client on a pipe; the engine port comes later, layer by layer, each proved hash-equal on seeds 0, 1 and 2 | Godot is for presentation until the port; "View layer only; no game rule in GDScript" | `ED-GO-0010`; `evidence/2026-12-14-state-of-the-union/godot_decision.md` §7 step 8 |
| A port never corrects its oracle | a disagreement is fixed in canon and re-exported | `ED-1050`; CLAUDE.md §6 |
| No number reaches the port out of prose | values cross through typed exports | CLAUDE.md §5 |
| The contract is frozen | a change to the encoding, the hash, the draw, the pins' format or the entry point writes an `ED-GO-` row | `ED-GO-0011` |
| Five Godot idioms are rejected | `World` is no autoload; carriers are no `Node`; the log is not signals; no global generator; a refusal is a typed value | `04` §C.12 |
| Godot's words name Godot's things; a playable module is a scene; nodes live only in `game/` | where the scene tree may be used | `ED-IN-0302`, `ED-IN-0303`; `holonic` §45 |
| Social contest, combat, the tactical grid, the battle and fieldwork each play in their own scene; the season loop calls the scene and handles what it returns | which subsystems get a Godot scene | `ED-IN-0285` |
| A playable fight returns the same typed output as the computed one; equal choices give an equal world hash | a scene may not decide an outcome by its own means | `proposals/2026-10-07-grid-mode-suspension.md` (RATIFIED) |
| The army menu is a Python list of lawful options; "no Godot screen now" | menus are data first | `ED-IN-0306` |
| The snapshot is the save; replay is a test device | what a save file holds | `holonic` §50 |
| The interface shows only what the character holds | what any map or tooltip may display | `04` §C.11 |

`valoria-game` today holds `project.godot` (features `"4.7"`), a CI file pinned to `4.7.1-stable`, a README and six
empty asset folders: no script, scene or resource. Nothing is built there, so nothing below collides with work done.

---

## 4. The test that divides the work

**A thing is a rule if some seed exists for which removing or changing it changes `World.content_hash()`.**
Everything else is presentation, or an instrument an agent reads. Godot's facilities then fall into three kinds.

| kind | Godot facilities | use |
|---|---|---|
| **Presentation** | `Control` and its containers, `Polygon2D`, `Line2D`, `TileMapLayer`, `Camera2D`, `Tween`, `AnimationPlayer`, audio players and buses, signals inside `game/`, `InputMap`, translation, `ConfigFile` | Use freely. Build none of it in Python. |
| **Carriage** | `JSON`, `FileAccess`, `OS.execute_with_pipe`, export filters | Use. The Python side must emit shapes that survive them (§6.5). |
| **Computation that could decide a rule** | `AStar2D`, `AStarGrid2D`, `NavigationServer2D`, `Geometry2D`, `RandomNumberGenerator`, physics and collision, `Array.sort`, `Timer`, `hash()` | Never for a rule. Each takes the rule out of the oracle's reach (§5). For display only. |

The third kind is where *"Godot already does this"* is true and still not usable: the facility exists, and using it
would mean the same seed no longer gives the same world.

---

## 5. What the 4.7 documentation says about determinism

Each row was opened by me. `C/x` is `https://docs.godotengine.org/en/4.7/classes/class_x.html`; `T/x` is
`https://docs.godotengine.org/en/4.7/tutorials/x.html`.

| facility | the page says | page | consequence |
|---|---|---|---|
| `AStar2D` | Its one determinism sentence is about the nearest point: "If several points are the closest to `to_position`, the one with the smallest ID will be returned, ensuring a deterministic result." Nothing is said of the order among equal-cost paths. | `C/astar2d` | The oracle breaks ties by sorted ids (`geography.py:54`). Godot's path among ties is unspecified, so it cannot own a route that prices a journey. |
| `AStarGrid2D` | Cell shapes are `CELL_SHAPE_SQUARE`, `CELL_SHAPE_ISOMETRIC_RIGHT`, `CELL_SHAPE_ISOMETRIC_DOWN`. No hexagon. | `C/astargrid2d` | A hex grid gets no help from it. |
| `TileSet` | Tile shapes include `TILE_SHAPE_HEXAGON`. | `C/tileset` | Hexes can be drawn; they cannot be path-searched natively. |
| `NavigationServer2D` | "Most NavigationServer2D changes take effect after the next physics frame and not immediately." A map's synchronisation can use "an async process that runs on a background thread." | `C/navigationserver2d` | Its answers depend on frame timing. Display only. |
| `RandomNumberGenerator` | "It currently uses PCG32." "The underlying algorithm is an implementation detail and should not be depended upon." | `C/randomnumbergenerator` | No draw of the game may come from it (§C.12 rejection 4 already says so). |
| `HashingContext` | `HASH_MD5`, `HASH_SHA1`, `HASH_SHA256`. | `C/hashingcontext` | No BLAKE2b, which every draw and every state digest of the oracle uses (§6.7). |
| `int` | "Signed 64-bit integer type… When it exceeds these bounds, it will wrap around." | `C/int` | 64-bit mixing is possible in script, with care over sign. |
| `float`, `Vector2` | `float` is "a 64-bit double-precision floating-point number". `Vector2`: "By default, these floating-point values use 32-bit precision, unlike float which is always 64-bit." | `C/float`, `C/vector2` | No game quantity may pass through a `Vector2`. Coordinates of the map are whole numbers under 2,880, which 32 bits hold exactly; distances computed from them are not. |
| `JSON` | "Numbers are parsed using `String.to_float()`". "converting a Variant to JSON text will convert all numerical values to float types." | `C/json` | A whole number at or above 2^53 does not survive. Such values must cross as text (§6.5). |
| `Dictionary` | "Dictionaries will preserve the insertion order when adding new entries." | `C/dictionary` | Matches the oracle's assumption; `holonic` §49 still says to sort by a content key. |
| `Array.sort` | "The sorting algorithm used is not stable." | `C/array` | Python's sort is stable. Wherever the oracle orders by a key that can tie, the port will order differently. Not in the port decision's hazard list. `[GAP: the oracle's sort sites were not audited for keys that can tie]` |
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
  fog drawn from pixel radii. Do not refresh `systems/settlements/valoria_map_v30.svg` (518 lines) or
  `systems/world/adjacency_map.jsx` (214 lines): no code reads either, each is a second copy of coordinates, and an
  earlier note already records the picture as stale (`proposals/2026-12-23-content-and-events/11_geography_and_threadwork.md:18` **(r)**).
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

**Unread blocks of the geography file.** No code reads `scale_anchors`, `vision_range`, `march_budget`, `bridges`,
`forgetting_zone`, `radiation_bands`, `altonian_passes` or `poi_catalog` (searched `engine/`, `modules/`,
`systems/*/sim`, `tools/`; each key occurs only in the export). `scale_anchors` (`hex_grid_size_px`,
`strategic_to_tactical_zoom`, `settlement_scene_radius`) are view constants: they belong to the Godot project.
`vision_range` and `march_budget` are in pixels and belong to the unbuilt design in §8 item 2.

### 6.2 Pathfinding and routes

- **Python has.** One graph search in the whole tree: `shortest_path`, a Dijkstra of 26 lines over 40 nodes
  (`engine/season/data/geography.py:54`), with `route_over` (`:92`) pricing each step by the terrain of the
  settlement entered; a mountain may not be entered. Ties go to the path whose ids sort first. On `main` its two
  consumers ship switched off (`route_pricing="off"`, `road_hazard="off"`, `data/fixtures.py:2178`, `:2291`). On the
  ninety-day branch it is live: `road_days` and `army_days` (`queries/world_q.py:4158`, `:4170` there) turn the
  cost into days at 7 a leg for a traveller, 3 for a rider and 10 for an army **(r)**.
- **Godot supplies.** `AStar2D` (weighted points, one-way links, overridable cost), `AStarGrid2D` (square and
  isometric grids), `NavigationServer2D` with agents and avoidance; and for showing a route, `Line2D`, `Path2D`
  with `PathFollow2D` ("The distance along the path, in pixels" **(r)**) and `Tween`.
- **Do not write in Python.** A*, heuristics, a grid, a navigation mesh, steering, a position part-way along a
  road, or any smoothing of a marker's motion. The 26 lines are enough for 40 nodes.
- **Stays in Python, and why.** The route and its days. They decide what a journey costs a person's season, when a
  letter or a rider arrives, and when an army reaches a town. `AStar2D` could compute a shortest path over the same
  graph, but its choice among equal paths is unstated, and a different path crosses different settlements.
- **Must expose.** While the seat is a client: the path the oracle chose, as the list of settlement ids, with the
  day of departure and of arrival, on anything shown moving. For the later port: all 1,560 ordered pairs of
  settlements with their path and cost, as one exported vector, so the ported 26 lines are proved in one check.
- **Lost if Godot owned it.** Same seed, different arrival days, wherever two routes tie.

### 6.3 Mass-battle movement

- **Python has.** A full tactical simulation in continuous space: a square field (`BATTLEFIELD_SIZE = 387`), units
  of cells of 50 to 100 men each holding a float position, formation footprints, facing with front, flank and rear
  arcs, reach and body overlap, a time-of-impact clamp, body separation, and a convex hull for envelopment
  (`modules/mass_battle/hierarchy/units.py`, 2,849 lines; `geometry.py`, 421; `perimeter.py`) **(r)**. A bout is up
  to 18 ticks. Movement inside a battle is straight goals and waypoints; there is no search. The season calls
  `resolve_field` (`massbattle.py:912`), which returns shares, rout and concession and no positions. At the
  strategic level an army is a record; on `main` a march relocates it within the season, and on the ninety-day
  branch it takes 10 days a leg and "stands nowhere until arrival" **(r)**.
- **Godot supplies.** In kind, much of this: `Area2D` and physics bodies for contact, `NavigationAgent2D` with
  "RVO collision avoidance" **(r)** for units keeping apart, `Geometry2D.convex_hull` and
  `is_point_in_polygon`, `MultiMeshInstance2D` to draw thousands of men in one call.
- **Do not write in Python.** Any display of a battle. Two exist: `systems/mass_battle/sim/workbench/`
  (`server.py`, 181 lines; `trace.py`, 157; `static/index.html`, 535) and `sim/walkthrough_template.html` (648).
  They were built in July to check the engine by eye, and the Godot seat is their replacement.
- **Stays in Python, and why.** All of the motion. Positions decide who touches whom, on which arc, and therefore
  casualties and rout. Godot's physics is documented as not deterministic and its navigation settles on the
  physics frame, so a battle moved by Godot could not be recomputed by the oracle, and the ratified suspension
  design requires that equal choices give an equal world hash. This is the largest body of engine-like code in
  the tree and none of it can be handed over.
- **Must expose.** The engine already emits per-tick `positions` snapshots inside a `tracing()` block
  (`modules/mass_battle/resolution.py:21`), which the workbench replays. The season's path opens that block with
  `spatial=False` (`massbattle.py:778`), so a field fought in a season yields none. To show a battle the seat needs
  that stream for the one battle the player watches: per tick, each unit's cells, facing and state. Godot then
  plays it back with `MultiMeshInstance2D` and `Tween`. Recording it must not move the world hash; the block is
  already documented as observing only.
- **Lost if Godot owned it.** Every pin and every season hash that contains a fought field, and with them the
  property that a battle the player watched is the battle the realm had.

### 6.4 UI and menus

- **Python has.** No interface. `decision/sheet.py` (671 lines) is the person-side data: `Situation`, `Offer`,
  account, stories, portents, recap. `harness/play_surface.py` (579 lines) holds text printers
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
  Those are the decision layer's outputs and feed the same packing the computed chooser uses.
- **Must expose.** §9 items 1, 3 and 4.
- **Lost if Godot owned it.** Nothing, provided a control only ever sends back a pick. One caution from the
  pages: the built-in focus actions "should not be used for any gameplay code" **(r)**.

### 6.5 Data loading

- **Python has.** One YAML reader that refuses a duplicated key, one `load_all`, boot refusals, and exporters with
  a `--check` round trip writing fourteen files under `engine/engine_params/` (the largest,
  `season_registries.json`, is 1.5 MB and copies 21 authored files losslessly) **(r)**.
- **Godot supplies.** `JSON.parse_string`, `FileAccess.get_as_text`, custom `Resource` classes saved as `.tres`,
  `ResourceLoader`, and export filters ("non-resource files such as .txt, .json and .csv" must be named to be
  exported; "Files and folders whose name begin with a period will never be included" **(r)**).
- **Do not write in Python.** A writer of Godot's `.tres` text format, or any second serialisation of a registry.
  Layer 1 allows "`Resource` (`.tres`) or JSON, **one loader**" for the registries (`04` §C.12) and plans generated
  resources for authored world data: `data/` is "GENERATED .tres only — never hand-authored" (`holonic` §45), and
  venues, doors and matter kinds are "Res + generated `.tres`" (§46, `:1782`). Neither needs a Python emitter. Where
  JSON serves, nothing is generated. Where a resource is wanted, `ResourceSaver` ("save resource data to text-based
  (e.g. .tres or .tscn) or binary files" **(r)**) writes it from the exported JSON in a headless Godot script, so
  the format stays Godot's to maintain.
- **Stays in Python.** The authored heads and the exporters (CLAUDE.md §0.05, §5).
- **Must expose.** §9 item 5: whole numbers that can reach 2^53 must cross as text.
- **Lost if Godot owned it.** A registry authored as a `.tres` in the other repository would be a fact the oracle
  cannot read.
- **Testing.** "GDScript does not feature an integrated unit testing framework" **(r)**. The parity proofs do not
  need one: a script run with `--headless --script` that prints the hashes is native (`holonic` §45.2 plans it).

### 6.6 Save and load

- **Python has.** A snapshot codec: `encode` and `decode` (`engine/season/state/world.py:450`, `:584`) over a
  tagged canonical encoding with floats as their bits, and `resume` (`harness/scenarios.py:161`). Nothing outside
  tests calls `encode`: no file is written, and the pipe has no message for it.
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
  (`state/world.py:442`, `:2002`).
- **Godot supplies.** `RandomNumberGenerator` and the global `randi()` and `randf()`; `randfn` for a normal
  deviate; SHA-256 through `HashingContext`.
- **Do not write in Python.** Nothing further. The kernel's vectors are already exported as text
  (`engine/engine_params/kernel_vectors.json`).
- **Stays in Python, and why.** Every draw that can change the world. Godot's generator may still be used for
  what changes nothing: particle scatter, idle variation, which of three footstep sounds plays
  (`AudioStreamRandomizer` does that itself).
- **Lost if Godot owned it.** Reproducibility across engine versions, by the documentation's own warning.
- **The one place Godot's supply bears on the oracle.** Godot has no BLAKE2b. The port must therefore either carry
  a hand-written BLAKE2b in GDScript, run in script on every draw and every digest, or the oracle's hash moves to
  SHA-256, which Godot computes natively. The port decision named the second as a fallback, and a later review
  found that fallback had no owner (`evidence/2026-12-15-v15-integration/reports/S-R09.md:95` **(r)**). §10 puts it
  to Jordan.

### 6.8 Time and turns

- **Python has.** `w.tick` is a season. On `main` a season is five laps. On the ninety-day branch a season is 90
  days in five stretches, acts and events carry a day, dated things fire in the stretch that holds their day, and
  two queues hold what is under way (letters, journeys and long work) **(r)**. All of it is hashed state.
- **Godot supplies.** Only wall time and frames: `_process`, `_physics_process` ("a fixed rate, 60 times per
  second by default" **(r)**), `Timer` ("An unstable framerate may cause the timer to end inconsistently" **(r)**),
  `SceneTree.create_timer`, `Engine.time_scale`, and pausing through each node's process mode.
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
- **Must expose, with one correction to how §C.12 is usually read.** §C.12 says to emit one signal per appended
  event at the `game/` boundary. The play surface adds a rule that narrows it: "A PLAYER-FACING PRESENTATION IS
  TRIGGERED BY AN `AccountRow` OF THE SEATED PERSON, NEVER BY A LOG EVENT" (`harness/play_surface.py:60`), because
  the log is the whole world and the player holds only what one person has learned (`04` §C.11). So what crosses
  to the seat is the seated person's new account rows, and the signal is raised on those (§9 item 1).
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

One row for each row of `CURRENT.md`. "Do not build" means in Python. Rows 9, 11 to 17 and 22 rest on what exists
in code, not on their design references (§2).

| # | subsystem | Python builds or plans | Godot supplies | do not build | stays the rule | must expose |
|---|---|---|---|---|---|---|
| 1 | The season loop | the driver, the five steps, the registries | the frame loop, `Timer`, the scene tree | pacing, pause, a frame-driven step | the season, the day, the order of a fold | a step a client can drive (it has one: `serve`); day stamps |
| 2 | The code architecture | text | n/a | n/a | n/a | n/a. §6.5 and §6.9 each note one place where its Godot rows need reading together |
| 3 | The plan | v17 active; v18 proposed | n/a | see §8 | n/a | n/a |
| 4 | Strife flows; the narrative engine | readings over the log: `storybar`, `chronicle`, `strife`, `arc` | `RichTextLabel`, translation tables, clickable spans | sentences for the player; a templating engine | which troubles exist and who is in them | rows and message keys, not finished sentences (§9 item 3) |
| 5 | Character model, decision layer | pursuits, axes, the chooser, the sheet | `Control` widgets for a sheet | a sheet layout; a creation screen | every choice and its scoring | the `Situation` (sent today); the creation rows |
| 6 | Personal combat | a duel between two bodies on continuous range; no grid | `AnimationPlayer`, `Tween`; `TileMapLayer` if a grid of named persons is built | timing windows, reactions keyed to frames, any display | the fight, and any position that changes reach or arc | the fight's record per round for playback; decision points as offers (the ratified suspension) |
| 7 | Mass battle | §6.3 | §6.3 | viewers; display | all motion and contact | the positions stream for the watched battle |
| 8 | Social contest | the roll, the proceeding, the evidence | `Control`, `RichTextLabel`; no dialogue system is built in | a dialogue interface | the roll and the proceeding | the board, the sitting and the case file as data |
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
| 21 | Godot conversion | the frozen contract and the pins | everything in §4's first two rows | a `.tres` writer; a dependence on a test plugin for parity | the oracle | §9 |
| 22 | Decision policy | a draft | n/a | n/a | n/a | n/a |

---

## 8. Bespoke work, planned or in flight, that Godot makes unnecessary

Ordered by how much is saved. "Stands" means Godot does not replace it.

1. **Any map display in Python, and the two stale drawings.** Not carded in v17 or v18; said here so it is not
   carded. The static map is a view of an export that already exists (§6.1).
2. **The hex march layer.** The archived design `march_layer_v30.md` specifies "A* shortest-path over the
   terrain-cost field" on a "60×90 hex grid at full zoom" **(r)**, and the geography file still carries its
   `march_budget`, `vision_range` and `hex_grid_size_px`. The code went another way (a settlement graph, then days
   on the ninety-day branch), and Godot's capabilities argue for leaving it there: `TileMapLayer` can draw hexes but
   `AStarGrid2D` cannot search them, so a hex march would need a hand-built graph of some 5,400 cells in Godot and
   a matching search in the oracle. **Leave it unbuilt; let those three blocks go to the Godot project or be
   deleted.** No v17 or v18 card builds it.
3. **The two battle viewers** (§6.3): 1,521 lines of Python, HTML and JavaScript. Standing, not planned. No
   further work on them; they retire when the seat can play a positions stream.
4. **v18 INST/3, "the player is shown choices, not rows".** Its *Build* has two halves. Grouping candidates in
   `decision/sheet.py::offer` is data and is exactly what a Godot `Tree` consumes: it stands, and the group should
   travel in `wire` so the client gets it. Printing the groups in `deliberation_lines` is instrument text: keep it
   to the minimum the card's own falsifier needs. Collapsing, expanding, sorting and filtering are the `Tree`'s.
5. **v18 INST/2, "the chronicle tells the wars and the famine".** The reader beside `tell` that gives each
   season's troubles by kind, place and sides stands, and should return rows. "Have `main` print it in words" from
   `telling.yaml` is for agents. For the player, words belong in Godot's translation tables, so that a name can be
   a clickable span and the text can be translated; a sentence composed in Python can be neither.
6. **The ninety-day branch's player calendar** (v17 M.D10, built): `calendar_rows`, `stop_reasons`, `Kept` and
   `Sent` in `harness/play_surface.py` (`:394` to `:531` on the branch) **(r)**. The rows already travel on the pipe,
   which is the right shape. `Kept`, what the player means to do and has not begun, is a harness record that is
   "never in `World`, never hashed": it is client state, and in a Godot seat the client holds it. Do not grow it
   into a planner in Python.
7. **A Python writer of `.tres` files** for `holonic` §45's `data/`. Not built, not carded. Do not build it:
   `ResourceSaver` writes resources from the exported JSON (§6.5).
8. **Three registered modules with no code**: `scene_timer` ("wall-clock sidecar… advances no game clock"),
   `game_director` ("season-loop + zoom-stack orchestrator") and `scene_slate`, each `sim_module: none` and
   `wiring.build: deferred` in `references/module_contracts.yaml` (`:477`, `:456`, `:433`). They are carried over
   from the retired Key vocabulary and describe `Timer`, the scene tree and scene switching. Strike the rows
   rather than build them. `[CONFIDENCE: medium — I read the three rows, not every reader of them]`
9. **A hand-written BLAKE2b in the port** (the port decision's step 4, not yet begun). Avoidable (§10).

**What stands, though it looks like engine work.**

- **v18 WAR/2, "armies whose roads cross meet"**, and **KNOW/3, "public news rides"**. Both are rules on whole
  days over the oracle's own route. One guard for WAR/2: a marching army stores no place on the branch, so the card
  will have to derive where it is on a day from its path and its days a leg. That must stay a settlement and a
  day, never a coordinate. Two markers overlapping on a Godot map may *show* the meeting; they may not *be* it.
  Two armies walking one link in opposite directions on the same day share no settlement that day; the card's
  "share a rung a day" needs to say what happens then, and geometry cannot say it for the oracle.
- **The ninety-day branch as a whole** (v18 DAYS/1). Days, stretches, the calendar and the queues of things under
  way are hashed state. Godot has no counterpart.
- **`claude/army`** (five commits ahead of `main`): retreat thresholds, and the battle order read for the place
  marched on **(r)**. Rules. Nothing there is replaceable.
- **v17 MAP-1** (three ruined places with coordinates and links). Content. The coordinates serve both the route
  price and the Godot map, authored once.

**`claude/mb-movement`.** Not on the remote and named by no claims row when this was written, so it could not be
read. The test to put to it, from §4: movement that changes who fights whom, where or when is a rule and belongs
in the oracle as whole days and settlements (strategic) or as the battle module's own positions (tactical). A
route search beyond the existing 26 lines, a position between settlements, steering, smoothing or anything meant
to be looked at is Godot's and should not be written.

---

## 9. What the Python model must expose that it does not yet

Each is small beside what it unlocks, and each is a change to the frozen contract's entry point, so each writes an
`ED-GO-` row when built (`ED-GO-0011`). None is built here.

1. **What the seated person has learned since the last message**, as account rows with their day. Today `serve`
   sends `situation`, `offer` and `digest` (`play_surface.py:393`) and, on the ninety-day branch, the calendar. The
   marker, stories, portents, account and board that `sheet.py` already computes are not sent **(r)**.
2. **The map as the seated person holds it**: who he believes holds each territory and settlement, the armies and
   journeys he knows to be under way with their paths and days, and the troubles he knows of. Bound by `04` §C.11.
   Without it a Godot map can only be the bare geography.
3. **Rows and message keys instead of sentences**, wherever text is meant for the player: `(key, arguments)`
   pairs that the Python instruments format with `telling.yaml` and Godot formats with `tr()`.
4. **Snapshot out and resume in**, as two messages on the pipe, and the identity of the settings a save was made
   under. `decode` takes the fixtures as an argument and a snapshot carries only their digest, so a loader must
   know them (`harness/scenarios.py:173` to `:181` **(r)**).
5. **Whole numbers that can reach 2^53 as text.** `engine/engine_params/oracle_pins.json` carries 73 bare JSON
   numbers at or above 2^53 (a seed of 9223372036854775808 in `primitives.h`; quotients such as
   2930735532585033191 in `primitives.integer`). Godot parses JSON numbers through `to_float`, so a GDScript reader
   of the pins gets different values. `kernel_vectors.json` already writes such values as hex text and has none.
   This is a change to the pins' format.
6. **The positions stream of a watched battle** (§6.3) and, when personal combat is played, the fight's record
   per round.

---

## 10. Consequences for Jordan to weigh

Only one question survives CLAUDE.md §0's five tests. The rest are consequences of rulings already made, listed
so they are not discovered later.

**The question: BLAKE2b or SHA-256, and whether to find out now.**

- *Keep BLAKE2b.* Nothing in this repository changes. The port carries a hand-written hash in GDScript, proved on
  the exported vectors, and runs it in script on every draw. Its cost per draw is unknown: no Godot binary is in
  this container. If it later proves too slow, the move to SHA-256 costs a re-recording of every stored result at
  that time.
- *Move the oracle to SHA-256.* Four sites change (`ids.py:17`, `draw.py:38`, `world.py:442`, `:2002`). Every
  seed then gives a different particular world: the same odds, different happenings. Every stored hash is
  re-recorded once. Tests that assert a named thing happens at a named seed may fail and need their seeds read
  again; how many is not known. The port then hashes natively.
- *Timing.* v18's PINS/1 re-records every stored result once, at the merge of the ninety-day season. A change of
  hash inside that group costs no second re-recording; after it, it costs its own.
- *What would settle it.* The kernel probe of the port decision (step 4): port the draw to GDScript in
  `valoria-game` and time it. It is in the other repository, which v17 leaves out unless Jordan adds it (J3).
- *Taken provisionally:* keep BLAKE2b, change nothing. That is the option that can be undone at no cost.
  `[ASSUMPTION: the probe is not run before PINS/1 — v17 J3 leaves the other repository out by default]`

**Consequences of rulings already made.**

- The map cannot be edited by hand in the Godot editor; the geography file is its head (§6.1).
- A battle is watched, not steered. The player's part in a battle is orders at decision points, and what plays on
  screen is the recording of what the oracle resolved (§6.3; the ratified suspension design).
- While the engine runs as a Python process beside the client, the game runs where `OS.execute_with_pipe` does:
  Android, Linux, macOS and Windows by the 4.7 page, and not the web. The port decision already defers the
  shipping form to the port's opening.
- The player sees what one person has learned, on the day he learned it. A map of the true world is the end
  reveal's and nothing else's (§6.9).

---

## 11. Not verified

- GDScript's speed at anything. Nothing was run in Godot.
- Whether the oracle's sorts ever rely on stability (§5, `Array.sort`).
- The battle module's internals, the event log's checks, the loaders and most of the ninety-day branch: reported
  by readers and marked **(r)**, not opened by me.
- Quotations marked **(r)** from one of the two documentation readers were not checked by program against the
  rendered pages.
- `claude/mb-movement`, `claude/content-places` and `claude/war`: named in the request or the claims table, not on
  the remote.
- No CI result was read (CLAUDE.md §11).

## 12. The critic's pass

*(Filled after the one pass.)*
