#!/usr/bin/env python3
"""mirror_probe.py -- is the field side-fair? Two IDENTICAL armies fight, once per seed, each way round; the wins are counted.

WHAT IT RUNS. `n` fields (default 300; seeds 0..n-1 one way, n..2n-1 the other) for each of two armies and each way of handing them over: two identical
single bodies of 600 heavy infantry, and two copies of the mixed army of `walkthrough_example.json` (`side_a`'s units and
roles) on the plain `line` plan. Both on open ground, built through the module's own builder (`massbattle._oob_unit`) and
fought and graded through its own `_run_and_grade` -- the call `resolve_field` makes -- for the troop file's `max_bouts`,
with the seed's keyed `Draw` scoped by `rngsource`. "Way round" is which of the two deployed bodies is handed to the battle
first: A first, then B first, each standing where it stood.

WHAT IT PRINTS. Per army and way round: the wins of the body handed first and of the other, the drawn count, and the
difference of the two win counts in standard deviations of a fair coin over the decided fields, `(x - y) / sqrt(x + y)`;
then the same over both ways round together, by place in the list and by deployed body (A against B). A win is the grade's own (B17.01): a side that stands while its opponent routed
or conceded; a field in which both sides are out, or neither, is drawn. The exit code is 1 when either army's difference
over both ways round is 1.5 standard deviations or more, read either way: the first catches the order of the list, the
second a fault in where a body is deployed, which cancels in the first. A field of the mixed army takes a few seconds, so give a small `n`
for a quick look.

THE CONTROL IT IS. A mirror cannot show a balance, only a bias: every asymmetry it finds (deployment row, the order
the two sides are walked, an unmirrored draw) is the engine's, since the two armies are the same. One army alone is not
enough: a single body cannot show a fault in how several units are walked (the order of pressing bodies apart, which the
heavy-foot body read clean through). It is the side-fairness reading U5b §1's gate (3) asks of the one sampler (B05.03);
it gives no balance claim.

    python systems/mass_battle/sim/mirror_probe.py [n]
"""
from __future__ import annotations

import json
import math
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from engine.dice_engine import draw

from engine.season.data.rosters import LOST, WON  # noqa: E402
from engine.season.seam.ladder import field_degree  # noqa: E402
from modules.mass_battle import massbattle  # noqa: E402
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow  # noqa: E402
from modules.mass_battle.terrain import OPEN_FLAT  # noqa: E402
from modules.mass_battle.troop_types import table  # noqa: E402

_SCALE = 1000   # [JUSTIFIED: harness value (report quantisation), no game value] the body scale a share is quantised onto; the probe reads the two sides' flags and no share

def _limit():
    """The standard-deviation limit. A function, not a module scalar: `tools/export_sim_params.py` reads every module-level
    literal under `systems/mass_battle/sim/` as a game constant, and this is not one."""
    # [JUSTIFIED: the probe's own pass limit, read by nothing else]
    return 1.5


def armies():
    """`{name: unit rows}`: the one-kind body, and the walkthrough page's mixed army (the file is that army's one home)."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "walkthrough_example.json"), encoding="utf-8") as f:
        mixed = json.load(f)["side_a"]["units"]
    # [JUSTIFIED: the probe's own body size, a trial number and not a game magnitude]
    return {"heavy foot": (UnitRow("line", "heavy_infantry", 600.0),),
            "mixed": tuple(UnitRow(u["name"], u["troop_type"], float(u["troops"]), role=u.get("role")) for u in mixed)}


def _body(rows, side):
    oob = OrderOfBattle(rows, strategy="line")
    return massbattle._oob_unit(oob, sum(r.troops for r in rows), side, massbattle._MORALE_START_BASE)


def one_field(rows, seed, b_first=False):
    """`'A'`, `'B'` or `'drawn'` for the mirror of `rows` on `draw.seeded(draw.H2("mirror_probe", seed))`, handed over A
    first, or B first when `b_first`: the answer names the body that won, wherever it was in the list."""
    bodies = [("A", _body(rows, "A")), ("B", _body(rows, "B"))]
    if b_first:
        bodies.reverse()
    (first, x), (second, y) = bodies
    got = massbattle._run_and_grade(x, y, OPEN_FLAT, draw.seeded(draw.H2("mirror_probe", seed)), _SCALE,
                                    max_bouts=table.deployment()["max_bouts"])
    return {WON: first, LOST: second}.get(field_degree(got), "drawn")      # the band rule has one owner, `seam/ladder.py::field_degree`


def _sd(x, y):
    return abs(x - y) / math.sqrt(x + y) if x + y else float("inf")


# [JUSTIFIED: the probe's own sample count, a trial number and not a game magnitude]
def run(rows, n=300):
    """`({way round: {'first', 'second', 'drawn'}}, {'A', 'B', 'drawn'})` for the armies `rows`: by place in the list, and by body."""
    tallies, bodies = {}, {"A": 0, "B": 0, "drawn": 0}
    for way, b_first in (("A first", False), ("B first", True)):
        t = {"first": 0, "second": 0, "drawn": 0}
        first = "B" if b_first else "A"
        for seed in range(n):
            won = one_field(rows, seed + n * b_first, b_first)   # its own seeds: the same seed handed the other way replays the fight
            bodies[won] += 1
            t["drawn" if won == "drawn" else "first" if won == first else "second"] += 1
        tallies[way] = t
    return tallies, bodies


def main(argv):
    n = int(argv[1]) if len(argv) > 1 else 300   # [JUSTIFIED: the same sample count as `run`'s default]
    fair = True
    for name, rows in armies().items():
        print(f"mirror of two {name} armies, {sum(r.troops for r in rows):g} troops each, seeds 0..{2 * n - 1}", flush=True)
        tallies, bodies = run(rows, n)
        both = {k: sum(t[k] for t in tallies.values()) for k in ("first", "second", "drawn")}
        for way, t in [*tallies.items(), ("both ways", both)]:
            print(f"  {way:<9}: handed first wins {t['first']}, second {t['second']}, drawn {t['drawn']}"
                  f" = {_sd(t['first'], t['second']):.2f} standard deviations")
        print(f"  by body  : A wins {bodies['A']}, B {bodies['B']} = {_sd(bodies['A'], bodies['B']):.2f} standard deviations")
        fair = fair and _sd(both["first"], both["second"]) < _limit() and _sd(bodies["A"], bodies["B"]) < _limit()
    return 0 if fair else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
