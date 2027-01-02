"""`run_battle` -- one engagement turn (up to 3 phases = 18 ticks).

ED-1043 (the mass-battle god-file split): CP-T04-03's stop test (`unit_conceded`) lives in this function.
`orchestration` re-exports it (`from modules.mass_battle.battle_loop import run_battle`), so every caller and
every `orchestration.run_battle` name resolves there. Nothing imports this module directly: it needs
`orchestration` loaded, which loads it."""
import math

from engine.dice_engine import fmath
from modules.mass_battle.config import STANCE_SPEED_MOD
from modules.mass_battle.core.state import judge_breaks
from modules.mass_battle.geometry import CELL_RADIUS, TIE, nearest_point
from modules.mass_battle.hierarchy.units import march_pace, unit_conceded
from modules.mass_battle.percell import carry_fatigue, file_keys
from modules.mass_battle.troop_types.registry import reach_for
from modules.mass_battle.troop_types.table import carry_factors_of


def _clash_drain():
    """One clash's stamina drain of a front column, the one name the chase reads (`fatigue.clash_drain`, B31's; until it lands, the config's
    `MB_STAMINA_DRAIN`, "front-column stamina lost per clash it fights": the same quantity [ASSUMPTION: basis, that comment]). B31 re-points THIS line."""
    from modules.mass_battle.orchestration import MB_STAMINA_DRAIN
    return MB_STAMINA_DRAIN


def _run(unit_a, unit_b, t):
    """THE BROKEN RUN, once a tick, both sides read before either moves. Each man of a broken unit makes for the nearest free ground away from the enemy: straight to
    his own rear, else the least turn from it that no body bars. His fellows run too and bar nobody, unless one of them has nowhere to go. One who touches an
    enemy and has nowhere to go is TAKEN: he leaves the field at once, a prisoner (cut down, where every enemy who touches him takes none). His own side never bars him: he slips back between their files (`units._meet`)."""
    from modules.mass_battle.orchestration import attribute_hp_loss, sync_col_grid, trace_event
    fates = []
    for army, foe in ((unit_a, unit_b), (unit_b, unit_a)):
        for u in army.units:
            if not (u.routed and u.present):
                continue
            pace = flight_pace(u)
            if not hasattr(u, '_node_pos'):
                u.want(-u.advance_dir * pace, 0)
                continue
            foes = [p for x in foe.units if x.present and not x.routed for p in x.cells_float()]
            takers = [p for x in foe.units if x.present and not x.routed and x.captured is None for p in x.cells_float()]
            bodies = [p for x in foe.units if x.present for p in x.cells_float()]
            ways, taken = _ways_out(u, pace, foes, bodies)
            fates.append((army, u, ways, taken, {c for c in taken if not _touched(u.cell_positions()[c], takers)}))
    for army, u, ways, taken, spared_none in fates:
        u.want_cells({c: w for c, w in ways.items() if c not in taken})
        if taken:
            men, before = sum(u.cell_troops.get(c, 0.0) for c in taken), army.hp
            alive = sum(u.cell_troops.get(c, 0.0) for c in taken if c not in spared_none)
            for c in taken:
                u.cell_troops[c] = 0.0
                u._node_pos.pop(c, None)
            u.taken |= taken
            army.hp = max(0, army.hp - men)
            attribute_hp_loss(army, before, army.hp, 'pursuit', t=t)
            u.pursuit_lost += men
            u.captured_men += alive   # none from an enemy ordered to take no prisoners (`Unit.captured`): he cuts them down
            u._captured_seen = getattr(u, '_captured_seen', 0.0) + men   # settled here: `captured_exits` draws no share of them
            trace_event('taken', t=t, side=army.faction, unit=getattr(u, 'name', '?'), men=men)
            sync_col_grid(army)
            army.recalc_size()


def _ways_out(u, pace, foes, bodies):
    """`(step of each cell, the cells taken)` for the broken unit `u`: `_run`'s rule for one unit, from where everyone stands."""
    pos, D = u.cell_positions(), 2.0 * CELL_RADIUS
    mid, stuck, ways, taken = u.centroid(), set(), {}, set()

    aim = {}   # {cell: his ways out, best first}: read off the enemy alone, so once

    def ways_of(c):
        (r, k) = pos[c]
        e = min(((r - f[0], k - f[1]) for f in foes), key=lambda q: q[0] * q[0] + q[1] * q[1], default=None)
        tries = []
        for turn in range(5):                                             # eighths of a circle off the straight way back
            for a in ((turn, -turn) if 0 < turn < 4 else (turn,)):
                x, y = -u.advance_dir * fmath.cos(a * math.pi / 4), fmath.sin(a * math.pi / 4)
                off = 0.0 if e is None else x * e[0] + y * e[1]
                if off >= -TIE:
                    # [canonical: epsilon: float noise is no preference between two ways]
                    tries.append((turn, -round(off, 6), -round(x * (r - mid[0]) + y * (k - mid[1]), 6), x, y))
        return sorted(tries)

    def way(c):
        (r, k) = pos[c]
        near = [(b[0] - r, b[1] - k) for b in (*bodies, *(pos[x] for x in stuck if x != c)) if abs(b[0] - r) < D + pace and abs(b[1] - k) < D + pace]
        if c not in aim:
            aim[c] = ways_of(c)
        for _t, _o, _m, x, y in aim[c]:
            for step in ((pace, D) if pace > D else (pace,)):             # no room for a horse's whole pace: one man's width the same way
                along = [(dr * x + dk * y, abs(dr * y - dk * x), fmath.hypot(dr - step * x, dk - step * y)) for dr, dk in near]
                if all(f <= TIE or (end >= D - TIE and (f >= step or aside >= D - TIE)) for f, aside, end in along):
                    return step * x, step * y
        return None

    grown = True
    while grown:                                                          # a man with nowhere to go bars those behind him
        grown = False
        for c in pos:
            if c not in stuck:
                ways[c] = way(c)
                if ways[c] is None:
                    stuck.add(c)
                    grown = True
    for c in stuck:
        ways[c] = (0.0, 0.0)
        if _touched(pos[c], foes):
            taken.add(c)
    return ways, taken


_TOUCH = 0.1   # [JUSTIFIED: an assumption, fitted to nothing: a tenth of a pitch; two enemies no further apart than this touch]


def _touched(at, foes):
    return any(fmath.hypot(at[0] - f[0], at[1] - f[1]) <= 2.0 * CELL_RADIUS + _TOUCH for f in foes)


def flight_pace(runner):
    """A beaten man's pace: the hurried one (`STANCE_SPEED_MOD`), shortened by the armour he runs in; the arms he throws away."""
    return (march_pace(runner) + STANCE_SPEED_MOD['aggressive']) * carry_factors_of(runner.troop_type, 'armour')[1]


def chase_pace(chaser):
    """A chaser's pace: hurried while a file of his has strength left (`chase_step` reads it), the march after, and what he carries shortens it."""
    return (march_pace(chaser) + (STANCE_SPEED_MOD['aggressive'] if getattr(chaser, '_has_wind', True) else 0)) * carry_factors_of(chaser.troop_type, chaser.in_hand)[1]


def _follows(chaser, runner):
    """Whether there is still a fleeing enemy for `chaser` to follow (`ED-MB-0170`): the runner is still routed, still has men, is still on the field
    and is no faster than its chaser, or is within his reach still; and the chaser stands and has not been called back."""
    if chaser.called_back or chaser.routed or chaser.disordered or not runner.routed or runner.cur_troops <= 0:
        return False
    if flight_pace(runner) > chase_pace(chaser) and not all(_reach(chaser, runner)[1:]):
        return False
    from modules.mass_battle.orchestration import BATTLEFIELD_SIZE
    row, col = runner.centroid()
    return 0 <= row < BATTLEFIELD_SIZE and 0 <= col < BATTLEFIELD_SIZE


def _follows_still(now, atom):
    return id(atom) in now and _follows(atom, now[id(atom)][1])


def _chasing_now(chasing):
    """`{id(chaser): entry}` for the chases that still have a runner to follow: those units are out of the fight."""
    return {id(e[0]): e for e in chasing.values() if _follows(e[0], e[1])}


def _files_of(army, atom):
    """The living column blocks of `atom`'s men."""
    keys = file_keys(army, atom, atom.cell_ids())
    return [b for b in (getattr(army, 'col_grid', None) or ()) if b.alive() and b.col in keys]


def _nearest_runner(atom, foe):
    """The unit of the broken army `foe` that `atom` can follow and is nearest it, or None."""
    mine = atom.centroid()
    return min((x for x in foe.units if _follows(atom, x)), key=lambda x: min(fmath.hypot(p[0] - mine[0], p[1] - mine[1]) for p in x.cells_float()), default=None)


def _reach(atom, runner):
    """`(the nearest pair, atom's cells, the runner's)`: the living men of the two in reach of one another. The pair is `(distance, atom's place, the runner's)`, None where either has nobody."""
    pos, his = ({c: p for c, p in u.cell_positions().items() if u.cell_troops.get(c, 0.0) > 0} for u in (atom, runner))
    gaps = [(fmath.hypot(q[0] - p[0], q[1] - p[1]), c, d) for c, p in pos.items() for d, q in his.items()]
    if not gaps:
        return None, [], []
    least, far = min(gaps), 2.0 * CELL_RADIUS + max(_TOUCH, reach_for(atom.troop_type, atom.in_hand))
    near = [(c, d) for g, c, d in gaps if g <= far]
    return (least[0], pos[least[1]], his[least[2]]), sorted({c for c, _d in near}), sorted({d for _c, d in near})


def _close_on(atom, runner):
    """`atom` asks to go straight at the nearest of `runner`'s men, its own pace and no further than touching him, with what he can run in a tick added, so that one at
    a runner's back stays there. Returns the cells in reach of one another before anyone moves, `(its own, the runner's)`."""
    nearest, mine, his = _reach(atom, runner)
    if nearest is not None and nearest[0] > 0:
        gap, p, q = nearest
        step = min(chase_pace(atom), max(0.0, gap - 2.0 * CELL_RADIUS) + flight_pace(runner))
        atom.want(step * (q[0] - p[0]) / gap, step * (q[1] - p[1]) / gap)
    return mine, his


def _stands_to_strike(atom):
    """Whether a unit strikes the runners within its reach: it stands, in order, and has not been told to leave them be."""
    return atom.present and not atom.routed and not atom.disordered and not atom.called_back


def _in_reach(atom, runner):
    """`(atom's cells, the runner's)` in reach of one another (`_reach`), the far-off told at a glance."""
    a, b = atom.cells(), runner.cells()
    far = 2.0 * CELL_RADIUS + max(_TOUCH, reach_for(atom.troop_type, atom.in_hand))
    if not a or not b or any(min(p[i] for p in a) - max(q[i] for q in b) > far or min(q[i] for q in b) - max(p[i] for p in a) > far for i in (0, 1)):
        return [], []
    return _reach(atom, runner)[1:]


def _at_the_runners(unit_a, unit_b, t, rearguard):
    """`[(striker, struck unit, its army, men felled)]`: what each unit that stands fells this tick of the broken men within its reach: a chaser's blow (`pursuit_damage`) from men who
    keep their place, each at one enemy, and none from a man with a standing enemy on him. Read off where all stand, so two that broke together strike nothing. Who has a clear way to his rear is
    out of reach in a tick or two; who has the enemy round him is not."""
    from modules.mass_battle.orchestration import pursuit_damage
    blows = []
    for me, foe in ((unit_a, unit_b), (unit_b, unit_a)):
        broke = [u for u in foe.units if u.routed and u.present]
        for atom in me.units if broke else ():
            busy = set() if foe.routed else set(atom.halted_cells)
            for runner in broke if _stands_to_strike(atom) else ():
                mine, his = _in_reach(atom, runner)
                mine = [c for c in mine if c not in busy and not atom.cell_broken(c)]
                busy.update(mine)
                if mine:
                    blows.append((atom, runner, foe, pursuit_damage(me, atom, foe, tick=t, target=runner, touching=(mine, his), rearguard=rearguard)))
    return blows


def _fell_runners(foe, broken, dmg, t, striker):
    """`striker` cuts down `dmg` men of `broken`, a running unit of `foe`, or as many as it has left."""
    from modules.mass_battle.orchestration import apply_to_subunit, attribute_hp_loss
    hp_before, before = foe.hp, broken.cur_troops
    apply_to_subunit(foe, broken, dmg)
    felled = max(0.0, before - broken.cur_troops)
    foe.hp = max(0, foe.hp - felled)
    attribute_hp_loss(foe, hp_before, foe.hp, 'pursuit', t=t)
    foe.recalc_size()
    broken.pursuit_lost += felled
    if felled > 0 and striker not in broken.felled_by:
        broken.felled_by += (striker,)


def chase_step(unit_a, unit_b, t, chasing, rearguard=False):
    """THE CHASE INSIDE A BOUT (B19.59, 26_MASS_BATTLE_rout_pursuit_and_giving_ground section 3), once per tick before `assign_targets`, `stand.arm` on only.
    A unit whose last target (`target_atom`) has routed while its army stands decides what it does about the runners:
      - ordered `enemy_broken: pursue`, or no order and `may_pursue`: it pursues, no draw;
      - no order and foot: it holds, no draw (its next target is the next tick's pick, the routed enemy being dropped from it);
      - ordered `enemy_broken: hold`: one Discipline draw against obstacle 1 on the one sampler, graded by `degree_from_net`, keyed on the field's key,
        bout, tick, army, unit slot and purpose `chase` (A-30), traced: Success or better holds and takes its next target, Partial holds but costs
        it a tick (`target_delay_ticks`), Failure pursues.
    A CHASE IS A REAL MOVE (`ED-MB-0170`). Every tick a broken unit flees one tick's march (`_run`), chased or not. Its chaser strikes the runners its men can
    reach (`pursuit_damage`; the men come off the runner's army and cells and are counted in its `pursuit_lost`), then closes on the nearest of them at its own
    pace (`chase_pace`), and each file it brings tires by one clash. Whoever else stands strikes the runners within his reach (`_at_the_runners`). It ends when there is nobody left to follow (`_follows`: rallied, no men left, off the field, or faster
    than the chaser), or when the chaser is called back by its commander (`Unit.called_back`); the chaser then picks its
    next target. A unit never stands over a body it is not chasing. `chasing` keeps every chase of the bout, `(id(chaser), id(runner))` ->
    `[chaser, runner, ticks chased, side, slot]`: `run_battle` keeps a unit that is chasing out of every contact.
    Once an army has broken (`rout_exits`) every unit of it runs, so a chaser with no runner of its own takes the nearest; `rearguard`: it withdrew in order."""
    from modules.mass_battle.orchestration import (
        STAND, Degree, _draw, rngsource, pool_of, roll_net_continuous, degree_from_net, degree_label, may_pursue, pursuit_damage,
        chase_order, trace_event)
    if STAND['arm'] != 'on':
        return
    bout = getattr(unit_a, '_bout', 0)
    followed = set()   # who chases this tick: his blow is the chaser's
    now, standing = _chasing_now(chasing), _at_the_runners(unit_a, unit_b, t, rearguard)
    for side, me, foe in (('A', unit_a, unit_b), ('B', unit_b, unit_a)):
        for slot, atom in enumerate(me.units):
            if atom.routed or atom.disordered or getattr(atom, '_held_back', None) == bout:
                continue
            files = _files_of(me, atom)
            atom._has_wind = not files or any(b.stamina > 0 for b in files)
            entry = now.get(id(atom)) if _follows_still(now, atom) else None
            if entry is None:
                broken = _nearest_runner(atom, foe) if foe.routed else atom.target_atom
                if broken is None or not broken.routed or not _follows(atom, broken):
                    continue
                order = chase_order(atom)
                if order is None:
                    goes = may_pursue(atom)
                elif order == 'pursue':
                    goes = True
                else:
                    key = _draw.H2(rngsource.get().key, f"chase|{bout}|{t}|{me.faction}|{me.name}|{slot}")
                    net = roll_net_continuous(pool_of(atom.eff_discipline, 0.0, 0.0, 1), rng=_draw.seeded(key))
                    trace_event('draw', tick=t, side=me.faction, unit=getattr(atom, 'name', '?'), kind='chase', band=degree_label(net, 1))
                    band = degree_from_net(net, 1)
                    if band is Degree.PARTIAL:
                        atom.target_delay_ticks = max(atom.target_delay_ticks, 1)
                    goes = band is Degree.FAILURE
                if not goes:
                    if foe.routed and order is not None:
                        atom._held_back = bout   # the whole army runs and it was asked once: it stays in hand
                    continue
                entry = chasing.setdefault((id(atom), id(broken)), [atom, broken, 0, side, slot])
            entry[2] += 1
            followed.add(id(atom))
            for b in files:
                b.stamina = max(0.0, b.stamina - _clash_drain() * carry_fatigue(me, b))
            touching = _close_on(atom, entry[1])
            dmg = pursuit_damage(me, atom, foe, tick=t, target=entry[1], touching=touching, rearguard=rearguard) if all(touching) else 0.0
            if dmg > 0:
                _fell_runners(foe, entry[1], dmg, t, atom)
    for atom, broken, foe, dmg in standing:
        if dmg > 0 and id(atom) not in followed:
            _fell_runners(foe, broken, dmg, t, atom)
    _run(unit_a, unit_b, t)


def _face_point(atom, foes, at):
    """The point a unit is ordered to turn its front toward: the enemy LINE it is up against, not one unit in it. Each of its cells finds the nearest
    standing enemy; the mean of those bearings, laid off from the unit's own centroid. An order that names one enemy unit names the line.
    A unit not yet fighting looks to the enemies who are free to strike it, if any are, before those its friends hold already.
    `at` is where every unit's cells stand, read once for all."""
    ordered = atom.order_target_idx is not None or atom.target_condition not in (None, 'nearest')
    standing = [atom.target_atom] if ordered else [x for x in foes if x.present and not x.routed]
    free = [] if atom.halted_cells else [x for x in standing if not x.halted_cells]
    line = [p for x in free or standing for p in at[id(x)]] or at[id(atom.target_atom)]
    mine, (r, c) = at[id(atom)], atom.centroid()
    near = [nearest_point(p, line) for p in mine]
    return (r + sum(q[0] - p[0] for p, q in zip(mine, near)) / len(mine), c + sum(q[1] - p[1] for p, q in zip(mine, near)) / len(mine))


def run_battle(unit_a, unit_b, max_ticks=18, on_window=None):  # [canonical: mass_battle_v30.md §A.7 — 18-tick battle (3 phases x 6)]
    """Run one engagement turn (up to 3 phases = 18 ticks).
    max_ticks=18 = one battle turn's engagement cap (3 phases).

    B20.03 (MGR §4): `on_window(t)`, when given, is called at each phase boundary the bout goes on past, after `phase_boundary` has run and
    its breaks are named: a WINDOW, a pause at which a commander may act (`massbattle._window_hook`). The boundary the bout ends on (`t` is
    `max_ticks`) and one reached with a side routed, rallied or conceded are no window: nothing follows them for a commander to change, so
    an 18-tick bout has two. `None`, the default, is the bout as it was.
    Multi-turn battles call this repeatedly with persistent unit state.
    [canonical: Jordan direction — "limit of three phases per simultaneous
     engagement per turn"]

    Returns:
      {"winner": "A"|"B"|"draw", "turns": int, "phases": int, "tick_in_phase": int, ..., "broke": [(side, unit index), ...],
       "a_rallied": bool, "b_rallied": bool, "a_pursuit_loss": float, "b_pursuit_loss": float}

    `broke` (B17.03) is the engine's own ORDER OF BREAKING: `(side, unit index)`, `side` 'A' or 'B' and the index into that army's
    `units`, appended the first time a unit is seen routed while its army still stands. A unit routed by its army's own rout (the
    whole body fleeing, `Army.derive_rout`, or destroyed, `recalc_size`) is the sweep after the break, not a break, and is not
    named. It is read at two points -- the tick's own rout check (before `derive_rout` sweeps) and after the phase boundary --
    so a unit that broke and an army that was swept inside ONE phase boundary is named only if the army stood after it.
    """
    # ED-1043: the names this function reads are resolved from `orchestration` AT CALL TIME, as the globals they were
    # while it lived there (a patch on `orchestration.<name>` is still seen), and so that this module need not
    # import `orchestration` at load (it imports this one).
    from modules.mass_battle.orchestration import (
        FIELD_MOVEMENT, LANCHESTER_ENABLED, MB_CELL_DAMAGE, MB_CLOSE_RANKS,
        MB_ENVELOP_SHOCK, MB_FRONTAGE_BLEND, MB_FRONTAGE_REF, MB_NODE_COHESION, PER_CELL,
        STAND, TICKS_PER_PHASE, rout_exits, captured_exits, stand_fall, stand_lost, stand_spread, stand_strain,
        _engaged_cols, _engaged_cells, _is_moving_atom, _unit_snapshot, apply_to_subunit, assign_targets,
        attribute_hp_loss, check_orders, discipline_check_cascade, distribute_casualties,
        distribute_casualties_cellwise, find_contacts, phase_boundary, resolve_cross_side_contention,
        resolve_engagements, resolve_feigned_retreat, resolve_toi_and_commit, separate_all_bodies,
        sync_col_grid, trace_event, tracing_on, tracing_spatial, turn_to_face_aggressors, update_stamina, volley_phase,
    )
    # [movement-substrate review 06 — coordinate-field migration] The continuous COORDINATE FIELD requires
    # the node float path: field-ON stores/emits true floats only via _node_pos (MB_NODE_COHESION). A
    # FIELD-ON / NODE-OFF run would silently half-migrate (legacy integer branch, no floats, but the
    # fractional-speed accumulator active) -> a degenerate integer 'field' run. Enforce the implication at
    # setup so the invalid combination fails loudly instead of producing a corrupt result. No-op when
    # FIELD_MOVEMENT is OFF (byte-exact).
    assert (not FIELD_MOVEMENT) or MB_NODE_COHESION, \
        "FIELD_MOVEMENT=1 requires MB_NODE_COHESION=1 (the coordinate field runs on the node float path)"
    # [B19.12] The BOUT: each entry is one more engagement turn of these armies, and the contact draw's key carries it
    # (`contact_draw.contact_key`, MBA §1.3 step 5: `(field, bout, tick, striker, struck, cell)`), so a later turn -- or an instrument
    # stepping the field one tick a call -- never re-reads an earlier turn's draws at the same tick number. Both armies carry it.
    unit_a._bout = unit_b._bout = max(getattr(unit_a, '_bout', 0), getattr(unit_b, '_bout', 0)) + 1
    ticks = 0
    current_phase = 0
    for atom in unit_a.units + unit_b.units:
        atom.leave_empty()
    separate_all_bodies(unit_a, unit_b)   # an army is deployed clear of itself and of the enemy
    broke, _named = [], set()
    chasing = {}   # [B19.59] the units that left the fight to chase a broken unit, for the rest of this bout (`chase_step`)

    def _in_fight(pairs):
        """The contact pairs without any a chasing unit or a broken one: each has left the fight."""
        now = _chasing_now(chasing)
        return [p for p in pairs if not any(u.routed or id(u) in now for u in (p["atom_a"], p["atom_b"]))]

    def _note_breaks(side, army):
        """Name each unit of a STANDING army that is routed now and was not named before, in unit order. An army whose files gave way under it with no
        unit named yet broke where most of a unit's files were gone: that unit is named."""
        gone = [a.broken_cell_share() for a in army.units]
        if army.routed and (any(s == side for s, _i in broke) or max(gone) <= 0):
            return
        for i, atom in enumerate(army.units):
            if ((i == gone.index(max(gone))) if army.routed else atom.routed) and (side, i) not in _named:
                _named.add((side, i))
                broke.append((side, i))
                trace_event('broke', side=side, unit=i, t=t)   # B20.05: when it broke, for the field's report (`t` is the loop's own, read at the call)
    for t in range(1, max_ticks + 1):
        ticks = t
        trace_event('tick', t=t)
        for atom in unit_a.units + unit_b.units:
            atom.leave_empty()
        if unit_a.routed or unit_b.routed or unit_a.rallied or unit_b.rallied: break   # a rallied side does not re-enter the fight (B19.58)
        # CP-T04-03: a side every subunit of which has retreated or routed has conceded the field; the battle stops for
        # it as a rout stops it, and `unit.routed` is not set, so it takes no rout facing flip. `massbattle._grade`
        # reads the same predicate, so a conceded side is never graded the winner.
        if unit_conceded(unit_a) or unit_conceded(unit_b): break
        # Phase 2 — Volley. Ranged atoms fire at range BEFORE movement.
        # Damage accumulated here, applied with Phase 5 damage at end of turn.
        # [canonical: mass_battle_v30.md §A.7 Phase 2; PP-503]
        vol = volley_phase(unit_a, unit_b, t)
        volley_dmg_a = vol["loss_a"]
        volley_dmg_b = vol["loss_b"]
        # Pre-movement contacts -> halt
        pre_pairs = _in_fight(find_contacts(unit_a, unit_b))
        for atom in unit_a.units + unit_b.units:
            atom.halted_cells = set()
        for p in pre_pairs:
            # A cell in contact halts: the contact reports the engaged cell ids, so they are the halted set (no position scan).
            p["atom_a"].halted_cells.update(p["a_cells"])
            p["atom_b"].halted_cells.update(p["b_cells"])
        # [Stage C] check_orders BEFORE assign_targets -- a fired order's behavior dict may itself set
        # target_condition/target_delay_ticks/stance/instructions, so orders must land first.
        b_cells_set = set(c for sub in unit_b.units if not sub.routed for c in sub.cells())   # a broken unit is no enemy to march on (`assign_targets`)
        a_cells_set = set(c for sub in unit_a.units if not sub.routed for c in sub.cells())
        check_orders(unit_a, t, b_cells_set)
        check_orders(unit_b, t, a_cells_set)
        chase_step(unit_a, unit_b, t, chasing)   # [B19.59] hold or chase, once a tick, before the pick (`stand.arm` on only)
        assign_targets(unit_a, unit_b)
        for own, foe in ((unit_a, unit_b), (unit_b, unit_a)):
            if any(getattr(a, '_feigner', False) for a in own.units):
                resolve_feigned_retreat(foe, own, t)   # a bait has just turned: does it hold, and who is taken in
        for _c in _chasing_now(chasing).values():
            _c[0].target_atom = None             # a chasing unit fights no one
        # SIMULTANEOUS RESOLUTION — cache all target centroids BEFORE any atom moves, so both sides see each
        # other's pre-move positions symmetrically (otherwise unit_b would advance toward unit_a's POST-move
        # centroid: a first-argument bias).
        # [canonical: params/mass_combat.md PP-233 — "Damage is simultaneous"]
        cached_centroids = {}
        for atom in unit_a.units + unit_b.units:
            if atom.target_atom:
                cached_centroids[id(atom)] = atom.target_atom.centroid()
        at = {id(x): x.cells() for army in (unit_a, unit_b) for x in army.units}
        faces_to = {id(atom): _face_point(atom, foe.units, at) for own, foe in ((unit_a, unit_b), (unit_b, unit_a)) for atom in own.units if atom.target_atom and atom.present}   # which way each turns, read with the centroids: before anyone moves

        # [Stage C] Escort / formation-relative positioning ("hold position in front of the marching
        # archers"). A screening subunit (escort_of set) has no enemy target yet, so it is not in
        # cached_centroids above. Computed here, at the same synchronized pre-move point as cached_centroids
        # (preserving simultaneity): latch the one-shot engage-on-contact switch now that assign_targets has run
        # (a just-acquired real target_atom takes over targeting immediately, not one tick late), then give any
        # still-escorting atom a centroid to advance toward -- the escorted subunit's live centroid plus
        # escort_offset ROTATED into its current facing frame (not the static spawn-time advance_dir), so
        # screening survives the escorted unit wheeling/enveloping/sweeping.
        def _escort_facing(sub):
            if MB_NODE_COHESION:
                fr, fc = sub.front()
            elif sub.cell_facing_vec:
                _vecs = list(sub.cell_facing_vec.values())
                fr = sum(v[0] for v in _vecs) / len(_vecs)
                fc = sum(v[1] for v in _vecs) / len(_vecs)
            else:
                fr, fc = sub.advance_dir, 0
            mag = fmath.hypot(fr, fc)
            return (fr / mag, fc / mag) if mag > 1e-9 else (float(sub.advance_dir), 0.0)  # [canonical: epsilon: float magnitude guard]

        for atom in unit_a.units + unit_b.units:
            if (atom.escort_of is not None and atom.escort_engage_on_contact
                    and not atom._escort_engaged and atom.target_atom is not None):
                atom._escort_engaged = True
            # NOTE: the escort centroid overrides cached_centroids whenever escorting-and-not-yet-engaged,
            # regardless of target_atom -- assign_targets' default 'nearest' condition sets target_atom to SOME enemy
            # unconditionally the instant one exists (it is not gated on range), so gating this override on
            # "target_atom is None" would leave it dead in every ordinary scenario: the escort would start chasing
            # the enemy directly instead of holding its screening position. "Screen IS the front line" (the False
            # default) means movement is governed by the escort relationship until the one-shot latch above actually
            # fires; a caller wanting real range-gated engagement should set target_condition='in_range:D' on the
            # escorting subunit (an existing primitive) rather than relying on target_atom's mere presence.
            if atom.escort_of is not None and not atom._escort_engaged:
                _esc = atom.escort_of
                _fr, _fc = _escort_facing(_esc)
                _ex, _ey = _esc.centroid()
                _dr, _dc = atom.escort_offset
                faces_to[id(atom)] = tuple(p + f for p, f in zip(atom.centroid(), _esc.front()))   # an escort looks the way the unit it screens looks
                cached_centroids[id(atom)] = (_ex + _dr * _fr - _dc * _fc, _ey + _dr * _fc + _dc * _fr)

        def _cells_float_of(unit):
            return any(sub.cells_float() for sub in unit.units)      # consulted for truthiness only (below)

        # [TOI refactor] b_cells_float/a_cells_float are consulted by _node_advance ONLY for truthiness -- a
        # truthy value signals "defer to the cross-side TOI resolve rather than commit immediately" (see
        # _node_advance's toi_deferred). The cross-side standoff computation (reach- and facing-asymmetric, exact
        # time-of-impact) runs once, after both sides have proposed, in resolve_toi_and_commit below. None when
        # FIELD_MOVEMENT is off -> zero cost, byte-exact.
        b_cells_float = _cells_float_of(unit_b) if FIELD_MOVEMENT else None
        a_cells_float = _cells_float_of(unit_a) if FIELD_MOVEMENT else None
        # [Stage C] additive `or` clause: a screening escort (escort_of set, not yet engaged) moves
        # even with target_atom=None, using the escort centroid computed above. Every existing
        # scenario's `if atom.target_atom:` case is untouched (escort_of defaults to None).
        # [A1, ED-MB-0067 Part A] second additive `or` clause: a sub-unit marching an unfinished
        # route moves even with no target_atom/escort at all (no enemy in sight yet) -- there is no
        # cached_centroids entry for such an atom (the loops above only populate one for a
        # target_atom or an escort), so the advance_cells calls below use .get(id(atom)) instead of
        # a bare [id(atom)] indexing and pass target_centroid=None for it; _node_advance's own gate
        # (see its comment) is what makes a None target_centroid safe here, and its _resolve_route_
        # goal/_resolve_maneuver_goal chain is what actually supplies the route as the goal.
        # [F5] The route clause is gated on the node path actually being active -- see _is_moving_atom's own
        # docstring.
        # A runner and its chaser have asked for their move already (`chase_step`, `Unit.want`): no ordinary march is laid over it.
        moving_a, moving_b = ([atom for atom in army.units if atom.present and _is_moving_atom(atom) and not hasattr(atom, '_node_pending_proposal')] for army in (unit_a, unit_b))
        for atom in moving_a + moving_b:
            atom.keep_step()
        for atom in moving_a:
            # per-subunit formation-hold: each subunit advances on its OWN Discipline
            # (single-subunit inherits -> == unit.discipline -> byte-exact)
            atom.advance_cells(atom.eff_discipline, cached_centroids.get(id(atom)),
                               enemy_cells=b_cells_set, enemy_cells_float=b_cells_float, face_to=faces_to.get(id(atom)))
        for atom in moving_b:
            atom.advance_cells(atom.eff_discipline, cached_centroids.get(id(atom)),
                               enemy_cells=a_cells_set, enemy_cells_float=a_cells_float, face_to=faces_to.get(id(atom)))
        # [TOI refactor] On the FIELD_MOVEMENT path, the advance_cells calls above only PROPOSED (uncapped)
        # end-of-tick positions for every atom on BOTH sides -- enemy_cells_float being non-empty
        # (b_cells_float/a_cells_float, built above) signals _node_advance to defer rather than commit. Resolve
        # the cross-side continuous-collision time-of-impact ONCE, across both sides together (not per-atom, not
        # sequential), and commit final positions now.
        #
        # Pass ALL units (unit_a.units/unit_b.units), not just moving_a/moving_b: a subunit with no
        # target yet (a reserve, or gated by target_delay_ticks/target_condition) never called advance_cells and
        # so has no pending proposal, but its cells are real, occupied positions that the OTHER side's moving
        # cells must still treat as obstacles -- resolve_toi_and_commit reads such atoms' current true positions
        # directly.
        if FIELD_MOVEMENT:
            resolve_toi_and_commit(unit_a.units, unit_b.units)
        # Cross-side cell contention (speed → size → random priority).
        # After both sides have advanced, cells from opposing sides may occupy the
        # same abs position. Resolve per Jordan design 2026-05-12: higher-speed
        # cell wins; tie → greater size; tie → random. Losers that moved this turn
        # revert; static losers shift back 1 step ("end-of-phase displacement").
        # [canonical: Jordan design 2026-05-12 — same-cell contention rules]
        resolve_cross_side_contention(unit_a, unit_b)
        pairs = _in_fight(find_contacts(unit_a, unit_b))
        result = resolve_engagements(unit_a, unit_b, pairs, t=t)
        # Apply Phase 2 Volley + Phase 5 Engagement damage simultaneously at Phase 6 Step 1
        # [canonical: mass_battle_v30.md §A.7 — Volley/Thread/Engagement damage applied together]
        # [B19.51, MBA-05] A volley's loss is the drawn count of men `C` (`core/volley.py`), added to `hp` (the raw troop count) as it is: the
        # lethality scale that converted a Size loss to troops is gone, the armour's effect lives in the felling chance per hit.
        # Scale engagement damage by contact fraction.
        # More cells in contact = more soldiers fighting = more damage dealt.
        # Bottom-up: the envelopment advantage EMERGES from having more cells engaged.
        # contact_fraction = cells_in_contact / total_cells. Capped at 1.0.
        # P-L: SKIPPED under LANCHESTER_ENABLED — numbers-in-contact is carried by the
        # linear term in resolve_engagements (one role, one place). Skipping here also
        # makes LANCHESTER_ENABLED=0 byte-exact to the pre-P-L engine.
        if pairs and not LANCHESTER_ENABLED:
            for u, dmg_key in [(unit_a, "dmg_a"), (unit_b, "dmg_b")]:
                # The OPPONENT's contact fraction scales their damage against us
                # More of the opponent's troops fighting = more damage TO us
                opp = unit_b if u is unit_a else unit_a
                opp_cells_contact = sum(len(v) for v in _engaged_cells(opp, pairs).values())
                opp_total = sum(len(list(sub.cells())) for sub in opp.units)
                # Scale damage: opponent's contact fraction → damage to us
                if PER_CELL and getattr(opp, 'col_grid', None):
                    # Increment 4: depth-aware BLEND. Frontage term (engaged cols / total cols) removes the
                    # reserve-depth penalty; width term (engaged cols / reference frontage) keeps the legitimate
                    # "a wider front brings more men to bear" effect. MB_FRONTAGE_BLEND in [0,1] trades between them.
                    grid = opp.col_grid
                    eng_cols = _engaged_cols(opp, pairs)
                    alive_cols = [b for b in grid if b.alive()]
                    n_alive = len(alive_cols)
                    n_eng = sum(1 for b in alive_cols if b.col in eng_cols)
                    frontage_term = (n_eng / n_alive) if n_alive else 0.0          # depth-neutral
                    width_term = min(1.0, n_eng / MB_FRONTAGE_REF)                  # more engaged columns = more men
                    opp_frac = MB_FRONTAGE_BLEND * frontage_term + (1.0 - MB_FRONTAGE_BLEND) * width_term
                else:
                    opp_frac = opp_cells_contact / max(1, opp_total)
                result[dmg_key] = result[dmg_key] * max(0.2, opp_frac)
        # SIMULTANEOUS HP — apply damage to both units, THEN recalc_size for both.
        # [canonical: params/mass_combat.md PP-233 — "Damage is simultaneous.
        #  Both sides deal and receive damage before Size is recalculated."]
        _short_a = _short_b = 0.0
        if PER_CELL:
            # Increment 2: mirror the same total casualties onto the per-column grid (keeps sum==hp).
            # [B19.51] EVERY volley draw is drawn on one target atom (`best_target`, the nearest in range, or the ordered one), so
            # its men fall on THAT atom (apply_to_subunit) and nowhere else: the army-wide spread is gone, a screen takes the
            # arrows it stands in front of. Same totals -> sum==hp preserved; `distribute_casualties` below carries the melee
            # and whatever part of `loss` no draw landed (none: the two sums are the same floats).
            _ord_a = vol.get("landed_a", [])
            _ord_b = vol.get("landed_b", [])
            _ord_a_tot = sum(_d for _su, _d in _ord_a)
            _ord_b_tot = sum(_d for _su, _d in _ord_b)
            # [ED-MB-0040] MELEE casualties land CELLWISE (per-cell facing weights from the resolver) when
            # MB_CELL_DAMAGE is on; the VOLLEY remainder keeps the aggregate density spread (area fire is not
            # a contact-facing exchange, so it has no per-cell arc). Flag OFF -> one combined aggregate call,
            # byte-exact as before.
            _cda = result.get("cell_dmg_a") if MB_CELL_DAMAGE else None
            _cdb = result.get("cell_dmg_b") if MB_CELL_DAMAGE else None
            _men_a, _men_b = (sum(_a.troop_total() for _a in _u.units) for _u in (unit_a, unit_b))
            if _cda:
                distribute_casualties_cellwise(unit_a, result["dmg_a"], _cda)
                distribute_casualties(unit_a, volley_dmg_a - _ord_a_tot, pairs)
            else:
                distribute_casualties(unit_a, result["dmg_a"] + (volley_dmg_a - _ord_a_tot), pairs)
            if _cdb:
                distribute_casualties_cellwise(unit_b, result["dmg_b"], _cdb)
                distribute_casualties(unit_b, volley_dmg_b - _ord_b_tot, pairs)
            else:
                distribute_casualties(unit_b, result["dmg_b"] + (volley_dmg_b - _ord_b_tot), pairs)
            for _su, _d in _ord_a:
                apply_to_subunit(unit_a, _su, _d)
            for _su, _d in _ord_b:
                apply_to_subunit(unit_b, _su, _d)
            # Men drawn who were not there: two volleys on one dying unit, or a melee on a front with fewer men than it was charged. The
            # cells give only what they hold, so the army is charged below for what they gave.
            _short_a, _short_b = (_drawn - (_had - sum(_a.troop_total() for _a in _u.units)) for _u, _had, _drawn in (
                (unit_a, _men_a, result["dmg_a"] + volley_dmg_a), (unit_b, _men_b, result["dmg_b"] + volley_dmg_b)))
            if MB_CLOSE_RANKS:
                # [ED-MB-0028] Cell-level closing-ranks: AFTER both units' casualties are applied (so it
                # stays simultaneous — neither side's reflow sees the other mid-tick), rear cells step up
                # to refill the leading ranks toward spawn density, depleting from the back. Re-sync the
                # emergent column grid from the moved cell state. Gated OFF -> byte-exact (skipped entirely).
                for _a in unit_a.units + unit_b.units:
                    if not _a.routed:   # men in flight close no ranks
                        _a.close_ranks()
                sync_col_grid(unit_a)
                sync_col_grid(unit_b)
            _running = set(_chasing_now(chasing))   # a unit running after the broken is no reserve at rest
            update_stamina(unit_a, result["met"], _running)   # Increment 3: drain engaged (depth-damped), rest others
            update_stamina(unit_b, result["met"], _running)
        # [ED-MB-0052 / C1] Attribution brackets the EXISTING assignment; the arithmetic below is
        # byte-identical to what it replaced. Melee and volley are separated by computing each
        # side's split from the same terms the assignment uses — no second derivation of either.
        _a_before, _b_before = unit_a.hp, unit_b.hp
        _vol_a = volley_dmg_a
        _vol_b = volley_dmg_b
        unit_a.hp = max(0, unit_a.hp - result["dmg_a"] - volley_dmg_a + (_short_a if _short_a > 1e-9 else 0))   # [canonical: epsilon: `_apply_with_spill`'s own residual guard]
        unit_b.hp = max(0, unit_b.hp - result["dmg_b"] - volley_dmg_b + (_short_b if _short_b > 1e-9 else 0))
        if tracing_on():
            # Split the clamped total across its two sources in proportion to their nominal share,
            # so the parts always sum to the whole even on a killing blow (where the clamp bites).
            for _u, _before, _after, _melee, _vol in (
                    (unit_a, _a_before, unit_a.hp, result["dmg_a"], _vol_a),
                    (unit_b, _b_before, unit_b.hp, result["dmg_b"], _vol_b)):
                _nominal = _melee + _vol
                _actual = _before - _after
                _share = (_actual / _nominal) if _nominal > 0 else 0.0
                attribute_hp_loss(_u, _before, _before - _melee * _share, 'melee', t=t,
                                  phase=current_phase)
                attribute_hp_loss(_u, _before, _before - _vol * _share, 'volley', t=t,
                                  phase=current_phase)
        for atom in (*unit_a.units, *unit_b.units):
            atom.reforming = False             # a change of weapon has cost its tick (`Unit.rearm`), whether a standing order made it this tick or the commander between two
        unit_a.recalc_size()
        unit_b.recalc_size()
        for _do in result.get("after", ()):
            _do()
        # Discipline degradation runs at phase_boundary (D-6). Per-tick integer Size changes are rare at
        # TroopCount HP scale. check_drift still runs per-tick for formation coherence.
        drifted = [u.check_drift() for u in (unit_a, unit_b) if not u.routed and not u.disordered]
        if any(drifted):
            separate_all_bodies(unit_a, unit_b)   # a block that lost its shape was laid out afresh where others may stand
        # SIMULTANEOUS MORALE — compute erosion for both units, then check rout for both, so ordering cannot
        # affect which unit routs first within a single tick.
        # [canonical: designs/provincial/mass_battle_v30.md §A.4 — generalship]
        # (Jordan directive 2026-06-03) No per-tick ABSOLUTE-damage morale erosion.
        # Morale degrades by canonical Size-fraction triggers at the phase boundary (morale_check_phase, §A.4).
        for u in [unit_a, unit_b]:
            if u.routed: continue
            # General incapacitated/captured (ED-898): Command=0 → instant rout (M1: general IS the army).
            # Command=0 models a general removed from command (incapacitated, captured if field lost) — never killed.
            # [canonical: designs/provincial/mass_battle_v30.md §A.4/§A.5 — "General incapacitated/captured (Stage 2): Morale −2 (uncapped), Command=0"; ED-898 death→capture reframe]
            if u.command <= 0:
                if STAND['arm'] == 'on':   # [B19.54] drawn unit by unit: a unit that breaks routs, the others stand
                    stand_fall(u, t)
                    continue
                u.set_morale(0.0)   # [ED-MB-0042 sweep] must reach the cells, else the rout never lands
                continue  # rout check below

        # [ED-MB-0075 option (2), C2/C3, ED-MB-0067 Part C] Envelopment-shock damage-to-morale coupling. C2 ruled
        # the rear/flank damage multiplier (ED-MB-0018) a CONTRIBUTING CAUSE of morale collapse; C3 ruled it
        # "checked against Discipline". This is that check, at the scale run_battle already commits damage at
        # (above, dmg_a/dmg_b — NOT the multi-unit loop's cross-pair post-processing (`systems/mass_battle/sim/multi.py`)). A unit flagged shocked
        # this tick (result["shocked_a"/"shocked_b"], OR-accumulated over every engaged pair) rolls
        # discipline_check_cascade (Ob 1, named in the trace as kind='shock'); on FAIL (does not resist), the damage it received this tick erodes
        # morale by the SAME formula the multi-unit loop's freed_attacker path uses (erosion = dmg /
        # (agg_discipline x command), via cascade_morale_hit). The sibling CHARGE-shock branches in
        # resolve_engagements are a different mechanism. MB_ENVELOP_SHOCK-gated defensively (shocked_a/b can
        # only be True when it is already on) — byte-exact OFF, same convention as every other MB_ flag here.
        # [ED-MB-0168] With cells standing for themselves the cells struck on a flank or rear roll on their own Discipline (`orchestration.stand_sites`)
        # and panic carries it, so the army-wide hit would count the same fright twice: it runs only at the stand draw's `off` arm.
        if MB_ENVELOP_SHOCK and STAND['arm'] != 'on':
            for u, _shocked, _dmg in ((unit_a, result.get("shocked_a", False), result["dmg_a"]),
                                       (unit_b, result.get("shocked_b", False), result["dmg_b"])):
                if not _shocked or u.routed or u.disordered:
                    continue
                _sdisc = u.agg_discipline()
                if _sdisc > 0 and u.command > 0 and not discipline_check_cascade(u, tick=t):
                    u.cascade_morale_hit(_dmg / (_sdisc * u.span()))   # the commander's span: the hit is army-wide (27A-5)

        judge_breaks(*(u for u in (unit_a, unit_b) if not u.routed))   # by losses, before any fright
        if STAND['arm'] == 'on':   # [ED-MB-0168] the pulled-apart support first, then panic cell to cell, one ring a tick, before the rout check
            stand_strain(unit_a, unit_b, result["met"], t)
            for u in [unit_a, unit_b]:
                if not u.routed:
                    stand_spread(u, t)

        # Rout check AFTER both erosions applied — per-subunit, then derive the unit rout
        # [ED-MB-0041 Tier-2] Morale collapse and a unit with no column left are both checked here, per TICK; rout_resolution runs the
        # same check at the phase boundary (setting an already-set flag is harmless), so its canonical §A.12 sequencing is untouched.
        for u in [unit_a, unit_b]:
            if u.routed:
                continue
            for atom in u.units:
                if not atom.routed and (atom.eff_morale <= 0 or atom.unit_gone()):
                    atom.routed = True
            _note_breaks('A' if u is unit_a else 'B', u)       # B17.03: named BEFORE `derive_rout` sweeps the rest
        for u in (unit_a, unit_b):
            u.line_gone()                                      # noted the tick it goes: men cut down afterwards do not mend it
            if STAND['arm'] == 'on' and not u.routed:
                stand_lost(u, t)
                for atom in u.units:
                    atom.routed = atom.routed or atom.eff_morale <= 0 or atom.unit_gone()
                _note_breaks('A' if u is unit_a else 'B', u)
        # An army whose line has given way fights on until word of it runs down the line, at the phase's end, where both armies are judged together
        # (`phase_boundary`). They are judged together at once when the fight stops sooner: at the bout's last tick, or when either is out, has conceded, has
        # nobody left standing, or (at the stand draw's `off` arm) has lost its commander.
        if t == max_ticks or any(u.routed or unit_conceded(u) or not any(a.present and not a.routed for a in u.units)
                                 or (u.command <= 0 and STAND['arm'] != 'on') for u in (unit_a, unit_b)):
            for u in (unit_a, unit_b):
                u.derive_rout()
                _note_breaks('A' if u is unit_a else 'B', u)
        # v15: phase boundary — morale_check_phase, rout_resolution
        # are now populated (G-1 + G-2). rally/reform/threadwork remain empty.
        if t % TICKS_PER_PHASE == 0:
            current_phase += 1
            phase_boundary(unit_a, unit_b, current_phase)
            _note_breaks('A', unit_a)
            _note_breaks('B', unit_b)
            if (on_window is not None and t < max_ticks and not (unit_a.routed or unit_b.routed or unit_a.rallied or unit_b.rallied)
                    and not (unit_conceded(unit_a) or unit_conceded(unit_b))):
                on_window(t)
        # A cell with enemies on it turns toward them (per cell, rate-limited).
        turn_to_face_aggressors(unit_a, unit_b)
        if tracing_spatial():
            trace_event('positions', t=t, a=_unit_snapshot(unit_a), b=_unit_snapshot(unit_b))
    # [B19.58] THE ROUT'S TWO EXITS, once, after the tick loop and before `winner` is computed (`orchestration.rout_exits`): the routed side's rally
    # draw, then each pursuing unit of the other side's chase. A rallied side's `routed` is cleared and it is still the field's loser (it left the field).
    a_pursuit_loss, b_pursuit_loss = rout_exits(unit_a, unit_b, ticks, chasing, on_window,
                                                daylight=max_ticks * max(1, getattr(unit_a, 'max_bouts', 1) - unit_a._bout + 1) - ticks)
    captured_exits(unit_a, unit_b, chasing, ticks)   # [B19.60] of the men either chase felled, the share taken alive (behind `stand.arm`)
    a_out, b_out = unit_a.routed or unit_a.rallied, unit_b.routed or unit_b.rallied
    winner = ("A" if not a_out and b_out else
              "B" if not b_out and a_out else "draw")
    tick_in_phase = ticks % TICKS_PER_PHASE if ticks else 0
    return {"winner": winner, "turns": ticks,
            "phases": current_phase, "tick_in_phase": tick_in_phase,
            "a_stamina": unit_a.agg_stamina(), "b_stamina": unit_b.agg_stamina(),
            "a_hp_pct": round(unit_a.hp / unit_a.hp_max * 100, 1) if unit_a.hp_max else 0,
            "b_hp_pct": round(unit_b.hp / unit_b.hp_max * 100, 1) if unit_b.hp_max else 0,
            "a_morale": unit_a.morale, "b_morale": unit_b.morale,
            # B17.03: the order the units broke in, `(side, unit index)` -- read by `massbattle` for `SideOutcome.broke_first`.
            "broke": broke,
            # B19.58: whether the routed side rallied, and the men each side lost to the other's pursuit (0 for the side that was not chased).
            # B19.59: the units that left the fight to chase a broken unit inside the bout, `(side, unit index)` in the order they left.
            "chased": [(c[3], c[4]) for c in chasing.values()],
            "a_rallied": unit_a.rallied, "b_rallied": unit_b.rallied,
            "a_pursuit_loss": a_pursuit_loss, "b_pursuit_loss": b_pursuit_loss}

