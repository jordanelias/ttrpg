"""M.B2 (v17 DAYS-DATA/1): every verb says how it reaches, its days and whether it is a small thing (`verb_table.yaml: reach`).

The loader puts the three on `VerbRow`. Each planted case damages a copy of the table and observes `_load_verb_table` refuse
it; the undamaged copy is the control.
"""
import unittest.mock as mock

import yaml

from engine.season.data import verbs as V

# (what the damage is, the damage, a word the refusal must say)
_DAMAGE = (
    ("row removed", lambda d: d["reach"].pop("tell"), "tell"),
    ("block removed", lambda d: d.pop("reach"), "reach"),
    ("row for no verb", lambda d: d["reach"].update(tattle=dict(d["reach"]["tell"])), "tattle"),
    ("how misspelt", lambda d: d["reach"]["tell"].update(how="eithre"), "eithre"),
    ("days misspelt", lambda d: d["reach"]["tell"].update(days="raod"), "raod"),
    ("days negative", lambda d: d["reach"]["tell"].update(days=-1), "days"),
    ("days boolean", lambda d: d["reach"]["tell"].update(days=True), "days"),
    ("small not boolean", lambda d: d["reach"]["tell"].update(small="yes"), "small"),
    ("small missing", lambda d: d["reach"]["tell"].pop("small"), "small"),
    ("unknown key", lambda d: d["reach"]["tell"].update(dayz=1), "dayz"),
    ("on the verb's own row", lambda d: next(r for r in d["verbs"] if r["verb"] == "tell").update(how="either"), "how"),
)


def _refusal(mutate):
    """Load the verb table from the shipped yaml after `mutate(doc)`; the refusal's text, or None if it loaded."""
    doc = yaml.safe_load(V.VERB_TABLE_YAML.read_text())
    mutate(doc)
    with mock.patch.object(V, "VERB_TABLE_YAML") as fake:
        fake.exists.return_value = True
        fake.read_text.return_value = yaml.safe_dump(doc)
        try:
            V._load_verb_table()
        except SystemExit as e:
            return str(e)
    return None


def test_a_damaged_reach_never_loads():
    assert _refusal(lambda d: None) is None, "the undamaged copy must load"
    for what, mutate, word in _DAMAGE:
        said = _refusal(mutate)
        assert said is not None and word in said, (what, said)
