"""WHAT AN ARMY ABROAD EATS -- the `settlements` module's `settlements.provision` entry (A-25).

MODULE ENTRY: reached by the composition row whose target is `provision` below (`entry: query`), called by `loop/matter.py::_standing_ration` and `queries/world_q.py::unfed` through
`engine.substrate.composition.require`, registered in `manifest.MODULE_ENTRIES` at driver construction and held there by `manifest/registrar.py::require_entries` against the host's declared need
(`queries/world_q.py::QUERY_ENTRIES`).

It takes the host's typed input record and returns a `Provision`, imports the record types and nothing else, never reads or writes `World`, holds no token and keeps no state.

THE RULE: `troops`, the weight units the store can feed whole rations, `min(weight, min over kinds with ration > 0 of stores[k] // ration[k])`, never below 0; `consumed = ration[k] * troops` a kind, in ration
order. A kind the store does not hold counts as 0 units. A zero debit is left out: it would add a `kind: 0` key to `Rung.stores` and move the digest for nothing. A ration with no positive kind bounds nothing. An
army fights whether it is fed or not (decision A7): hunger is how it comes to the field (`mass_battle/armyrecord.py::entering`), never how many of it do.
"""
from __future__ import annotations

from engine.season.queries.inputs import Provision, ProvisionInput


def provision(inp: ProvisionInput) -> Provision:
    """The weight units a store can feed, and what feeding them takes from it."""
    eats = tuple((k, r) for k, r in inp.ration if r > 0)
    if not eats:
        return Provision(inp.weight, ())
    held = dict(inp.stores)
    troops = max(0, min(inp.weight, min(held.get(k, 0) // r for k, r in eats)))
    return Provision(troops, tuple((k, r * troops) for k, r in eats if r * troops > 0))
