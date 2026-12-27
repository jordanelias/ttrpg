"""modules.mass_battle.armies -- the faction -> ARMY adapter: constructs a MULTI-subunit `Army` from a list of
per-subunit spec dicts (`build_army`), with the frontage-aware deployment geometry it needs.

`modules/mass_battle/` is the reachable closure and the canon tree (`references/module_contracts.yaml`, the
`mass_battle` row's note); a season-facing order-of-battle builder (`orderofbattle.py`) needs this constructor,
and a module may not reach into `systems/` (the harness and workbench tree), so this module is its one owner
(`systems/mass_battle/sim/engine.py` re-imports every name below)."""
import math
from dataclasses import replace

from modules.mass_battle.config import BATTLEFIELD_SIZE, ROLE_SPEC, SIDE_A_START_ROW, SIDE_B_START_ROW
from modules.mass_battle.troop_types import table as _troops
from modules.mass_battle.troop_types.registry import default_role_for, role_allowed, roles_for, unit_type_for
from modules.mass_battle.hierarchy.units import Officer, Unit, Army, link_span
from modules.mass_battle.geometry import CELL_PATTERN_FN, footprint_for

__all__ = ['UNIT_CAP', 'DEPLOY_GAP', 'ENVELOP_WING_GAP', 'REFUSE_ECHELON', '_spec_span',
           '_centered_line_cols', 'build_army']

# ─── WRAPPER DUTIES (Stage-1 finish): the wrapper adapts + routes; it RESOLVES NOTHING. ─────────────
# build_* are the faction→unit ADAPTER; resolve_battle is the battle-type ROUTER. Both delegate to the
# lower layers (hierarchy.units for the data model, orchestration for the loop) — no resolution logic
# lives here. This is the P1 seam: engine.py = adapter + router + I/O, never an outcome computation.

# [ED-1090, Jordan-ruled 2026-07-02: "subunits can be as high as 11."] Videogame hard ceiling on
# simultaneously-commanded units — LIFTS the TTRPG hard cap of 3 (mass_battle_v30.md §A.5 Command
# Rating: "Sub-unit limit (max simultaneous commanded = Command; TTRPG hard cap: 3)", PP-504/ED-899 — a
# tabletop-bookkeeping limit a digital UI does not need). Command remains the span-of-control governor
# per §A.5; this is the absolute ceiling above it. Module-level (not local to build_army) so any other
# caller — notably the Army Configuration Mode UI (Stage E, workbench) — reads the single source
# instead of duplicating the literal. NOTE (flagged, not resolved): the ratified Command formula clamps
# to 1..7, so reaching 11 commanded units implies some future Command-exceeding mechanism (e.g.
# subordinate officers) — that reconciliation is queued for canon, not silently invented here.
UNIT_CAP = 11  # [canonical: mass_battle_v30.md §A.5 Command — videogame cap per ED-1090, superseding the TTRPG hard cap 3]

# ─── ARMY-LEVEL DEPLOYMENT GEOMETRY (ED-MB-0017) ──────────────────────────────
# [canonical: audit/2026-07-22-mass-battle-stress-test/pathing_deployment_diagnosis.md — multi-unit
#  deployment fix; historical geometry per the Cannae/Leuctra/triplex-acies research synthesis]
# `build_army` places units by FRONTAGE-AWARE placement: a fixed column step narrower than a battle-scale
# subunit's frontage would make units OVERLAP, land an envelopment's "wings" both on ONE side of the
# centre, and seat the refused wing level with the line. These helpers lay out a battle line centred on the
# anchor, symmetric wings for envelopment, and an echeloned-rear refused wing.
DEPLOY_GAP = 0        # [canonical: pathing_deployment_diagnosis.md §3 — lateral gap (cols) between adjacent units; units ordered to stand in line stand shoulder to shoulder (decision A, question 8)]
ENVELOP_WING_GAP = 3  # [canonical: pathing_deployment_diagnosis.md §3 / Cannae research §1 — wings sit WIDE of the centre's flanks (columns, refused slightly), clear of its frontage]
REFUSE_ECHELON = -_troops.formation('refused_flank')['posts']['right']['forward']   # B19.18: the troop file's row owns it (six rows back) [canonical: pathing_deployment_diagnosis.md §2 / Leuctra research §2 — refused wing echeloned back so it cannot reach contact when the strong wing does (depth-ratio-grounded offset in rows)]


def _spec_span(sp):
    """(cmin, cmax) column span of a spec's footprint pattern, computed PRE-construction (so deployment
    can space units by their true frontage). Resolves shape from an explicit `shape` or a `role`."""
    shape = sp.get('shape')
    if shape is None and sp.get('role') is not None and sp['role'] in ROLE_SPEC:
        shape = ROLE_SPEC[sp['role']]['shape']
    shape = shape or 'Line'
    troops, conc = sp.get('troops'), sp.get('concentration')
    w, d = sp.get('width'), sp.get('depth')                         # [ED-MB-0026] explicit frontage×depth
    _continuous = troops is not None and (conc is not None or (w is not None and d is not None))
    pat = footprint_for(shape, troops, conc, sp.get('troop_type'), width=w, depth=d) if _continuous \
        else CELL_PATTERN_FN[shape](sp.get('tier', 3))
    cs = [c for _r, c in pat]
    return (min(cs), max(cs)) if cs else (0, 0)


def _centered_line_cols(specs, anchor_col, gap=DEPLOY_GAP):
    """Deployment columns (the `starting_position` col for each spec) laying `specs` out as a battle line
    CENTRED on `anchor_col`, spaced by each subunit's own frontage + `gap` — so no two units overlap
    at any subunit count (P-1). Returns [col_i]; col_i places spec i's pattern so the block is centred.

    [ED-MB-0017] The block is FIT to the battlefield so it can never place
    a cell off-board (which Unit.__post_init__ rejects with a hard ValueError). A block that fits is
    left exactly centred (a no-op for every normal army — the presets and the ≤11-subunit test cases);
    an over-wide block (an army wider than the 50-cell field even at gap 0) is first re-tried at gap 0,
    then, if still too wide, LINEARLY COMPRESSED to fit — units then abut/overlap rather than
    CRASHING. Degrade, don't crash."""
    spans = [_spec_span(s) for s in specs]

    def _place(g):
        # `anchor_col` is a continuous position on the axis where cell i spans [i, i + 1): the field's centre is BATTLEFIELD_SIZE / 2 (the
        # middle of cell 193 on the 387 field). The line covers [x, x + total), and its nominal first column is x rounded ONCE, half up, so
        # an odd-width line is exactly centred, an even-width one sits half a cell to the same side every time, and the units keep the
        # gap between them (rounding each unit's start on its own moved a unit one cell where `x` fell on a half and `w + g` was odd).
        widths = [cmax - cmin + 1 for cmin, cmax in spans]
        total = sum(widths) + g * (len(specs) - 1)
        x = math.floor(anchor_col - total / 2.0 + 0.5)
        cols = []
        for (cmin, _cmax), w in zip(spans, widths):
            cols.append(x - cmin)
            x += w + g
        return cols

    lo_bound, hi_bound = 1, BATTLEFIELD_SIZE - 2          # keep a 1-cell margin inside [0, BATTLEFIELD_SIZE - 1]
    cols = _place(gap)
    lo = min(c + s[0] for c, s in zip(cols, spans))
    hi = max(c + s[1] for c, s in zip(cols, spans))
    if lo < lo_bound or hi > hi_bound:                   # overflows the field
        cols = _place(0)                                 # first: close the gaps
        lo = min(c + s[0] for c, s in zip(cols, spans))
        hi = max(c + s[1] for c, s in zip(cols, spans))
        if hi > lo and (hi - lo) > (hi_bound - lo_bound):  # genuinely wider than the field -> compress
            scale = (hi_bound - lo_bound) / float(hi - lo)
            cols = [int(round(lo_bound + (c - lo) * scale)) for c in cols]
        else:                                            # fits after gap-0 -> just translate on-board
            shift = (lo_bound - lo) if lo < lo_bound else (hi_bound - hi)
            cols = [c + shift for c in cols]
    # Final per-subunit clamp: every subunit's own cells must land on-board even when the army is wider
    # than the field can hold at all (11 large blocks) -- clamp its start so [col+cmin, col+cmax] ⊆
    # [0, FIELD-1]. For a fitting army this is a no-op; for an impossible one units pile up/overlap at
    # the edge (no worse than the pre-fix overlap) instead of raising an off-board ValueError.
    cols = [max(-s[0], min(BATTLEFIELD_SIZE - 1 - s[1], c)) for c, s in zip(cols, spans)]
    return cols



def _resolve_allies(subs):
    """[B20.20] An order on `ally_at:D` names a sibling by its unit name (`Order.ally`): point each at that unit (`waypoint_ref`), here, where the units exist. ValueError
    for an ally that is no sibling's name, is named by two units, or is the unit's own. The order is copied (`replace`), not set in place: the caller's `Order` may be shared with
    another build. A unit with no ally order is untouched."""
    named = [sub.name for sub in subs if sub.name is not None]
    for sub in subs:
        if not any(o.ally is not None for o in sub.orders):
            continue
        out = []
        for o in sub.orders:
            if o.ally is not None:
                if o.ally not in named:
                    raise ValueError(f"build_army: unit {sub.name!r}'s order {o.trigger!r} names ally {o.ally!r}, which is no unit of this army (known: {sorted(named)})")
                if named.count(o.ally) > 1:
                    raise ValueError(f"build_army: unit {sub.name!r}'s order {o.trigger!r} names ally {o.ally!r}, which two units of this army are called")
                ally = next(x for x in subs if x.name == o.ally)
                if ally is sub:
                    raise ValueError(f"build_army: unit {sub.name!r}'s order {o.trigger!r} names itself as its ally")
                o = replace(o, waypoint_ref=ally)
            out.append(o)
        sub.orders = tuple(out)


def build_army(specs, name, faction, *, power=4, command=4, discipline=5, morale=6,  # [canonical: sim_mb_06_v9_historical_spec.md — T3 baseline P4/C4/D5/M6 defaults, same as build_unit]
               morale_start=None, dr=1, stance='balanced', speed='Standard', anchor_col=25,
               officers=(), commander=None, commander_post=None):
    """Faction→ARMY adapter: construct a MULTI-subunit Army from a list of per-subunit spec dicts.
    `gauge_mb.make_mixed_unit` already proves the data model supports independently-placed/typed/tasked
    units, but that constructor is gauge-harness-local; this is the public, workbench-facing
    equivalent (mirrors its spec-dict-list shape). `build_unit` (single-subunit) is untouched.

    specs: list of dicts, one per subunit. Each may set shape (required UNLESS role is given — see
    below), tier (default 3), troop_type (default 'infantry'), unit_type (default 'melee'),
    starting_position (default: staggered down the battlefield from this faction's start row — mirrors
    make_mixed_unit's own deployment-layout convenience default; CALIBRATED, not historically cited,
    see sim_verification_ledger.json), stance, instructions, troops, concentration, and per-subunit
    power/discipline/morale/morale_start/dr overrides. A per-unit `stamina` / `stamina_max` key is refused
    (ValueError naming `entry_stamina`): the column ledger is the one stamina store.

    A canonical troop type (TROOP_TYPE_STATS) draws its §B.2 Power/Discipline/Morale presets via
    Unit.of_type unless the spec overrides them; a non-canonical type (e.g. bare 'infantry')
    inherits the parent Army's fallbacks below — same behavior as build_unit/make_mixed_unit.

    troops/concentration ARE forwarded here, so a caller-supplied density is not dropped.

    Each subunit's advance_dir is set from faction (matching build_unit's convention): a subunit placed wide
    via starting_position (the whole point of exposing placement here) must still advance toward the enemy on
    its own side's correct axis on the legacy (non-FIELD_MOVEMENT) path.

    [Stage D, ED-907 L3] `role` WIRES the previously-inert Unit.role: a spec may set `role` (one of
    ROLE_SPEC's keys, e.g. 'ShieldWall'/'Skirmish'/'Shock') instead of `shape`, gated by
    troop_types.registry.role_allowed(troop_type, role) — a role not in that troop type's menu
    (TROOP_TYPE_ROLES) raises ValueError at construction time (fails loud, matching the Order trigger
    validation precedent) rather than silently building an incoherent army. When role is given and
    `shape`/`instructions` are NOT also explicitly set in the spec, both default from ROLE_SPEC[role]
    ('the FM position->role model': a role names a typical shape + instruction package). An explicit
    shape/instructions in the spec always wins over the role's defaults. role is also stored on the
    resulting Unit. role defaults to None: a spec that never set it is byte-exact.

    [ED-1095, Jordan-ruled 2026-07-02] A spec with troop_type='mounted_archers' and NO explicit role
    AND no explicit shape/instructions implicitly defaults role to 'Kite' (kiting/stand-off posture
    instead of closing to melee). An explicit
    shape, explicit instructions, or explicit role in the spec always wins over this implicit default
    (same precedence as the role->shape/instructions defaulting above). build_unit intentionally does
    NOT get this same treatment -- its shape parameter is a required positional with no default, so
    there is no "unspecified shape" case there to fill (see its own docstring).
    [canonical: gauge_mb.make_mixed_unit — the spec-dict-list shape this mirrors; config.py
    TROOP_TYPE_ROLES/ROLE_SPEC — the role->shape/instructions menu this wires]

    officers: [A3, ED-MB-0067 Part A / ED-MB-0073] Default () — a spec that omits 'officer' counts as a
    direct report, so `direct == len(specs)` below. When given, a list of Officer specs (dicts,
    e.g. {'name': 'Aulus', 'command': 5}, or {'name':..., 'record': <CommandRecord>} for the span value of
    its score, `units.command_span`) or Officer instances. A subunit spec may then carry an 'officer': NAME
    key naming which officer commands it (omitted = a direct report to the general, same as today).
    This is ED-1090's own queued reconciliation: Command clamps 1..7, so fielding more than Command
    (up to the hard ceiling UNIT_CAP=11) "implies a future Command-exceeding mechanism (e.g.
    subordinate officers/lieutenancy)" — verbatim, `registers/editorial_ledger.jsonl`'s ED-1090 row.
    A3's OWN text is precise about what changes and what does not: "the general's cap... counts the
    officers he commands rather than every sub-unit" — UNIT_CAP itself is NOT dropped, only what
    it counts changes, from raw units to (officers actually used + un-officered direct units).
    C5 (Part C, ruled 2026-09-25) separately ladders each officer's OWN span, and the general's
    direct-reports count, against Command — "one ladder... at every echelon, including the new
    officer post."

    Validation: `general_direct` (officers actually referenced + un-officered units) is computed UNIFORMLY
    and always checked against UNIT_CAP (so it counts officers instead of raw units, exactly as A3's text
    says, in BOTH the empty- and non-empty-officers case), and against the general's own (clamped) Command ONLY
    when officers are actually used — enforcing the Command ladder unconditionally would raise on existing
    single-tier armies built with more direct units than their Command (several exist in this package's own
    tests/gauges). An idle officer contributes to neither `counts` nor the general's Command check.

    commander, commander_post: [27A-3, B19.04] Default None. The army's commander as a typed record and the name of the unit he
    rides with; stored on the Army and read by nothing here (the obedience draw, 27A-4, reads them). A spec's 'officer_record'
    and 'name' (the unit the post names) are forwarded to its Unit the same way."""
    # [ED-1090] UNIT_CAP is module-level (see its definition above build_unit) so other callers
    # (Army Configuration Mode's UI) read the single source rather than duplicating the literal.
    # isinstance(o, Officer) would be the direct check, but several tests in this package reload
    # hierarchy.units (importlib.reload) to pick up an env-var-gated flag -- which rebinds Officer to a NEW class
    # object, so an instance built from the pre-reload class fails isinstance against the post-reload one in the
    # same worker process. Checking for `dict` instead is reload-safe: dict's identity never changes, and
    # everything this parameter accepts is either a mapping (build one) or already Officer-shaped (pass through).
    officer_objs = tuple(Officer(**o) if isinstance(o, dict) else o for o in officers)
    # [A3, ED-MB-0067 Part A / ED-MB-0073] Eager, fail-loud validation, matching this file's own
    # existing UNIT_CAP-raise convention rather than silently truncating or ignoring an
    # over-assigned officer. Runs UNCONDITIONALLY (not only when officers is non-empty, F6's fix): a
    # spec referencing an officer that does not exist is a caller mistake regardless of whether any
    # OTHER officer was supplied.
    by_name = {}
    for o in officer_objs:
        if o.name in by_name:
            raise ValueError(f"build_army: duplicate officer name {o.name!r}")
        by_name[o.name] = o
    counts = {}
    direct = 0
    for sp in specs:
        oname = sp.get('officer')
        if oname is None:
            direct += 1
            continue
        if oname not in by_name:
            raise ValueError(f"build_army: subunit officer {oname!r} is not in officers "
                              f"(known: {sorted(by_name)})")
        counts[oname] = counts.get(oname, 0) + 1
    for oname, n in counts.items():
        cap = by_name[oname].command   # the officer's span (`Officer.command`: `link_span` of its record)
        if n > cap:
            raise ValueError(f"build_army: officer {oname!r} commands {n} units, exceeding "
                              f"their own Command {cap} (C5, ED-MB-0067 Part C: max commanded "
                              f"= Command at every echelon)")
    # general_direct == len(specs) whenever no spec sets 'officer' (every existing caller) --
    # byte-exact continuation of ED-1090's own flat check in that case.
    general_direct = len(counts) + direct
    if general_direct > UNIT_CAP:
        raise ValueError(f"build_army: {general_direct} direct reports "
                          f"({len(counts)} officers + {direct} un-officered units) exceeds the "
                          f"videogame cap of {UNIT_CAP} (ED-1090; mass_battle_v30.md §A.5)")
    if officer_objs:
        clamped_command = link_span(commander, command)   # the commander's span (27A-5)
        if general_direct > clamped_command:
            raise ValueError(f"build_army: general commands {general_direct} direct reports "
                              f"({len(counts)} officers + {direct} un-officered units), exceeding "
                              f"their own Command {clamped_command} (C5, ED-MB-0067 Part C: max "
                              f"commanded = Command at every echelon)")
    advance_dir = -1 if faction == 'A' else 1
    start_row = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    # [ED-MB-0017] Frontage-aware, anchor-centred battle line: space units by their own frontage so
    # they never overlap (fixes P-1, the `15 + i*4` fixed-step overlap). A spec's explicit
    # `starting_position` always wins (envelopment/refused-flank presets and callers doing bespoke
    # placement); only specs that omit it get an auto column here.
    _auto_cols = _centered_line_cols(specs, anchor_col)
    subs = []
    for i, sp in enumerate(specs):
        sp = dict(sp)
        pos = sp.pop('starting_position', (start_row, _auto_cols[i]))
        tt = sp.pop('troop_type', 'infantry')
        role = sp.pop('role', None)
        # [ED-1095, Jordan-ruled 2026-07-02: "mounted archers shouldn't be closing in on the enemy--
        # they should be flying by and taking advantage of their range advantage with their bows."]
        # A spec of a type whose troop-file row names a `default_role` (`mounted_archers`: Kite) with NO explicit role AND
        # no explicit shape/instructions takes that role (kiting/stand-off posture) instead of silently closing to melee like any other
        # troop type. Checked BEFORE 'shape'/'instructions' are popped below so an explicit caller
        # choice of either is detected and always wins (matches every other precedence rule in this
        # function: explicit beats default). Mirrors the existing role->shape/instructions defaulting
        # immediately below, just with an implicit role instead of a caller-supplied one.
        if role is None and default_role_for(tt) is not None and 'shape' not in sp and 'instructions' not in sp:
            role = default_role_for(tt)   # [B17.11] the troop file's `default_role` column (`Kite` for `mounted_archers`)
        if role is not None and not role_allowed(tt, role):
            raise ValueError(f"role {role!r} not allowed for troop_type {tt!r} "
                              f"(allowed: {roles_for(tt)})")
        role_spec = ROLE_SPEC.get(role) if role is not None else None
        shape = sp.pop('shape', None)
        if shape is None:
            if role_spec is None:
                raise ValueError("build_army spec needs 'shape' or a 'role' present in ROLE_SPEC")
            shape = role_spec['shape']
        tier = sp.pop('tier', 3)
        instructions = sp.pop('instructions', None)
        if instructions is None:
            instructions = role_spec['instructions'] if role_spec is not None else ()
        # [movement audit gate 2, ED-MB-0001] unit_type derives from tt's assigned weapon
        # (unit_type_for/the troop file's `primary` arm) rather than a hardcoded 'melee' -- an explicit spec value
        # still always wins. See build_unit's docstring for the byte-exact-preservation argument
        # (unmapped troop types, including the 'infantry' default, still resolve to 'melee').
        #
        # `sp.pop('unit_type', unit_type_for(tt))` only derives when the 'unit_type' KEY is absent; an explicit
        # `{'unit_type': None, ...}` (the None sentinel build_unit's own signature uses to mean "derive it") is
        # matched to build_unit's `if unit_type is None: unit_type = unit_type_for(troop_type)`, so both
        # constructors treat None the same way.
        spec_unit_type = sp.pop('unit_type', None)
        kw = dict(unit_type=spec_unit_type if spec_unit_type is not None else unit_type_for(tt),
                  _stance_explicit='stance' in sp,   # [MB-04] evaluated before the pop on the next line
                  stance=sp.pop('stance', stance),
                  instructions=tuple(instructions), advance_dir=advance_dir, role=role)
        for k in ('stamina', 'stamina_max'):
            if k in sp:
                raise ValueError(f"build_army spec key {k!r} is refused: stamina is the column ledger "
                                 f"(`_ColBlock.stamina`), one store; a field is entered tired by `entry_stamina`")
        for k in ('power', 'discipline', 'morale', 'morale_start', 'dr',
                  'volleys',  # [A6, ED-MB-0067 Part A -- F4] was missing from this tuple entirely,
                  # so an explicit per-spec override silently vanished (sp.pop never ran, kw never
                  # got the key) -- see this loop's own note below for the seed-when-absent half.
                  'troops', 'concentration', 'orders',
                  'target_condition',  # [ED-IN-0306] was missing from this tuple, so a spec's targeting preference silently vanished (the 'volleys' omission above, again); a Unit field since class-B targeting
                  'width', 'depth', 'distribution',  # [ED-MB-0025/0026] explicit grid + density gradient
                  'name',  # [27A-4, B19.05] the unit's row name, which `commander_post` names (the obedience draw measures the commander's distance from it)
                  'officer', 'officer_record'):  # [27A-3, B19.04: `officer_record`, the typed record of the officer; `officer` stays the NAME `officers=` counts] [A3, ED-MB-0067 Part A / ED-MB-0073] already validated above this loop;
                  # forwarded the same generic way as every other per-subunit override in this tuple.
            if k in sp:
                kw[k] = sp.pop(k)
        # [DG-4, ED-MB-0002, 2026-07-04 ruling: "Morale is blend of per-subunit as well as whole
        # unit."] Default every subunit to its OWN real starting morale (unless the spec already overrode it above)
        # instead of leaving it at the Unit dataclass default of None. A None morale falls through to the shared
        # parent Army.morale, so for a composed army
        # every subunit's own §A.4 casualty-fraction trigger would independently write to the SAME shared pool,
        # double-eroding it (RC-1(b)). Giving each subunit its own copy closes that double-count by construction.
        # The "whole unit" half of the blend emerges from Army.agg_morale()/derive_rout() (a troop-weighted aggregate
        # of units' own eff_morale) and cascade_morale_hit() (army-wide contagion). An explicit None-check (not
        # `setdefault`): a spec that sets `'morale': None` would otherwise pop that None into kw above and defeat this.
        if kw.get('morale') is None:
            kw['morale'] = morale
        if kw.get('morale_start') is None:
            kw['morale_start'] = kw['morale'] if morale_start is None else morale_start
        # [A6, ED-MB-0067 Part A, F4] `volleys` is forwarded per subunit, seeded for unit_type=='ranged' (the exact
        # gate volley_phase.fire() checks before reading eff_volleys): a ranged subunit left at Unit.volleys=None
        # would inherit the ONE shared parent Army pool, which multi.between_turn_recovery's per-subunit resupply_volleys
        # would resupply once per sibling per turn, with its drain not isolated from its siblings'. Same fix shape as
        # the morale defaulting immediately above (DG-4); a melee subunit's ammo count is never read for combat, so
        # only the SHOOTER's own pool is isolated.
        if kw.get('volleys') is None and (kw['unit_type'] == 'ranged' or _troops.missile_reach([tt])):
            kw['volleys'] = _troops.volleys_of(tt)   # [B19.21] the stock of its missile arm, in hand or not
        subs.append(Unit.of_type(tt, shape, tier, pos, **kw))
    _resolve_allies(subs)
    return Army(name=name, faction=faction, power=power, command=command,
                discipline=discipline, discipline_start=discipline,
                morale=morale, morale_start=(morale if morale_start is None else morale_start),
                units=subs, dr=dr, stance=stance, speed=speed, officers=officer_objs,
                commander=commander, commander_post=commander_post)


