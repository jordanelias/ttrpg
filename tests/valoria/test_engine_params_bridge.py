"""THE INVARIANT S5 EXISTS TO REACH, made enforceable (plan S5e, 2026-08-22).

`proposals/2026-08-21-execution-order-v1.md` §2 states the target in a paragraph: an AUTHORED
surface under `references/` is cooked by ONE exporter behind a blocking `--check` into ONE artifact
under `engine/engine_params/`, read by ONE leaf under `engine/substrate/`. Nothing else parses the
authored surface; nothing else reads the artifact.

⚠ THAT SENTENCE IS NOT TRUE OF THE TREE TODAY, AND THIS FILE SAYS SO RATHER THAN ASSERTING IT.
Written as a hard invariant it would be RED ON ARRIVAL — `key_types.json`'s one reader is not a leaf,
`descriptor_registry.yaml` has six parsers in tools/, `module_contracts.yaml` eleven — and a gate that is
red on arrival gets deleted by the next session, which loses the check entirely (`CLAUDE.md` §0.2's
"a hard assertion would be red on arrival" is the same reasoning the seam ratchet is built on).

So it splits the claim by what is actually true:

  * ONE WRITER PER ARTIFACT is true today, so it is a HARD assertion. This is the half that matters
    most for the port: two tools writing one cooked file is how the bridge acquires a silent second
    owner and starts drifting.
  * READERS and PARSERS are RATCHETS. Each declared set can only shrink. A new ad-hoc reader of a
    cooked artifact, or a new tool parsing an authored surface directly instead of going through
    the exporter, fails immediately; removing one is banked by editing the map here.

SUBJECT, under `CLAUDE.md` §0.1 pt 5: `engine/engine_params/` is the bridge the Godot port is
generated against and the set of files `engine/` reads AT IMPORT — delete one and the engine does
not start. That is the game, not this repository's process. It scans `tools/` because that is where
the writers live, but its subject is the runtime input, which is the same carve-out
`test_descriptors_runtime.py` rides (plan §3a: an exporter is a build step of L0, because its
output is a runtime input).

It replaces the retired `single_owner_check.py` for this one surface, and deliberately not for the
tree at large — that generality is what made the old checker apparatus about apparatus.
"""
from __future__ import annotations

import ast
import collections
import functools
import importlib
import json
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[2]
PARAMS = REPO / 'engine' / 'engine_params'

#: {artifact -> modules under engine/ that BIND its path at runtime}. Measured, not assumed: an
#: earlier draft of this file listed `key_types.json` with three readers and `params_tables.yaml`
#: with two, on the strength of a grep that could not tell a path construction from a docstring
#: mentioning the filename. Three bindings exist in the whole of `engine/` (the three entries below),
#: and each is already the target shape: one substrate leaf per artifact.
#:
#: `params_tables.yaml` had NO runtime binding — `dice_engine.py` and `sigma_leverage.py` only cited
#: it in prose — so it was a tracked file with no runtime reader, which is why it was absent here
#: rather than listed with an empty set. It was retired at DEF-9 (`FORK:` row).
#:
#: SHRINK-ONLY toward one substrate leaf each.
ENGINE_READERS = {
    'composition.json': {'engine/substrate/composition.py'},
    'descriptors.json': {'engine/substrate/descriptors.py'},
    # CP-T03-03: the `kit` section (weapon keys, armour tiers, the Combatant's default kit) and `attributes.end.default`
    # (a fight's Endurance default, B04.14) have one leaf reader. The other sections (`cfg`, `core`) and the rest of
    # `attributes` are read by no engine module and stay that way.
    'combat_engine_v1.json': {'engine/substrate/combat_kit.py'},
    # ⚠ `world_initial_state.json` STOOD HERE and is GONE (plan position `29d-ii`, 2026-10-01): its one
    # reader, `engine/substrate/world_initial_state.py`, lost its last production importer when
    # `systems/world/sim/npe.py` retired at `29d`, so the leaf, its exporter, its source and the
    # artifact retired together (`FORK:fd321c81`). Banked in this commit, as this set asks.
    # ⚠ `key_types.json` STOOD HERE and is GONE (2026-09-16, ED-IN-0232). It was the one entry that
    # was not a leaf — `echo_transport` built the path itself and handed it to `TypeRegistry.load`,
    # so the Key vocabulary had one reader and no `engine/substrate/` owner. The recorded fix was a
    # `substrate/key_types.py` leaf; what happened instead is that Jordan retired the substrate, so
    # the artifact, its reader and the anomaly went together. Every remaining entry is a leaf, which
    # is the shape this set was always aiming at — reached by subtraction, not by migration.
}

#: {authored surface -> tools that PARSE it}. SHRINK-ONLY, toward the exporter alone.
#: `world_initial_state.yaml`, which had exactly one parser and was the worked example of the target
#: state, retired at plan position `29d-ii` (`FORK:fd321c81`) with the leaf that read its artifact, so
#: no surface in this table is at the target today.
#: `module_contracts.yaml` is the furthest away — a multi-purpose registry whose `modules:` block
#: predates `composition_roles:` and feeds the generated indexes. As of 2026-08-24 it finally HAS an
#: exporter (`tools/export_module_contracts.py`), so its ten other parsers are a migration backlog
#: with a destination rather than an unavoidable census. See the note on its entry below.
AUTHORED_PARSERS = {
    'descriptor_registry.yaml': {'tools/export_descriptors.py',
                                 'tools/ci_names_consistency.py',
                                 'tools/definitions_store.py',
                                 'tools/descriptor_registry.py',
                                 'tools/quantity_registry.py',
                                 'tools/registry.py'},
    # ⚠ THE EXPORTER IS GONE AGAIN, AND THAT IS A LOSS, NOT A TIDY-UP (2026-09-16, ED-IN-0232).
    # From 2026-08-24 this registry finally had one: `tools/export_module_contracts.py` cooked the
    # emits:/consumes: INTERFACE into `engine/engine_params/module_contracts.json`, which made the
    # other parsers a migration BACKLOG with a destination instead of a census. That interface was
    # the Key bus's declaration and retired with the substrate, so the exporter had nothing left to
    # cook and went with it — along with `build_contract_index.py` and `build_key_graph.py`, whose
    # whole subject was the registry<->Key-type join. `module_contracts.yaml` is back to having no
    # exporter and no destination for a new reader. It is recorded here rather than in a finding
    # because this set is where the next person will look.
    # `tools/build_execution_map.py` and `tools/trace_execution_phases.py` REMOVED 2026-09-29
    # (plan position `28-i`, M5) — GOOD, banked the same commit this test's own docstring asks
    # for: both tools retired in full (the execution-map cluster; `FORK:6f740d9`,
    # `references/restructure_ledger.md`), so neither parses anything any more.
    'module_contracts.yaml': {'tools/export_composition.py',
                              'tools/build_engine_atlas.py',
                              'tools/ci_quantity_vocabulary_check.py',
                              'tools/m1_acceptance.py'},
}

_PATHISH = re.compile(r"(os\.path\.join|Path\(|open\(|load_yaml|safe_load|read_text|/ ['\"])")
#: A name bound to a string literal — `_PATHS = ('references/x.yaml',)`, `SRC = '...'`.
_BINDING = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\s*(?::[^=]+)?=\s*[\(\[]?\s*['\"]")
# B03.68: `export_engine_params.py` has a second output, bound as `THREADWORK_OUT_PATH`; a `<NAME>_OUT_PATH` is one too.
_OUT_BINDING = re.compile(r"^\s*(?:[A-Z_]+_OUT_PATH|OUT|OUT_PATH|DEST|TARGET)\s*=.*$", re.M)


def _artifacts():
    return sorted(p.name for p in PARAMS.iterdir() if p.is_file())


def _py(*roots):
    for root in roots:
        for p in sorted((REPO / root).rglob('*.py')):
            rel = p.relative_to(REPO).as_posix()
            if '__pycache__' in rel or '/tests/' in rel or rel.startswith('engine/tests/'):
                continue
            yield rel, p.read_text(encoding='utf-8')


def _writers():
    """A tool WRITES an artifact when it binds it as its output path, or opens it for writing."""
    found = collections.defaultdict(set)
    for rel, txt in _py('tools'):
        for a in _artifacts():
            if a not in txt:
                continue
            if any(a in m.group(0) for m in _OUT_BINDING.finditer(txt)) or \
                    re.search(rf"open\([^)]*{re.escape(a)}[^)]*['\"]w['\"]", txt):
                found[a].add(rel)
    return found


@functools.lru_cache(maxsize=None)
def _quoted(name):
    """The name appearing inside a string literal, at the end or after path separators."""
    return re.compile(r"['\"][^'\"]*" + re.escape(name) + r"['\"]")


def _readers_under(root, names):
    """Modules under `root` that BIND one of `names` as a path — not ones that mention it.

    The distinction is the whole reliability of this file. A filename appears in docstrings,
    provenance comments and error messages all over the tree; what matters is whether the module
    constructs a path to it. So a line counts only when it holds the name as a STRING LITERAL and
    it, or the line above it, is a path construction. That two-line window is what catches
    `_PATH = (Path(...)\n  / "engine" / "engine_params" / "key_types.json")`.
    """
    found = collections.defaultdict(set)
    for rel, txt in _py(root):
        lines = txt.splitlines()
        for i, ln in enumerate(lines):
            stripped = ln.strip()
            if stripped.startswith('#'):
                continue
            for n in names:
                # The name must be INSIDE a string literal, but it need not be the WHOLE literal:
                # `_load_yaml('references/module_contracts.yaml')` binds the path in one piece, and
                # requiring a quote immediately BEFORE the name missed every reader written that
                # way -- nine parsers were declared for module_contracts.yaml while
                # build_execution_map.py, which opens it on one line, went uncounted. Corrected
                # 2026-08-23 (plan S5c), where that count IS the step's success criterion and an
                # undercount would have read as a win. A closing quote is still required, so a
                # bare mention in prose or a docstring still does not match.
                if not _quoted(n).search(ln):
                    continue
                context = ' '.join(lines[max(0, i - 1):i + 1])
                # A module-level BINDING of the name counts too, even with no path call in
                # sight. tools/descriptor_registry.py:16 is `_PATHS = ('references/
                # descriptor_registry.yaml',)` with its `open(p)` eight lines below, so the
                # two-line window could not see it and the file's own headline count of
                # "five parsers" was wrong -- six, in tools/ alone. Found by an adversarial
                # pass 2026-08-23, and it is the SAME blind-spot class the regex fix above
                # had just claimed to close: one guard, corrected twice in one day, which is
                # the argument for the pass rather than against the guard.
                #
                # This does not admit prose, because `_quoted` still requires the closing
                # quote immediately after the name: `_MSG = 'see references/x.yaml for ...'`
                # does not match, and that case is mutation-verified below.
                if _PATHISH.search(context) or _BINDING.match(stripped):
                    found[n].add(rel)
    return found


def test_every_cooked_artifact_has_exactly_one_writer():
    """HARD. Two tools writing one artifact is how the bridge acquires a second owner: each
    regenerates from a different source, the last one to run wins, and `--check` passes for
    whichever ran last. There is no ratchet here because the property holds today."""
    writers = _writers()
    problems = []
    for a in _artifacts():
        w = writers.get(a, set())
        if len(w) != 1:
            problems.append(f'{a}: {len(w)} writer(s) {sorted(w) or "(none)"}, expected exactly 1')
    assert not problems, 'engine_params writer defects:\n  ' + '\n  '.join(problems)


def test_the_writer_scan_is_not_vacuous():
    """§0.1 pt 2 — "every artifact has one writer" is also what a scan that finds nothing reports
    for an empty artifact list. Pin that the scan sees the real surface."""
    arts = _artifacts()
    assert len(arts) >= 7, f'only {len(arts)} artifacts found — the walk is broken'
    writers = _writers()
    assert writers.get('composition.json') == {'tools/export_composition.py'}, writers.get('composition.json')


def test_no_new_engine_reader_of_a_cooked_artifact():
    """RATCHET, shrink-only. The target is one leaf under `engine/substrate/` per artifact; what is
    pinned is that the set does not GROW. A module reading a cooked artifact directly instead of
    through its leaf is the ad-hoc-reader decay this whole pattern exists to prevent."""
    actual = _readers_under('engine', list(ENGINE_READERS))
    problems = []
    for a, declared in ENGINE_READERS.items():
        found = actual.get(a, set())
        for extra in sorted(found - declared):
            problems.append(f'{a}: NEW engine reader {extra} — read it through its substrate leaf, '
                            f'or declare it here deliberately with a reason')
        for gone in sorted(declared - found):
            problems.append(f'{a}: {gone} no longer reads it — GOOD, remove it from ENGINE_READERS '
                            f'in this same commit so the progress is banked')
    assert not problems, 'engine_params reader drift:\n  ' + '\n  '.join(problems)


def test_no_new_parser_of_an_authored_surface():
    """RATCHET, shrink-only. Every tool that parses an authored surface directly is a second reader
    of a file the exporter is supposed to own. `module_contracts.yaml` has TEN IN `tools/`
    (`world_initial_state.yaml`, which had exactly one and was the worked example, retired at `29d-ii`).

    ⚠ THAT SCOPE QUALIFIER IS LOAD-BEARING AND WAS MISSING. This test only ever walks `tools/`,
    so every number it reports is a tools/-scoped number, and an unqualified "ten" reads as the
    distance to §2's target state when it is roughly half of it. MEASURED 2026-08-23 with this
    file's own detector: `tools/` 10, `skills/` 6, `tests/` 5 — twenty-one repo-wide. The
    `skills/valoria-vector-audit/scripts/` cluster is six real path bindings, not mentions.
    (An adversarial pass put the figure at nineteen and named two more files,
    `contract_adjudicator.py` and `contract_flowchart.py`; both were re-checked and neither
    parses the file — the adjudicator is HANDED already-parsed contracts by
    `build_contract_index.py:129`, which is the pattern this test wants, not a violation of it.)

    The walk is not widened here, deliberately: `skills/` is a different retirement question and
    ratcheting it in this commit would bind a decision nobody has taken. The number is recorded
    so the next session sees the real distance instead of the flattering one.

    ⚠ S5C DID NOT REDUCE THAT TEN, AND SAYING SO IS THE POINT. An earlier draft of this docstring
    read "has nine and is what S5c is for", which was wrong twice over. Nine was an undercount --
    the detector above could not see a reader that names the file in one full-path literal, so
    `build_execution_map.py` went uncounted until S5c corrected the regex. And S5c was never going
    to move this number: it retired a DIFFERENT authored surface (`wiring_manifest.yaml`, four
    parsers plus a fifth that read module_contracts by raw regex), and three of those four already
    parsed this file, so the count stayed flat while one whole registry left the tree. A ratchet
    that had been graded on "did the number go down" would have scored that as failure.

    The number this step actually moved is the count of authored surfaces, which is not what this
    test watches. Recorded here so the next session does not read a flat ten as a stalled step."""
    actual = _readers_under('tools', list(AUTHORED_PARSERS))
    problems = []
    for src, declared in AUTHORED_PARSERS.items():
        found = actual.get(src, set())
        for extra in sorted(found - declared):
            problems.append(f'{src}: NEW parser {extra} — go through the exporter, or declare it '
                            f'here with a reason')
        for gone in sorted(declared - found):
            problems.append(f'{src}: {gone} no longer parses it — GOOD, remove it from '
                            f'AUTHORED_PARSERS in this same commit')
    assert not problems, 'authored-surface parser drift:\n  ' + '\n  '.join(problems)


def test_the_target_state_is_recorded_as_distance_not_as_a_claim():
    """How far the tree is from §2's paragraph, asserted so it can only close.

    ⚠ THE DISTANCE REACHED ZERO ON 2026-09-16, AND NOT BY CLOSING (ED-IN-0232). Three of the four
    runtime bindings were already the target shape — one artifact, one leaf under
    `engine/substrate/`, nothing else. The fourth, `key_types.json`, had exactly one reader and it
    was `engine/cross_scale/echo_transport.py`, not a leaf: the Key vocabulary was the one cooked
    artifact with no substrate owner. The recorded fix was to add a `substrate/key_types.py`.

    What happened instead is that Jordan retired the Key substrate, so the artifact, its reader and
    the anomaly went together. Every remaining binding is one artifact, one leaf. That IS the target
    state, and it is reached by subtraction rather than by the migration this test was counting
    down — which is why the assertion below now reads `== {}` with this paragraph attached, instead
    of silently going green as if the work had been done.
    """
    multi = {a: sorted(r) for a, r in ENGINE_READERS.items() if len(r) > 1}
    assert not multi, (
        f'an artifact gained a second engine reader: {multi}. One artifact, one reader — a second '
        f'is the ad-hoc-reader decay this whole pattern exists to prevent.'
    )
    non_leaf = {a: sorted(m for m in r if not m.startswith('engine/substrate/'))
                for a, r in ENGINE_READERS.items()}
    non_leaf = {a: m for a, m in non_leaf.items() if m}
    assert non_leaf == {}, (
        f'readers outside engine/substrate/ are now {non_leaf}. Every cooked artifact must be read '
        f'by exactly one leaf under engine/substrate/; a reader anywhere else is the shape '
        f'`key_types.json` had before ED-IN-0232 removed it.')


# ── B14.12: the export carries the weapons, the derived quantities and the module constants ──────────────────────
#: The five modules whose DEFINED constants the exporter collects into sections of the same name, by the syntax tree.
_CONSTANT_MODULES = ('weapon_physics', 'combat_systems', 'combatant', 'ability_primitives', 'traditions')


def _combat_export():
    return json.loads((PARAMS / 'combat_engine_v1.json').read_text(encoding='utf-8'))['sections']


def _defined_uppercase_names(module):
    """Public UPPERCASE names bound by an assignment in the module's OWN body (not `dir()`, which would sweep in
    what a module merely imports). Written here by its own walk, not borrowed from the exporter under test."""
    tree = ast.parse((REPO / 'modules' / 'combat' / f'{module}.py').read_text(encoding='utf-8'))
    names = set()
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        for target in targets:
            names |= {n.id for n in ast.walk(target) if isinstance(n, ast.Name)}
    return {n for n in names if n.isupper() and not n.startswith('_')}


def _plain(value):
    """A constant as JSON holds it: tuples are arrays, dict keys are strings, a set is a sorted array (the order JSON
    cannot give a set; `traditions.ADJACENT` is a set of frozensets)."""
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted((_plain(v) for v in value), key=lambda v: json.dumps(v, sort_keys=True))
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    return value


def test_kit_weapons_lists_no_halfsword_form():
    """`kit.weapons` is the records without a `base` and `kit.forms` maps each form to its base: a form is a grip the
    engine switches into, never a thing a person is armed with (`rosters.yaml: arms_kinds` is validated against
    `combat_kit.WEAPONS`). Forms are read off the ORACLE's records, so the test can observe the export listing one."""
    from engine.substrate import combat_kit
    from modules.combat import weapons as W
    forms = {n: r['base'] for n, r in W.WEAPONS.items() if 'base' in r}
    assert len(forms) >= 4 and 'longsword_halfsword' in forms, f'the oracle holds no half-sword form to test against: {forms}'
    kit = _combat_export()['kit']
    assert set(kit['weapons']).isdisjoint(forms), f"forms listed as kit weapons: {sorted(set(kit['weapons']) & set(forms))}"
    assert set(kit['weapons']) == set(W.WEAPONS) - set(forms)
    assert kit['forms'] == forms
    assert combat_kit.WEAPONS == frozenset(kit['weapons']) and dict(combat_kit.FORMS) == forms
    assert combat_kit.FIELDS['weapon'].isdisjoint(combat_kit.FORMS)


def test_every_constant_defined_in_the_five_modules_is_exported():
    """The falsifier's second clause: a constant defined in one of the five modules and absent from its section. Each
    section is exactly the module's own public uppercase assignments, and every one carries its live value."""
    sections = _combat_export()
    checked = 0
    for module in _CONSTANT_MODULES:
        defined = _defined_uppercase_names(module)
        exported = sections[module]
        assert set(exported) == defined, (
            f'{module}: missing {sorted(defined - set(exported))}, not defined there {sorted(set(exported) - defined)}')
        live = importlib.import_module(f'modules.combat.{module}')
        for name in sorted(defined):
            assert exported[name] == _plain(getattr(live, name)), f'{module}.{name} exported with a stale value'
            checked += 1
    assert checked >= 50, f'only {checked} constants were graded; the walk collapsed'


# ── B34.07: the standing order's closed sets are exported with a name and a line of text ───────────────────────
# (the fight's round choices ride `combat_engine_v1.json`'s `round_choices` section, `wrapper.ROUND_CHOICE_TEXT` their owner; B42.04.)
def test_each_closed_choice_set_is_exported_with_a_line_of_text(monkeypatch):
    """The standing order's roles and `retreat_at` values ship to the port as `{name, text}` members of the LIVE closed sets (so the client shows a
    named move), and an exporter handed a member with no text refuses it rather than shipping the member bare."""
    import sys
    import pytest
    sys.path.insert(0, str(REPO / 'tools'))
    import export_battle_orders as ebo
    from modules.mass_battle import massbattle
    orders = json.loads((PARAMS / 'battle_orders.json').read_text(encoding='utf-8'))
    pairs = ((orders['roles'], massbattle.ORDER_ROLES), (orders['retreat_at'], massbattle.ORDER_RETREAT_AT))
    for members, live in pairs:
        assert [m['name'] for m in members] == list(live)
        assert all(m['text'].strip() for m in members)
    assert len(orders['roles']) >= 10          # the walk did not collapse
    monkeypatch.setattr(massbattle, 'ORDER_ROLE_TEXT', dict(massbattle.ORDER_ROLE_TEXT, Hold=' '))
    with pytest.raises(SystemExit, match='no text'):
        ebo.build()
    # the fight's round choices, the combat half: the export holds the live closed set, each with a line of text
    from modules.combat import wrapper
    import export_engine_params as eep
    combat = json.loads((PARAMS / 'combat_engine_v1.json').read_text(encoding='utf-8'))
    assert [m['name'] for m in combat['sections']['round_choices']] == list(wrapper.ROUND_CHOICES)
    assert all(m['text'].strip() for m in combat['sections']['round_choices'])
    monkeypatch.setattr(wrapper, 'ROUND_CHOICE_TEXT', dict(wrapper.ROUND_CHOICE_TEXT, withdraw=' '))
    with pytest.raises(SystemExit, match='no text'):
        eep.derive()
