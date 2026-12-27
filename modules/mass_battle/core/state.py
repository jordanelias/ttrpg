"""modules.mass_battle.core.state — morale / discipline / rout state transitions.
The SOLE site (with the exchange pool) of the resolver layer that MUTATES unit/subunit morale, discipline,
and rout. Pure w.r.t. modules: depends on config + duck-typed unit/atom methods (erode_morale, derive_rout,
degrade_discipline, ...) only; imports nothing from orchestration (no cycle). Re-imported by orchestration
via star-import.
[canonical: mass_battle_v30.md §A.4 morale/discipline, §A.12 rout]"""
from modules.mass_battle import rngsource  # single owner of engine randomness (see rngsource.py)
from modules.mass_battle.config import *
from modules.mass_battle.core.exchange import D_YIELD  # [ED-MB-0024] DG-2 yield discipline gate (single owner: core.exchange)
from modules.mass_battle.percell import column_exhausted  # the one exhaustion reading (the column ledger, B19.07)

__all__ = ['morale_check_phase', 'rout_resolution', 'discipline_check_phase']


def morale_check_phase(unit_a, unit_b, phase_idx):  # noqa: ARG001
    """Phase-boundary morale = exhaustion pressure ONLY (D-7).
    Per-tick morale handles casualty-based triggers separately.
    Exhausted units lose -1 morale at phase boundary (within cap).
    Floor is NOT overridden here — that's the per-tick trigger's job.
    [canonical: designs/provincial/mass_battle_v30.md §A.4 — morale floor 1 while general present;
     §A.4 — cap −3 non-general morale loss per Cascade Phase]"""
    for u in [unit_a, unit_b]:
        if u.routed:
            continue
        # [DG-4, ED-MB-0002, 2026-07-04 Jordan ruling: "[Unit] morale combination of own morale and
        # overall morale; more likely to wilt if other subunits losing, more likely to rally if other
        # subunits winning."] Phase-start snapshot of every living subunit's morale, taken BEFORE any
        # mutation this phase. Siblings pull toward this FIXED snapshot, not toward siblings' already-updated
        # values later in this same loop (a per-atom live read is a Gauss-Seidel order-dependency that favors
        # whichever subunit iterates first), and the pull is applied BEFORE this atom's own casualty/exhaustion
        # erosion below, so a subunit's own bad phase always has the final say on whether IT routs this phase. A
        # sibling's state can soften/harden the morale a subunit ENTERS this phase's own erosion with; it cannot
        # erase that erosion's result.
        # [ED-MB-0168] With cells standing for themselves a broken cell already frightens its neighbours of any unit (`orchestration.stand_spread`), so
        # the pull reads each unit's morale over the men still standing: the same fright is not counted a second time. A unit with none is left out.
        per_cell = STAND['arm'] == 'on'
        snapshot = {id(s): m for s in u.units if not s.routed
                    for m in ((s.standing_morale() if per_cell and s.cell_morale else s.eff_morale),) if m is not None}
        # step 3 (Jordan directive 2026-06-03): canonical Size-fraction morale triggers (§A.4),
        # replacing the per-tick absolute-damage erosion. Routs occur at meaningful casualty levels,
        # not ~98% intact. No general-floor in the unit duel (units rout from their own casualties).
        for atom in u.units:
            if atom.routed:
                continue
            siblings = [s for s in u.units if s is not atom and id(s) in snapshot]
            if siblings and id(atom) in snapshot:
                sib_troops = sum(s.troop_count for s in siblings)
                if sib_troops > 0:
                    sib_agg = sum(snapshot[id(s)] * s.troop_count for s in siblings) / sib_troops
                    pull = MORALE_SIBLING_PULL * (sib_agg - snapshot[id(atom)])
                    if pull:
                        atom.pull_morale(pull)
            frac = atom.cohesion           # single-subunit: == u.hp/u.hp_max (byte-exact); else this subunit's own
            loss = 0.0
            if frac < 0.50: loss += 1.0    # [canonical: mass_battle_v30.md §A.4 — Size<50% morale trigger] Size < 50% max -> -1
            if frac < 0.25: loss += 1.0    # Size < 25% max -> -1 additional
            if u.disordered: loss += 1.0       # unit formation-disordered pressure (kept unit-scoped for byte-exactness)
            if column_exhausted(u, atom) and atom.eff_discipline > 0 and u.command > 0:
                loss += 1.0 / (atom.eff_discipline * u.span(atom))   # per-subunit exhaustion pressure, read off the column ledger; the divisor is the covering link's span (27A-5)
            # [ED-MB-0024, DG-2 §2.2 EMERGENT auto-entry] When the casualty-fraction trigger pushes a
            # disciplined subunit (eff_discipline >= D_YIELD, parent command > 0) toward the rout cliff, it
            # ENTERS `yielding` -- it starts giving ground in good order rather than only eroding. Sets the
            # state; the already-built yield consumption sites (give-ground movement, facing-lock, pool
            # malus) do the rest. A sub-D_YIELD subunit is unaffected (routs as today). Gated OFF by default
            # (highest blast radius per §4.3) -> inert/byte-exact. The erosion-BRAKE calibration (whether
            # yielding should also reduce `loss`) stays deferred (needs_jordan) -- state entry only here.
            if (MB_YIELD_EMERGENT and not atom.yielding and frac < 0.50  # [canonical: mass_battle_v30.md §A.4 — Size<50% trigger, same threshold as the loss line above]
                    and atom.eff_discipline >= D_YIELD and u.command > 0 and atom.unit_type != 'ranged'):
                atom.yielding = True
            if loss:
                # [ED-MB-0036, MORALE_EROSION_DAMP]. Damp the §A.4 casualty/
                # exhaustion morale erosion (<1 slows the bleed -> longer, more attritional battles, per the
                # constant's own intent). Applied ONLY to this gradual erosion, NOT to the stochastic-rout
                # punch below (which must reach <=0 to force the break) — so damping cannot cancel a rout.
                atom.erode_morale(min(loss, 3.0) * MORALE_EROSION_DAMP)   # [DECLARED-DIVERGENCE from §A.4, ED-MB-0041]
                # §A.4's canonical cap is -3 per Cascade Phase. MORALE_EROSION_DAMP (0.7) scales the whole
                # capped quantity, so the EFFECTIVE cap is -2.1, NOT -3. This is a deliberate tuning
                # divergence (Jordan 2026-07-24: "we are allowed to break canon values in the pursuit of
                # balancing/tuning") — slower morale bleed => longer, more attritional battles. Routes own-else-Army.
            # [ED-MB-0031] Stochastic morale break at the historical 15-30% casualty band (du Picq): the
            # canonical §A.4 steps above don't fire until 50% losses, so units grind to ~58% before breaking.
            # When gated on, a subunit whose casualties cross its own drawn break-point routs NOW (drive its
            # morale <=0 -> rout_resolution breaks it this phase). Fires AFTER the §A.4 erosion so a unit
            # already collapsing by canon still routs; this only pulls the break EARLIER, into the band.
            # [ED-MB-0041, ED-MB-0168] The cell loop, run once per phase alongside the body-wide morale steps above: each cell gives way at its own
            # casualty break-point, drawn in the historical 15-30% band (ED-MB-0031). Panic then runs cell to cell (`orchestration.stand_spread`);
            # no body draws a break-point of its own and no cell is pulled to the body's average.
            if atom.cell_morale:
                atom.check_cell_breaks()
                # A subunit whose broken cells hold a decisive share of its men has come apart as a BODY, even if its aggregate morale is still
                # positive -- the men are present but the formation is not. [ASSUMPTION: half (`CELL_BREAK_ROUT_FRAC`), Jordan to correct]
                if not atom.routed and atom.broken_cell_share() >= CELL_BREAK_ROUT_FRAC:
                    atom.routed = True


def rout_resolution(unit_a, unit_b, phase_idx):  # noqa: ARG001
    """Units with morale ≤ 0 rout.
    [canonical: designs/provincial/mass_battle_v30.md §A.12 —
     "Routing: Slow/Standard cannot fight back."
     "Pursuit: Fast units only. Routing unit loses Size equal to pursuer net
      Offence successes (no Defence) each turn. Recall: Command Ob 2."]
    Standard infantry cannot pursue. Pursuit is a level-2 mechanic
    that fires at the battle-map level when a Fast unit is adjacent.
    Morale Cascade (§A.12): friendly units in same engagement make
    Discipline check Ob 1 on rout — modeled when multi-unit engagements exist."""
    for u, opponent in [(unit_a, unit_b), (unit_b, unit_a)]:
        if u.routed or u.disordered:
            continue
        for atom in u.units:
            if atom.routed:
                continue
            # [ED-MB-0036, UNIT_ROUT_FLOOR]. A subunit also breaks when its
            # aggregate troop total falls below UNIT_ROUT_FLOOR — too few men left to hold as a coherent
            # body, independent of the morale track (config.py: "a subunit routs when its aggregate total
            # falls below this"). Complements the morale<=0 break above.
            if atom.eff_morale <= 0 or atom.troop_total() < UNIT_ROUT_FLOOR:
                atom.routed = True   # this subunit breaks ("a section of the line") — morale collapse OR too few left
        u.derive_rout()              # unit routs iff agg morale <= 0 / all units routed / general gone (byte-exact single-subunit)
            # No pursuit damage from Standard infantry (canonical: Fast only).
            # Pursuit damage will be handled at the battle-map level (level 2)
            # when cavalry (G-11) and multi-unit engagements (D-3) are implemented.


def discipline_check_phase(unit_a, unit_b, phase_idx):  # noqa: ARG001
    """Discipline degradation (D-6) at phase boundary using cumulative loss.
    [canonical: params/mass_combat.md §Discipline Degradation —
     deterministic, fires when effective_size loss > threshold AND asymmetric]
    Roll-input fidelity: each subunit's Discipline degrades from ITS OWN cumulative
    Size loss, not the whole unit's -- so a fresh reserve subunit does not crack from casualties
    its engaged siblings took. This makes Discipline consistent with morale_check_phase, which
    already reads the per-subunit cohesion. A single-subunit unit uses the exact unit-loss
    expression (mirrors cohesion's byte-exact fast-path) so the homogeneous gauge is unchanged.
    The loss-asymmetry baseline stays the opposing UNIT's loss (the 1v1 engine has no per-subunit
    opponent mapping); for a single-subunit unit this reduces to the exact old `my_loss > their_loss`.
    """
    a_loss = (unit_a.hp_max - unit_a.hp) / BLOCK_SIZE if BLOCK_SIZE else 0
    b_loss = (unit_b.hp_max - unit_b.hp) / BLOCK_SIZE if BLOCK_SIZE else 0
    for u, their_loss in [(unit_a, b_loss), (unit_b, a_loss)]:
        if u.routed or u.disordered:
            continue
        single = len(u.units) == 1
        for atom in u.units:
            if atom.routed or atom.disordered:
                continue
            # per-subunit own Size loss drives THIS subunit's degradation
            if single:
                my_loss = (u.hp_max - u.hp) / BLOCK_SIZE if BLOCK_SIZE else 0   # exact old value -> byte-exact
            else:
                my_loss = (atom._start_troops - atom.cur_troops) / BLOCK_SIZE if BLOCK_SIZE else 0
            # [DECLARED-DIVERGENCE from §A.4/PP-502, ED-MB-0041] Canon fires discipline degradation when
            # "total Size lost THIS TURN > current Discipline rating" (mass_battle_v30.md:197,
            # engine/params/mass_combat.md:147) — a per-turn comparison against a VARIABLE stat, so a
            # disciplined unit resists degradation. The engine instead divides CUMULATIVE loss by a fixed
            # DISCIPLINE_LOSS_THRESHOLD (1.0 Size), which (a) fires ~5x more often at canonical Discipline 5
            # and (b) makes the trigger a monotone ratchet independent of the unit's own Discipline.
            # This is a SHAPE divergence (a variable replaced by a constant), not just a magnitude one:
            # a Discipline-5 veteran degrades on the same loss as a Discipline-1 levy. Canon-breaking for
            # tuning is permitted (Jordan 2026-07-24); this is flagged so the choice is visible and can be
            # ruled on deliberately rather than inherited as an unnoticed misreading.
            disc_hits = int(my_loss / DISCIPLINE_LOSS_THRESHOLD)
            # already applied for THIS subunit (single-subunit: == u.discipline_start - u.discipline)
            already_applied = atom.eff_discipline_start - atom.eff_discipline
            if disc_hits > already_applied and my_loss > their_loss:
                atom.degrade_discipline()   # -1 toward 0, routes own-else-Army
        u.check_drift()
