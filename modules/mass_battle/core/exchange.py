"""modules.mass_battle.core.exchange — the Command clamp, and which men of a body are engaged.
Pure: depends on config + the support falloff + duck-typed unit/atom attributes (`cell_positions`, `cell_troops`) only; imports
nothing from orchestration (no cycle). Re-imported by orchestration via `from modules.mass_battle.core.exchange import *`.

B19.12 (MBA-04 step 4): the combat pool left the melee pair, and with it the per-subunit pool, its per-pair share, the
Command-only base pool and the yield malus: the contact draw (`core/contact_draw.py`) replaces them. Their
routed/broken/disordered tests moved to the draw's vector builder (`contact_draw.fights`: a body with no fighting men contributes
`m = 0`), and a yielding body's malus became the posture `retreat` (`contact_draw.commitment`). `clamp_command`
stays for the span value (`units.command_span`) and whatever still reads Command (formation-hold speed, order-issuing, derive_rout).
`ranks_behind` is the one owner of "which men back which cell in contact" and feeds the draw's `support_a`."""
import math

from engine.dice_engine import fmath
from modules.mass_battle.config import *
from modules.mass_battle.geometry import TIE, _normalize_heading, looks_at
from modules.mass_battle.troop_types.registry import support_weight

__all__ = ['clamp_command', 'ranks_behind', 'D_YIELD']


def clamp_command(value):
    """[A3, ED-MB-0067 Part A / ED-MB-0073] SINGLE OWNER of the Command
    1-7 clamp (`FORK:c451bcb:engine/params/factions/stats_1_7_scale.md`) — so `Officer` and the general's own
    `command` share ONE clamp instead of each re-implementing it (§8: never re-implement a rule). Both sides of
    every Command comparison in `build_army` go through this one function — see `build_army`'s own note."""
    return max(1, min(7, int(value)))  # [canonical: FORK:c451bcb:engine/params/factions/stats_1_7_scale.md — Command clamped 1-7]


def _support_at(depth, troop_type, in_hand):
    """`registry.support_weight` read at a continuous depth behind the contact line, in pitches: the table's weight at a whole rank, the
    straight line between two ranks' weights in between (so a cell a hair off its rank reads its rank's weight, not the next one's), and
    the first rank's weight anywhere nearer than one rank."""
    if depth <= 1.0:
        return support_weight(1, troop_type, in_hand)
    k = math.floor(depth)
    f = depth - k
    w = support_weight(k, troop_type, in_hand)
    return w + (support_weight(k + 1, troop_type, in_hand) - w) * f


#: A cell counts as behind the contact line from half a pitch back: the next rank stands one pitch behind, a cell of the contact rank
#: none (the midpoint separates them whatever float drift the march left).
BEHIND_LINE = 0.5


def _contact_axis(atom, pos, contact, enemy, enemy_cells):
    """The unit vector from the enemy's contact cells to `atom`'s (the contact vector, pointing back into `atom`'s body), on live float
    positions; with no enemy cells (or the two masses on one point), `atom`'s own backward facing."""
    if enemy is not None and enemy_cells:
        e = enemy.mean_position(enemy_cells)
        if e is not None:
            m = atom.mean_position(contact, pos)
            mag = fmath.hypot(m[0] - e[0], m[1] - e[1])
            if mag > 1e-9:   # [canonical: epsilon: float magnitude guard]
                return ((m[0] - e[0]) / mag, (m[1] - e[1]) / mag)
    fr, fc = atom.front()
    mag = fmath.hypot(fr, fc) or 1.0
    return (-fr / mag, -fc / mag)


def ranks_behind(atom, engaged):
    """`{cell in contact: [(depth, men)]}`: the standing men behind each cell of `engaged` (every cell of `atom` in contact this tick), along the way
    that cell looks. A man backs one cell: who stands behind several of them is shared among them, so a second contact draws on the same men."""
    pos, standing = atom.cell_positions(), {c: m for c, m in atom.cell_troops.items() if m > 0 and not atom.cell_broken(c)}
    front = [c for c in sorted(engaged) if c in pos and c in standing]
    out, looks = {c: [] for c in front}, {c: _normalize_heading(atom.cell_heading(c)) for c in front}
    for q, men in standing.items():
        if q in out or q not in pos:
            continue
        backs, faces = [], atom.cell_heading(q)
        for c in front:
            if not looks_at(pos[q], pos[c], faces):   # a man backs only whom he faces: the ranks behind a struck side help once they have turned too
                continue
            (fr, fc), dr, dc = looks[c], pos[c][0] - pos[q][0], pos[c][1] - pos[q][1]
            depth = dr * fr + dc * fc
            if depth >= BEHIND_LINE - TIE and abs(dc * fr - dr * fc) <= BEHIND_LINE + TIE:
                backs.append((c, depth))
        for c, depth in backs:
            out[c].append((depth, men / len(backs)))
    return out
