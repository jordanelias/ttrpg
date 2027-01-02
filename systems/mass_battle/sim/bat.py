"""bat.py — byte-exact DIGEST harness for the mass-battle engine (the G5 gate).

Runs a fixed, deterministic battery (a keyed `rngsource` scope per trial, as gauge_mb.py does) of
representative matchups and hashes the FULL per-trial end state (winner, battle-turns, hp, morale,
discipline, rout flags — not just the aggregate win-rate). A behaviour-preserving refactor must
reproduce the digest digit-for-digit; any change to the number is a refactor bug, not a tuning
question. Covers both engine paths:

    PER_CELL=0 python3 systems/mass_battle/sim/bat.py     # baseline (unit pool)
    PER_CELL=1 python3 systems/mass_battle/sim/bat.py     # per-cell layer

Prints one `DIGEST <mode> <hash>` line. This is the committed golden-digest gate the coverage
matrix previously referenced but that was never committed; Stage 1 of the bottom-up re-architecture
adds it so every later stage has a reproducible byte-exact check.
[canonical: tests/sim/gauge_mb.py — deterministic seed battery; mass_battle_gauge_grounding.md §1]
"""
import os, sys, hashlib

# [ED-MB-0070 fix] REPO ROOT on sys.path, so `from systems.mass_battle.sim... import` resolves when
# this file is launched as a bare script (`python3 systems/mass_battle/sim/bat.py`), which puts only
# the script's OWN directory on sys.path, never `cwd`. This used to read
# `dirname(dirname(abspath(__file__)))` -- TWO levels up from `.../systems/mass_battle/sim/bat.py` is
# `.../systems/mass_battle`, not the repo root FOUR levels up (verified by direct execution: three
# levels up, `.../systems`, was tried first here and still raised ModuleNotFoundError -- caught by
# re-running, not assumed). The comment above it ("tests/sim on path") gives away why the old count
# was wrong: it is unmoved residue from when this file lived at
# `tests/sim/mass_battle/bat.py`, where two levels up genuinely was `tests/sim`, correct for THAT
# location's un-dotted `import mass_battle...`. The 2026-08-24 port to `systems/mass_battle/sim/`
# changed both the file's depth and its import style (dotted, `systems.mass_battle.sim.engine`) and
# this line was never re-derived for either change -- it has done nothing useful since, silently
# papered over by every caller that separately exports PYTHONPATH pointed at the repo root
# (tools/ci_golden_modes_check.py since the same date; tests/valoria/test_mass_battle_byte_exact.py
# only since this same fix). Fixing it here, at the source, fixes every caller, present and future,
# rather than adding a THIRD independent copy of the same workaround.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
# [B17.12] The engine reads no process variable. This script states the toggles its caller exports (the pin vector of
# tools/ci_golden_modes_check.py, a mode selector, or nothing: the shipped config) as an EngineConfig and builds the
# engine from it, before the engine is imported below. Imported as a module it builds nothing and runs the shipped tree.
if __name__ == '__main__':
    from systems.mass_battle.sim import variant  # noqa: E402
    variant.install(variant.cfg_from_environ(os.environ))
from systems.mass_battle.sim.engine import (  # noqa: E402
    build_unit, build_envelopment, build_refused_flank, resolve_battle,
    SIDE_A_START_ROW, SIDE_B_START_ROW)

from engine.dice_engine import draw  # noqa: E402
from modules.mass_battle import rngsource  # noqa: E402

# anchor columns per (shape,tier) — copied from gauge_mb.py ANCHOR_MAP (T3 row used below)
# [canonical: mass_battle_v30.md §deployment — anchor columns]
# [LC-8, ED-909] Horseshoe/RefusedFlank entries retired along with the shapes themselves (see
# geometry.CELL_PATTERN_FN's note) -- the 'envelop'/'cannae'/'oblique' battery rows below now build
# their armies via build_envelopment/build_refused_flank instead of a single Horseshoe/RefusedFlank
# subunit, so no anchor-column lookup for those retired shape names is needed anymore.
ANCHOR_MAP = {
    ('Line', 3): 9, ('Arrowhead', 3): 8,                    # [canonical: mass_battle_v30.md §deployment — anchor columns]
    ('GappedLine', 3): 7, ('Column', 3): 9,                  # [canonical: mass_battle_v30.md §deployment — anchor columns]
}
TIER = 3                                  # [canonical: sim_mb_06_v9_historical_spec.md — T3 uniform stats]
N_SEEDS = 24                              # [canonical: gauge_mb.py matchup — deterministic seed battery]
SEED_BASE = 1_000_000                     # [canonical: gauge_mb.py matchup — seed base]
MAX_TURNS = 20                            # [canonical: gauge_mb.py — multi-mode battle-turn cap]


def make_unit(shape, name, faction, **kw):
    """Single-subunit unit at tier-3 defaults (P4/C4/D5/M6 infantry). Dogfoods the wrapper adapter
    engine.build_unit — resolving the deployment column here, the engine builds the data model. If the
    battery digest is unchanged vs the direct-construction baseline, build_unit is provably transparent."""
    anchor_col = ANCHOR_MAP.get((shape, TIER), ANCHOR_MAP[('Line', TIER)])
    return build_unit(shape, TIER, name, faction, anchor_col,
                      troop_type=kw.pop('troop_type', 'infantry'),
                      unit_type=kw.pop('unit_type', 'melee'),
                      power=kw.pop('power', 4),             # [canonical: sim_mb_06_v9_historical_spec.md — P4]
                      command=kw.pop('command', 4),         # [canonical: sim_mb_06_v9_historical_spec.md — C4]
                      discipline=kw.pop('discipline', 5),   # [canonical: sim_mb_06_v9_historical_spec.md — D5]
                      morale=kw.pop('morale', 6),           # [canonical: sim_mb_06_v9_historical_spec.md — M6]
                      morale_start=kw.pop('morale_start', None),
                      stance=kw.pop('stance', 'balanced'),
                      speed=kw.pop('speed', 'Standard'),
                      instructions=tuple(kw.pop('instructions', ())))


# [LC-8] Composed replacements for the retired Horseshoe/RefusedFlank single-subunit shapes,
# dogfooding engine.build_envelopment/build_refused_flank (ED-909's Army-level presets) in this
# byte-exact battery itself -- the most direct possible validation that they construct and resolve
# correctly through the SAME multi-turn ('kind=multi') path the rest of this battery already
# exercises. Wing/refused placement is symmetric around the same anchor column the retired shapes
# used, so the battlefield footprint stays comparable.
def _envelop_army(name, faction, **kw):
    start_row = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    anchor = ANCHOR_MAP[('Line', TIER)]
    tt = kw.pop('troop_type', 'infantry')
    center = [{'shape': 'Line', 'tier': TIER, 'troop_type': tt, 'starting_position': (start_row, anchor)}]
    # wing offset: [CALIBRATED-DEBT: battery deployment spacing — magnitude fitted to engine behaviour, no external source; was tagged `canonical: sim_verification_ledger.json`, the bare-integer self-whitelist deleted in ED-MB-0041 Tier-0.1]
    wings = [{'shape': 'Line', 'tier': TIER, 'troop_type': tt, 'starting_position': (start_row, anchor - 6)},  # [CALIBRATED-DEBT: battery deployment spacing — magnitude fitted to engine behaviour, no external source; was tagged `canonical: sim_verification_ledger.json`, the bare-integer self-whitelist deleted in ED-MB-0041 Tier-0.1]
             {'shape': 'Line', 'tier': TIER, 'troop_type': tt, 'starting_position': (start_row, anchor + 6)}]  # [CALIBRATED-DEBT: battery deployment spacing — magnitude fitted to engine behaviour, no external source; was tagged `canonical: sim_verification_ledger.json`, the bare-integer self-whitelist deleted in ED-MB-0041 Tier-0.1]
    return build_envelopment(center, wings, name, faction,
                              power=kw.pop('power', 4), command=kw.pop('command', 4),  # [canonical: sim_mb_06_v9_historical_spec.md — T3 baseline P4/C4/D5/M6 defaults]
                              discipline=kw.pop('discipline', 5), morale=kw.pop('morale', 6),  # [canonical: sim_mb_06_v9_historical_spec.md — T3 baseline P4/C4/D5/M6 defaults]
                              morale_start=kw.pop('morale_start', None))


def _refused_army(name, faction, **kw):
    start_row = SIDE_A_START_ROW if faction == 'A' else SIDE_B_START_ROW
    anchor = ANCHOR_MAP[('Line', TIER)]
    tt = kw.pop('troop_type', 'infantry')
    strong = [{'shape': 'Line', 'tier': TIER, 'troop_type': tt, 'starting_position': (start_row, anchor - 4)}]
    refused = [{'shape': 'Line', 'tier': TIER, 'troop_type': tt, 'starting_position': (start_row, anchor + 4)}]
    return build_refused_flank(strong, refused, name, faction,
                                power=kw.pop('power', 4), command=kw.pop('command', 4),  # [canonical: sim_mb_06_v9_historical_spec.md — T3 baseline P4/C4/D5/M6 defaults]
                                discipline=kw.pop('discipline', 5), morale=kw.pop('morale', 6),  # [canonical: sim_mb_06_v9_historical_spec.md — T3 baseline P4/C4/D5/M6 defaults]
                                morale_start=kw.pop('morale_start', None))


# Fixed battery: (label, shape_a, shape_b, kwargs_a, kwargs_b). shape_a/shape_b is either a plain
# shape string (single-subunit path, via make_unit) or a build_army-style ARMY BUILDER callable
# (_envelop_army/_refused_army, signature (name, faction, **kw) -> Army) for the composed presets.
# Spans melee mirror / wedge / envelopment / oblique / manipular + cavalry charge / braced-repel /
# shaken / ranged / volley so both the PER_CELL=0 and PER_CELL=1 code paths are exercised.
BATTERY = [
    ('mirror',       'Line', 'Line', {}, {}),
    ('wedge',        'Arrowhead', 'Line', {}, {}),
    ('envelop',      _envelop_army, 'Line', {}, {}),
    ('cannae',       _envelop_army, 'Arrowhead', {}, {}),
    ('oblique',      _refused_army, _envelop_army, {}, {}),
    ('manipular',    'GappedLine', 'Arrowhead', {}, {}),
    ('cav_charge',   'Arrowhead', 'Line', {'troop_type': 'cavalry', 'speed': 'Fast'}, {}),
    ('cav_braced',   'Arrowhead', 'Line', {'troop_type': 'cavalry', 'speed': 'Fast'},
                     {'stance': 'hold', 'discipline': 8, 'instructions': ('brace',)}),  # [canonical: gauge_mb.py CAV — braced disc8+brace]
    ('cav_shaken',   'Arrowhead', 'Line', {'troop_type': 'cavalry', 'speed': 'Fast'},
                     {'morale': 2, 'morale_start': 6}),  # [canonical: gauge_mb.py CAV — shaken morale 2-of-6]
    ('ranged',       'Line', 'Line', {'unit_type': 'ranged', 'stance': 'hold'}, {}),
]


def _fmt(x):
    """Stable float formatting so the digest is reproducible (a pure code move yields identical floats)."""
    return f"{x:.9f}" if isinstance(x, float) else str(x)


def trial_vector(ua, ub, r):
    """Canonical end-state vector — sensitive to any numeric drift."""
    def g(u, a):
        return getattr(u, a, None)
    fields = [
        r.get('winner', '?'), r.get('battle_turns', r.get('turns', -1)),
        g(ua, 'hp'), g(ub, 'hp'), g(ua, 'hp_max'), g(ub, 'hp_max'),
        g(ua, 'morale'), g(ub, 'morale'), g(ua, 'discipline'), g(ub, 'discipline'),
        bool(g(ua, 'routed')), bool(g(ub, 'routed')),
    ]
    return '|'.join(_fmt(x) for x in fields)


# Golden digests for the Stage-1 (behaviour-frozen) baseline. A pure code-move refactor must
# reproduce these. They are updated ONLY on an intentional behaviour change (a later stage), with the
# change recorded in tests/coverage_matrix.md — exactly like the gauge digest history (e.g. ED-1032).
# [LC-8, 2026-07-02, Jordan-approved: "correct, retire them. those are emergent outcomes."] Updated:
# Horseshoe/RefusedFlank retired as Unit.shape values; the 'envelop'/'cannae'/'oblique' battery
# rows now build via build_envelopment/build_refused_flank instead. A byte-exact isolation check (a
# worktree diff at 7 unaffected rows only, both before and after this change) confirmed the
# reset_positions rewrite this required (each subunit now resets to its OWN spawn position, not one
# shared shape-derived anchor for the whole unit) is exactly byte-exact-preserving for every existing
# single-subunit matchup on its own -- the digest below changes ONLY because of the 3 migrated rows'
# real, intentional behaviour change (a different army composition), not a hidden regression.
#
# [DG-3/DG-4, ED-MB-0002, 2026-07-04, ALL FOUR MODES RE-RECORDED] Two deliberate accounting-layer
# changes touch shared combat-resolution code (NOT gated behind FIELD_MOVEMENT/PER_CELL, unlike every
# prior mass-battle fix in this lane -- see the Verification section of designs/audit/
# 2026-07-04-mass-battle-cannae-gauge-audit/README.md for why this one moves all 4 digests): (1) the
# multi-front combat-pool formula (orchestration.py POOL_VARIANT="C-ii" branch) replaced with a
# bottom-up, per-cell troop-density-weighted redistribution (core/exchange.py's
# pair_pool_contribution()) instead of a flat per-pair split -- Jordan's DG-3 ruling ("Combat pool for
# a subunit is misleading. It should be based upon combat pool per cell as per troop type/quality/
# density... bottom-up... solves issues with multiple engagements"); (2) a continuous per-phase
# sibling-morale coupling (core/state.py's morale_check_phase, hierarchy/units.py's new
# Unit.pull_morale) -- Jordan's DG-4 ruling ("[Unit] morale combination of own morale and overall
# morale; more likely to wilt if other subunits losing, more likely to rally if other subunits
# winning"). Both are additive/structural, not magnitude tuning to fit a band. Full rationale,
# verification (bat.py all 4 modes, tests/valoria, gauge_mb.py re-run) in coverage_matrix.md's
# 2026-07-04 entry.
# ─── VOCABULARY, because this table's keys taught a session the wrong design fact ──────────────
# [Jordan, 2026-08-14] "We have no 'grid' mode in mass battle. It always occurs on a coordinate
# field. Only the subunits can be said to be a grid."
#
# MASS BATTLE HAS ONE MOVEMENT MODEL: the coordinate field. `FIELD_MOVEMENT` defaults to 1
# (hierarchy/units.py:32). `FIELD_MOVEMENT=0` selects the pre-migration integer lattice — Chebyshev
# king-move distance, int-rounded positions (orchestration.py:403, :1516) — kept ONLY as a
# byte-exact regression arm. It is not a way the game can be played, and no shipped configuration
# uses it. The key calls it `legacy` for that reason; it was called `grid` until 2026-08-14 and was
# duly read as a second mode, in ED-IN-0187's own commit message.
#
# The only real grid here is the SUBUNIT's cells — the `cell` axis, reserved for exactly that by
# ED-MB-0062's ruling.
#
# ⚠ The dated entries below MOSTLY still say "grid modes" — that is what was written at the time,
# they are the historical record of past re-records, and rewriting them would falsify what a given
# commit actually claimed. Read "grid mode" in any pre-2026-08-14 note as "the legacy integer-lattice
# arm".
# ⚠⚠ TWO OF THEM WERE RETROFITTED ANYWAY, and the inconsistency is left visible rather than tidied:
# the 2026-07-22 and 2026-07-24 blocks now read "LEGACY-lattice modes" while their neighbours in the
# SAME dated entries still read "GRID modes". A blanket search-and-replace caught them before the
# no-retrofit rule above was written. Reverting them would restore two accurate historical lines;
# extending the rewrite would erase the record. Neither is worth a commit on its own, so this note
# is the disclosure — and the lesson is that a no-retrofit policy has to be decided BEFORE the
# sweep, not written above one that already ran.
#
# STILL CARRYING THE OLD WORD, filed not swept (§0.1 point 5 — sweep only what the task is
# load-bearing on): `validators.py`'s `path='grid'|'node'` argument and its callers in
# tests/valoria/test_mass_battle_maneuvers.py + test_obb_contact_toi.py. That is a separate
# surface with its own two-value semantics; its docstring at validators.py:220 already says
# "the legacy integer path", so it is inconsistent rather than misleading.
#
# ─── [ED-MB-0066, 2026-08-25, ALL FIVE MODES RE-RECORDED — Volley TN 6 -> 7] ──────────────────
# Jordan, 2026-08-25, verbatim: "TN7 always. Never change TN anywhere ever." ED-037's provisional
# "Volley phase uses TN 6 (not TN 7)" is superseded (registers/supersession_register.yaml).
#
# THE MECHANISM. orchestration.py `_roll_volley_pool` hand-rolled its own d10 loop scoring
# `roll >= VOLLEY_TN` at 6, bypassing the owner. It now delegates to resolution.roll_pool at the
# fixed TN-7 face window, and VOLLEY_TN is deleted from config.py. Rolling its own dice is exactly
# why this survived the rest of the TN sweep: every other TN-varying site routed through a roller
# that ignores `tn`, so those were inert. This one was live.
#
# WHY ALL FIVE MOVE. The battery's ('ranged', ...) row at :109 reaches volley in every mode, and
# volley is not gated behind PER_CELL or FIELD_MOVEMENT — the same shared-code shape as the
# DG-3/DG-4 and partition-invariance re-records above.
#
# CONTROLS, per CLAUDE.md §0.1 point 4 (a number without a control is not a measurement):
#   1. CAMPAIGN GOLDENS DID NOT MOVE. engine/tests 1282 passed / 5 xfailed, byte-identical before
#      and after — the campaign-driver regression and test_f7_smoke_oracle (both since deleted)
#      and every key-log content hash unchanged. This is the load-bearing control: campaign armies are built melee-only
#      (massbattle.py:84 unit_type='melee'), so volley is unreachable from a campaign and a
#      campaign-golden move would have meant the forecast was wrong. It was not.
#   2. DIRECTION. Per-die EV falls 0.50 -> 0.40 (TN 6 scores faces 6-9, TN 7 scores 7-9; fumble
#      and crit unchanged), so volley net successes and therefore ranged casualties DECREASE.
#      An increase would have meant the delegation inverted something.
#   3. EQUIVALENCE AT TN 7 IS EXACT, so the only behavioural bit in this commit is 6 -> 7: the old
#      loop and resolution.roll_pool map faces identically (1 -> -1, 7-9 -> +1, 10 -> +2) and draw
#      one rngsource value per die in the same order. The `power_dice <= 0` guard is kept because
#      roll_pool clamps to a 1-die minimum (PP-273), an engagement rule volley must not inherit.
#   4. NOT A BALANCE MEASUREMENT. This is a 24-seed matchup battery, not the n>=100 oracle. No
#      balance claim is made or implied. tools/balance_oracle.py exists for that and was not run,
#      because volley is campaign-unreachable so both of its arms would be identical by
#      construction — the honest control here is #1, not an oracle sweep.
#
# BEFORE -> AFTER
#   unit_legacy_mor0   241f04e5b2a4… -> 977bf924dcff…
#   cell_legacy_mor0   f58a9cb415cd… -> c41a6fa06252…
#   unit_field_mor0    7d4a996cad34… -> af70014961a9…
#   cell_field_mor0    717ad3b87ff7… -> 41a2e98485f3…
#   cell_legacy_mor1   fbe2d87f02b4… -> 4cff46a32a54…
# ─────────────────────────────────────────────────────────────────────────────────────────────
RECORDED_ON = '3.11'   # CI's interpreter, which every digest the gate reads was recorded under
EXPECTED = {
    # [2026-11-18, B06.99, the batch B06-keyed-draw's one re-pin] RE-RECORDED the three modes tools/ci_golden_modes_check.py gates, under
    # Python 3.11 (CI's interpreter). THE MOVER: B06.04 (the uniform's source changes from CPython's generator to the keyed mix, A-30; a
    # stream change, not a balance change). unit_field_mor0 a400e6e522bf... -> 00684ba5e632..., cell_field_mor0 70e11b9ba59c... ->
    # c28b850909c2..., cell_legacy_mor1 2d5673aeeec2... -> d1d886e4ba54... (under 3.13 the field digests read 2273efe9b3f2... and
    # cf102a9c5d20..., cell_legacy_mor1 the same). The two legacy-lattice modes below were not re-recorded (gated by nothing).
    # [2026-11-18, B05.99, the batch B05-one-roll's one re-pin] RE-RECORDED the three modes tools/ci_golden_modes_check.py gates,
    # under Python 3.11 (CI's interpreter; read by running the gate's own pin vector through this file's `--check`). THE MOVER:
    # B05.03 (`resolution.roll_pool` draws `roll_net_continuous`, the one sampler, and grades on the one ladder; declared in its
    # commit, which read the move under 3.13). unit_field_mor0 674422667b3f... -> a400e6e522bf..., cell_field_mor0
    # 36a330416919... -> 70e11b9ba59c..., cell_legacy_mor1 4196b47aaee1... -> 2d5673aeeec2... (under 3.13 the field digests read
    # caac63b95934... and 631f7f916bc2..., cell_legacy_mor1 the same). At B04's close (74910ca78) all three read equal under 3.11;
    # the two legacy-lattice modes below are gated by nothing and were not re-recorded.
    # [2026-11-08, MB-07r, J-18 (A)] RE-RECORDED the three modes tools/ci_golden_modes_check.py gates, under Python 3.11 (CI's
    # interpreter; the field digests differ under 3.13): MB_SUPPORT_RANK_CAP flipped ON and POOL_QUALITY_SCALE 0.5 -> 0.8
    # (config.py at both). unit_field_mor0 034e4896e01b... -> 674422667b3f..., cell_field_mor0 65710a268f45... -> 36a330416919...,
    # cell_legacy_mor1 63475d3492ba... -> 4196b47aaee1.... The two legacy-lattice modes below (unit_legacy_mor0,
    # cell_legacy_mor0) are gated by nothing in this tree and were NOT re-recorded; they record the cap OFF at scale 0.5.
    # [2026-11-01, ED-MB-0079, Jordan: "troops have geometry. they cannot overlap."] RE-RECORDED the two FIELD modes
    # (unit_field_mor0 af70014961a9... -> 034e4896e01b..., cell_field_mor0 d1399c9cb66a... -> 65710a268f45...), a
    # deliberate behaviour change measured under Python 3.11 (CI's interpreter; the digests differ under 3.13). The cell
    # body is now a circle one pitch across (geometry.CellBody) and no two bodies interpenetrate at the end of any tick
    # (then by two separation passes, since 2026-12-27 by `hierarchy.units._meet` in the movement step). The three
    # GRID modes are untouched: the new code is field-gated, and test_mass_battle_byte_exact (the two legacy-lattice modes) and the golden-modes gate (cell_legacy_mor1) confirm their digests unchanged.
    # [2026-07-08, ED-MB-0004, partition-invariance fix, Jordan-ruled "genuine defect -- fix it"]
    # re-recorded a final time, all 4 modes -- orchestration.py's new `_convergence_scale` renormalizes
    # >=2 of one side's atoms simultaneously, fully engaging the SAME single opposing atom (this
    # battery's 'envelop'/'cannae'/'oblique' rows: a pinning center + 2 wings all converging on one
    # Line/Arrowhead defender) back down to what ONE merged atom of their combined troops would
    # contribute -- see core/exchange.py's new `_pair_engaged_troops` + orchestration.py's
    # `_convergence_scale`/`MB_CONVERGENCE_NORM`. Shared, non-gated combat-resolution code (same as
    # every prior DG-3/DG-4/Step-4 landing in this lane), so all 4 modes move again. Verified live
    # (not just via digest motion): a direct trace confirmed `_convergence_scale` fires on the
    # majority of this battery's ticks (1446/1686 sampled calls non-empty, max simultaneous-convergence
    # group size 3) -- the mechanism genuinely engages, this isn't a no-op digest churn. Gauge re-run
    # (n=60, multi mode) showed the fix does NOT move H3-H6/C4's win/loss/draw split at all (bit-for-bit
    # identical decA/dec_n to the pre-fix baseline) even though exact per-trial hp/turn values changed
    # (confirming the digest move is real but small relative to these rows' other dominant mechanisms,
    # namely envelopment/charge shock) -- disclosed honestly, not claimed as a gauge-band fix. See
    # tests/coverage_matrix.md's 2026-07-08 entry + ED-MB-0004.
    #
    # [2026-07-08, ED-MB-0006, Jordan directive: "abandon combat pools being related to the
    # commander, and instead [derive them] solely from the subunit troop type, quality and
    # numbers"] Re-recorded a final time, all 4 modes -- the base pool term is now
    # `eff_power x eff_size x POOL_QUALITY_SCALE` (POOL_QUALITY_MODEL, default ON), replacing
    # Command entirely; see config.py's POOL_QUALITY_MODEL/POOL_QUALITY_SCALE comments and
    # core/exchange.py's subunit_combat_pool for the full rationale. Shared, non-gated code
    # (every mode moves). Full honest gauge/exponent record: tests/coverage_matrix.md's second
    # 2026-07-08 entry.
    # [2026-07-22, ED-MB-0017, multi-unit deployment geometry fix] RE-BASELINED (grid modes too — a
    # deliberate, verified behaviour change, same as ED-909 when these presets were introduced). The 3
    # multi-subunit rows (envelop/cannae/oblique) move in EVERY mode because build_army/build_envelopment/
    # build_refused_flank now deploy units frontage-aware & centred (no overlap), with symmetric
    # envelopment wings and an echeloned refused wing — replacing the `15 + i*4` fixed-step layout. The 7
    # single-subunit rows are UNCHANGED (build_unit path untouched). See pathing_deployment_diagnosis.md.
    # [2026-07-23, ED-MB-0018, octagon = damage-received multiplier] re-recorded. The octagon facing arc
    # is now a DAMAGE MULTIPLIER (front 1.0x / flank 1.5x / rear 2.0x + multi-side shock), replacing the
    # legacy -2-dice POOL penalty; it runs on BOTH grid and field paths (else field != grid), so all 4
    # modes move on the 3 flanking rows (envelop/cannae/oblique). The head-on single-subunit rows stay
    # all-GREEN -> mult 1.0 -> byte-identical. Legacy MB_OCTAGON_DMG=0 path preserved byte-exact
    # (`_a_dmg_mult=1` int, not 1.0 -> no float coercion). See octagon_damage_model.md.
    # [2026-07-24, ED-MB-0041 adversarial-audit remediation] Re-recorded (both grid modes). Two
    # deliberate, verified behaviour changes in shared non-gated resolution code:
    #  (1) _convergence_scale's `merged_base` is now EXTENSIVE (sum) not a troop-weighted MEAN. The
    #      mean-vs-sum mismatch gave `factor == 1/N` exactly, so N bodies converging on one target
    #      dealt the damage of ONE — on precisely Cannae/double-envelopment geometry. Pinned by
    #      tests/valoria/test_partition_invariance.py (verified to FAIL on the old form).
    #  (2) The volley armour inversion is fixed: `volley_hp_scale` no longer reads the target's own
    #      min(discipline,command)+dr (better armour STRICTLY INCREASED that unit's own missile
    #      casualties), and the target's real eff_dr now subtracts from volley net successes instead
    #      of a global RANGED_DR_DEFAULT. Pinned by tests/valoria/test_volley_armour_direction.py
    #      (verified to FAIL on the old form). Measured: casualties at dr 0/1/3 = 514.6/281.8/49.8,
    #      i.e. armour is now monotonically protective; it was previously harmful.
    # [2026-07-25, ED-MB-0041 Tier-2 — see the 'cell' note below] re-recorded (impulse momentum).
    # [2026-07-25, ED-MB-0041] re-recorded: MB_STOCHASTIC_ROUT default flipped OFF->ON on the casualty
    # scoreboard's evidence (loser 61-87% -> 29-41%). Both grid modes move, because the break band
    # changes WHEN a subunit routs and therefore the whole downstream casualty trajectory.
    # [2026-07-25, ED-MB-0042] NOT re-recorded. MB_CELL_MORALE was flipped ON and the goldens moved to
    # ee0fdec4.../a7b01a0d..., then the flip was RETRACTED the same day (confounded measurement — see
    # config.py at the flag), so these revert to their pre-flip values. Recorded here because the next
    # attempt will move them again and should be able to see that this is the second, not the first.
    'unit_legacy_mor0': '977bf924dcff2cb0715952d362b91dd5d999ba39bb7403d09ba4e52e4b90eb59',
    # [2026-07-04, re-recorded a second time, caught by CI not local dev] 'cell' also moved after the
    # adversarial-review fixes (pair_pool_contribution's cell_troops iteration bug; the sibling-morale
    # pull reorder/snapshot fix) -- missed locally because test_byte_exact_cell_mode only hard-fails
    # inside _in_reference_env() (GITHUB_ACTIONS + Linux) and silently SKIPS elsewhere (a documented,
    # legitimate carve-out for genuine cross-platform float non-portability -- but it also means a
    # local dev sandbox can't tell "digest moved, needs re-recording" apart from "still matches" for
    # this one mode). Confirmed NOT a portability artifact: re-running bat.py directly in this same
    # sandbox reproduces CI's exact new hash. Re-verify 'cell' with a direct `bat.py --check` call
    # (not just the pytest suite) after any future orchestration.py/core.exchange/core.state change.
    #
    # [2026-07-05, Step 4 fix, same as 'unit' above] re-recorded again -- same shared, non-gated
    # combat-resolution code, so 'cell' moves too.
    # [2026-07-08, same fix as 'unit' above] re-recorded.
    # [2026-07-08, ED-MB-0006, same as 'unit' above] re-recorded.
    # [2026-07-22, ED-MB-0017 — deployment geometry + cavalry/envelop speed re-baseline as 'unit' above.
    # 'cell' (PER_CELL=1) additionally moves vs 'unit' because MB_CAVALRY_SPEED_MULT 2.0→3.0 is PER_CELL-
    # gated (cavalry rows). 'unit' (PER_CELL=0) is deployment-only — the cavalry-speed change doesn't
    # reach it — so 'unit' is unchanged from the deployment-only recording.]
    # [2026-07-23, ED-MB-0019 — see the 'unit' note above] re-recorded.
    # [2026-07-25, ED-MB-0041 Tier-2] re-recorded. BOTH grid modes moved, from two separate changes:
    # (a) momentum is now an IMPULSE — a halted cell (and a body on `hold`) records 0 rather than keeping
    # the speed it charged in, so the puncture/charge-shock differential no longer fires every tick of a
    # grind; the braced-wall repel is preserved by latching the charger role at impact instead. This
    # reaches BOTH modes. (b) the col_grid rebuild (live membership + per-column depth feeding
    # _fatigue_sigma/_defender_depth for a body that has moved off its spawn columns) reaches 'cell' only,
    # since the column view exists only under PER_CELL. The remaining Tier-2 changes are inert in this
    # pinned grid config by construction: the dynamic_facings deletion was write-only, the front-fixer
    # hoist only differs when the cascade produces >1 group (it never does — audit §5.4), and MB_WHEEL's
    # port is gated on the node path (MB_NODE_COHESION=0 here).
    # [2026-07-25, ED-MB-0041 — see the 'unit' note above] re-recorded (stochastic-rout default ON).
    # [2026-07-25, ED-MB-0042 — see the 'unit' note above] flip retracted; reverted.
    # [2026-07-29, ED-MB-0051 / plan-v2 A2 — RE-RECORDED, and the plan's own prediction was WRONG.]
    # A2 predicted "this moves no digest in any of the four modes". It moved the two PER_CELL=1
    # modes and neither PER_CELL=0 mode. Decomposed before re-recording (the movement is a declared
    # STOP CONDITION, so this was investigated, not re-recorded on sight):
    #   * degree-epsilon arm ALONE reproduces the new digest exactly;
    #   * sigma-zero-snap arm ALONE reproduces the OLD digest exactly (behaviour-neutral).
    #   So the epsilon on `compute_degree` is the sole mover.
    # Flip census, all four modes, whole battery, guarded-vs-unguarded verdict compared per call:
    #   unit        17,312 calls    0 flips (0.000%)
    #   cell        31,958 calls   38 flips (0.119%)   ALL Partial -> Success
    #   unit_field  18,152 calls    0 flips (0.000%)
    #   cell_field  20,412 calls   14 flips (0.069%)   ALL Partial -> Success
    # Every flip is `net` 1-4 ulp below a CONTINUOUS `ob` that it equals mathematically (measured
    # distance 2.22e-16 .. 8.88e-16 — five to six orders TIGHTER than the 1e-9 epsilon, so the
    # epsilon's width is not load-bearing: any value in [8.9e-16, 1e-9] gives this same result).
    # One direction only: the guard never demotes.
    # WHY THE PREDICTION FAILED: the audit's "0 flips in 209,778 calls", and the orchestrator's own
    # N=3,120 replication of it, were BOTH taken at PER_CELL=0 — the one configuration where the
    # incidence really is zero. Generalising that to the engine is the exact G1 failure the plan
    # exists to prevent, committed inside the correction to G1. S1.2 is NOT incidence-zero: in the
    # shipped per-cell modes the 1-ulp defect erases an exchange in ~0.1% of degree calls.
    # Controls: both moved modes reproduced their new digest on two consecutive runs (2/2), and
    # `cell` reproduced it again with PYTHONHASHSEED unset (fresh hash seed => hash-order
    # independent). Recorded on Linux/Python 3.11.15.
    'cell_legacy_mor0': 'c41a6fa0625235433e496b15aba83ff4d49e9aea2d471d3c86c57df611ecfbf1',
    # [Stage A, 2026-07-01; TOI refactor 2026-07-02; re-recorded 2026-07-02 for LC-8 + ED-1089/1091]
    # The coordinate-field path's OWN golden digests (FIELD_MOVEMENT=1 + MB_NODE_COHESION=1 -- required
    # by run_battle's own assert; since the ED-1089 default flip this is what a BARE invocation runs).
    # NOT byte-exact with the grid digests above by construction (Chebyshev->Euclidean + the
    # true-adjacency standoff halt are intended behaviour changes, not a refactor) -- this is the field
    # path's own regression anchor. Re-recorded 2026-07-02 (a deliberate, Jordan-ratified behaviour
    # change bundle, NOT a regression): (1) the LC-8 battery migration -- three rows now build
    # multi-subunit armies via build_envelopment/build_refused_flank; the prior field digests predated
    # that migration and were stale against the current battery; (2) ED-1091's frontal-only recoil
    # zone-gate (MB_RECOIL_FRONTAL, default ON) -- affects cell_field only in principle (the recoil
    # block is PER_CELL-gated) and the battery's one braced row is frontal, so the grid 'cell' digest
    # above was verified byte-identical after the gate landed. Update ONLY on an intentional field-path
    # behaviour change, same discipline as the grid digests.
    #
    # [Movement/pathing audit, ED-1096/1097, re-recorded 2026-07-02] Re-recorded again for the fix-plan
    # steps 1-7 + decision gates 2/4 landed this session: check_drift/reset_positions node-state
    # corruption fixes, weapon-derived unit_type wiring, restored lateral file-holding, the node WHEEL
    # facing-stall fix, and fix-plan step 7's waypoint primitive (Unit._resolve_maneuver_goal/
    # _envelop_goal/_sweep_goal), which is the first change to give _node_advance real steering for the
    # 'envelop'/'sweep' instructions at all (every prior recording predates step 7 and reflects the
    # straight-line-only centroid attractor these instructions previously reduced to).
    #
    # [2026-07-02 adversarial-review correction] An earlier version of this comment claimed step 7
    # "alone" drove this digest change -- WRONG, contradicted by a direct worktree bisection across
    # every fix-plan commit (unit_field mode, FIELD_MOVEMENT=1 MB_NODE_COHESION=1 PER_CELL=0):
    # pre-session baseline c79577521010...; step 1/check_drift (c58c03f) -> 7c055cedaf07...; step
    # 4/lateral-file-holding (d143403) -> d547940f9710...; step 5/WHEEL-facing-stall (b5066a4) ->
    # a89def5570bb... (unchanged through step 6); step 7/waypoint-primitive (2911f84) -> the final
    # b1963d03d205... below. FOUR separate steps (1, 4, 5, 7) each independently changed this digest,
    # not step 7 alone -- steps 1/4/5 fix real, pre-existing node-path corruption/regressions
    # (finding 1.5's check_drift bug, the v12 file-holding regression, the WHEEL lerp-degeneracy),
    # each its own deliberate, disclosed behaviour change. The one claim that DOES hold (verified
    # separately, not by this bisection): gate 4's PER_CELL default flip contributes ZERO additional
    # divergence on top of steps 1-7's, since this specific measurement pins PER_CELL='0' explicitly
    # and cannot be reached by that flip. All five changes (steps 1/4/5/7 + gate 4's non-contribution)
    # are deliberate, disclosed behaviour changes -- not a regression.
    #
    # [2026-07-05, D2 fix, mass-battle Cannae gauge follow-up audit] re-recorded again: a Fable-5
    # adversarial audit found `_envelop_goal`'s phase-1/phase-2 transition shared one threshold for
    # entry and exit, producing a permanent limit cycle (wings wheel to the rear_r line, then jitter
    # there forever, never closing to contact) -- confirmed by direct trace. Fixed with a one-shot
    # commitment latch (`Unit._envelop_committed`) in hierarchy/units.py. This battery's own
    # Horseshoe-cavalry/envelop scenarios exercise the 'envelop' instruction on the field path, so
    # this digest moving is expected and intentional -- wings that previously never reached contact
    # now do. `unit` (grid, PER_CELL=0) confirmed BYTE-IDENTICAL for THIS fix in isolation (this fix
    # only touches the FIELD_MOVEMENT-gated node path) -- see the Step-4 correction above: 'unit'
    # moves again once the Step-4 pool-semantics fix stacks on top.
    #
    # [2026-07-05, Step 4 fix, same rationale as 'unit'/'cell' above] re-recorded again.
    # [2026-07-08, same fix as 'unit' above] re-recorded.
    # [2026-07-08, ED-MB-0006, same as 'unit' above] re-recorded.
    # [2026-07-22, ED-MB-0011, DG-10 field-movement freeze fix, Jordan-ruled "fields, not grids"]
    # re-recorded (field modes only). _node_advance no longer floors a sub-Discipline-5 body's velocity
    # to 0 -> a unit that degrades below disc-5 mid-battle keeps moving at its true rate instead of
    # freezing. Both GRID modes ('unit'/'cell') confirmed BYTE-IDENTICAL (the fix is gated on
    # FIELD_MOVEMENT; test_mass_battle_byte_exact.py, which pins FIELD_MOVEMENT=0, still passes). Only
    # the two _field modes move. See units.py:_node_advance + audit/2026-07-22-mass-battle-stress-test/.
    # [2026-07-22, ED-MB-0012, spatial-model v2 Stage B+C — CIRCLE->OBB contact + collide-not-decelerate]
    # re-recorded (field modes only). resolve_toi_and_commit now halts on the BODY box (not the reach-
    # extended box): bodies close to touch and FIGHT instead of standing off at gap 2*(CELL_RADIUS+reach)
    # doing nothing (the reach-touch-boundary deadlock). This MOVES the field gauge broadly (units that
    # used to freeze at range now engage) — a DG-6-gated balance surface, disclosed, no constant tuned.
    # Both LEGACY-lattice modes stay BYTE-IDENTICAL (resolve_toi_and_commit runs only under `if FIELD_MOVEMENT`,
    # orchestration.py:1405; test_mass_battle_byte_exact.py pins FIELD_MOVEMENT=0 and still passes: 2 passed).
    # [2026-07-22, ED-MB-0013+0014, spatial-model v2 Stages D+E — see the 'unit_field' note above] re-recorded
    # (Stage F digest re-record). Stage D routed the melee Lanchester frontage off the integer distinct-column
    # count onto the continuous OBB front-overlap width; Stage E wired the P-DEC-1 per-troop-type reach
    # (non-pole 0.1/pole 0.2/pike 0.3/lance 0.2/ranged 0.1) replacing the flat REACH_SHORT=0.5. Both move the
    # field gauge (DG-6-gated, disclosed, no constant tuned): symmetric axis-aligned meetings stay identical,
    # offset/asymmetric-width/charge-brace meetings shift. GRID modes stay BYTE-IDENTICAL (field-gated;
    # test_mass_battle_byte_exact.py pins FIELD_MOVEMENT=0 and passes).
    # [2026-07-22, ED-MB-0017 — deployment geometry + cavalry/envelop-march speed re-baseline]
    # [2026-07-23, ED-MB-0019 — see the 'unit' note above] re-recorded.
    # [2026-07-29, plan-v2 A1a (ED-MB-0045)] re-recorded after 5 days RED, bisected per-mechanism
    # (base 4b80ad5 = the #232 all-four-mode recording; full matrix in PR #258): exactly TWO movers.
    # (1) PR #235 fbc93b0's change set: d44f211f… -> 27aa9ee0… at fixed MB_STOCHASTIC_ROUT=0.
    # NOT decomposed to a single mechanism on the field arm — MB_WHEEL's node-path port
    # (units.py:1053-1076, live under MB_NODE_COHESION=1) is a second candidate alongside the
    # impulse-momentum change; the grid recording's inertness arguments (see the 'unit' note)
    # are conditioned on MB_NODE_COHESION=0 and a grid cascade count and do not transfer here.
    # (2) PR #236 584c683's MB_STOCHASTIC_ROUT default flip 0->1: 27aa9ee0… -> this value — a
    # pure CONFIG effect (#236's code alone is byte-identical at rout=0, the field-path identity
    # its set_morale sweep predicts at MB_CELL_MORALE=0; NOT identity once cells are seeded).
    # #233/#234 verified byte-exact on both field modes at rout=0; completeness at rout=1 is
    # carried by the endpoint equality below. Those PRs re-recorded grid only and left these
    # stale — the gap A1b's CI job closes.
    # ─── [ED-MB-0059, 2026-07-29] RE-RECORDED: same-side cell exclusion (MB_CELL_EXCLUSION=1) ────
    # was 6f5942339d4bbb446b48c6da04bcd8704b9009786b4c8f85847296121dce40ad
    # ATTRIBUTION CONTROL (§0.1 #4, and the falsifier §0.1 #3 asks for). Re-running this exact
    # battery with MB_CELL_EXCLUSION=0 reproduces the PREVIOUS golden byte-for-byte —
    # 6f594233… on unit_field and 2a9214eb… on cell_field. So 100% of both field deltas is
    # attributable to the exclusion pass and NOTHING else in this changeset; in particular the
    # ED-MB-0058 between-turn-recovery confound fix is provably inert here (it moves 'cell_cm'
    # alone, which is its whole intended scope). The two GRID modes are byte-identical with the
    # flag ON, as they must be — the pass lives inside resolve_toi_and_commit, which only runs
    # under FIELD_MOVEMENT.
    # ─── [ED-IN-0187, 2026-08-14] RE-RECORDED: the ruled degree ladder ─────────────────────────
    # Jordan's 2026-08-14 ruling rebanded `resolution.compute_degree` onto the margin `net - ob`
    # (>=3 Overwhelming, >=1 Success, [0,1) Partial, <0 Failure), replacing `net >= 2*ob AND
    # net >= 3`. `compute_degree` feeds `DAMAGE_BY_DEGREE` on every exchange, so every mode's
    # digest necessarily moves. The cause is a RULING, not drift.
    # ATTRIBUTION (§0.1 #4): the ONLY change in this file's reach is that function. The epsilon,
    # the RNG path, the battery rows and every pinned toggle are untouched, so the three moved
    # digests are attributable to the reband and nothing else.
    # ⚠ RECORDED FROM THE REFERENCE CI ENVIRONMENT, NOT LOCALLY, and that distinction is the
    # finding. Locally `tests/valoria/test_mass_battle_byte_exact.py` reports these modes as
    # skip/xfail (documented platform non-portability + a pre-existing known-red), so a local
    # green says NOTHING about them — the pytest wrapper covers the two legacy-lattice modes while
    # `tools/ci_golden_modes_check.py` is what actually gates these three. An adversarial critic
    # predicted this breakage; I checked it against the wrapper, saw skip/xfail, and recorded the
    # finding as overturned. It was not. CHECK THE GATE THAT GATES THE THING, not a neighbour.
    # was 0194efcc72118de125ed176b6e6d22d1f56f54dc9c9a76337953b6854d59cf0c
    'unit_field_mor0': 'ecbe1584f7d053bc7ffdb2edf72ff1c0e3fd3b738587060a7e80cd9b5e6fc5d3',   # Re-pin 2027-01-01, ED-MB-0194: men go round an enemy's end, and broken men are struck while in reach (with both switched off the old value is met); was de10b4cf94dc...; Re-pin 2026-12-30, card PURSUIT: the beaten are hunted after the break, and flee at the hurried pace; was e6dd76c76e24...; Re-pin 2026-12-30, ED-MB-0191: nerve failing before a charge lands, a lost line judged at the phase's end; was 13b4a09e9815...; Re-pin 2026-12-29, cards UNIT SIZE and ARMS first part (ED-MB-0190): new arms and the measured table, flank march, broken men, exact sums; was 44a564c35c99...; Re-pin 2026-12-28, card UNIT SIZE (ED-MB-0190): both sides move, meet, strike and break together; was 69ade629909a...; Re-pin 2026-12-26, approved by Jordan: each cell in contact rolls its blows (ED-MB-0167) and cells face their unit's way (ED-MB-0169); was 911a5975c510...; B06.99 re-pin (B06.04); was a400e6e522bf...; B05.99 re-pin (B05.03) was 674422667b3f...  # T0.mb B52.06: re-recorded once on python3.11 at PR #722; movers: PR #657 (2846ea9dc) and PR #715 (R09.mb PR 1, declared MOVER); was 00684ba5e632...
    # [2026-07-04, re-recorded a second time] cell_field alone moved again after the adversarial-
    # review fixes above (pair_pool_contribution's cell_troops iteration bug; the sibling-morale-pull
    # reorder/snapshot fix) -- unit/cell/unit_field all re-confirmed BYTE-IDENTICAL to their
    # first-round re-record, meaning the current battery/gauge doesn't happen to exercise those bugs
    # on those 3 modes, but cell_field's PER_CELL=1+FIELD_MOVEMENT=1 combination (continuous-scale
    # units, multi-subunit envelop/cannae/oblique rows, real morale/rout timing) does.
    # [2026-07-05, D2 fix, same as unit_field above] re-recorded again for the same envelop-goal
    # hysteresis-latch fix; 'cell' (grid, PER_CELL=1) confirmed BYTE-IDENTICAL, unaffected.
    #
    # [2026-07-05, Step 4 fix, same rationale as 'unit'/'cell'/'unit_field' above] re-recorded again.
    #
    # [2026-07-05, D3+D4 fixes, mass-battle Cannae gauge follow-up audit] re-recorded a final time --
    # 'unit'/'cell'/'unit_field' all confirmed BYTE-IDENTICAL to the Step-4 recording above (D3's
    # routed-atom pool-floor fix and D4's row-aware casualty-distribution fix don't happen to be
    # exercised differently by this battery on those 3 modes); only 'cell_field' moves, since D4's
    # `distribute_casualties` is PER_CELL-only code (percell.py) and D3's routed-atom pool fix is
    # only reachable once PER_CELL's morale/rout mechanics are live -- same PER_CELL=1+FIELD_MOVEMENT=1
    # exclusivity this mode's prior re-records have shown throughout this lane.
    #
    # [2026-07-05, D3 CORRECTION, adversarial-review finding] re-recorded again: an independent
    # adversarial reviewer found the D3 fix above was a NO-OP as first written -- `roll_pool`/
    # `_sigma_net_boost` (resolution.py) both independently re-floor their own `pool` argument to a
    # minimum of 1 internally, so zeroing `a_pool`/`b_pool` for a dead atom never reached the actual
    # dice/damage math (confirmed by the reviewer via a revert-and-diff test: byte-identical digest
    # with or without the original fix). The real fix now forces `a_net`/`b_net` to exactly 0 directly
    # for a routed/broken atom (both the SIGMA_HEAD and legacy pool-modifier branches), which correctly
    # resolves to `compute_degree`'s "Failure" -> zero damage. `unit`/`cell`/`unit_field` all
    # re-confirmed BYTE-IDENTICAL to the prior recording (the grid battery/this specific field-mode
    # battery combination don't happen to exercise a mid-battle rout with a still-live opposing pair on
    # those 3 modes); only `cell_field` moves.
    # [2026-07-08, same fix as 'unit' above] re-recorded.
    # [2026-07-08, ED-MB-0006, same as 'unit' above] re-recorded.
    # [2026-07-22, ED-MB-0011, DG-10 field-movement freeze fix — see the 'unit_field' note above]
    # re-recorded. Per-row diff (old vs fix): mirror/ranged (Line-vs-Line, no moving unit degrades
    # below disc-5) BYTE-IDENTICAL; the 8 decisive rows (wedge/cannae/oblique/manipular/envelop/
    # cav_charge/cav_braced/cav_shaken) move because a unit degrading below disc-5 mid-battle used to
    # freeze and now advances at its true reduced rate (trace: wedge seed 0, side B -> disc 3).
    # [2026-07-22, ED-MB-0012, spatial-model v2 Stage B+C — see the 'unit_field' note above] re-recorded.
    # resolve_toi_and_commit halts on the BODY box (not the reach-extended box): bodies close to touch and
    # fight rather than freezing at the reach-touch boundary (a 0-casualty standoff). Moves the field gauge
    # broadly (DG-6-gated, disclosed, no constant tuned); LEGACY-lattice modes byte-identical (FIELD_MOVEMENT-gated).
    # [2026-07-22, ED-MB-0013+0014, spatial-model v2 Stages D+E — see the 'unit_field' note above] re-recorded
    # (Stage F). Continuous OBB frontage (D) + per-troop-type reach (E). DG-6-gated field-gauge shift,
    # disclosed, no constant tuned; GRID modes byte-identical (field-gated).
    # [2026-07-22, ED-MB-0017 — deployment geometry + cavalry/envelop-march speed re-baseline]
    # [2026-07-23, ED-MB-0019 — see the 'unit' note above] re-recorded.
    # [2026-07-24, ED-MB-0036] re-recorded (perimeter wheel + MORALE_EROSION_DAMP/UNIT_ROUT_FLOOR wirings).
    # [2026-07-29, plan-v2 A1a (ED-MB-0045) — see the 'unit_field' note above] re-recorded, same
    # two-mover bisect: (1) PR #235's change set: a1a97940… -> 3a5807fb… at rout=0; (2) PR #236's
    # MB_STOCHASTIC_ROUT flip: 3a5807fb… -> this value. Account closed by TWO instruments:
    # 584c683 @ rout=1 reproduces this digest exactly (measured), and
    # `git diff 584c683..cd7f0d0 -- systems/mass_battle/sim/` is EMPTY (source diff, verified).
    # [2026-07-29, ED-MB-0051 / A2 — RE-RECORDED; see the full delta at the 'cell' entry above.]
    # This mode: 20,412 degree calls, 14 flips (0.069%), all Partial -> Success at 2.22e-16 ..
    # 4.44e-16 from a continuous `ob`. Two consecutive runs agreed.
    # [2026-07-29, ED-MB-0054 / B1c rekey_cells — RE-RECORDED. Delta decomposed before recording.]
    # check_drift re-keyed cell_troops (+ node position state) and NOTHING else. Measured over the
    # `cell` battery: 10 drift events, and SIX maps left holding dead ids in all ten —
    # cell_offsets, cell_offsets_c, halted_cells, cell_last_speed, cell_facing_vec, _cell_target.
    # Three more than the audit named, and the pair it missed is the worse one: cell_offsets is
    # ACCUMULATED DISPLACEMENT, so a missing entry does not degrade gracefully — `.get(pid, 0)`
    # snaps the drifted body back to its SPAWN row mid-advance.
    # ARM DECOMPOSITION (each run alone, cell_field):
    #   facing correction ONLY        -> 2a9214eb… (this value)  <- THE SOLE MOVER
    #   everything EXCEPT facing      -> 13bd02dd… (unchanged)
    # So displacement/target/transient-clear corrections are real but outcome-inert on this
    # battery; the facing preservation is what moves an outcome.
    # SCOPE OF MOVEMENT: only cell_field. unit / cell / unit_field / cell_cm all byte-exact —
    # on the grid path the corrections fire (10/10 events, mean offset 8.96 vs the 0 fall-through,
    # facing (-0.998,0.067) vs the (-1,0) default) but never reach a trial_vector field.
    # [ED-MB-0059, 2026-07-29] RE-RECORDED with the same attribution control as unit_field above
    # (was 2a9214eb7e663c49a4f5763074926d13e417d6b684765585928ce24af203263b; reproduced exactly at
    # MB_CELL_EXCLUSION=0).
    # [ED-IN-0187, 2026-08-14] RE-RECORDED — the ruled degree ladder; see the note above.
    # was da6d685e7f8c4e6ebe0076772b487f19c334c0a34226719484aac2181967dea8
    # [A8, ED-MB-0067 Part A / ED-MB-0071, 2026-09-27] ROUT_CASCADE_FRAC default 1.0 -> 0.6 (config.py,
    # chosen by workbench/rout_cascade_sweep.py) does NOT move this digest — confirmed by direct
    # re-run at the shipped 0.6, not assumed: this mode's specific envelop/cannae/oblique matchups
    # never cross the 0.6-1.0 boundary before resolving some other way (a 0.5 candidate tried during
    # the sweep DID move it; 0.6 was chosen instead once adversarial review found 0.5 under-evidenced
    # — see config.py's own comment — and 0.6 happens to be byte-identical to 1.0 here). unit_field_mor0
    # (PER_CELL=0, same battery) also does not move, for the same "never crosses this boundary" reason.
    # [ED-MB-0075 option (2), superseding row 2026-09-28 — C2/C3, ED-MB-0067 Part C] RE-RECORDED. The
    # envelopment-shock coupling in orchestration.py's resolve_engagements/run_battle moved from a
    # pre-combat delta-sigma penalty on the shocked unit's own net successes to a POST-damage,
    # roll-gated Discipline check (discipline_check_cascade) that erodes morale by dmg/(agg_discipline
    # x command) on FAIL — a genuine behaviour change on this battery's envelop/cannae/oblique rows,
    # which build fixed+flanked units by construction (b_fixed_other/a_fixed_other true). PER_CELL=1
    # only (the whole puncture/shock block this composes on is `if PER_CELL:`-gated) — unit_field_mor0
    # (PER_CELL=0, same battery) is PROVABLY UNAFFECTED, not merely re-verified unchanged: shocked_a/b
    # can only be set True inside the PER_CELL-gated branch, so run_battle's new coupling block always
    # sees both flags False there and never rolls discipline_check_cascade (zero RNG draws added).
    # Verified by direct execution (before/after): OLD digest [BYTE-EXACT FAIL] confirms the move (the
    # falsifier this row's own re-record discipline requires), NEW digest [BYTE-EXACT OK] below.
    # was 41a2e98485f31420d70e248238d93a24695684dde33a04791ffbd2697ecffecd
    'cell_field_mor0': 'efadded1f951954b13f0ac297b85c981a0a05b713616c65ff5d2bc568b736a4a',   # Re-pin 2027-01-01, ED-MB-0194: men go round an enemy's end, and broken men are struck while in reach (with both switched off the old value is met); was 844eaee78440...; Re-pin 2026-12-30, card PURSUIT: the beaten are hunted after the break, and flee at the hurried pace; was 5de4ec87349f...; Re-pin 2026-12-30, ED-MB-0191: nerve failing before a charge lands, a lost line judged at the phase's end; was 7ac19f0437e0...; Re-pin 2026-12-29, cards UNIT SIZE and ARMS first part (ED-MB-0190): new arms and the measured table, flank march, broken men, exact sums; was 173b64799ac1...; Re-pin 2026-12-28, card UNIT SIZE (ED-MB-0190): both sides move, meet, strike and break together; was 191530403c30...; Re-pin 2026-12-26, approved by Jordan: each cell in contact rolls its blows (ED-MB-0167) and cells face their unit's way (ED-MB-0169); was 560fb100cf11...; B06.99 re-pin (B06.04); was 70e11b9ba59c...; B05.99 re-pin (B05.03) was 36a330416919...  # T0.mb B52.06: re-recorded once on python3.11 at PR #722; movers: PR #657 (2846ea9dc) and PR #715 (R09.mb PR 1, declared MOVER); was c28b850909c2...
    # ─── [ED-MB-0053 / plan-v2 §4a, 2026-07-29] THE FIFTH MODE — freshly recorded ───────────────
    # PER_CELL=1 + MB_CELL_MORALE=1 (grid). The other four all run at MB_CELL_MORALE=0, where the
    # three cell-morale maps are EMPTY, so they verify float-order over every per-cell map EXCEPT
    # the three whose desync motivates the ownership work. Without this entry, "if a digest moves,
    # you changed behaviour" is VACUOUS over exactly the state B1a is about to refactor — which is
    # why §4a makes this a hard gate on starting B1a rather than a nice-to-have.
    # CONTROL (§0.1 #4 — a number without one is not a measurement): this digest DIFFERS from the
    # 'cell' entry above (b42343db… vs f58a9cb4…), so the mode genuinely exercises seeded cell
    # morale rather than silently reproducing the flag-off battery. Had they matched, the fifth
    # golden would have been ceremony.
    # DETERMINISM: two consecutive runs agreed (2/2). Recorded on Linux/Python 3.11.15.
    # ⚠ Recording this REQUIRED extending the mode key (see compute() above): at MB_CELL_MORALE=1
    # the old key returned 'cell', so this run would have checked itself against the flag-OFF
    # golden — the ED-1089 shape, one flag later.
    # [ED-MB-0058, 2026-07-29] RE-RECORDED once, and this mode ALONE moved — which is the point.
    # was b42343dbd508d1e939625d9b3b80744dd1005cbc831505355d4de46540013d2b
    # between_turn_recovery routed own-morale units through set_morale, the ABSOLUTE writer that
    # flattens every cell to the unit mean; per-cell morale divergence was therefore erased once per
    # turn, which is why MB_CELL_MORALE looked inert. Now routed through pull_morale (relative), so
    # divergence survives the recovery step. CONTROL: the other four modes are byte-identical, as
    # they must be — at MB_CELL_MORALE=0 the cell-morale maps are empty and the two writers agree.
    # A fix that moved any of them would have been touching something it did not claim to.
    # [ED-IN-0187, 2026-08-14] RE-RECORDED — the ruled degree ladder; see the note above.
    # was d11cb4fb97ea19605c9034033606457a1ead7a066b3f7a0c3df98620e9769ba9
    # [ED-MB-0067 Part A, 2026-09-26, A6 — squad-engagement synthesis, missile ammunition]
    # MB_AMMO_ENABLED flips '0' -> '1' (default ON, matching this file's own flags-ON precedent;
    # an EARLIER commit of this same feature shipped it OFF on a since-retracted premise -- a
    # hand-rolled verification invocation was missing most of tools/ci_golden_modes_check.py's real
    # pin vector, so its "this sandbox can't reproduce any golden" finding never actually tested
    # what it claimed to; properly pinned, this sandbox DOES reproduce the committed golden for
    # every mode this comment touches -- see config.py's own note at MB_AMMO_ENABLED). A shooter now
    # stops contributing once its own volley pool (MB_VOLLEYS_START=10, MB_VOLLEYS_RESUPPLY=3/turn)
    # hits zero, mirroring stamina's existing per-subunit drain/resupply shape exactly.
    #
    # WHY THIS MODE ALONE, OF THE THREE tools/ci_golden_modes_check.py COVERS. Measured directly
    # (not asserted, config.py's own note at MB_VOLLEYS_START has the full trace): the battery's
    # 'ranged' row's shooter reaches 0 volleys in 15/24 seeds on THIS mode's legacy-lattice arm
    # (FIELD_MOVEMENT=0 -- engagements run long enough, 5-9 turns, to exhaust and resupply). On
    # unit_field_mor0/cell_field_mor0 (FIELD_MOVEMENT=1) the shooter fires exactly 7 shots total in
    # ALL 24 seeds regardless of battle length -- it locks into melee contact after one short
    # approach window and never re-separates into volley range again -- so ammo cannot bind there
    # and BOTH field modes are confirmed digest-IDENTICAL with the flag on vs off (re-verified with
    # the real tool, not the hand-rolled invocation the retracted premise used).
    #
    # unit_legacy_mor0/cell_legacy_mor0 (the two modes this file's own EXPECTED already does NOT
    # match, for a confirmed PRE-EXISTING and unrelated reason -- see those entries' own history
    # and ED-MB-0061/test_mass_battle_byte_exact.py's KNOWN_RED register) also move under ammo, by
    # the same legacy-arm mechanism -- but are DELIBERATELY NOT re-recorded here. Their pre-ammo
    # values were independently confirmed (clean-tree vs modified-tree digest comparison, this
    # session) to already mismatch the committed golden before this change touched anything, so a
    # locally-computed post-ammo value for either would not be a genuine re-record -- it would bury
    # an already-undiagnosed drift under a second, conflated cause. Left untouched, pending a
    # session with real reference-CI access to resolve the pre-existing drift and re-record ammo's
    # effect together, honestly, rather than separately and speculatively here.
    #
    # CONTROLS (§0.1 #4 — a number without one is not a measurement):
    #   1. Direct instrumentation (not just digest motion): eff_volleys is traced tick-by-tick
    #      across all 24 seeds of the 'ranged' row; it reaches exactly 0 in 15/24 seeds on the
    #      legacy arm, consistent with this digest's move.
    #   2. Isolated to the flag: every other pin (PYTHONHASHSEED included) held fixed between the
    #      compared runs; only MB_AMMO_ENABLED's resolved default differed.
    #   3. The other four modes' pre-ammo values were independently reproduced on a clean (stashed)
    #      tree byte-for-byte identical to this tree before the flip -- the comparison this note
    #      rests on is controlled, not a single uncontrolled sample.
    # was 4cff46a32a54ce7586f851f55a138221c39ace8e24d9c8c44aa3c1ec3902b2c6
    #
    # [A8, ED-MB-0067 Part A / ED-MB-0071, 2026-09-27] ROUT_CASCADE_FRAC default 1.0 -> 0.6 does NOT
    # move this digest either — see cell_field_mor0's note above for the mechanism and the 0.5-vs-0.6
    # correction, identical reasoning here. Confirmed by direct re-run at the shipped 0.6.
    # [ED-MB-0075 option (2), superseding row 2026-09-28] RE-RECORDED — same mechanism, same PER_CELL=1
    # scope, same "PROVABLY unaffected on PER_CELL=0" argument as cell_field_mor0's note immediately
    # above; this mode's own envelop/cannae/oblique rows trip b_fixed_other/a_fixed_other too. OLD
    # digest verified [BYTE-EXACT FAIL] before this re-record, NEW verified [BYTE-EXACT OK] after.
    # was cc6ab475a5ebedec42d551aae42be77ec3d130a1e3ddd4d2924249cfa2e616df
    # Re-pin 2026-12-27, approved by Jordan: an army is charged only for the men its cells gave (PR #941). The old value recorded a
    # miscount: of this mode's 240 trials one moves (`oblique`, seed 13), where side B's strength was 2.23 men below the men in its
    # cells; B's end strength reads 835.30, was 833.07, and the winner is unchanged.
    'cell_legacy_mor1': '88ee7a6b0441e65e1f9f27b5a85e63d54f207f1b7478fadd9960daec3a0264f9',   # Re-pin 2027-01-01, ED-MB-0194: broken men are struck while in reach (with both switched off the old value is met); was 4fce3f5f0736...; Re-pin 2026-12-30, card PURSUIT: the beaten are hunted after the break, and flee at the hurried pace; was 922be22bca27...; Re-pin 2026-12-30, ED-MB-0191: nerve failing before a charge lands, a lost line judged at the phase's end; was 3c0b75f513c7...; Re-pin 2026-12-29, cards UNIT SIZE and ARMS first part (ED-MB-0190): new arms and the measured table, flank march, broken men, exact sums; was 443ba3a9ec12...; Re-pin 2026-12-28, card UNIT SIZE (ED-MB-0190): both sides move, meet, strike and break together; was f5300edc177a...; was dfdc219486f5...; Re-pin 2026-12-26, approved by Jordan: each cell in contact rolls its blows (ED-MB-0167) and cells face their unit's way (ED-MB-0169); was 7d47f3ebb88d...; B06.99 re-pin (B06.04); was 2d5673aeeec2...; B05.99 re-pin (B05.03) was 4196b47aaee1...  # T0.mb B52.06: re-recorded once on python3.11 at PR #722; movers: PR #657 (2846ea9dc) and PR #715 (R09.mb PR 1, declared MOVER); was d1d886e4ba54...
}


def _cfg_mod():
    import modules.mass_battle.config as _cfg
    return _cfg


def _mode_key(per_cell, field_movement, cell_morale):
    """The EXPECTED-table key for one toggle configuration. Extracted so it can be tested in
    microseconds instead of by running a 4-minute battery.

    [ED-MB-0053 / plan-v2 §4a, 2026-07-29] MB_CELL_MORALE joined this key, and it had to before a
    fifth golden could be recorded at all. The key previously read only PER_CELL and
    FIELD_MOVEMENT, so a run at MB_CELL_MORALE=1 returned 'cell' and checked itself against the
    flag-OFF golden — a DIFFERENT configuration. That is precisely the ED-1089 shape the
    FIELD_MOVEMENT clause was added to close, one flag later; recording a fifth mode without
    extending the key would have rebuilt the same trap.

    Callers must pass the modules' RESOLVED toggles, never a second independently-defaulted
    os.environ.get — see compute()'s note on how that drifted once already.
    """
    # [ED-MB-0062, 2026-08-01 — Jordan's ruling on the golden-mode-matrix collision:
    # "if they are distinctly different items, then rename by distinction accordingly with
    # cells reserved for mass battle".]
    #
    # THE DEFECT WAS SUFFIX-ON-TRUE, and it is worth naming precisely because the function
    # was already injective — all 8 cube points mapped to 8 distinct strings, so no test
    # could see the problem. The key was RELATIVE, not ambiguous: a suffix appeared only
    # when a flag was ON, so absence encoded "OFF" *relative to whatever the default was at
    # recording time*. `cell` did not mean "cell-morale off"; it meant "cell-morale not
    # mentioned". Flip MB_CELL_MORALE's default to 1 — which the flags-ON directive requires
    # — and every recorded key silently changes meaning: the plain grid run starts keying
    # `cell_cm` and checks itself against the fifth mode's golden, while `cell`, `unit`,
    # `unit_field` and `cell_field` become unreachable strings no run can ever emit.
    #
    # THE TWO "CELL"S ARE DIFFERENT ITEMS, which is why renaming by distinction is the right
    # branch rather than consolidation:
    #   per_cell     — the mass-battle GEOMETRY primitive (resolution granularity). Per the
    #                  ruling, "cell" is reserved for this.
    #   cell_morale  — per-cell MORALE, a state-ownership flag that merely happens to also
    #                  operate on cells. It gets `mor`, so nothing reads as a second cell axis.
    #
    # EVERY AXIS IS NOW PRESENT WITH ITS VALUE. An absolute key cannot be re-pointed by a
    # default flip: at MB_CELL_MORALE=1 a run keys `*_mor1` and simply has no golden yet,
    # which reports honestly as missing instead of matching the wrong one. That is what makes
    # the all-flags-ON re-base RECORDABLE — this rename unblocks it rather than waiting on it.
    #
    # NO DIGEST CHANGES HERE. This renames lookup KEYS only; every recorded value is carried
    # across byte-for-byte. It is not a golden re-record and G11 does not apply.
    # [Jordan, 2026-08-14] 'grid' RENAMED TO 'legacy', because it named a mode that does not exist:
    #   "We have no 'grid' mode in mass battle. It always occurs on a coordinate field.
    #    Only the subunits can be said to be a grid."
    # FIELD_MOVEMENT defaults to 1 (hierarchy/units.py:32) — the coordinate field IS the model.
    # FIELD_MOVEMENT=0 is the pre-migration integer-lattice path (Chebyshev distance, int rounding),
    # retained ONLY as a byte-exact regression arm; validators.py:220 already called it "the legacy
    # integer path". Calling it 'grid' implied a second way the game can be played and was read that
    # way — by me, in ED-IN-0187's own commit message. The only genuine grid in mass battle is the
    # SUBUNIT's cells, which this key already calls `cell` (reserved for it by ED-MB-0062).
    # KEYS ONLY — no digest is touched; every recorded value carries across byte-for-byte.
    geometry = 'cell' if per_cell else 'unit'          # mass-battle cell (reserved, per ruling)
    movement = 'field' if field_movement else 'legacy'
    morale = 'mor1' if cell_morale else 'mor0'         # cell-MORALE, distinct from cell-GEOMETRY
    return f'{geometry}_{movement}_{morale}'


def compute():
    """mode key: 'cell'/'unit' (PER_CELL selects the geometry) + '_legacy'/'_field' (FIELD_MOVEMENT). Read
    at CALL TIME so the reported mode always matches what this process actually ran, not just PER_CELL
    -- [Stage A] before this, mode was PER_CELL-only, so a FIELD_MOVEMENT default-flip would silently
    run the field path but report/check it as plain 'unit'/'cell', comparing against the WRONG
    (grid-path) golden digest. The comparison would still fail loud (a real behaviour difference), but
    the mismatch would misleadingly read as a regression rather than "you're on the field path, check
    against unit_field/cell_field instead" -- this key naming makes that unambiguous."""
    import modules.mass_battle.hierarchy.units as _u
    # Read the RESOLVED config value, not a second, independently-defaulted os.environ.get -- the
    # latter drifted out of sync with config.PER_CELL's own default the moment gate 4 (ED-MB-0001)
    # flipped PER_CELL's default '0'->'1': a bare invocation would have run the (now-default) 'cell'
    # path while this line's own stale '0' fallback kept reporting/checking it as 'unit', silently
    # comparing against the WRONG EXPECTED entry. Same failure shape the FIELD_MOVEMENT mode-key
    # fix above already guards against -- fixed the same way, by reading the module's own resolved
    # toggle instead of re-deriving it.
    mode = _mode_key(_u.PER_CELL, _u.FIELD_MOVEMENT, _cfg_mod().MB_CELL_MORALE)
    # [ED-MB-0053 / plan-v2 §4a, 2026-07-29] MB_CELL_MORALE JOINS THE MODE KEY, and it had to before
    # a fifth golden could be recorded at all.
    #
    # Until now this key read only PER_CELL and FIELD_MOVEMENT. A run at MB_CELL_MORALE=1 therefore
    # computed mode='cell' and checked itself against the MB_CELL_MORALE=0 golden — a DIFFERENT
    # configuration — and would have reported a mismatch as a regression, or worse, silently matched
    # if the two ever coincided. That is exactly the ED-1089 shape the FIELD_MOVEMENT clause above
    # was added to close, one flag later; recording a fifth mode without extending the key would
    # have rebuilt the same trap.
    #
    # WHY A FIFTH MODE EXISTS: all four existing digests run at MB_CELL_MORALE=0, where the three
    # cell-morale maps are EMPTY. They verify float-order over every per-cell map EXCEPT the three
    # whose desync motivates the ownership work — so "if a digest moves, you changed behaviour" is
    # vacuous over precisely the state B1a is about to refactor. Read from the module's own resolved
    # toggle, never a second os.environ.get, for the reason the block above records.

    h = hashlib.new('sha256')
    for label, sa, sb, ka, kb in BATTERY:
        # sa/sb: a plain shape string (single-subunit, via make_unit/ANCHOR_MAP) or an army-builder
        # callable (_envelop_army/_refused_army) for the composed Envelopment/Refused-Flank presets
        # that replaced the retired Horseshoe/RefusedFlank shapes (LC-8). resolve_battle's shape_a/
        # shape_b positional is only consulted by reset_positions as a defensive fallback now (every
        # subunit resets to its OWN spawn position first -- see reset_positions) -- 'Line' is a safe
        # placeholder for a callable side, never actually used since build_army-built units always
        # carry a real _spawn_position.
        a_is_fn = callable(sa); b_is_fn = callable(sb)
        if not a_is_fn and (sa, TIER) not in ANCHOR_MAP:
            continue
        if not b_is_fn and (sb, TIER) not in ANCHOR_MAP:
            continue
        for s in range(N_SEEDS):
            with rngsource.using(draw.seeded(draw.H2("bat", s + SEED_BASE))):
                ua = sa('A', 'A', **ka) if a_is_fn else make_unit(sa, 'A', 'A', **ka)
                ub = sb('B', 'B', **kb) if b_is_fn else make_unit(sb, 'B', 'B', **kb)
                shape_a = 'Line' if a_is_fn else sa
                shape_b = 'Line' if b_is_fn else sb
                r = resolve_battle(ua, ub, shape_a, shape_b, ANCHOR_MAP, kind='multi', max_battle_turns=MAX_TURNS)
                h.update((label + '#' + str(s) + ':' + trial_vector(ua, ub, r) + '\n').encode())
    return mode, h.hexdigest()


def main():
    mode, digest = compute()
    print(f"DIGEST {mode} {digest}")
    if '--check' in sys.argv:
        exp = EXPECTED.get(mode)
        if digest == exp:
            print(f"[BYTE-EXACT OK] {mode} matches baseline")
            return 0
        here = '%d.%d' % sys.version_info[:2]
        other = f" -- recorded on Python {RECORDED_ON} and this is {here}, whose field digests differ: run it on {RECORDED_ON}" if here != RECORDED_ON else ''
        print(f"[BYTE-EXACT FAIL] {mode}: expected {exp}, got {digest}{other}")
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
