"""The naming chain's falsifier: `names_index.yaml` -> `export_names.py` -> `names.json` -> the leaf.

⚠ THIS FILE EXISTS BECAUSE AN ADVERSARIAL PASS FOUND THE CHAIN UNTESTED. The chain landed with five
mutations run by hand and reported in a commit message, which §0.1 pt 3 does not accept: a result
claim carries the test that would have shown it wrong. Worse, `engine/substrate/names.py`'s
`canonical_for()` had ZERO callers, so its three refusals were dead paths -- the module's whole
argument is that it raises instead of guessing, and nothing exercised a single raise.

Each test below plants a defect and asserts the refusal. Deleting a refusal reds this file.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from engine.substrate import names as N  # noqa: E402


# ---------------------------------------------------------------------------
# THE LEAF'S REFUSALS. `canonical_for` raises rather than guessing; these are those raises.
# ---------------------------------------------------------------------------

def test_an_ambiguous_display_string_raises_instead_of_picking_one():
    """A string claimed by two entries. Resolving one would return whichever row the exporter met
    first, which is an answer with no basis -- so it refuses and names the claimants.

    THREE STRINGS BECAME ONE at plan position `29b` (2026-10-01). `Stability` and `Legitimacy` were
    each claimed by a faction stat (`fac.stability`, `fac.legitimacy`) and a second row; the
    `fac.*` rows were retired with `game_state.Faction` (`ID-13`), leaving `Order` (a conviction and
    a settlement stat). `Legitimacy` had once been MISSING from this list -- `descriptor_registry.yaml`
    gained `fac.legitimacy` and `names_index.yaml` did not, so the leaf RESOLVED it to the settlement
    stat -- found by an antagonist pass; the loop below is what proves the refusal still fires."""
    #: `Reason` joined at CR-84 (ED-IN-0328): the attribute `attr.mind.acuity` is named Reason and
    #: `conv.reason` is a conviction. The `Order` precedent: two real quantities, the KEY decides.
    assert set(N.AMBIGUOUS) == {"Order", "Reason"}, (
        f"the ambiguous set changed: {sorted(N.AMBIGUOUS)}. A new entry means two rows started "
        "claiming one display string; a missing one means a row was removed or merged")
    for name, claimants in N.AMBIGUOUS.items():
        with pytest.raises(ValueError) as e:
            N.canonical_for(name)
        assert all(c in str(e.value) for c in claimants), (
            f"the refusal for {name!r} must name both claimants so the caller can pass a key")


#: Every name -> attribute key that resolved through the names leaf before CR-84 (read off
#: names.json at e71f1749). Perception is absent on purpose: it left Attunement for its own key.
_PRE_CR84 = {
    'Strength': 'attr.body.strength', 'Endurance': 'attr.body.endurance',
    'Vitality': 'attr.body.endurance', 'Agility': 'attr.body.agility',
    'Dexterity': 'attr.body.agility', 'Focus': 'attr.mind.focus', 'Acuity': 'attr.mind.acuity',
    'Reasoning': 'attr.mind.acuity', 'Cognition': 'attr.mind.acuity', 'Will': 'attr.spirit.will',
    'Spirit': 'attr.spirit.will', 'Attunement': 'attr.social.attunement',
    'Charisma': 'attr.social.charisma', 'Presence': 'attr.social.charisma',
    'Bonds': 'attr.social.bonds', 'Sincerity': 'attr.social.bonds', 'Affability': 'attr.social.bonds',
}


def _names_lost():
    """Names that no longer reach the canonical display of the key they reached before CR-84."""
    lost = []
    for name, key in _PRE_CR84.items():
        try:
            got = N.canonical_for(name)
        except ValueError:
            got = None
        if got != N.CANONICAL[key]:
            lost.append(name)
    return lost


def _index_rows():
    """`names_index.yaml`'s rows by key, wherever they sit in the file."""
    import yaml
    found = {}

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if isinstance(v, dict) and 'canonical' in v:
                    found[k] = v
                else:
                    walk(v)
    walk(yaml.safe_load((REPO / 'references' / 'names_index.yaml').read_text()))
    return found


def test_the_reason_group_is_held_by_the_attribute_row_and_not_the_conviction_row():
    """`Reason` is two rows' display string, so the display-level check above cannot tell which row
    holds `Acuity` (both display 'Reason'): a name moved onto `conv.reason` would stay green there.
    This one reads the KEY: every pre-CR-84 name of `attr.mind.acuity` sits on that row."""
    rows = _index_rows()
    held = {rows['attr.mind.acuity']['canonical'], *rows['attr.mind.acuity']['aliases']}
    for name, key in _PRE_CR84.items():
        if key == 'attr.mind.acuity':
            assert name in held, name
            assert name not in {rows['conv.reason']['canonical'], *rows['conv.reason']['aliases']}, name


def test_every_attribute_name_that_resolved_before_still_resolves_to_the_same_key():
    assert _names_lost() == []
    assert N.canonical_for('Perception') == N.CANONICAL['attr.mind.perception'] == 'Perception'
    assert 'Perception' not in N.ALIASES            # it is a canonical now, not Attunement's alias


def test_a_legacy_tag_raises_and_names_its_replacement():
    """A legacy tag is carried so a rename can be FINISHED, not so it keeps resolving. Resolving one
    silently is how a rename never lands -- the gate that exists for exactly this is
    `ci_naming_check.py`, and the leaf agrees with it rather than routing around."""
    assert N.LEGACY, "no legacy tags at all would make this test vacuous"
    tag, replacement = next(iter(N.LEGACY.items()))
    with pytest.raises(ValueError) as e:
        N.canonical_for(tag)
    assert replacement in str(e.value)


def test_an_unknown_name_raises_rather_than_passing_through():
    """The polarity `descriptors.resolve_pursuit` uses, for its stated reason: a silent
    pass-through makes a wrong name indistinguishable from a right one at every later site."""
    with pytest.raises(ValueError) as e:
        N.canonical_for("NotAName")
    assert "names_index.yaml" in str(e.value), "the refusal must name the owner to edit"


def test_an_alias_and_a_key_and_a_canonical_all_resolve():
    """The three shapes that SHOULD resolve, so the refusals above are not passing vacuously."""
    assert N.canonical_for("Church") == "Church of Solmund"          # alias
    assert N.canonical_for("Church of Solmund") == "Church of Solmund"  # already canonical
    assert N.canonical_for("set.legitimacy") == "Legitimacy"         # key
    assert N.canonical_for("RM") == "Restoration Movement"           # alias added 2026-09-16


def test_the_season_loop_derives_the_faction_roster_rather_than_copying_it():
    """`rosters.yaml: factions` carries `from_names: faction` and no `values:`, so these are the
    same object rather than two lists that agree today. Schoenland was the case that proved it: its
    row is filed with the PLACES and lacked `token_class: faction` until 2026-09-16, so the alias
    map saw seven members while the season roster carried eight.

    ⚠ THE ROSTER'S **SIZE** IS DELIBERATELY NOT ASSERTED (RULED by Jordan, 2026-09-19: *"faction
    count should not be pinned"*). This test's subject is the DERIVATION — that one edit at the
    naming index reaches the season loop — and that claim is size-independent. A count pin here
    would go red every time the world gained a faction, which is the world working rather than the
    chain breaking; it fired exactly that way when the `faction x` ladder fixture landed. Named
    members are still checked below, because a member DISAPPEARING is a real break of the chain
    while a member arriving is not."""
    from engine.season.data.rosters import FACTIONS
    assert set(N.FACTIONS) == set(FACTIONS), "the derived roster and the leaf disagree"
    # Named members, not a count: each of these is a row whose `token_class: faction` is what
    # carries it down the chain, so losing one is the exact regression Schoenland surfaced.
    for member in ("Schoenland", "Church of Solmund", "Valorsmark", "Guilds"):
        assert member in N.FACTIONS, (
            f"{member!r} left the derived roster: {sorted(N.FACTIONS)}. Its `names_index.yaml` row "
            "has lost `token_class: faction`, or the export was not re-run")
    # CR-86 (ED-IN-0342): "Crown" is Valorsmark's ALIAS -- it left the roster as a member and resolves to Valorsmark.
    assert "Crown" not in N.FACTIONS and N.canonical_for("Crown") == "Valorsmark"


# ---------------------------------------------------------------------------
# THE EXPORTER'S REFUSALS, each planted in a tmp copy of the authored index.
# ---------------------------------------------------------------------------

def _run_exporter_on(tmp_path: Path, doctor) -> subprocess.CompletedProcess:
    """Copy `names_index.yaml`, let `doctor` corrupt the text, and run the exporter against it.

    The exporter reads a module-level `SRC`, so the copy is injected by importing it and rebinding
    that constant in a subprocess -- which also keeps the real artifact untouched whatever happens.
    """
    src = (REPO / "references" / "names_index.yaml").read_text(encoding="utf-8")
    bad = tmp_path / "names_index.yaml"
    bad.write_text(doctor(src), encoding="utf-8")
    code = (
        f"import sys; sys.path.insert(0, {str(REPO / 'tools')!r});"
        f"import export_names as E; E.SRC = {str(bad)!r};"
        "import json; print(json.dumps(E.build())[:40])"
    )
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=REPO)


def test_the_exporter_refuses_an_alias_that_resolves_to_two_canonicals(tmp_path):
    """The coin-flip case: one string, two answers, and whichever table you reach first wins."""
    def doctor(s):
        return s.replace(
            '  set.prosperity:      {canonical: Prosperity,      aliases: []',
            '  set.prosperity:      {canonical: Prosperity,      aliases: ["Church"]')
    r = _run_exporter_on(tmp_path, doctor)
    assert r.returncode != 0, f"exporter accepted a two-canonical alias: {r.stdout}"
    assert "resolves to BOTH" in (r.stdout + r.stderr)


def test_the_exporter_refuses_an_alias_that_shadows_a_canonical(tmp_path):
    """The `Influence` shape (ED-IN-0057), which is why this refusal exists: `Influence` was an
    alias of Charisma AND the canonical name of `fac.influence`, and the attribute won because it
    was checked first. `fac.influence` was retired at plan position `29b`, so the planted alias is
    now `Prosperity`, a live canonical (`set.prosperity`): the SHAPE is what must red the gate."""
    def doctor(s):
        return s.replace(
            "  attr.social.charisma:  {canonical: Presence,   aliases: [Charisma]",
            "  attr.social.charisma:  {canonical: Presence,   aliases: [Charisma, Prosperity]")
    r = _run_exporter_on(tmp_path, doctor)
    assert r.returncode != 0, f"exporter accepted a canonical-shadowing alias: {r.stdout}"
    assert "canonical name of" in (r.stdout + r.stderr)


def test_the_exporter_refuses_a_legacy_tag_that_is_also_a_live_alias(tmp_path):
    def doctor(s):
        return s.replace(
            '  set.prosperity:      {canonical: Prosperity,      aliases: [], legacy: []',
            '  set.prosperity:      {canonical: Prosperity,      aliases: ["Coin"], legacy: ["Coin"]')
    r = _run_exporter_on(tmp_path, doctor)
    assert r.returncode != 0, f"exporter accepted a legacy-and-alias tag: {r.stdout}"
    assert "BOTH legacy and alias" in (r.stdout + r.stderr)


def test_the_exporter_refuses_a_legacy_tag_that_shadows_a_canonical(tmp_path):
    """The fourth member of the family, found by an antagonist pass rather than by use. The leaf
    tests LEGACY before CANONICAL, so this would refuse a perfectly live name as deprecated."""
    def doctor(s):
        return s.replace(
            '  set.prosperity:      {canonical: Prosperity,      aliases: [], legacy: []',
            '  set.prosperity:      {canonical: Prosperity,      aliases: [], legacy: ["Defense"]')
    r = _run_exporter_on(tmp_path, doctor)
    assert r.returncode != 0, f"exporter accepted a canonical-shadowing legacy tag: {r.stdout}"
    assert "canonical name" in (r.stdout + r.stderr)


# ---------------------------------------------------------------------------
# THE VOCABULARY'S COMPLETENESS RULE (workplan v16 B41.11). Every verb and every emitted Event kind
# has a word (`act.<verb>`, `event.<kind>`), and no `act.`/`event.` entry names a key that is
# neither. The verb row is planted in the LOADED table, not the YAML: a bare row added to
# `verb_table.yaml` is refused by the loader itself (alignment cells, capability), so the YAML
# route never reaches the exporter.
# ---------------------------------------------------------------------------

def _run_exporter_with_verb(tmp_path: Path, extra_verb, extra_lines: str,
                            extra_band=None) -> subprocess.CompletedProcess:
    """The exporter on a copy of the index with `extra_lines` appended under `entries:`, after
    `extra_verb` (if any) is added as a row of the loaded `VERB_TABLE` and `extra_band` (if any) as a
    member of the loaded `hunger_bands` roster."""
    src = (REPO / "references" / "names_index.yaml").read_text(encoding="utf-8")
    copy = tmp_path / "names_index.yaml"
    copy.write_text(src.rstrip("\n") + "\n" + extra_lines, encoding="utf-8")
    plant = (f"V.VERB_TABLE[{extra_verb!r}] = V.VERB_TABLE['work'];" if extra_verb else "")
    if extra_band:
        plant += (f"from engine.season.data import rosters as R;"
                  f"R.HUNGER_BANDS = tuple(R.HUNGER_BANDS) + ({extra_band!r},);")
    code = (
        f"import sys; sys.path.insert(0, {str(REPO)!r}); sys.path.insert(0, {str(REPO / 'tools')!r});"
        "from engine.season.data import verbs as V;" + plant +
        f"import export_names as E; E.SRC = {str(copy)!r};"
        "import json; print(json.dumps(E.build())[:40])"
    )
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=REPO)


def test_a_verb_row_with_no_entry_reds_check_and_its_entry_clears_it(tmp_path):
    """Gate 3: a verb with no word reds the exporter; adding its entry clears it."""
    r = _run_exporter_with_verb(tmp_path, "zz_probe", "")
    assert r.returncode != 0, f"exporter accepted a verb with no entry: {r.stdout}"
    assert "act.zz_probe" in (r.stdout + r.stderr), r.stdout + r.stderr
    r = _run_exporter_with_verb(
        tmp_path, "zz_probe", '  act.zz_probe: {canonical: "probe verb", category: verb, enforce: warn}\n')
    assert r.returncode == 0, f"the entry did not clear it: {r.stdout}{r.stderr}"


def test_a_hunger_band_with_no_entry_reds_check_and_its_entry_clears_it(tmp_path):
    """The band roster is read from `rosters.yaml`, so a band added there with no word reds the exporter."""
    r = _run_exporter_with_verb(tmp_path, None, "", extra_band="zz_probe")
    assert r.returncode != 0, f"exporter accepted a band with no entry: {r.stdout}"
    assert "hunger.zz_probe" in (r.stdout + r.stderr), r.stdout + r.stderr
    r = _run_exporter_with_verb(
        tmp_path, None, '  hunger.zz_probe: {canonical: "probe band", category: hunger_band, enforce: warn}\n',
        extra_band="zz_probe")
    assert r.returncode == 0, f"the entry did not clear it: {r.stdout}{r.stderr}"


def test_an_entry_naming_no_verb_or_kind_reds_check(tmp_path):
    """An `act.`/`event.`/`hunger.` entry whose key is no verb, Event kind or hunger band reds the exporter."""
    checked = 0
    for key in ("act.zz_not_a_verb", "event.zz.not_a_kind", "hunger.zz_not_a_band"):
        r = _run_exporter_with_verb(
            tmp_path, None, f'  {key}: {{canonical: "stray {checked}", category: verb, enforce: warn}}\n')
        assert r.returncode != 0, f"exporter accepted {key}: {r.stdout}"
        assert key in (r.stdout + r.stderr), r.stdout + r.stderr
        checked += 1
    assert checked == 3


def test_the_shipped_artifact_matches_the_authored_index():
    """`--check`'s round trip, asserted here too so a stale artifact fails the unit suite and not
    only the CI step -- the artifact is read at IMPORT by the leaf, so staleness is a wrong value at
    runtime rather than a drifted document."""
    r = subprocess.run([sys.executable, "tools/export_names.py", "--check"],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, f"names.json is stale — run tools/export_names.py\n{r.stdout}{r.stderr}"


# ---------------------------------------------------------------------------
# THE KEY-TYPE FLOW-LIST PARSE. Same family as the naming work -- a fact the engine reads, silently
# wrong in the shipped artifact -- so its falsifier lives beside them.
# ---------------------------------------------------------------------------

# ── RETIRED 2026-09-16 (ED-IN-0232) ───────────────────────────────────────────────────
# Two cases lived here and both read `engine/engine_params/key_types.json`:
# `test_no_key_type_stores_a_flow_list_as_a_string` (a parse defect that made `apply_defaults`
# iterate a string character by character) and
# `test_every_default_scale_is_a_real_scale_except_the_one_recorded_gap` (which also carried the
# recorded `meta.legacy_event` / `system_meta` exception). Their subject was the Key type
# registry, which retired with the substrate under Jordan's ruling *"anything key-based gets
# retired"*. They are deleted rather than re-pointed: there is no artifact left to read, and the
# `SCALES` roster they validated against lived in `keys.py`.
