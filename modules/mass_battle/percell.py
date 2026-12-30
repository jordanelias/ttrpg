"""modules.mass_battle.percell — per-file stamina/depth ledger, casualty distribution, fatigue,
envelopment-sigma, defender depth, stamina. Behaviour-frozen P-A extract.
Depends on config + geometry, and on the troop file's reader for what a body's loadout costs it (`carry_fatigue`).

A FILE is nominal ("the grid is nominal", Jordan): the cells of one unit that share the label column `orig_c` of the starting formation.
The ledger is keyed by `(slot, orig_c)` (`file_key`), the unit's place in its army and the file's label, so a file's stamina belongs to
its men wherever they stand; no block is keyed by a position."""
from modules.mass_battle.config import *
from modules.mass_battle.geometry import *
from modules.mass_battle.troop_types.table import carry_factors_of

__all__ = ['ADJACENT_FILE', 'carry_fatigue', '_erode_cell_morale_from_damage', '_apply_with_spill', '_ColBlock', 'build_column_grid', '_engaged_cols', '_engaged_cells', 'slot_of', 'dice_name', 'distribute_casualties', 'distribute_casualties_cellwise', 'sync_col_grid', 'column_stamina_share', 'column_exhausted', '_defender_depth', 'update_stamina', 'apply_to_subunit', 'file_key', 'file_keys']

class _ColBlock:
    """One file of a unit's formation: a depleting troop density + stamina + depth (live rank count). `col` is the file's key
    (`file_key`: the unit's slot in its army and the label column `orig_c`).
    Depth is the reserve queue (refill + fatigue rotation + flank-refusal in later increments).

    [A6, ED-MB-0067 Part A] Ammunition is not held here: it lives on the shooter (`Unit.volleys`, hierarchy/units.py)."""
    __slots__ = ('col', 'density', 'start_density', 'stamina', 'depth')
    def __init__(self, col, density, depth):
        self.col = col
        self.density = float(density)
        self.start_density = float(density)
        self.stamina = float(STAMINA_MAX)
        self.depth = int(depth)
    def size(self):
        return self.density / BLOCK_SIZE
    def alive(self):
        return self.density > 0.5


def file_key(slot, cid):
    """The ledger key of the file cell `cid` stands in: `(slot, orig_c)`, `slot` its unit's place in the army's `units`."""
    return (slot, cid[1])


def carry_fatigue(unit, block):
    """How much faster the men of the column block `block` tire, and how much more slowly they rest, for what they carry (`table.carry_factors_of`: 1.0 for men strong enough for all of it)."""
    atom = unit.units[block.col[0]]                      # a file's key is `(slot, orig_c)` (`file_key`)
    return carry_factors_of(atom.troop_type, atom.in_hand)[0]


def slot_of(unit, atom):
    """`atom`'s place in the army `unit`'s `units` (its slot); the one owner of that lookup."""
    for i, u in enumerate(unit.units):
        if u is atom:
            return i
    raise ValueError("percell.slot_of: the unit is not one of the army's units")   # a bare next() would leak StopIteration into a caller's generator


def dice_name(unit, atom):
    """Who `atom` of the army `unit` is, in the key of a draw it owns: its army's side and name and its own slot, never which army was handed over first."""
    return f"{unit.faction}|{unit.name}|{slot_of(unit, atom)}"


def file_keys(unit, atom, cids):
    """The ledger keys of the files the cells `cids` of `atom` (a unit of the army `unit`) stand in."""
    slot = slot_of(unit, atom)
    return {file_key(slot, c) for c in cids}


def _files(unit, live_only):
    """{file key: [troops of each cell in it]}, over the army's cells in `units` then `_oriented` order."""
    byfile = {}
    for slot, a in enumerate(unit.units):
        for pid, _pos, troops in a.iter_cells():
            if live_only and troops <= 0:
                continue   # an emptied cell is not a live rank: it must not pad the file's depth
            byfile.setdefault(file_key(slot, pid), []).append(troops)
    return byfile


def build_column_grid(unit):
    """Derive the per-file block ledger from the unit's spawn cells: per file, troops = its cells' troops, depth = its cell count.
    Returns list[_ColBlock] in key order."""
    byfile = _files(unit, live_only=False)
    return [_ColBlock(col=k, density=sum(v), depth=len(v)) for k, v in sorted(byfile.items())]

def sync_col_grid(unit):
    """Cell-primary: rebuild the file view from the LIVE cell state — membership, density AND depth — carrying each surviving file's
    fatigue forward. [arch: column = emergent view, rebuilt from cells after they change.]

    `depth` tracks live ranks: a file ground down from 5 ranks to 1 does not claim the rotation/absorption of a deep file it no longer
    has. Stamina and start_density are carried over for files that persist (fatigue is a property of the men in that file); a file
    that reappears starts fresh at full stamina with its current density as its reference."""
    grid = getattr(unit, 'col_grid', None)
    if grid is None:
        return
    byfile = _files(unit, live_only=True)
    prior = {b.col: b for b in grid}
    rebuilt = []
    for k in sorted(byfile):
        v = byfile[k]
        b = prior.get(k)
        if b is None:
            b = _ColBlock(col=k, density=sum(v), depth=len(v))
        else:
            b.density = sum(v)
            b.depth = len(v)
        rebuilt.append(b)
    unit.col_grid = rebuilt

def _engaged_cells(unit, pairs):
    """{slot: set of engaged cell ids} of `unit`'s units in this tick's contact pairs."""
    slots = {id(a): i for i, a in enumerate(unit.units)}
    out = {}
    for p in pairs:
        for atom, cells in (("atom_a", "a_cells"), ("atom_b", "b_cells")):
            i = slots.get(id(p.get(atom)))
            if i is not None:
                out.setdefault(i, set()).update(p.get(cells, []))
    return out

def _engaged_cols(unit, pairs):
    """The file keys of `unit` in contact this tick (from find_contacts pairs)."""
    return {file_key(i, c) for i, cids in _engaged_cells(unit, pairs).items() for c in cids}


def _apply_with_spill(targets, dmg):
    """[ED-MB-0041] SINGLE OWNER of proportional casualty application with overflow spill.

    `targets` is a list of (atom, orig_cell, weight). `dmg` is split across them in proportion to
    `weight`, but a cell that cannot absorb its full share (fewer troops than the share) spills the
    remainder onto the still-living cells instead of silently vanishing.

    Returns the amount actually applied (<= dmg; the shortfall is real — every target was emptied)."""
    remaining = float(dmg)
    for _ in range(8):                      # [canonical: epsilon: bounded spill passes; residual guard 1e-9]
        live = [(a, o, w) for (a, o, w) in targets if a.cell_troops.get(o, 0.0) > 0 and w > 0]
        wtot = sum(w for _a, _o, w in live)
        if remaining <= 1e-9 or not live or wtot <= 0:   # [canonical: epsilon: float residual guard]
            break
        applied = 0.0
        for atom, orig, w in live:
            cur = atom.cell_troops.get(orig, 0.0)
            take = min(cur, remaining * (w / wtot))
            atom.cell_troops[orig] = cur - take
            felled = getattr(atom, 'cell_felled', None)
            if felled is not None:
                felled[orig] = felled.get(orig, 0.0) + take
            applied += take
            # [ED-MB-0041 phase 1] Local morale erosion rides on the SINGLE owner of casualty
            # application, so every path that kills men (melee, volley, pursuit, freed-attacker,
            # cellwise facing-weighted) shakes the cells it killed them in -- without any caller
            # having to remember to. Inert when cell morale is unseeded.
            _erode_cell_morale_from_damage(atom, orig, take, cur)
        remaining -= applied
        if applied <= 1e-9:                 # [canonical: epsilon: float residual guard]
            break
    return float(dmg) - remaining


def distribute_casualties(unit, dmg, pairs):
    """Increment 2: apply `dmg` troop-casualties across the unit's ENGAGED files (every live cell of a file one of its cells is in
    contact in), proportional to each cell's troops. Keeps sum(cells) == hp: the same total `dmg` run_battle subtracts from unit.hp is
    subtracted here.

    [D4] The engaged files are PER SUBUNIT: a subunit's cells count as engaged only against THAT subunit's own contact cells."""
    if dmg <= 0:
        return
    eng_by_slot = {i: {file_key(i, c) for c in cids} for i, cids in _engaged_cells(unit, pairs).items()}
    # `any_engaged`: if NOTHING in the whole Army is in contact this tick (no pairs reference any of its
    # units at all), spread dmg over every living cell. Once ANYTHING is engaged, a subunit only
    # contributes cells if IT SPECIFICALLY has contact this tick.
    any_engaged = bool(eng_by_slot)
    cells = []   # (subunit, cell_id, troops) over the ENGAGED files
    for slot, a in enumerate(unit.units):
        eng = eng_by_slot.get(slot)
        for pid, _pos, troops in a.iter_cells():
            if troops > 0 and (not any_engaged or (eng and file_key(slot, pid) in eng)):
                cells.append((a, pid, troops))
    if not cells:                                  # fallback: spread over all living cells
        for a in unit.units:
            for pid, _pos, troops in a.iter_cells():
                if troops > 0:
                    cells.append((a, pid, troops))
    tot = sum(t for _a, _p, t in cells)
    if tot <= 0:
        return
    # [ED-MB-0041] Route through the shared spill primitive: damage beyond the engaged front's troops spills
    # onto living cells instead of vanishing while unit.hp takes it in full.
    _apply_with_spill([(a, pid, troops) for a, pid, troops in cells], dmg)
    sync_col_grid(unit)                            # refresh emergent file densities from cells

def _erode_cell_morale_from_damage(atom, cid, killed, before):
    """[ED-MB-0041 phase 1] A cell that is being cut down loses heart LOCALLY.

    Scaled by the fraction of THAT CELL destroyed, not by the absolute count: losing 20 of 100 men beside
    you is the same shock whether the body is large or small, and an absolute scale would make dense
    cells look braver purely for being dense. Bounded by the same per-phase cap the aggregate erosion
    uses, so one savage tick cannot instantly zero a cell that the cohesion pull would otherwise recover.
    """
    # getattr, not attribute access: this helper hangs off `_apply_with_spill`, the SINGLE owner of
    # casualty application, which is deliberately duck-typed — callers pass anything with cell_troops
    # (including test doubles), so `cell_morale` is not required of them.
    if not getattr(atom, 'cell_morale', None) or killed <= 0 or before <= 0:
        return
    frac = min(1.0, killed / before)
    atom.erode_cell_morale(cid, MORALE_PHASE_CAP * frac)


def distribute_casualties_cellwise(unit, dmg, cell_dmg):
    """[ED-MB-0040, Jordan directive: "the cell is the primitive ... damage is supposed to be done to
    cells ... flank/rear damage is supposed to be cellular"] Apply `dmg` to the unit's CONTACT CELLS using
    the per-cell facing-weighted shares the resolver accumulated (`cell_dmg`: {id(atom): (atom, {cell id:
    share})}), instead of `distribute_casualties`' uniform density-proportional spread over every engaged
    cell. The shares are used as RELATIVE WEIGHTS and renormalised to the caller's `dmg`, so the total is
    exactly the resolver's (post-scaled) figure and the cells==hp invariant holds regardless of any
    post-scaling upstream. Effect: a flanked/rear cell loses ~2x what a front-facing sibling in the SAME
    subunit loses, so an enveloped body is stripped shell-inward rather than thinning uniformly.
    Falls back to the aggregate spread when no cellular shares exist (e.g. contact with no live cells)."""
    if dmg <= 0:
        return
    if sum(sum(cells.values()) for _atom, cells in cell_dmg.values()) <= 0:
        return
    # (atom, cell id, weight); `_apply_with_spill` fills in passes so a cell that cannot
    # absorb its full share spills the remainder onto the still-living cells (keeps cells == hp).
    targets = []
    for atom in unit.units:   # in the army's own order, not the contacts'
        for cid, share in sorted(cell_dmg.get(id(atom), (atom, {}))[1].items()):
            if share > 0 and atom.cell_troops.get(cid, 0.0) > 0:
                targets.append((atom, cid, share))
    _apply_with_spill(targets, dmg)   # [ED-MB-0041] shared primitive
    sync_col_grid(unit)


def apply_to_subunit(unit, subunit, dmg):
    """Apply `dmg` troop-casualties to a SINGLE subunit's living cells, proportional to density,
    then refresh the unit's column grid. Used by ORDERED volley fire (build E) to CONCENTRATE
    casualties on a chosen target subunit instead of spreading them across the whole unit. The same
    `dmg` the caller removes from unit.hp for this portion is removed here from the target's cells,
    preserving the cell == hp invariant.
    [canonical: directed/aimed fire concentration -- longbow fire discipline, Crecy/Agincourt;
    mass_battle §A.7 volley targeting.]"""
    if dmg <= 0:
        return
    cells = [(pid, t) for pid, (_r, _c), t in subunit.iter_cells() if t > 0]
    tot = sum(t for _p, t in cells)
    if tot <= 0:
        return
    # [ED-MB-0041] same shared spill primitive — see distribute_casualties.
    _apply_with_spill([(subunit, pid, t) for pid, t in cells], dmg)
    sync_col_grid(unit)


def column_stamina_share(unit, engaged_cols):
    """The engaged front's stamina as a share `s` in [0, 1] (B19.12: the contact draw reads it as `rounds_d`, MBA §1.1): the
    density-weighted mean of `stamina / STAMINA_MAX` over the live file blocks whose keys are in `engaged_cols` (`file_keys`), else
    over every live block.
    1.0 (fresh) with no grid (PER_CELL off) or no live block. It was `_fatigue_sigma`'s share, read as a delta-sigma malus until the
    pool left the melee pair (`MB_STAM_SIGMA` x (s - 1)); the share is the quantity, the malus is gone.
    [historical anchor: du Picq — a tiring front loses combat effectiveness; depth that can
     rotate fresh ranks forward sustains it, a thin line that cannot rotate wears out.]"""
    grid = getattr(unit, 'col_grid', None)
    if not grid:
        return 1.0
    blocks = [b for b in grid if b.col in engaged_cols and b.alive()]
    if not blocks:
        blocks = [b for b in grid if b.alive()]
    tot = sum(b.density for b in blocks)
    if tot <= 0:
        return 1.0
    return min(max(sum((b.stamina / STAMINA_MAX) * b.density for b in blocks) / tot, 0.0), 1.0)

def column_exhausted(unit, atom=None):
    """The one reading of exhaustion off the column ledger (`_ColBlock.stamina`, the one stamina store, B19.07):
    True when the lowest stamina among the live column blocks `atom`'s live cells stand in is at 0 — or, with no
    `atom`, among all of `unit`'s live column blocks. A spent file is a spent front: the men in it have nothing
    left, whatever the files beside them hold. No grid (PER_CELL off) or no live block reads not exhausted."""
    grid = getattr(unit, 'col_grid', None)
    if not grid:
        return False
    if atom is None:
        blocks = [b for b in grid if b.alive()]
    else:
        cols = file_keys(unit, atom, [pid for pid, _pos, troops in atom.iter_cells() if troops > 0])
        blocks = [b for b in grid if b.col in cols and b.alive()]
    return bool(blocks) and min(b.stamina for b in blocks) <= 0

def _defender_depth(unit, contact_cells, atom):
    """Increment 5: representative depth (live ranks) of the defender's engaged files (charge absorption): `contact_cells` are cell
    ids of `atom`, a unit of `unit`. Deeper files absorb more of a charge's penetration."""
    grid = getattr(unit, 'col_grid', None)
    if not grid:
        return 0.0
    cols = file_keys(unit, atom, contact_cells)
    blocks = [b for b in grid if b.col in cols and b.alive()]
    if not blocks:
        return 0.0
    return sum(b.depth for b in blocks) / len(blocks)

def _drain_scale(unit, pairs):
    """{file key: the tick's drain multiple} for `unit`'s engaged files (B19.13, MBA §1.4): `exposure_d / EXPOSURE_BASE` of the
    contact each file stands in, which `resolve_melee_pair` leaves on the pair (`stamina_scale_a` / `_b`); a file in several pairs
    (a flank and a front at once) takes the mean of them, and a pair not resolved this tick carries none and reads 1."""
    sums = {}
    slots = {id(a): i for i, a in enumerate(unit.units)}
    for p in pairs:
        for atom, cells, key in (("atom_a", "a_cells", "stamina_scale_a"), ("atom_b", "b_cells", "stamina_scale_b")):
            i = slots.get(id(p.get(atom)))
            if i is not None:
                x = p.get(key, 1.0)
                for k in {file_key(i, c) for c in p.get(cells, [])}:
                    tot, n = sums.get(k, (0.0, 0))
                    sums[k] = (tot + x, n + 1)
    return {k: tot / n for k, (tot, n) in sums.items()}

#: A file next to an engaged one stands one pitch off it across the line, the file beyond two: a lateral offset under 1.5 pitches is
#: the next file whatever float drift the march left (the midpoint between the two).
ADJACENT_FILE = 1.5  # [JUSTIFIED: the midpoint between one pitch and two, the boundary of "the file next to an engaged one" on a unit-pitch lattice of bodies (CELL_RADIUS 0.5); it replaces the integer test abs(col - engaged_col) <= 1, which held only for files one apart exactly]

def update_stamina(unit, pairs, running=()):
    """Increment 3: drain stamina of engaged files (damped by depth — deeper rotates fresh ranks forward, so it tires slower), rest
    non-engaged files. Depth is the fatigue counter. B19.13: the drain is scaled by the contact's `exposure_d / EXPOSURE_BASE`
    (`_drain_scale`). A unit named in `running` (by `id`: it is chasing) gets no rest."""
    grid = getattr(unit, 'col_grid', None)
    if not grid:
        return
    eng_cells = _engaged_cells(unit, pairs)
    eng = {file_key(i, c) for i, cids in eng_cells.items() for c in cids}
    joined = len(eng) > 0
    scale = _drain_scale(unit, pairs)
    # Live cross-line positions (the column axis) of every live cell, by file, and of the engaged cells, for the rest rule below
    # (read only while battle is joined).
    lateral = {}
    eng_lateral = []
    if joined:
        for slot, a in enumerate(unit.units):
            mine = eng_cells.get(slot, ())
            for pid, (_r, c), troops in a.iter_cells():
                if troops > 0:
                    lateral.setdefault(file_key(slot, pid), []).append(c)
                if pid in mine:
                    eng_lateral.append(c)
    for b in grid:
        if not b.alive():
            continue
        if b.col in eng:
            drain = scale.get(b.col, 1.0) * MB_STAMINA_DRAIN * carry_fatigue(unit, b) / (1.0 + MB_DEPTH_ROTATE * (b.depth - 1))  # deeper -> slower drain; loaded -> faster
            b.stamina = max(0.0, b.stamina - drain)
        else:
            # Only GENUINE reserves recover: a file with no live cell beside an engaged cell across the line (truly behind the
            # fighting), and only while battle is joined. A front-line file momentarily out of this tick's contact set is NOT a
            # reserve and must not spuriously heal (which masked front fatigue). Beside = within ADJACENT_FILE pitches, on live floats.
            if joined and id(unit.units[b.col[0]]) not in running and not any(abs(c - ec) < ADJACENT_FILE for c in lateral.get(b.col, ()) for ec in eng_lateral):
                b.stamina = min(float(STAMINA_MAX), b.stamina + MB_STAMINA_REST / carry_fatigue(unit, b))
