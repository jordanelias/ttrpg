"""
engine/dice_engine/dice_engine.py — d10 dice pool, TN values, degree of success, continuous engine

Owner of the d10 face rule (`FACE_NET`), the per-die pair, the one sampler and the degree ladder (`BAND_FLOORS`,
`MARGIN_SCALE`); the values are exported to `engine/engine_params/` by `tools/export_sim_params.py`.
(`params/core.md`, which this header once named as source, is retired: the code is the source.)
Status: the ruled owner of the dice chain for every scale of the game; the code is the mechanism, this text is reference.

Dependencies:
  - none — root primitive

Entry points:
  - roll_pool(pool_size: int, tn: int, *, rng: Draw) -> RollResult
  - continuous_engine_sample(pool: float, tn: int, *, rng: Draw) -> float
  - degree_from_net(net, ob) -> Degree
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum

from engine.dice_engine.draw import Draw


class Degree(Enum):
    OVERWHELMING = "overwhelming"
    SUCCESS = "success"
    PARTIAL = "partial"
    FAILURE = "failure"


# Several subsystems carry the four bands as Title-Case strings rather than the enum. ONE map, so a
# string-speaking module still resolves its bands through the owner instead of re-deciding them.
DEGREE_LABEL: dict["Degree", str] = {
    Degree.OVERWHELMING: "Overwhelming",
    Degree.SUCCESS: "Success",
    Degree.PARTIAL: "Partial",
    Degree.FAILURE: "Failure",
}

# The same four bands as an ORDINAL. The social-contest kernel uses the degree as a numeric
# magnitude (`contest/_advance` multiplies by it), so it needs 0-3 rather than an enum — and
# before ED-SC-0031 it got there by keeping a private ladder that returned ints directly, which
# is how the ninth ladder survived a census. Owning the encoding here means a caller that needs
# a number still resolves its BANDS through `degree_from_net`; only the spelling is local.
DEGREE_ORDINAL: dict["Degree", int] = {
    Degree.FAILURE: 0,
    Degree.PARTIAL: 1,
    Degree.SUCCESS: 2,
    Degree.OVERWHELMING: 3,
}


@dataclass
class RollResult:
    tn: int
    rolls: list[int]
    net: int
    degree: Degree | None  # None if no Ob provided
    ob: int | float | None


# Canonical die rule (params/core.md §Die Rule, PP-246):
#   1 = -1 success, 2-6 = 0, 7-9 = +1 success, 10 = +2 successes. No chain.
# The d10's faces and what each scores. THE face rule; `_die_result` reads it and nothing else spells it.
# [canonical: PP-246 -- 1 scores -1, 2-6 score 0, 7-9 score +1, 10 scores +2]
FACE_NET = {1: -1, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 1, 8: 1, 9: 1, 10: 2}


def _die_result(face: int) -> int:
    return FACE_NET[face]


# Where the bands fall, as margins: Partial from 0, Success from 1, Overwhelming from 3, held in the
# ladder's integer milli-units (W3-1, C3-L1: the margin is quantised once, round(MARGIN_SCALE * margin)).
# [JUSTIFIED: a unit of account, not a game magnitude -- the margin is quantised once to integer milli-units (C3-L1) so no float sum a rounding error under an edge reads as on it; the bands below are the whole-success edges 0 / 1 / 3 of the degree ladder in `degree_from_net`'s docstring (Jordan ruling, 2026-08-14)]
MARGIN_SCALE = 1000
# [canonical: Jordan ruling 2026-08-14, the degree ladder -- margin >= 3 Overwhelming, >= 1 Success, >= 0 Partial, in milli-units of MARGIN_SCALE]
BAND_FLOORS = {"partial": 0, "success": 1000, "overwhelming": 3000}


# Per-die EV at TN 7 — the only TN there is.
# [Jordan, 2026-08-25: "TN7 always. Never change TN anywhere ever." — ED-IN-0196]
#
# The ONE owner, within engine/dice_engine/, of the per-die mean and sigma. The PUBLIC names carry the
# literals (plain assignments: tools/export_sim_params.py reads only those, so the typed export keeps
# the pair) and engine/dice_engine/sigma_leverage.py aliases them rather than keeping a copy. The
# private names stay as aliases of the public ones: tests/valoria/test_tn7_always.py pins them.
# modules/mass_battle reads these through `engine.dice_engine` since B05.03 (its own `_SIG_PER_DIE` and `PER_DIE_NET_EV` are deleted).
MU_PER_DIE = 0.40      # [canonical: params/core.md §Expected Value, TN 7]
SIGMA_PER_DIE = 0.800  # [canonical: params/core.md §Expected Value, TN 7]
_MU_PER_DIE: float = MU_PER_DIE
_SIGMA_PER_DIE: float = SIGMA_PER_DIE
_PAIR_TOL = 1e-12      # [JUSTIFIED: a float tolerance on the pair's equality with the face rule's own mean and variance, not a game magnitude]
assert abs(MU_PER_DIE - sum(FACE_NET.values()) / 10) < _PAIR_TOL and \
       abs(SIGMA_PER_DIE ** 2 - sum((v - MU_PER_DIE) ** 2 for v in FACE_NET.values()) / 10) < _PAIR_TOL, \
       "the per-die pair is the face rule's; change them together"


_TN_RULING = ('TN is 7. Always. Jordan, 2026-08-25: "TN7 always. Never change TN anywhere '
              'ever." A varying difficulty is an Ob, not a TN. (ED-IN-0196)')


def _require_tn7(tn: int) -> None:
    """The owner refuses any TN but 7.

    `tn` is kept as a parameter rather than deleted: it is carried on RollResult and call
    sites pass tn=7 explicitly. Removing it would be a wide, behaviour-free churn. Validating it
    costs nothing and turns a silently-ignored argument into a refused one — which is the entire
    point, because a silently-ignored `tn` is what let four TN-varying mechanisms sit in the tree
    looking live.
    """
    # [canonical: Jordan ruling 2026-08-25 "TN7 always. Never change TN anywhere ever." — ED-IN-0196]
    if tn != 7:
        raise ValueError(f"{_TN_RULING} Got tn={tn!r}.")


def roll_pool(pool_size: int, tn: int = 7, ob: int | float | None = None,
              *, rng: Draw) -> RollResult:
    """Roll pool_size d10s under the canonical face rule at TN 7. Pool minimum 1D. The stream is required: a caller
    handing none is a `TypeError` at the call, never a fresh stream."""
    _require_tn7(tn)
    effective_pool = max(1, pool_size)  # params/core.md §Pool Minimum
    rolls = [rng.die(1, 10) for _ in range(effective_pool)]
    net = sum(_die_result(face) for face in rolls)
    deg = degree_from_net(net, ob) if ob is not None else None
    return RollResult(tn=tn, rolls=rolls, net=net, degree=deg, ob=ob)


def continuous_engine_sample(pool: float, tn: int = 7,
                             *, rng: Draw) -> float:
    """The sampler every provider draws from (ED-833; Jordan, 2026-11-12). Same mean and variance as the d10
    face rule it is derived from.

    Normal(μ·N, σ·√N) per Decision E continuous engine; the pool is taken as it is for `pool > 0` (it may be
    fractional, which enables a fractional Ob), and a pool of nothing rolls nothing.
    Canon: params/core.md §Continuous Engine — statistically equivalent to discrete.
    """
    _require_tn7(tn)
    if pool <= 0:
        return 0.0
    mu, sigma = _MU_PER_DIE, _SIGMA_PER_DIE
    mean = mu * pool
    std = sigma * math.sqrt(pool)
    return rng.normal(mean, std)


def degree_from_net(net: int | float, ob: int | float) -> Degree:
    """THE degree ladder. Single owner for every scale of the game (Jordan ruling, 2026-08-14).

    The ladder reads the MARGIN — how far the dice cleared the obstacle — never the obstacle's
    own size:

        margin = net - ob

        margin >= 3        Overwhelming   "3 or more is always overwhelming"
        margin >= 1        Success        cleared it by at least one whole success
        0 <= margin < 1    Partial        the obstacle is MET but not EXCEEDED
        margin <  0        Failure        fell short

    Both operands may be fractional. `net` already is — the continuous engine returns fractional
    nets. `ob` is RULED to become fractional (Jordan, 2026-08-14). An obstacle a person opposes
    with is `sigma_leverage.opposed_ob(his skill score, opposition_rate)`, `MU_PER_DIE` (0.4) a
    point (A-26, A-71, A-79), composed by the module owners `modules/social_contest/roll.py::obstacle`
    and `modules/combat/core.py::ob_from_defender`; hostile terms add, nothing lowers it.
    ⚠ (ED-IN-0202) The derivation is implemented at some sites:
    `systems/factions/sim/crown_initiative.py::coronation_renewal_ob` implements
    `floor(Church.L / 2) + 1` exactly, Royal Progress derives its Ob from the standing
    gap, and the tribunal derives under formal grounds. But there is NO
    SINGLE-OWNER derivation — most sites still hand-set (Muster 1, Govern 2, the
    threadwork table; combat's fixed Ob 3 is deleted, PC-03), the three opposed sites disagree
    (the person-opposed term has one owner since B05: `opposed_ob`; the faction and threadwork sites
    named here are untouched), and `parliamentary_transfer`'s `L+2`
    contradicts the ruling while being stated as canon in `parliamentary_transfer_v30.md`.
    Reconciling them is a systems ruling, not an edit, and is SUSPENDED by Jordan (2026-08-21).
    The distinction matters here more than anywhere else, because this is the function a reader
    consults to learn what an obstacle IS.
    The Partial band is a whole-success-wide window rather
    than the single point `margin == 0`, which is what the same rule reduces to on integers
    (`floor(margin) == 0`) — the two readings agree everywhere the game rolls whole dice, and
    only the windowed one survives contact with fractional obstacles, where exact equality
    essentially never occurs and Partial would otherwise vanish.

    ⚠ THE PRE-RULING BANDS (Overwhelming at Net >= 2*Ob, Failure at Net <= 0) ARE NOT CANON: where
    any capture of them disagrees with code, the code wins (principle 7 / ED-1050). Do not restore
    bands from one.

    RULED OUT, explicitly, by the same ruling:
      * Ob-scaled Overwhelming (`net >= 2*Ob`) — Overwhelming no longer depends on difficulty.
      * The separate PP-232 `net >= 3` floor — subsumed; the margin bar IS 3.
      * The Ob-20 exception (Overwhelming unavailable, Partial needing net >= 10) — "always"
        admits no ceiling case.

    Behaviour change, stated rather than buried (CLAUDE.md 0.1 point 4): the Partial band was
    `0 < net < Ob`, so a roll that cleared zero but fell far short of a hard obstacle read as a
    Partial. It now reads as a Failure. Partial is the near-miss-by-nothing outcome, not the
    tried-and-failed one. Measured deltas are in the ED-IN-0187 ledger entry.
    """
    # The real margin is converted ONCE, here, to integer milli-units and compared against the integer
    # BAND_FLOORS (C3-L1): a margin that is a float sum a rounding error under an edge reads as on it.
    m = round(MARGIN_SCALE * (net - ob))
    if m < BAND_FLOORS["partial"]:
        return Degree.FAILURE
    if m < BAND_FLOORS["success"]:
        return Degree.PARTIAL
    if m >= BAND_FLOORS["overwhelming"]:
        return Degree.OVERWHELMING
    return Degree.SUCCESS


def degree_label(net: int | float, ob: int | float) -> str:
    """`degree_from_net` in the Title-Case string vocabulary. Convenience, not a second ladder."""
    return DEGREE_LABEL[degree_from_net(net, ob)]
