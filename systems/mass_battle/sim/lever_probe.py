#!/usr/bin/env python3
"""lever_probe.py -- does an army-wide strategy beat the default on an even combined-arms field? One side's setting changes; the rest is held.

WHAT IT RUNS. `n` fields (default 200, seeds 0..n-1). Each side is spearmen 300, archers 150 (`VolleyLine`) and cavalry 150
(`Flanker`), built through the module's own builder (`massbattle._oob_unit`) and fought and graded through its own
`_run_and_grade` -- the call `resolve_field` makes -- on the seed's keyed `Draw`. Side B is always the default `line` strategy.
Side A takes `line` (the CONTROL row), then `advance`, then `defend`, each on the same seeds.

WHAT IT PRINTS. One row a setting: side A's wins, side B's wins, drawn. A win is the grade's own (`field_degree` over the two
sides' flags): a side that stands while its opponent routed or conceded; a field in which both are out, or neither, is drawn.
Beside each row it prints the share-higher counts and the mean loss, labelled a diagnostic: on this engine no side routs at these
sizes, so the win row reads 0 / 0 / n and observes almost nothing (the old 59 / 49 was read on an engine before B15 and B17).
A setting the order of battle refuses is printed as `refused`, with the module's own message.

THE CONTROL IT IS (B20.02). The `line` row is what the edit that took `advance` and `defend` off the army record and the menu must
leave unchanged: it is read before the edit and after it, and a moved row means the edit changed a default field. The other two
rows are the F-MB-21 reading (`advance` and `defend` lose to the default); they give no balance claim beyond this one field.

A HAND-RUN INSTRUMENT. Its caller is a person (`registers/handoffs/HANDOFF_MB.md`'s hand-run list); nothing imports it and no
gate runs it.

    python systems/mass_battle/sim/lever_probe.py [n]
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from engine.dice_engine import draw

from engine.season.data.rosters import LOST, WON  # noqa: E402
from engine.season.seam.ladder import field_degree  # noqa: E402
from modules.mass_battle import massbattle  # noqa: E402
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow  # noqa: E402
from modules.mass_battle.terrain import OPEN_FLAT  # noqa: E402


def _field_spec():
    """The probe's own field: `(name, troop type, troops, role)` for each unit of a side, the body scale a share is
    quantised onto, and the settings tried. A function, not module scalars: `tools/export_sim_params.py` reads every
    module-level literal under `systems/mass_battle/sim/` as a game constant, and none of these is one."""
    # [JUSTIFIED: the probe's own field, read by nothing else -- the even combined-arms field F-MB-21 was read on: spearmen, archers and cavalry, 600 troops a side]
    units = (("spears", "spearmen", 300.0, None), ("archers", "archers", 150.0, "VolleyLine"),
             ("horse", "cavalry", 150.0, "Flanker"))  # [JUSTIFIED: the probe's own field, as the line above]
    return units, 1000, ("line", "advance", "defend")


def _side(strategy, side):
    units, _scale, _settings = _field_spec()
    oob = OrderOfBattle(tuple(UnitRow(name, troop_type, troops, role=role) for name, troop_type, troops, role in units),
                        strategy=strategy)
    return massbattle._oob_unit(oob, sum(u[2] for u in units), side, massbattle._MORALE_START_BASE)


def one_field(strategy, seed):
    """`('A' | 'B' | 'drawn', share_a, share_b)`: side A on `strategy` against side B on `line`, fought on
    `draw.seeded(draw.H2("lever_probe", seed))`. The shares are each side's troops left over its start, on the field's scale."""
    _units, scale, _settings = _field_spec()
    a, b = _side(strategy, "A"), _side("line", "B")
    got = massbattle._run_and_grade(a, b, OPEN_FLAT, draw.seeded(draw.H2("lever_probe", seed)), scale)
    # the band rule has one owner, `seam/ladder.py::field_degree`
    return {WON: "A", LOST: "B"}.get(field_degree(got), "drawn"), got.attacker.share, got.defender.share


# [JUSTIFIED: the probe's own sample count, a trial number and not a game magnitude]
def run(n=200):
    """`{strategy: tally}`, or the refusal's message in place of the tally. A tally holds the win row (`A`, `B`, `drawn`) and the
    share diagnostic (`A_higher`, `B_higher`, `equal`, `loss_a`, `loss_b`: mean fraction of its troops each side lost).
    [ASSUMPTION: share-higher is a diagnostic, not the item's win rule; the old 59/49 split was measured on a pre-B15/B17 engine, where
    a side routed; on this engine no side does at these sizes, so the win row alone reads 0 / 0 / n and observes almost nothing]"""
    out = {}
    scale = _field_spec()[1]
    for strategy in _field_spec()[2]:
        tally = {"A": 0, "B": 0, "drawn": 0, "A_higher": 0, "B_higher": 0, "equal": 0, "loss_a": 0.0, "loss_b": 0.0}
        try:
            for seed in range(n):
                result, share_a, share_b = one_field(strategy, seed)
                tally[result] += 1
                tally["A_higher" if share_a > share_b else "B_higher" if share_b > share_a else "equal"] += 1
                tally["loss_a"] += (scale - share_a) / scale / n
                tally["loss_b"] += (scale - share_b) / scale / n
        except ValueError as refusal:
            out[strategy] = str(refusal)
            continue
        out[strategy] = tally
    return out


def main(argv):
    n = int(argv[1]) if len(argv) > 1 else 200   # [JUSTIFIED: the same sample count as `run`'s default]
    print(f"even combined-arms field, side A's strategy against side B on line, seeds 0..{n - 1}")
    for strategy, got in run(n).items():
        if isinstance(got, str):
            print(f"{strategy:8s} refused: {got}")
        else:
            print(f"{strategy:8s} A wins {got['A']} / B wins {got['B']} / drawn {got['drawn']}"
                  f"   | diagnostic (share higher, not a win): A {got['A_higher']} / B {got['B_higher']} / equal {got['equal']},"
                  f" mean loss A {got['loss_a']:.1%} / B {got['loss_b']:.1%}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
