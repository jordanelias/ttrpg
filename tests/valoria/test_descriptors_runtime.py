"""The descriptor registry's cooked artifact is what the engine reads.

CLAUDE.md §0.1 pt 3: a result claim carries the test that would have shown it wrong. The faction-roster
claim this file used to prove ("add a faction stat to `references/descriptor_registry.yaml` without a field in
the executable model and the engine stops importing") went with its subject at plan position `29b`: the
`Faction` dataclass, `game_state.py`'s import-time call and `descriptors.assert_faction_roster_is_covered`
are deleted, and so is the faction block (`ID-13`). Its six tests are retired; their source is in git at `5c5d8ec6`.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from engine.substrate import descriptors  # noqa: E402


def test_the_registry_reader_reads_the_cooked_artifact_not_the_yaml():
    """Same discipline as keys.py vs key_types.json: one exporter owns the parse."""
    src = (REPO / 'engine' / 'substrate' / 'descriptors.py').read_text()
    assert 'descriptors.json' in src
    assert 'descriptor_registry.yaml' not in src.split('"""')[2], \
        'the reader must not reach for the YAML outside its docstring'


def test_the_attribute_roster_is_the_ten_and_carries_no_pending_sentinel():
    """Jordan ruled the count at ten (2026-08-14) and named the ten (ED-IN-0328, CR-84). At ten the
    exporter clears its `pending_tenth` sentinel; a roster short of ten must bring it back, so the
    sentinel can never be dropped by accident -- the exporter's own branch is exercised below."""
    assert len(descriptors.ATTRIBUTES) == 10
    assert descriptors.ATTRIBUTES_PENDING_TENTH is None
    assert 'attr.mind.perception' in descriptors.ATTRIBUTES and 'attr.social.grace' in descriptors.ATTRIBUTES
    assert 'attr.social.bonds' not in descriptors.ATTRIBUTES      # retired, resolved with a flag elsewhere


def test_a_roster_short_of_ten_brings_the_sentinel_back(monkeypatch):
    """The falsifier for the test above: the exporter, fed a nine-attribute registry, emits the
    sentinel; so `is None` at ten is the exporter's verdict and not an absent field."""
    import sys
    sys.path.insert(0, str(REPO / 'tools'))
    import export_descriptors as ed
    real = ed.ci_common.load_yaml

    def nine(path, default=None):
        reg = real(path, default=default)
        reg['attributes']['social'] = reg['attributes']['social'][:-1]      # drop Grace
        return reg
    monkeypatch.setattr(ed.ci_common, 'load_yaml', nine)
    out = ed.build()['attributes']
    assert out['count'] == 9 and out['pending_tenth']


def test_the_export_is_current():
    """A stale artifact means the engine is running on a roster the registry no longer declares."""
    r = subprocess.run([sys.executable, 'tools/export_descriptors.py', '--check'],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
