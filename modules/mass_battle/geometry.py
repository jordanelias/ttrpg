"""modules.mass_battle.geometry — cell layout, facing/octagon, support vectors, cell speed.
Behaviour-frozen P-A extract. Depends only on config + stdlib.
NB: explicit __all__ so underscore-prefixed helpers cross `import *`."""
import math
from engine.dice_engine import fmath
from dataclasses import dataclass
from modules.mass_battle.config import *

__all__ = ['arrowhead_cells', 'line_cells', 'gapped_line_cells', 'column_cells', 'CELL_PATTERN_FN', 'footprint_for', 'oriented_pattern', 'octagon_angle', 'ahead_of', 'looks_at', 'nearest_point', 'TIE', '_support_along_vector', 'cell_speed', '_oriented', '_laid_out', 'CELL_RADIUS', 'CellBody', 'cellbody_from', 'body_depth', 'reach_reaches', '_normalize_heading', '_rotate90', 'engaged_frontage', '_project_interval', '_merge_intervals', '_interval_union_length']

# "The grid is nominal" (Jordan): the integer lattice lays out the starting formation and labels each cell `(orig_r, orig_c)`; after setup
# no position, neighbour, contact, arc, exposure, range or speed is read through an integer. There is no cell snap: contact detection
# reports the engaged cell IDS (`core.contact._find_contacts_standoff`) and every reader takes their live float positions
# (`Unit.cell_positions`).


def arrowhead_cells(tier):
    cells = []
    for r in range(tier + 2):
        width = 2 * r + 1
        center_col = tier + 1
        start = center_col - r
        for c in range(start, start + width):
            cells.append((r, c))
    return cells

def line_cells(tier):
    sizes = {1: (3, 3), 2: (5, 3), 3: (5, 5), 4: (7, 5)}  # [canonical: geometry line_cells tier table (F2 derive-target); §A.3b deployment]
    width, depth = sizes.get(tier, (7, 5))  # [canonical: line_cells default (F2 derive-target)]
    return [(r, c) for r in range(depth) for c in range(width)]


def column_cells(tier):
    # Deep-narrow column = the Line block transposed (its wide rectangle stood on end):
    # narrow frontage, deep files. The depth primitive for depth-vs-width tactics
    # (phalanx / assault column; Leuctra's deep wing).
    # [canonical: Jordan directive 2026-06-03 — depth wins by staying-power/breakthrough;
    #  width's edge is envelopment. A deployable deep-narrow form lets that choice exist.]
    return [(c, r) for (r, c) in line_cells(tier)]

def gapped_line_cells(tier):
    # [canonical: v10 — sized to match Line cell count at each tier so advantage
    #  emerges from arrangement (the gap), not extra troops. Was 56 cells T3, now 24.]
    sizes = {1: (2, 2), 2: (3, 3), 3: (4, 3), 4: (4, 4)}  # [canonical: geometry gapped_line_cells tier table (F2 derive-target); §A.3b]
    half_w, depth = sizes.get(tier, (4, 4))  # [canonical: gapped_line_cells default (F2 derive-target)]
    cells = []
    for r in range(depth):
        for c in range(half_w):
            cells.append((r, c))
        for c in range(half_w + 1, 2 * half_w + 1):
            cells.append((r, c))
    return cells

CELL_PATTERN_FN = {
    # [LC-8, ED-909, Jordan-approved 2026-07-02: "correct, retire them. those are emergent outcomes."]
    # Horseshoe/RefusedFlank are RETIRED here as Unit-level shapes -- envelopment and refused-flank
    # are now Army-level, multi-body, emergent compositions (engine.build_envelopment/
    # build_refused_flank), not a single subunit's cell pattern. Only Line/Arrowhead/GappedLine/Column
    # remain valid Unit.shape values, per ED-909's taxonomy.
    "Line": line_cells, "Arrowhead": arrowhead_cells, "GappedLine": gapped_line_cells,
    "Column": column_cells,
}

# ─── CONTINUOUS-SCALE FOOTPRINT GENERATOR (Jordan directive 2026-06-03) ───
# The tier *_cells fns above stay for the legacy path. footprint_for lays a continuous troop count into a
# shape at a user-set concentration, bounded so per-cell troops stay in [CELL_FLOOR, CELL_CAP] (a horse type's cap is 75: see below); achievable
# density is the closest the shape's discrete geometry allows within that bound.
def _build_shape_n(shape, n):
    """Build a footprint of EXACTLY `n` cells in `shape`'s aspect, for any n>=1 (ED-MB-0025).
    The retired size-parameter shape-builder table only yielded a SPARSE set of cell counts (a Line
    could be 1,5,11,… never 2,3,4), so an explicit troops-per-cell density could not be honoured — a
    133-troop subunit collapsed to 1 cell at every concentration. These builders instead lay out n cells
    directly in the shape's characteristic silhouette, so `density` (troops/cell) truly bounds the cell
    count. Cells are row-major (r = rank/depth, c = file/frontage); r=0 is the leading rank."""
    n = max(1, int(n))
    if shape == "Column":                                  # deep-narrow: LINE_ASPECT^2 depth:width
        width = max(1, round(math.sqrt(n / (LINE_ASPECT * LINE_ASPECT))))
        depth = math.ceil(n / width)
        cells = [(r, c) for r in range(depth) for c in range(width)]
    elif shape == "Arrowhead":                             # triangular wedge, apex forward (r=0 narrowest)
        cells = []
        r = 0
        while len(cells) < n:
            w = 2 * r + 1
            for c in range(-r, -r + w):
                cells.append((r, c));
                if len(cells) >= n: break
            r += 1
        cmin = min(c for _r, c in cells)
        cells = [(r, c - cmin) for r, c in cells]          # normalise cols to >=0
    elif shape == "GappedLine":                            # two blocks with a 1-file central gap
        half = max(1, round(math.sqrt(n / (2.0 * LINE_ASPECT))))
        depth = max(1, math.ceil(n / (2 * half)))
        cells = []
        for r in range(depth):
            for c in list(range(half)) + list(range(half + 1, 2 * half + 1)):
                cells.append((r, c))
                if len(cells) >= n: break
            if len(cells) >= n: break
    else:                                                  # Line (default): width:depth ~ LINE_ASPECT
        depth = max(1, round(math.sqrt(n / LINE_ASPECT)))
        width = math.ceil(n / depth)
        cells = [(r, c) for r in range(depth) for c in range(width)]
    return cells[:n]


def footprint_for(shape, troops, concentration, troop_type=None, width=None, depth=None):
    """Lay `troops` into `shape`, choosing the cell layout by the EXPLICIT primitive the caller gave
    (ED-MB-0025):
      • `width` (columns/frontage) AND `depth` (rows) both set -> an EXACT width×depth rectangular grid.
        Frontage and depth are the coupled tactical axes (wide-shallow = frontage/envelopment; narrow-deep
        = breakthrough/staying-power). Per-cell density = troops/(width·depth) falls out of the choice
        (combat caps it at CELL_CAP downstream), so this honours 'explicitly define the number of columns
        vs rows, which affect each other.' A grid under MIN_CELLS_PER_UNIT cells is deepened to meet it (below).
      • else `concentration` = target troops/cell, which BOUNDS the cell count: cells = round(troops/
        concentration), clamped so per-cell stays in [CELL_FLOOR, cell_cap_for(troop_type)] (a horse type's cap is 75, so its band is 50 to 75; ED-MB-0101 and P-DEC-3 both hold), built via
        `_build_shape_n`. (The old sparse size-parameter search silently ignored this — a 133-troop Line
        collapsed to 1 cell at every concentration, the M2 measurement bug.)
    [P-DEC-3] A mounted troop_type caps lower (cell_cap_for) so the same troops deploy over MORE cells.
    [ED-MB-0101] A unit of at least MIN_CELLS_PER_UNIT x CELL_FLOOR troops has at least MIN_CELLS_PER_UNIT cells, by either
    path; a smaller unit is below the ruled minimum and keeps the footprint it always had."""
    if width is not None and depth is not None:                     # explicit frontage×depth grid
        w, d = max(1, int(width)), max(1, int(depth))
        if troops is not None and troops >= MIN_CELLS_PER_UNIT * CELL_FLOOR and w * d < MIN_CELLS_PER_UNIT:
            d = math.ceil(MIN_CELLS_PER_UNIT / w)                   # the frontage stands, the depth makes up the cells
        return [(r, c) for r in range(d) for c in range(w)]
    troops = max(1, int(troops))
    lo = math.ceil(troops / cell_cap_for(troop_type))               # densest allowed (>= CELL_CAP/cell)
    if troops >= MIN_CELLS_PER_UNIT * CELL_FLOOR:
        lo = max(lo, MIN_CELLS_PER_UNIT)                            # the ruled minimum of cells
    hi = max(lo, troops // CELL_FLOOR)                               # sparsest allowed (>= CELL_FLOOR/cell)
    n = min(hi, max(lo, round(troops / max(1.0, float(concentration)))))
    return _build_shape_n(shape, n)

def oriented_pattern(shape, tier, advance_dir):
    pattern = CELL_PATTERN_FN[shape](tier)
    if advance_dir == -1:
        return [(r, c, r, c) for r, c in pattern]
    max_r = max(r for r, c in pattern)
    return [(r, c, max_r - r, c) for r, c in pattern]

# v11: Per-cell octagon angle model
# [canonical: Jordan design — octagon, 2 GREEN faces = 90°, 2 YELLOW = 45°+45°, 4 RED = 180°]
# Facing = raw movement vector per cell (not snapped). Octagon rotates to facing direction.
# Angle between attack vector and defender facing:
#   GREEN  |diff| < 45°  → 0 modifier   (attacker in defender's front arc)
#   YELLOW 45° ≤ |diff| < 90° → -1D     (attacker at defender's flank)
#   RED    |diff| ≥ 90° → -2D           (attacker in defender's rear 180°)

TIE = 1e-6   # [JUSTIFIED: a numerical guard, not a game value: two distances or angles this close are the same one, so float drift never decides between them]


def nearest_point(at, points):
    """The point of `points` nearest `at`; where several are as near to a millionth, the middle of them: float drift picks no side."""
    off = [((p[0] - at[0]) ** 2 + (p[1] - at[1]) ** 2, p) for p in points]
    least = min(d for d, _p in off) + TIE
    near = sorted(p for d, p in off if d <= least)
    return near[0] if len(near) == 1 else (sum(p[0] for p in near) / len(near), sum(p[1] for p in near) / len(near))


def ahead_of(at, by, facing):
    """How far `by` lies ahead of `at` along `facing` (negative: behind)."""
    return ((by[0] - at[0]) * facing[0] + (by[1] - at[1]) * facing[1]) / (fmath.hypot(facing[0], facing[1]) or 1.0)


def looks_at(at, by, facing):
    """Whether a cell at `at` whose men look along `facing` has `by` in front of it: half a cell or more ahead, or within the octagon's front."""
    return ahead_of(at, by, facing) >= CELL_RADIUS - TIE or octagon_angle(by, at, facing)[0] == 'GREEN'


def octagon_angle(attacker_pos, defender_pos, defender_facing_vec):
    """
    Compute octagon zone (GREEN/YELLOW/RED) for an attack on defender.
    defender_facing_vec: raw (dr, dc) movement vector of the defender cell.
    Returns zone string and angle in degrees.
    """
    fr, fc = defender_facing_vec
    fmag = max(1e-9, (fr*fr + fc*fc) ** 0.5)  # [canonical: epsilon: float magnitude guard]
    # Vector from defender to attacker
    dr = attacker_pos[0] - defender_pos[0]
    dc = attacker_pos[1] - defender_pos[1]
    amag = max(1e-9, (dr*dr + dc*dc) ** 0.5)  # [canonical: epsilon: float magnitude guard]
    # Cosine of angle between defender facing and direction-to-attacker
    cos_a = (dr * fr + dc * fc) / (amag * fmag)
    cos_a = max(-1.0, min(1.0, cos_a))
    angle_deg = math.degrees(math.acos(cos_a))
    # [canonical: Jordan design — octagon: GREEN<45deg, YELLOW 45-90deg, RED>=90deg]
    # 45.0 = half of GREEN 90deg face; 90.0 = boundary of rear hemisphere
    # [ED-MB-0061] The provenance of these boundary constants is the Jordan design line above plus ED-MB-0018
    # (config.py's OCTAGON_DMG_MULT block, Jordan 2026-07-22: front 1.0x / flank 1.5x / rear 2.0x
    # damage-received); mass_battle_v30.md contains no octagon model.
    # These boundaries are vertex-forward by construction: two 45deg front faces meeting at the
    # forward VERTEX together span +/-45 (GREEN), the next face each side spans 45-90 (YELLOW), and
    # the four rear faces span 90-180 both ways (RED). A face-forward octagon would put the
    # boundaries at 22.5/67.5/112.5 — so the convention here already matches Jordan's 2026-07-30
    # geometry spec S1/S6, and needs no rotation.
    if angle_deg < 45.0:   return "GREEN",  angle_deg  # [canonical: ED-MB-0018 — octagon arc partition, vertex-forward]
    if angle_deg < 90.0:   return "YELLOW", angle_deg  # [canonical: ED-MB-0018 — octagon arc partition, vertex-forward]
    return "RED", angle_deg


def _support_along_vector(cell, attacker_pos, friendly_cells):
    """Supporting depth behind `cell` measured PARALLEL to the attacker's approach
    vector, with partial-cell weighting.

    Two geometric corrections over the old Y-column depth (`_depth_by_col`):
      (1) Depth is counted along the push direction d = normalize(cell - attacker_pos),
          NOT the formation's Y-column. A frontal hit therefore counts the file (Y),
          a flank hit counts the row (X), a diagonal hit counts along the diagonal.
          A cell hit along X no longer gets backed up by the cell behind it in Y.
      (2) Each friendly cell counts by how much the 1-wide attack lane cuts through it:
          weight = max(0, 1 - perp), where perp is the cell's perpendicular distance
          from the lane axis. A cardinal lane counts only the exact line (perp 0 -> 1,
          perp 1 -> 0); a diagonal lane counts on-lane cells fully and clipped cells
          partially -- so we don't over-count cells barely in the path.

    Only cells at or behind `cell` along d (t >= 0, i.e. away from the attacker) count
    as supporting depth. Returns >= 1.0 (the cell itself, perp 0, contributes 1).
    """
    dr = cell[0] - attacker_pos[0]
    dc = cell[1] - attacker_pos[1]
    mag = (dr * dr + dc * dc) ** 0.5
    if mag < 1e-9:  # [canonical: epsilon: float magnitude guard]
        return 1.0
    dr /= mag; dc /= mag
    tot = 0.0
    for (fr, fc) in friendly_cells:
        rr = fr - cell[0]; rc = fc - cell[1]
        t = rr * dr + rc * dc            # parallel distance along away-from-attacker dir
        if t < -1e-9:                    # [canonical: epsilon: float projection tolerance] in front of cell (toward attacker): not depth
            continue
        pr = rr - t * dr; pc = rc - t * dc
        perp = (pr * pr + pc * pc) ** 0.5
        w = 1.0 - perp
        if w > 0.0:
            tot += w
    return tot if tot > 0.0 else 1.0


# ─── F-iii: FACING ───────────────────────────────────────────────────────────
# On the field path a cell looks the way of its unit's front, turned by its own `cell_turn` toward an enemy near it
# (`hierarchy/units.py`: `turn_to_face_aggressors`, at most `Unit.turn_rate` a tick; `Unit.cell_heading`). On the legacy grid path it is
# `Unit.cell_facing_vec`, slewed by Discipline (`_slew_facing`). MB_FACING_ROUT flips a routed body's facing, and `get_cell_facing` is what
# `_octagon_cell_mods` / `_cell_facing_for_box` read.

# ─── PER-CELL SPEED ──────────────────────────────────────────────────────────

def cell_speed(shape, tier, local_r, local_c):
    # [LC-8] Horseshoe/RefusedFlank per-cell speed tables retired along with the shapes themselves
    # (see CELL_PATTERN_FN's note) -- their differential-speed behaviour (wing tips faster than the
    # center; an engaged front rank faster than a refused column) now emerges from the Army-level
    # build_envelopment/build_refused_flank presets' own timed-order release + per-subunit stance,
    # not a per-cell lookup table keyed to a retired shape name.
    if shape == "Line":    return 1
    if shape == "Column":  return 1
    if shape == "Arrowhead": return 2 if local_r == 0 else 1
    if shape == "GappedLine": return 1
    return 1


def _oriented(su):
    """Oriented base pattern for a subunit, as a list of (orig_r, orig_c, or_r, or_c) tuples.
    Continuous path (su.troops set): footprint_for(shape, troops, concentration). Legacy path
    (troops None): oriented_pattern(shape, tier) — byte-exact. Orientation matches
    oriented_pattern exactly. [Jordan directive — continuous footprint] The cells TAKEN by the enemy (`Unit.taken`) have left the field and are no
    longer in it."""
    if getattr(su, 'taken', None):
        return [x for x in _laid_out(su) if (x[0], x[1]) not in su.taken]
    return _laid_out(su)


def _laid_out(su):
    """`_oriented` with every cell the unit was laid out in."""
    troops = getattr(su, 'troops', None)
    if troops is not None:
        pat = footprint_for(su.shape, troops, su.concentration, getattr(su, 'troop_type', None),
                            width=getattr(su, 'width', None), depth=getattr(su, 'depth', None))
        if su.advance_dir == -1:
            return [(r, c, r, c) for r, c in pat]
        max_r = max(r for r, c in pat)
        return [(r, c, max_r - r, c) for r, c in pat]
    return oriented_pattern(su.shape, su.tier, su.advance_dir)


# ─── CELL BODY: A CIRCLE OF DIAMETER ONE LATTICE PITCH ─────────────────────────────────────────────────────
# Jordan, 2026-11-01: "troops have geometry. they cannot overlap." and, on the shape, "it has to be octagon due
# to the facing ... or circle ... you can do circle".
#
# THE BODY IS A CIRCLE of radius CELL_RADIUS (0.5), so its diameter is the formation pitch, 1.0 (CELL_RADIUS x 2).
# It is the one shape for which two cells at the formation's OWN spacing cannot overlap at ANY relative rotation:
# a cell turning to face an enemy can never push its body into a neighbour's.
# (A unit square turned to its own facing overlaps its neighbour at any non-zero rotation; a regular
# octagon of the same apothem still does; a circle never does.)
#
# FACING IS NOT THE BODY'S SHAPE. The octagon is the partition of the directions a cell is struck FROM
# (`octagon_angle`: front under 45 degrees, flank 45 to 90, rear beyond), turned with the cell's facing vector;
# it needs no octagonal footprint. Facing also gives weapon reach its direction: reach extends the body's FRONT
# only (the body swept forward along its heading), never its back or sides.
#
# Lattice conventions: the formation pitch is 1.0 (CELL_RADIUS x 2), so CELL_RADIUS = 0.5 is half the pitch and
# the body has the footprint diameter of the legacy circle model. Positions and extents are floats throughout.

CELL_RADIUS = 0.5

def _normalize_heading(heading):
    """Unit-length (dr, dc). Zero (or near-zero) vector guards to the default
    up-field heading (-1.0, 0.0) -- matches advance_dir=-1 ("up-field")."""
    dr, dc = heading
    mag = fmath.hypot(dr, dc)
    # [antagonist reconcile, ED-MB-0011 v2 Stage A] Guard non-finite as well as near-zero: a NaN/inf
    # heading would otherwise propagate NaN axes into SAT and silently return garbage overlaps. Out of
    # the intended domain (headings are finite movement vectors) but cheap defense-in-depth on the
    # foundation everything else builds on.
    if not math.isfinite(mag) or mag < 1e-9:  # [canonical: epsilon: float magnitude guard]
        return (-1.0, 0.0)
    return (dr / mag, dc / mag)


def _rotate90(v):
    """Rotate a 2-vector 90 degrees: (x, y) -> (-y, x). Applied to a unit
    heading this yields the box's width axis (perpendicular to depth/facing),
    itself unit-length since rotation preserves magnitude."""
    return (-v[1], v[0])



@dataclass(frozen=True)
class CellBody:
    """One cell's body: centre (cr, cc), the unit heading it faces (a zero vector -> the default (-1.0, 0.0)
    "up-field" heading, see _normalize_heading) and its weapon reach. The body is the circle of radius
    CELL_RADIUS about the centre. reach_front >= 0 extends it forward along `heading` only: the reach body is
    the circle swept along the segment from the centre to centre + reach_front * heading."""
    cr: float
    cc: float
    heading: tuple = (-1.0, 0.0)
    reach_front: float = 0.0

    def __post_init__(self):
        object.__setattr__(self, 'heading', _normalize_heading(self.heading))


def cellbody_from(cr, cc, heading, reach_front=0.0):
    """Call-site-friendly constructor for CellBody (heading before reach)."""
    return CellBody(cr=cr, cc=cc, heading=heading, reach_front=reach_front)


def _dist_point_to_segment(pr, pc, ar, ac, br, bc):
    """Distance from point (pr, pc) to the segment (ar, ac)-(br, bc); a zero-length segment is its point."""
    sr, sc = br - ar, bc - ac
    len2 = sr * sr + sc * sc
    t = 0.0 if len2 <= 0.0 else max(0.0, min(1.0, ((pr - ar) * sr + (pc - ac) * sc) / len2))
    return fmath.hypot(pr - (ar + t * sr), pc - (ac + t * sc))


def body_depth(a, b):
    """How far two bodies interpenetrate along the line of their centres: 2*CELL_RADIUS minus the distance
    between the centres, floored at 0.0. Bodies one pitch apart (tangent) have depth 0.0."""
    return max(0.0, 2.0 * CELL_RADIUS - fmath.hypot(a.cr - b.cr, a.cc - b.cc))


def _reach_body_overlap(a, b):
    """True iff a's reach body (its circle swept forward by a.reach_front along a.heading) strictly meets b's
    plain body."""
    ar, ac = a.cr + a.reach_front * a.heading[0], a.cc + a.reach_front * a.heading[1]
    return _dist_point_to_segment(b.cr, b.cc, a.cr, a.cc, ar, ac) < 2.0 * CELL_RADIUS


def reach_reaches(a, b):
    """Reach-aware engagement test: True iff EITHER body's reach body meets the OTHER's plain body: a's weapon
    reaching b's body, or b's reaching a's (a longer weapon reaches first; contact fires if either side can
    reach the other). Reach is directional: it extends a body's FRONT along its own heading only, so a target
    directly ahead of a reaching body can be engaged within reach_front of touching with no body overlap,
    while the same target placed directly BEHIND it at the same distance cannot. reach_front = 0 on both
    sides collapses this exactly to the plain body test, body_depth(a, b) > 0. Symmetric (both directions are checked explicitly)."""
    return _reach_body_overlap(a, b) or _reach_body_overlap(b, a)


# ─── CONTINUOUS ENGAGED FRONTAGE (v2 Stage D — the last live integer removed) ──
# [spatial_model_v2_plan.md §3 Stage D, ED-MB-0013] The pre-v2 melee frontage term
# was len(set(int_col)) over the snapped engaged-cell recording — the ONLY integer
# left on the live contact path (backwards_analysis.md). These helpers derive the
# frontage as a CONTINUOUS front-overlap WIDTH from the OBB bodies instead: the
# union length, along a side's frontage axis (perpendicular to its facing), of each
# engaged cell body's width-interval clipped to the span the enemy bodies actually
# cover on that axis. Pure/deterministic (float projection + interval merge, no set
# iteration). Reduces to the old distinct-file count for axis-aligned unit boxes on
# the integer lattice (each meeting file contributes ~1.0), so the grid-aligned
# limit is recovered; the gauge shift comes only from offset/partial/rotated
# meetings that integer snapping used to round to a whole file.

def _project_interval(body, axis):
    """[Stage D] The (lo, hi) scalar projection of a body (a circle of radius CELL_RADIUS) onto a unit axis."""
    p = body.cr * axis[0] + body.cc * axis[1]
    return (p - CELL_RADIUS, p + CELL_RADIUS)


def _merge_intervals(intervals):
    """[Stage D] Merge a list of (lo, hi) intervals into a sorted disjoint list.
    Deterministic (sort on the float pairs); [] -> []."""
    if not intervals:
        return []
    xs = sorted(intervals)
    merged = [list(xs[0])]
    for lo, hi in xs[1:]:
        if lo > merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    return [(lo, hi) for lo, hi in merged]


def _interval_union_length(intervals):
    """[Stage D] Total covered length of a set of (lo, hi) intervals (union, not sum
    -- overlapping/duplicate intervals count once, so depth-stacked cells in the same
    file do not multiply-count the frontage)."""
    return sum(hi - lo for lo, hi in _merge_intervals(intervals))


def engaged_frontage(a_bodies, b_bodies, heading):
    """[Stage D] Continuous engaged frontage WIDTH of side A (the `a_boxes` side).

    A's frontage axis is perpendicular to `heading` (A's representative facing).
    For each engaged A-cell body, take its width-interval on that axis clipped to
    the span B's engaged cell bodies actually cover; union all such clipped pieces
    and return the covered length. Bodies only (reach is a depth envelope, not a
    lateral one -- frontage is a physical meeting width). Properties:
      * axis-aligned integer-lattice limit: each distinct meeting file contributes
        ~1.0 -> reduces to the legacy len(set(int_col)) distinct-column count;
      * continuous: a half-file lateral offset yields ~0.5, not a rounded whole file;
      * frontage-capped: can never exceed the enemy's covered span (the Lanchester
        linear-law guarantee -- numerical superiority is a linear edge via overlap,
        never square).
    `a_bodies`/`b_bodies` are the ENGAGED cell bodies (those whose reach body met an
    enemy body); empty on either side -> 0.0."""
    if not a_bodies or not b_bodies:
        return 0.0
    axis = _rotate90(_normalize_heading(heading))
    b_ivals = _merge_intervals(
        [_project_interval(b, axis) for b in b_bodies])
    if not b_ivals:
        return 0.0
    pieces = []
    for a in a_bodies:
        a_lo, a_hi = _project_interval(a, axis)
        for b_lo, b_hi in b_ivals:
            lo = max(a_lo, b_lo)
            hi = min(a_hi, b_hi)
            if hi > lo:
                pieces.append((lo, hi))
    return _interval_union_length(pieces)
