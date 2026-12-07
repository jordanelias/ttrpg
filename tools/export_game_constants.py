#!/usr/bin/env python3
"""Emit the numbers the Godot port must agree with, keyed by the port's own constant names.

WHY THIS EXISTS.

`engine/` and `references/` are the root that `systems/` stems from (Jordan, 2026-08-20). Measured
the same day, they were the root of nothing that ships: this repository generates five parameter
files under `engine/engine_params/`, each behind a blocking round-trip check, and
`jordanelias/valoria-game` reads **zero bytes** of any of them. A grep across that repo for
`engine_params`, `key_types.json`, `combat_engine_v1.json` or `params_tables` returns nothing; its
only runtime `FileAccess`/`JSON.parse` sites are scene telemetry. All ~200 constants in
`systems/util/Constants.gd` are hand-transcribed, and no gate in either repo can observe the drift.

This file is the writer half of the bridge. `valoria-game/tools/check_constants_parity.py` is the
reader half, and the pair is the fourth instance of the generate + blocking `--check` pattern that
`export_key_types.py` (ED-IN-0136) and `export_engine_params.py` already run.

WHAT THIS DOES NOT DO — and this is the whole design.

**It does not match by name.** A first pass that did was written and thrown away: bare-name matching
across the two repos produced SIX divergences, and adversarial re-checking found that *none of them
were real*. Four came from near-name guessing (`MOMENTUM_MAX` vs the kernel's `M_MAX`; `OB_CAP` vs
`SEIZURE_OB_CAP`) and two from exact-name collisions where the same word names different quantities
(below). Meanwhile the two divergences that ARE real share no name with anything and would have been
missed entirely. A number without a control is not a measurement (CLAUDE.md §0.1 pt 4), and a name
whose meaning is not idempotent across surfaces is a trap (§4).

So every pair in MAPPING was confirmed BY HAND against both call sites, COLLISIONS records the
near-misses so the next session cannot re-derive them, and DIVERGENCES records real disagreements
that need a ruling rather than a value copy.

It also composes rather than re-extracts: the values come from `sim_params.json` and
`combat_engine_v1.json`, which are already generated from the Python owners by their own exporters;
`engine_series` is the one value read from a file this tool does not generate,
`references/engine_series.yaml` (ED-GO-0002), its one owner.
Adding a third extractor here would re-commit the duplication §8 forbids.

Usage:
    python3 tools/export_game_constants.py           # write engine/engine_params/game_constants.json
    python3 tools/export_game_constants.py --check   # re-derive and diff vs committed (exit 1 on drift)
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_common  # noqa: E402

REPO = ci_common.REPO
OUT = os.path.join(REPO, 'engine', 'engine_params', 'game_constants.json')

# GD constant name -> fully qualified owner key in sim_params.json / combat_engine_v1.json.
# EVERY pair here was confirmed by reading both call sites. Never add one by name similarity.
MAPPING = {
    'TN_STANDARD':                   'engine.dice_engine.TN_STANDARD',
    # COMBAT_POOL_MINIMUM re-pointed at plan position PC-12 from the retired v30 owner
    # (`systems/combat/sim/combat.py` COMBAT_POOL_MIN, deleted) to the typed owner `modules/combat/core.py`
    # POOL_FLOOR, by the QUALIFIED key (not the first-section-wins alias). Hand-confirmed: it is the
    # combat-pool minimum, max(POOL_FLOOR, faculty + BASE_POOL) (`history` until CR-85); both agree at 5 (see COLLISIONS['POOL_FLOOR']).
    # As the FLOOR only: the pools floored differ (port Agi*2 + History + 3, less 1 per wound, floored again at
    # systems/engine/CombatLogic.gd:72; oracle faculty + 6 (History + 6 until CR-85), wounds as the bilateral Ob), the model gap module_contracts.yaml:925 records.
    'COMBAT_POOL_MINIMUM':           'combat.core.POOL_FLOOR',
    # WEAPON_TN_BASE LEFT THIS TABLE at plan position PC-12. Its Python owner was the same retired v30
    # module (`WEAPON_TN_BASE` = 7; its WEAPON_TN_MOD matrix shifting TN 5-8 was already deleted), and TN is
    # always 7 (ED-IN-0196, Jordan 2026-08-25), so no oracle constant is left to pair; the port's still-varying TN is
    # DIVERGENCES['weapon_tn_modifiers']. Same treatment as the COHERENCE_* rows: a retired owner leaves.
    # COHERENCE_START / _MAX / _MIN / _FRACTURED_THRESHOLD LEFT THIS TABLE at position 27 (WR-SCOPE,
    # 2026-09-29). Their Python owners were the retired 10-0 depleting track, and the oracle now
    # models Coherence as a distance with two quantities (systems/threadwork/sim/coherence.py), so
    # no Python constant is the same quantity as any of the four. Pairing them to the new constants
    # by name would be exactly the matching this file forbids; the disagreement is recorded in
    # DIVERGENCES['coherence_bands'] instead, where it is a model difference and not a value copy.
    'KNOT_FORMATION_TN':             'fieldwork.KNOT_FORMATION_TN',
    'KNOT_FORMATION_OB':             'fieldwork.KNOT_FORMATION_OB',
    'SEASONS_PER_YEAR':              'overview.SEASONS_PER_YEAR',
    # OB_FLOOR (`factions.OB_FLOOR`) and CI_START (`overview.CI_STARTING`) LEFT THIS TABLE at plan position `29b`
    # (2026-10-01). Their Python owners were `systems/factions/sim/faction_action.py` and
    # `systems/overview/sim/ci_track.py`, both deleted with the faction layer and the CI clock (no season
    # analogue). Same treatment as VICTORY_SUSTAIN_SEASONS below: an owner that retired leaves the table rather
    # than being re-pointed by name, and the parity reader (`valoria-game/tools/check_constants_parity.py`,
    # not visible from here) simply has no oracle value for either constant.
    # VICTORY_SUSTAIN_SEASONS LEFT THIS TABLE at plan position `28-iii` (SPINE-DELETE, 2026-10-01). Its
    # Python owner, `engine.autoload.SUSTAIN_SEASONS`, lived in `engine/autoload/victory.py`, which was
    # deleted (the retired oracle modelled no ending; the season loop reports `endings` since v9 IN-27 --
    # `H-176` in engine/season/hole_register.yaml -- and carries no sustain count). Same
    # treatment the four COHERENCE_* pairs got above: an owner that retired leaves the table rather than
    # being re-pointed by name. The port's own constant is untouched by this repo; the parity reader
    # (`valoria-game/tools/check_constants_parity.py`) simply has no oracle value to compare it to.
}

# Pairs that LOOK like matches and are NOT. Recorded so the next session does not re-derive them
# and "fix" a value that was never wrong. Each entry: why the two names are different quantities.
COLLISIONS = {
    'POOL_FLOOR': {
        'python_name': 'combat.core.POOL_FLOOR',
        'python_value': 5,
        'gd_value': 1,
        'reason': "Different quantities sharing a word. modules/combat/core.py POOL_FLOOR is the "
                  "COMBAT POOL minimum, used as max(POOL_FLOOR, faculty + BASE_POOL) — the game "
                  "calls that COMBAT_POOL_MINIMUM, and MAPPING pairs the two by this qualified key; they "
                  "AGREE at 5. The game's POOL_FLOOR (a different constant) is the "
                  "universal dice-pool floor applied by RollContext.effective_pool() (RollContext.gd:26). "
                  "Not a divergence.",
    },
    'MOMENTUM_MAX': {
        'python_name': 'engine.dice_engine.M_MAX',
        'python_value': 1.5,
        'gd_value': 4,
        'reason': "M_MAX is the kernel's tanh multiplier ceiling (sigma_leverage), not a Momentum cap. "
                  "Momentum 0-4 has no scalar owner in engine/ today. Not a divergence.",
    },
    # OB_CAP (vs `settlements.SEIZURE_OB_CAP`, -4) LEFT THIS TABLE at plan position `29c` (2026-10-01): the
    # look-alike was `systems/settlements/sim/infrastructure.py`'s mass-seizure Ob modifier bound, deleted with
    # that tree, so there is no Python constant of that name left to mistake for the port's OB_CAP.
}

# Real disagreements between the oracle and the port. These are NOT closed by copying a number —
# each is a model difference that needs a ruling. The parity checker reports them and does not fail
# on them; an entry leaves only by a ruling or a port alignment, never by a value copy.
DIVERGENCES = {
    'accord_range': {
        'engine': "NO accord state. The Accord clock has no season analogue (ED-WR-0011 option A); "
                  "`game_state.py` (its continuous 0.5-7.0 float and ACCORD_MAP) and `victory.py` were "
                  "deleted at plan positions 28-iii and 29b. The last accord helper, "
                  "`canonical_accord` (engine/substrate/canon_buckets.py), had no production reader "
                  "once systems/world/sim/npe.py was deleted at plan position 29d, and was deleted "
                  "itself at 29d-ii: the engine holds no accord code at all.",
        'port':   "accord is an INTEGER clamped to [0, 3] (Constants.gd:144-145, cited to "
                  "peninsular_strain_v30 §2), registered and clamped as a tracker "
                  "(SettingState.gd:34,82).",
        'why_it_matters': "The port still carries an accord tracker the oracle no longer models, so "
                          "there is no oracle value to match and none to correct it against.",
        'needs': 'port alignment (CLAUDE.md §6: a port never corrects its oracle) — the oracle holds '
                 'no accord model to port from',
    },
    'weapon_tn_modifiers': {
        'engine': "TN is always 7 (ED-IN-0196, Jordan 2026-08-25): no weapon axis shifts it. The v30 "
                  "owner that carried WEAPON_TN_BASE (systems/combat/sim/combat.py) was "
                  "deleted at plan position PC-12; the oracle holds no per-weapon TN.",
        'port':   "TN still VARIES by weapon, 5 to 8 (valoria-game resources/data_types/WeaponData.gd:30-38 and scenes/containers/combat/CombatLogic.gd:65-70), "
                  "with WEAPON_TN_BASE declared by hand in systems/util/Constants.gd.",
        'why_it_matters': "The port implements a per-weapon TN the ruling removed, so a fight resolves at "
                          "a different target number there than in the oracle; the port's base plus modifiers has "
                          "no single oracle constant to compare against.",
        'needs': 'port alignment (CLAUDE.md §6: a port never corrects its oracle) — TN is 7 for every weapon',
    },
    'coherence_bands': {
        'engine': "Coherence is a DISTANCE from the human equilibrium (0 = on it), held as TWO "
                  "quantities: a resting point that moves out only by permanent set, and elastic "
                  "displacement that recovers (canon/philosophy/07_drift.md §7.1). Four displacement "
                  "bands read PRESENT displacement — Stable, Dissonant >= DISPLACEMENT_DISSONANT_LOW, "
                  "Fragmented >= DISPLACEMENT_FRAGMENTED_LOW, Fractured >= DISPLACEMENT_FRACTURED_LOW — "
                  "and the terminal 'Coherence failure' reads the RESTING point leaving the human band "
                  "(> HUMAN_BAND_LIMIT). No Severed band; nothing depletes "
                  "(systems/threadwork/sim/coherence.py, CoherenceState.band).",
        'port':   "The retired 10-0 DEPLETING track: the four COHERENCE_* constants MAPPING paired "
                  "until 2026-09-29 (START 10, MAX 10, MIN 0, FRACTURED_THRESHOLD 2 — the values last "
                  "exported for parity; not re-read from the port here), and FOUR bands with TOP-edge "
                  "encoding: DISSONANT_THRESHOLD=6, FRAGMENTED_THRESHOLD=4, FRACTURED_THRESHOLD=2, "
                  "SEVERED_THRESHOLD=0 (Constants.gd:54-57).",
        'why_it_matters': "Different state models, not different numbers: the port has one quantity "
                          "that runs down, the oracle two that measure distance outward, with "
                          "different remedies. No port constant pairs with an oracle constant, which "
                          "is why the four COHERENCE_* pairs left MAPPING at position 27 (2026-09-29) "
                          "rather than being re-pointed by name.",
        'needs': 'port rebuild to the ruled two-quantity model (ED-WR-0010, RULINGS.md Batch 8-9) — '
                 'a model port, not a value copy (CLAUDE.md §6: a port never corrects its oracle)',
    },
}


def _load_sources():
    """Flatten the two committed exports into {qualified_key: value}. Composes; does not re-extract.

    A sim_params key is `<subsystem>.<NAME>`, which is NOT unique: two modules in one subsystem that
    define the same constant name emit two rows under one key. `vals[key] = value` then keeps
    whichever the extractor walked last — so the value that crosses into Godot would be chosen by
    directory order. `mass_battle.SEED_BASE` is a live instance (bat.py 1_000_000,
    lanchester_signature.py 2_000_000). Rather than pick, such a key is withheld: it is never a
    valid owner, so any MAPPING entry naming it fails loudly in build() instead of shipping a
    coin-flip. Keys whose rows all agree are unambiguous and are kept."""
    vals = {}
    seen = {}
    ambiguous = set()
    sp = json.load(open(os.path.join(REPO, 'engine', 'engine_params', 'sim_params.json')))
    for p in sp['params']:
        if p['kind'] != 'table' and isinstance(p['value'], (int, float, bool)):
            if p['key'] in seen and seen[p['key']] != p['value']:
                ambiguous.add(p['key'])
            seen[p['key']] = p['value']
            vals[p['key']] = p['value']
    for k in ambiguous:
        del vals[k]
    _AMBIGUOUS.clear()
    _AMBIGUOUS.update(ambiguous)
    ce = json.load(open(os.path.join(REPO, 'engine', 'engine_params', 'combat_engine_v1.json')))
    for section, body in ce['sections'].items():
        if not isinstance(body, dict):      # a list section (B42.04's `round_choices`, a line of text per choice) holds no constant
            continue
        for k, v in body.items():
            if isinstance(v, (int, float, bool)):
                vals[f'combat.{section}.{k}'] = v
                vals.setdefault(f'combat.{k}', v)   # unqualified alias, first section wins
    return vals


SERIES_YAML = os.path.join(REPO, 'references', 'engine_series.yaml')


def _engine_series(path=SERIES_YAML):
    """The ruled engine series, read from its one owner (`references/engine_series.yaml`, ED-GO-0002).
    This exporter holds no literal of it. Refuses, naming the file, when the key is absent or not a string."""
    import yaml
    name = os.path.relpath(path, REPO)
    try:
        with open(path, encoding='utf-8') as fh:
            doc = yaml.safe_load(fh)
    except (OSError, yaml.YAMLError) as exc:
        raise SystemExit(f"{name}: cannot be read ({exc}); it is the one owner of engine_series.")
    value = doc.get('engine_series') if isinstance(doc, dict) else None
    if not isinstance(value, str) or not value:
        raise SystemExit(f"{name}: key `engine_series` is absent or not a string.")
    return value


#: Keys withheld by the most recent _load_sources() because two definition sites disagree on the
#: value. Populated by _load_sources; read by build() to give the right diagnosis for a missing key.
_AMBIGUOUS: set = set()


def build():
    src = _load_sources()
    missing = sorted(k for k in MAPPING.values() if k not in src)
    if missing:
        collided = [k for k in missing if k in _AMBIGUOUS]
        raise SystemExit(
            "MAPPING names owners that no exporter emits: " + ", ".join(missing) +
            "\nEither the owner moved (fix the key) or its exporter stopped emitting it (fix that first)."
            + ("\nOf those, these resolve to MORE THAN ONE value in sim_params.json and were withheld "
               "rather than guessed: " + ", ".join(sorted(collided)) +
               ". Name the definition site you mean — do not let walk order pick." if collided else "")
        )
    return {
        '_generated': (
            'GENERATED by tools/export_game_constants.py from engine/engine_params/sim_params.json + '
            'combat_engine_v1.json, and engine_series from references/engine_series.yaml. NEVER hand-edit: regenerate and commit together. Read by '
            'valoria-game/tools/check_constants_parity.py, which is the reader half of the bridge.'
        ),
        'schema_version': 2,
        'engine_series': _engine_series(),
        'contract': (
            'MAPPING pairs are hand-confirmed against BOTH call sites and are the only pairs the parity '
            'checker may fail on. COLLISIONS are name look-alikes that are NOT the same quantity — never '
            'promote one into MAPPING without reading both call sites. DIVERGENCES are real model '
            'disagreements that need a ruling, not a value copy; the checker reports them, and an entry '
            'leaves only by a ruling or a port alignment.'
        ),
        'constants': {gd: src[key] for gd, key in sorted(MAPPING.items())},
        'owners': dict(sorted(MAPPING.items())),
        'collisions': COLLISIONS,
        'divergences': DIVERGENCES,
    }


def main(argv):
    data = build()
    text = json.dumps(data, indent=2, sort_keys=False) + '\n'
    if '--check' in argv:
        if not os.path.exists(OUT):
            print(f'[game-constants] MISSING {os.path.relpath(OUT, REPO)} — run without --check.')
            return 1
        if open(OUT).read() != text:
            print(f'[game-constants] DRIFT — {os.path.relpath(OUT, REPO)} is stale. '
                  f'Run: python3 tools/export_game_constants.py')
            return 1
        print(f'[game-constants] OK — {len(data["constants"])} constant(s), '
              f'{len(data["collisions"])} recorded collision(s), '
              f'{len(data["divergences"])} open divergence(s).')
        return 0
    with open(OUT, 'w') as fh:
        fh.write(text)
    print(f'[game-constants] wrote {os.path.relpath(OUT, REPO)} — {len(data["constants"])} constant(s).')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
