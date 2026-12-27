"""modules.mass_battle.core.exchange — the Command clamp, and which men of a body are engaged.
Pure: depends on config + the support falloff + duck-typed unit/atom attributes (`cell_positions`, `cell_troops`) only; imports
nothing from orchestration (no cycle). Re-imported by orchestration via `from modules.mass_battle.core.exchange import *`.

B19.12 (MBA-04 step 4): the combat pool left the melee pair, and with it the per-subunit pool, its per-pair share, the
Command-only base pool and the yield malus: the contact draw (`core/contact_draw.py`) replaces them. Their
routed/broken/disordered tests moved to the draw's vector builder (`contact_draw.fights`: a body with no fighting men contributes
`m = 0`), and a yielding body's malus became the posture `retreat` (`contact_draw.commitment`). `clamp_command`
stays for the span value (`units.command_span`) and whatever still reads Command (formation-hold speed, order-issuing, derive_rout).
`_pair_engaged_troops` stays the one owner of "which men of a body are engaged" and feeds the draw's `support_a`."""
import math

from engine.dice_engine import fmath
from modules.mass_battle.config import *
from modules.mass_battle.geometry import _normalize_heading
from modules.mass_battle.troop_types.registry import support_weight
from modules.mass_battle.troop_types.table import side_hand_of

__all__ = ['clamp_command', '_pair_engaged_troops', '_pair_troops', 'ranks_behind', 'D_YIELD']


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


def _pair_troops(atom, contact_cells, enemy=None, enemy_cells=(), side_on=False):
    """`(front, engaged)` for ONE atom in ONE pair: the troops in its contact cells (ids), and those plus the depth-weighted troops of the
    cells behind the contact line (`registry.support_weight`, capped at the ranks the troop type's weapon reaches, MB-07). The one walk of a
    body's `cell_troops` against a contact; `_pair_engaged_troops` is `engaged`, and the contact draw's `support_a` is `engaged / front`.

    DEPTH IS MEASURED ALONG THE CONTACT VECTOR ("the grid is nominal", Jordan): a cell's depth is how far behind the foremost contact cell
    it stands along `_contact_axis` (from `enemy`'s contact cells to `atom`'s), on live float positions, read at that continuous depth
    (`_support_at`). No rank label is read: a body struck on its flank is backed by the files beside the struck one, not by its ranks.

    `side_on`: the contact is on the atom's flank or rear, so the ranks behind reach as far as the arm its men use there (`table.side_hand_of`).

    Iterates the atom's ACTUAL `cell_troops` directly: today the only real per-cell signal (troop_type, discipline and power are still
    subunit-uniform)."""
    pos = atom.cell_positions()
    contact = {c for c in set(contact_cells) if c in pos}
    if not contact:
        return 0.0, 0.0
    ar, ac = _contact_axis(atom, pos, contact, enemy, enemy_cells)
    t_front = min(pos[c][0] * ar + pos[c][1] * ac for c in contact)
    front = weighted = 0.0
    cell_troops = getattr(atom, 'cell_troops', None) or {}
    _broken = getattr(atom, 'cell_broken', None)
    troop_type, in_hand = getattr(atom, 'troop_type', None), getattr(atom, 'in_hand', 'primary')
    if side_on:
        in_hand = side_hand_of(troop_type, in_hand)
    for pid, troops in cell_troops.items():
        if troops <= 0:
            continue
        # [ED-MB-0041 phase 2] A broken cell stops FIGHTING. This is the one place per-cell troops
        # become emitted combat weight, so excluding them here is the whole of "a section that has
        # given way no longer contributes" -- no other emission path needs to know. The men are still
        # there (cell_troops is untouched, so they can still be killed and still count as casualties);
        # they have simply stopped being a fighting part of the line, which is what a local break IS.
        if _broken is not None and _broken(pid):
            continue
        if pid in contact:
            front += troops
            weighted += troops
        elif SUPPORT_STACK_ENABLED and pid in pos:
            p = pos[pid]
            depth = p[0] * ar + p[1] * ac - t_front
            if depth >= BEHIND_LINE:
                weighted += troops * _support_at(depth, troop_type, in_hand)
    return front, weighted


def ranks_behind(atom, engaged):
    """`{cell in contact: [(depth, men)]}`: the standing men behind each cell of `engaged` (every cell of `atom` in contact this tick), along the way
    that cell looks. A man backs one cell: who stands behind several of them is shared among them, so a second contact draws on the same men."""
    pos, standing = atom.cell_positions(), {c: m for c, m in atom.cell_troops.items() if m > 0 and not atom.cell_broken(c)}
    front = [c for c in sorted(engaged) if c in pos and c in standing]
    out, looks = {c: [] for c in front}, {c: _normalize_heading(atom.cell_heading(c)) for c in front}
    for q, men in standing.items():
        if q in out or q not in pos:
            continue
        backs = []
        for c in front:
            (fr, fc), dr, dc = looks[c], pos[c][0] - pos[q][0], pos[c][1] - pos[q][1]
            depth = dr * fr + dc * fc
            if depth >= BEHIND_LINE - 1e-6 and abs(dc * fr - dr * fc) <= BEHIND_LINE + 1e-6:
                backs.append((c, depth))
        for c, depth in backs:
            out[c].append((depth, men / len(backs)))
    return out


def _pair_engaged_troops(atom, contact_cells, enemy=None, enemy_cells=()):
    """Troop-weighted engagement magnitude for ONE atom in ONE pair: the actual troops in contact plus depth-weighted support from
    the cells behind (`_pair_troops`' second value). Read by the cascade's truncation counter (`resolve_engagements_cascading`)."""
    return _pair_troops(atom, contact_cells, enemy, enemy_cells)[1]
