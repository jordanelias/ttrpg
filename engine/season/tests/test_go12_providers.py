"""GO-12's B41 part (B41.02): the provider list, the closed `status` roster, the missing-contract refusal.

The list of `(role, module)` providers has ONE authored head, the `providers:` cells of `references/module_contracts.yaml`'s
`composition_roles:` rows, exported to `engine/engine_params/composition.json` (`provider_list`) and read from there by
`manifest/providers.py::PROVIDER_LIST`. These tests drive the engine's refusals; none of them reads the list back.
"""
import copy
import os
import sys

import pytest

from ..data import files
from ..gaps import ShapeGap
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..manifest import PROVIDERS, registry

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
import ci_common  # noqa: E402
import export_composition as ec  # noqa: E402


def test_a_provider_table_that_disagrees_with_the_list_reds_driver_construction(monkeypatch):
    SeasonDriver(P.tiny_world())                                   # control: the shipped providers construct
    with monkeypatch.context() as m:                               # a provider on no list
        m.setitem(PROVIDERS, ("contest", "rogue_module"), lambda *a, **k: None)
        with pytest.raises(ShapeGap, match=r"\('contest', 'rogue_module'\).*on no `providers:` cell"):
            SeasonDriver(P.tiny_world())
    with monkeypatch.context() as m:                               # a listed pair nobody registered
        # the one pair no other refusal reads: nothing but the list says `believed_estimate` for the field must exist
        m.delitem(PROVIDERS, ("believed_estimate", "mass_battle"))
        with pytest.raises(ShapeGap, match=r"\('believed_estimate', 'mass_battle'\).*no registered provider"):
            SeasonDriver(P.tiny_world())


def test_the_exporter_refuses_a_bad_status_and_a_pair_two_rows_claim():
    contracts = ci_common.load_yaml(ec.SRC, default=None)
    assert ec.validate_status(contracts) == []                      # control: the shipped rows are inside the roster
    planted = copy.deepcopy(contracts)
    planted["modules"][0]["status"] = "mostly_extracted"
    fails = ec.validate_status(planted)
    assert fails and "mostly_extracted" in fails[0] and planted["modules"][0]["module"] in fails[0], fails
    roles = copy.deepcopy(contracts)["composition_roles"]
    claimed = next((r, row["providers"][0]) for r, row in roles.items() if row.get("providers"))
    other = next(r for r in roles if r != claimed[0])
    roles[other] = dict(roles[other], providers=list(roles[other].get("providers") or []) + [claimed[1]])
    with pytest.raises(SystemExit, match=r"claimed by two rows"):
        ec.provider_list(roles)


def test_resolve_refuses_a_role_with_no_contract(monkeypatch, tmp_path):
    registry.resolve("contest", "a field")                           # control: with the contracts file present, it answers
    monkeypatch.setattr(files, "MODULE_CONTRACTS_YAML", tmp_path / "no_such_contracts.yaml")
    with pytest.raises(ShapeGap, match=r"module_contracts\.yaml"):
        registry.resolve("contest", "a field")
