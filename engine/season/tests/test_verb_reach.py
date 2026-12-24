"""M.B2 (v17 DAYS-DATA/1): every verb says how it reaches, its days and whether it is a small thing (`verb_table.yaml: reach`).

The loader puts the three on `VerbRow`. Each planted test damages a copy of the table and observes `_load_verb_table` refuse
it; the shipped table is the control.
"""
import unittest.mock as mock

import pytest
import yaml

from engine.season.data import verbs as V

# The card's table, verb by verb: how it reaches.
_HOW = {
    "person": "covenant challenge tend interview interrogate tie knot train",
    "either": "argue commit confer exchange lie give surrender oblige release retain conspire tell utter",
    "writing": ("convene dispatch establish declare issue warrant requisition marshal open_case pardon petition revoke "
                "succeed recruit form_unit assign_troops disband_unit discharge_troops order_unit transfer"),
    "force": "arrest fight capture accept march raze riot seize seize_place",
    "journey": "carry migrate move",
    "sitting": "determine speak",
    "place": "destroy_record found build restore craft sabotage examine research surveil thread_read work",
    "alone": ("comply conceal create_record evade_/_defy forge forgive construe survey reconstruct"),
}
_SMALL = {"tell", "lie", "interview", "train", "challenge"}
_AT_PLACE = {"found": 30, "build": 30, "restore": 20, "craft": 20, "surveil": 10, "research": 10}


def _expected() -> dict:
    out = {}
    for how, names in _HOW.items():
        for name in names.split():
            verb = name.replace("_/_", " / ")
            if how == "writing":
                days = 0
            elif how == "journey":
                days = "road"
            elif how == "sitting" or verb in ("covenant", "march"):
                days = 3
            elif how == "place":
                days = _AT_PLACE.get(verb, 1)
            elif verb == "comply":
                days = "ordered"
            else:
                days = 1
            out[verb] = (how, days, verb in _SMALL)
    return out


def test_every_verb_carries_the_reach_the_card_gives_it():
    expected = _expected()
    assert len(expected) == len(V.VERB_TABLE) == 75
    assert {v: (r.how, r.days, r.small) for v, r in V.VERB_TABLE.items()} == expected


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


def test_the_undamaged_copy_loads():
    assert _refusal(lambda doc: None) is None


@pytest.mark.parametrize("mutate, names", [
    (lambda d: d["reach"].pop("tell"), "tell"),
    (lambda d: d.pop("reach"), "reach"),
    (lambda d: d["reach"].update(tattle=dict(d["reach"]["tell"])), "tattle"),
    (lambda d: d["reach"]["tell"].update(how="eithre"), "eithre"),
    (lambda d: d["reach"]["tell"].update(days="raod"), "raod"),
    (lambda d: d["reach"]["tell"].update(days=-1), "days"),
    (lambda d: d["reach"]["tell"].update(days=True), "days"),
    (lambda d: d["reach"]["tell"].update(small="yes"), "small"),
    (lambda d: d["reach"]["tell"].pop("small"), "small"),
    (lambda d: d["reach"]["tell"].update(dayz=1), "dayz"),
    (lambda d: next(r for r in d["verbs"] if r["verb"] == "tell").update(how="either"), "how"),
], ids=["row_removed", "block_removed", "row_for_no_verb", "how_misspelt", "days_misspelt", "days_negative",
        "days_boolean", "small_not_boolean", "small_missing", "unknown_key", "on_the_verb_row"])
def test_a_damaged_reach_never_loads(mutate, names):
    said = _refusal(mutate)
    assert said is not None and names in said, said
