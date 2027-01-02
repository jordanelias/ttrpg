"""modules.mass_battle.terrain — A7 (ED-MB-0067 Part A / ED-780): geography-derived battle terrain.

[canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS + its Phase-3 (ED-780) extension — "When a
mass battle resolves at engagement coordinates that intersect
designs/territory/valoria_geography_v30.yaml::terrain_polygons, the Terrain row is determined by
querying the geography at battle coordinates rather than declaratively assigned... Polygon
intersections producing multiple terrains use the dominant polygon (by area weight) at the engagement
hex... no separate declaration required." Quarantined, cited by bare filename per CLAUDE.md §1 — do
not point at its `.designs/` path.]

⚠ CORRECTION TO CANON'S OWN TEXT, already flagged in
proposals/2026-09-25-squad-engagement-synthesis.md (A7): the data lives at
`systems/settlements/valoria_geography_v30.yaml`, key `terrain:` (typed polygons) — NOT
`designs/territory/...::terrain_polygons`, stale in both path and key. This module reads the file's
`areas:`, `terrain:` and `water:` keys off the PARSED file its caller passes (`geography=`, required)
and OPENS NO FILE: the season's caller, `massbattle.resolve_field`, passes the input record's
`geography`, which the host reads once per process (`engine/season/data/geography.py`; the path's one
owner is `engine/season/data/files.py::GEOGRAPHY_YAML`).
**Fortification is NOT read from this file** — see `terrain_row_for_territory`'s own docstring for why.

SIMPLIFICATION, disclosed rather than hidden: "dominant polygon by area weight" would need true
polygon-intersection-AREA computation between the target province's own footprint and every
overlapping terrain polygon. This implementation instead point-tests the province's own `anchor`
(`provinces.<tid>.anchor` — already the geography file's own representative coordinate for the
province) against each terrain polygon — simpler, no new geometry dependency (no shapely; this
repo's provisioner installs pyyaml/pytest/numpy only), and correct whenever a province's anchor sits
inside its own dominant terrain, which held for every province sampled while building this. A
genuinely split province whose anchor lands in a minority polygon is a known gap, not silently
claimed as solved by "dominant... by area weight" — a real area-weighted version is follow-up work,
not this pass's. **A known instance of this exact gap:**
T3 and T10 each "gate" a mountain pass (`altonian_passes`, geography YAML) but their own `anchor`
sits inside their OWN territory polygon, south of and outside the pass polygon's y-range entirely —
not a near-miss, a disjoint region — so neither can resolve to NARROW_PASS via this point-test
regardless of fortification. `test_mass_battle_terrain.py` (retired) covered the "Done when" criterion with a
synthetic province rather than a real one for exactly this reason.

RIVER_CROSSING is not reachable from the polygon lookup: `_TYPE_TO_ROW` has no entry producing it. It is
reached through `terrain_row_for_territory(..., river_crossing=True)`, which `massbattle.resolve_field`
sets from `river_crossed` below (MB-05r): the line between the march's origin and the field's territory
anchors crosses a `water: rivers:` polyline. `bridges:` is NOT read [ASSUMPTION; medium; Jordan to
correct] — a bridge does not cancel the crossing; `river_crossed`'s docstring says why, and the revert.
"""

# A.9's six canonical rows (mass_battle_v30.md §A.9, a closed table — this module invents no seventh).
NARROW_PASS = 'narrow_pass'
UPHILL = 'uphill'
FOREST_BROKEN = 'forest_broken'
WALLS = 'walls'
RIVER_CROSSING = 'river_crossing'  # reached only by the caller's `river_crossing` signal — see the module docstring
OPEN_FLAT = 'open_flat'

# [ASSUMPTION: geography `type:` values with no direct A.9 analogue mapped to the closest existing
# row rather than inventing a seventh — basis: A.9 is closed/canonical, and CLAUDE.md Sec.4's
# idempotent-vocabulary rule ("coin nothing a plain word already covers") argues against a new row
# for a case no ruling has asked for. 'mountain'/'highland' -> UPHILL: the only A.9 row describing
# elevated ground; neither name is a literal match, only the closest available. 'coast' -> OPEN_FLAT:
# adjacency to open sea is not itself obstructive to a land battle (the actual crossing case, a RIVER,
# is reached only through `terrain_row_for_territory`'s `river_crossing` argument — the caller's fact, not
# the geography file's — see the module docstring). 'fjord_coast' ->
# FOREST_BROKEN, not OPEN_FLAT: [CORRECTED, adversarial review 2026-09-27] the geography file's own
# `terrain_cost_matrix` names it "broken inlet land terrain" at cost 2.5 — higher than forest's 1.5 or
# marsh's 2.0, and using A.9's own word "broken" — so OPEN_FLAT's "no modifiers" was the wrong read of
# this repo's own data, not a defensible simplification. 'marsh' -> FOREST_BROKEN: boggy/difficult
# ground is closest, of the six, to forest/broken's own character (restricts formation, not open
# terrain).]
_TYPE_TO_ROW = {
    'mountain_pass': NARROW_PASS,
    'mountain': UPHILL,
    'highland': UPHILL,
    'forest': FOREST_BROKEN,
    'marsh': FOREST_BROKEN,
    'coast': OPEN_FLAT,
    'fjord_coast': FOREST_BROKEN,
    'plains': OPEN_FLAT,
}

def _point_in_polygon(pt, polygon):
    """Standard ray-casting point-in-polygon test. `polygon`: a list of [x, y] pairs. A point exactly
    on a polygon edge is treated inconsistently (a known limitation of the raw algorithm) — not
    load-bearing here, since a province's `anchor` is placed well inside its own territory in every
    entry sampled, never on a terrain-polygon boundary."""
    x, y = pt
    inside = False
    n = len(polygon)
    x1, y1 = polygon[-1]
    for i in range(n):
        x2, y2 = polygon[i]
        if (y1 > y) != (y2 > y):
            x_intersect = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < x_intersect:
                inside = not inside
        x1, y1 = x2, y2
    return inside


def _polygon_area(polygon):
    """Shoelace formula. Used only to break ties among OVERLAPPING terrain polygons (below) — not a
    claim about the true intersection-area computation this module's docstring already discloses as
    a simplification."""
    n = len(polygon)
    total = 0.0
    for i in range(n):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return abs(total) / 2.0


def terrain_type_at(point, *, geography):
    """The geography file's terrain `type:` AT `point` (an `[x, y]` pair), or `None` where no terrain polygon holds it. THE ONE OWNER OF
    *terrain at a point* (CP-T10-01): `terrain_row_for_territory` maps what this returns to an A.9 row, and the season's `route`
    reaches it by the composition role `mass_battle.terrain_type_at` to price a settlement's ground (`terrain_cost_matrix` is keyed on
    this type), never by import.

    SMALLEST-AREA MATCH WINS among overlapping terrain polygons (the file nests a pass inside the mountain it crosses), so a point
    inside both `terrain-mountain-north` and `terrain-pass-lowenskyst` reads `mountain_pass`. `geography`: the parsed file, REQUIRED,
    read and never written, as `terrain_row_for_territory` takes it."""
    best_type, best_area = None, None
    for entry in geography.get('terrain', []):
        if not _point_in_polygon(point, entry['polygon']):
            continue
        area = _polygon_area(entry['polygon'])
        if best_area is None or area < best_area:
            best_type, best_area = entry['type'], area
    return best_type


def terrain_row_for_territory(tid, fort_level=0, river_crossing=False, *, geography):
    """The A.9 row (one of this module's six constants) for a battle fought over province `tid`.

    `river_crossing` (MB-05): the CALLER's fact that the attacker fights its way across a river to
    reach the field -- the only way RIVER_CROSSING is ever returned (the module docstring says why the
    polygon lookup cannot produce it). Since MB-05r the season's caller, `massbattle.resolve_field`,
    derives it with `river_crossed` (below) from the record's `origin`; `False` -- the default, and
    every field with no origin -- leaves the polygon row where it was.
    `[ASSUMPTION: priority WALLS > RIVER_CROSSING > polygon -- the same one-row-of-six shape that forced
    the fortification rule below forces one here; a crossing outranks the surrounding polygon because it
    is what happens AT the engagement, and walls outrank the crossing by that rule's own reasoning.]`
    ⚠ DECIDED AT MB-05r [ASSUMPTION; medium; Jordan to correct], ON THAT ASSUMPTION: WHEN A CROSSING
    AND AN UPHILL POLYGON BOTH APPLY, RIVER_CROSSING WINS and the field loses UPHILL's dice. A.9 is a table of six rows and its ED-780 extension says
    "the Terrain row is determined" -- one row, never combined -- and `_run_and_grade` applies one row
    (`if`/`elif`). The crossing is the engagement's own feature (`settlement_adjacency_v30.md`'s river
    edge: the penalty applies "if defender holds far bank"); the hill is the surrounding polygon. The
    other option -- UPHILL wins, or both rows' dice stack -- is Jordan's to state.
    Like fortification, it is read only for a KNOWN `tid`.

    `fort_level`: the LIVE fortification of the place fought over — pass it, do not omit it, for any
    season-reachable call. Since plan position `20-iv` the one production caller is
    `massbattle.resolve_field`,
    fed by `engine/season/seam/wrappers/mass_battle.py` with `queries/world_q.py::fortification_of`
    at the march target (a garrison Site's `condition`, Jordan's ruling on what garrison strength IS),
    a float in `[0.0, 1.0]`; only `> 0` is read here. This function does NOT read the geography YAML's own
    `provinces.<tid>.fort_level` key for this check, though that key exists in the file: the YAML's copy is
    authored and static, a second owner of a fact the world holds live, and it disagrees with the live value for
    real territories (T2: YAML `fort_level: 1`). Reading it would silently fork a single-owned fact (CLAUDE.md
    §0.05 clause 3).

    [ED-780] FORTIFICATION DOMINATES: a fielded `fort_level > 0` resolves as WALLS regardless of the
    surrounding terrain polygon — a walled city's defining battle character is its walls, not whatever
    geography surrounds it. `[ASSUMPTION: this priority rule — fortification checked before, and
    overriding, the polygon lookup — is this module's own inference, not ED-780's text, which says only
    that "the Terrain row is determined by querying the geography" and is silent on fortification
    entirely. Basis: A.9's own table lists "Walls / fortifications" and the five geography-derived rows
    as ONE row picked among six, never combined, so some priority rule between "walled" and "whatever
    polygon the anchor sits in" is required by the table's own shape; fortification winning is the more
    defensible default absent a ruling, since a fortified anchor point still physically sits somewhere,
    but an un-fortified point cannot retroactively acquire walls.]`

    SMALLEST-AREA MATCH WINS among overlapping terrain polygons: the geography file nests smaller features
    inside larger ones on purpose (its own description: the Northern Mountains polygon has "Two passes embedded"),
    so a point can legitimately test inside BOTH `terrain-mountain-north` (type mountain) and
    `terrain-pass-lowenskyst` (type mountain_pass) at once; the first list match would pick the enclosing
    mountain rather than the more specific feature actually at that point
    (`test_mountain_pass_polygon_maps_to_narrow_pass_directly`, retired). Smallest-area-wins matches the
    geography file's own framing of the pass as embedded IN the mountain (`terrain_cost_matrix`'s
    comment: "Mountain interior is impassable except via embedded mountain_pass polygons") — the
    embedded feature is what's actually underfoot, not "standard GIS convention" (no such external
    standard is cited or needed here) — and needs no per-type special case (CLAUDE.md's own guardrail
    against special-casing an entity or outcome).

    Falls back to OPEN_FLAT — the safe, no-modifier default — if `tid` is unknown to the geography
    file, its `anchor` is missing, or the anchor lands inside no terrain polygon at all.

    `geography` (plan position `31c`): the parsed geography file, REQUIRED -- this module opens no file;
    the season's caller passes the input record's (`MassBattleInput.geography`, the host's one read).
    Read, never written."""
    province = geography.get('areas', {}).get(tid)
    if province is None:
        return OPEN_FLAT
    if fort_level > 0:
        return WALLS
    if river_crossing:
        return RIVER_CROSSING
    anchor = province.get('anchor')
    if anchor is None:
        return OPEN_FLAT
    best_type = terrain_type_at(anchor, geography=geography)
    if best_type is None:
        return OPEN_FLAT
    return _TYPE_TO_ROW.get(best_type, OPEN_FLAT)


def _orient(a, b, c):
    """Twice the signed area of triangle `a-b-c`: positive when `c` lies left of `a -> b`, negative
    right of it, 0 when the three are collinear."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(p, q1, q2):
    """True when point `p` lies on the closed segment `q1-q2` (collinear, and inside its bounding box)."""
    return (_orient(q1, q2, p) == 0
            and min(q1[0], q2[0]) <= p[0] <= max(q1[0], q2[0])
            and min(q1[1], q2[1]) <= p[1] <= max(q1[1], q2[1]))


def river_crossed(origin, tid, *, geography):
    """Did a march from territory `origin` to the field at territory `tid` cross a river? (MB-05r)

    THE TEST: the straight line between the two territories' `anchor`s crosses any `water: rivers:`
    polyline of the geography file an ODD number of times -- the two anchors are on opposite banks.
    A crossing is counted where the river changes sides of the march line (a river vertex lying ON
    the line counts to one fixed side) at a point between the two anchors. Counting side changes,
    not segments crossed strictly, is what reads a river that touches the line and turns back (two
    changes: no crossing) and one that runs ALONG the line and leaves it on the other side (one
    change: a crossing -- T3 -> T5 follows `river-valoris` from Kronmark to Valorsplatz and arrives
    east of it). The anchor is the engagement point the polygon
    lookup above already uses for the field, so the two reads share one convention (A.9's row and the
    crossing are decided at the same point). `False` -- no crossing, the polygon row stands -- for a
    `None` origin (the host found no one origin), the same territory at both ends, an unknown
    territory or one with no anchor.

    SIMPLIFICATIONS, disclosed rather than hidden. (1) THE ROUTE IS THE STRAIGHT LINE: the geography
    file authors no roads ("Roads are NOT authored: A*-cached over terrain-cost field per PP-709
    §2.4") and nothing in the engine computes that path, so the line between anchors is the only route
    there is to test. (2) TERRITORY RESOLUTION: a march inside one territory crosses nothing, whatever
    its settlements' sides of a river; and an anchor lying ON a river -- T1's is a vertex of
    `river-valoris` -- is on neither bank, so that river is not read for the march (`_on_segment`):
    it crosses nothing. (3) LAKES ARE NOT READ: A.9's
    row is a river crossing, and `water: lakes:` are ellipses no march is modelled as fording.

    ⚠ A BRIDGE DOES NOT CANCEL THE CROSSING [ASSUMPTION; medium; Jordan to correct]. The data exists
    (`bridges:`, point features on `river-valoris`'s own vertices, each naming the river it `crosses`)
    and nothing reads it. The design intent does say a bridged route escapes the penalty
    (`march_layer_v30.md` §4.2: "river | Per `bridges` table; crossing penalty without bridge"), but a
    straight line between anchors meets a point-feature bridge only where the geometry happens to put
    one on it: T3 -> T5's line passes through both bridges because it runs along the river, not because
    a route took them. Honouring bridges needs either a route model (unbuilt, above) or a snapping
    distance no source states -- an invented number. THE REVERT, if Jordan states the other option: read `bridges:` here and answer `False` for a
    crossing of the river a bridge `crosses`, under whichever route rule he names.

    `geography`: the parsed file, REQUIRED, as `terrain_row_for_territory` takes it."""
    if origin is None or tid is None or origin == tid:
        return False
    provinces = geography.get('areas', {})
    a = (provinces.get(origin) or {}).get('anchor')
    b = (provinces.get(tid) or {}).get('anchor')
    if a is None or b is None:
        return False
    for river in (geography.get('water') or {}).get('rivers', []):
        v = river.get('vertices') or []
        segments = range(len(v) - 1)
        if any(_on_segment(a, v[i], v[i + 1]) or _on_segment(b, v[i], v[i + 1]) for i in segments):
            continue
        side = [1 if _orient(a, b, p) >= 0 else -1 for p in v]
        hits = sum(1 for i in segments
                   if side[i] != side[i + 1] and _orient(v[i], v[i + 1], a) * _orient(v[i], v[i + 1], b) < 0)
        if hits % 2:
            return True
    return False


#: A.9's Walls row, the one number it gives: the DEFENDER's damage reduction rises by this much. Since B19.12 (MBA §1.4) the
#: contact draw subtracts no DR: walls are the defender's COVER on its exposure (`troops.yaml: contact.exposure.cover.walls`),
#: and this number is the full-wall reference the season's `walls_dr` sweep is read against (`massbattle._run_and_grade`
#: scales the cover's deficit by `walls_dr / WALLS_DEFENDER_DR`). Of the row's other two clauses, "no flanking" is
#: `hierarchy/units.py::Unit.behind_wall` and "Slow cannot advance" is NOT applied.
WALLS_DEFENDER_DR = 3  # [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS — "Walls / fortifications | Defender +3 DR"]

#: MB-05. A.9's two dice rows, as DICE -- A.6's currency (`Off dice | Def dice`). They land on
#: `Army.terrain_off_d`/`terrain_def_d` (`massbattle._run_and_grade`), and the engine turns a die into
#: sigma only through `config.SIGMA_PER_D`, a CALIBRATED-DEBT conversion (its own line says so): the dice
#: counts are canon's, the size of their effect on a fight is that constant's. Def dice are spent the
#: way the engine already spends a defensive commitment (`INTENT_DEFENSE_D`): they blunt the enemy's
#: offence, so on an uphill field the attacker's offence falls by both rows together.
UPHILL_ATTACKER_OFF_D = -1  # [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS — "Uphill | Defender +1D Def; attacker −1D Off"]
UPHILL_DEFENDER_DEF_D = 1  # [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS — "Uphill | Defender +1D Def; attacker −1D Off"]
#: River crossing's dice row, on the CROSSING side -- the attacker, `unit_a` (`[ASSUMPTION: A.9 does
#: not say who crosses; the side that marched to the field is the one that can have crossed to reach
#: it]`). The row's other clauses: "−1 Speed tier" is NOT coded (nothing on the season path reads
#: `Army.speed`, AUD-L09b-05); "Discipline check (treat Size lost = 1)" is NOT coded,
#: because under §A.4's deterministic check (PP-502: degrade when Size lost > current Discipline AND
#: exceeds the enemy's loss) a Size loss of 1 degrades no unit with Discipline >= 1 -- a no-op by canon's
#: own arithmetic, so code for it would observe nothing.
RIVER_CROSSING_OFF_D = -1  # [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS — "River crossing | −1 Speed tier; −1D Off; Discipline check"]
#: AUD-L09b-08: the dice rows as ONE table, `terrain -> (the attacker's `terrain_off_d`, the defender's `terrain_def_d`)`, applied by `massbattle._run_and_grade`: a terrain
#: with a dice row is a row here, not a branch there. WALLS is not a row: it sets the defender's `cover` from the season's `walls_dr`, a scaled value no constant holds.
TERRAIN_DICE = {UPHILL: (UPHILL_ATTACKER_OFF_D, UPHILL_DEFENDER_DEF_D), RIVER_CROSSING: (RIVER_CROSSING_OFF_D, 0)}
#: The ground on which nobody gets round an enemy's end (`hierarchy/units.py::Unit._round_the_end`).
NO_WAY_ROUND = (FOREST_BROKEN, NARROW_PASS)  # [canonical: mass_battle_v30.md §A.9 ENVIRONMENTAL MODIFIERS — "Forest / broken | flanking impossible"; the narrow pass's "1 engagement per side"]
