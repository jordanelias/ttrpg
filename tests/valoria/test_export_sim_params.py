"""
Unit tests for tools/export_sim_params.py — the typed values layer (ED-IN-0079).

Pins the two guarantees: the committed sim_params.json matches a fresh extract (drift), and every
extracted value is ANTI-FABRICATION-safe — it round-trips as a JSON literal (no synthesized values;
the extractor only reads Python literals). Runs against the live working tree.
"""
import ast
import collections
import json
import os
import sys

HERE = os.path.dirname(__file__)
TOOLS = os.path.join(HERE, '..', '..', 'tools')
ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, TOOLS)
import ci_common  # noqa: E402
import export_sim_params as esp  # noqa: E402


def test_sim_params_current():
    """Committed export == fresh extract. If this fails: run `python tools/export_sim_params.py --build`."""
    ok, msgs = esp.check()
    assert ok, "\n".join(msgs)


def test_every_value_is_a_real_literal_from_source():
    """Anti-fabrication: each record's value must equal the AST literal at its DEFINITION SITE —
    never a synthesized number. Re-extract independently and compare the value set.

    Indexed by (key, file), not by key alone. `key` is `<subsystem>.<NAME>`, so two modules in one
    subsystem that define the same constant name produce two rows with ONE key — and a dict keyed by
    `key` silently keeps whichever was walked last. That is not a weak check, it is an absent one:
    it made this test compare `mass_battle.SEED_BASE`'s bat.py row (1_000_000) against
    lanchester_signature.py's literal (2_000_000) and call the difference fabrication. (key, file) is
    unique across all rows; the pair is what the extractor actually reads."""
    # The committed side is read back from JSON (dict keys are strings); the fresh side holds the
    # source's own keys (an int-keyed dict, `FACE_NET`, sorts differently). Round-trip it so both
    # sides are compared as the file stores them.
    fresh = {(r["key"], r["file"]): json.dumps(json.loads(json.dumps(r["value"])), sort_keys=True)
             for r in esp.build()["params"]}
    committed = json.load(open(os.path.join(ROOT, 'engine', 'engine_params', 'sim_params.json')))
    for r in committed["params"]:
        site = (r["key"], r["file"])
        assert site in fresh, f"committed {r['key']} @ {r['file']} not in a fresh extract (stale/fabricated?)"
        assert json.dumps(r["value"], sort_keys=True) == fresh[site], \
            f"value drift at {r['key']} @ {r['file']} — committed != source literal"


def test_key_and_file_together_identify_one_definition_site():
    """The falsifier for the index above: if (key, file) ever stops being unique, the comparison
    silently collapses rows again and this test must say so before the drift check goes blind."""
    rows = json.load(open(os.path.join(ROOT, 'engine', 'engine_params', 'sim_params.json')))["params"]
    sites = collections.Counter((r["key"], r["file"]) for r in rows)
    dupes = {s: n for s, n in sites.items() if n > 1}
    assert not dupes, f"(key, file) is no longer unique: {dupes}"


def test_key_alone_is_known_to_collide_and_is_not_used_as_an_index():
    """Records the measured collisions so a future session does not 'simplify' the index back to
    `key`. These are real: one subsystem, one constant name, two modules, two different values."""
    rows = json.load(open(os.path.join(ROOT, 'engine', 'engine_params', 'sim_params.json')))["params"]
    by_key = collections.defaultdict(set)
    for r in rows:
        by_key[r["key"]].add(json.dumps(r["value"], sort_keys=True))
    ambiguous = sorted(k for k, v in by_key.items() if len(v) > 1)
    assert ambiguous == ['mass_battle.SEED_BASE'], (
        "the set of keys that resolve to more than one value changed: " + repr(ambiguous) +
        " — a new one means some consumer indexing sim_params.json by `key` alone is now picking a "
        "value by walk order. tools/export_game_constants.py is the one that reaches Godot."
    )


def test_the_scan_list_is_derived_and_cannot_silently_shrink(monkeypatch):
    """A-25. The scan list was a hand list of `engine` and seven
    `systems/<sub>/sim` directories; it is now `ci_common.sim_reference_roots()`, which also reads
    `modules/<name>/`. The floor is the hand list's own size, so a derivation that sees nothing — or
    that stops seeing a root after a module moves between `systems/` and `modules/` — fails here
    instead of shrinking the export while `--check` stays green over a smaller artifact (§0.1 pt 2)."""
    dirs = esp._scan_dirs()
    assert 'engine' in dirs, dirs
    assert len(dirs) >= 8, f'only {len(dirs)} sim reference roots derived: {dirs}'
    # The list is DERIVED, not a hand list that happens to match: whatever the owner returns is what
    # the exporter scans.
    planted = os.path.join(str(esp.ROOT), 'modules', 'm')
    monkeypatch.setattr(esp.ci_common, 'sim_reference_roots', lambda *a, **k: [planted])
    assert esp._scan_dirs() == ['modules/m']


def test_the_sim_reference_roots_owner_reads_modules_and_skips_pycache(tmp_path):
    """A-25, the owner's own falsifier: the live `modules/` tree cannot show the
    row is what finds it, so a temporary tree plants one. `modules/<name>/` must join the roots after `systems/*/sim`;
    `modules/__pycache__` and a plain file under `modules/` must not. Without the `('modules', '*')`
    row this fails, which the live-tree test above cannot show."""
    for d in ('engine', 'systems/s/sim', 'modules/m', 'modules/__pycache__'):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / 'modules' / 'note.txt').write_text('x')
    got = [os.path.relpath(p, tmp_path).replace(os.sep, '/')
           for p in ci_common.sim_reference_roots(str(tmp_path))]
    assert got == ['engine', 'systems/s/sim', 'modules/m'], got


def test_a_module_with_its_own_export_is_not_a_sim_reference_root(tmp_path):
    """Plan position `31b`: `modules/combat/` ships its constants through `tools/export_engine_params.py`
    (`combat_engine_v1.json`), so the owner skips it (`ci_common.MODULES_WITH_OWN_EXPORT`) and
    `sim_params.json`, the game-constants export and the fabrication check's scope read the tree as they did
    before the move. Without the skip the planted tree returns the listed module too, and on the live tree
    `export_sim_params.py --check` drifts by every module-scope constant of the combat engine."""
    listed = ci_common.MODULES_WITH_OWN_EXPORT
    assert listed, "no module is listed; this test has nothing to observe"
    for d in ('engine', 'modules/m', *(f'modules/{n}' for n in listed)):
        (tmp_path / d).mkdir(parents=True)
    got = [os.path.relpath(p, tmp_path).replace(os.sep, '/')
           for p in ci_common.sim_reference_roots(str(tmp_path))]
    assert got == ['engine', 'modules/m'], got
    live = {os.path.relpath(p, ROOT).replace(os.sep, '/') for p in ci_common.sim_reference_roots(ROOT)}
    for name in listed:
        assert os.path.isdir(os.path.join(ROOT, 'modules', name)), f'modules/{name} is listed and does not exist'
        assert f'modules/{name}' not in live, live


def test_count_matches_records():
    d = json.load(open(os.path.join(ROOT, 'engine', 'engine_params', 'sim_params.json')))
    assert d["count"] == len(d["params"])


def test_the_season_settings_are_exported_and_a_rename_cannot_empty_them(tmp_path):
    """B03.14 (CI-04). Every `Fixtures` keyword of `DEFAULT_FIXTURES` whose value is a literal is a row
    `engine.season.settings.<name>`, so the port reads the season's settings from a typed artifact with a
    blocking round-trip (CLAUDE.md §5). The rename case is the falsifier of the count: a source with no
    `DEFAULT_FIXTURES` call must RAISE, not yield a smaller artifact that still checks green (§0.1 pt 2)."""
    sys.path.insert(0, ROOT)
    from engine.season.data.fixtures import DEFAULT_FIXTURES
    rows = json.load(open(os.path.join(ROOT, 'engine', 'engine_params', 'sim_params.json')))["params"]
    settings = [r for r in rows if r["module"] == "engine.season.settings"]
    by_key = {r["key"]: r for r in settings}
    assert "engine.season.settings.pool_default" in by_key, "no pool_default setting row"
    assert by_key["engine.season.settings.pool_default"]["value"] == DEFAULT_FIXTURES.get("pool_default")
    assert len(settings) >= 90, len(settings)
    assert all(r["file"] == "engine/season/data/fixtures.py" for r in settings)
    assert all(r["key"] == "engine.season.settings." + r["name"] for r in settings)
    renamed = tmp_path / "fixtures.py"
    renamed.write_text("DEFAULT_SETTINGS = Fixtures(pool_default=2)\n")
    import pytest
    with pytest.raises(ValueError):
        esp._setting_rows(renamed)

    # B03.15 (CI-05): the realm's arms are rows too, `engine.season.realm.<param>`: every `build_realm`
    # parameter whose default is a literal (`seed` and the seven booleans; `cap` and `fixtures` default to
    # None, which `_literal` cannot tell from a non-literal, so they are skipped). The values are the
    # shipped defaults as the signature has them; `cast_attributes` ships True since B11 lane A (the item's
    # L-08 reading, False, is the control arm), `foreign` True; `wound` (False) is the realm arm B12a.07 added: it mints the Calamity's source Site.  `tensions` (True since B98.28; False is the control arm) is the realm arm B12b.45 added.  `seed_holders` (True) is the realm arm B38.04 added.
    import inspect
    from engine.season.boot.realm import build_realm
    arms = {r["key"]: r for r in rows if r["module"] == "engine.season.realm"}
    sig = inspect.signature(build_realm).parameters
    literal_defaults = {n: p.default for n, p in sig.items() if isinstance(p.default, (bool, int, str, float))}
    assert set(literal_defaults) == {"seed", "from_roster", "goals", "goals_complete", "foreign", "guards",
                                     "acquaintances", "cast_attributes", "wound", "tensions", "seed_holders"}, sorted(literal_defaults)
    assert set(arms) == {"engine.season.realm." + n for n in literal_defaults}, sorted(arms)
    for n, v in literal_defaults.items():
        assert arms["engine.season.realm." + n]["value"] == v, n
    assert arms["engine.season.realm.cast_attributes"]["value"] is True
    assert arms["engine.season.realm.foreign"]["value"] is True
    assert all(r["file"] == "engine/season/boot/realm.py" for r in arms.values())
    renamed.write_text("def build_world(seed=0):\n    pass\n")
    with pytest.raises(ValueError):
        esp._realm_arm_records(renamed)
