"""`season.data.fixtures` -- the harness fixtures and the matter-economy tables.

Owns `Fixtures` (S42.2.1's inject/grade/sweep registry: *"never invent a constant. Inject it,
declare it a harness fixture at `grade: assumption`, name the injection site, run a 3-point
sweep, and treat A VERDICT THAT FLIPS ACROSS THE SWEEP AS ITSELF A FINDING"*), the matter
economy's three roster-backed tables and their loader (`_load_matter_tables` / `WEAR_RATES`,
`BAND_FLOORS`, `SUBSISTENCE_WEIGHTS`, `SITE_YIELD`), and `DEFAULT_FIXTURES`, the baseline
instance built from all of it.

⚠ `_load_matter_tables` SITS BETWEEN `Fixtures` AND `DEFAULT_FIXTURES`. `DEFAULT_FIXTURES` reads
three of its values (`wear_per_season`, `band_floors`, `subsistence_weight`) OFF `rosters.yaml`
rather than as literals (`W8` -- one declaration, and it is the data), so it cannot be built
until those tables have loaded, and `Fixtures` must exist first because `DEFAULT_FIXTURES` is an
instance of it. The order is: class, then loader, then baseline.
"""

from __future__ import annotations

from typing import Any, Optional

from engine.dice_engine.dice_engine import MU_PER_DIE
from engine.dice_engine.sigma_leverage import LEVEL_SIGMA

from ..gaps import Forbidden, Ungraded, Unspecified
from .arrangements import CONTEXT      # B51.01: the keys of `context.constitutions` are `default_constitution`'s arms
from .geography import geography
from .rosters import CRISIS_ARMS, DIFFICULTY_LEVELS, MORTAL_CAUSES, STANCE_MAX, roster, roster_list, roster_map, table

class Fixtures:
    """S42.2.1: never invent a constant. Inject it, declare it a harness fixture at
    `grade: assumption`, name the injection site, run a 3-point sweep, and treat A VERDICT
    THAT FLIPS ACROSS THE SWEEP AS ITSELF A FINDING.

    `wear_per_season` is per SITE KIND, with NO SILENT DEFAULT -- S42.2.1 names a wear table with
    a silent default as the exact prior sin. There is no `caller_supplied_max_depth`: S39.3 says
    the depth cap has NO DEFAULT, and a default relocated into a default-argument object is still
    a default."""

    def __init__(self, **vals: Any):
        self._v = dict(vals)
        self.reads: dict[str, int] = {}

    def get(self, name: str) -> Any:
        if name not in self._v:
            raise Ungraded(
                f"harness fixture '{name}' is not registered",
                "S42.2.1",
                needs="inject it, grade it assumption, name the injection site, sweep it",
                law="S42.2.1 -- a silent default does not fail; it answers, plausibly and wrongly, forever",
            )
        self.reads[name] = self.reads.get(name, 0) + 1
        return self._v[name]

    def wear(self, site_kind: str) -> int:
        """NO SILENT DEFAULT. An unregistered site kind RAISES rather than answering 20."""
        table = self.get("wear_per_season")
        if site_kind not in table:
            raise Ungraded(
                f"wear for site kind '{site_kind}' is not registered",
                "S42.2.1",
                needs="a per-kind wear row; S22 assigns `wear per site kind` to params",
                law="S42.2.1 -- 'a wear table that returns 20 for an unregistered site kind does not fail -- it answers, plausibly and wrongly, forever'",
            )
        return table[site_kind]

    def claim_decay(self) -> int:
        """`W4` / `H-40`. Confidence lost per season by a claim nobody refreshed — the THIRD
        licensed clock (#353 `:864`).

        ⚠ ON `wear`'s PRECEDENT, DELIBERATELY, INCLUDING THE REFUSAL. #353 licenses the clock and
        gives NO RATE, so this is an INJECTED DEFAULT with a site and a sweep (`H-40`, re-graded
        `assumption`), not a value the design states. It is registered rather than literal for the
        same reason `wear` is: *"a wear table that returns 20 for an unregistered site kind does
        not fail — it answers, plausibly and wrongly, forever."*"""
        # ⚠ ROUTED THROUGH `get()` so `self.reads` counts the read: `claim_decay_per_season` must be
        # VISIBLE to R5 and to `W9`'s check 3 -- the two guards whose whole job is "no fill off the
        # register". A guard that cannot see the thing it guards is not a weak guard, it is an
        # absent one (§0.1 point 2).
        if "claim_decay_per_season" not in self._v:
            raise Ungraded(
                "claim confidence decay is not registered", "S42.2.1",
                needs="a `claim_decay_per_season` fixture row",
                law="S42.2.1 -- an unregistered rate must REFUSE, never answer plausibly")
        return self.get("claim_decay_per_season")

    def sweep(self, name: str, value: Any) -> "Fixtures":
        if name in CLOSED_ARMS and value not in CLOSED_ARMS[name]:      # a swept arm is as closed as the shipped one (`load`): a typo would read the other arm silently
            raise Forbidden(f"`Fixtures {name}` swept to {value!r}", "data/fixtures.py", needs=f"one of {list(CLOSED_ARMS[name])}",
                            law="B24.21 -- an arm names where a reading comes from; an unknown name would read the ledger silently")
        f = Fixtures(**self._v)
        f._v[name] = value
        return f

def _load_matter_tables() -> tuple:
    """`W8`. The matter economy's three tables, from `rosters.yaml`, with load-time checks.

    ⚠ THE FIXTURE READS THE DATA RATHER THAN RESTATING IT (PLAN `W8`), so there is exactly one
    declaration and it is the data.

    ⚠ THE CHECKS ARE THE POINT, not the relocation. A wear or weight table whose keys drift from
    the roster is §42.2.1's worked sin arriving through a data edit instead of through a literal:
    an unregistered kind that ANSWERS. Both directions are checked — a rate for a kind no roster
    carries, and a site kind with no rate."""
    kinds = set(roster("site_kinds"))
    rates = roster_map("wear_per_season", "rates")
    floors = table("band_floors")
    weights = roster_map("subsistence_weight", "weights")
    for name, got in (("wear_per_season", set(rates)), ("band_floors", set(floors))):
        _check_keyed_on_site_kinds(name, got, kinds)
    yields = table("site_yield")
    if set(yields) - kinds:
        raise Forbidden(
            f"site_yield names site kind(s) no roster carries: {sorted(set(yields) - kinds)}",
            "rosters.yaml", needs="add the kind to `site_kinds`, or drop the row",
            law="S42.2.1 -- a table keyed past its own roster answers for a kind nobody declared")
    mk = set(roster("matter_kinds"))
    priced = set(roster_map("price_base", "bases"))
    if priced != mk:                       # B12c premise check: both directions, as the tables above (an unpriced kind made `price_of` raise out of `_eff_exchange`)
        raise Forbidden(
            f"price_base and matter_kinds disagree: unpriced {sorted(mk - priced)}, priced but no kind {sorted(priced - mk)}", "rosters.yaml",
            needs="a `price_base` row for every matter kind and none for a kind no roster carries",
            law="S42.2.1 -- a table keyed past or short of its own roster answers for a kind nobody declared, or raises for one")
    for sk, produced in yields.items():
        if set(produced) - mk:
            raise Forbidden(
                f"site_yield[{sk}] produces matter kind(s) no registry row carries: "
                f"{sorted(set(produced) - mk)}", "rosters.yaml",
                needs="add the kind to `matter_kinds`, or drop the cell",
                law="#353 §10.4 -- MatterKind is a REGISTRY. Open means addable, not unchecked")
    if not any(produced for produced in yields.values()):
        raise Ungraded(
            "site_yield is empty for every site kind", "rosters.yaml",
            needs="at least one producing kind, or delete the economy",
            law="PLAN W8 -- `yield` is the matter economy's ONLY source; an all-empty table is "
                "the `none` CONTROL ARM, and shipping the control as the default would make "
                "every store deplete monotonically while the proof clause claims otherwise")
    unknown = set(weights) - mk
    if unknown:
        raise Forbidden(
            f"subsistence_weight names matter kind(s) no registry row carries: {sorted(unknown)}",
            "rosters.yaml",
            needs="add the kind to `matter_kinds`, or drop the weight",
            law="#353 §10.4 -- MatterKind is a REGISTRY. Open means addable, not unchecked")
    return rates, floors, weights, yields


def _check_keyed_on_site_kinds(name: str, got: set, kinds: set) -> None:
    """THE BOTH-DIRECTION KEY CHECK every per-site-kind mapping gets: a row for a kind no roster
    carries is FORBIDDEN, and a site kind with no row is UNGRADED. One owner for the three mappings
    (`wear_per_season`, `band_floors`, `capacity_floor`) so they cannot come to disagree about what
    "keyed on `site_kinds`" means (§8)."""
    if got - kinds:
        raise Forbidden(
            f"{name} names site kind(s) no roster carries: {sorted(got - kinds)}",
            "rosters.yaml",
            needs="add the kind to `site_kinds`, or drop the row",
            law="S42.2.1 -- an unregistered kind must RAISE, and a table keyed past its own "
                "roster is that same silent answer arriving through the data file")
    if kinds - got:
        raise Ungraded(
            f"{name} has no row for site kind(s): {sorted(kinds - got)}", "rosters.yaml",
            needs=f"a {name} row per site kind",
            law="S42.2.1 -- 'a wear table that returns 20 for an unregistered site kind does "
                "not fail -- it answers, plausibly and wrongly, forever'")


def _load_capacity_floor() -> dict:
    """`24d-ii`'s FLOOR: `rosters.yaml:
    capacity_floor.floors`, `{site kind: the lower bound on world_q.capacity}`, checked in both
    directions against `site_kinds` exactly as `wear_per_season` and `band_floors` are. The row says
    why its cells hold the floor and nothing else, and `H-167` grades and sweeps the number. A
    SEPARATE loader rather than a fifth value of `_load_matter_tables`: that function's four-tuple
    is unpacked by callers outside this module, and the floor is not a matter-economy table."""
    floors = roster_map("capacity_floor", "floors")
    _check_keyed_on_site_kinds("capacity_floor", set(floors), set(roster("site_kinds")))
    return floors


def _load_works_cost() -> dict:
    """v9 IN-28 (`H-166` limit 1): `rosters.yaml: works_cost.costs`, `{plan kind: {matter kind:
    amount}}` -- what `found`/`build` charge the works' rung (the row says why, and why it is keyed
    ONE way, not on `site_kinds` in both directions: a plan kind with no row has no price and is
    refused). The checks are the ones a cost table can fail silently: a key no ladder or site roster
    carries (a price for nothing), an empty cell or a non-positive amount (a place that rises for
    free, which is the defect this table exists to close), a matter kind no registry row carries."""
    return _check_works_cost(roster_map("works_cost", "costs"),
                             set(roster("rung_kinds")) | set(roster("site_kinds")),
                             set(roster("matter_kinds")))


def _check_works_cost(costs, plans: set, mk: set) -> dict:
    """`_load_works_cost`'s refusals, with the rosters passed in so a test can plant each one
    (`data/requires.py::_check_record_sourced`'s precedent, §0.1 pt 3): a plan key no roster carries
    is FORBIDDEN; an empty or non-mapping cell, a matter kind no registry row carries, a non-int
    (or bool) or non-positive amount is UNGRADED. Returns the validated copy."""
    if set(costs) - plans:
        raise Forbidden(
            f"works_cost prices plan kind(s) no roster carries: {sorted(set(costs) - plans)}",
            "rosters.yaml", needs="a `rung_kinds` or `site_kinds` member, or drop the row",
            law="S42.2.1 -- a table keyed past its own roster answers for a kind nobody declared")
    for plan, cell in costs.items():
        if not isinstance(cell, dict) or not cell or set(cell) - mk or any(
                not isinstance(n, int) or isinstance(n, bool) or n <= 0 for n in cell.values()):
            raise Ungraded(
                f"works_cost[{plan}] is {cell!r}: a cost is a non-empty mapping of registered "
                "matter kinds to positive ints", "rosters.yaml",
                needs="a positive amount of a `matter_kinds` member, or drop the row (unpriced: refused)",
                law="H-166 -- a place that rises at no cost is the defect the table closes; a zero "
                    "cell would ship it again looking like a price")
    return {plan: dict(cell) for plan, cell in costs.items()}


def _load_site_endowment() -> dict:
    """B12a.51 (CP-T08-02 as amended): `rosters.yaml: site_endowment`, `{uniform: [kind, ...], ground: {territory: [kind, ...]}, settlement:
    {geography code: [kind, ...]}}`, the geography file's settlements read once (`data/geography.py`'s cache) for the check below."""
    settled = {sid: row["territory"] for sid, row in (geography().get("settlements") or {}).items()}
    return _check_site_endowment(roster_list("site_endowment", "uniform"), roster_map("site_endowment", "ground"),
                                 roster_map("site_endowment", "settlement"), set(roster("site_kinds")), settled,
                                 set(geography().get("provinces") or {}))


def _check_site_endowment(uniform, ground, override, kinds: set, settled: dict, provinces: set) -> dict:
    """`_load_site_endowment`'s refusals, with the rosters and the map passed in so a test can plant each one (`_check_works_cost`'s precedent,
    §0.1 pt 3). `settled` is `{settlement code: its territory}` and `provinces` the geography's territory codes. A territory holding a settlement with no `ground` row is UNGRADED (a place
    nothing says what to make of: a missing row is not an empty endowment); an empty list is UNGRADED; a kind outside `site_kinds`, or a
    `ground` key no geography territory carries, or an override key no settlement carries, is FORBIDDEN (a table keyed past its own roster). Returns
    the validated copy, every list a tuple."""
    territories = set(settled.values())
    lists = {"uniform": uniform, **{f"ground[{t}]": v for t, v in ground.items()}, **{f"settlement[{c}]": v for c, v in override.items()}}
    for name, kinds_listed in lists.items():
        if not isinstance(kinds_listed, (list, tuple)) or not kinds_listed:
            raise Ungraded(
                f"site_endowment.{name} is {kinds_listed!r}: an endowment is a non-empty list of site kinds", "rosters.yaml",
                needs="one site kind per Site the place is given, at least one",
                law="CP-T08-02 -- a place endowed with nothing is a settlement that produces nothing; an empty list is refused, not a choice")
        if set(kinds_listed) - kinds:
            raise Forbidden(
                f"site_endowment.{name} names site kind(s) no roster carries: {sorted(set(kinds_listed) - kinds)}", "rosters.yaml",
                needs="add the kind to `site_kinds`, or drop it from the list",
                law="S42.2.1 -- a table keyed past its own roster answers for a kind nobody declared")
    if set(ground) - provinces:
        raise Forbidden(
            f"site_endowment.ground names territor(ies) the map does not carry: {sorted(set(ground) - provinces)}", "rosters.yaml",
            needs="a territory code of `valoria_geography_v30.yaml: provinces`, or drop the row",
            law="S42.2.1 -- a table keyed past its own roster answers for a place nobody declared")
    if set(override) - set(settled):
        raise Forbidden(
            f"site_endowment.settlement names settlement(s) the map does not carry: {sorted(set(override) - set(settled))}", "rosters.yaml",
            needs="a settlement code of `valoria_geography_v30.yaml`, or drop the override",
            law="S42.2.1 -- a table keyed past its own roster answers for a place nobody declared")
    if territories - set(ground):
        raise Ungraded(
            f"site_endowment.ground has no row for territor(ies) holding a settlement: {sorted(territories - set(ground))}", "rosters.yaml",
            needs="a `ground` row per territory a settlement stands in",
            law="CP-T08-02 -- a settlement in a territory no row names has no endowment, and the loader will not choose one for it")
    return {"uniform": tuple(uniform), "ground": {t: tuple(v) for t, v in ground.items()},
            "settlement": {c: tuple(v) for c, v in override.items()}}


def _load_training_endowment() -> dict:
    """B22.17 (`07_SE_campaign_supply_and_muster` (f)): `rosters.yaml: training_endowment`, `{uniform: {type: [kind, ...]}, ground: {type: [kind, ...]}}`, the geography
    file's settlement types read once (`data/geography.py`'s cache) for the check below."""
    return _check_training_endowment({"uniform": roster_map("training_endowment", "uniform"), "ground": roster_map("training_endowment", "ground")},
                                     set(roster("site_kinds")), {row.get("type") for row in (geography().get("settlements") or {}).values()})


def _check_training_endowment(arms: dict, kinds: set, types: set) -> dict:
    """`_load_training_endowment`'s refusals, with the table and the rosters passed in so a test can plant each one (`_check_site_endowment`'s precedent): a settlement type the
    geography file does not use, and a site kind outside `site_kinds`, are FORBIDDEN (a table keyed past its own roster). An arm's table may be empty (`uniform` is). Returns the
    validated copy, every list a tuple."""
    for arm, table in arms.items():
        if set(table) - types:
            raise Forbidden(
                f"training_endowment.{arm} names settlement type(s) the geography file does not use: {sorted(set(table) - types)}", "rosters.yaml",
                needs="a settlement `type` of `valoria_geography_v30.yaml: settlements`, or drop the row",
                law="S42.2.1 -- a table keyed past its own roster answers for a place nobody declared")
        for kind_type, listed in table.items():
            if not isinstance(listed, (list, tuple)) or set(listed) - kinds:
                raise Forbidden(
                    f"training_endowment.{arm}[{kind_type}] is {listed!r}: a list of `site_kinds` members", "rosters.yaml",
                    needs="a list of site kinds, each a member of `site_kinds`",
                    law="S42.2.1 -- a table keyed past its own roster answers for a kind nobody declared")
    return {arm: {t: tuple(v) for t, v in table.items()} for arm, table in arms.items()}


WEAR_RATES, BAND_FLOORS, SUBSISTENCE_WEIGHTS, SITE_YIELD = _load_matter_tables()
CAPACITY_FLOORS = _load_capacity_floor()
WORKS_COST = _load_works_cost()
SITE_ENDOWMENT = _load_site_endowment()


def endowment_for(fixtures: "Fixtures", sid: str, territory: str) -> tuple:
    """B12a.51: THE ONE READER of `rosters.yaml: site_endowment` -- the producing Site kinds settlement `sid` (a geography code) in
    `territory` is given, one Site per entry, in minting order. `endowment_mode` `uniform` (the control) is the `uniform` list at every
    settlement; `ground` is the settlement's own override where the roster has one, else its territory's row. An arm outside the two raises."""
    mode = fixtures.get("endowment_mode")
    if mode == "uniform":
        return SITE_ENDOWMENT["uniform"]
    if mode == "ground":
        return SITE_ENDOWMENT["settlement"].get(sid) or SITE_ENDOWMENT["ground"][territory]
    raise Forbidden(
        f"endowment_mode {mode!r} is no arm", "data/fixtures.py", needs="`uniform` (the control) or `ground`",
        law="CP-T08-02 -- an arm outside the two is refused, never read as the control")

TRAINING_ENDOWMENT = _load_training_endowment()


def training_for(fixtures: "Fixtures", settlement_type: Optional[str]) -> tuple:
    """B22.17: THE ONE READER of `rosters.yaml: training_endowment` -- the training Site kinds a settlement of geography `type` is given at the world's making, one Site per entry,
    `()` for a type with no row. `training_mode` `uniform` (the control) reads the `uniform` table (empty), `ground` the `ground` one."""
    return TRAINING_ENDOWMENT[fixtures.get("training_mode")].get(settlement_type, ())

# `H-424`'s CONTROL ARM (B05.21, T13 edit 1; B05.23): `Fixtures.difficulty_ob` below is the shipped arm -- the CALIBRATED one since B05.23,
# 0 / 0.8 / 1.6 / 2.4 above the even line -- and this is the CONTROL, 0 / 1 / 2 / 3 (with an unopposed act's opposition at
# `opposed_ob(pool_default)` = 1.0 at the control rate it reproduces the 2.0 the stand-in gave). `DIFFICULTY_OB_ARMS` (below `DEFAULT_FIXTURES`)
# names the two; the control sweep is `DEFAULT_FIXTURES.sweep("difficulty_ob", DIFFICULTY_OB_CONTROL)`. T13 named the second arm `half`
# (0 / 0.5 / 1 / 1.5); B05.23's reading left C1 red at ranks 4 and 7 and C3 at rank 7 on it, so the arm that ships is not the half ladder and is
# named for what it is, `calibrated` (H-424's sweep keeps the half ladder as a point).
# [ASSUMPTION: the arm switch's form (a second module table beside the one Fixtures setting, not a second Fixtures key) -- basis: T13 edit 1 "two
# arms: `control` ... and `half`, shipped `control` in commit 1"; B05.14 shipped the control values. Jordan to correct; revert: none needed.]
# [JUSTIFIED: engine/season/hole_register.yaml H-424 -- the table's sweep names the control arm (0 / 1 / 2 / 3), so this arm is a point of that sweep]
DIFFICULTY_OB_CONTROL = dict(zip(DIFFICULTY_LEVELS, (0, 1, 2, 3), strict=True))

# [JUSTIFIED: engine/season/hole_register.yaml H-06 -- `site: Fixtures condition_scale`, graded `assumption`; the mechanism is sourced and the magnitude is injected here and swept]
_CONDITION_SCALE = 1000            # `H-06`'s value, named once so `wound_step` is derived from the fixture's own scale and not typed beside it

DEFAULT_FIXTURES = Fixtures(
    # S48: condition is an int on an EXPORTED scale. S22 assigns the scale to `params`, and the
    # in-chain params document "proposes NO VALUES", so this is a fixture. Injection site: here.
    # [JUSTIFIED: engine/season/hole_register.yaml H-06 -- `site: Fixtures condition_scale`, graded `assumption`; the mechanism is sourced and the magnitude is injected here and swept]
    condition_scale=_CONDITION_SCALE,
    # RULED TWICE. #353 §26.3 puts the budget at "~5"; Jordan ruled 2026-09-02 that the UNIT is
    # the SCENE and the number is 5 -- *"5 scenes for a character to play per season"*. A band is
    # not an integer; this is the integer the instrument runs on, and A31 sweeps it because the
    # verdict moves with it.
    # ⚠ THE KEY SAYS `scene`, NOT `act`: the ruling counts scenes ("a wounded duke gets fewer
    # SCENES than a healthy one"), and a name is where the next reader learns what the number counts.
    # [JUSTIFIED: engine/season/hole_register.yaml H-10 -- *the SCENE budget as an integer of the ruled band ~5*; #353 §26.3 gives the band, Jordan's 2026-09-02 ruling the unit, and a band is not an integer]
    scene_budget=5,
    # S20: the ledger cap L. Params-owned; no in-chain value.
    # CR-82 (ED-IN-0319: people remember one another for years): the cap is large enough that the
    # eviction comparator (S20/S34, `state/ledgers.py::eviction_key`), which drops the acquaintance
    # claims first, does not run through eight seasons (two years at four seasons to the year,
    # ED-IN-0332). ⚠ THE VALUE BUYS TIME, NOT RETENTION: the ledger grows with the horizon and does
    # not plateau, so on the growth the cap binds near season ten (extrapolated, not measured), and then the comparator forgets
    # the oldest first again. The next lever is a selective eviction rule (a change to the S20/S34
    # comparator), not a larger number; it is not built.
    # [ASSUMPTION; medium; Jordan to correct; revert: ledger_cap back to 200]
    # [JUSTIFIED: engine/season/hole_register.yaml H-09 -- `site: Fixtures ledger_cap (L) · view_k (K) · confidence_default`; S20 names L, no in-chain value exists, 3200 is injected and swept (CR-82)]
    ledger_cap=3200,
    # S18: "at most K claim ids from the holder's OWN ledger -- BUILT, NOT FILTERED".
    # [JUSTIFIED: engine/season/hole_register.yaml H-09, the same row as `ledger_cap` above; S18 names K and the magnitude is injected and swept]
    view_k=12,
    # S22 assigns `wear per site kind` to params. NO in-chain table exists, so every kind the
    # instrument touches is declared here and an unregistered kind RAISES (see Fixtures.wear).
    # roster-exempt: Fixtures keys. `Fixtures` IS the registry for numbers and raises on an
    # unregistered kind, so the kinds are already declared data; splitting them into
    # rosters.yaml would put one declaration in two files. ⚠ `site_kinds` belongs in
    # rosters.yaml when W8 builds H-07's per-kind table, and not before.
    # ⚠ THE TABLE LIVES IN `rosters.yaml` (`W8`) AND THIS READS IT: the declaration is in exactly
    # one place and this is not a copy of it. `Fixtures.wear` still refuses an unregistered kind.
    wear_per_season=WEAR_RATES,
    # S20: Claim.confidence. A value of 1 would degenerate the eviction comparator.
    confidence_default=100,
    # `U4` / `H-96`. THE TEMPERATURE OF THE TRIAGE — how far a person's choice of what to leave
    # undone departs from the top of their own ranking. `0` is the pre-U4 behaviour exactly
    # (argmax, ties alphabetical by verb name) and is kept as the CONTROL; the shipped value
    # samples the order by `softmax(score / tau)`.
    #
    # ⚠ THE MAGNITUDE IS INJECTED AND THE SHAPE IS NOT. R-08's statement is Jordan's — *"decisions
    # must not be omniscient and perfectly rational — characters make choices based on their own
    # inclinations"* — so THAT the choice is sampled is ruled; how sharply is a number no document
    # supplies.
    #
    # ⚠ THE VALUE IS CHOSEN ON A SWEEP BY A RULE, NOT ASSERTED: tau is the LARGEST grid value at
    # which REM-12's split (`harness/decision_spread.py --decisions`, the built realm) reads the
    # sampler's top as the strict score leader in MORE THAN ONE HALF of the readings, among persons
    # holding a pursuit vector, AND `test_u4_the_choice_is_sampling_and_the_argmax_is_its_zero_
    # temperature_control` passes. Between-world variety falls MONOTONICALLY with temperature,
    # because a hotter draw makes every world sample the same broad mixture.
    #
    # THE ANALYTIC FACT: for TIED candidates `score/tau` is equal whatever tau is, so their order is
    # decided by the draw ALONE at any nonzero temperature. The alphabetical tie-break this unit
    # exists to remove is therefore dead at any nonzero tau, BY CONSTRUCTION rather than by degree.
    #
    # WHAT THIS MEANS IN PLAY: a scored candidate beats a lower-scored one essentially always, and
    # where the table says NOTHING, chance decides. *Inclinations are decisive where they exist; the
    # draw decides where they do not.* That is a closer reading of Jordan's *"characters make
    # choices based on their own inclinations"* than a hot temperature, which would override the
    # inclinations it is supposed to express. ⚠ RE-DERIVE THIS IF the alignment table densifies: fewer
    # ties move what tau is doing.
    #
    # ⚠ THE ODDS WEIGHTING (`odds_weighting`, below) MOVES THESE SHARES BY NOTHING AT ANY GRID VALUE: it
    # reaches only `determine`'s pursuit term. ⚠ THIS IS A PROPERTY OF THIS FLAT FIELD, NOT A TUNED
    # OPTIMUM: most contested rows score alike at stance 0, so the share is a function of how tau
    # compares to the score gaps. It goes stale under any later mover of those gaps (B10-18's,
    # CL-PERSON's first non-neutral value).
    # ⚠ THE TEMPERATURE IS IN SCORE UNITS, AND SCORE MARGINS SCALE WITH `person_q.decisiveness` (the length of the
    # person's projected pursuit vector, shown on `decision/sheet.py::DevelopmentSheet`): the 46 persons holding a
    # question at round 0 of `build_realm(0)` read 0.14 to 0.89, so one temperature is a different draw for each.
    # R08.in/1 (S-R08.04): re-read on the repaired slate, no value of the grid is green (`hole_register.yaml` H-1482), so 0.1 stands.
    # [ASSUMPTION; medium; Jordan to correct; revert: choice_temperature 0.05, one re-pin] RE-DERIVED AT THE B12c CLOSE to 0.1 by Jordan's ruling (H-96's rule: the largest grid value at which the strict score leader tops more than one half of 498 readings; 0.1 reads 299 / 305 / 305 at seeds 0-2 after B12c.12, 0.25 reads 217 / 230 / 221, 0.05 reads 376 / 364 / 384 and was the largest only before B12c.12).
    # [JUSTIFIED: engine/season/hole_register.yaml H-96 -- `site: Fixtures choice_temperature`, graded `measured`; the alphabetical tie-break is the measured defect and this is the injected magnitude of its remedy, swept 0 / 0.01 / 0.02 / 0.03 / 0.05 / 0.1 / 0.25 / 0.5 / 1.0, the row's own `sweep:`]
    choice_temperature=0.1,
    # `W4` / `H-40`, THE THIRD LICENSED CLOCK (#353 `:864`). #353 licenses confidence decay at
    # MATTER and gives NO RATE, so this is an INJECTED DEFAULT with a `site:` and a three-point
    # sweep on the register, exactly as `H-09` treats the confidence default beside it. It is a
    # fixture rather than a literal so `Fixtures.claim_decay` can REFUSE when it is unregistered
    # — `wear`'s precedent, and S42.2.1's rule.
    # [JUSTIFIED: engine/season/hole_register.yaml H-40 -- the THIRD licensed clock; #353 licenses decay at MATTER and gives NO RATE, so the rate is injected with a `site:` and a three-point sweep]
    claim_decay_per_season=5,
    # `W6` / `H-33`. WHICH WITNESS CHANNELS ARE LIVE.
    #
    # ⚠ THE DEFAULT IS `all_five`, BY RULING, AND `total` IS THE CONTROL. S61's *"WITNESS AS
    # SPECIFIED FANS EVERY EVENT TO EVERY PERSON"* is the design as written; `R7`
    # (`references/design_rulings_2026-09-06.md`) overtakes it: Jordan chose the architecture model
    # over the echo model -- *legitimacy falls where the news has reached* -- and `total` IS the echo
    # model arriving one layer down, at the deposit. Under it nothing is hideable, so there is no
    # secret, no lie, no rumour and no such thing as being ABSENT. `19_PLAN.md` step 1 is the same
    # instruction from the subsystem's side.
    #
    # WHY `all_five` AND NOT `presence_only`: `presence_only` COSTS QUESTIONS (the narrowest arm
    # thins the claim->question link), while `all_five` removes most of the deposits and leaves that
    # link where `total` had it. (`all_five` names five channels and, when W6 measured it, was a measurement of
    # THREE -- the then `chronicle` (since replaced by `reach`, B11.04) matched nobody and `post_remit` needs an obligee at the seat an act was
    # exercised through; `test_w6_every_named_channel_has_a_predicate…` asserts exactly which two
    # are inert.)
    #
    # ⛔ AND IT IS NOT FREE. At the shipped `observation_deposit_mode: actor`, `W-D` (89 worlds, 1,467
    # genuine forks) reads zero forks changing a later decision at `all_five`, against `total`'s 62
    # and `presence_only`'s 229. A fork can change a later decision by exactly ONE route: §F1
    # clause 4 (`engine/season/epistemic.py::belief_contradicts`) -- a claim in the actor's own
    # ledger contradicts a candidate's precondition, so the candidate is DROPPED
    # (`wd_extra.corpus_drops`). The divergences track the drops exactly: at the shipped
    # configuration clause 4 SIMPLY NEVER FIRES, so a fork has nothing to change.
    #
    # ⭐ **Every clause-4 drop in the corpus is the verb `move` refusing on a `contain.path:<person>`
    # belief** -- *there is no road from here to there*, formed by witnessing a `travel.blocked` and
    # overturned by a later `travel.moved`. So the reactivity this metric measures is produced
    # ENTIRELY BY PEOPLE BEING WRONG, and a wider channel set **corrects the stale belief before it
    # can bite.**
    #
    # ⚠ THE ARM MUST NOT BE CHOSEN ON THIS METRIC AT ALL, in either direction: it is a monoculture of
    # one verb, one predicate, one stale-belief shape. **The real defect it exposes is that §F1
    # clause 4 has exactly ONE reachable instance in the corpus.** So the fixture holds
    # `19_PLAN.md` step 1's arm, which is also the only arm that produces a SECRET BETWEEN TWO PEOPLE
    # IN THE SAME ROOM (`presence_only` gives absence, not secrecy: two co-located persons hold
    # identical witness sets, and `test_r7_two_persons_hold_different…` asserts the difference
    # `presence_only` cannot produce). Recorded on `H-33`.
    #
    # ⚠ M-6 CANNOT OBSERVE THE THIRD LINK: `_r3_propagates` is an `Event.causes[]` walk over
    # `driver.resolved` and never reads a ledger, so M-6 as `19_PLAN.md` specifies it CANNOT FAIL, and
    # a check that cannot fail is not a measurement (§0.1 pt 2). The third link is real: in
    # `tiny_world` (five persons across four rungs) the same flip changes the resolved-act set and
    # makes suppressing `move` stop being larder-neutral
    # (`test_w8_the_proof_clause_is_still_not_met…`). What `question_aggregation_rule: first` and the
    # five-scene budget flatten (`ID-16`; the gain is `H-106`) is the SIZE of the third link, not its
    # existence.
    #
    # The three points remain `H-33`'s own declared sweep and the channel list is untouched
    # (`19_PLAN.md` step 1: *"do not touch the channel list itself -- it is a sweep's arm set"*).
    fan_out_mode="all_five",
    # `H-87`. S39.3 REFUSES a default for the contest depth cap -- *"a default is a number
    # somebody made up and it will be cited later as though it were measured"* -- so `contest()`
    # takes it from the CALLER. This is the caller's number, injected and swept, and it lives here
    # rather than in a body so that it is one.
    # A-4 / A-72: a provider's contest is depth 0, one duel round nested in a field or a squad field is depth 1, depth 2 is refused
    # (`seam/contest.py`: `depth >= max_depth`), so 2 here is A-4's 'cap 1'. The one cap: `nested_entry` reads it, no second name exists.
    contest_max_depth=2,
    # S27.4: "an attempt at Ob > 2 x Pool is refused, and the season is spent."
    # `U1` / `H-126`. THE OPERAND OF A CONTESTED ROLL THAT NOTHING ELSE SUPPLIES (the other, `obstacle_default`, is deleted: B05.14).
    #
    # ⚠ `pool_default` IS WHAT `capability` WOULD SUPPLY. `03 §A.2` rules the
    # mechanism — *"Rank supplies dice and gates nothing"* — and `Person.capability` is the store
    # it would come from; it is written by a cast overlay (`data/cast.py::capability_of`) and by
    # `loop/effects_combat.py`'s `_eff_train` and `_grown`, and is empty for a person none of them
    # reaches. For such a person the roll varies by SEED and FIXTURE rather than by PERSON, and
    # R-09 reads `partial` rather than `met` until capability is written. `08 §3`'s `assumption`
    # row is what licenses injecting it at all: *inject the default, declare the site, sweep three
    # points* — the grade that REFUSES is `absent`, and this is not one.
    #
    # ⚠ `pool_default` IS ALSO THE UNTRAINED SCORE OF AN OPPONENT (`seam/wrappers/pool.py::untrained`), and where no person stands opposite
    # (a docket item, a Record, a site, a self-plea) the opposition term of the obstacle is `opposed_ob(pool_default, opposition_rate)`
    # (`modules/social_contest/roll.py::obstacle`): the deleted stand-in `obstacle_default` (2, halved) is that term at the control. **NO "Base Ob by scale"** (Jordan, 2026-09-05).
    # [JUSTIFIED: engine/season/hole_register.yaml H-126 -- `site: Fixtures pool_default`, graded `assumption`; `capability` is the declared source and is empty on every corpus person, so the magnitude is injected and swept]
    pool_default=2,
    # B01a.01: WHAT A PERSON HOLDS ON AN ATTRIBUTE NOBODY AUTHORED -- uniform on this range, one keyed draw per person and attribute (`state/carriers.py::generated_attributes`). Read at build and at the in-play mint. `(2, 2)` is B01's flat seating at `pool_default` (the control); `None` generates nothing.
    # [JUSTIFIED: engine/season/hole_register.yaml H-856 -- site: Fixtures generated_attribute_range, graded assumption; swept (1, 6) SHIPPED / (2, 2) B01's flat seating / None nothing generated]
    generated_attribute_range=(1, 6),
    obstacle_refusal_multiple=2,
    # [JUSTIFIED: engine/season/hole_register.yaml H-213 -- `site: Fixtures obstacle_ceiling`, graded `assumption`; M-7 fails at the 1D floor above 2 (p_success 0.0006 at Ob 3), and 2 = obstacle_refusal_multiple x the 1D floor; swept 1 / 2 / 3, `None` the uncapped control]
    obstacle_ceiling=2,
    # CP-T01-06: THE `chance_floor` ARM OF THE CEILING. From one die the cap is solved per pool (the highest
    # Ob at which this pool keeps the chance `obstacle_ceiling` leaves a one-die roll), so the fixed value
    # above is the cap below one die and the floor's source; `False` is the fixed arm, `obstacle_ceiling`
    # `None` the uncapped one (both still swept).
    # [JUSTIFIED: engine/season/hole_register.yaml H-213 -- `site: Fixtures ceiling_per_pool`, graded `assumption`; the chance it holds is not a new number (band_odds(1, obstacle_ceiling)'s Partial-or-better, about 2.3 % at zero boost on the closed form, 0.08 % at the -M_MAX the cap is read at), swept True / False]
    ceiling_per_pool=True,
    # B05.53/B05.55: THE CEILING'S FORM -- how the obstacle behaves once it passes its ceiling. `hard` is the flat bound (the control,
    # SHIPPED); `soft` bends the excess toward the per-pool bound. B05.55's flip to `soft` is HELD: at `soft` no `difficulty_ob` ladder
    # lands the calibration targets C1 and C3 together (H-430, measured), so `hard` stays shipped. `soft_late` (knee at cap - 1) is a
    # third arm named in the source and NOT built (the code reads two forms).
    # [JUSTIFIED: engine/season/hole_register.yaml H-213 -- the same hole: how hard one matter can get; `site: Fixtures ceiling_form`, graded `assumption`; swept hard (control, SHIPPED) / soft (held, H-430)]
    ceiling_form="hard",
    # CP-T01-05: THE NAMED LEVEL ONE SLOT OF `effort` IS WORTH (`sigma_leverage.LEVEL_SIGMA`: minor / moderate /
    # strong / major). An act carrying `effort` e contributes e of these to the social roll's sigma term through
    # `rosters.yaml: advantage_sources` (a mu-shift, `net_boost`), and fills `1 + e` scene slots. The magnitude is
    # Jordan's to tune (`resolution-diagnostic` section 7: the levels are Class B draft sim-seeds).
    # [JUSTIFIED: engine/season/hole_register.yaml H-244 -- `site: Fixtures effort_level`, graded `assumption`; the magnitude of one slot of effort is no document's, so it is injected and swept minor / moderate / strong]
    effort_level="moderate",           # `H-244`, swept minor / moderate (SHIPPED) / strong
    # CP-T01-02: THE PRACTICE ARM (`queries/world_q.py::practice`, a pool addend `faculty` sums). A person's pool in
    # a verb's key rises by the count of his own Success-or-better acts in it within the last `practice_window`
    # closed seasons, divided by `practice_step` (floor), capped at `practice_cap` dice. THE ARM SHIPS LIVE (v10 CR-18,
    # window 4, step 2, cap `pool_default` = 2): a delegated choice at CLAUDE.md §0's ladder step 5, a capped positive
    # loop (success -> dice -> success) and not a gain; the window damps it and the cap bounds it. `practice_cap` 0 is
    # the control: the arm off, the realm byte-equal to the tree without it. The three numbers are no document's.
    # [ASSUMPTION; medium; Jordan to correct; revert: `practice_cap` 0]
    # [JUSTIFIED: engine/season/hole_register.yaml H-245 -- `site: Fixtures practice_window`, graded `assumption`; how long a good result keeps a person better is no document's, so it is injected and swept 2 / 4 / 8]
    practice_window=4,                 # `H-245`, swept 2 / 4 / 8 (seasons; read only when `practice_cap` > 0)
    # [JUSTIFIED: engine/season/hole_register.yaml H-246 -- `site: Fixtures practice_step`, graded `assumption`; how many good results buy one die is no document's, so it is injected and swept 1 / 2 / 4]
    practice_step=2,                   # `H-246`, swept 1 / 2 / 4 (good results per die)
    # [JUSTIFIED: engine/season/hole_register.yaml H-247 -- `site: Fixtures practice_cap`, graded `assumption`; the most dice practice can add is no document's, so it is injected and swept 0 (the control, the arm off) / 1 / 2 (SHIPPED, = pool_default)]
    practice_cap=2,                    # `H-247`, swept 0 (control, off) / 1 / 2 (SHIPPED, = pool_default)
    # v9 SC-02 `22a` (proceedings `19_PLAN.md` steps 17 and 18), B05.17 (PES-A): THE ROOM'S THREE MAGNITUDES, carried raw by
    # `seam/wrappers/sigma.py::contest_input`. A HOSTILE bench is an obstacle term (`reception_gain x |reception|`, the `reception`
    # member of `obstacle_terms`); what the speaker BRINGS is leverage, never an obstacle reduction: a favourable bench is `favour`
    # levels (one `favour_level` per whole unit of `reception_gain x reception`) and an unmirrored proof is `proofs` levels (one
    # `proof_level` per whole unit of `world_q.proofs`), both `rosters.yaml: advantage_sources` members. `0` is `reception_gain`'s
    # CONTROL (the room moves nothing) and `None` is each level's (the source brings nothing).
    # [JUSTIFIED: engine/season/hole_register.yaml H-215 -- `site: Fixtures reception_gain`, graded `assumption`; no document gives how far a bench's regard moves an obstacle, so it is injected and swept 0 / 1 / 2]
    reception_gain=1.0,                # `H-215`, swept 0 (control) / 1 (SHIPPED) / 2
    # [JUSTIFIED: engine/season/hole_register.yaml H-216 -- `site: Fixtures proof_level`, graded `assumption`; no document gives how much one unmirrored proof is worth to the speaker, so it is injected and swept None / minor / moderate]
    proof_level="minor",               # `H-216`, swept None (control) / minor (SHIPPED) / moderate
    # [JUSTIFIED: engine/season/hole_register.yaml H-425 -- `site: Fixtures favour_level`, graded `assumption`; no document gives how much a unit of a bench's favour is worth to the speaker, so it is injected and swept None / strong / major]
    favour_level="major",              # `H-425`, swept None (control) / strong / major (SHIPPED)
    # B05.60 (ADV Edits B to D; A-8): THE WOUND AS A LEVEL ON THE ROLL, read by `seam/wrappers/sigma.py::_wound_levels` (`rosters.yaml: advantage_sources: wounds`).
    # One named level AGAINST the roller per `wound_step` of body his person has lost below his `body_ceiling`, one FOR him per `wound_step` the person he acts on
    # has lost, each side at most `wound_levels_max`; never an obstacle term. `None` is `wound_level`'s CONTROL (the source brings nothing). `wound_step` is a third
    # of the scale, a third of `condition_scale`'s SHIPPED value (`_CONDITION_SCALE // 3`, frozen at import: two thresholds, at one third and two thirds lost). It is its own swept key (H-432: a sixth / a third / a half), so a swept `condition_scale` does not move it.
    # [JUSTIFIED: engine/season/hole_register.yaml H-431 -- `site: Fixtures wound_level`, graded `assumption`; no document sizes what a wound costs a roll, so it is injected and swept None / minor / moderate]
    wound_level="minor",               # `H-431`, swept None (control) / minor (SHIPPED) / moderate
    # [JUSTIFIED: engine/season/hole_register.yaml H-432 -- `site: Fixtures wound_step`, graded `assumption`; a third of `condition_scale` per level is ADV Edit D's own size, injected and swept]
    wound_step=_CONDITION_SCALE // 3,  # `H-432`, swept a sixth / a third (SHIPPED) / a half of `condition_scale` (body lost per level)
    # [JUSTIFIED: engine/season/hole_register.yaml H-433 -- `site: Fixtures wound_levels_max`, graded `assumption`; the most levels a wound can stack is ADV Edit D's two, injected and swept]
    wound_levels_max=2,                # `H-433`, swept 1 / 2 (SHIPPED) / 3 (levels, per side)
    # B05.61 (`UPR` §3 edit 1; A-8): HOW A WOUND CARRIED INTO A FIGHT ENTERS IT, read ONLY by `seam/wrappers/combat.py` (`party_end`, `combat_input`).
    # `level` is the A-8 arm and the SHIPPED one since B15.11 (`UPR` §3's flip): the authored Endurance whole, and the person's `wounds` level carried
    # on `PersonalCombatInput.carried` against his own attack and defence. `endurance_cut` is the CONTROL: Endurance one point lower per body band, the
    # tracker clean (Health, Wound Interval and Max Wounds all shrink).
    # [JUSTIFIED: engine/season/hole_register.yaml H-434 -- `site: Fixtures carried_wound_model`, graded `ruled` (A-8); the arm is swept level (SHIPPED) / endurance_cut (control)]
    carried_wound_model="level",           # `H-434`, swept endurance_cut (control) / level (SHIPPED since B15.11)
    # v9 SC-02 `22b` step 24 (proceedings `19_PLAN.md` step 24): HOW FAR A DETERMINATION MOVES ITS MAKER'S
    # OWN PURSUITS, per unit of `queries/person_q.py::pursuit_lean` and per band step (`data/rosters.py::
    # DEGREE_STEP`), read by `person_q.consequence_pursuits` from `loop/effects_information.py::
    # _eff_determine`. `0` is the CONTROL: no consequence write, every determination as before.
    # [JUSTIFIED: engine/season/hole_register.yaml H-221 -- `site: Fixtures pursuit_shift`, graded `assumption`; no document gives how far a consequence moves a conviction, so it is injected and swept 0 / 0.1 / 0.25]
    pursuit_shift=0.1,                 # `H-221`, swept 0 (control) / 0.1 (SHIPPED) / 0.25
    # `H-695` (B27.06; SC_D edit 4, `16_PESSIMIST_SC_D_an_argument_moves_someone`). THE SIZE OF THE ARGUER'S BACKWARD STEP: a band below Partial moves the
    # ARGUER, by `abs(DEGREE_STEP[band]) x argue_backstep` ladder steps (`queries/person_q.py::argued_pursuits`), read by `loop/effects_information.py::_argued`'s backward-step arm (B27.07). At `0` the Failure band's write declines (`NO_CHANGE`), which the row's
    # write-refusal turns into `argument.moot`, so the control arm is run with B27.07's `writes.Failure` reverted. Shipped 1.0, the source's.
    # [JUSTIFIED: engine/season/hole_register.yaml H-695 -- `site: Fixtures argue_backstep`, graded `assumption`; the source states 1.0 but no document grounds the size, so it is swept 0 (control) / 0.5 / 1.0 (SHIPPED)]
    argue_backstep=1.0,                # `H-695`, swept 0 (control) / 0.5 / 1.0 (SHIPPED)
    # B07.02 (18-A edit 5): `default_forgery_quality` (H-210) is RETIRED -- the forgery quality a drawn `forge` / `conceal` writes is
    # `rosters.yaml: forge_quality`'s, by band (`data/rosters.py::forge_quality_at`).
    # v9 SC-02 `22b` step 23 (`19_PLAN.md` step 23): THE STANDING BANDS -- floors on `decision/options.py::
    # standing_of`'s gap (on `condition_scale`), read by `loop/matter.py::_standing_crossings`. A band is
    # `budget.body_band_penalty`'s reading (the floors a value is below), and the crossing is the band of
    # the gap over the claims landed before last season differing from the band over all of them. `()` is
    # the CONTROL: one band, so nothing crosses and no person-keyed question is ever raised.
    # [JUSTIFIED: engine/season/hole_register.yaml H-223 -- `site: Fixtures standing_band_floors`, graded `assumption`; no document gives where the standing gap's bands fall, so it is injected and swept () / (500,) / (250, 500, 750)]
    standing_band_floors=(500,),       # `H-223`, swept () (control) / (500,) (SHIPPED) / (250, 500, 750)
    # REM-50: WHERE A SETTLEMENT'S HUNGER BANDS FALL, in whole SEASONS OF FOOD ON HAND: the first floor is
    # `hungry`'s, the second `lean`'s (`world_q.HUNGER_FLOOR_BANDS`); `starving` (a shortfall in the next
    # draw) is not a floor. Read ONLY by `world_q.hunger`, a report the loop never reads. `()` is the
    # CONTROL: no floor band, so `starving` or `fed`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-242 -- `site: Fixtures hunger_band_floors`, graded `assumption`; no document gives where a settlement's hunger bands fall, so the floors are injected and swept () / (1, 2) / (2, 4)]
    hunger_band_floors=(1, 2),         # `H-242`, swept () (control) / (1, 2) (SHIPPED) / (2, 4)
    # S12.1 gates verbs on `condition` against per-kind band FLOORS. S22 assigns "band
    # coefficients" and "the obstacle floor" to params; the params document proposes NO
    # VALUES, so these are harness fixtures and A31c sweeps them. S42.2.1 names "three band
    # edges" as one of the four constants a prior instrument in the chain invented.
    # roster-exempt: Fixtures keys, as `wear_per_season` above. These are H-08 and are swept.
    band_floors=BAND_FLOORS,          # `W8` -- `rosters.yaml: tables.band_floors`, `H-08`
    # `24d-ii`: the lower bound on
    # `world_q.capacity`, per site kind, read off `rosters.yaml: capacity_floor` (`H-167`, swept).
    capacity_floor=CAPACITY_FLOORS,
    # v9 IN-28: what a works' plan costs its rung, read off `rosters.yaml: works_cost` (`H-166`, swept).
    works_cost=WORKS_COST,
    # ⚠ `W8` / `H-26`. #353 §22.3 names *"`season_factor`'s distribution"* as a value with NO
    # OWNER, and §25 says `yield` is *"blocked on"* it -- so the SHAPE ruled is a DISTRIBUTION and
    # what is injected here is a degenerate one. The sweep is on its value, which is the only axis
    # a constant has; a real distribution is a different hole and is not invented here.
    season_factor=1.0,                # `H-26`, swept 0.5 / 1 / 2
    # v9 IN-21 / `H-26`'s DRAWN FORM (B12b.03, A-54): `()` is the CONTROL: no year, no draw, the bare constant above. NON-EMPTY, the table is the
    # SWITCH of one keyed draw on the one four-band ladder (`world_q.season_factor_of`: pool the place's endurance, obstacle the season's
    # `hardship` plus the year's spell, the band choosing a factor of `rosters.yaml: season_band_factors`), keyed on (world_seed, tick,
    # territory rung id); its ENTRIES are read by nothing, and it is refused unless it holds one entry per season of the year (`seasons_of_year`).
    # B12b.43 (CL-EVENTS (2)): THE DRAWN FORM SHIPS LIVE. The table is the switch and its entries are read by nothing (the factor of a draw is
    # `rosters.yaml: season_band_factors[band]`, set at mean one by the sweep); it holds one entry per season of the year, which `check_season_weather`
    # refuses at load otherwise. [ASSUMPTION; medium; Jordan to correct; revert: `()`, the control: nothing drawn, the bare constant]
    season_factor_draw=((0.5, 1.0, 2.0),) * 4,   # `H-26`, swept () (control) / a table of one entry per season (the drawn form on, SHIPPED)
    # B12b.03 (R-27): THE YEAR'S SPELL, a run of weather over a region (a territory's parent rung) for a year: the equally likely OBSTACLE TERMS one draw
    # keyed on (world_seed, year, region) picks from, shared by every territory under the region for the whole year and added to the season's
    # `hardship` in `world_q.season_factor_of`. `()` is the control: no spell (a term of 0), nothing drawn; `(-1, 0, 1)` ships (B98.29). A spell with no `season_factor_draw` is
    # refused (a spell needs a year to last, and the year is read by that draw alone).
    # [ASSUMPTION; medium; Jordan to correct; revert: `()`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-26 -- `site: Fixtures season_spell_draw`, graded `assumption`; the source draws a regional term and states no size, so it is injected and swept () (control, SHIPPED) / (-1, 0, +1)]
    season_spell_draw=(-1, 0, 1),     # `H-26`, swept () (control) / (-1, 0, 1) (SHIPPED, B98.29)
    # B12b.03: THE PLACE'S ENDURANCE, the score the season's draw's pool is made of (`pool_of(endurance + steward levels, 0, pool_add, pool_floor)`), the
    # one pool rule. No place holds an endurance and no row names the steward's site `settlement_effect`, so one number stands for every place and the
    # steward's levels read 0; read only under `season_factor_draw` non-empty.
    # [ASSUMPTION; medium; Jordan to correct; revert: `season_factor_draw: ()`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-26 -- `site: Fixtures season_endurance`, graded `assumption`; the source's pool is the place's endurance and no document gives a place one, so it is injected at 0 (the pool is `pool_add`) and swept 0 (SHIPPED) / 2 / 4]
    season_endurance=0,               # `H-26`, swept 0 (SHIPPED) / 2 / 4
    # B12b.45 (CL-EVENTS commit (3)): THE TENSION'S SCALE ON A TERRITORY'S SEASON FACTOR, `((territory rung id, scale), ...)`, read by `world_q.season_factor_of`, which
    # multiplies its factor by the territory's scale on every return path (a territory not listed, and no territory, read 1.0). `()` is the control and SHIPS: no card
    # sets one. `boot/realm.py::build_realm(tensions=True)` sweeps a NEW Fixtures value carrying the drawn card's scales (`data/tensions.py`), never a mutation of this default.
    # [ASSUMPTION; medium; Jordan to correct; revert: `()`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-26 -- `site: Fixtures territory_yield_scale`, graded `assumption`; a card's scale is a drawn world-gen term the source states no value for, so it is injected empty and the cards (`tensions.yaml`) carry the numbers]
    territory_yield_scale=(),         # `H-26`, `()` (control, SHIPPED) / a card's `yield_scale` rows
    # B47.08 (H-550): THE TENSION'S GOAL ROWS, the drawn card's `Goal`s, carried by the world that drew them: `build_realm(tensions=True)` sweeps a NEW Fixtures value
    # holding them (never a mutation of this default), and `data/goals.py::goal(id, fx)` and `world_rows(fx)` read them, so the person-side readers (`decision/`, AX-2:
    # no World) and the world-side ones read one source, two worlds in one process keep their own rows and a snapshot resumes only under them (`fixtures_digest`).
    # `()` is the control and SHIPS: no card is drawn.
    # [JUSTIFIED: engine/season/hole_register.yaml H-550 -- `site: Fixtures tension_goals`; a drawn world-gen term, injected empty, the cards (`tensions.yaml`) carry the rows]
    tension_goals=(),                 # `H-550`, `()` (control, SHIPPED) / the drawn card's goal rows
    # ⚠ `W8` / `H-11`. #353 §10.4 makes `MatterKind` open and V2 gives the draw's SHAPE -- *from
    # the containing rung's stores, scaled by weight* -- and no weights. Registry row, not literal.
    subsistence_weight=SUBSISTENCE_WEIGHTS,
    # W5 / `H-28`. §F3's `budget` has three modifier terms and #353 gives a value for NONE of
    # them -- `:912-913` says only that "a wounded duke gets fewer acts than a healthy one".
    # So the DIRECTION is ruled and the MAGNITUDE is not, which is exactly a fixture. Injection
    # site: here. Row: `H-70`, swept. ⚠ The BAND TABLE they read is NOT invented -- `band_floors`
    # above already carries a `"body"` row, so `condition_penalty(p's body band)` counts bands
    # against the table the site gate already uses. `H-38` closed with "`Site.condition` is the
    # model"; this is that closure spent rather than restated.
    # `H-54`, swept. The rule was `qs[0]` in a subscript; see `aggregate_questions`.
    question_aggregation_rule="first",
    # `W17` / Jordan 2026-09-02. The unit is the scene and the number is 5; NEITHER of these two
    # was ruled, so both are fixtures with register rows and a sweep. Source for both defaults:
    # `player_agency_v30.md` §6.3 -- "One scene action = one scene opportunity pursued. A scene
    # contains 1-3 mechanical interactions" -- which is `## Status: CANONICAL` but pre-#337 and,
    # under `CLAUDE.md` §0.05, REFERENCE rather than mechanism. `None` means unbounded.
    # [JUSTIFIED: engine/season/hole_register.yaml H-76 -- `site: Fixtures interactions_per_scene`; `player_agency_v30.md` §6.3 gives *1-3 mechanical interactions*, CANONICAL but pre-#337 and REFERENCE under CLAUDE.md §0.05, so the magnitude is fitted]
    interactions_per_scene=3,          # `H-76`, swept 1 / 3 / unbounded
    # B08.05 (`RIVAL`; A-5, A-30). HOW RIVALS FOR ONE EXCLUSIVE THING ARE ORDERED IN ONE FOLD. `hash`: the canonical content-hash order alone, so who
    # gets the seat, the Record or the last of a larder is a fixed function of the acts' content (`loop/resolve.py::_canonical_order`, today's
    # order). `draw`: each group of acts by different persons sharing a rivalry key (`loop/resolve.py::rival_key`) is re-ordered among the positions
    # it already holds by a keyed draw per act, its odds the rivals' own pools (`seam/wrappers/pool.py::faculty`); no act outside a group moves.
    # [JUSTIFIED: engine/season/hole_register.yaml H-30 -- `site: Fixtures rival_precedence`, graded measured; the mechanism (a draw, the odds the rivals' skills) is the source's (`proposals/2026-11-12-subsystem-audit-suite/proposals/18_DETERMINISM_rival_acts_in_one_fold.md` "The resolution, decided"), the CONTROL is `hash` (the content-hash order)]
    # [RULED: Jordan, 2026-12-16, "Approve rulings", ED-IN-0405 call (1), B47.04; revert: rival_precedence draw on his word] the SHIPPED value is `hash`, the tie order the tree has run since B08.03; `draw` (B08 UNDECIDED (3)'s first shipping) is the swept arm, the only one that moves a world with a rivalry group
    rival_precedence="hash",           # swept hash (SHIPPED; control) / draw
    extended_scene_cost=2,             # `H-77`, swept 1 / 2 / 3
    scene_packing_rule="greedy",       # `H-78`, swept greedy / one_per_scene / by_subject
    # `U2` / `H-124`. HOW MANY OF THE FIVE A PERSON MAY SPEND IN ONE LAP of the scene tick.
    #
    # ⚠ THIS IS NOT `scene_budget` UNDER A SECOND NAME. `scene_budget` is 5 and is the season's
    # total, RULED (Jordan, 2026-09-02: *"5 scenes for a character to play per season"*). This is
    # how those five are SPREAD across the season, and nothing rules it.
    #
    # ⚠ AND IT BOUNDS THE DRIVER, NOT THE PERSON. The person still chooses against their whole
    # season remainder — `pack_scenes` takes that as its COST budget, so an extended scene
    # (`extended_scene_cost` = 2) is still affordable — and the driver releases this many of the
    # scenes they chose per lap. Nothing is discarded, only deferred, so S26.3's *the engine
    # never truncates* is untouched. Making this the person's bound instead would have trimmed
    # every extended chunk to one interaction and driven `H-77`'s sweep inert.
    #
    # ⚠ `5` IS A REAL ARM AND NOT A CONTROL. A person whose triage leaves budget UNSPENT empties
    # their queue with remainder left, so a later lap asks them again and they spend it — where
    # the one-pass loop simply lost it. THE CONTROL IS THE `scene_budget = 1` ARM (one lap).
    # [JUSTIFIED: engine/season/hole_register.yaml H-124 -- `site: Fixtures scenes_per_lap`, graded `assumption`; Jordan ruled the unit, the per-season count and that the tick is scene-granular, and supplied no number for the lap, so this is injected, declared and swept 1 / 2 / 5]
    scenes_per_lap=1,                # `H-124`, swept 1 / 2 / 5; the control is `scene_budget = 1`
    claim_subject_rule="both",         # `H-79`, swept actor / per_change / both
    # `W-B` / `H-122`. WHO RECEIVES A CLAIM MINTED FROM WHAT THE FOLD READ. #353 §28 says WITNESS
    # deposits and never says whether the deposit may carry the reads, or to whom; the arms are
    # `rosters.yaml: observation_deposit_modes` and the row is `H-122`. `none` is the CONTROL --
    # the behaviour before `W-B` exactly -- and the default below is argued on the row rather than
    # assumed here. Injection site: this line, read by `SeasonDriver.witness`.
    observation_deposit_mode="actor",  # `H-122`, swept none / actor / total
    # `H-80`. #353 §13.1 says the ACT declares a Record's stages and their terms. §F1's Candidate
    # is `(verb, subject, why)` and carries no operands, so NO COMPUTED ACT CAN DECLARE ANY --
    # `(Record, stages)` is a Part D row unreachable from the person's own decision. These are
    # the instrument's declared stand-in, swept, and the row says plainly that they are.
    # [JUSTIFIED: engine/season/hole_register.yaml H-80 -- a computed act cannot declare its OPERANDS, so this is the instrument's declared stand-in, swept, and the row says so]
    record_stages_default=3,
    record_stage_term=1,
    budget_leg_penalty=1,
    # `H-94`, `W-C`. THE TWO OPERANDS §54 ITEM 7'S FORMULA NAMES AND THE DESIGN NEVER SUPPLIES.
    # `stores(hearth(giver), kind) >= amount`: `hearth(giver)` is the actor's own live `contain`
    # Tenure and `to` is the question's referent, so both are DERIVED person-side -- but `kind`
    # and `amount` are values nobody states, which is `H-80`'s shape exactly (a declared stand-in
    # for operands the person cannot supply). Declare, default, sweep.
    #
    # ⚠ ONE OWNER OF THESE VALUES: the fold does not fill them under the person for an act whose
    # payload carried neither (a `transfer` whose effect then raised on operands the precondition
    # had invented for it).
    # ⚠ `H-94`'s `sweep: [0, 1, 3]` are INTEGERS, which cannot be arms for a matter kind, so the
    # kind has its own row (`H-121`) and its own three arms: `grain` (stocked) · `salt` (a second
    # stocked kind, which proves the fixture reaches the effect -- the store that moves is the one it
    # names) · `coin` (registered in `rosters.yaml: matter_kinds`, produced by no site and held by
    # no rung: THE CONTROL, and the only arm that can flip the verdict, because
    # `WorldReader.read` returns 0 rather than UNKNOWN for a kind a rung does not hold, so
    # `0 >= amount` is False and the transfer REFUSES). The kind is decision-live: at `coin`
    # `transfer` leaves the executed set entirely.
    default_store_kind="grain",        # `H-121`, swept grain / salt / coin
    # ⚠ `0` IS THE CONTROL AND IT IS SWEPT FIRST. Nothing is spent, so scarcity never binds and
    # `stores >= 0` admits every giver: a run at this point shows how much of the transfer
    # behaviour rests on the default rather than on the world.
    default_transfer_amount=1,         # `H-94`, swept 0 / 1 / 3
    # v9 IN-33 (`H-58`), restored at v10 REM-2B [ASSUMPTION; medium; Jordan to correct]. THE MATTER KIND AN
    # `exchange` RECEIVES IN RETURN (`return_kind`). The design names an exchange's two sides and supplies no
    # kind for the second, so it is `default_store_kind`'s shape: declare, default, sweep.
    # `return_amount` takes `default_transfer_amount` above (one unit back per default unit given),
    # so no second new fixture. `salt` because it is a STOCKED kind other than `kind`'s default
    # (`rosters.yaml: site_yield`: harbours yield grain and salt). ARMS: `salt` (shipped) · `timber` (the
    # other stocked family, a seam's) · `coin` (THE CONTROL: registered, produced by no site and held by no
    # rung, so the second side reads 0 and every exchange refuses). REVERT: delete this fixture with IN-33.
    default_return_kind="salt",        # `H-58`, swept salt / timber / coin
    # v10 CR-23 / `H-243` (M17 taken (a), [ASSUMPTION; medium; Jordan to correct; revert: `off`]): WHEN A
    # LARDER'S STOCK REACHES THE SEATS OVER IT. MATTER's last actorless `stores` write to a rung in the
    # barrier carries `(rung, "stores:<default_store_kind>", units after)` -- at `crossing` only when
    # `world_q.requisitionable` flips across the barrier, at `season` on every such write, at `off` never
    # (the CONTROL: every content hash is the tree's before CR-23). The arms are `rosters.yaml:
    # stock_reports`; the reader is `loop/matter.py`. Injection site: this line.
    # B12c.34 (A-116, [ASSUMPTION; medium; Jordan to correct; revert: `crossing`]): SHIPPED AT `season`. "Each lap" is read as each season: the stock moves without an act only at MATTER,
    # once a season; an act that moves it inside a season leaves an Event its witnesses learn. `crossing` is the control (the tree before B12c.34).
    stock_report="season",             # `H-243`, swept crossing (the control) / season (SHIPPED, B12c.34) / off
    # ⚠ ITEM 3b. HOW MUCH BODY ONE UNIT OF UNMET SUBSISTENCE COSTS. `AX-5` names three
    # self-motions and BODIES IS THE ONE WITH NO WRITER; `04 §A.3.3` asks for the shortfall to
    # reach `Person.body` through the gate, and the write matrix licenses `(Person, body)` at
    # `[MAT, RES]` already. What no document supplies is the MAGNITUDE — #353 rules that a body
    # falls, never by how much — so this is declared, defaulted and swept rather than chosen
    # inside a body, which is `H-80`'s shape exactly.
    #
    # ⚠ `0` IS THE CONTROL AND IT IS THE PRE-3b TREE EXACTLY: no body moves, no band is crossed,
    # and every reading of the corpus is identical to the day before this landed. That is what
    # makes the sweep able to flip a verdict rather than merely vary a number.
    #
    # ⚠ THE ARMS ARE CHOSEN AGAINST THE BAND TABLE, NOT PICKED. `condition_scale` is 1000 and
    # `band_floors["body"]` is `{full_operations: 800, limited: 500, withdrawal_only: 100}`, so a
    # person must lose 201 to cross the first floor. At the populated world's measured shortfall
    # of 3 units per eater per season: `0` never crosses · `10` crosses `full_operations` in 7
    # seasons · `67` crosses it in one. The three arms therefore bracket the question the number
    # actually decides — IS STARVATION A SEASON OR A CAMPAIGN — instead of bracketing a magnitude.
    # Injection site: this line, read by `loop/matter.py`'s subsistence pass.
    # ⚠⚠ SHIPPED AT `10` (REM-52, v10, B10-05): H-125's REGISTERED LIVE ARM, TAKEN AS A DELEGATED
    # PICK (M6 taken (a)), `[ASSUMPTION; medium; Jordan to correct; revert: 0]`. THIS LINE DOES NOT
    # ARGUE THE MAGNITUDE: CR-22 (B10-18) re-derives it by `H-125`'s own test above, IS STARVATION A
    # SEASON OR A CAMPAIGN. `0` stays the CONTROL arm and the first sweep point; the readers of that
    # arm sweep this fixture back to `0` in-process
    # (`test_lb3b_the_zero_arm_is_the_pre_item_tree_exactly`). `67` stays a swept arm only.
    # ⚠ A CASE FIXTURE MODELS A SCENE AND NOT AN ECONOMY: the buildable corpus worlds hold ZERO
    # stores, so every person in a case world starves from season 1. A famine in a world with no
    # larder measures the fixture's silence, not the world's scarcity (`CLAUDE.md` §0.1 pt 2: the
    # reading cannot observe the thing it names). The corpus, the spine and `headless` hold no
    # cohort, hence no eater (H-171); read what the live arm moves in a world that stocks a larder
    # (the built realm), not in a case world.
    # v9 SE-01 (`24g`): J-6 settles the SHAPE -- a fixture, the control kept for the corpus, a
    # one-line revert. `tests/test_territorial_subsistence.py` reads `H-125`'s `sweep:` off the
    # register and runs every non-control arm on the built realm.
    body_step=10,                      # `H-125`, swept 0 (control) / 10 (SHIPPED, REM-52) / 67
    # B12b.14 (`09_WR_provided_arcs` edit 2, CP-T10-04's ground; closes `H-211`'s rising half): A FED COHORT'S BODY STEPS BACK UP. `False` is THE CONTROL, SHIPPED:
    # MATTER's body pass writes no rise and emits no upward crossing, so the season is today's. `True` is the arm: a cohort whose ration this season exceeds one
    # half gains `body_step x (2 x ration - 1)` up to its ceiling (`max(body, Person.body_ceiling)`), and a rise across a `band_floors.body` floor emits the
    # upward `condition.band_crossed`. The fall stays B12a's drawn loss (UNDECIDED (6) reading (a)). The flip is B37p's.
    # [ASSUMPTION; medium; Jordan to correct; revert: `body_mend: False`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-211 -- `site: Fixtures body_mend`; the source ships the arm `False` and the signed step's form, so the arm is injected at the control and swept False / True]
    body_mend=True,                    # `H-211`, swept False (control) / True (SHIPPED, R04.c2d B37p.05)
    # B12b.35 (`07_SE_population_census` §4 (a), closes H-305): THE BODY LOSS IS PER HEAD. `"per_cohort"` is THE CONTROL: `subsist`'s loss is `body_step x units short`
    # (the Partial band's magnitude), however heavy the cohort. `"per_head"` is the arm, SHIPPED (B98.31): that magnitude is divided by the eater's
    # weight (`body_step x units // weight`), so a weight-20 cohort short the same per head loses what a weight-2 one does. At the shipped weight 2 the arm
    # halves every loss, so `body_step` is re-read at CR-22 under it (B12b.44).
    # [ASSUMPTION; medium; Jordan to correct; revert: `hunger_loss: "per_cohort"`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-49 -- `site: ` none (the row is `(Person, weight)`, absent); the source ships the arm `per_cohort` and the divisor's form, so the arm is injected at the control and swept per_cohort / per_head]
    hunger_loss="per_head",            # `H-49`, swept per_cohort (control) / per_head (SHIPPED, B98.31)
    # B12b.36 (`07_SE_population_census` §4 (b), (c); closes CR-08's falling half): A STARVING COHORT THINS BEFORE IT DIES. `famine_loss` is the share of a cohort's
    # weight, in thousandths, that it loses each season its body stands under `band_floors.body.withdrawal_only` (at least one head, never below weight 1), written
    # at MATTER as `weight.changed` caused by the body write; 0 is THE CONTROL, SHIPPED: no read of the floor, no write, and a cohort dies at body 0 as before.
    # Under it a cohort dies at body 0 only at weight 1. B98.31 read 250 and 500 over four seasons at seeds 0 to 2 and no cohort stood under the floor (no `weight.changed`), so it stays 0 (`H-1354`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `famine_loss: 0`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-49 -- `site: Fixtures famine_loss`; the source ships the arm 0 and the form of the write, so the arm is injected at the control and swept 0 / 250 / 500]
    famine_loss=0,                     # `H-49`, swept 0 (control, SHIPPED) / 250 / 500
    # B12b.38 (`07_SE_population_regrowth_B` (a)-(c); closes CR-08's rising half): A FED, HOUSED, QUIET COHORT REGROWS. `regrow_seasons` is how many quiet, fed seasons a
    # housed cohort waits before it grows by one head: `loop/matter.py`'s bodies clock writes `weight.changed` (+1) for a cohort at full body, fed in full this season,
    # with room in its home (`world_q.population` under `world_q.capacity`) and no `body.changed` or `weight.changed` on it for that many seasons
    # (`world_q.quiet_since`). 0 is THE CONTROL: no read, no write, the season is today's. 4 is SHIPPED (B98.31, drafted on the readings; 4 against 8 is Jordan's content, `H-1354`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `regrow_seasons: 0`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-49 -- `site: Fixtures regrow_seasons`; the source ships the arm 0 and the form of the write, so the arm is injected at the control and swept 0 / 1 / 2]
    regrow_seasons=4,                  # `H-49`, swept 0 (control) / 4 (SHIPPED, B98.31) / 8
    # v9 IN-34 FORCE-BODIES (#457 D2, answered [medium; Jordan to correct]: ageing and illness are in
    # scope, a HAZARD READER only, rates swept). The hazard is `world_q.body_hazard`, a Query over
    # `Person.born` (ID-13: never a stored value); MATTER's bodies pass draws against it.
    # `age_step` is the chance a spell strikes added per season of age past `age_onset`, `illness_rate` the age-free chance a season (B37.02's `body_hazard`); a strike is a
    # GRADED roll (`bodies.spell`), not a death. R04.c2d B37.10 (A-15: natural death is on) SHIPPED ON: `illness_rate` 0.04, `age_step` 0.001, `mortal_wound_ob["spell"]` 1,
    # `spell_want_factor` {hungry 1.5, starving 2.5}, `age_onset` 180, `spell_age_every` 60, `spell_step` 200, picked from a barrier-only calibration (twelve MATTER barriers on
    # `build_realm` seeds 0 to 7, 46 individuals, `recovery_step` and `tend` as shipped, no chooser): about one struck person in twenty-five a season at 30 to 40, one in
    # nine at 60, falls 249 and natural deaths 16 over 96 seed-seasons (2 a twelve-season campaign; the source says one to three), none from a body at the top floor.
    # [ASSUMPTION; medium; Jordan to correct; revert: `illness_rate: 0.0`, `age_step: 0.0`]
    # R04.c2d B37.08: the 46 cast rows author `age_years` (`npcs.yaml`; B37.09), held as `Person.born` in seasons through `boot/realm.py::age_years_to_born`;
    # `age_at_build` -- the age any person built WITHOUT one has at tick 0 (`Person.born = -age_at_build`) -- is a declared default: 140 seasons, 35 years, a prime
    # adult's, so that `age_onset` means something. [ASSUMPTION; medium; Jordan to correct; revert: `age_at_build: 0`]
    # The tests sweep their own arms and rule on none of them.
    age_step=0.001,                    # v9 IN-34, B37.10: swept 0 (control) / 0.0005 / 0.001 (SHIPPED) / 0.002
    illness_rate=0.04,                 # v9 IN-34, B37.10: swept 0 (control) / 0.02 / 0.04 (SHIPPED) / 0.08
    age_at_build=140,                  # v9 IN-34, B37.08: a declared default (seasons old at tick 0) -- 35 years, a prime adult's; the 46 cast rows author `age_years`
    # R04.c2d B37.01 (`HAP_A` edit 5): THE SPELL OF ILLNESS' FIXTURES. Durations are in seasons (the year is `rosters.yaml: seasons_of_year`). All four are inert while both rates above are 0, so each lands at
    # its "proposed when on" value; B37.10 re-sets them from its two-season calibration.
    # [ASSUMPTION; medium; Jordan to correct; revert: the value in the row's `default:`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1241 -- `site: Fixtures age_onset`, graded `assumption`; the source names 45 years and no rule]
    age_onset=180,                     # `H-1241`, swept 160 / 180 / 200: the age (seasons) below which age adds nothing to a spell's chance or its obstacle
    # [JUSTIFIED: engine/season/hole_register.yaml H-1242 -- `site: Fixtures spell_age_every`, graded `assumption`; the source names 15 years a step and no rule]
    spell_age_every=60,                # `H-1242`, swept 40 / 60 / 80: one step of obstacle per this many seasons past `age_onset`
    # [JUSTIFIED: engine/season/hole_register.yaml H-1243 -- `site: Fixtures spell_step`, graded `assumption`; the source names one band of `band_floors["body"]` and no rule]
    spell_step=200,                    # `H-1243`, swept 100 / 200 / 300: how far a spell lowers a body, per degree of the draw
    # [JUSTIFIED: engine/season/hole_register.yaml H-1244 -- `site: Fixtures spell_want_factor`, graded `assumption`; the source says sickness follows dearth and gives no factor]
    spell_want_factor={"hungry": 1.5, "starving": 2.5},   # `H-1244`, swept {} (control: 1 at every band) / {"starving": 2} / {"hungry": 1.5, "starving": 2.5} (SHIPPED): the multiplier on `illness_rate` by `world_q.hunger`'s band of his home settlement
    # R04.c2d B37p.04 (CP-T10-04 items 3, 4): HOW MUCH OF A BODY'S HEADROOM TO ITS CEILING ONE `tend` HEALS (`loop/effects_combat.py::_eff_tend`). 1.0 is the control: the whole headroom, as before.
    # [ASSUMPTION; medium; Jordan to correct; revert: `tend_share: 1.0`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1245 -- `site: Fixtures tend_share`, graded `assumption`; the source gives 0.5 and no rule]
    tend_share=0.5,                    # `H-1245`, swept 0.25 / 0.5 / 1.0 (control)
    # R04.c2d B37p.05 (CP-T10-04 item 1): HOW MUCH A NAMED PERSON MENDS A SEASON, toward his own `body_ceiling` (`loop/matter.py`'s body pass, under `body_mend`). A cohort mends by its ration instead.
    # [ASSUMPTION; medium; Jordan to correct; revert: `body_mend: False`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1246 -- `site: Fixtures recovery_step`, graded `assumption`; the source gives 50 a season and no rule]
    recovery_step=50,                  # `H-1246`, swept 25 / 50 / 100
    # v9 IN-35 FORCE-HAZARD (#457 `:123-143`): THE LATTICE COUPLING WEIGHT -- the share, on
    # `condition_scale`, of a Site's gap down to a BROKEN Site (condition 0) in its own or a bordering territory (B12a.63: it pulls toward a broken neighbour only) that
    # it loses PER SEASON (SEAM-CLOCK, #457 `:174`: one unit, the season), added to its kind's wear in
    # `loop/matter.py`'s wear loop. `0` is THE CONTROL, SHIPPED: the pass returns before reading any Site,
    # so the season is today's (`body_step`'s and `age_step`'s shape). In [0, condition_scale]; outside it
    # raises (`_lattice_strain`), since a share above the whole gap would overshoot the broken neighbour.
    # [JUSTIFIED: engine/season/hole_register.yaml H-235 -- `site: Fixtures lattice_coupling`, graded `assumption`; #457 gives the coupling and no magnitude (its only rate is the retired scalar's -1 a year), so it is injected and swept 0 / 250 / 500]
    lattice_coupling=0,                # `H-235`, swept 0 (control, SHIPPED) / 250 / 500
    # B12a.10 (`09_WR_B_draws_not_thresholds` edit 1): WEAR IS DRAWN. `False` is THE CONTROL, SHIPPED: today's exact rate, no draw taken. `True`
    # is the arm: per Site per season one keyed draw (`loop/matter.py`, `draw_factory(...)(site.id, "wear")`), the pool `wear_draw_pool`, the
    # obstacle `wear_draw_ob_step` per point of the Site's wear (the kind's rate plus the lattice pull), the band choosing the wear (Overwhelming
    # 0, Success half the rate, Partial the rate, Failure twice). The two `[CALIBRATE]` rows ship `None` (the design-dependent values are absent,
    # E-14; B98 sets them): the arm REFUSES with `Unspecified` naming the row while either is unset.
    # [ASSUMPTION; medium; Jordan to correct; revert: `wear_draw: False`] for the band multipliers.
    # [JUSTIFIED: engine/season/hole_register.yaml H-523 -- `site: Fixtures wear_draw`, graded `assumption`; the source draws wear and sizes neither the pool nor the obstacle's per-point size, so the arm and both rows are injected and swept False / True with two planted calibrations]
    wear_draw=False,                   # `H-523`, swept False (control, SHIPPED) / True (pool 4, step 0.12) / True (pool 6, step 0.08)
    wear_draw_pool=None,               # `H-523`, [CALIBRATE: the wear pool], read only under `wear_draw` True; `None` refuses
    wear_draw_ob_step=None,            # `H-523`, [CALIBRATE: the obstacle's per-point size], read only under `wear_draw` True; `None` refuses
    # B12a.12 (`09_WR_B_draws_not_thresholds` edit 3): ENDINGS ARE REACHED BY A DRAW. `False` is THE CONTROL: today's reaching (an eligible
    # row is reached), `endings_near` answers `[]`. `True` (SHIPPED, B98.24) is the arm: an eligible row (`world_q._ending_edges` and an act among its antecedents)
    # takes one keyed draw `(world_seed, tick, "realm", "ending:<name>")` in `world_q.endings_reached` / `endings_near`, the pool `ending_draw_pool_step`
    # per season the condition has stood (read off the opening Events' ticks) times the share of the edges it reads that an act opened, the
    # obstacle `ending_draw_ob` plus one per edge it reads that no act opened; Success or Overwhelming reaches it, Partial reports it `near`, Failure
    # neither. The arm REFUSES with `Unspecified` naming the row while either `[CALIBRATE]` row is `None`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-524 -- `site: Fixtures ending_draw`, graded `assumption`; the source draws the ending and sizes neither the pool per season stood nor the obstacle's base, so the arm and both rows are injected and swept False / True with two planted calibrations]
    # B98.24 SETS THE ARM ON AND BOTH ROWS, read at the planted world of `test_in27_endings.py` (one hold opened by an act and one commit inherited, so the acted
    # share is 1/2 and one unacted edge enters the obstacle), 200 seeds, the condition having stood 1 to 4 seasons. The carried sweep (a step of 0.5 / 1.0 / 2.0
    # against the even line plus a difficulty level) reached the row at NO seed at standing 1 in all twelve pairs (a pool of at most 1 dice cannot clear an even line
    # of 2.4 plus the unacted edge), so the row fell back to its premise: the arm must fire in play, which needs the pool step at the pool rule's base `pool_add`
    # (6, one base pool per season stood, scaled by the acted share) and the obstacle at the even line `even_line(pool_add)` (0.4 a die, 2.4), the highest of the
    # `difficulty_ob` ladder. Reached at 3 / 32 / 79 / 123 of 200 seeds at standing 1 / 2 / 3 / 4, near at 7 / 26 / 33 / 27.
    # [ASSUMPTION; medium; Jordan to correct; revert: `ending_draw` False and both rows `None`] for all three values.
    ending_draw=True,                  # `H-524`, swept False (control) / True (pool step 6, ob 2.4, SHIPPED)
    ending_draw_pool_step=6.0,         # [JUSTIFIED: hole_register.yaml H-524, swept on test_in27_endings' planted world] `H-524`, `pool_add` dice per season stood, read only under `ending_draw` True
    ending_draw_ob=2.4,                # [JUSTIFIED: hole_register.yaml H-524, swept on test_in27_endings' planted world] `H-524`, the even line of a `pool_add` pool (`sigma_leverage.even_line`), read only under `ending_draw` True
    # B12b.05 (`09_WR_B_weather_with_memory_and_the_year` edit 4): THE POOL SCALE OF AN ENDING OVER THE CONDITION OF SITES (`rosters.yaml: endings`' `site_band`
    # selector). The row's pool is the count of its selected Sites still above the band times this, through the one pool rule (`pool_of`, the shared `pool_add`
    # and `pool_floor`), so a realm with every Site fallen still rolls. Read only by a `site_band` row, and none ships. 1.0 is the unscaled count.
    # [ASSUMPTION; medium; Jordan to correct; revert: none, no roster row reads it] [CALIBRATE: pool scale and per-Site obstacle, joint calibration, OWED §B]
    site_band_pool_scale=1.0,
    # B12a.16 (`07_SE_kernel_repairs` D, `H-327`): ARRIVING TEACHES THE TRAVELLER THE PLACE. B98.25 FLIPPED IT to `on` (a declared HASH MOVER). `off` is THE CONTROL, the arm
    # the flip came from: MATTER's `travel.ended` write carries nothing, as before the item. `on` (SHIPPED): it carries `loop/matter.py::_arrival_report` -- the stores of the rung he now stands in (`stores:<default_store_kind>`, as `_stock_report`
    # builds it) and its holder (`held_by`, through `world_q.governing_hold`) -- which WITNESS deposits to the write's witnesses, the traveller among them. An arm outside
    # `rosters.yaml: arrival_reports` is refused at the barrier. No source names a setter or a calibration: the flip was B98's. Revert: `off`. Injection site: this line.
    # [JUSTIFIED: engine/season/hole_register.yaml H-525 -- `site: Fixtures arrival_report`, graded `assumption`; the source ships the arm `off` and names neither a setter nor a reading that flips it, so it is injected at the control and swept off / on]
    arrival_report="on",               # `H-525`, swept off (control) / on (SHIPPED, B98.25's flip)
    # B12a.51 (`07_SE_ground_and_granaries` §4 (b), CP-T08-02): WHICH PRODUCING SITES A SETTLEMENT IS ENDOWED WITH at the world's making
    # (`boot/realm.py::build_realm`'s site loop, through `endowment_for`, which reads `rosters.yaml: site_endowment`). `uniform` places `harbour` and `seam`
    # at every settlement (today's placement, B12a.51's control); `ground` places each territory's own row.
    # [ASSUMPTION; medium; Jordan to correct; revert: `endowment_mode: uniform`]
    # B12a.54 FLIPPED IT to `ground` (a declared HASH MOVER): each territory's own row of `site_endowment` is the placement. `uniform` is THE CONTROL, the arm the
    # flip came from (`harbour` and `seam` at every settlement; the realm hash and Site ids of B12a.53's tree byte for byte). Revert: `uniform`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-526 -- `site: Fixtures endowment_mode`, graded `assumption`; CP-T08-02 gives the arm and no territory's row, so the arm is injected and swept uniform (control) / ground (SHIPPED)]
    endowment_mode="ground",           # `H-526`, swept uniform (control) / ground (SHIPPED, B12a.54's flip)
    # B22.17 (`07_SE_campaign_supply_and_muster` (f); R-SE-35): WHICH TRAINING SITES A SETTLEMENT IS GIVEN AT THE WORLD'S MAKING (`boot/realm.py::build_realm`'s mint, through `training_for`,
    # which reads `rosters.yaml: training_endowment`). `uniform` (the control) gives none: today's realm, only `levy` can be raised; `ground` gives a fortress its barracks, so a fortress trains foot
    # (`recruit_limit`). Its own dial, a control arm beside `endowment_mode`, and it ships `ground` (three barracks, B22.17: a declared mover). Closed (`CLOSED_ARMS`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `uniform`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1282 -- `site: Fixtures training_mode`, graded `assumption`; the arm ships `ground` (R04.c4/2, ruling: nothing ships turned off), `uniform` is the control]
    training_mode="ground",            # `H-1282`, swept uniform (the control) / ground (SHIPPED) / ground with no row (the failure arm: nothing is planted)
    # B22.23 (`14_VERBS_MILITARY_C` Edit 7; `04_MB_playable_field_scenario`'s one fixture): WHETHER, AND HOW FULL, THE ARMIES ARE AT THE WORLD'S MAKING (`boot/realm.py::build_realm`, through `harness/army_presets.py::install`).
    # `off` (the control) holds none, so nobody forms an army verb; `empty` has each faction's first leader who may wage mint an EMPTY army through the fold, which its commander then raises and
    # organises with the six verbs by his own choice; `mustered` is the whole preset army (`install`'s plan), the world-gen arm. Closed (`CLOSED_ARMS`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1283 -- `site: Fixtures armies_at_build`, graded `assumption`; B22.33 flips the arm to `mustered` (the source's own bullet maps `army_presets: on` to it): nothing ships turned off, and `off` is the control]
    armies_at_build="mustered",        # `H-1283`, swept off (the control) / empty / mustered (SHIPPED, B22.33)
    # B22.22 (`14_VERBS_MILITARY_C` Edit 6, A-15, A-78): HOW HARD AN ARMY NOBODY HOLDS FINDS IT TO HOLD TOGETHER, the obstacle of the one keyed draw `world_q._dispersed` takes each season it stands leaderless (`aftermath_band`: the
    # pool is the season's, `pool_add` over no levels; the band's `task_fraction` is the share that holds, the rest go home). `None` is THE CONTROL: no army disperses. [ASSUMPTION; medium; Jordan to correct; revert: `None`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1284 -- `site: Fixtures leaderless_dispersal`, graded `assumption`; the source names the draw and the table and gives no figure, so the obstacle is injected and swept None / 0 / the shipped value / twice it]
    leaderless_dispersal=0.5,          # `H-1284`, swept None (the control) / 0.0 / 0.5 (SHIPPED) / 1.0
    # B12a.51 (`07_SE_ground_and_granaries` §4 (b)): SEASONS OF THE EATEN-KIND DEFICIT A GRANARY RUNG STARTS WITH under `ground`
    # (`07_SE_treasury_granary_B`'s seed, B12a.52). `0` is THE CONTROL: no territory stock. B12a.55 FLIPPED IT to `4` (a declared HASH MOVER):
    # every settlement's first rung above it is stocked at world-gen with four seasons of the grain and salt its settlements lack, so no cohort
    # is short at season 0 and the treasury is the clock. `0` under `ground` reproduces B12a.54's realm byte for byte. Revert: `0`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `granary_seasons: 0`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-527 -- `site: Fixtures granary_seasons`, graded `assumption`; the source gives the seed's shape and no count of seasons, so the count is injected at the control and swept 0 / 4 / 8]
    granary_seasons=4,                 # `H-527`, swept 0 (control) / 4 (SHIPPED, B12a.55's flip) / 8
    # B12a.53 (`07_SE_ground_and_granaries` §4 (d), H-303): HOW FAR THE LARDER WALK GOES. `first` is THE CONTROL: the draw is the first
    # stocked rung's alone and the remainder is not walked on (the rule before B12a.56). `through` walks the remainder up the ladder, so a short town
    # with a few units at home reaches the treasury above, and the debit is per rung. Projected by `world_q._larder_parts` into `LarderInput.walk`,
    # read by `modules/settlements/larder.py::larder_draw`. B12a.56 FLIPPED IT to `through` (a declared HASH MOVER): R4 is a completeness rule, so the
    # walk is shipped whether or not a seeded realm reaches it (B12a.56's reading: no draw cell names two rungs at seeds 0 to 2, two seasons).
    # `first` reproduces B12a.55's realm byte for byte. Revert: `first`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `larder_walk: first`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-528 -- `site: Fixtures larder_walk`, graded `assumption`; the source gives the continued walk and names no setting that ships it, so the arm is injected and swept first (control) / through (SHIPPED)]
    larder_walk="through",             # `H-528`, swept first (control) / through (SHIPPED, B12a.56's flip) / home_seat (built at S-R04.c6.05, ED-SE-0066; through, cut at the nearest seated rung above the home; the flip to it is H-1358) / through where the home rung holds the whole want (the walk stops at once)
    # B12a.58 (`16_PESSIMIST_GAME_the_world_draws` edit 1; the conversion rows are B12a.57's design): HUNGER IS DRAWN. `False` is THE CONTROL: today's
    # exact step (`body_step` times the units short), no draw taken, none of the three rows below read. `True` is the arm: per eater short this season one keyed
    # draw (`draw_factory(...)(pid, "hunger_severity")`), graded on the one ladder, the band choosing the multiple of that step (`hunger_band_steps`), read by
    # `world_q._hunger_severity` (B12a.61). B12a.62 FLIPPED IT to `True` (a declared HASH MOVER): a hard year is a draw per hungry eater, not one fall for
    # every cohort. `False` reproduces B12a.61's realm byte for byte. Revert: `False`. The shape matches `wear_draw`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `hunger_severity_draw: False`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-529 -- `site: Fixtures hunger_severity_draw`, graded `assumption`; the source draws the hunger step and names no setting that ships it, so the arm is injected and swept False (control) / True (SHIPPED, pool 4, obstacle 4.5) / True (pool 0, obstacle 4.5)]
    hunger_severity_draw=True,         # `H-529`, swept False (control) / True (SHIPPED, B12a.62's flip; pool 4, obstacle 4.5) / True (pool 0, obstacle 4.5)
    # The multiples of `body_step x units short` each band charges (`09_WR_B_draws_not_thresholds` edit 2; the wear draw's shape, `_WEAR_BAND_SHARE`'s):
    # Overwhelming spares, Success half, Partial today's step, Failure twice. Keyed by the ladder's band names; read only under `hunger_severity_draw` True.
    # [ASSUMPTION; medium; Jordan to correct; revert: `hunger_severity_draw: False`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-530 -- `site: Fixtures hunger_band_steps`, graded `assumption`; the source gives the four multiples and no document derives them, so they are injected and swept the shipped four / every band the control's one step / a harsher tail]
    hunger_band_steps={"Overwhelming": 0.0, "Success": 0.5, "Partial": 1.0, "Failure": 2.0},   # `H-530`, swept shipped (0 / 0.5 / 1 / 2) / flat (1 / 1 / 1 / 1) / harsher tail (0 / 0.25 / 1 / 3)
    # B12a.57's conversion (`proposals/2026-11-12-subsystem-audit-suite/proposals/16_PESSIMIST_GAME_hunger_draw_conversion.md` §1): THE POOL A COHORT'S BODY GIVES, the
    # score `hunger_body_pool x Person.body / condition_scale` through `sigma_leverage.pool_of` with the shared `pool_add` and `pool_floor` (never a hunger-local floor).
    # Read only under `hunger_severity_draw` True; `0` takes the body term off (the pool is `pool_add`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `hunger_severity_draw: False`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-531 -- `site: Fixtures hunger_body_pool`, graded `assumption`; the design gives the form and chooses the value so that depth moves Failure further than the body does, so it is injected and swept 0 / 4 / 8]
    hunger_body_pool=4,                # `H-531`, swept 0 (the body term off) / 4 (SHIPPED) / 8
    # B12a.57's conversion (§2): THE OBSTACLE A SHORTFALL GIVES, `hunger_depth_obstacle x (sum of want - take / sum of want)` over the eater's cells -- one share in (0, 1] of
    # the cohort's own want. 4.5 is the value at which the middle state (half the want short, a half body) keeps today's expected loss to three decimals; the anchor is itself an assumption.
    # Read only under `hunger_severity_draw` True.
    # [ASSUMPTION; medium; Jordan to correct; revert: `hunger_severity_draw: False`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-532 -- `site: Fixtures hunger_depth_obstacle`, graded `assumption`; the design anchors the value to the control's expected loss at one named state and no document sets it, so it is injected and swept 3 / 4.5 / 6]
    hunger_depth_obstacle=4.5,         # `H-532`, swept 3 / 4.5 (SHIPPED) / 6
    # B12a.64 (`16_PESSIMIST_WR_B` edit 2): A STRAINED SITE BREAKS, HOLDS OR KNITS BY A DRAW. After the wear write, a Site beside a broken Site (the pull's own reading,
    # `loop/matter.py::_broken_near`) that stands below the lowest floor of its kind takes one keyed draw; a kind whose `band_floors` cell is `{}` has no floor, so its one
    # edge is THIS ROW. Read only while `lattice_coupling` is non-zero (the control reads no row and takes no draw).
    # [ASSUMPTION; medium; Jordan to correct; revert: `lattice_coupling: 0`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-533 -- `site: Fixtures rupture_band`, graded `assumption`; the source names the row for a kind with no floor and gives its value, no document derives it, so it is injected and swept]
    rupture_band=100,                  # `H-533`, swept 50 / 100 (SHIPPED) / 200
    # B12a.64: THE OBSTACLE'S BASE, what holds a strained Site before any sound fabric beside it is counted (each Site of its own territory standing in its top band adds one).
    # The pool and the base were sized on the whole-dice sampler: re-read at the joint calibration of A-5/A-6 before the weight leaves 0.
    # [ASSUMPTION; medium; Jordan to correct; revert: `lattice_coupling: 0`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-534 -- `site: Fixtures rupture_base`, graded `assumption`; the source gives the value and no document derives it, so it is injected and swept]
    rupture_base=2,                    # `H-534`, swept 1 / 2 (SHIPPED) / 4
    # B12a.64: THE CAP ON THE POOL, the strain upon a Site (the count of broken Sites in its own and bordering territories, up to this).
    # [ASSUMPTION; medium; Jordan to correct; revert: `lattice_coupling: 0`, which reads no row]
    # [JUSTIFIED: engine/season/hole_register.yaml H-535 -- `site: Fixtures rupture_pool_cap`, graded `assumption`; the source gives the value and no document derives it, so it is injected and swept]
    rupture_pool_cap=6,                # `H-535`, swept 3 / 6 (SHIPPED) / 12
    # `W-E` / `H-123`. HOW MUCH BODY A WOUND COSTS WHEN THE SCENE SAYS THE SUBJECT BLED AND DID
    # NOT GO DOWN. Part E's `writes:` names the CELL and never the VALUE, and no in-chain document
    # supplies this one -- so it is declared, defaulted and swept rather than chosen in a body,
    # which is what `H-114` measured the cost of (`harm` defaulted to the whole body, so a fold at
    # `Wounded` deleted the person). The default introduces NO CONSTANT: it scales the body by the
    # health fraction the ENGINE computed. `total` is the CONTROL and is the code exactly as it
    # stood before `W-E`. Injection site: this line, read by `_eff_kill`.
    wound_harm_model="scene_fraction",  # `H-123`, swept scene_fraction / total / none
    # v11 CP-T03-07 (P32): WHETHER A FIGHT LEAVES A LASTING MARK on `Person.body_ceiling`
    # (`rosters.yaml: body_mark_models`). SHIPPED LIVE at `drawn` (B98.04: B14.23's roll, `U5b_PC_residue` section 7; over 200
    # seeded survivors at the limit Failure .44, Partial .165, Success-or-better .395, each above 0, the source's gate), on REM-52's
    # precedent for a harm (`body_step` above: the live arm ships, `deepest_gate` and the control are one named value away)
    # [ASSUMPTION; medium; Jordan to correct; revert: deepest_gate]. `none` is the control: no ceiling moves.
    # Injection site: this line, read by `loop/effects_combat.py::_eff_kill`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-258 -- the gate and the ceiling walk are the CP-T03-07 home's; only whether the live arm ships is undocumented, so it is injected and swept none / deepest_gate / drawn]
    body_mark_model="drawn",           # `H-258`, swept none (control) / deepest_gate / drawn (SHIPPED, B98.04)
    # B14.23 (`H-567`). THE OBSTACLE OF THE LASTING MARK'S ROLL, read only under `body_mark_model` `drawn`: a survivor at his limit rolls once
    # (`loop/effects_combat.py::_marks`, the one pool rule on the untrained default, his body band entering as levels through the `wounds` source,
    # the one sampler) and the net meets this obstacle on the one ladder. Fractional like every obstacle (A-5); under `deepest_gate` and `none`
    # it is read by nothing. The seed value is the even line of a pool of `pool_add` dice (`sigma_leverage.even_line`, 0.4 a die); B15 sets it with the flip.
    # [ASSUMPTION; medium; Jordan to correct; revert: `body_mark_model: deepest_gate`, which reads no obstacle]
    # [JUSTIFIED: engine/season/hole_register.yaml H-567 -- `site: Fixtures mark_ob`, graded `assumption`; no document gives how hard it is to mend clean at one's limit, so it is injected and swept 1.2 / 2.4 / 4.8]
    mark_ob=2.4,                       # `H-567`, swept 1.2 / 2.4 (seed value, read only under `drawn`) / 4.8
    # B15.06 (`H-574`). HOW HARD A FELLED BODY IS TO KILL, per cause: the obstacle `queries/world_q.py::mortal_terms` answers for `death`,
    # `yield` and `blood` (PHY_A A3's three terms; `spell` has none until B37). Fractional like every obstacle (A-5). Shipped at B15.06 at an
    # unreachable control, 99.0 a cause (PC_A's "an obstacle no pool can beat"), under which every felled body dies as before the draw. B15.07's
    # sweep (0..4 a cause, 1,000 felled parties a cell, `H-574`) SETS THE SHIPPED VALUES: a felling under `death` terms is a death about half the
    # time, one whole obstacle step less lethal a term down the terms' intent (`yield`, then `blood`), on the one sampler and pool the mark roll takes.
    # [ASSUMPTION; medium; Jordan to correct (D-19, in the PR body); revert: 99.0 a cause, the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-574 -- `site: Fixtures mortal_wound_ob`, graded `assumption`; no document gives how hard a felled body is to kill, so it is injected and swept]
    mortal_wound_ob={_c: _v for _c, _v in (("death", 3.0), ("yield", 2.0), ("blood", 1.0), ("spell", 1.0)) if _c in MORTAL_CAUSES},   # `H-574`, swept 99.0 (control) / 0..4 a cause; death 3 / yield 2 / blood 1 SHIPPED (B15.07)
    # `H-184` (split out of `H-98`). WHERE THE `Wounded` BAND STARTS: the threshold `wounds` must be
    # strictly above for a standing subject to read `Wounded` rather than `Untouched`. The edge is
    # `rosters.yaml: combat_band_edges` and `None` MEANS ITS VALUE (`0`, any wound), so the number is
    # authored once -- `field_walls_dr`'s precedent, and for its reason: a literal `0` here would be a
    # second copy that drifts the day the roster is edited. An int, or the NAME of a
    # `wound_quantities` member, overrides it. Injection site: this line, read by
    # `seam/ladder.py::degree_of` -> `combat_degree`, handed the world's fixtures by `loop/resolve.py`.
    # Only this edge is swept; the `Felled` edge is the engine's own verdict and re-deciding it would
    # re-decide who went down (Jordan 2026-09-04: *the combat engine determines the result there*).
    # [JUSTIFIED: engine/season/hole_register.yaml H-184 -- where the Wounded band starts; the ruling reads the band off the scene and the engine does not separate a decisive win from a narrow one beyond wound count, so the threshold is injected and swept 0 (= None, SHIPPED) / 1 / max_wounds]
    combat_wounded_above=None,         # `H-184`, swept 0 (= None, SHIPPED) / 1 / max_wounds
    # M4 (`ED-IN-0279` clause (a)). `H-148`'s question asked of mass_battle's own result instead
    # of a scene's `WoundTracker` -- HOW MUCH `Person.body` A LOST FIELD COSTS. `total`/`none` are
    # the same two controls `wound_harm_model` ships above, for the same reason. Injection site:
    # this line, read by `_eff_march` (`loop/effects.py`). The default is settled
    # by `wound_harm_model`'s own precedent (Jordan, 2026-09-04: *"the combat engine determines
    # the result there"*) applied to this magnitude too (`rosters.yaml`'s `field_casualty_models`
    # note).
    # ⚠ NOT YET REGISTERED ON `hole_register.yaml`'s `site:` column, with
    # `field_morale_weight`/`field_grudge_weight` below.
    field_casualty_model="scaled_by_degree",  # `H-148`, swept scaled_by_degree / total / none
    # `H-148`, second half: HOW MUCH `Person.stance` A LOST FIELD MOVES against the winning
    # faction (the grudge) and against the loser's own creed (the morale hit) -- one weight for
    # each, on the ruled shape `(referent, valence, weight)` `queries/person_q.py::stance_toward`
    # already sums. #353 states neither the referent's valence sign nor its magnitude; declared,
    # defaulted and swept rather than chosen in a body. Injection site and register row: as
    # `field_casualty_model` above, deferred to the same reader.
    field_morale_weight=1,   # `H-148`, swept 0 / 1 / 3
    field_grudge_weight=1,   # `H-148`, swept 0 / 1 / 3
    # `H-150`. THE DEFENDER DR A WALLED FIELD ADDS -- A.9's one Walls number,
    # applied 1:1 to the engine's own `Army.dr` (an ASSUMPTION about the unit, which is why it is
    # swept). `None` (the flat row, the control since B17.01 shipped `3`) MEANS A.9's NUMBER, NOT "NO WALLS": `engine/` cannot name
    # `systems/`, so the 3 stays authored once, at `terrain.WALLS_DEFENDER_DR`, and the engine reads it
    # when this is `None` -- a literal 3 here would be a second copy that drifts the day A.9 is
    # re-ruled (B17.01 nonetheless ships the spelled-out `3` below, plan-ordered, and the retired `test_cp_t04_05_graded_walls` pinned it equal to that owner). An int overrides it for the season: `3` spells A.9's number out (it reproduces `None`
    # at fort_level 1.0; CP-T04-05 grades it `int(3 * fort_level)` below that, `None` stays binary), `0` is the CONTROL (the only live
    # difference between a walled and an open field removed), `1` the middle arm. Injection site: this
    # line, read by `seam/wrappers/mass_battle.py::field_input` into the record's `walls_dr` (`31c`).
    # B17.01 SHIPS `3`, A.9's number spelled out: with CP-T04-05's scaling it is the archived table's +3 at a full garrison and
    # proportionally less below, and `None`, the flat row, stays in the sweep as the control.
    field_walls_dr=3,     # [JUSTIFIED: B17.01 -- A.9's Walls DR scaled by the garrison's condition (CP-T04-05), the archived table's +3 at a full garrison; H-308 graded as shipped] `H-150`, swept 3 (A.9, SHIPPED) / 0 (control) / 1 / None (the flat row, control)
    # CP-T04-01 (`H-359`). WHAT A HEADCOUNT SIDE IS MADE OF: `person` IS SHIPPED (B17.01) -- one subunit per commanding
    # person, sized by `under_arms_cap` of his own weight, and `_eff_march` scales each side's person by HIS subunit's ratio
    # and names, on the band Event, the person whose subunit broke first. `side` is the control: one subunit sized by the
    # side's Σ weight, every body of the side scaled by the SIDE's survivor ratio. A side that holds an order of battle, or
    # faces one, is unchanged by either value. Injection site: this line, read by
    # `seam/wrappers/mass_battle.py::field_input` into the record's `units`; the module refuses any other string.
    field_units="person",  # `H-359`, swept person (SHIPPED) / side (control) [JUSTIFIED: B17.01 -- a field is fought by the persons who command it, each scaled by his own subunit; H-359 default shipped]
    # CR-24 (`H-360`). WHAT A FOUGHT FIELD COSTS THE WINNER: `engine` IS SHIPPED -- each winner's `body` is scaled by his own
    # side's (or, under `field_units: person`, his own subunit's) survivor ratio from the engine's result, `body` ONLY: a
    # winner earns no stance row (no grudge, no morale hit) and is never in `touched`. `off` is the field as it was (the
    # winner is not written), and is the control. Read by `loop/effects_combat.py::_eff_march`, which refuses any other
    # string (`rosters.yaml` `field_winner_casualty_arms`).
    field_winner_casualties="engine",  # `H-360`, swept off (control) / engine (SHIPPED)
    # v9 IN-52 (`H-241`). THE LEVY-TO-FIELD FEED'S ARM [ASSUMPTION LF-1..LF-3, delegated-ruled,
    # `_part5` §J.2]: `True` bounds each side's fielded troops by its treasury at the field's ration
    # (`modules/settlements/provision.py`) and debits what the field eats (`_eff_march`); `False` is the
    # CONTROL, THE CLASS DEFAULT -- every field is Σ weight, as before the feed. B12b.47 BUILT THE RATION'S KINDS (`field_ration_kinds`, below) and
    # FLIPPED THE ARM IN THE SHIPPED REALM; B22.36 REVERTED THAT FLIP (`REALM_SWEEP` below sets False): the levy decides a field's size again. THE CLASS DEFAULT
    # STAYS False because ON, the B12b.24 refusal fires at every world built with no stocked treasury (hand-built and case worlds), 350 reds in 35
    # of the 58 test files that construct one (`hole_register.yaml` H-241's cite). Injection site: `REALM_SWEEP`/`REALM_FIXTURES`, read by `seam/wrappers/mass_battle.py::provision_input`.
    field_provisioning=False,  # `H-241`, swept False (SHIPPED, the control, the class default) / True (the store-fed arm) / True on empty treasuries
    # B22.16 (`07_SE_campaign_supply_and_muster` (d), (e); R-SE-34, `H-212`). A STANDING RATION: `True` feeds an army that stands on another faction's land (`world_q.away`) from the treasury of the
    # march that took it there (`loop/matter.py`, `settlements.provision`, the field's own entry on the same stock) and takes its weight units off the cohort's own larder draw
    # (`world_q._larder_parts`), so a head eats once; `False` (the control) is the larder as it was, the army fed by its cohort at home and by nobody abroad. B98.55 FLIPPED IT ON (a declared mover).
    # [ASSUMPTION; medium; Jordan to correct; revert: `False`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-212 -- `site: Fixtures standing_ration`, graded `assumption`; the source states the on arm and its conservation (a head eats once), and B98.55 turned it on]
    standing_ration=True,     # `H-212`, swept False (the control) / True (SHIPPED, B98.55) / True on an empty treasury
    # U5d_SE §4 (`H-241`). WHICH OF THE LARDER'S KINDS A FIELD EATS: the ration the field reads (`world_q.field_ration`) is
    # `subsistence_weight` cut to the kinds listed here -- a kind bounds a field only if this lists it AND `subsistence_weight`
    # weights it. SHIPPED `("grain",)`: a grain-only treasury fields troops; `("grain", "salt")` is the larder's whole ration
    # (a treasury short of salt fields nobody) and is the control. Read only under `field_provisioning`: OFF in a hand-built world and (B22.36) in the shipped realm.
    # [JUSTIFIED: engine/season/hole_register.yaml H-241 -- `site: Fixtures field_ration_kinds`, graded `assumption`; U5d_SE §4 ships the list at `["grain"]` and the source gives no other value]
    field_ration_kinds=("grain",),  # `H-241`, swept ("grain",) (SHIPPED) / ("grain", "salt") (the larder's whole ration, control)
    # B20.14 (SCN section G). WHAT A WON FIELD DOES AFTER IT: `withdraw` (SHIPPED) re-homes each routed defender who is not removed to the nearest rung his faction holds
    # above the field and eases one negative row toward his own faction off each winner; `off` is the field as B20.13 left it, and is the control. Read by
    # `loop/effects_combat.py::_eff_march`, which refuses any other string (`rosters.yaml` `field_aftermaths`). The shipped realm fights no field at one season (seeds 0 to 7).
    # [JUSTIFIED: B20.14 (SCN section G, `04_MB_playable_field_scenario.md`) -- the item names this switch (`off` the control, `withdraw` shipped); no document gives the aftermath's magnitude beyond one row a winner, and the destination is the faction's own hold, so the arm is declared and swept off (the control) / withdraw]
    field_aftermath="withdraw",  # B20.14, swept off (control) / withdraw (SHIPPED)
    # B23.05 (U5d-LAND D6, edit 4; A-68, A-70): AN UNOPPOSED ENTRY ONTO LAND ANOTHER FACTION HOLDS IS READ BY ONE DRAW. `on` (SHIPPED, v16 §1.2 pt 1): `_eff_march`'s
    # `Unopposed` band takes `world_q.entry_ending`'s keyed draw `(world_seed, tick, act id, "entry")`; Overwhelming and Success read `aggression` (the entrant occupies),
    # Partial and Failure `trespass` (he does not: `world_q.occupies`). `off` is the control: every unopposed entry is aggression and no draw is taken (today's behaviour).
    # The levels (the pool) and the obstacle's terms are the two rows below. Read by `loop/effects_combat.py::_eff_march`; `ENTRY_DRAW_ARMS` closes the arm.
    # [JUSTIFIED: engine/season/hole_register.yaml H-1301 -- `site: Fixtures entry_draw`, graded `assumption`; A-68 rules the entry is graded and names its inputs, not the numbers; swept off / on / on at the levels doubled]
    entry_draw="on",                   # `H-1301`, swept off (control) / on (SHIPPED) / on with `entry_draw_levels` doubled
    # [JUSTIFIED: engine/season/hole_register.yaml H-1301 -- D6's pool, each a named level [ASSUMPTION; medium; Jordan to correct]: per open strife strand naming both factions, the holder's regard for the entrant below zero, a standing war between them; summed, then the one pool rule (`pool_of`, `pool_add`, `pool_floor`)]
    entry_draw_levels={"strands": 2, "regard": 2, "war": 4},   # `H-1301`, swept as `entry_draw`
    # [JUSTIFIED: engine/season/hole_register.yaml H-1301 -- D6's obstacle [ASSUMPTION; medium; Jordan to correct]: a base, raised when the realm's parliament sits (`world_q.parliament_sits`) and when no war stands between the two]
    entry_draw_ob={"base": 2, "parliament": 1, "peace": 1},    # `H-1301`, swept as `entry_draw`
    # B23.12 (IS-B3-FA-04 (3); A-74, A-47): THE REGARD BELOW WHICH A PERSON'S DISLIKE OF THE PERSON HOLDING A PLACE IS AN OCCASION TO THINK OF MARCHING ON IT (`rosters.yaml:
    # march_occasions`' `grievance`, read by `world_q.field_occasions`), in `person_q.regard`'s unit (valence x weight summed, plus the judged terms). It opens the occasion
    # and decides nothing: whether he marches is his choice, and what the march comes to is the field's. `None` is the control: the reader answers false. SHIPPED ON (v16
    # §1.2 pt 1): -5.0, one full conviction against him (valence -5 at weight 1), or five lost fields' grudges at the shipped `field_grudge_weight`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-1302 -- site: Fixtures march_grievance_regard, graded `assumption`; IS-B3-FA-04 names the setting and no value; tests run -5.0 (SHIPPED) and the None control only; the -2.0 sweep point is declared, not run]
    march_grievance_regard=-5.0,       # `H-1302`, run at -5.0 (SHIPPED) and None (control); -2.0 declared, not run
    # B23.05 (U5d-LAND D7; A-76 (B)): WHAT "THE REALM'S PARLIAMENT IS WORKING" READS. `bench` (SHIPPED): any working realm bench stands in
    # (`world_q.parliament_sits`). `body`: the Court Parliament's own working state (H-90), which is unbuilt, so the arm reads the same interim bench
    # [ASSUMPTION: the `body` arm's reader is B21c's CR-38 bench state -- basis: D7's "until the Court Parliament (H-90) is built"]. `PARLIAMENT_READINGS` closes the arm.
    # [JUSTIFIED: A-76 (B), ruled: built switchable, fixture `parliament_reading: bench | body`, shipped `bench`]
    parliament_reading="bench",        # A-76 (B), bench (SHIPPED) / body (H-90 unbuilt: reads the bench)
    # IN-08 H3 (`ED-IN-0261`'s scar model). The scar is a COUNT per pursuit, one per observer per
    # violated pursuit (`loop/resolve.py::_scar_witnesses`), so it has no magnitude to sweep. What IS open is WHETHER THE ACTOR COUNTS AS AN OBSERVER OF
    # HIS OWN ACT, and that is this arm. Injection site: this line, read by `_scar_witnesses`.
    # `False` -- the actor is scarred exactly when `epistemic.observers_for` admits him, like anyone
    # else (no actor rule at all; under `all_five` the witness-key channel admits the actor, under
    # `presence_only` only if he stands where the act happened). `True` -- the actor is never
    # scarred by his own act. ⚠ THE CONTROL IS NOT "TODAY'S BEHAVIOUR": the mechanism changed shape
    # at H3 (participant float -> observer count), so no arm reproduces the pre-H3 tree. `False`
    # is shipped as the arm that ADDS NO RULE to `observers_for`'s answer.
    # [JUSTIFIED: engine/season/hole_register.yaml H-128 -- the moral-wound row; ED-IN-0261 rules the unit (a count) and the trigger (witnessing) and leaves the actor's own standing as a witness unstated, so it is swept]
    scar_excludes_actor=False,         # `H-128`, swept False (SHIPPED, no actor rule) / True
    # IN-08 H9 / `ED-IN-0261`'s threshold 2 (*"WEIGHT SHIFTS, others gain proportionally"*): THE
    # FRACTION OF A PURSUIT'S WEIGHT A PERSON GIVES UP ONCE THEIR SCAR COUNT ON IT REACHES 2, shared
    # among their other held pursuits in proportion to those weights (total weight conserved).
    # Injection site: this line, read by `decision/choose.py`'s `make_chooser` -> `options.project`
    # -> `queries/person_q.py::crisis_weights`. A READER: it writes nothing and `Person.pursuits`
    # is untouched. `0.5` SHIPS (v16 R02.ch, [ASSUMPTION; medium; Jordan to correct; revert `0`, the control]):
    # it moves every outcome of a person at a count of 2, and the sign test that feeds the counts is itself a candidate
    # reading (see `H-128`). At `0` the chooser reads `p.pursuits` itself, so the hash and the
    # fork divergence are those of the tree without the arm.
    # [JUSTIFIED: engine/season/hole_register.yaml H-187 -- the threshold-2 weight shift; ED-IN-0261 rules THAT the weight shifts and the others gain proportionally, and states no magnitude]
    scar_weight_shift=0.5,             # `H-187`, swept 0 (control) / 0.5 (SHIPPED, R02.ch) / 1
    # v9 IN-23 (CARRY-STABILITY, ruling R7): HOW MANY SEASONS OF HIS OWN LEDGER A PERSON'S ESTIMATE
    # OF A HOLDER'S LEGITIMACY OR A RUNG'S STABILITY READS (`queries/person_q.py::recent_claims`,
    # anchored on his newest claim). 20 is `confidence_default` / `claim_decay_per_season`, 100 / 5
    # (H-09, H-40): the seasons an unrefreshed claim takes to decay to confidence 0, so the window
    # holds every claim the decay clock still credits and drops none it does [ASSUMPTION; medium;
    # Jordan to correct]. A whole number >= 1; `recent_claims` raises on anything else.
    # Injection site: this line, read by `harness/storybar.py::estimates` (the STORY-BAR instrument,
    # the Queries' only reader; no chooser reads it).
    # [JUSTIFIED: engine/season/hole_register.yaml H-224 -- R7 rules the estimate a windowed read over the person's own ledger and gives no window; 20 is derived from the H-09 / H-40 constants, swept 1 / 4 / 20; read by the STORY-BAR instrument only]
    estimate_window_seasons=20,        # `H-224`, swept 1 / 4 / 20 (SHIPPED)
    # `H-146` / `ED-IN-0261`. WHICH `pursuit_axes` MEMBER GATES `opening_set` -- deontology as a
    # REFUSAL, read by `decision/options.py::opening_set`. The axis NAME is ruled (`deontological`, the
    # NEG pole of `deontological/instrumental`) and the THRESHOLD is the person's own projected
    # weight, so there is no magnitude here to sweep. `None` is the CONTROL and is SHIPPED, but NOT
    # because no matching axis exists today -- a `layer-conformance` attack (2026-09-27) found that
    # `deontological_instrumental` (`references/descriptor_registry.yaml:179`, negative = the
    # deontological pole) WOULD arm this gate on the 15x7 basis. `None` is shipped because arming it
    # is an unruled design choice, not because the axis is unavailable -- `H6` has landed (IN-08);
    # arming waits on G-3's ruling (H-146 unarmed), not on this row.
    refusal_axis=None,                 # `H-146`, control None (SHIPPED)
    # `H-475` (B10.25; `16_PESSIMIST_CHAR_C` "The resolution, decided" 4, A-24). HOW SURELY A SCRUPLE STOPS A MAN: `decision/choose.py::make_ranker` strikes a candidate whose
    # `options.scruple` margin is positive; at `0` that is the THRESHOLD (every positive margin is struck, today's gate) and at `T > 0` the candidate is struck with probability
    # `1 - exp(-margin / T)` on the person's own draw `scruple:<verb>:<subject>`, so a large margin stops him nearly always and never certainly and a small one usually gives way.
    # `0` is the CONTROL and SHIPS; the gate is armed nowhere (`refusal_axis` None); B10.32 read the arming (H-146, H-475) and did NOT ship it: `0.2` is B98's, after BA1's cells (B98.88 read it at R06.ch: its licence is red, `H-1422`, and it stays 0). Must be >= 0. [ASSUMPTION; medium; Jordan to correct; revert: 0, the threshold.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-475 -- site: Fixtures scruple_temperature, graded `assumption`; the proposal's own gate arm is 0.2 and Jordan gave no value, so it is injected at the control and swept 0 / 0.1 / 0.2 / 0.4]
    scruple_temperature=0.0,           # `H-475`, swept 0 (control, SHIPPED) / 0.1 / 0.2 (the arm B10.32 read and did not ship) / 0.4
    # `H-155` (r2 `02_THE_WRIT_AND_THE_WORD.md` §A.10.2, `ED-IN-0222`). HOW
    # FAR A RUMOUR MAY DRIFT A BARE NUMBER at `Partial`. r2's own words give the fixture its
    # licence on `default_transfer_amount`'s precedent (`:432-436` above): "direction ruled,
    # magnitude open, is exactly a fixture." `0` is the CONTROL -- `_told_value`'s drift branch
    # reads `math.ceil(band * abs(before))` and a `0` band makes that `0`, so no draw can ever
    # clear the `max_delta < 1` floor and the branch is a verbatim no-op, reproducing the
    # pre-15b told channel exactly for a numeric claim. Shipped at `0.5`, not the control: unlike
    # `body_step` (H-125), this magnitude scales PROPORTIONALLY to whatever the claim already
    # carries rather than adding an absolute quantity into an economy the corpus may not stock, so
    # the "famine with no larder" hazard that forced `body_step` to the control does not apply
    # here, and the mechanism's own falsifier (§A.10's OBSERVABLE) asks for a telling that is
    # actually lossy at `Partial`, not one parked inert pending a later ruling.
    # [JUSTIFIED: engine/season/hole_register.yaml H-155 -- the drift band; r2 states the direction and leaves the magnitude, and the sweep brackets no-drift / shipped / aggressive]
    told_drift_band=0.5,               # `H-155`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # v12 B11.55 (`16_PESSIMIST_SC_E` edit 1, C3-K1): A HEARER WHO HOLDS THE FIGURE FIRSTHAND HEARS IT AS HE HOLDS IT at a `Partial` telling of an amount, instead of the drifted copy (`loop/witness.py::_told_value`). A switch, not
    # a number: `True` SHIPS (an honest teller's partial telling no longer lowers a knower's `record` of him), `False` is the control, today's drifted copy.
    # [JUSTIFIED: engine/season/hole_register.yaml H-155 -- the told channel's numeric loss; the telling that reaches a firsthand holder is the one case the copy has a figure to be measured against, swept True (SHIPPED) / False (the control)]
    knower_hears_true=True,            # `H-155`, swept False (control) / True (SHIPPED)
    # `H-177`..`H-179` (telling workplan `T3a`, `ED-IN-0282`; `RULINGS.yaml` CAT-3, closed: store
    # the teller, grade the claim WHEN READ by the hearer's relation to them). HOW MUCH A HEARER
    # CREDITS A CLAIM SOMEONE TOLD THEM, read by `queries/person_q.py::teller_weight` -- the `weigh`
    # `LedgerReader` ranks a person's own claims by in `belief_contradicts`. A told claim weighs
    # `clamp01(told_weight ** hops * relation * record)`, `relation = 1 + rank_gain*rank +
    # regard_gain*clamp(regard/STANCE_MAX, -1, 1)`, `record` = `H-183`'s factor below. CONTROL
    # FIRST: at `told_weight` 1.0 and every gain 0 every claim weighs exactly 1.0 and the reader
    # orders as it did before `T3a` -- the realm hash and `corpus_run 0` are byte-identical there.
    # SHIPPED: `told_weight` 0.5, so, while `rank` reads 0 (`H-181`) AND `record` is neutral (the
    # teller has no checkable record, or `record_gain` is 0), one hop of hearsay reaches at most
    # 0.5 x 1.5 = 0.75 and never outranks the hearer's own firsthand claim by being newer. At
    # NEUTRAL regard a good record ALONE gives 0.5 x 1 x 1.5 = 0.75 (< 1); 1.0 needs `relation` x
    # `record` >= 2, i.e. `relation` >= 4/3 (regard >= 2/3 of STANCE_MAX) at the best record. Gains 0.5
    # [ASSUMPTION], which at the extremes moves a told claim's weight by half either way. Read
    # only on a claim that names a teller.
    # [JUSTIFIED: engine/season/hole_register.yaml H-177 -- the hearsay discount; CAT-3 rules THAT a told claim is graded when read and gives no magnitude, so it is injected and swept 1.0 / 0.5 / 0.25]
    told_weight=0.5,                   # `H-177`, swept 1.0 (control, WITH the three gains 0) / 0.5 (SHIPPED) / 0.25
    # [JUSTIFIED: engine/season/hole_register.yaml H-178 -- rank's gain on a teller's weight; CAT-3 orders lord > peer, no magnitude; DORMANT while `rank` reads 0 (H-181)]
    rank_gain=0.5,                     # `H-178`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # [JUSTIFIED: engine/season/hole_register.yaml H-179 -- regard's gain on a teller's weight; CAT-3 orders peer > enemy, no magnitude, so it is injected and swept 0 / 0.5 / 1.0]
    regard_gain=0.5,                   # `H-179`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-183` (telling workplan `T6`, `ED-IN-0282`). HOW FAR A TELLER'S RECORD MOVES THE WEIGHT OF
    # THEIR HEARSAY: `record = 1 + record_gain * (agree - dis) / (agree + dis)` over the hearer's
    # claims that teller passed on, each paired with the hearer's OWN firsthand claim on the same
    # `(subject, predicate)` (`queries/person_q.py::record`); no pair is exactly 1.0, neutral.
    # `0` is the CONTROL: `record` is 1.0 whatever the ledger holds, so every weight is its pre-`T6`
    # value. Shipped `0.5` [ASSUMPTION]: a teller who was always right weighs half again as much as
    # a stranger, one who was always wrong half as much.
    # [JUSTIFIED: engine/season/hole_register.yaml H-183 -- record's gain on a teller's weight; no document gives the gain, so it is injected and swept 0 / 0.5 / 1.0]
    record_gain=0.5,                   # `H-183`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-180` (B10.63; `02_CHAR_relations_have_a_ground` edit 5). HOW MUCH LESS A HEARER CREDITS A CLAIM ABOUT A MAN TOLD HIM BY THAT MAN'S RIVAL:
    # `teller_weight` multiplies by `clamp(1 - rival_gain, 0, 1)` when the hearer holds the teller's own `bond:rivalry` claim on the claim's
    # subject, told to him (`chain[0]` the teller). `0` is the CONTROL and is SHIPPED [ASSUMPTION], so every claim weighs what it weighed before.
    # [JUSTIFIED: engine/season/hole_register.yaml H-180 -- the discount on a rival's report; no document states the magnitude, so it is injected at the control and swept 0 / 0.5 / 1.0]
    rival_gain=0.0,                    # `H-180`, swept 0 (control, SHIPPED) / 0.5 / 1.0
    # B25.20 (S2D edit 4; FI08 §3). HOW MUCH A HEARER'S OWN LIVE `tie` TO A TELLER RAISES THE WEIGHT HE GIVES WHAT THAT TELLER TOLD HIM: `teller_weight`'s
    # `relation` gains `tie_gain x queries/person_q.py::tied(p, teller)`, the band's share of the bond (`rosters.yaml: task_fraction`, Partial half). Directed: it reads the
    # hearer's own edge, so a tie by A to B changes nothing about what A tells B. `0` is the CONTROL: `tied` is not read and every weight is the tree before the term.
    # SHIPPED `0.5` -- IN-32's value (FI08 "The problem": `tie_gain` 0.5, the arm S2D's gate names against 0) -- under Jordan's ruling of 2026-12-07 (*"don't ship at 0
    # weighting for stuff"*); nobody derived the size. Swept {0, 0.5, 1.0} on `build_realm` seeds 0-2, two seasons (the receipt's reading). [ASSUMPTION; medium; Jordan to correct; revert: 0 is the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 -- site: Fixtures tie_gain, graded `assumption`; S2D edit 4 gives the term and names no value, FI08 names 0.5, so it is injected and swept 0 / 0.5 / 1.0]
    tie_gain=0.5,                      # B25.20, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-192`, `H-193` (v9 IN-18 `G1`, judged regard; `ED-IN-0282`). HOW FAR WHAT A PERSON MAKES OF
    # ANOTHER'S DEEDS MOVES THEIR REGARD FOR THEM: `queries/person_q.py::regard` = stored stance +
    # `judged_gain` x the deeds they hold firsthand + `told_valence_gain` x the deeds they were
    # told, each deed scored by the holder's own pursuits against the deed's alignment
    # (`deeds_judged`). `0` is the CONTROL. SHIPPED LIVE at the sweep's midpoint 0.5 for both, per
    # Jordan's ruling of 2026-10-09 (B-E): *"Gains are improvements and therefore ship."* [ASSUMPTION;
    # medium; Jordan to correct; revert: set both back to 0.0 (the control)] -- the ruling ships the
    # gain and names no magnitude. A live gain can move the realm (`teller_weight`'s `relation` reads
    # regard; seed 0 measured unmoved, H-192). At 0 `regard` reads no ledger and is the stored half exactly. Separate from
    # `regard_gain` (`H-179`): see `regard`'s docstring.
    # [JUSTIFIED: engine/season/hole_register.yaml H-192 -- the judged half's gain; no document gives how much a witnessed deed moves regard, so it is injected and swept 0 / 0.5 / 1.0; shipped live at 0.5 per Jordan's 2026-10-09 ruling]
    judged_gain=0.5,                   # `H-192`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # [JUSTIFIED: engine/season/hole_register.yaml H-193 -- the told half's gain; no document gives how much a deed one was told of moves regard, so it is injected and swept 0 / 0.5 / 1.0; shipped live at 0.5 per Jordan's 2026-10-09 ruling]
    told_valence_gain=0.5,             # `H-193`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-194` (v9 IN-18 `G2`, polarity in §F2 term 2). WHICH WAY REGARD FOR AN ACT'S SUBJECT PULLS
    # ON IT: `legacy` adds `stance_toward(p, subject)` to every candidate (the pre-G2 term);
    # `declared` adds G1's `regard` and negates it where the subject is the act's OPPONENT, so a
    # grudge makes `fight` on its object score higher (`decision/choose.py::stance_term`;
    # `rosters.yaml: stance_polarities`). `declared` is SHIPPED by CR-16 (v10, B10-07b); `beneficiary` was read at B98.16 and withheld
    # [ASSUMPTION; medium; Jordan to correct; revert: set this back to "legacy" (re-pin what CR-16 re-recorded: the
    # seeded goldens, the `test_season_shape` figures, `test_sc01_the_bar`'s proceedings, `test_h9`'s seed); the
    # `subject_is_opponent` repair need not revert]: the sign is derived from the row's own columns
    # and IN-25's gain (`stance_gain`, below) is inert at `legacy`. `legacy` is the CONTROL, the
    # pre-G2 term verbatim, and stays selectable.
    # [JUSTIFIED: engine/season/hole_register.yaml H-194 -- the polarity arm; §F2 gives the term and no sign by role, so the readings are declared and swept legacy / regard / declared]
    stance_polarity="declared",        # `H-194`, swept legacy (control) / regard / declared (SHIPPED, CR-16) / beneficiary (read at B98.16, withheld)
    # B38.01: which test of a stored affiliation intensity counts as HOLDING it (`person_q.stands_for`, `rosters.yaml: held_readings`), read by `world_q._held`
    # (`commensurate`, `incompatible_span`) and `conviction_after_crisis`. `any` is every key stored above zero, the reading before the fixture;
    # `stands` is the affiliations he stands for (an intensity above the scale's midpoint). SHIPPED `any`, the control; the flip is B38.03's.
    # [JUSTIFIED: engine/season/hole_register.yaml H-1561 -- `site: Fixtures held_reading`, graded `assumption`; swept `any` (control, shipped) / `stands` (live)]
    # [ASSUMPTION; medium; Jordan to correct; revert: set it back to `any`]
    held_reading="any",                # `H-1561`, swept any (control, SHIPPED) / stands
    # `H-248` (v10 CR-17; M1, AQ-X1 (b)). WHETHER A PERSON'S CHANCE OF SUCCEEDING ENTERS THE RANKING: the pursuit term of
    # a CONTESTED candidate is multiplied by the person's own believed chance of the bands that write what the
    # term prices (`decision/choose.py::odds_weight`; the chance is `seam/wrappers/sigma.py::believed_chance`, CP-T01-03's
    # mode (b), handed to the chooser on `View.odds`). `none` is the CONTROL: the term as it stood before CR-17.
    # `believed` leaves a candidate alone where the person cannot say (`None`), where the verb contests nothing, and
    # where it writes in no band. [ASSUMPTION; medium; Jordan to correct; revert: `odds_weighting` `none`, one re-pin]
    # [JUSTIFIED: engine/season/hole_register.yaml H-248 -- `site: Fixtures odds_weighting`, graded `assumption`; whether and how a believed chance weighs a contested choice is no document's (AQ-X1 (b) is taken, M1), so the arm is declared and swept none (the control) / believed]
    odds_weighting="believed",         # `H-248`, swept none (control) / believed (SHIPPED, CR-17)
    # B05.62 (`10_DICE_believed_odds_have_a_prior` Edit B; `H-435`). WHAT A PERSON ASSUMES OF AN OPPONENT HE HOLDS NO CLAIM ABOUT, read ONLY by
    # `seam/wrappers/sigma.py::believed_input`: `ordinary` -- he takes the unheld for an ordinary person (the untrained skill score and the attribute
    # scale's mid-point, as a dealt roll against a person holding nothing composes them) and takes his stance toward the actor as neutral, so he
    # gets a figure; `none` is the CONTROL: he cannot say (`None`, which `odds_weight` reads as 1.0, certainty). His own guess, never a read of the World.
    # [ASSUMPTION; medium; Jordan to correct; revert: `none`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-435 -- `site: Fixtures believed_prior`, graded `assumption`; what a person takes an unknown opponent to be is no document's, so it is injected and swept none (the control) / ordinary]
    believed_prior="ordinary",         # `H-435`, swept none (control) / ordinary (SHIPPED, B05.62)
    # CP-T01-05, THE NPC HALF (B10-10; `H-249`). WHETHER THE COMPUTED CHOOSER MAY FORM AN `effort` ACT: for a contested
    # candidate a believed chance can price, `decision/choose.py::settle_efforts` scores the effort variants by the same
    # score (the pursuit term weighted by his believed chance, `odds_weighting`) and nets off the acts the extra slots
    # displace; `off` is the CONTROL, the chooser as it stood. [ASSUMPTION; medium; Jordan to correct; revert: `off`, one re-pin]
    # [JUSTIFIED: engine/season/hole_register.yaml H-249 -- `site: Fixtures npc_effort`, graded `assumption`; whether and how a person spends a scene on one roll is no document's (the plan is silent on the rule), so the arm is declared and swept off (the control) / on]
    npc_effort="on",                   # `H-249`, swept off (control) / on (SHIPPED, CP-T01-05 NPC half)
    # CP-T03-05 (`H-251`). HOW MANY FIGHTS THE PLAYER'S ODDS DISPLAY SAMPLES: `seam/wrappers/combat.py::fight_estimate`
    # runs the combat module this many times on a private rng and shows the shares. A DISPLAY SIZE, read by no loop
    # caller, so it moves no decision and no draw. A whole number >= 1; anything else raises in the reader. 400
    # keeps a share's standard error at or under 0.025 (0.5 / sqrt(400)). Shared with CP-T04-08's `field_estimate`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-251 -- `site: Fixtures estimate_samples`, graded `assumption`; no document gives the sample size of a shown figure, so it is injected and swept 100 / 400 / 1600]
    estimate_samples=400,              # `H-251`, swept 100 / 400 (SHIPPED, CP-T03-05) / 1600
    # B14.24 (`H-568`). HOW MANY FIGHTS A PERSON'S BELIEF ABOUT A FIGHT SAMPLES: `seam/wrappers/sigma.py::believed_chance` on a row whose prize
    # binds `personal_combat` runs `combat.fight_estimate` this many times, on the believer's own picture of his opponent and the private
    # stream keyed `estimate.fight`. A BELIEF IS NOT A MEASUREMENT: a person weighing a fight runs it in his head a few dozen times, not the
    # display's `estimate_samples`, which a player reads as the odds. A whole number >= 1; anything else raises in the reader (`_estimate.samples_of`).
    # [ASSUMPTION; medium; Jordan to correct; revert: set it to `estimate_samples`' value, one re-pin]
    # [JUSTIFIED: engine/season/hole_register.yaml H-568 -- `site: Fixtures believed_fight_samples`, graded `assumption`; no document gives how often a person runs a fight in his head, so it is injected and swept 30 / 60 / 400]
    believed_fight_samples=60,         # `H-568`, swept 30 / 60 (SHIPPED, B14.24) / 400
    # B20.13 (RES §5 with SCN §F). HOW MANY FIELDS A COMMANDER'S BELIEF ABOUT A FIELD SAMPLES: `seam/wrappers/sigma.py::believed_chance` on a row whose prize
    # binds `mass_battle` runs `mass_battle.field_estimate(believed=...)` this many times, on the believer's own claims of the defenders' strength and walls
    # and the private stream keyed `estimate.field`. A belief is not a measurement (`believed_fight_samples`' reason), and a field costs more than a fight:
    # the display's `estimate_samples` stays the display's. A whole number >= 1; anything else raises in the reader (`_estimate.samples_of`).
    # [JUSTIFIED: B20.13 (RES §5, `U5b_MB_residue.md`) -- the item names this count (seed 40); no document gives how often a commander runs a field in his head, so it is injected and swept 20 / 40 / 400]
    believed_field_samples=40,         # B20.13, swept 20 / 40 (SHIPPED) / 400
    # `H-202` (v9 IN-25, BOUND-STAKES). HOW HARD §F2's STANCE TERM PULLS ON A CHOICE: the term
    # `stance_polarity` signs is read at `1 + this` (`decision/choose.py::stance_term`), so a grudge
    # or a judged deed outweighs a person's pursuits sooner as it rises. §F2 weights the term 1 and
    # states no gain, so this is the weight above §F2's; swept beside `field_morale_weight`/
    # `field_grudge_weight` (`H-148`), which set how much stance a lost field WRITES while this sets
    # how much the written stance WEIGHS. `0` is the CONTROL: the term is the pre-IN-25 one exactly.
    # SHIPPED LIVE at the sweep's middle arm 1 (the term at twice §F2's weight), per Jordan's ruling
    # of 2026-10-09 (B-E): *"Gains are improvements and therefore ship."* [ASSUMPTION; medium; Jordan
    # to correct; revert: set this back to 0.0 (the control)]. ⚠ At `stance_polarity` `legacy` the
    # term is constant within every realm deliberation that carries one (`H-202`'s measurement), so
    # this gain moved no realm outcome there; CR-16 ships `declared` (above), where the term varies
    # by subject and the gain scales it. Must be >= 0.
    # [JUSTIFIED: engine/season/hole_register.yaml H-202 -- the stance term's gain; §F2 gives the term and no gain, and the dukes' and Church's rising stakes have no rate, so it is injected and swept 0 / 1 / 3; shipped live at 1 per Jordan's 2026-10-09 ruling]
    stance_gain=1.0,                   # `H-202`, swept 0 (control) / 1 (SHIPPED) / 3
    # `H-255` (v11 CR-87, THE GRUDGE'S BOUND). THE WEIGHT §F2's STANCE TERM IS READ AT ON A VIOLENT ROW WHOSE SUBJECT
    # IS ITS OPPONENT (`data/verbs.py::VIOLENT_VERBS`: `fight`, `capture`; `decision/choose.py::stance_term`), in place
    # of `1 + stance_gain` -- under `declared` a -4 grudge read at 2 scored +8 against a pursuit term near 0.05, so the
    # grudge alone decided a killing. `None` is the REVERT: `1 + stance_gain`, exactly. Chosen by CR-87's reading rule
    # (the largest grid value at which, on seeds 0-4 at two seasons, no `fight` forms at stance above -3 and a
    # hand-built grudge in a war context still forms one). Must be >= 0 or None.
    # Once the contexts gate formation the bound is not binding on `fight`; it moves `capture` only. The second arm
    # of the rule (a -4 grudge in a war context ranks `fight` first) holds (`tests/test_cr87_violence_contexts.py`).
    # [JUSTIFIED: engine/season/hole_register.yaml H-255 -- the grudge's weight on a violent row; §F2 gives the term and no gain, and no document says how far a grudge may carry a man to violence, so it is injected, chosen by a declared reading rule and swept None (the revert) / the grid]
    hostile_stance_gain=2.0,           # `H-255`, swept None (revert: 1 + stance_gain) / 0 / 0.5 / 1.0 / 1.5 / 2.0 (SHIPPED)
    # `H-256` (v11 CR-87, ED-IN-0335: a major betrayal needs a series of events). WHERE A MEMBER'S BUILD-TIME LOYALTY
    # IS WRITTEN (`boot/realm.py`, its two `cast.stance_from_loyalty(cast.loyalty(...))` sites): `True` writes
    # the row toward the CREED Proposition (the faction's, or the goal's) and never toward its head person, and no
    # lower than the member band (valence x weight >= -1); `False` is the REVERT, the rows as they stood (a disloyal
    # member's -4 toward the King). A switch, not a number.
    loyalty_toward_creed=True,         # `H-256`, swept False (the revert) / True (SHIPPED, CR-87)
    # `H-274` (v11 CR-78, `strife-00` §5, the stamp). WHETHER A FLOW A PERSON HOLDS OPEN IS AMONG HIS OCCASIONS:
    # `True` appends `queries/world_q.py::flow_stakes` (the rungs, persons and offices at stake in each strand of
    # `flows_known` he does not read concluded) to `questions_for`'s stamp, as existing classes, so verbs form on
    # them; `False` is the CONTROL and the REVERT, the stamp as it stood. A switch, not a number. SHIPPED ON, CR-78
    # commit (2), a declared hash mover [ASSUMPTION; medium; Jordan to correct; revert: ship off]: it leaves
    # `build_realm(0)` and one-season default runs (seeds 0-2) EQUAL and moves some seeds from two to three seasons on; made on the
    # strife guard and HR-9 controls (2) and (4) holding, on against off (H-274's cite), IN-52's precedent.
    stamp_flow_stakes=True,            # `H-274`, swept False (the control, the revert) / True (SHIPPED, CR-78)
    # `H-1593` (v12 B11F2.07, CR-100, `strife-00` §5 R9: awareness is not required to be within a flow). WHETHER A FLOW A PERSON LIVES WITHIN IS AMONG HIS OCCASIONS
    # WHETHER OR NOT HE HOLDS ANY MOVE OF IT: `True` has the driver read the world's strands once per lap (`flows_in`) and `questions_for` append
    # `queries/world_q.py::flow_stakes_within` to the `flow_stake` term; `False` is the CONTROL and the REVERT, the stamp as it stood. A switch, not a number.
    # SHIPPED ON at R01.era/3 [ASSUMPTION; medium; Jordan to correct; revert: `False`]: its reach is CR-103's open question; on, it moves a season in which a strand is open. L5 (`H-1590`) is its loop.
    # R01.era/3 (CLAUDE.md 0.2: nothing ships off): SHIPPED ON. Measured seeds 0-2: two seasons hash EQUAL (no strand open to stamp); four seasons EQUAL at seed 1, MOVES seed 2 (+24 events, same kinds).
    stamp_flow_within=True,            # `H-1593`, swept False (the control, the revert) / True (SHIPPED) / True with `stamp_flow_stakes` False (the within-stamp alone)
    # `H-1594` (v12 B11F2.08, CR-101). HOW FAR A STAKE ORDERS THE QUESTIONS A PERSON ANSWERS: `queries/world_q.py::attention_key` subtracts `flow_salience_gain` from the salience slot of a
    # tier 0, 2 or 3 question whose referent is at stake for him (the ids `questions_for` stamps as the `flow_stake` term: his own ledger's `flow_stakes` and, when `stamp_flow_within` is on,
    # `flow_stakes_within`), so a stake orders questions INSIDE a tier and never lifts one across tiers; a tier-4 own-act echo stays tier 4. `0` is the CONTROL and the revert: no key moves.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1594 -- site: Fixtures flow_salience_gain, graded `assumption`; the source gives the term and no value, so it ships at 0.5, the middle of the swept 0 / 0.25 / 0.5 / 1, at R01.era/3]
    # R01.era/3: SHIPPED at 0.5, the middle of the swept values; at seeds 0-2 it moved no hash beyond the within-stamp's own [ASSUMPTION; medium; Jordan to correct; revert: 0].
    flow_salience_gain=0.5,            # `H-1594`, swept 0 (control, the revert) / 0.25 / 0.5 (SHIPPED) / 1
    # `H-196` (v9 IN-18 `G3`, slant). WHAT A TELLER PASSES ON ABOUT A SUBJECT: `newest` is the
    # pre-G3 pick; `valence` passes on the deed the teller judges most strongly by their own
    # pursuits, however old (`queries/person_q.py::said_of`; `rosters.yaml: said_slants`). `newest`
    # is the CONTROL and is SHIPPED [ASSUMPTION], on `H-190`'s precedent: the plan names the control
    # and is silent on shipping `valence`, and `valence` moves what tellings carry. v12 B11.09 (`08_FI_02` edits 2-4) adds `unshared` (drops the transport's
    # own kinds, `rosters.yaml: said_slants` `arms:`) and `unshared_first` (the same, then the first non-empty tier of `prefers`); `unshared_first` ships when
    # the batch's flip item sets it, once its gate reads (`16_PESSIMIST_FI_A` edits 1-3), so `newest` stays the shipped arm here.
    # [JUSTIFIED: engine/season/hole_register.yaml H-196 -- the slant arm; no document says which claim a teller chooses to pass on, so the readings are declared and swept newest / valence / unshared / unshared_first]
    said_slant="newest",               # `H-196`, swept newest (control, SHIPPED) / valence / unshared / unshared_first
    # v11 CR-29, A-32. WHETHER NEWS OF A SEAT CHANGE TRAVELS BY KIND: `realm` (SHIPPED) leaves the tenure-kind news
    # (`rosters.yaml: seat_news_kinds`) at the reach `witness_channels.event_reach` gives it; `local` lifts it from the
    # `reach` channel, so it reaches a person only by presence, jurisdiction and telling (`epistemic._ch_reach`,
    # `rosters.yaml: seat_news_arms`). A measurement arm, B of A-32, not a design.
    # [JUSTIFIED: A-32 -- ruled: one reach row for seat changes at `realm` ships, and `local` is kept as the tested alternative, so both are declared and swept realm / local]
    seat_news="realm",                 # A-32, swept realm (SHIPPED) / local (arm B)
    # v12 B34.24 (`16_PESSIMIST_GO` §2). WHO HAS HEARD WHO HOLDS A SEAT A GOAL NAMES, AT BUILD: for each seat a loaded goal's `seat_holders`
    # lists, each person the seat news reaches (`boot/realm.py::seed_seat_news`) holds its claims only on one keyed draw against his class's
    # chance (`holder_known_class`): `same_settlement` (he lives in the settlement the seat's holder lives in), `same_faction_or_goal` (his own
    # `commit`s include a goal naming the seat or the seat's faction), `elsewhere`. A seat no goal names is not drawn on. No chance is 1.0.
    # [JUSTIFIED: engine/season/hole_register.yaml H-758 -- the three chances are an assumption the source proposes without derivation; 1.0 everywhere is the revert and reproduces the ungated seed]
    holder_known_chance={"same_settlement": 0.95, "same_faction_or_goal": 0.9, "elsewhere": 0.5},   # `H-758`, swept 1.0 everywhere (revert) / shipped / half the shipped
    # v12 B11.08 (`08_FI_02` edit 5). WHO A TELLER OFFERS A TELLING (or a gift, an argument: a row whose cell carries a `with`
    # conjunct on `to`) TO: `known` (the control) is every person he has any claim of (`person_q.known_persons`);
    # `seen_since_move` only those he holds a firsthand sighting of since his own newest movement (`person_q.present_persons`).
    # The fold's `hearer` conjunct still refuses an absent one (`rosters.yaml: telling_hearer_arms`). Flipped to `seen_since_move` at v14 B49.04.
    # [JUSTIFIED: v12 B11.08 (08_FI_02 edit 5) -- no document gives who a teller offers a telling to, so both readings are declared and swept known / seen_since_move; shipped at `seen_since_move` since B49.04]
    telling_hearers="seen_since_move",           # B49.04 [ASSUMPTION; content; Jordan to correct; revert: known]; B11.08, swept known (control) / seen_since_move (SHIPPED)
    # v12 B11.22 (`08_FI_06` edit 6). WHETHER A TELLING CARRIES THE HAND THAT DID A DEED: under `on`, `queries/person_q.py::said_of` offers a person's deed claims
    # about what a subject DID (`attributed_deeds`) beside the claims whose subject he is, and a `PAIRED_KINDS` deed carries the sighting that names its doer
    # (`Said.pairing`); WITNESS deposits it as a told `seen` claim on the deed's chain, and `deed_doer` answers a told deed from it. `off` is the CONTROL (and the revert): a
    # paired deed heard second-hand names nobody. SHIPPED `on` by this item's last step, after the gate's `on` readings read (`test_told_pairing.py`). A value but `off` and `on` is refused where read.
    # [JUSTIFIED: engine/season/hole_register.yaml H-495 -- site: Fixtures told_pairing, the limit it closes; the proposal ships `on` when its gate reads, so it is injected, swept off (the control) / on, and shipped `on` once the hand-built gate read]
    told_pairing="on",                 # B11.22, swept off (the control) / on (SHIPPED, the gate read)
    # v12 B11.10 (`08_FI_02` edit 7). HOW MANY CLAIMS ABOUT A SUBJECT A TELLER MAY CHOOSE AMONG TO PASS ON: the top this many the slant ranks
    # (`queries/person_q.py::said_set`), one Candidate per claim and hearer (`rosters.yaml: choice_sourced`). `1` is the CONTROL and is SHIPPED: the single pick
    # `said_of` made before the choice, so no act is renamed or rescored. A whole number of 1 or more.
    # Shipped at 2 by v16 R07.fi (B98.17): the smallest of {2, 3} at which a teller tells something but his top claim at one seed or more (the ranked-off tells read 4, 5, 3 of 21, 14, 23 at seeds 0 to 2, two seasons;
    # the control reads 0 by construction), no verb that executed at 1 reads 0, and `tell` with `lie` stay 1.4% to 2.3% of executed acts.
    # [ASSUMPTION; medium; Jordan to correct: the probe set {2, 3} and the 80% dominance bound -- basis: the source's test value 3 and the next whole number above the control; revert: 1]
    # [JUSTIFIED: v12 B11.10 (08_FI_02 edit 7) -- no document gives how many claims a teller weighs, so it is injected and swept 1 (control) / 2 (SHIPPED) / 3]
    said_choices=2,                    # B11.10, swept 1 (control) / 2 (SHIPPED, R07.fi B98.17) / 3
    # `H-197` (v9 IN-18 `G6`, confidences). HOW OFTEN A TELLING IS MADE IN CONFIDENCE: the chance
    # `loop/witness.py::_circle_of` draws once per telling (its docstring says what a circle is and does).
    # `0` is the CONTROL and is SHIPPED [ASSUMPTION; medium; Jordan to
    # correct; revert: none needed while it ships at 0 -- shipping it on is this one value], on
    # `H-190`'s precedent: the plan names the shape (a swept chance at control 0) and is silent on
    # shipping it on. At 0 no draw is taken, every deposit is `own`, and no circle exists for a
    # retelling to break. Must lie in [0, 1]. v12 B11.10: an act that carries its own `in_confidence` (`tell`, `lie`: `rosters.yaml: choice_sourced`) is read by
    # that, and this is the share only for an act that carries none.
    # [JUSTIFIED: engine/season/hole_register.yaml H-197 -- the privacy chance; no document gives how often a telling is made in confidence, so it is injected and swept 0 / 0.5 / 1.0]
    telling_privacy=0.0,               # `H-197`, swept 0 (control, SHIPPED) / 0.5 / 1.0
    # `H-199` (v9 IN-15, `AX-7`'s divergence formula; `H-36` rules its shape). HOW FAR THE CHANNEL A
    # CLAIM ARRIVED ON AND WHAT ITS RECEIVER ALREADY HELD LOWER THE CONFIDENCE IT LANDS AT:
    # `queries/person_q.py::refracted_confidence` = `confidence * (1 - g*remove(channel)) *
    # (1 - g*dissent)`, applied by `loop/witness.py::_refract` to every deposit a person receives of
    # an act not their own. `0` is the CONTROL: nothing is refracted and every deposit is the
    # pre-IN-15 one. SHIPPED LIVE at the sweep's midpoint 0.5, per Jordan's ruling of 2026-10-09
    # (B-E): *"Gains are improvements and therefore ship."* [ASSUMPTION; medium; Jordan to correct;
    # revert: set this back to 0.0 (the control)]. Must lie in [0, 1] (`refracted_confidence` raises
    # outside it).
    # [JUSTIFIED: engine/season/hole_register.yaml H-199 -- the refraction gain; AX-7 rules THAT channel, competence and prior belief govern divergence and H-36 that it is receiver-side, and no document gives how much, so it is injected and swept 0 / 0.5 / 1.0; shipped live at 0.5 per Jordan's 2026-10-09 ruling]
    refraction_gain=0.5,               # `H-199`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-357` (v11 CR-27, M9 taken (a)). WHETHER A PERSON OFFERS A LIE: a row named in `rosters.yaml: lie_verbs`
    # (`lie`) forms a Candidate only while this is True (`decision/options.py::opening_set`; NOT
    # `loop/driver.py::resolvable_verbs()`). `False` is the CONTROL, swept, and is the tree before the row: no
    # lie is offered and `build_realm` reads as it did. `True` SHIPS [ASSUMPTION; medium; Jordan to correct;
    # revert: `lie_offered = False`, or delete the row, its cells and this key]. A bool, not a gain: it gates a
    # row's formation, and the false-value rule's own magnitude is `told_drift_band`'s.
    # [JUSTIFIED: engine/season/hole_register.yaml H-357 -- whether a person may offer a lie; M9 was taken (a) by delegation and no document says how often a person lies, so the offer is a switch and the chance is the scorer's, swept False / True; shipped True]
    lie_offered=True,                  # `H-357`, swept False (control) / True (SHIPPED)
    # `H-358` (v11 CR-31). HOW FAR WHAT A PERSON BELIEVES OF ANOTHER'S DESCENT, AGAINST HIS OWN CREED, MOVES HIS
    # REGARD FOR THEM: `queries/person_q.py::heritage_regard` = this x `STANCE_MAX` x the mean standing of the
    # hearer's own convictions on the concern the believed heritage engages (his newest own `seen` claim naming
    # the other, marks naming a heritage). `0` is the CONTROL: the term reads no ledger and `regard` is the tree
    # before it. 0.5 SHIPS, the shipped value of `judged_gain` and `told_valence_gain` [ASSUMPTION; medium;
    # Jordan to correct; revert: set this to 0.0 (one value)]. Must be >= 0.
    # [JUSTIFIED: engine/season/hole_register.yaml H-358 -- the caste estimate's gain; no document gives how far a believed descent moves regard, so it is injected and swept 0 / 0.5 / 1.0; shipped live at 0.5, the shipped value of the other two regard gains]
    heritage_gain=0.5,                 # `H-358`, swept 0 (control) / 0.5 (SHIPPED) / 1.0
    # `H-275` (v11 CR-79, `strife-00` §5, R14/A12). HOW FAR SHARED OR STRAINED AFFILIATION BETWEEN A HEARER
    # AND A TELLER MOVES THE CONFIDENCE A TOLD CLAIM LANDS AT: `loop/witness.py::_credit` =
    # `confidence * (1 + g*c)`, `c` = `queries/world_q.py::commensurate(hearer, teller)` in {-1, 0, +1},
    # clamped to `[0, max(confidence_default, the uncredited value)]`, applied after `_refract` to the told
    # deposit only, whether or not `refraction_gain` refracts. `0` is the CONTROL: nothing is credited and
    # `commensurate` is never read. 0.5 is the value given (`ED-IN-0316`) and SHIPS at CR-79 commit (2), a
    # declared hash mover, made on its guard [ASSUMPTION; medium; Jordan to correct; revert: set this back
    # to 0.0 (the control)]. Must lie in [0, 1] (`witness` raises outside it).
    # [JUSTIFIED: engine/season/hole_register.yaml H-275 -- the credit gain; strife-00 §5 gives the shape 1 + g*c and ED-IN-0316 the value 0.5, no document gives a measured magnitude, so it is injected and swept 0 / 0.5 / 1.0; shipped live at 0.5 at CR-79 commit (2), on its strife guard (ED-IN-0316)]
    regime_gain=0.5,                   # `H-275`, swept 0 (control) / 0.5 (SHIPPED at CR-79 (2)) / 1.0
    # `H-159` (`04 §B.8`'s `term?`; `T-n`, `architecture/meta/01_AXIOMS.md`:
    # *"the opening act declares the terms"*). HOW MANY SEASONS AN `oblige` RUNS BEFORE IT MATURES
    # UNPAID -- the term `_eff_oblige` declares on the edge it opens (`matures_at = tick + this`),
    # and the length each paying act winds it on by (`_eff_transfer`'s renewal: `matures_at + this`,
    # from where the term STOOD, so a payment made early buys the next term rather than being lost).
    # `H-80`'s shape exactly, and `record_stage_term` above is its precedent: the ACT declares the
    # term, a computed act carries no operands to declare one with, so this is the instrument's
    # declared stand-in. Injection sites: `loop/effects_governance.py::_eff_oblige` and `loop/effects_economy.py::_eff_transfer`.
    # ⚠ `None` IS THE CONTROL AND IT IS THE PRE-`17b` TREE EXACTLY: no `oblige` carries a term,
    # nothing matures at MATTER, no payment renews anything, and an establishment persists until
    # released -- `F.18`'s own *"assumed"* column. `1` is the shortest term the loop can express, and
    # it is harsh in a way worth knowing: RESOLVE runs AFTER MATTER within a tick, so the only window
    # to pay is the rest of the season in which the oblige was taken. `4` is SHIPPED: a holder has
    # three further seasons to pay in. NOT MEASURED, AND IT CANNOT BE YET -- no computed act forms an
    # `oblige` (its row is untyped), so no corpus run mints a
    # term and the shipped value moves no artifact; the falsifiers set it explicitly.
    # [JUSTIFIED: engine/season/hole_register.yaml H-159 -- the term an oblige is declared for; T-n rules THAT the opening act declares it and no document gives the length, so it is injected and swept None / 1 / 4]
    oblige_term=4,                     # `H-159`, swept None (control) / 1 / 4 (SHIPPED)
    # `H-158` (`04 §B.7` `Seat := ( …, upkeep, … )`, `F.18`). WHAT A SEAT PAYS
    # EACH PERSON OBLIGED TO IT, PER TERM, WHEN THE SEAT DECLARES NO `upkeep` OF ITS OWN -- which is
    # every seat any builder makes today. Read at ONE place, `queries/world_q.py::upkeep_of`, which
    # `_eff_transfer` asks when a seated holder pays out of the seat's own rung. `default_transfer_
    # amount`'s precedent (`H-94`, above) for both the shape and the arms: *"direction ruled,
    # magnitude open, is exactly a fixture."* `0` is the CONTROL of the MAGNITUDE -- keeping an
    # establishment costs nothing, so any payment at all renews every obligee at the home it
    # reaches; it is not the pre-`17b` tree (that is `oblige_term = None`), because the TERM still
    # matures unless somebody pays. `1` is SHIPPED: `default_transfer_amount`'s own unit, so the
    # default computed transfer, were one ever to pay, covers exactly one obligee. `3` makes an
    # establishment three times as dear.
    # [JUSTIFIED: engine/season/hole_register.yaml H-158 -- the per-obligee upkeep; ARCH §B.7 declares the field and F.18 its mechanism, and no document gives the amount, so it is injected and swept 0 / 1 / 3]
    default_upkeep=1,                  # `H-158`, swept 0 (control) / 1 (SHIPPED) / 3
    # `H-161` (`determine`; `21_RECONCILIATION.md:575`'s observable, *"below
    # quorum, `determine.refused`"*). HOW MANY PERSONS MUST SIT ON A BENCH FOR IT TO DETERMINE A
    # MATTER -- the RIGHT side of `determine`'s quorum conjunct (`bench.size >= quorum`, read by
    # `WorldReader`'s `quorum` stem, the only injection site). QUORUM IN ITS ORDINARY SENSE, the
    # members a body needs to transact business, and NOT the proceedings design's vote threshold (C-7:
    # live `commit`s to the disposition >= the quorum), which needs a disposition Proposition the
    # members commit to and the two grammar entries A.1 declared -- the SC lane's PHASE 2 step 15,
    # not `19`'s. `arrangements.yaml` owns a real `quorum:` key, required only on `disposal:
    # declared` rows, and no docketed matter maps to its arrangement yet (`judging_set`'s
    # docstring), so this is the stand-in for that key, `record_stage_term`'s shape.
    # `1` is SHIPPED and it is the LOOSEST value, not an argued one: `arbitration`, a seeded
    # arrangement whose disposal is a Tenure (since v9 SC-03a, four others are -- `detain`, `ban`),
    # has ONE decider, so a bench of one must be able to sit: the loosest floor rather than an authored restriction.
    # At `1` the conjunct cannot refuse an actor the bench conjunct admitted (he is himself a member),
    # which is stated, not hidden: it is observable at `2` and `3`, where a lone judge is refused.
    # [JUSTIFIED: engine/season/hole_register.yaml H-161 -- the bench quorum; the observable rules THAT a determination below quorum refuses, and no document gives the number for a bench-disposal arrangement, so it is injected and swept 1 / 2 / 3]
    bench_quorum=1,                    # `H-161`, swept 1 (SHIPPED, loosest) / 2 / 3
    # `H-85` (v9 PC-06 K-3). THE THREAD SENSITIVITY A PERSON MUST HAVE TO ATTEMPT `thread_read` -- the
    # RIGHT side of its `scalar_threshold` cell (`thread_sensitivity >= thread_sensitivity.gate`), read
    # by `queries/person_q.py::OwnStateReader`'s gate stem, the only injection site, for the fold and
    # the person alike; `bench_quorum`'s shape one row up. `30` is SHIPPED and its SOURCE is
    # `fieldwork_v30.md` §4.2 (the Thread-Read row, *TS >= 30*), which is design prose and reference
    # (`CLAUDE.md` §0.05): the source of the number, not the reason it is correct. `0` is the CONTROL:
    # every AUTHORED value passes (the cast's three `ts: 0` rows included) and every unauthored one still
    # refuses, which is what makes "`None` is not 0" observable. `50` is the tighter point, declared,
    # not run. [ASSUMPTION; medium; Jordan to correct.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-239 -- `site: Fixtures thread_sensitivity_gate`, graded `assumption`; fieldwork_v30.md §4.2 gives TS >= 30 as design prose, which sources the number and does not make it correct, so it is injected and swept 0 / 30 / 50 (50 declared, not run)]
    thread_sensitivity_gate=30,        # `H-239`, swept 0 (control) / 30 (SHIPPED) / 50 (declared, not run)
    # `H-156` (v9 IN-26, BOUND-PAPER). THE VERBS `decision/options.py::opening_set` FORMS NO CANDIDATE FOR
    # -- `H-156`'s option (a), *hold it out of formation*, as a switch rather than a row edit, so the hold
    # and its release are one value and the hand-built fold is untouched (a withheld verb still executes
    # from an act that names it). Each member must be a `verb_table.yaml` verb (`opening_set` refuses
    # another). v12 B26.10 (`14_VERBS_MATERIAL_D` §5, H-156 OPTION (b) SHIPPED): `destroy_record` LEFT THE TUPLE -- THE SINK ARM ON. It forms
    # only on a `Damning` paper (a paper he holds whose content, as his own ledger holds it, names him: `queries/world_q.py::papers_damning`)
    # and is drawn as a task (`contests: "a task"`: Partial and Failure are seen). Adding it back is the control arm (option (a), the
    # pre-B26.10 state). ED-IN-0306 phase 2 adds the four army verbs (`loop/effects_army.py`): their command is the act's payload, which
    # no Candidate carries. [ASSUMPTION; medium; Jordan to correct; revert: add `destroy_record` back as the first member.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-156 -- the formation-policy row; (a) and (b) are both defensible and lead to different corpora; B26.10 ships (b) on the narrow `Damning` stamp, and (a) is the declared control]
    # B26.06 (`16_PESSIMIST_FI_D`, A-81): `reconstruct` and `thread_read` ship withheld because each carries NO typed write at any band (`verb_table.yaml`: `writes: []`), so a formed act leaves a still scene and nothing else.
    # Each product removes its row in the same change that gives it a graded band with a write: `reconstruct` -- B26.13 (the conclusion is a committed assertion); `thread_read` -- B35's `14_VERBS_PHYSICAL_D` (it reads a bond or a hazard).
    # `interview` is NOT withheld: B26.01 gave it a graded band with a write (`Person.stance` at the three engaged bands, the cost of a press).
    # B26.13 (`14_VERBS_MATERIAL_E` §3): `reconstruct` LEAVES THE HOLD. Its winning bands deposit the conclusion to its maker (`loop/witness.py`, a `concluded:<kind>` claim in his
    # ledger, the act's product), and it forms only where his own ledger names a doer (`decision/options.py::opening_set` declines a subject with no conclusion), so no formed act is a
    # still scene. [ASSUMPTION; medium; Jordan to correct: a ledger deposit counts as the product B26.06's rule asks for; revert: add `reconstruct` back.]
    withheld_verbs=("craft", "thread_read"),   # `H-156`, swept ("craft", "thread_read") (SHIPPED, B26.13; the army verbs, `marshal` and `surrender` left it at B22.23, B22.27, B22.34 of R04.c4/2) / ("craft",) / ("destroy_record", "craft", "reconstruct", "thread_read") (control: the burning held out, B26.09's state); `craft` (CP-T08-04, B12c.25: its cell reads UNKNOWN person-side, so it forms on every referent) ships withheld so the season is EQUAL at shipped, each flip a separate declared mover
    # `H-356` (v11 CR-55). HOW MANY SEASONS AFTER ITS OWN A DOCKET ITEM MAY BE HELD BEFORE MATTER LAPSES IT
    # (`matter.lapsed`, `loop/matter.py`; age read off the item's docketing Event or Date by
    # `queries/world_q.py::lapsing_items`, nothing stored). An item whose party has died, whose venue
    # seats no bench, or whose matter is no person (`determine` binds a person) is held for ever
    # otherwise, and `docket_question` keeps naming it. `None` is the CONTROL: no item lapses, the
    # pre-item docket. `4` is SHIPPED, `oblige_term`'s own length (`H-159`): a matter docketed in season
    # `t` is heard through season `t + 4` and lapses as `t + 5` opens. `2` is the harsh point, `8` the
    # patient one; `0` is the instrument's (a two-season probe), not a sweep point.
    # [ASSUMPTION; medium; Jordan to correct; revert: never]
    # [JUSTIFIED: engine/season/hole_register.yaml H-356 -- the docket lapse rule; the observable rules THAT a held matter lapses visibly, and no document gives the number of seasons, so it is injected and swept 2 / 4 / 8]
    docket_lapse=4,                    # `H-356`, swept None (control) / 2 / 4 (SHIPPED) / 8
    # `H-1159` (v16 B51.05; J-2). HOW MANY SEASONS A STRAND OF THE WORLD READING MAY BE SILENT, HELD BY NO LIVING PERSON AND WITH NO RESTRAINT, WAR OR DOCKETED MATTER AMONG ITS PARTIES LIVE, BEFORE IT
    # LAPSES: `queries/world_q.py::strand_state` reads `lapsed` and `strand_ended` reads it as ended, beside `concluded`. The count runs from the strand's last move (a person's act: a new move resets it).
    # `None` is the CONTROL and the REVERT: no strand lapses. `4` is SHIPPED, `docket_lapse`'s own length. A season count, a number of seasons: no unit is hidden in it.
    # [ASSUMPTION; medium; Jordan to correct; revert: strand_lapse=None]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1159 -- the strand lapse count; J-2 rules that a strand lapses and no document gives the number of seasons, so it is injected and swept None / 2 / 4 / 8]
    strand_lapse=4,                    # `H-1159`, swept None (control, the revert) / 2 / 4 (SHIPPED) / 8
    # `H-1160` (v16 B51.10; R-12, R-27). A PERSON AT OR UNDER THE LOWEST BODY BAND IS NOT OFFERED A CONTEST HE WOULD START: `decision/options.py::_opening_set` drops every row contested against
    # its subject (`VerbRow.contested_against_subject`) for a person whose own `body` stands at or under `band_floors.body.withdrawal_only`. A wound already changes how many scenes he gets
    # (`decision/budget.py`); this changes which acts he is offered. False is the CONTROL and the REVERT: every person is offered the whole table as before.
    # [ASSUMPTION; medium; Jordan to correct; revert: body_band_offers=False]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1160 -- the lowest body band's offer; R-12 rules that a wound narrows what is offered and names no band, so the lowest floor of the one body table is read]
    body_band_offers=True,             # `H-1160`, swept False (control, the revert) / True (SHIPPED)
    # `H-414` (B04.22). HOW MUCH A CONFERRER'S VIEW OF A CANDIDATE WEIGHS IN WHOM HE SEATS: the weight on the `fit` term
    # `decision/choose.py::score_terms` reads over a seating row's `to` (his regard for the candidate, and the skill his
    # own ledger holds of him where the seat's row names one). `0.0` is the CONTROL (shipped before v14 B49.07): the term is exactly
    # 0.0 and the conferrer seats positionally, the lowest-id person he knows. v14 B49.07 SHIPS `0.5`: the better-regarded man is seated (`EV x1.md`'s `confer_fit_weight` row).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0.0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-414 -- site: Fixtures confer_fit_weight, graded `assumption`; 06_FA_office_capabilities edit 4 gives no number for the weight, so it is injected at the control and swept 0.0 / 0.5 / 1.0]
    confer_fit_weight=0.5,             # `H-414`, swept 0.0 (the control) / 0.5 (SHIPPED) / 1.0; # B49.07 [ASSUMPTION; content; Jordan to correct; revert: 0.0]
    # `H-420` to `H-423` (B05.08; CAP B2, U1-B step 2). THE NUMBERS THE JOINT CALIBRATION SETS, one home each. B05.09 (`pool_add`,
    # `pool_floor`) and B05.14 (`opposition_rate`) are the readers. B05.23 SHIPS THE LIVE VALUES for the social roll (OBS §4 step 5; the calibration test reads them, CAL §2). One pair for every
    # site (`pool_add`, `pool_floor`); the per-site names MAP's `social_pool_*` and `combat_pool_*` are not created; the fight reads
    # `score + addends`, never the pair (B05.09).
    # `pool_add`: dice a skill score is given before the roll (the base of the pool). Control 0, live 6 (SHIPPED).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-420 -- site: Fixtures pool_add, graded `assumption`; CAP B2 gives the live 6 and no document derives it, so it is injected and swept 0 / 3 / 6]
    pool_add=6,                        # `H-420`, swept 0 (control) / 3 / 6 (live, SHIPPED)
    # `pool_floor`: the fewest dice a pool is ever rolled at. Control 0 (no floor), live 5 (SHIPPED).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-421 -- site: Fixtures pool_floor, graded `assumption`; CAP B2 gives the live 5 and no document derives it, so it is injected and swept 0 / 3 / 5]
    pool_floor=5,                      # `H-421`, swept 0 (control) / 3 / 5 (live, SHIPPED)
    # `opposition_rate`: the share of the opposing person's score an obstacle takes up, per point. Control 0.5 (lane A's
    # halving); live `engine/dice_engine/dice_engine.py::MU_PER_DIE` (SHIPPED), READ FROM THAT OWNER and never retyped.
    # [RULED (A-26, A-71, A-79); revert: `0.5`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-423 -- site: Fixtures opposition_rate, graded `ruled` (A-26, A-71, A-79); the live value is `MU_PER_DIE` and the control is lane A's one half, so it is injected and swept 0.5 / MU_PER_DIE / 0.3]
    opposition_rate=MU_PER_DIE,        # `H-423`, swept 0.5 (control) / MU_PER_DIE (live, SHIPPED) / 0.3
    # `H-424` (B05.14; OBS §1, SC-B Edit A). HOW HARD EACH DIFFICULTY LEVEL IS: the obstacle a verb row's `difficulty:` level contributes
    # before any opposition (`rosters.yaml: difficulty_levels`, closed: refused at load if the keys are not exactly the roster's).
    # SHIPPED: the calibrated arm (B05.23), 0 / 0.8 / 1.6 / 2.4 in level order: `routine` at A-79's centre, equals on a routine matter
    # carrying about a quarter (C1's P(Success or better) 0.24 to 0.29 at skill scores 0 to 7, ON THE CALIBRATION GRID'S OPERANDS: the opponent scores rank + 4, `test_sc_calibration_targets.py`; `pool.score` floors an opponent below `pool_default` at `pool_default`, so a rank-0 actor against a rank-0 opponent composes opposition 6 and Ob 5.6 in play, P(Failure) about 0.74, outside C1's band), each level one more such step (C2's rise in
    # P(Failure) 0.08 to 0.12 a step). The control is `DIFFICULTY_OB_CONTROL` (0 / 1 / 2 / 3). Replaces lane A's
    # `rosters.yaml: task_difficulty` (a number per verb) and its `obstacle_model` switch.
    # [ASSUMPTION; Jordan to correct: `routine` 0.8, the value at which V2's model read 25 % carried -- basis:
    # `proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-15-social-contest-redesign-v2_part4.md` §H item 1 (A-137); the other levels
    # its multiples, the smallest change that keeps C2 green. revert: `DIFFICULTY_OB_CONTROL`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-424 -- site: Fixtures difficulty_ob, graded `assumption`; no document derives the size of a level, so it is injected and swept]
    difficulty_ob=dict(zip(DIFFICULTY_LEVELS, (0, 0.8, 1.6, 2.4), strict=True)),   # `H-424`, swept control (`DIFFICULTY_OB_CONTROL`) / half / three-quarter / calibrated (SHIPPED)
    # `H-426` (B05.21; T13 edit 1, T3). HOW FAR A HEARER'S HOSTILITY MOVES THE OBSTACLE, per full clamp: the obstacle term `regard` is
    # `regard_step x clamp(-stance / STANCE_MAX, 0, 1)` over the stance rows the counterparty holds toward the actor (`person_q.stance_toward`,
    # `data/rosters.py::STANCE_MAX`), for one person counterparty and no audience (`sigma.py::_regard_term`); the favourable half of the same clamp is
    # `favour` leverage, at the same step. `0` is the CONTROL: the term reads nothing and is not listed, and no stance brings a level.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-426 -- site: Fixtures regard_step, graded `assumption`; T13 T3 gives the live 1.0 and no document derives it, so it is injected and swept 0 / 0.5 / 1.0 / 2.0]
    regard_step=1.0,                   # `H-426`, swept 0 (control) / 0.5 / 1.0 (live, SHIPPED, B05.23: C5) / 2.0
    # `H-610` (B21.09; OBS §2 member 6, OBS §4 step 6+; `14_VERBS_BINDING_A` commit A3). HOW MUCH ONE RUNG OF RANK STANDING AGAINST THE ACT WEIGHS, in
    # obstacle: the term `rank_gap` is `rank_step x` the count of `rung_kinds` steps by which the person (or holding) acted on or for stands above
    # the rung of the seat the actor exercises (`sigma.py::_rank_gap_of`, `_rank_gap_term`). `0` is the CONTROL ("equal at control"; shipped before v14 B49.07): the term
    # reads nothing and is not listed, so every roll composes the obstacle it had before. v14 B49.07 SHIPS `0.25` (`EV x1.md`'s `rank_step` row).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-610 -- site: Fixtures rank_step, graded `assumption`; OBS proposes 0.25 and no document derives it, so it is injected at the control and swept 0 / 0.25 / 0.5]
    rank_step=0.25,                    # `H-610`, swept 0 (the control) / 0.25 (SHIPPED) / 0.5; # B49.07 [ASSUMPTION; content; Jordan to correct; revert: 0.0]
    # `H-613` (B21.61; OBS §2 member 29, OBS §4 step 6+; `16_PESSIMIST_FA_B` edit 2, A-105). HOW MUCH A SEAT OF ANOTHER CHAIN OF SEATS WEIGHS AGAINST A
    # CONFERRAL, in obstacle: the term `cross_chain` is `cross_chain_step x` 1 where the seat the act names and the seat it is exercised through are of
    # different factions (`gate.across_chains`; `sigma.py::_cross_chain_term`), so a foreign holder stays uncommon (A-105). `0` is the CONTROL ("equal at
    # control"; shipped before v14 B49.07): the term reads nothing and is not listed, so every roll composes the obstacle it had before. v14 B49.07 SHIPS `1.0`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-613 -- site: Fixtures cross_chain_step, graded `assumption`; the source proposes 2 and no document derives it, so it is injected at the control and swept 0 / 1 / 2]
    cross_chain_step=1.0,              # `H-613`, swept 0 (the control) / 1 (SHIPPED) / 2 (proposed); # B49.07 [ASSUMPTION; content; Jordan to correct; revert: 0.0]
    # `H-614` (B21.69; `IS-B3-FA-07`, A-105). HOW MUCH THE POWER OF A HOLDER'S FACTION OVER THE HOST'S WEIGHS AGAINST AN ACT ON HIS SEAT, in obstacle: the
    # term `faction_power` is `faction_power_step x` 1 where the faction the seat's live holder coheres under outweighs the faction of the seat the act is
    # exercised through (`faction_q.weight`, compared; `sigma.py::_faction_power_of`, `_faction_power_term`), so a foreign officer of a stronger faction is
    # the harder to unseat or to cut down: "the king's appointee stays in place unless the king is convinced otherwise" (A-105). `0` is the CONTROL ("equal
    # at control"; shipped before v14 B49.07): the term reads nothing and is not listed, so every roll composes the obstacle it had before. v14 B49.07 SHIPS `1.0`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-614 -- site: Fixtures faction_power_step, graded `assumption`; `IS-B3-FA-07` leaves the value to "Jordan or the B21 calibration" and no document derives it, so it is injected at the control and swept 0 / 1 / 2]
    faction_power_step=1.0,            # `H-614`, swept 0 (the control) / 1 (SHIPPED) / 2; # B49.07 [ASSUMPTION; content; Jordan to correct; revert: 0.0]
    # `H-621` (B21b.16; CP-T09-07 (a), AM-F-15, `FA §3.3` S3). HOW MUCH A MAN'S TIE ELSEWHERE WEIGHS AGAINST AN OFFER OF SERVICE, in obstacle: the terms `rival_tie`
    # (`tie_step x` 1 where he holds a live oath to a seat, or a commit to a faction, other than the host's) and `opinion_of_faction` (`tie_step x` the hostile half of
    # his opinion of the host's faction, in `[0, 1]`), read for an act that swears a man to the seat it is exercised through (`sigma.py::_swears_to_exercised_seat`),
    # `retain`'s. ONE STEP FOR BOTH, so one man's two loyalties are priced on one ladder; his regard of the recruiter is the existing `regard` term (`regard_step`).
    # `0` is the CONTROL ("equal at control"): neither term reads anything and neither is listed.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-621 -- site: Fixtures tie_step, graded `assumption`; no document derives how hard a man's tie makes his retaining, so it is injected and swept 0 / 1 / 2, and ships at `regard_step`'s live 1.0]
    tie_step=1.0,                      # `H-621`, swept 0 (control) / 1 (live, SHIPPED) / 2
    # B25.04 (S2B §4, OBS §2 member 26, OBS §4 step 6+). HOW MUCH THE MEN ALREADY SWORN TO A SEAT WEIGH AGAINST A JOINER'S OATH, in obstacle: the term `establishment` is
    # `establishment_step x` one per five men sworn (`world_q.establishment_of`; `sigma.py::_establishment_term`), read for an act whose subject is a seat, so a crowded
    # seat takes fewer. `0` is the CONTROL ("equal at control"): the term reads nothing and is not listed. SHIPPED at 0.5 (B25.25, a declared mover; Jordan 2026-12-07: ship no dial at 0).
    # [ASSUMPTION; medium; Jordan to correct; revert: 0 is the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 (B25.04) -- site: Fixtures establishment_step; S2B §4 gives the step per five sworn men and no value, so it is injected at the control 0]
    # B25.25 sweep (realm seeds 0-2, two seasons; steps 0 / 0.5 / 1.0 / 2.0): the largest retinue at seed 0 reads 12 / 10 / 10 / 9 (seeds 1 and 2: 5 at every step, nothing to lower); `duty.taken` + `duty.probation` at seed 0 106 / 104 / 102 / 100,
    # seeds 1-2 unmoved (59, 62); men sworn to a seat among those attempting 43 / 43 / 42 / 42 of 48 at seed 0. 0.5 is the smallest nonzero step that meets the stopping rule.
    establishment_step=0.5,            # B25.04 / B25.25: swept 0 (control) / 0.5 (SHIPPED) / 1.0 / 2.0
    # B25.06 (S2B §1, OBS §2 member 13, OBS §4 step 6+). HOW MUCH THE HEARERS WHO HOLD THE CONTRARY WEIGH AGAINST AN UTTERANCE BEING BELIEVED, in obstacle: the term
    # `dissent` is `dissent_step x` one per hearer the speaker's own ledger places with him and holds as believing the contrary (`sigma.py::_dissenters_of`), read for
    # an utterance. `0` is the CONTROL ("equal at control"): the term reads nothing and is not listed. SHIPS NONZERO (Jordan, 2026-12-07: "don't ship at 0 weighting
    # for stuff"): the smallest of {0.25, 0.5, 1.0} at which S2B §1's draw line holds (believed strictly between 0 and 1, the four bands all dealt), read once on
    # `build_realm` seeds 0-2, two seasons: every arm read 25/96 = 0.26 believed, and 0 of 96 utterance rolls read a dissenter, so the four arms hash alike there.
    # [ASSUMPTION; content; Jordan to correct; revert: 0 is the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 (B25.06) -- site: Fixtures dissent_step; S2B §1 gives one step per dissenting hearer and no value; swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0]
    dissent_step=0.25,                 # B25.06, swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0
    # B25.16 (S2B §2, OBS §2 member 24, OBS §4 step 6+). HOW MUCH PLAIN TERMS WEIGH AGAINST A CONSTRUAL TAKING, in obstacle: the term `clarity` is `clarity_step x` 1 where
    # the writ's terms Proposition has a predicate and a value (`sigma.py::_clarity_of`), read for a reading of a writ (`sigma.py::_construes`). `0` is the CONTROL ("equal at
    # control"): the term reads nothing and is not listed. SHIPS NONZERO (Jordan, 2026-12-07: "don't ship at 0 weighting for stuff"), read once on the gate's own scene
    # (`test_vm_s2_b_word._writ_world`: the copyist's real draw, 200 world seeds): the share of readings that take (Overwhelming, Success, Partial) is 0.38 / 0.33 / 0.27 /
    # 0.20 at 0 / 0.25 / 0.5 / 1.0, the direction OBS gives. Over seeds 0-9 alone NO value deals all four bands (no Overwhelming at the control, and a term that only raises
    # the obstacle cannot add one), so 0.25 is the smallest swept nonzero value and the four-band line is the orchestrator's to settle.
    # [ASSUMPTION; medium; Jordan to correct; revert: 0 is the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 (B25.16) -- site: Fixtures clarity_step; S2B §2 names the member and no value; swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0]
    clarity_step=0.25,                 # B25.16, swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0
    # B25.16 (S2B §2, OBS §2 member 25, OBS §4 step 6+). HOW MUCH A CONSTRUER'S DEFERENCE TO THE ISSUER WEIGHS AGAINST HIS READING TAKING, in obstacle: the term `deference`
    # is `deference_step x` his favourable stance toward the writ's issuer in the clamp unit (`sigma.py::_deference_of`), read for a reading of a writ. `0` is the CONTROL.
    # SHIPS NONZERO (the same ruling), read once on the gate's scene (the copyist's stance toward the Duke 3 x 3, 0.36 of `STANCE_MAX`; 200 world seeds): taken 0.38 / 0.36 /
    # 0.33 / 0.30 at 0 / 0.25 / 0.5 / 1.0, the direction OBS gives; over seeds 0-9 no value deals all four bands (as `clarity_step`'s). Both at 0.25: taken 0.30.
    # [ASSUMPTION; medium; Jordan to correct; revert: 0 is the control]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 (B25.16) -- site: Fixtures deference_step; S2B §2 names the member and no value; swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0]
    deference_step=0.25,               # B25.16, swept 0 (control) / 0.25 (SHIPPED) / 0.5 / 1.0
    # B25.06 (S2B §1: "fixture `utter_content: off` is the control: ignore both, today's behaviour"). WHETHER `_eff_utter` MINTS WHAT THE ACT SAYS: `on` takes the
    # Proposition's subject, predicate and value from the act's `said` and its mood from the act's `mood`; `off` ignores both and mints the defaults it minted before
    # (`OUGHT`, the act's subject, `''`, `None`). ⚠ THE ARM COVERS THE MINT ONLY: the row's draw and its typed cell are not behind it (a verb row is not a fixture).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-955 (B25.06) -- site: Fixtures utter_content; S2B §1 names the fixture and its two arms, `on` shipped]
    utter_content="on",                # B25.06, swept off (control) / on (SHIPPED)
    # `H-611` (B21.12; `14_VERBS_BINDING_C` commit C1, edit 1). THE LENGTH, IN SEASONS, OF THE TERM A PARTIAL `succeed`/`revoke` OPENS A HOLD FOR (the one
    # `provisional_term`; the BYZANTINE files cite it and ship no second value). Read at ONE place, `loop/effects_shared.py::_provisional_term`.
    # `2` SHIPS since B21.73 (BIND_C's flip; UNDECIDED u-1 reading (a)): a Partial `confer` or `succeed` opens its hold for two seasons, and MATTER
    # closes it at the barrier of tick `+ 2` (`T-n`), so the seat falls vacant and is offered again. `None` is the CONTROL and the REVERT: a Partial opens an
    # untermed hold, exactly as a Success does, so the two differ by nothing. The value is BIND_C's proposed one; no document derives it.
    # [ASSUMPTION; medium; Jordan to correct; revert: `None`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-611 -- site: Fixtures provisional_term, graded `assumption`; BIND_C proposes 2 and no document derives it, so it ships at the proposed 2 (B21.73) and is swept None (control) / 1 / 2 / 4]
    provisional_term=2,                # `H-611`, swept None (control) / 1 / 2 (proposed, SHIPPED) / 4
    # `H-612` (B21.23; `06_FA_decree_binds` edit 4). HOW MANY SEASONS OF SUSPICION OPEN A WRIT-MAKER'S RECALL: `queries/person_q.py::suspicions`
    # (his own ledger's count of the seasons a person withheld compliance on a writ he made, less those he only obeyed in, floored at zero)
    # reaching this number puts the person and each seat of his that `may_revoke` admits on the maker's question as classed referents
    # (`queries/world_q.py::recalls`). It opens the question and decides nothing: the recall is `revoke`'s resistible draw (A-24, A-47).
    # `None` is the REVERT: the occasion is off and no question carries a recall. The design names a threshold and no number; its audit
    # escape is worth two, so the threshold is read as above two.
    # [ASSUMPTION; medium; Jordan to correct; revert: `None`, the occasion off.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-612 -- site: Fixtures recall_suspicion, graded `assumption`; the design names a threshold and gives no number, so it ships at 3 (above its audit escape's two) and is swept 1 / 3 / 5, with None the revert]
    recall_suspicion=3,                # `H-612`, swept 1 / 3 (SHIPPED) / 5; `None` the revert (the occasion off)
    # `H-427` (B05.21; T13 edit 1, edit 4, T5). WHETHER THE ARRANGEMENT ROW'S `proofs:` COLUMN FILTERS WHAT A SPEAKER'S PROOFS WEIGH: `off` -- every
    # deed claim counts (`world_q.proofs` as it was); `on` -- under a docketed row only the claims whose kind (`person_q.proof_kind`) the
    # row admits count, the rest weigh 0 (`sigma.py::_read_social_roll` passes the row's `proofs:`; `world_q` reads no arrangement itself).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-427 -- site: Fixtures proof_admission, graded `assumption`; T13 T5 gives `on` as the calibrated value and no document derives it, so it is injected and swept off / on]
    proof_admission="on",              # `H-427`, swept off (control) / on (live, SHIPPED, B05.23)
    # `H-428` (B05.21; T13 edit 1, T4). THE WEIGHT OF WHAT AN ACT WOULD TAKE OR IMPOSE, in obstacle, by the Tenure kind it opens: the obstacle term
    # `stakes` (`sigma.py::_stakes_term`: `arrest` reads `detain`; `determine` the kind its docketed row `disposes:`). Keyed on exactly the
    # `tenure_kinds` roster (refused at load). `0` for every kind is the CONTROL (OBS §1: "control 0"): the term is not listed.
    # [ASSUMPTION; medium; Jordan to correct; revert: every kind 0.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-428 -- site: Fixtures stakes_ob, graded `assumption`; T13 T4 gives the live `oblige` 0, `detain` 0.5, `ban` 1.0 and no document derives them, so it is injected at the control and swept 0 / 0.5x / 1x / 2x of those]
    # B12c.13 (`14_VERBS_MATERIAL_B` §4): THE TABLE ALSO CARRIES A ROW OF `graded_tasks` THAT WEIGHS A STORE TAKEN, keyed by its VERB (`requisition`): the size of ONE THIRD of the stock the asker knows the larder
    # holds (`world_q.stock_thirds_asked`; `sigma.py::_stakes_term`), `0.5` as the item writes it -- an ask of the whole larder weighs 1.5 in obstacle. Not a Tenure kind, so the load check below holds a verb
    # key to `rosters.yaml: graded_tasks` and every Tenure kind to a size. Swept with the rest of the table under `H-428` (0 the control / 0.5x / 1x / 2x of 0.5).
    # v16 R04.c3 B98.02: T4's FIRST VALUES SHIP AT 1x (`oblige` 0, `detain` 0.5, `ban` 1.0, every other kind 0): 0.5x, 1x and 2x each read T4's falsifier false (an act opening
    # `ban` composes a larger obstacle than one opening `detain`, larger than one opening `oblige`) and change a band at the grid's two lowest pools, so the source's own 1x is kept
    # (CAL §3 step 2, U4). `determine` PROCEEDS (B24p.99) and its sitting reads no host obstacle term, so the docketed-row half of T4 has no reader: the size reaches `arrest`,
    # `capture`, `revoke`, `pardon` (the restraint it ends, B32.26) and `comply`/`oblige`/`retain` (`oblige`, 0). [ASSUMPTION; medium; Jordan to correct; revert: every Tenure kind 0.]
    stakes_ob={**{kind: 0 for kind in roster("tenure_kinds")}, "detain": 0.5, "ban": 1.0, "requisition": 0.5},   # `H-428`, swept 0 (control) / 0.5x / 1x (SHIPPED, B98.02) / 2x; `requisition` 0.5 (B12c.13)
    # `H-445` (B07.01; 18-A edit 7, UNDECIDED (11) (iii)). WHETHER THE LOOP TAKES A `graded_tasks` ROUTE THAT CARRIES `armed_by: task_draw_arm`
    # (`data/rosters.py::graded_route`, read by `loop/resolve.py` and `seam/wrappers/sigma.py::_rolled_as`): `off` -- each such verb (the 18 `task`
    # rows and `reconstruct`) folds flat, as before B07 (the control); `on` -- it is drawn through `seam.grade` and folded at its band. B07.05 flipped it (gate 5 read); the revert is the one value.
    # [JUSTIFIED: engine/season/hole_register.yaml H-445 -- site: Fixtures task_draw_arm, graded `assumption`; 18-A ships it `on` only once its gate 5 reads, so it was injected at the control and is swept off / on]
    task_draw_arm="on",                # `H-445`, swept off (control) / on (SHIPPED since B07.05; revert: `off`)
    # `H-456` (B09.03; B09.05; `16_PESSIMIST_CORE_a_refusal_is_remembered` edit 3). HOW HARD A REMEMBERED REFUSAL PUSHES A PERSON OFF RETRYING THE SAME
    # OPPORTUNITY: `decision/choose.py::admission_weight` puts `1 - refusal_memory * refused_before / confidence_default` on a candidate's
    # pursuit term (and, since B49.05, on its stance, fit, aim, duty and occasion terms; never `risk`), `refused_before` the present confidence of his newest
    # firsthand refusal of that subject (`queries/person_q.py`). `0.5` SHIPS (B09.05): half the pursuit weight is withheld at a fresh full-confidence refusal and returns as the claim fades at `claim_decay_per_season`.
    # `0.0` is the CONTROL (the factor is exactly 1.0 and no ledger is read; the revert); `1.0` zeroes the term at a fresh full-confidence refusal.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-456 -- site: Fixtures refusal_memory, graded `assumption`; the source proposes 0.5 and gives no derivation, so it ships as an assumption for Jordan and is swept 0.0 / 0.5 / 1.0]
    refusal_memory=0.5,                # `H-456`, swept 0.0 (control; revert) / 0.5 (SHIPPED since B09.05) / 1.0
    # `H-111` (B09.04; `U5a_DICE_owed_edits` §4; B11.12, A-81; B11.61, CP-T06-04). HOW WITNESS TREATS AN EVENT OF A KIND `rosters.yaml: undeposited_kinds` NAMES (`finding.none`, `inquiry.refused`):
    # `none` -- the whole Event fans to nobody (the CONTROL; revert); `actor` -- the Event is deposited as any Event but for its event-kind claim: its doer holds his own reads,
    # the present hold `seen` (SHIPS since B11.12: no null scene; the arm's name is B09.04's and B11.61 widened what it deposits). The arms are `finding_none_deposit_arms`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `none`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-111 -- site: Fixtures finding_none_deposit, graded `assumption`; the skip's own note names the narrower arm as the alternative Jordan would name, so it is injected at the control and swept none / actor]
    finding_none_deposit="actor",      # `H-111`, swept none (control; revert) / actor (SHIPPED since B11.12)
    # `H-183` (B09.06; `16_PESSIMIST_SC_B_one_reader_of_a_ledger` edit 1). WHETHER THE ONE COMPARATOR WEIGHS HOW SURE THE HOLDER STILL IS:
    # `queries/person_q.py::teller_weight` multiplies every claim's weight by `present_confidence(c) / confidence_default`, and
    # `ledger_weigh` takes the closure for any ledger holding a claim below full confidence. `False` is the CONTROL and the revert (the
    # closure and the condition are today's, exactly); `True` SHIPS (B09.08). A switch on an existing magnitude, `claim_decay_per_season`.
    # [ASSUMPTION; medium; Jordan to correct; shipped `True`; revert: `False`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-183 -- the row that weighs a told claim by its teller's `record`; this switch adds the claim's own present confidence to that one product, shipped `True` and swept False (control, the revert) / True]
    weigh_confidence=True,             # `H-183`, swept False (control; revert) / True (SHIPPED since B09.08)
    # `H-457` (B09.12; `16_PESSIMIST_GAME_standing_occasions_carry_their_cause`). WHETHER AN ACT FORMED ON A STANDING OCCASION NAMES THE EVENT THAT
    # OPENED IT: `loop/resolve.py::_occasion_ids` adds to `causes[]` the id of the first kind `rosters.yaml: standing_occasion_opened_by` lists for
    # the act's classed referent that the log holds as written about it (a `succession.claimed` cites the `tenure.closed` that emptied the seat).
    # `False` is the CONTROL and the revert (today's `[]`: the act's Events cite the act alone); `True` SHIPS.
    # [ASSUMPTION; medium; Jordan to correct; shipped `True`; revert: `False`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-457 -- site: Fixtures standing_occasion_cause, graded `assumption`; the proposal ships the arm `True` and gives no derivation for the opening kinds it reads, so it is injected and swept False (control, the revert) / True / True with `Office`'s two kinds in the other order]
    standing_occasion_cause=True,      # `H-457`, swept False (control; revert) / True (SHIPPED, B09.12) / True with `Office` read the other way
    # `H-458` (B09.17; `16_PESSIMIST_GO_a_witness_may_connect_what_he_holds`). HOW OFTEN A WITNESS CONNECTS WHAT HE WITNESSED TO WHAT HE ALREADY HOLDS: for a
    # witness whose channel supplies `why` (`rosters.yaml: observation_terms.supplied_by`) who holds a claim deposited from an antecedent Event of the one he
    # witnessed, the chance that `Seen.why` names that claim (`epistemic._term_why`, one draw keyed `(pid, "why:<event id>")`, so no other stream moves);
    # the actor of the Event is not drawn for (he always knows the occasion he acted on) and reads it at any chance above 0. `0.0` is the CONTROL (the revert):
    # no draw is taken, no `why` is read, and every content hash is the one before B09.17 (the control, the revert). It SHIPS at 0.6 (B98.06), the source's
    # proposed on-value; the source's +0.2 where his claim on the antecedent carries a `who` is NOT built (it has no home but a second fixture; listed for Jordan).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-458 -- site: Fixtures connection_chance, graded `assumption`; the source proposes 0.6 and gives no derivation, so it is injected at 0.6 and swept 0.0 (control; revert) / 0.6 / 1.0]
    connection_chance=0.6,             # `H-458`, swept 0.0 (control; revert) / 0.6 (SHIPPED, B98.06) / 1.0
    # `H-459` (B09.20, lane D4; IN-58's sworn-to half). HOW FAR AN OATH TO THE VICTIM'S SEAT BINDS A JUDGE TO THE VICTIM: for a judge who holds a live,
    # un-`imposed` `oblige` to a seat S and whose own ledger holds `(S, hold, patient)` (B09.22's claim: a seat closed by a death names its holder),
    # `queries/person_q.py::_bond` adds this to the allegiance `a` before its clamp, so a sworn judge weighs a deed done to the patient as the patient's ally
    # does. It reaches only `deeds_judged`'s paired-deed term (`lean * bond`) and so only the regard a judge forms of a doer. `0.0` is the CONTROL and
    # SHIPS ("it ships OFF"): `_bond` is the stored half alone, and every content hash is the one before B09.20. At the shipped `observation_deposit_mode`
    # (`actor`) only the killer holds `(S, hold, patient)`, so the arm is reached by few judges until a mode or a teller carries it.
    # [ASSUMPTION; medium; Jordan to correct -- the sweep's points; basis: `stance_toward` is bounded in [-1, 1] once normalised, so the oath is weighed on the stance's own scale; revert: 0.0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-459 -- site: Fixtures sworn_bond, graded `assumption`; the entry states no value, so it is injected at the control and swept 0.0 / 0.5 / 1.0]
    sworn_bond=0.0,                    # `H-459`, swept 0.0 (control, SHIPPED) / 0.5 / 1.0
    # `H-942` (B42.12; COMBAT-031, c_feud BS-7). HOW FAR KINSHIP BINDS A JUDGE TO THE VICTIM: for a judge whose own ledger holds a `bond:kin` claim of the deed's patient
    # (`rosters.yaml: relation_grounds`, seeded by `boot/realm.py::seed_relations`), `queries/person_q.py::_bond` adds this to the allegiance `a` before its clamp, beside
    # `sworn_bond`'s oath, so a kinsman weighs a deed done to his kin as the kin's ally does. It reaches only the paired-deed term (`lean * bond`). B37p.02 (CP-T10-09,
    # AM-F-03) adds the second source of the same term: a live `kin` Tenure of the judge's naming the patient (B37p.01's edges). `0.0` is the CONTROL (`_bond` the stored
    # half alone, every content hash the one before B42.12); 0.5 SHIPS (B37p.02: drafted and on), so kin with no stored stance read a condemnation half again as hard.
    # [ASSUMPTION; medium; Jordan to correct -- the drafted value 0.5 and the sweep's points; basis: the same stance scale as `sworn_bond`, kin ranked beside an oath,
    # H-942's own drafted live value; AM-F-03's "as harm to himself" (`a = 1`) is the sweep's 1.0 point; revert: 0.0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-942 -- site: Fixtures kin_bond, graded `assumption`; the entry states no value, so it ships its drafted 0.5 and is swept 0.0 / 0.5 / 1.0]
    kin_bond=0.5,                      # `H-942`, swept 0.0 (control) / 0.5 (SHIPPED, B37p.02) / 1.0
    # [ASSUMPTION; Jordan to correct -- 1.0; basis: H-193 ("Gains are improvements and therefore ship") and B27.04's sweep middle; revert: 0.0, the control, which reads no cost for a failed impeachment.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-697 -- site: Fixtures impeachment_gain, graded `assumption`; B24.44 step 3 rules the cost and gives no size, so it ships 1.0 and is swept 0.0 / 1.0 / 2.0]
    impeachment_gain=1.0,              # `H-697`, swept 0.0 (control) / 1.0 (SHIPPED, B27.29) / 2.0
    # `H-694` (B27.04; SC_C edits 3-4, `16_PESSIMIST_SC_C_a_verdict_names_its_party`). HOW FAR A SENTENCE LOWERS A HEARER'S REGARD FOR THE CONVICTED: for each
    # sentence (`rosters.yaml: counterparty_kinds`, a `matter.determined` or `arrest.made` claim) a person holds of `x`, `queries/person_q.py::regard` adds
    # `0 - sentence_gain x relation(p, judge)`, `relation = 1 + regard_gain x clamp(stance_toward(p, judge) / STANCE_MAX, -1, 1)` (the relation `teller_weight`
    # applies to a teller; `1` where `p` cannot name the judge). `0.0` is the CONTROL: `regard_parts`' `sentenced` addend reads nothing into `regard`. SHIPPED AT 1.0 (B98.48, R07.ch): the source's first live value; its gate
    # (three hearers planted at -25, 0, +25 read three distinct falls in stance order) is `tests/test_verdict_witnessed.py`; no sentence is pronounced in the realm until S-R04.c3.01 dockets a matter (read-gate).
    # [ASSUMPTION; medium; Jordan to correct -- the sweep's points; basis: no document gives the magnitude, so one valence step at weight 1 on the stance scale is the proposed first live value; revert: 0.0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-694 -- site: Fixtures sentence_gain, graded `assumption`; no document gives how far a sentence moves regard for the convicted, so it is shipped at the source's proposed 1.0 and swept 0 / 1 / 2]
    sentence_gain=1.0,                 # `H-694`, swept 0 (control) / 1 (SHIPPED, B98.48) / 2
    # `H-1444` (B38.07; `20_NARRATIVE_B`). HOW FAR A LAPSED, UNPAID DUE LOWERS A MAN'S REGARD FOR WHO HE BELIEVED HELD THE SEAT: `person_q.regard_parts` adds
    # `-dues_valence x dues_unmet(p, x, estimate_window_seasons)` (`dues_unmet`: his own termed `oblige` edges that ran out unpaid inside the window, net of a renewed tie,
    # at a seat he believed `x` held). `0.0` is the CONTROL (the addend reads nothing); SHIPPED AT 2 (B98.71); a stance row's valence is -5 to +5 at weight 1, so 2 is a moderate grievance per lapsed oath.
    # [ASSUMPTION; medium; Jordan to correct; revert: 0.0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1444 -- site: Fixtures dues_valence, graded `assumption`; no document gives how heavy a lapsed due weighs, so it is swept 0 / 2 / 4]
    dues_valence=2.0,                  # `H-1444`, swept 0 (control) / 2 (SHIPPED, B98.71) / 4
    # `H-1221` (B32.07). HOW MUCH OF A PREDECESSOR'S STANDING PASSES TO THE NEXT HOLDER OF A SEAT: `queries/person_q.py::legitimacy`, asked with a `seat`, adds `g^n` times each deed `p`
    # holds of the n-th earlier holder (`prior_holders`, `p`'s own claims), stopping at a holder `p` believes took the seat by force (`took_by_force`). `0.0` is the CONTROL; B98.60 SHIPS 0.5.
    # [ASSUMPTION; Jordan to correct -- the value, one half per holder (a third holder reads a quarter of the founder); basis: SYN_B's proposal, no source gives the discount; revert: 0.0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1221 -- site: Fixtures presumption_gain, graded `assumption`; injected, swept 0 (the control) / 0.5 / 0.75 / 1.0, shipped 0.5]
    presumption_gain=0.5,              # `H-1221`, swept 0 (control) / 0.5 (SHIPPED, B98.60) / 0.75 / 1.0
    # `H-464` (B10.04; `U5a_CHAR_owed_amendments` §2). HOW MUCH A FULL REGARD WEIGHS IN THE STANCE TERM: `decision/choose.py::stance_term` reads the arm's
    # value times `stance_scale / STANCE_MAX`, before either gain, so regard counts as a share of the stance bound. `STANCE_MAX` (25) is the CONTROL and
    # SHIPS: the quotient is exactly 1.0 and the term is today's. Swept 0.2 / 0.4 / 0.8, so that a full loyalty sits 4, 8 and 16 temperatures from zero at
    # `choice_temperature` 0.05; the flip is B98's, after a reading.
    # [ASSUMPTION; medium; Jordan to correct; revert: the control (`STANCE_MAX`).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-464 -- site: Fixtures stance_scale, graded `assumption`; the source gives no live value, so it is injected at the control (`STANCE_MAX`, read at import) and swept 25 / 0.2 / 0.4 / 0.8]
    stance_scale=STANCE_MAX,           # `H-464`, swept 25 = STANCE_MAX (control, SHIPPED) / 0.2 / 0.4 / 0.8
    # `H-465` (B10.06; `02_CHAR_scar_cap_and_regard_unit` edit 1, `02_CHAR_scar_is_a_wound` row 3). THE SCAR'S RATE: `loop/resolve.py::_scar_witnesses` drops, before
    # its write, every count an observer already took this season: `element` keeps one count per person per element, `person` one count per person, on the element
    # he holds most violated (largest weight x |lean|, ties by name). `element` SHIPS (v16 R02.ch; `None` is the CONTROL: uncapped, the counts before B10.06; `person` was read beside it at two seasons and left, see H-465). A value outside `rosters.yaml: scar_season_caps` is refused where it is read.
    # [ASSUMPTION; medium; Jordan to correct; revert: `None`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-465 -- site: Fixtures scar_season_cap, graded `assumption`; the sources give the domain and not a live value, so it is swept None / element / person and `element` ships]
    scar_season_cap="element",         # `H-465`, swept None (control) / element (SHIPPED, R02.ch) / person
    # `H-466` (B10.07; `02_CHAR_scar_is_a_wound` row 1). WHO CAN BE SCARRED: `person_q.broken_by` reads it. `primary` SHIPS (v16 R02.ch, the repair round); `any` is the CONTROL: every held element
    # an act violates is counted, today's rule exactly. `primary` counts only a person's primary elements: the fewest top-weighted pursuits whose weights
    # sum to `scar_primary_mass`, and the affiliations he stands for (`person_q.stands_for`, intensity 3 or more of 5). A value outside `rosters.yaml: scar_holds` is refused where
    # it is read. [ASSUMPTION; medium; Jordan to correct; revert: `any`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-466 -- site: Fixtures scar_hold, graded `assumption`; the source proposes `primary` and no derivation of the arm, so it is swept any / primary and `primary` ships]
    scar_hold="primary",               # `H-466`, swept any (control) / primary (SHIPPED, R02.ch: the repair round of B98.08)
    # `H-469` (B10.07). HOW MUCH OF A PERSON'S WEIGHT HIS PRIMARY PURSUITS MAKE UP: read only at `scar_hold: primary`, by `person_q.broken_by` and `upheld_by`. 0.6 is PP-684's
    # lower bound for the primary band, so it SHIPS (it is read only at `scar_hold` `primary`, which now ships, so it is live). [ASSUMPTION; medium; Jordan to correct; revert: none.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-469 -- site: Fixtures scar_primary_mass, graded `assumption`; PP-684's lower bound is the one value the source gives; the sweep points 0.4 and 0.8 are an assumption (a step of 0.2 either side), swept 0.4 / 0.6 / 0.8]
    scar_primary_mass=0.6,             # `H-469`, swept 0.4 / 0.6 (SHIPPED, PP-684's lower bound) / 0.8
    # `H-467` (B10.07). HOW FAR AN ACT MUST POINT AGAINST A PURSUIT TO VIOLATE IT (and for the vindication, how far it must point with one to honour it): `person_q._pursuits_violated_by`
    # counts a pursuit violated only when `pursuit_lean(verb, e) < -floor`, and `_pursuits_upheld_by` honoured when the lean is above `+floor`. `0.2` SHIPS (v16 R02.ch); `0.0` is the CONTROL: the
    # sign test, today's. [ASSUMPTION; medium; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-467 -- site: Fixtures scar_lean_floor, graded `assumption`; the source proposes 0.2, swept 0 / 0.2 / 0.4, so 0.2 ships]
    scar_lean_floor=0.2,               # `H-467`, swept 0.0 (control) / 0.2 (SHIPPED, R02.ch) / 0.4
    # `H-468` (B10.07). WHETHER SEEING A THING ONE LIVES FOR HONOURED TAKES A SCAR AWAY: under `on`, `loop/resolve.py::_scar_witnesses` writes `-1` on the primary pursuit an act upholds
    # most (above `+scar_lean_floor`) that the observer holds a count on, never below 0, at most once per person per season, before the act's own violations. `on` SHIPS (v16 R02.ch); `off` is the CONTROL:
    # no count ever falls. A value outside `rosters.yaml: scar_vindications` is refused where it is read. [ASSUMPTION; medium; Jordan to correct; revert: `off`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-468 -- site: Fixtures scar_vindication, graded `assumption`; the source proposes `on`, so it is swept off / on and `on` ships]
    scar_vindication="on",             # `H-468`, swept off (control) / on (SHIPPED, R02.ch)
    # `H-471` (B10.10; `U5a_CHAR_owed_amendments` §2). WHETHER THE STANCE TERM'S REGARD IS BOUND TO THE ROW TYPE'S OWN BOUND: `decision/choose.py::_stance_arm` clamps the
    # value it reads (`regard`, and `legacy`'s `stance_toward`) to `+-STANCE_MAX` (`data/rosters.py`) before the polarity sign, so B10.04's `stance_scale` factor in `stance_term`
    # reads the clamped value. `False` is the CONTROL: today's unbounded sum; `True` SHIPS (v14 B49.01).
    # B49.01 [ASSUMPTION; content; Jordan to correct; revert: `False`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-471 -- site: Fixtures stance_clamp, graded `assumption`; the source proposes the clamp and no live reading, so it is injected and swept False / True]
    stance_clamp=True,                 # `H-471`, swept False (control) / True (SHIPPED, B49.01)
    # `H-470` (B10.09; `02_CHAR_scar_cap_and_regard_unit` edits 1 (`regard_unit`), 3). THE UNIT `person_q.regard` COUNTS ITS JUDGED AND TOLD HALVES IN, an arm of `rosters.yaml: regard_units`:
    # `raw` is the CONTROL (today's sum of `deed_term`, a pursuit weight times an alignment cell, in no unit the stance row's valence step shares); `stance` SHIPS (v14 B49.01) and sums
    # `person_q.deed_steps`, each deed's worth as the cosine of the holder's projected pursuits against the deed kind's alignment row (a paired deed's times its `_bond`), so one deed
    # is at most one valence step before `judged_gain` / `told_valence_gain`. A value outside the roster is refused where it is read. The flip is a declared mover read against the control.
    # B49.01 [ASSUMPTION; content; Jordan to correct; revert: `raw`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-470 -- site: Fixtures regard_unit, graded `assumption`; the source proposes `stance` as the live arm, so it is injected and swept raw / stance]
    regard_unit="stance",              # `H-470`, swept raw (control) / stance (SHIPPED, B49.01)
    # `H-474` (B10.20; `U5a_CHAR_owed_amendments` §4, F-PES-CHAR-08). WHETHER A DEED DONE TO A PERSON IS WEIGHED BY THE JUDGE'S BOND TO THE ONE IT WAS DONE TO: `paired_only` is the
    # CONTROL (the arm B98.10 retired from the shipped value:  a `PAIRED_KINDS` deed carries `person_q._bond`, an unpaired deed is its pursuits' reading alone); `person_subject` gives the factor to an unpaired
    # deed whose verb row takes a Person as its subject (`referent_class: Person`), read by `person_q.regard` through `deed_term` and `deed_steps`. A value outside
    # `rosters.yaml: deed_counterparties` is refused where it is read. The flip to `person_subject` is WITHHELD (B98.10, R07.ch): its gate (give and tend above sabotage and lie) could not be read, and the arm is also read by `holds_dispute`, `world_q` (the dispute set `open_case` forms on, the `dispute` stem) and `sigma.py`, which the reading did not cover. [ASSUMPTION; medium; Jordan to correct.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-474 -- site: Fixtures deed_counterparty, graded `assumption`; the source proposes `person_subject` as the live arm and ships no flip, so it is injected at the control and swept paired_only / person_subject / person_subject at regard_unit stance]
    deed_counterparty="paired_only",   # `H-474`, swept paired_only (control, SHIPPED) / person_subject (B98.10 read: flip withheld) / person_subject at regard_unit stance
    # `H-476` (B10.28; `02_CHAR_resolve_and_temper` edit 2; CR-93 item 2, AR-23). THE GAIN OF A PERSON'S OWN FACTOR ON THE CHOICE TEMPERATURE: `decision/choose.py::temper`
    # reads it through the `choice_temper` row of `rosters.yaml: tables.capability_uses` (key `attr.mind.focus`, role `judgement`), and `_sample_order` multiplies
    # `choice_temperature` by the factor. ⚠ THE SIGN: `about_mid` rises with the attribute, so a temperature that falls with Focus is a NEGATIVE gain; the value the flip (B98)
    # sets is -0.5 (CR-93 §2's sweep, the least magnitude at which the low-Focus group strays more and the high-Focus group less at seeds 0 to 2). Must lie in (-1, 0].
    # `0` is the CONTROL (shipped before v14 B49.07): the factor is exactly 1.0 for every person and the draw is today's. v14 B49.07 SHIPS `-0.5` (`EV x1.md`'s `temper_gain` row: the plans' 0.5 / 1.0 RAISE and are refused). [ASSUMPTION; medium; Jordan to correct; revert: the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-476 -- site: Fixtures temper_gain, graded `assumption`; the design names no live value to ship, so it is injected at the control and swept 0 / -0.5 / -0.75]
    temper_gain=-0.5,                  # `H-476`, swept 0 (the control) / -0.5 (SHIPPED) / -0.75; # B49.07 [ASSUMPTION; content; Jordan to correct; revert: 0.0]
    # `H-477` (B10.30; `02_CHAR_goal_lean_on_its_own_question` edit 3). THE GAIN ON `aim`, THE SCORE TERM THAT IS THE GOAL'S OWN LEAN ON THE QUESTION IT RAISED:
    # `decision/choose.py::score_terms` adds `aim_gain * Σ_axis to_axes(goal.pursuits)[axis] * align(verb, axis) * odds_weight` on a `need` question whose
    # `about` is a goal in `goals.yaml` that the person holds a live `commit` to, and 0.0 on every other question. Must be >= 0 (a negative gain would
    # score a goal's business AGAINST the goal). `2` SHIPS (v16 R02.ch); `0` is the CONTROL: `aim` is exactly 0.0 for every candidate and the query is never asked.
    # [ASSUMPTION; medium; Jordan to correct; revert: 0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-477 -- site: Fixtures aim_gain, graded `assumption`; the design ships no live value, so it is swept 0 / 0.5 / 1 / 2 and 2 ships]
    aim_gain=2.0,                      # `H-477`, swept 0 (control) / 0.5 / 1 / 2 (SHIPPED, R02.ch)
    # `H-478` (B10.31; `02_CHAR_what_an_act_risks` edit 4). THE GAIN ON `risk`, THE SCORE TERM FOR WHAT AN ACT MIGHT COST THE PERSON WHO DOES IT IN BODY OR FIELD:
    # `decision/choose.py::score_terms` adds `- risk_gain * exposed * (1 - chance) * (1 + body_band_penalty)` on a candidate whose row contests a prize
    # `rosters.yaml: bodily_prizes` lists, and 0.0 on every other. Must be >= 0 (a negative gain would pull a person toward danger). `0` is the CONTROL and SHIPS:
    # `risk` is exactly 0.0 for every candidate and the chance is never asked. The flip is B98.15's, behind B49.06 (b). The source's sweep points 0.5 and 1.0 are about ten times
    # the choice temperature's margins (CR-93 / B10.53 measured it): the readings that separate persons sit nearer 0.05 and 0.1.
    # [ASSUMPTION; medium; Jordan to correct; revert: 0, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-478 -- site: Fixtures risk_gain, graded `assumption`; the design ships no live value, so it is injected at the control and swept 0 / 0.05 / 0.1 / 0.5 / 1]
    risk_gain=0.0,                     # `H-478`, swept 0 (control, SHIPPED) / 0.05 / 0.1 / 0.5 / 1 (the source's top point); B49.06 (a) HELD BACK: needs (b), the believer's own odds; with the unknown-chance prior a shipped gain ends accept in the realm (aperture 2 0..2: accept att 0); B98.15 keeps the flip, behind (b)'s seam output
    # `H-479` (B10.31). THE CHANCE `risk` READS WHERE THE ONE ODDS QUERY CANNOT SAY: an answer of `None` (a row whose prize provider carries no believed estimate, a band
    # its ladder lacks, another's act), and no query at all, read this in place of the believed chance. A fixture, not his belief: it is not a figure he holds, so no later
    # error on his belief (B10.80) is put on it. In [0, 1]. Read only at `risk_gain` > 0. [ASSUMPTION; low; Jordan to correct; revert: none needed, read only where the gain is live.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-479 -- site: Fixtures risk_unknown_chance, graded `assumption`; no document gives the chance of coming through a danger he cannot estimate, so the even chance is injected and swept 0.25 / 0.5 / 0.75]
    risk_unknown_chance=0.5,           # `H-479`, swept 0.25 / 0.5 (SHIPPED) / 0.75
    # `H-941` (v14 B48.03). THE COMMON WORTH OF ANSWERING A NAMED OCCASION, in valence steps: `decision/choose.py::score_terms` returns `occasion` as the tuple's seventh element,
    # `(1 + stance_gain) * (stance_scale / STANCE_MAX) * VALENCE_STEP * steps * odds_weight * admission_weight` on a candidate whose verb a rostered occasion on the question
    # names (`rosters.yaml: rosters.occasion_answers`), so a person weighs answering an occasion on the ladder he weighs people. Must be a finite number >= 0. `0.0` is the CONTROL:
    # `occasion` is exactly 0.0 for every candidate and nothing is read. B49.08 ships 4.5, the smallest swept worth at which every uncontested row with supply is attempted.
    # [JUSTIFIED: engine/season/hole_register.yaml H-941 -- site: Fixtures occasion_steps, graded `assumption`; the design ships no live value, so it is injected at the control and swept 0 / 4.5 / 8]
    occasion_steps=4.5,                # `H-941`, swept 0 (control) / 4.5 (SHIPPED) / 8 (B49.08); # B49.08 [ASSUMPTION; content; Jordan to correct; revert: 0.0, which zeroes the occasion TERM only; B49.02 narrows `confer` (a `narrows:` row in `rosters.yaml`) and `succeed` (`options.py`'s `vacant_named`) whatever this reads]
    # `H-472` (B10.13; `16_PESSIMIST_CHAR_A` "The resolution, decided" 3; U1 F-43). HOW A CRISIS OF FAITH COMES OUT: `rule` is the CONTROL and SHIPS (today's
    # `person_q.conviction_after_crisis`: the branch is chosen by a rule over state the crisis already reads, nothing is rolled); `drawn` rolls one draw per
    # scarring act and reads the band from `rosters.yaml: tables.crisis_bands` (B10.14, B10.15). A value outside `rosters.yaml: crisis_arms` is refused at load.
    # A-24 rules that `drawn` ships; it ships once `crisis_obstacle` is calibrated, and the flip is B98's (B98.12 read it at R06.ch: 0 crisis rolls at every level, `H-1421`, so it stays `rule`). [ASSUMPTION; medium; Jordan to correct; revert: `rule`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-472 -- site: Fixtures crisis_arm, graded `assumption`; A-24 rules `drawn` and its obstacle has no shipped literal, so the arm is injected at the control and swept rule / drawn at the lightest obstacle / drawn at the heaviest]
    crisis_arm="rule",                 # `H-472`, swept rule (control, SHIPPED) / drawn at the lightest obstacle level / drawn at the heaviest
    # `H-473` (B10.13; same source, "no shipped literal"). THE OBSTACLE A CRISIS IS ROLLED AGAINST, a level of `rosters.yaml: difficulty_levels` (sized by
    # `difficulty_ob`), read by the emitter at `crisis_arm: drawn` (B10.15). `None` is the SHIPPED value: its number is set by the joint calibration of A-5, A-6, A-7
    # and A-26 (B98), and until then the term is absent; at `drawn` with `None` the emitter raises, naming B98. [ASSUMPTION; medium; Jordan to correct; revert: `None`, absent.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-473 -- site: Fixtures crisis_obstacle, graded `assumption`; no document gives a level, so it is absent at the control and swept over B05's four difficulty levels]
    crisis_obstacle=None,              # `H-473`, swept plain / routine / demanding / hard; None (SHIPPED, absent until B98)
    # B10.57 (`IS-B2-CHAR-02` step 5). THE COMPOSITION ROLES WHOSE NPC PARTY DECIDES A CHOICE BY `decision/decider.py::make_decider`: a wrapper passes that decider as its module's
    # `decide=` only for a role named here and a party the host does not play (`decider.decides_for`); for any other role the module runs its interim policy as it does
    # today. Each name is a role of `references/module_contracts.yaml`'s `composition_roles:` (refused at load otherwise). `()` is the CONTROL: no role is named, no
    # wrapper passes a decider. A role is listed by the batch that makes its module accept `decide=` (B16 the duel round, B20 the field's commander, B24 the hearing), each a declared mover there.
    # B24.13: `social_contest.proceeding` is read here (`seam/wrappers/sigma.py::_played_by`): a speaker the host does not play decides his move by `make_decider`. NOT LISTED AT SHIP:
    # the realm's own `tell`/`lie` sittings are one-turn `hearers` closes that ask a move even at `sitting_exchanges` 0, so listing it moves what NPCs say (the flip is B98's).
    npc_decider_roles=(),
    # `H-481` (B10.58; `IS-B2-CHAR-07`, A-108). THE LARGEST STORED MANNER OFFSET A CAST ROW MAY AUTHOR: `data/cast.py::manner_offset_of` refuses a `manner:` value outside
    # `+-` this, at build (the seeder hands it in: `cast` cannot import this module). 0.15 is CL-PERSON's draft (`proposals/2026-10-24-character-layers-v2.md` section 2). Ten rows author one
    # (S-R06.01, `references/npc_registry.yaml`'s `manner:` header names them). [ASSUMPTION; medium; Jordan to correct; revert: none needed.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-481 -- site: Fixtures manner_offset_bound, graded `assumption`; CL-PERSON drafts +-0.15 and no live reading fixes it, so it is injected and swept 0.1 / 0.15 / 0.3]
    manner_offset_bound=0.15,          # `H-481`, swept 0.1 / 0.15 (SHIPPED, CL-PERSON's draft) / 0.3
    # `H-483` (B10.65; `U5a_CHAR_self_knowledge_is_a_belief` edit 6 (a)). THE LEAST A TOLD `self:<key>` CLAIM MUST WEIGH FOR HIM TO TAKE IT UP: `queries/person_q.py::knows_self` reads a
    # told claim by `teller_weight` (his regard for the teller, in `[0, 1]`) and counts it only at or above this; a claim he made of himself (no chain) is never weighed. `0.0` is the
    # CONTROL and SHIPS: every told claim is taken up, as an unweighed read does, and the fixture is read only where a told self-claim is the best he holds. [ASSUMPTION; medium; Jordan to correct; revert: 0.0.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-483 -- site: Fixtures self_told_floor, graded `assumption`; no document gives how far he must credit a teller before he believes a thing of himself, so it is injected at the control and swept 0 / 0.5 / 0.75]
    self_told_floor=0.0,               # `H-483`, swept 0 (control, SHIPPED) / 0.5 / 0.75
    # `H-496` (B11.66; `18_DETERMINISM_notice_is_a_draw` edit 6). WHETHER A BYSTANDER'S SEEING A DEED IS A DRAW, AND HOW HARD IT IS TO SEE: `notice_arm` `off` is the CONTROL (every pair
    # `observers_for` admits deposits, today's fan) and `on` SHIPS (v16 R07.fi, B98.18); `on` draws each non-party witness of a deed once (`epistemic.py::notice`, read at `loop/witness.py::witness`), at the obstacle `notice_ob` names --
    # a member of `rosters.yaml: difficulty_levels`, sized by `difficulty_ob` -- plus one level where the channel is not presence, one where the kind is covert, and the doer's live cover's
    # quality. An arm outside `rosters.yaml: notice_arms` is refused at read; a level outside the roster is refused at load. R07.fi B98.18 flipped the arm and B98.19 set the level.
    # [ASSUMPTION; medium; Jordan to correct: the starting level was `routine` -- basis: OBS's control arm uses `routine`; superseded by `plain` below.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-496 -- site: Fixtures notice_ob and notice_arm, graded `assumption`; the source gives the obstacle's member as "set at calibration" and the arm as `off` until its gate reads, so both are injected, the level swept over B05's four difficulty levels, the arm swept off (control) / on (shipped)]
    # Shipped `on` by v16 R07.fi (B98.18), after the gate read (seeds 0 to 2, one season: all four bands drawn; claims deposited to non-parties fall from 10124-12275 (off) to 3258-5108 (on, across the four levels) and stay above 0; the doer's ledger equal across arms in `test_party_deposits_equal_across_arms`).
    # Its level ships `plain` (B98.19): the lowest level at which no band is more than 80% of the draws pooled over the seeds (Failure reads 75% at `plain`, 89% at `routine`, which fails the rule).
    # [ASSUMPTION; medium; Jordan to correct: the 80% bound and `plain` as the level -- basis: B98.19's rule, "the lowest level that passes"; revert: `notice_arm: off`, `notice_ob: routine`]
    notice_arm="on",                   # `H-496`, swept off (control) / on (SHIPPED, R07.fi B98.18)
    notice_ob="plain",                 # `H-496`, swept plain (SHIPPED, R07.fi B98.19) / routine / demanding / hard
    # B38.05 (`20_NARRATIVE_C` edit 2). WHETHER A CHANGE OF HOLDER REACHES WHOEVER THE EVENT REACHES AS A CLAIM: `deposit_holder` `on` (SHIPPED) mints, for each recipient of a deposit of an Event whose changes
    # open or close a `hold` on an Office or a Rung, `(object, "held_by", the subject of the live hold after the Event, or None)` at the Event's own source and confidence, so a man the Event does not reach
    # keeps the holder he had until told (`person_q.believed_holder`); `off` is the CONTROL and the revert (the Event's two ends only). A value outside `rosters.yaml: deposit_holders` is refused where read (`epistemic.deposit_holder_on`).
    # [ASSUMPTION; medium; Jordan to correct; revert: off]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1582 -- site: Fixtures deposit_holder, graded `assumption`; the source states the two values and no roster, and counts the commit a mover "in any season where such a hold changes", which it cannot be at `off`, so it ships `on` and is swept off (control) / on]
    deposit_holder="on",               # `H-1582`, swept off (control) / on (SHIPPED)
    # B38.62 (`30_WR_C` commit 1a), B38.63 (1b). WHICH RULE LINKS A MOVE TO A STRAND (`world_q._links`, both readings): `all` (the control, the shipped reading through 1a) joins it to a strand it shares any
    # referent with, ever; `subject_recent` (SHIPPED, flipped at 1b) bounds that to the strand's subject (the referents of its opening moves) and its last `world_q.STRAND_RECENT` moves. Refused outside
    # `rosters.yaml: strand_link_rules` where read (`world_q.link_rule`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `all`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1583 -- site: Fixtures strand_links, graded `assumption`; swept all (control, SHIPPED at 1a) / subject_recent]
    strand_links="subject_recent",     # `H-1583`, swept all (control) / subject_recent (SHIPPED, B38.63)
    # B24p.04 (V2 p2 §K): THE PROCEEDING'S OWN FIFTY-FOUR SETTINGS, each `[ASSUMPTION; Jordan to correct]`, read through `seam/wrappers/sigma.py::proceeding_dials`.
    # Every setting ships V2's value. B24p.04 left fifteen at the CONTROL (the levels `fit_level` and `answer_level` None; `repeat_step`, `esteem_step`, `off_step`,
    # `ploy_step`, `grain_strain`, `start_step`, `crowd_lean`, `heckle`, `room_level`, `heard_step`, `gap_step`, `weary_step` and `awe_step` at 0, the model's `CONTROL_ZERO`);
    # B24p.23 wrote V2's shipped value on each, and each line's comment names the control it left. Readers: `seam/wrappers/sigma.py::proceeding_dials`. `yield_track` and `sympathy_step` are cut (V2 p4 §L 3, §K C-dead) and are not here.
    # ---- the speech
    # [ASSUMPTION; Jordan to correct; revert: `None`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-861 -- site: Fixtures fit_level, graded `assumption`; V2 p2 §K gives "strong" and names the control `None`, and no document derives either, so it is injected at V2's shipped value (the control is `None`) and swept None / strong / major]
    fit_level="strong",                   # `H-861`, swept None / strong / major (V2's value, SHIPPED here; the control is None)
    # [ASSUMPTION; Jordan to correct; revert: `None`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-862 -- site: Fixtures answer_level, graded `assumption`; V2 p2 §K gives "moderate" and names the control `None`, and no document derives either, so it is injected at V2's shipped value (the control is `None`) and swept None / moderate / strong]
    answer_level="moderate",                # `H-862`, swept None / moderate / strong (V2's value, SHIPPED here; the control is None)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-863 -- site: Fixtures repeat_step, graded `assumption`; V2 p2 §K gives 0.35 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.175 / 0.35]
    repeat_step=0.35,                  # `H-863`, swept 0.0 / 0.175 / 0.35 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-864 -- site: Fixtures sense_step, graded `assumption`; V2 p2 §K gives 0.15 and no document derives it, so it is injected and swept 0.075 / 0.15 / 0.3]
    sense_step=0.15,                  # `H-864`, swept 0.075 / 0.15 / 0.3 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-865 -- site: Fixtures involve, graded `assumption`; V2 p2 §K gives 0.3 and no document derives it, so it is injected and swept 0.15 / 0.3 / 0.6]
    involve=0.3,                      # `H-865`, swept 0.15 / 0.3 / 0.6 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-866 -- site: Fixtures esteem_step, graded `assumption`; V2 p2 §K gives 0.2 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.1 / 0.2]
    esteem_step=0.2,                  # `H-866`, swept 0.0 / 0.1 / 0.2 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-867 -- site: Fixtures show, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    show=1.0,                         # `H-867`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-868 -- site: Fixtures off_step, graded `assumption`; V2 p2 §K gives 1.0 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.5 / 1.0]
    off_step=1.0,                     # `H-868`, swept 0.0 / 0.5 / 1.0 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-869 -- site: Fixtures admit_step, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    admit_step=0.5,                   # `H-869`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-870 -- site: Fixtures contempt_step, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    contempt_step=1.0,                # `H-870`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-871 -- site: Fixtures ploy_step, graded `assumption`; V2 p2 §K gives 1.5 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.75 / 1.5]
    ploy_step=1.5,                    # `H-871`, swept 0.0 / 0.75 / 1.5 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-872 -- site: Fixtures grain_strain, graded `assumption`; V2 p2 §K gives 0.5 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.25 / 0.5]
    grain_strain=0.5,                 # `H-872`, swept 0.0 / 0.25 / 0.5 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-873 -- site: Fixtures heard_step, graded `assumption`; V2 p2 §K gives 0.05 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.025 / 0.05]
    heard_step=0.05,                   # `H-873`, swept 0.0 / 0.025 / 0.05 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-874 -- site: Fixtures heard_floor, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    heard_floor=0.5,                  # `H-874`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-875 -- site: Fixtures gap_step, graded `assumption`; V2 p2 §K gives 0.25 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.125 / 0.25]
    gap_step=0.25,                     # `H-875`, swept 0.0 / 0.125 / 0.25 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-876 -- site: Fixtures weary_step, graded `assumption`; V2 p2 §K gives 0.5 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.25 / 0.5]
    weary_step=0.5,                   # `H-876`, swept 0.0 / 0.25 / 0.5 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-877 -- site: Fixtures stay_base, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    stay_base=1.0,                    # `H-877`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-878 -- site: Fixtures stay_per_will, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    stay_per_will=0.5,                # `H-878`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-879 -- site: Fixtures awe_step, graded `assumption`; V2 p2 §K gives 0.5 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.25 / 0.5]
    awe_step=0.5,                     # `H-879`, swept 0.0 / 0.25 / 0.5 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-880 -- site: Fixtures comfort_step, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    comfort_step=0.5,                 # `H-880`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-881 -- site: Fixtures rel_gain, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    rel_gain=0.5,                     # `H-881`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-882 -- site: Fixtures flop, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    flop=0.5,                         # `H-882`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-883 -- site: Fixtures invite, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    invite=0.5,                       # `H-883`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # ---- the press
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-884 -- site: Fixtures press_ob, graded `assumption`; V2 p2 §K gives 1.25 and no document derives it, so it is injected and swept 0.625 / 1.25 / 2.5]
    press_ob=1.25,                    # `H-884`, swept 0.625 / 1.25 / 2.5 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-885 -- site: Fixtures press_pull, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    press_pull=1.0,                   # `H-885`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-886 -- site: Fixtures rattle_pull, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    rattle_pull=0.5,                  # `H-886`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-887 -- site: Fixtures wear, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    wear=0.5,                         # `H-887`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-888 -- site: Fixtures rattle_gain, graded `assumption`; V2 p2 §K gives 1.5 and no document derives it, so it is injected and swept 0.75 / 1.5 / 3.0]
    rattle_gain=1.5,                  # `H-888`, swept 0.75 / 1.5 / 3.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-889 -- site: Fixtures rebound, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    rebound=1.0,                      # `H-889`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-890 -- site: Fixtures reactance, graded `assumption`; V2 p2 §K gives 0.75 and no document derives it, so it is injected and swept 0.5 / 0.75 / 1.0]
    reactance=0.75,                   # `H-890`, swept 0.5 / 0.75 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-891 -- site: Fixtures room_level, graded `assumption`; V2 p2 §K gives 0.5 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.25 / 0.5]
    room_level=0.5,                   # `H-891`, swept 0.0 / 0.25 / 0.5 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-892 -- site: Fixtures heckle, graded `assumption`; V2 p2 §K gives 1.0 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.5 / 1.0]
    heckle=1.0,                       # `H-892`, swept 0.0 / 0.5 / 1.0 (V2's value, SHIPPED here; the control is 0.0)
    # ---- conceding
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-893 -- site: Fixtures concede_step, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    concede_step=1.0,                 # `H-893`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-894 -- site: Fixtures consent_at, graded `assumption`; V2 p2 §K gives 2.5 and no document derives it, so it is injected and swept 1.25 / 2.5 / 5.0]
    consent_at=2.5,                   # `H-894`, swept 1.25 / 2.5 / 5.0 (V2's value, SHIPPED here)
    # ---- the room and the reading
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-895 -- site: Fixtures crowd_at, graded `assumption`; V2 p2 §K gives 12.0 and no document derives it, so it is injected and swept 6.0 / 12.0 / 24.0]
    crowd_at=12.0,                    # `H-895`, swept 6.0 / 12.0 / 24.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-896 -- site: Fixtures crowd_lean, graded `assumption`; V2 p2 §K gives 0.2 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 0.1 / 0.2]
    crowd_lean=0.2,                   # `H-896`, swept 0.0 / 0.1 / 0.2 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-897 -- site: Fixtures mood_scale, graded `assumption`; V2 p2 §K gives 5.0 and no document derives it, so it is injected and swept 2.5 / 5.0 / 10.0]
    mood_scale=5.0,                   # `H-897`, swept 2.5 / 5.0 / 10.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-898 -- site: Fixtures read_scale, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, so it is injected and swept 0.5 / 1.0 / 2.0]
    read_scale=1.0,                   # `H-898`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-899 -- site: Fixtures read_blur, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    read_blur=2.0,                    # `H-899`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-900 -- site: Fixtures read_noise, graded `assumption`; V2 p2 §K gives 0.3 and no document derives it, so it is injected and swept 0.15 / 0.3 / 0.6]
    read_noise=0.3,                   # `H-900`, swept 0.15 / 0.3 / 0.6 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-901 -- site: Fixtures bias_step, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    bias_step=2.0,                    # `H-901`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-902 -- site: Fixtures relevance, graded `assumption`; V2 p2 §K gives 1 and no document derives it, so it is injected and swept 0 / 0.5 / 1]
    relevance=1,                      # `H-902`, swept 0 / 0.5 / 1 (V2's value, SHIPPED here)
    # ---- the close
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-903 -- site: Fixtures track_step, graded `assumption`; V2 p2 §K gives 0.2 and no document derives it, so it is injected and swept 0.1 / 0.2 / 0.4]
    track_step=0.2,                   # `H-903`, swept 0.1 / 0.2 / 0.4 (V2's value, SHIPPED here)
    # ---- the NPC's temper
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-904 -- site: Fixtures temper_step, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    temper_step=0.5,                  # `H-904`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-905 -- site: Fixtures temper_break, graded `assumption`; V2 p2 §K gives 0.75 and no document derives it, so it is injected and swept 0.5 / 0.75 / 1.0]
    temper_break=0.75,                # `H-905`, swept 0.5 / 0.75 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-906 -- site: Fixtures temper_cool, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    temper_cool=0.5,                  # `H-906`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-907 -- site: Fixtures grain, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    grain=2.0,                        # `H-907`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-908 -- site: Fixtures grudge, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    grudge=2.0,                       # `H-908`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-909 -- site: Fixtures pride, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    pride=2.0,                        # `H-909`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # ---- the host
    # [ASSUMPTION; Jordan to correct; revert: `0.0`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-910 -- site: Fixtures start_step, graded `assumption`; V2 p2 §K gives 2.0 and names the control `0.0`, and no document derives either, so it is injected at V2's shipped value (the control is `0.0`) and swept 0.0 / 1.0 / 2.0]
    start_step=2.0,                   # `H-910`, swept 0.0 / 1.0 / 2.0 (V2's value, SHIPPED here; the control is 0.0)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-911 -- site: Fixtures presume_step, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    presume_step=2.0,                 # `H-911`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-912 -- site: Fixtures power_scale, graded `assumption`; V2 p2 §K gives 2.0 and no document derives it, so it is injected and swept 1.0 / 2.0 / 4.0]
    power_scale=2.0,                  # `H-912`, swept 1.0 / 2.0 / 4.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-913 -- site: Fixtures strain_fade, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, so it is injected and swept 0.25 / 0.5 / 1.0]
    strain_fade=0.5,                  # `H-913`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-914 -- site: Fixtures recuse_at, graded `assumption`; V2 p2 §K gives 0.25 and no document derives it, so it is injected and swept 0.125 / 0.25 / 0.5]
    recuse_at=0.25,                   # `H-914`, swept 0.125 / 0.25 / 0.5 (V2's value, SHIPPED here)
    # B24p.04: THE FOLD'S TABLE (V2 p2 §K, `sc2/host.py::FOLD`): twenty-four coefficients, each `[ASSUMPTION; Jordan to correct]`. The module never reads one; the fold does,
    # from B24p.24 (`fold_rig_price`, the rig's price in the arranger's choice), B27.28 (regard and pursuits) and B33.51 (standing, legitimacy and strife).
    # ---- fold: regard
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-915 -- site: Fixtures fold_carried, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_carried=0.1,                 # `H-915`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-916 -- site: Fixtures fold_accord, graded `assumption`; V2 p2 §K gives 0.15 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.075 / 0.15 / 0.3]
    fold_accord=0.15,                 # `H-916`, swept 0.075 / 0.15 / 0.3 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-917 -- site: Fixtures fold_unmoved, graded `assumption`; V2 p2 §K gives 0.05 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.025 / 0.05 / 0.1]
    fold_unmoved=0.05,                # `H-917`, swept 0.025 / 0.05 / 0.1 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-918 -- site: Fixtures fold_accuser, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_accuser=0.1,                 # `H-918`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-919 -- site: Fixtures fold_acquitted, graded `assumption`; V2 p2 §K gives 0.2 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.1 / 0.2 / 0.4]
    fold_acquitted=0.2,               # `H-919`, swept 0.1 / 0.2 / 0.4 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-920 -- site: Fixtures fold_heard, graded `assumption`; V2 p2 §K gives 0.03 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.015 / 0.03 / 0.06]
    fold_heard=0.03,                  # `H-920`, swept 0.015 / 0.03 / 0.06 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-921 -- site: Fixtures fold_contumacy, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_contumacy=0.1,               # `H-921`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-922 -- site: Fixtures fold_pressed, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_pressed=0.1,                 # `H-922`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-923 -- site: Fixtures fold_witness, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_witness=0.1,                 # `H-923`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-924 -- site: Fixtures fold_lost, graded `assumption`; V2 p2 §K gives 0.05 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.025 / 0.05 / 0.1]
    fold_lost=0.05,                   # `H-924`, swept 0.025 / 0.05 / 0.1 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-925 -- site: Fixtures fold_grudge_rig, graded `assumption`; V2 p2 §K gives 0.3 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.15 / 0.3 / 0.6]
    fold_grudge_rig=0.3,              # `H-925`, swept 0.15 / 0.3 / 0.6 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-926 -- site: Fixtures fold_reception, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_reception=0.1,               # `H-926`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-927 -- site: Fixtures fold_brute, graded `assumption`; V2 p2 §K gives 0.2 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.1 / 0.2 / 0.4]
    fold_brute=0.2,                   # `H-927`, swept 0.1 / 0.2 / 0.4 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-928 -- site: Fixtures fold_wrong, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_wrong=0.1,                   # `H-928`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # ---- fold: legitimacy and standing
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-929 -- site: Fixtures fold_legit_ruling, graded `assumption`; V2 p2 §K gives 0.1 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.05 / 0.1 / 0.2]
    fold_legit_ruling=0.1,            # `H-929`, swept 0.05 / 0.1 / 0.2 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-930 -- site: Fixtures fold_legit_brute, graded `assumption`; V2 p2 §K gives 0.4 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.2 / 0.4 / 0.8]
    fold_legit_brute=0.4,             # `H-930`, swept 0.2 / 0.4 / 0.8 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-931 -- site: Fixtures fold_legit_wrong, graded `assumption`; V2 p2 §K gives 0.2 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.1 / 0.2 / 0.4]
    fold_legit_wrong=0.2,             # `H-931`, swept 0.1 / 0.2 / 0.4 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-932 -- site: Fixtures fold_legit_fall, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.25 / 0.5 / 1.0]
    fold_legit_fall=0.5,              # `H-932`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none named, V2 gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-933 -- site: Fixtures fold_rig_price, graded `assumption`; V2 p2 §K gives 0.25 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.125 / 0.25 / 0.5]
    fold_rig_price=0.25,              # `H-933`, swept 0.125 / 0.25 / 0.5 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-934 -- site: Fixtures fold_partial_price, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.25 / 0.5 / 1.0]
    fold_partial_price=0.5,           # `H-934`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-935 -- site: Fixtures fold_standing, graded `assumption`; V2 p2 §K gives 0.5 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.25 / 0.5 / 1.0]
    fold_standing=0.5,                # `H-935`, swept 0.25 / 0.5 / 1.0 (V2's value, SHIPPED here)
    # ---- fold: the fold's thresholds
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-936 -- site: Fixtures fold_strife_ease, graded `assumption`; V2 p2 §K gives 0.25 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.125 / 0.25 / 0.5]
    fold_strife_ease=0.25,            # `H-936`, swept 0.125 / 0.25 / 0.5 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-937 -- site: Fixtures fold_merits_at, graded `assumption`; V2 p2 §K gives 1.0 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.5 / 1.0 / 2.0]
    fold_merits_at=1.0,               # `H-937`, swept 0.5 / 1.0 / 2.0 (V2's value, SHIPPED here)
    # [ASSUMPTION; Jordan to correct; revert: none needed, nothing reads it.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-938 -- site: Fixtures fold_fade, graded `assumption`; V2 p2 §K gives 0.25 and no document derives it, and the fold reads it only from B24p.24 (the rig's price), B27.28 and B33.51, so it is injected and swept 0.125 / 0.25 / 0.5]
    fold_fade=0.25,                   # `H-938`, swept 0.125 / 0.25 / 0.5 (V2's value, SHIPPED here)
    # `speech_blend` (a POINTER, no field): Reason's share of a speech's dice is two columns tuned as one table -- `rosters.yaml: grounds[*].reason` (B24p.01, 1.0 on every ground at the control) and
    # `arrangements.yaml` rows' `reason_lean` (B24p.03, 0 on every row at the control); B24p.23 writes V2's model column of each (`sc2/host.py::GROUNDS`, `::RITES`).
    # [JUSTIFIED: engine/season/hole_register.yaml H-939 -- site: Fixtures speech_blend (a pointer row, no field), graded `assumption`; the two columns are one blend and are swept together as a scale on V2's column, 0 (control) / 0.5 / 1]
    # `H-620` (B21b.01; IN-36 (a), ED-IN-0317). THE INTERIM TEST CAP ON MARCHES: at most this many `march`es are ADMITTED in one season (one `w.tick`) into each
    # territory, a march on a settlement counted against the territory that contains it, uniform for every marcher, civil-war marches included. It is the
    # second conjunct of `march`'s cell (`verb_table.yaml`), read by the one admission path (`loop/resolve.py::_admits`) through the stems `march.nth`
    # and `march.cap` (`queries/world_q.py::marches_into`). `0` (or a registered `None`) is NO CAP: the control, and the revert. REACH: it binds across the tick's laps, not within one (the log takes a lap's Events at the lap's end), H-620's STATED REACH.
    # A-103 (2026-11-12): the ruled test limit; a claim to a territory is an occasion, never a gate (`IS-B3-FA-04`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`, no cap.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-620 -- site: Fixtures march_cap_per_territory, graded `assumption`; ED-IN-0317 rules the limit and gives one march a season, so it ships at 1 and is swept 0 (control, no cap) / 1 / 2]
    march_cap_per_territory=1,         # `H-620`, swept 0 (control, no cap) / 1 (SHIPPED, IN-36 (a)) / 2
    # ---- the hearing's settings (B24.07; HEAR_B edit 10, EVID_B `answer_ob`). Read by `proceeding.py` and `evidence.py` through `Input.dials`; four were set at B24.37 (`sitting_exchanges`, `answer_step`, `first_heard_ob`, `evidence_from`) and the rest stand at their control
    # (`argument_step` is struck: standing arguments are the track, whose setting is `track_step`, `H-903`, so no second ladder is made).
    # `sitting_exchanges`: whether the attendees at a sitting spend their own act's `effort` as exchanges, a SWITCH read as 0 or 1 (`sigma._rite_of` reads it as truthy). `0` is the control: a sitting has no exchanges beyond the filed items.
    # [ASSUMPTION; Jordan to correct; revert: `0`. Shipped (B24.37) means each attendee spends his own act's `effort`, so the setting is a switch read as 0 or 1 and the shipped value is `1` -- basis: HEAR_B "shipped: the attendees' effort" and `person_q.effort_of`, "the turns he prepares", B24p.06.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-661 -- `site: Fixtures sitting_exchanges`, graded `assumption`; HEAR_B gives the control and no number, so it is injected at the shipped switch and swept 0 / 1 / 2 (the register wants three distinct points; the switch reads 2 as 1)]
    sitting_exchanges=1,              # `H-661`, swept 0 (control) / 1 (shipped: the attendees' effort, SHIPPED) / 2 (read as 1: a switch)
    # `answer_step`: the obstacle one unit of weight an answered exhibit holds over its answer adds to `answer`'s roll (`answer_ob + answer_step x max(0, w_target - w_answer)`, a hostile term). `0` is the control.
    # [ASSUMPTION; Jordan to correct; revert: `0`. A new fixture rather than reviving `proof_step`, which OBS §3 deletes; basis R2 §7b-9 #4. The shipped value (B24.37) is the first value, the former `proof_step`'s 0.25.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-663 -- `site: Fixtures answer_step`, graded `assumption`; no document derives the weight unit, so it is injected at the first value and swept 0 / 0.25 / 0.5]
    answer_step=0.25,                 # `H-663`, swept 0 (control) / 0.25 (first value, SHIPPED) / 0.5
    # `answer_ob`: the base obstacle of an `answer` (EVID_B `standing` rules: a fixture, proposed 2), before `answer_step`'s weight term and the room's hostile terms.
    # [ASSUMPTION; Jordan to correct; revert: none named, EVID_B gives it no control (the sweep's other points in its H row are the alternatives).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-664 -- `site: Fixtures answer_ob`, graded `assumption`; EVID_B proposes 2 and no document derives it, so it is injected at 2 and swept 1 / 2 / 4]
    answer_ob=2,                      # `H-664`, swept 1 / 2 (proposed, SHIPPED) / 4
    # `lean_level`: the `LEVEL_SIGMA` name of one live commit a bench member holds on a declared sitting's motion (B24.11; `U5c_SC_proceedings_residue.md` §6): each seat's signed count
    # (`world_q.declared_votes_by_member`) is where his track STARTS, one `lean_level` a commit, read through `level` and the close's own slope (`track_step`), never a leverage source
    # at the close. `None` is the control: a commit moves no seat. Read only where a declared row is heard, so the shipped value moves no computed play.
    # [ASSUMPTION; Jordan to correct; revert: `None`. The shipped first value is the smallest name -- no source sizes it; the sweep's points are `LEVEL_SIGMA`'s two smallest.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-671 -- `site: Fixtures lean_level`, graded `assumption`; no document derives the level of one commit, so it is injected at `minor` and swept None / minor / moderate]
    lean_level="minor",               # `H-671`, swept None (control) / minor (SHIPPED) / moderate
    # `press_level`: the `LEVEL_SIGMA` name of one press (B26.01; `19_LACUNA_questioning_has_an_approach_and_a_cost` R-19-10): a questioner whose `interview` or `interrogate` carries `questioning: press` rolls with one
    # of these for him (`advantage_sources: approach`, a mu-shift; nothing lowers an obstacle, A-25; the level against an answering `lie` is not built, a `lie` proceeds). `None` is the control: no press brings a level.
    # [ASSUMPTION; Jordan to correct; revert: `None`. The shipped first value is the smallest name -- no source sizes it; the sweep's points are `None` and `LEVEL_SIGMA`'s two smallest.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1361 -- `site: Fixtures press_level`, graded `assumption`; no document derives the level of one press, so it is injected at `minor` and swept None / minor / moderate]
    press_level="minor",              # `H-1361`, swept None (control) / minor (SHIPPED) / moderate
    # `surveil_watch_rate`: the chance, by the band his `surveil` of a Rung drew this season, that the watcher is admitted to an Event at that Rung or under it (v12 B26.15, `14_VERBS_PHYSICAL_C` C2;
    # `epistemic._ch_surveil`, one keyed draw per (Event, watcher)). A band it names no rate for admits nobody (Failure: no finding). 1.0 at every band is the control at which the band alone admits.
    # [ASSUMPTION: not decidable from the repository -- basis: R4 7b.5; swept {0.25, 0.5, 1.0}; Jordan to correct; revert: drop the channel (`rosters.yaml: witness_channels`).]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1362 -- `site: Fixtures surveil_watch_rate`, graded `assumption`; no document derives how much of a place one watch sees, so it is injected at the row's table and swept against 1.0 at every band]
    surveil_watch_rate={"Overwhelming": 1.0, "Success": 0.5, "Partial": 0.25},   # `H-1362`, swept the table (SHIPPED) / 1.0 at every band (control) / each band at 0.25, 0.5, 1.0
    # `evidence_cap`: the ceiling on the weight of one corroborated cell (B24.17; EVID_B `standing` rule 4): the same cell, same value, same side, from distinct origins is one item of weight `1 - Prod(1 - w_i)` (FI's
    # noisy-OR, `ED-IN-0322`), capped at `evidence_cap`; the same origin twice counts once. `evidence.standing` reads it through `Input.dials`; noisy-OR never exceeds 1.0, so a cap >= 1.0 never binds.
    # [ASSUMPTION; Jordan to correct; revert: none named, EVID_B gives it no control (the sweep's other points are the alternatives). EVID_B proposes 2.0 -- basis: none; the sweep's points are the proposed value +/- 1.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-666 -- `site: Fixtures evidence_cap`, graded `assumption`; EVID_B proposes 2.0 and no document derives it, so it is injected at 2.0 and swept 1.0 / 2.0 / 3.0]
    evidence_cap=2.0,                 # `H-666`, swept 1.0 / 2.0 (proposed, SHIPPED) / 3.0
    # `evidence_from`: WHERE A DOCKETED MATTER'S `proofs` LEVELS COME FROM (B24.21; EVID_B edit 5), an arm of `EVIDENCE_ARMS`: `ledger` -- `world_q.proofs`, the speaker's own unmirrored deed claims, the
    # control and as it was; `case_file` -- the exhibits filed on the matter's case file (`seam/wrappers/sigma.py::_exhibits_of`), which `modules/social_contest/roll.py::proof_levels` counts, and the
    # ledger is then read for that matter by nothing. A matter with no case file reads the ledger at either arm. Nothing files an exhibit in computed play until B24.25, so the arm moved no run before B24.37 set it.
    # [ASSUMPTION; Jordan to correct; revert: `ledger`. A switch carries a NUMBER row as every `Fixtures` field does under `ci_sim_fabrication_check` -- basis: `reception_gain`'s tagged line. B24.37 ships `case_file`: the exhibits filed on the case file are what a docketed matter's roll counts.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-667 -- `site: Fixtures evidence_from`, graded `assumption`; EVID_B gives the two arms and no document says which ships, so it is injected at `case_file` and swept ledger / case_file / case_file at a larger `evidence_cap`]
    evidence_from="case_file",        # `H-667`, swept ledger (control) / case_file (SHIPPED) / case_file with `evidence_cap` 3.0
    # `first_heard_ob`: the obstacle an answer to an item first heard at the top band adds to its roll (B24.25, ADM "The resolution, decided": an `Overwhelming` filing is marked first heard and the answering act's
    # obstacle reads `answer_ob + first_heard_ob` against it; OBS §2 member 11). B24.26 reads it: `proceeding.py`'s `first_heard` term, through `Input.dials`. `0` is the control: the term is then listed by no roll and every hash is what it was.
    # [ASSUMPTION; Jordan to correct; revert: `0`. ADM proposes 1 and no document derives it, so the proposed value is the sweep's middle point and (B24.37) the shipped one.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-668 -- `site: Fixtures first_heard_ob`, graded `assumption`; ADM proposes 1 and no document derives it, so it is injected at 1 and swept 0 / 1 / 2]
    first_heard_ob=1,                 # `H-668`, swept 0 (control) / 1 (ADM's proposed value, SHIPPED) / 2
    # v12 B12b.02 (CP-T10-01). THE SCENE POINTS A JOURNEY COSTS, PER UNIT OF ROUTE COST: `world_q.route` returns the cost of the cheapest path over the
    # settlement graph (each edge the matrix's price for the ground of the settlement it enters), and a journey's leg points are
    # `max(1, ceil(cost / leg_unit))` (`world_q.leg_points`). `geography.leg_price` (B12b.04) reads it, handed to the chooser by `boot/chooser.py`, while `route_pricing` is `on`; a positive number.
    # [ASSUMPTION; medium; Jordan to correct; revert: none needed while nothing reads it -- it sizes S-001 -> S-013 at 4 points at 2.0]
    # [JUSTIFIED: v12 B12b.02 (CP-T10-01) -- no document gives how much route cost is one scene point, so it is injected and swept 1 / 2 (SHIPPED) / 4; the card proposes 2.0]
    leg_unit=2.0,                     # B12b.02, swept 1.0 / 2.0 (the card's, SHIPPED) / 4.0
    # v12 B12b.02 (CP-T10-01). WHETHER A JOURNEY IS PRICED BY ITS ROUTE: `off` (SHIPPED, the control) prices nothing -- the chooser charges a journey one point and every
    # hash is what it was; `on` is the arm B12b.04 (the chooser's price: `Scene.cost` adds the leg's points) and B12b.10 build behind. The same-place rule ships on both arms. The on-arm default does not flip here: B98 sets it.
    # A value but `off` and `on` is refused where shipped and where swept (`CLOSED_ARMS`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`]
    # [JUSTIFIED: v12 B12b.02 (CP-T10-01) -- the card ships route pricing off and rules no flip, so both arms are declared and swept off (the control, SHIPPED) / on]
    route_pricing="off",              # B12b.02, swept off (control, SHIPPED) / on
    # B12c.04 (`14_VERBS_MATERIAL_A` §2 row 2; OBS §2 member 22's fixture). WHAT ONE PRESENCE WATCHING AN ACT WEIGHS AGAINST IT, in obstacle: the term `watch` is `watch_step x` the count the row reads
    # (the presence at the act's place less the actor, or the sworn weight there where the row says `guard`; `sigma.py::_watch_term`). `0` is the CONTROL; 0.5 is SHIPPED (B98.46, D2: kept and on). `sabotage` (B12c.08) names the raw, so a guarded rung weighs
    # against it; the 3-seed two-season tallies are equal with it on.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-554 -- site: Fixtures watch_step, graded `assumption`; the source proposes 0.5 and no document derives it; shipped by B98.46 and swept 0 / 0.5 / 1]
    watch_step=0.5,                   # `H-554`, swept 0 (control) / 0.5 (SHIPPED, B98.46) / 1
    # B12c.12 (`14_VERBS_MATERIAL_B` §2; OBS §2 member 20's fixture). WHAT ONE `contain` EDGE OF CARRIAGE WEIGHS AGAINST A STORE MOVE, in obstacle: the term `distance` is `distance_step x` the count of `contain`
    # edges on the ladder path from the giving rung to the receiving one (`world_q.ladder_distance`; `sigma.py::_distance_term`, read for the row offered to `Needy`). `0` is the CONTROL; 0.5 is SHIPPED (B98.46, D2: kept and on), so a `transfer` to a Needy store a rung away is heavier by half a step per edge.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-555 -- site: Fixtures distance_step, graded `assumption`; the source proposes 0.5 and no document derives it; shipped by B98.46 and swept 0 / 0.5 / 1]
    distance_step=0.5,                # `H-555`, swept 0 (control) / 0.5 (SHIPPED, B98.46: the source's proposal) / 1 (test_vm_mat_b_stores' variation line over seeds 0 to 19 flipped between 0.5 and 1 across merges of main: widened to seeds 0 to 39, where 0.5 and 1 both pass)
    # B28.02 (S1-B §1, "Exact edits, by owner" 2; OBS §2 member 19's fixture). HOW ILL A TENDERED DOCUMENT'S TERMS SIT WITH ITS RECEIVER, in obstacle: the term `unwelcome` is
    # `unwelcome_step x` the hostile half of the receiver's own valuation of the terms against his pursuits (`sigma.py::_unwelcome_of`, read from the receiver's side, for a row
    # `rosters.yaml: delivery_sourced` names). `0` is the CONTROL (the term reads nothing and is not listed); `0.5`, the middle of the sweep, is SHIPPED, so a document whose terms cut against its receiver is harder to hand him (CLAUDE.md §0.2: nothing ships inert).
    # [ASSUMPTION; content; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1261 -- site: Fixtures unwelcome_step, graded `assumption`; S1-B names the member and no value, so it ships at the middle of its sweep (control 0) and is swept 0 / 0.25 / 0.5 / 1]
    unwelcome_step=0.5,               # `H-1261`, swept 0 (control) / 0.25 / 0.5 (SHIPPED) / 1
    # B28.05 (S1-D §2, "Exact edits" 3; OBS §2 members 16, 17). HOW HARD A WRONG IS TO LET GO, in obstacle: the terms `grievance` and `scar` are `grievance_step x` the size of
    # what the forgiver holds against the referent (`|judged + told|` of `person_q.deeds_judged`, unscarred) and of what his scars add to it (`sigma.py::_grievance_of`), for a row
    # `rosters.yaml: own_stance_declines` names. `0` is the CONTROL (neither term reads anything or is listed); `0.5`, the middle of the sweep, is SHIPPED, so a great wrong is harder to let go than a small one (CLAUDE.md §0.2: nothing ships inert).
    # [ASSUMPTION; content; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1262 -- site: Fixtures grievance_step, graded `assumption`; S1-D names the members and the fixture and no value, so it ships at the middle of its sweep (control 0) and is swept 0 / 0.25 / 0.5 / 1]
    grievance_step=0.5,               # `H-1262`, swept 0 (control) / 0.25 / 0.5 (SHIPPED) / 1
    # B28.05 (S1-D §2, "Exact edits" 3). HOW MUCH OF A WRONG A FORGIVENESS LEAVES, BY BAND: the factor the FORGIVENESS MARK carries (`loop/effects_combat.py::_eff_forgive`), at which
    # the deeds of the forgiven he held before it count (`person_q.forgiven_since`, `attributed_deeds`' `mark`) and to which each of his rows against him is kept (0 removes it).
    # A factor on one field, not a share table (`task_fraction` is the share of an amount); Failure is the draw's (`task_share` 0 folds to `forgive.failed` before the effect), so it
    # carries no factor, and a band the table names none for declines. THE CONTROL is 0 at the three winning bands (every forgiveness whole, the effect before B28.05); shipped at the source's
    # `{Overwhelming 0, Success 0, Partial 0.5}`. [ASSUMPTION; medium; Jordan to correct; revert: the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1263 -- site: Fixtures forgive_factor_by_band, graded `assumption`; S1-D proposes the table and no document derives it, so it is injected at the proposal and swept against the control, Partial 0 / 0.5 / 1]
    forgive_factor_by_band={"Overwhelming": 0.0, "Success": 0.0, "Partial": 0.5},   # `H-1263`, swept Partial 0 (the control) / 0.5 (SHIPPED) / 1
    # B28.04 (S1-D §1, "Exact edits" 3; OBS §2 member 23's fixture). HOW MUCH A FULL DOCKET WEIGHS AGAINST A PETITION, in obstacle: the term `backlog` is `backlog_step x` the count of matters already before the room the petition
    # is carried to (`world_q.venue_backlog`; `sigma.py::_backlog_term`, read for a row `rosters.yaml: petition_carried` names), so a crowded court is harder to get a hearing at. `0` is the CONTROL (the term reads
    # nothing and is not listed); `0.5`, the middle of the sweep, is SHIPPED (CLAUDE.md §0.2: nothing ships inert). [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1264 -- site: Fixtures backlog_step, graded `assumption`; S1-D names the member and the fixture and no value, so it ships at the middle of its sweep (control 0) and is swept 0 / 0.25 / 0.5 / 1]
    backlog_step=0.5,                 # `H-1264`, swept 0 (control) / 0.25 / 0.5 (SHIPPED) / 1
    # B28.08 (S1-D §4, "Exact edits" 3; OBS §2 member 15's fixture). HOW MUCH A CONTRARY PLEDGE WEIGHS AGAINST A NEW ONE, in obstacle: the term `cross_pressure` is `cross_pressure_step x` the
    # count of his live commits to Propositions contrary to the one he gives his word to. NO OWNER OF "TWO PROPOSITIONS ARE CONTRARY" EXISTS (`BLOCKED: a carrier is owed -- SC: the test that two
    # Propositions are contrary`, `V12_STRUCTURE_part2.md` §5.7, DEP-NOCARRIER), so the host reads a count of none and the term is never listed, whatever this reads; the step is the term's
    # one dial, `0` its CONTROL, `0.5` the middle of its sweep SHIPPED (CLAUDE.md §0.2) so the term weighs the day the count has an owner. [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1265 -- site: Fixtures cross_pressure_step, graded `assumption`; S1-D names the member and the fixture and no value, so it ships at the middle of its sweep (control 0) and is swept 0 / 0.25 / 0.5 / 1]
    cross_pressure_step=0.5,          # `H-1265`, swept 0 (control) / 0.25 / 0.5 (SHIPPED) / 1
    # B28.08 (S1-D §4, "Exact edits" 3). HOW STRONG A COMMITMENT IS, BY THE BAND IT WAS GIVEN AT: the weight `queries/world_q.py::commit_weight` reads off a `commit` edge's `Tenure.degree`, which
    # `faction_q.weight` multiplies a member's weight by (a man who gave his word at Overwhelming counts for half again, at Partial for half). A `commit` with `degree` `None` (seeded, pre-change) weighs 1.0,
    # as does a band the table names no weight for. A weight per band on one field, not a share (`task_fraction`). THE CONTROL is `1.0` at every band (a commitment's band moves nothing); shipped at the
    # source's `{Overwhelming 1.5, Success 1.0, Partial 0.5}`. [ASSUMPTION; medium; Jordan to correct; revert: the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1266 -- site: Fixtures degree_weight, graded `assumption`; S1-D proposes the table and no document derives it, so it is injected at the proposal and swept against the control, every band 1.0 / the proposal / Partial 0.25]
    degree_weight={"Overwhelming": 1.5, "Success": 1.0, "Partial": 0.5},   # `H-1266`, swept every band 1 (the control) / the proposal (SHIPPED) / Partial 0.25
    # B28.09 (S1-B §3, "Exact edits" 2; OBS §2 member 18's fixture). HOW MUCH THE TERMS OF A COVENANT LEANING AGAINST THE MAN THEY BIND WEIGH AGAINST ITS DRAWING-UP, in obstacle: the term `divergence` is `divergence_step x` the hostile half of the
    # counterparty's valuation of the Proposition's predicate read as a deed kind (`seam/wrappers/sigma.py::_divergence_of`), listed only where it weighs. The source reads it as the MAKER's belief of that lean and no reader of one man's
    # belief of another's pursuits exists, so the counterparty's own pursuits are read. THE CONTROL is `0` (the term is never listed); shipped at `0.5`, the middle of the sweep (CLAUDE.md §0.2: nothing ships inert), as `violated`'s sibling `unwelcome_step`.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1267 -- site: Fixtures divergence_step, graded `assumption`; S1-B names the member and the fixture and no value, so it ships at the middle of its sweep (control 0) and is swept 0 / 0.25 / 0.5 / 1]
    divergence_step=0.5,              # `H-1267`, swept 0 (control) / 0.25 / 0.5 (SHIPPED) / 1
    # B28.06 (S1-D §3, "Exact edits" 3). HOW LONG A SERVED CHALLENGE STANDS OPEN BEFORE IT READS AS DECLINED, in ticks (seasons) after its service (`world_q.served_at`):
    # `loop/effects_information.py::_eff_give` winds the challenge's answer stage that far past its service, `world_q.challenge_declined_by` reads it when MATTER ripens a
    # stage of the challenge's Record, and WITNESS deposits `challenge.declined` to every holder of a claim of it. A whole number of ticks >= 1. [ASSUMPTION -- UNDECIDED (U-4); medium; Jordan to correct; revert: no reader, and an unaccepted challenge stands forever.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1324 -- site: Fixtures challenge_answer_ticks, graded `assumption`; S1-D names the fixture and U-4 leaves it undecided, so it is injected at 1 and swept 1 / 2 / 3]
    challenge_answer_ticks=1,         # `H-1324`, swept 1 (SHIPPED) / 2 / 3
    # B12c.14 (`14_VERBS_MATERIAL_B` §3, CR-49). THE TERMS OF AN EXCHANGE BY BAND: per-mille of par (B12c.16: the other side's prices' `a2`; B12c.14 read `return_amount`) the actor receives for his `amount`, rounded up, at least 1 and never more than the other side holds
    # (`loop/effects_economy.py::_eff_exchange`). It scales the RATE of return, a different quantity from `task_fraction`'s share of an amount, so it is the row's own content table and no second share table.
    # `1000` at every winning band is par and THE CONTROL (the swept arm); Failure is the draw's (`task_share` 0 folds to `exchange.failed` before the effect), so it carries no terms. Shipped at the source's
    # `{Overwhelming 1500, Success 1000, Partial 500}`: a band that wins big gets half again, a poor one half. When CP-T08-05 gives a price, par is that price and this table scales it.
    # [ASSUMPTION; medium; Jordan to correct; revert: `1000` at all three bands.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-556 -- site: Fixtures exchange_terms, graded `assumption`; the source proposes {Overwhelming 1500, Success 1000, Partial 500} and no document derives it, so it is injected at the proposal and swept against par 1000/1000/1000]
    exchange_terms={"Overwhelming": 1500, "Success": 1000, "Partial": 500},   # `H-556`, swept 1000/1000/1000 (the control) / the proposal / each band off par
    # B12c.16 (CP-T08-05 item 2, AM-E-16). HOW MANY SEASONS OF A PLACE'S PEOPLE'S WANT COUNT AS ITS NEED in `world_q.price_of` (`price_base x (demanded x price_horizon + 1) // (stock + 1)`): a whole, non-negative
    # number. `1` is SHIPPED (one season's want; the B12c premise check): a place's prices rise with the mouths under it. `0` is the control: the need term is 1, so a place's prices differ only by its
    # stocks, and are NOT par (`price_base x 1 // (stock + 1)` still moves with the stock); 2 is a sweep arm.
    # [ASSUMPTION; medium; Jordan to correct; revert: `0`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-558 -- site: Fixtures price_horizon, graded `assumption`; the card names the dial and no value, so it is injected and swept 0 / 1 / 2; shipped 1 on the B12c premise check's reading: at 0 the formula `price_base x 1 // (stock + 1)` still moves with stock, so the card's 'par barter' control is not par, and a price below `price_base` at every stock is no price]
    price_horizon=1,                  # `H-558`, swept 0 (control: a price that only falls with stock) / 1 (SHIPPED: one season's want) / 2
    # B12c.18 (CP-T08-08 as AM-E-19 repairs it). HOW MANY SEASONS BEFORE AN OBLIGEE'S TERM LAPSES A SEAT-HOLDER STARTS TO PAY HIS UPKEEP: a holder whose own ledger holds a `duty.taken` claim for a man sworn to a seat of his, whose
    # claimed season plus `oblige_term` falls within this many seasons of his newest claim and for whom he holds no later `term.renewed` claim, is asked the payment (`world_q.upkeep_due`: a `transfer` through the seat, from its rung, to where the
    # man stands, for obligees x upkeep of the kind `default_store_kind`), and the oath's news reaches the holder of the seat it names (`epistemic._ch_post_remit`). `None` is the CONTROL and is SHIPPED: no question, no widened deposit, and every
    # hash is as before. Otherwise a whole number of seasons, at least 1 (refused at the reader). The flip is B98's.
    # [ASSUMPTION; medium; Jordan to correct; revert: `None`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-559 -- site: Fixtures upkeep_lead, graded `assumption`; the card names the dial and no value, so it is injected and swept None / 1 / 2, shipped off]
    upkeep_lead=None,                 # `H-559`, swept None (control, SHIPPED) / 1 / 2
    # B12c.21 (`14_VERBS_MATERIAL_C` §3 (d)). WHAT A FOUNDING OR A BUILDING CONSUMES OF ITS STAKE, BY BAND: per-mille of the plan's `rosters.yaml: works_cost`, per matter kind, rounded UP to whole units
    # (`loop/effects_founding.py::_cost`, the one reader). For `found` the share of the stake CONSUMED: at a winning band the rest is CARRIED two-sided into the new Rung, so the payer always puts down the
    # whole price and the band decides how much of it arrives; at Failure the share is lost and nothing is founded. For `build` the share CONSUMED, one-sided: under 1000 a band that builds cheap,
    # over it an overrun, at Failure a loss with no Site. A payer that cannot meet a band's total declines (`found.refused` / `build.refused`), except a `Partial` it cannot meet, which is priced as
    # `Failure`. It scales the stake CONSUMED, a different quantity from `task_fraction`'s share of an effect (U1 §3 "cost / price"), so it is the rows' own content table, not a second share table.
    # A band the table names no share for declines: THE CONTROL is `found` 0 and `build` 1000 at the three winning bands and no `Failure` row (refused), which is the arithmetic before the draw.
    # [ASSUMPTION; medium; Jordan to correct; revert: the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-560 -- site: Fixtures works_outlay, graded `assumption`; the source proposes these two rows and no document derives them, so they are injected at the proposal and swept against the control]
    works_outlay={"found": {"Overwhelming": 0,   "Success": 350,  "Partial": 700,  "Failure": 350},
                  # [JUSTIFIED: engine/season/hole_register.yaml H-560 -- the `build` row of the same table, the source's proposal, swept against the control 1000/1000/1000 and Failure refused]
                  "build": {"Overwhelming": 700, "Success": 1000, "Partial": 1350, "Failure": 500}},   # `H-560`, swept the control (found 0, build 1000, Failure refused) / the proposal (SHIPPED) / each band at the control in turn
    # B22.31 (`14_VERBS_PHYSICAL_B` B2 grading). HOW MUCH OF A RAZED TOWN'S STORES THE RAZER CARRIES OFF, BY BAND: per mille of each store of the town, moved to the exercised seat's rung (`loop/effects_founding.py::_eff_raze`,
    # the one reader); at Overwhelming and Success the town is then ended and the rest goes with it, at Partial the town stands and its Sites fall. No `Failure` row: nothing is written. [ASSUMPTION; medium; Jordan to correct; revert: no row.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1281 -- site: Fixtures raze_sack_share, graded `assumption`; the source proposes the three shares and no document derives them]
    raze_sack_share={"Overwhelming": 1000, "Success": 500, "Partial": 250},    # `H-1281`
    # B12c.32 (A-116, J-02 option A). WHAT A LARDER IS OFFERED ON TO A SEAT-HOLDER WHOSE SEAT'S REACH IS `report` (`rosters.yaml: larder_reaches`): `world` (the control) offers it
    # on the stock it holds, as before the item (every hash then as before B12c.32); `believed` (SHIPPED) offers it on the stock his OWN ledger holds of it (`stores:<default_store_kind>`, the report the seats
    # over it were sent, or a told value), and a larder he holds no claim on is offered nothing. The fold still judges the World's stock. The arms are `rosters.yaml: larder_stock_reads`;
    # the reader is `world_q._larders_reached`. SHIPPED AT `believed` since B12c.34 (A-116); `world` is the control (the tree before it).
    # [ASSUMPTION; medium; Jordan to correct; revert: `world`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-563 -- site: Fixtures larder_stock_read, graded `assumption`; the source gives the two readings and ships neither as a default, so it is injected at the control and swept world / believed]
    larder_stock_read="believed",     # `H-563`, swept world (the control) / believed (SHIPPED, B12c.34)
    # B12c.02 (CP-T08-01 as AM-E-12 repairs it). WHETHER A RUNG'S PRODUCING SITES YIELD BY THE HANDS AT WORK: `on` (SHIPPED) multiplies each Site's yield by the rung's one ratio, `min(1, labour / the summed crew of the rung's producing Sites)`, with
    # `labour` the weight times body over the scale of the persons standing at the rung (`world_q.labour`) and the crew `rosters.yaml: site_crew`; `off` (the control) yields as before the hands counted, the ratio is 1 at every rung and nothing is read or traced.
    # Shipped `on` by the B12c premise check (Jordan's direction): at `off` a producing rung with nobody standing at it yielded in full.
    # A value but `off` and `on` is refused where shipped and where swept (`CLOSED_ARMS`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-551 -- `site: Fixtures labour_mode`, graded `assumption`; the card shipped the arm `off`; Jordan's direction (the B12c premise check: `off` let a harbour with nobody at it yield in full) ships it `on`, the control `off` stays swept]
    labour_mode="on",                 # `H-551`, swept on (SHIPPED) / off (the control: yield as before the hands counted) / on with every `site_crew` 0
    # B12b.08 (`16_PESSIMIST_WR_A_the_road_is_drawn` edit 1). WHETHER A JOURNEY THAT CROSSES A BORDER TAKES ONE DRAW ON HOW THE TRAVELLER ARRIVES: `off` (SHIPPED, the control)
    # draws nothing and every hash is what it was; `on` is the arm B12b.09 to .11 build behind (`world_q.road_input`, `_relocate`'s legs, the travel pass); B12b.12 calibrates the three
    # numbers below and flips it. A value but `off` and `on` is refused where shipped and where swept (`CLOSED_ARMS`).
    # [ASSUMPTION; medium; Jordan to correct; revert: `off`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-541 -- `site: Fixtures road_hazard`, graded `assumption`; the source ships the arm off and swept off / on]
    road_hazard="off",                # `H-541`, swept off (control, SHIPPED) / on
    # THE DIFFICULTY OF A ROAD BEFORE ITS HOSTILE TERMS: a level of `rosters.yaml: difficulty_levels`, sized by `difficulty_ob` (A-5/A-6/A-7's joint calibration, not 2). Read by `road_input` only with
    # `road_hazard` on. `routine` is a placeholder until B12b.12 calibrates it.
    # [ASSUMPTION; medium; Jordan to correct; revert: `road_hazard = off`] [CALIBRATE: the road's level, joint with `road_step_ob` and the pool, B12b.12]
    # [JUSTIFIED: engine/season/hole_register.yaml H-542 -- `site: Fixtures road_base`, graded `assumption`; the source names a level and no document sizes it]
    road_base="routine",              # `H-542`, swept routine (placeholder, SHIPPED) / plain / demanding
    # THE OBSTACLE ONE HOSTILE TERM ADDS TO THE ROAD (a crossed border, a crossed territory whose season draw landed Failure, a crossed territory where a field was fought this tick or the last): a
    # declared float (A-29). Read by `road_input` only with `road_hazard` on; 1 is a placeholder until B12b.12 calibrates it.
    # [ASSUMPTION; medium; Jordan to correct; revert: `road_hazard = off`] [CALIBRATE: the step, joint with `road_base` and the pool, B12b.12]
    # [JUSTIFIED: engine/season/hole_register.yaml H-543 -- `site: Fixtures road_step_ob`, graded `assumption`; the source names the term and no document sizes it]
    road_step_ob=1,                   # `H-543`, swept 0.5 / 1 (placeholder, SHIPPED) / 2
    # THE BODY A ROAD TAKES OFF A TRAVELLER THE DRAW LANDS ON: one body band is 300 wide at `band_floors.body`, so 100 is a third of a band, as `body_step` is a tenth of the scale.
    # Read by the travel pass (B12b.11) only with `road_hazard` on.
    # [ASSUMPTION; medium; Jordan to correct; revert: `road_hazard = off`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-544 -- `site: Fixtures road_step`, graded `assumption`; the source gives 100, a third of one body band]
    road_step=100,                    # `H-544`, swept 50 / 100 (the source's, SHIPPED) / 150
    # v12 B21d.02 (CR-89 commit (1)): THE CLOCKS' BANDS, one threshold each, named by `rosters.yaml: tables.clocks` (a band's `at`) and checked against
    # its clock's range by `rosters.check_clock_bands` from `load()` below. A clock at or above a band is IN it; nothing reads a band at B21d.02 (the
    # triggers are B21d.06's, each shipped off), so these move no run. The archived values, `[ASSUMPTION; medium; Jordan to correct]`.
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived Church Influence band (ci_political_v30.md §2.1, CI 40 Church Assertive), injected and swept with the clock rows]
    ci_assertive=40,                  # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (ci_political_v30.md §2.1, CI 55 Institutional Reach)]
    ci_reach=55,                      # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (victory_v30.md:678 / ci_political_v30.md §2.1, Mass Seizure available from CI 60)]
    ci_mass_seizure=60,               # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (ci_political_v30.md §2.1, CI 65 Church Dominant)]
    ci_dominant=65,                   # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (ci_political_v30.md §2.1, CI 80 Church Ascendant)]
    ci_ascendant=80,                  # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived Turmoil band (peninsular_strain_v30.md §4.3, Strain 3 Tension)]
    turmoil_tension=3,                # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (peninsular_strain_v30.md §4.3, Strain 7 Crisis)]
    turmoil_crisis=7,                 # `H-633`
    # [JUSTIFIED: engine/season/hole_register.yaml H-633 -- the archived band (peninsular_strain_v30.md §4.3, Strain 9 Collapse)]
    turmoil_collapse=9,               # `H-633`
    # v12 B21d.03 (CR-89 commit (2); ED-IN-0341): THE BREAKING POINT'S COUNT -- a person believes the realm's order broken when his believed Turmoil is
    # at or above `turmoil_crisis` and at least `breakdown_sittings` of the last `breakdown_window` sittings he knows of disposed of nothing
    # (`queries/person_q.py::believed_breakdown`). Nothing reads it at B21d.03 (B21d.06's trigger, shipped off, is the first), so these move no run.
    # [ASSUMPTION; medium; Jordan to correct; revert: Turmoil alone]
    # [JUSTIFIED: engine/season/hole_register.yaml H-634 -- the source's "2 of the last 3" (CR-89), injected and swept]
    breakdown_sittings=2,             # `H-634`, swept 1 / 2 (the source's, SHIPPED) / 3
    # [JUSTIFIED: engine/season/hole_register.yaml H-634 -- the source's window, "the last 3" (CR-89)]
    breakdown_window=3,               # `H-634`
    # v12 B21d.05 (CR-88; ED-IN-0335, ED-IN-0347; `proposals/v12_B21d_duty_of_office.md` §2, §4, §6): THE DUTY OF OFFICE. `betrayal_band`: a holder of
    # a seat of faction F forms no opponent-rule verb on a man his own ledger names on a seat of F unless `person_q.grievance_against(p, him).total`
    # exceeds it (`decision/options.py::betrayal_band`, refused below 2.0, the most a build-time grudge and a rival creed can read). `None` is the
    # CONTROL and the REVERT (the decline off); `+inf` is the decline at its tightest, a falsifier arm. `duty_weight`: what holding the office
    # adds on his faction's goal's own question (`decision/choose.py::duty_term`, the `aim` dot at this weight) and the share of it an office's
    # rank prices `accept` by; refused below 0. `0` is the CONTROL and the REVERT. Shipped by the design's reading rule (§8).
    # [ASSUMPTION; medium; Jordan to correct; revert: betrayal_band None, duty_weight 0.0]
    # [JUSTIFIED: engine/season/hole_register.yaml H-635 -- the floor of the band, 2.0, is the design's ("more than his build-time state can carry"); injected and swept None / 2.0 / 3.0 / +inf]
    betrayal_band=2.0,                # `H-635`, swept None (control, revert) / 2.0 (the floor, SHIPPED) / 3.0 / +inf (total)
    # [JUSTIFIED: engine/season/hole_register.yaml H-635 -- the weight of the office's binding; no document gives one, so it is injected and swept 0 / 0.5 / 1.0 / 2.0, aim_gain's points]
    duty_weight=1.0,                  # `H-635`, swept 0 (control, revert) / 0.5 / 1.0 (SHIPPED) / 2.0
    # v14 B51.08 (R-4; ED-IN-0408 overwriting ED-IN-0322's stored-confidence reading): A GRIEVANCE FADES THROUGH THE ONE OWNER OF FADING. On, the deed half of
    # `person_q.grievance_against` (`_deed_grievance`, so `holds_dispute` and the betrayal band's reading) weighs each claim at `state/ledgers.py::present_confidence` (the
    # deposit less `claim_decay_per_season` per season elapsed) and `person_q.belief_contradicts` drops a claim faded to 0, so an unrepeated wrong falls and
    # nothing ratchets; the rate is `H-40`'s, none is added. `False` is the CONTROL and the REVERT (every claim read as deposited). SHIPS `True` on the
    # v16 R01.motion card's "built on".
    # [ASSUMPTION; medium; Jordan to correct; shipped `True`; revert: `False`, the control.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-40 -- the fade rate it reads is `claim_decay_per_season`, H-40's; this switch only routes the grievance readers through it]
    grievance_fades=True,             # `H-40`, swept False (control; revert) / True (SHIPPED, B51.08)
    # v14 B51.04 (J-4, J-5; R-1, R-3, R-24): A PERSON'S OWN GRIEVANCE IS AN OCCASION. A holder his own ledger names over where he stands (`world_q.aggrieved_at`) is put
    # before him as a matter to petition (`Complaint`, the class `petition` forms on; `rosters.yaml: occasion_answers.aggrieved`) once the wrongs his own ledger attributes to
    # that holder (`person_q.grievance_against(...).deeds`, read faded when `grievance_fades` is on) reach this bar, in stance steps; for a holder whose faction he shares by seat the
    # bar is `betrayal_band`'s. `None` is the CONTROL and the REVERT (no one is aggrieved, the occasion is empty); it opens a question and decides nothing (T-b).
    # SHIPS 1.0 on the v16 R01.motion card's "built on", the unit a deed's step is read on (`MEMBER_BAND`'s), above which the wrong is one the person holds more than a grudge of.
    # [ASSUMPTION; medium; Jordan to correct; shipped 1.0; revert: `None`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1141 -- the bar on a grievance, drafted 1.0 (one stance step of wrongs); injected and swept None (control, revert) / 1.0 (SHIPPED) / 2.0]
    aggrieved_threshold=1.0,          # `H-1141`, swept None (control; revert) / 1.0 (SHIPPED, B51.04) / 2.0
    # v14 B51.12 (R-23 part 3): WHETHER A STRIFE OPENER IS KNOWN IN THE SETTLEMENT WHERE IT HAPPENED. `True` gives the kinds of `rosters.yaml: strife_kinds.opens` the reach
    # `witness_channels.event_reach: from_strife` names (`settlement`), through the `reach` channel (`epistemic._reach_of`), so the residents hold a claim of a refusal, a damaged site, an
    # arrest; `False` is the CONTROL and the REVERT, those kinds known by presence and telling alone. A switch, not a number. SHIPS ON on the v16 R01.motion card's "built on".
    # [ASSUMPTION; medium; Jordan to correct; shipped True; revert: `False`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1143 -- a reach, shipped on; a switch, not a number, swept False (control, revert) / True (SHIPPED)]
    strife_reach=True,                # `H-1143`, swept False (control; revert) / True (SHIPPED, B51.12)
    # v16 B38.83 (`U5d_SE` edit 2; A-56): WHETHER A COHORT FORMS ONLY THE HEAVY MOVES. `True`: an actor for whom `Person.is_cohort` holds is offered only the verbs of
    # `rosters.yaml: cohort_moves` (`decision/options.py::_opening_set`, the one formation site); `False` is the CONTROL and the REVERT: a cohort is offered the whole table, as before.
    # A switch, not a number. B38.88 flipped it: SHIPPED True, its own declared hash mover (every seeded realm run); the sweep's False is the control.
    # [ASSUMPTION; medium; Jordan to correct; shipped False at B38.83, flipped True at B38.88; revert: `False`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1145 -- a formation restriction on cohorts; two defensible games (a cohort forging a document or not), so it is injected and swept False (control, revert) / True]
    cohort_moves_on=True,             # `H-1145`, swept False (control; revert) / True (SHIPPED, B38.88's flip)
    # v12 B21d.06 (CR-89 commit (3); A-47, A-103; ED-IN-0343, ED-IN-0345): EACH CLOCK BAND'S TRIGGER, ONE SWITCH EACH, ALL SHIPPED OFF. A switch off reads
    # nothing and moves nothing (every hash is what it was); on, the band it names is read off the PERSON'S OWN BELIEVED clock (`person_q.believed_clock`),
    # never the true one, through a term that already exists. The bands' thresholds are B21d.02's fixtures above (`ci_*`, `turmoil_*`, H-633). "The Church"
    # is the one faction the `church_influence` row's feeders name (`data/rosters.py::church_faction`), never a name in code. Each flip is its own commit
    # on CR-90's reading (B21d.07 to B21d.09; the four CI bands are B98's). [ASSUMPTION; medium; Jordan to correct; revert: each switch False]
    #   `ci_pursuit_gain_on`        CI >= assertive: a Church member's `seize`, `establish`, `open_case` gain, in the `pursuit` term, the row read as aligned one step on every axis he weighs (`decision/choose.py::band_pursuit_gain`).
    #   `ci_mu_shift_on`            CI >= reach: the Church side of a social roll against a non-Church party takes one named level (`advantage_sources: church_reach`, a mu-shift; never an Ob term).
    #   `ci_theocratic_occasion_on` CI >= mass_seizure: the Church head's next question carries the sovereign's creed (`declare`'s referent); he decides.
    #   `ci_church_decline_on`      CI >= dominant, >= ascendant: a non-Church man's opponent-rule verb on a Church officer his ledger names loses one valence step per band (`stance`).
    #   `turmoil_violence_relief_on` Turmoil >= tension: on a violent row the restraint of regard (a NEGATIVE stance term) is relieved by one share per Turmoil band of the row's bands (CR-87's cost).
    #   `turmoil_vassal_war_on`     believed breakdown (Turmoil >= crisis and failed sittings): a vassal head's next question carries the sovereign's creed, no claim needed.
    #   `nation_functions_on`       every head seat carries the `goals.yaml` row `nation_functions` (seeded at build only while on: `data/goals.py::switched`), its question raised at Turmoil >= tension.
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- a band's trigger, shipped off (CR-89 commit (3): "each shipped off"); a switch, not a number, swept False (SHIPPED, the control) / True]
    ci_pursuit_gain_on=False,         # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- CI >= reach's mu-shift, shipped off; swept False (SHIPPED) / True]
    ci_mu_shift_on=False,             # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- CI >= mass seizure's occasion (CR-91 (5)), shipped off; swept False (SHIPPED) / True]
    ci_theocratic_occasion_on=False,  # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- CI >= dominant / ascendant's decline weight, shipped off; swept False (SHIPPED) / True]
    ci_church_decline_on=False,       # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- Turmoil >= tension's relief of CR-87's violence cost, shipped off; swept False (SHIPPED) / True]
    turmoil_violence_relief_on=False, # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- Turmoil >= crisis with breakdown's occasion (CR-91 (4)), shipped off; swept False (SHIPPED) / True]
    turmoil_vassal_war_on=False,      # `H-636`, swept False (control, SHIPPED) / True
    # [JUSTIFIED: engine/season/hole_register.yaml H-636 -- the head seats' `nation_functions` goal row, shipped off (CR-89: "revert: no row"); swept False (SHIPPED) / True]
    nation_functions_on=False,        # `H-636`, swept False (control, SHIPPED) / True
    # v12 B37.13 (`22_HAPPENINGS_C` edit 5; A-16). HOW HOSTILE A MAN WITH A REASON MUST BE BEFORE HE MAY TRY TO KILL OF HIS OWN MOTIVE: the `enmity` context
    # (`decision/options.py::_enmity_context`) holds only where his rows against the subject (`person_q.held_against`), read as a share of `STANCE_MAX` clamped at -1,
    # are at or below this. `-2.0` is THE CONTROL (the revert): below the clamp, so no stance reaches it and the context never holds; `0` admits every hostile stance.
    # B98.50 SHIPS -0.08, read off the realm's own shares (the hostile `held_against` shares at build over seeds 0-7: -0.2, -0.16, -0.12, -0.08, -0.04, 0; no
    # person holds a dispute at build, so the list is every hostile pair's): the most hostile of them at which the shipped realm, seeds 0-7, two seasons, forms
    # `fight` under `enmity` more than zero and fewer than one time per seed-season (count [1,0,0,0,0,0,0,0]; -0.12 and below form none) and no seat-holder dies in season 0.
    # [ASSUMPTION; medium; Jordan to correct; revert: -2.0]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1321 -- site: Fixtures enmity_floor, graded `assumption`; no document gives the threshold, so it is read off the realm's own shares inside the band (B98.50)]
    enmity_floor=-0.08,               # `H-1321`, swept -2 (control: unreachable) / -0.12 (forms none: the band's lower bound fails) / -0.08 (SHIPPED) / 0 (every hostile stance)
    # v12 B37.13 (`22_HAPPENINGS_C` edit 5). HOW HARD IT IS TO GET PAST A PLACE'S GUARD TO A MAN THERE: a member of `rosters.yaml: difficulty_levels`, sized by
    # `difficulty_ob`, the level of the access draw B37.14 lands (`22_HAPPENINGS_C` "Getting to him is a draw"); nothing reads it before B37.14.
    # [ASSUMPTION; medium; Jordan to correct; revert: `routine`]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1322 -- site: Fixtures guard_ob, graded `assumption`; the source names `routine` and no document derives it, so it is injected and swept over the four levels]
    guard_ob="routine",               # `H-1322`, swept plain / routine (SHIPPED) / demanding / hard
    # v12 B37.15 (`UPR` §6 edit 3; D-41 B, after A-16). THE OPENER'S EDGE IN AN ATTACK HIS TARGET DID NOT EXPECT: a named level of `sigma_leverage.LEVEL_SIGMA`
    # that `seam/wrappers/combat.py::combat_input` carries as `PersonalCombatInput.opener_edge` where `decision/options.py::expected_by` is false, and the
    # combat module adds to the opener's net sigma on his first exchange of the fight's first round. `None` is THE CONTROL (the revert): no edge, nothing
    # read. B98.51 SHIPS `moderate` (the source's reading arm), now that an own-motive attack has a context (`enmity`, B98.50's floor): at module scale
    # (`opener_edge_probe.py`, 6,000 fights per arm) the opener is felled 0.3160 against the mirror control's 0.3457, below it by more than the interval.
    # [ASSUMPTION; medium; Jordan to correct; revert: None]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1323 -- site: Fixtures surprise_level, graded `assumption`; no document sizes the edge, so it is swept None / minor / moderate and the source's reading arm ships (B98.51)]
    surprise_level="moderate",        # `H-1323`, swept None (control) / minor / moderate (SHIPPED, B98.51)
    # B51.01 (v16 R01.motion, R-5, R-26). THE CONSTITUTION IN FORCE WHEN THE REALM'S HEAD SEAT IS VACANT, a key of `arrangements.yaml: context.constitutions` (a closed arm, `CONSTITUTION_ARMS`).
    # `world_q.constitution_in_force` reads the faction of the head seat's holder; with no holder it reads this, and only then. A shipped realm's head seat never changes hands, so it reads `crown`.
    # [ASSUMPTION; medium; Jordan to correct; revert: none needed, it is the reading a vacant seat had before the key existed]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1146 -- site: Fixtures default_constitution; R-26 gives the third branch and no value, `crown` is the one row every realm has, swept crown (SHIPPED) / theocracy / commune]
    default_constitution="crown",     # `H-1146`, swept crown (SHIPPED) / theocracy / commune
    # B51.06 (v16 R01.motion, J-3, R-8). WHETHER A COURT READS THE ERA'S STANDING CONDITIONS. `True`: `seam/wrappers/sigma.py::proceeding_input` reads the `context.strife` row `world_q.strife_in_force` names for the
    # open era (`arrangements.yaml: context.strife_of`), so a proceeding in a realm at war runs the `war` row's turns, unrest and gravity; `False` is the CONTROL and the REVERT: every proceeding reads `peace`, as before the key.
    # A switch, not a number. SHIPS ON on the v16 R01.motion card's "built on" (ED-IN-0408's J-3): a realm with a war standing moves play here, a declared mover.
    # [ASSUMPTION; medium; Jordan to correct; shipped True; revert: `False`.]
    # [JUSTIFIED: engine/season/hole_register.yaml H-1148 -- a read of the era's conditions by the court, shipped on; a switch, not a number, swept False (control, revert) / True (SHIPPED)]
    court_reads_strife=True,          # `H-1148`, swept False (control; revert) / True (SHIPPED, B51.06)
    # v16 B38.84 (B38.51 §1, ruling 3's default). WHAT THE WALLS OF A PLACE WEIGH AGAINST A RIOT IN IT, in obstacle: the term `garrison` is `garrison_step x world_q.fortification_of` of the
    # subject rung (in [0, 1]; `sigma.py::_garrison_term`, read for the row offered to `Restive`). DRAFTED AT 1.0, NOT SHIPPED AT 0 (CLAUDE.md §0.2: nothing ships inert): a fully walled
    # place adds one unit of obstacle, an unwalled one none. [ASSUMPTION; medium; CALIBRATE; Jordan to correct; revert: 0, which unlists the term]
    garrison_step=1.0,                # [JUSTIFIED: hole_register.yaml H-1150, B38.84 -- the design drafts 1.0 and no document derives it; swept 0 (control, revert) / 0.5 / 1 (SHIPPED)]
    # v14 B51.11 (J-4; R-15, R-16; ED-IN-0408, `holonic` §22.4 clause 4): THE GATHERING. Of the persons standing under one seat's purview, those whose OWN ledger holds its holder past
    # `gathering_join` (`person_q.aggrieved_toward`, B51.04's predicate) are counted by weight (`world_q.aggrieved_share`); when the counted weigh at least `gathering_band` of all under the seat
    # and number at least `gathering_floor` distinct persons, each of them, and nobody else, is asked: the holder as a matter to petition and the place to rise at (`occasion_answers.gathering`).
    # `gathering_band` `None` is the CONTROL and the REVERT (no share is read; the join and the floor are read only when the band is set). SHIPS ON at R-16's ruled 1/3, 0.5 and 3
    # (`10_design_ruled_part3.md`, ED-WR-0024; Jordan's delegated ruling, 2026-12-16: `None` is the revert value, not ruled content). [ASSUMPTION; medium; Jordan to correct; revert: `gathering_band=None`.]
    # MEASURED ON at seeds 0 to 2, two seasons, PYTHONHASHSEED=0: 0 stamps at each, the seed-0 hash equal to the control's; nobody under any seat holds a deed past the join (`deeds>0` 0). P8 (plan 1.2 pt 4) deletes it.
    gathering_band=1 / 3,             # [JUSTIFIED: hole_register.yaml H-1151, B51.11 -- a third of the weight under the seat, the design's draft; no document derives it; swept None (control, revert) / 1/3 (SHIPPED, R-16) / 1/2]
    gathering_join=0.5,               # [JUSTIFIED: hole_register.yaml H-1152, B51.11 (read only while `gathering_band` is set) -- half a deed step, below the 1.0 a petition needs (H-1141): a man joins a gathering on less than he files on; swept 0.25 / 0.5 (SHIPPED) / 1.0]
    gathering_floor=3,                # [JUSTIFIED: hole_register.yaml H-1153, B51.11 (read only while `gathering_band` is set) -- three distinct ledgers, so one heavy cohort alone is no gathering; the design's draft; swept 2 / 3 (SHIPPED) / 5]
    # v14 B51.15 (R-15b; ED-WR-0024 rule 4): THE HOLDER'S DEFIANCE. A holder whose OWN ledger, within `estimate_window_seasons`, names at least the floor of distinct persons refusing an order or
    # rising under a seat he holds (`world_q.defiance_known`) carries the occasion `defiance` (`rosters.yaml: occasion_answers.defiance`). SET, it reads `gathering_floor` (3): one value serves
    # both sides, one ladder for one quantity, so a sweep of `gathering_floor` moves both. `None` is the CONTROL and the REVERT: no defiance occasion. A switch onto a shared value, not a number.
    # [ASSUMPTION; medium; Jordan to correct; revert: `defiance_floor=None`.]
    defiance_floor=True,              # [JUSTIFIED: hole_register.yaml H-1701, B51.15 -- the floor is `gathering_floor`'s (H-1153), one value for both sides; swept None (control, revert) / True (SHIPPED, reads 3)]
)


#: `Fixtures evidence_from`'s two arms, the control first (the loader's refusal reads it; `sigma.py::_filed_case` reads the setting).
EVIDENCE_ARMS = ("ledger", "case_file")
_, CASE_FILE_ARM = EVIDENCE_ARMS      # the arm a reader names, so it spells no literal (the unpacking refuses a third)
#: The fixtures whose value is a closed arm set, refused where it is shipped (`load`) and where it is swept (`Fixtures.sweep`). The readers name the arm by this tuple's member (`sigma.py::_filed_case`, `_exhibits_of`), never by a literal.
#: B12b.02: `route_pricing`'s two arms, the control first (`off` prices no journey; `on` reads `world_q.route`).
ROUTE_PRICING_ARMS = ("off", "on")
_, ROUTE_PRICING_ON = ROUTE_PRICING_ARMS
#: B12b.08: `road_hazard`'s two arms, the control first (`off` draws no journey; `on` is the road's draw, B12b.09 to .12).
ROAD_HAZARD_ARMS = ("off", "on")
_, ROAD_HAZARD_ON = ROAD_HAZARD_ARMS
#: B12b.35: `hunger_loss`'s two arms, the control first (`per_cohort` is the body step times the units short, however heavy the cohort; `per_head` divides it by the eater's weight, `modules/settlements/subsist.py`).
HUNGER_LOSS_ARMS = ("per_cohort", "per_head")
#: B25.06: `utter_content`'s two arms, the control first (`off` mints the defaults; `on` mints the act's `said` in its `mood`, `loop/effects_information.py::_eff_utter`).
UTTER_CONTENT_ARMS = ("off", "on")
UTTER_CONTENT_OFF, UTTER_CONTENT_ON = UTTER_CONTENT_ARMS
#: B12c.02: `labour_mode`'s two arms, the control first (`off` yields as before; `on` is the hands' ratio, `world_q.labour_ratios`).
LABOUR_ARMS = ("off", "on")
LABOUR_OFF, _ = LABOUR_ARMS
#: B51.01: `default_constitution`'s arms are the keys of `arrangements.yaml: context.constitutions`, read from the loaded table (one owner), the control (`crown`) first.
CONSTITUTION_ARMS = tuple(CONTEXT["constitutions"])
#: B23.05: `entry_draw`'s two arms, the control first (`off` reads every unopposed entry as aggression; `on` draws, `world_q.entry_ending`).
ENTRY_DRAW_ARMS = ("off", "on")
ENTRY_DRAW_ON = ENTRY_DRAW_ARMS[1]
#: B23.05 (A-76 (B)): `parliament_reading`'s two arms, the shipped first (`bench` any working realm bench; `body` the Court Parliament's, H-90, unbuilt).
PARLIAMENT_READINGS = ("bench", "body")
#: B22.17: `training_mode`'s two arms, the control first (`uniform` plants no training Site; `ground` is `rosters.yaml: training_endowment`'s table).
TRAINING_ARMS = ("uniform", "ground")
#: B22.23: `armies_at_build`'s three arms, the control first (`off` holds no army; `empty` mints each faction's army empty; `mustered`, shipped from B22.33, is `army_presets.install`'s whole preset army).
ARMIES_AT_BUILD_ARMS = ("off", "empty", "mustered")
CLOSED_ARMS = {"default_constitution": CONSTITUTION_ARMS, "evidence_from": EVIDENCE_ARMS, "route_pricing": ROUTE_PRICING_ARMS, "road_hazard": ROAD_HAZARD_ARMS, "hunger_loss": HUNGER_LOSS_ARMS, "labour_mode": LABOUR_ARMS, "utter_content": UTTER_CONTENT_ARMS,
               "entry_draw": ENTRY_DRAW_ARMS, "parliament_reading": PARLIAMENT_READINGS, "training_mode": TRAINING_ARMS, "armies_at_build": ARMIES_AT_BUILD_ARMS}
#: B12b.44 (CR-22, `H-11`): `subsistence_weight`'s x1 arm, THE CONTROL, as `DIFFICULTY_OB_CONTROL` is `H-424`'s. The shipped x5 is `rosters.yaml`'s row;
#: a test whose scenario is sized at grain 2, salt 1 plants this through `DEFAULT_FIXTURES.sweep("subsistence_weight", SUBSISTENCE_X1)`.
SUBSISTENCE_X1 = {"grain": 2, "salt": 1}

#: `H-424`'s two arms by name, the shipped one first: `calibrated` is `DEFAULT_FIXTURES`' own table (one copy), `control` is `DIFFICULTY_OB_CONTROL`.
DIFFICULTY_OB_ARMS = {"calibrated": DEFAULT_FIXTURES.get("difficulty_ob"), "control": DIFFICULTY_OB_CONTROL}

#: B12b.47 (`H-241`, IN-52's flip): THE SHIPPED REALM'S FIXTURES, named once. `DEFAULT_FIXTURES` keeps `field_provisioning` False (every hand-built,
#: test and case world reads the control); the uncapped `boot/realm.py::build_realm` reads this. Named here (after `CLOSED_ARMS`, which `sweep` reads)
#: so that a reader of a shipped-realm snapshot (`state/world.py::decode`, whose default stays `DEFAULT_FIXTURES`) can hand the fixtures the snapshot
#: was encoded under. B22.36 (`H-241`, f5 D-19): THE LEVY DECIDES A FIELD'S SIZE AGAIN -- the one override is set to the class default, False, because at True a fought field's
#: size was each side's own treasury over the ration (8 v 8 at every weight) and the King fielded 0. [ASSUMPTION; Jordan to correct; revert: `REALM_SWEEP = ("field_provisioning", True)`]
REALM_SWEEP = ("field_provisioning", False)    # the one override the shipped realm makes of the default (`build_realm` applies it to the module's `DEFAULT_FIXTURES` at call time, so a test that patches that name still steers the build)
REALM_FIXTURES = DEFAULT_FIXTURES.sweep(*REALM_SWEEP)
#: the hand-built tests' control arm as a Fixtures value (`DEFAULT_FIXTURES` at the x1 per-head weights): one sweep, not one per test file.
X1_FIXTURES = DEFAULT_FIXTURES.sweep("subsistence_weight", SUBSISTENCE_X1)


def check_season_weather(draw_table, spells) -> None:
    """B12b.03 (D-U1-10, R-27): a NON-EMPTY `season_factor_draw` holds one entry per season of the year (`rosters.yaml: seasons_of_year`, the year's one
    owner), and a non-empty `season_spell_draw` needs that table (a spell needs a year to last) and holds numbers (a `bool` is none). Called at load for
    the shipped fixtures and by `world_q.season_factor_of` for a swept one, so a planted arm is refused where it is read."""
    from .rosters import SEASONS_OF_YEAR
    if draw_table and len(draw_table) != len(SEASONS_OF_YEAR):
        raise Unspecified(f"`season_factor_draw` declares {len(draw_table)} seasons but the year "
                          f"(`rosters.yaml: seasons_of_year`) is {len(SEASONS_OF_YEAR)}", "H-26",
                          needs="one entry per season of the year, in order, or `()` for the control",
                          law="IN-21 / ED-IN-0332: the year is the roster's length, and the table is read at `tick % len(year)`")
    if spells and not draw_table:
        raise Unspecified("`season_spell_draw` is declared and `season_factor_draw` is `()`", "H-26 / R-27",
                          needs="a season table to hold the spell, or `()` for the spell",
                          law="09_WR_B_weather edit 1 -- a spell needs a year to last, and only the season's draw reads one")
    if any(isinstance(t, bool) or not isinstance(t, (int, float)) for t in spells or ()):
        raise Unspecified(f"`season_spell_draw` is {tuple(spells)!r}", "H-26 / R-27",
                          needs="numbers, the obstacle terms the spell draw picks from", law="R-27 -- the spell is an obstacle term added to the season's hardship")
    

def load() -> None:
    """`data.load_all()`'s hook: refuse a `tables.capability_uses` row naming a Fixture this registry does not register.
    It lives here and not in `rosters.py` because this module imports `rosters` (the other way would close an import cycle)."""
    from .rosters import check_capability_fixtures, check_clock_bands
    check_capability_fixtures(dict(DEFAULT_FIXTURES._v))
    check_clock_bands(dict(DEFAULT_FIXTURES._v))
    arm, obstacle = DEFAULT_FIXTURES.get("crisis_arm"), DEFAULT_FIXTURES.get("crisis_obstacle")
    if arm not in CRISIS_ARMS or (obstacle is not None and obstacle not in DIFFICULTY_LEVELS):
        raise Forbidden(f"`Fixtures crisis_arm` is {arm!r} and `crisis_obstacle` is {obstacle!r}", "data/fixtures.py",
                        needs=f"an arm of `rosters.yaml: crisis_arms` {sorted(CRISIS_ARMS)} and an obstacle that is None or a level of `difficulty_levels` {list(DIFFICULTY_LEVELS)}",
                        law="B10.13 (H-472, H-473) -- the arm is a closed set and the obstacle is a level the ladder names, never a number made up here")
    from engine.substrate import composition
    unknown = [r for r in DEFAULT_FIXTURES.get("npc_decider_roles") if r not in composition.ROLES]
    if unknown:
        raise Forbidden(f"`Fixtures npc_decider_roles` names {unknown}, which `references/module_contracts.yaml: composition_roles` does not register", "data/fixtures.py",
                        needs=f"roles of the composition registry {sorted(composition.ROLES)}",
                        law="B10.57 -- a role no wrapper carries is a setting read by nothing, and the decider would never be passed")
    check_season_weather(DEFAULT_FIXTURES.get("season_factor_draw"), DEFAULT_FIXTURES.get("season_spell_draw"))
    unit = DEFAULT_FIXTURES.get("leg_unit")
    if isinstance(unit, bool) or not isinstance(unit, (int, float)) or not unit > 0:
        raise Forbidden(f"`Fixtures leg_unit` is {unit!r}", "data/fixtures.py", needs="a positive number of route cost per scene point",
                        law="B12b.02 (CP-T10-01) -- leg points are `ceil(cost / leg_unit)`; a unit of zero or less prices every journey at nothing or refuses it mid-season")
    for name, arms in CLOSED_ARMS.items():
        if DEFAULT_FIXTURES.get(name) not in arms:
            raise Forbidden(f"`Fixtures {name}` is {DEFAULT_FIXTURES.get(name)!r}", "data/fixtures.py", needs=f"one of {list(arms)}",
                            law="a closed arm: an unknown name would read the control silently (B24.21 for the ledger arms; B12b.04, .08, .35 for route_pricing, road_hazard, hunger_loss)")
    levels, sized = DIFFICULTY_LEVELS, tuple(DEFAULT_FIXTURES.get("difficulty_ob"))
    if sized != levels:
        raise Forbidden(f"`Fixtures difficulty_ob` sizes {list(sized)}, and `rosters.yaml: difficulty_levels` names {list(levels)}", "data/fixtures.py",
                        needs="one size per difficulty level, in the roster's order",
                        law="B05.14 -- a level with no size is read by nothing, a size for no level is read by nothing; the roster is the closed set")
    for arm, arm_sizes in DIFFICULTY_OB_ARMS.items():
        if tuple(arm_sizes) != levels:
            raise Forbidden(f"`DIFFICULTY_OB_ARMS[{arm!r}]` sizes {list(arm_sizes)}, and `rosters.yaml: difficulty_levels` names {list(levels)}", "data/fixtures.py",
                            needs="one size per difficulty level, in the roster's order, in every arm",
                            law="T13 edit 1 -- the arms are one table at two sizes; an arm that skips a level answers for it with a KeyError mid-season")
    if DEFAULT_FIXTURES.get("notice_ob") not in DIFFICULTY_LEVELS:
        raise Forbidden(f"`Fixtures notice_ob` is {DEFAULT_FIXTURES.get('notice_ob')!r}", "data/fixtures.py",
                        needs=f"a level of `difficulty_levels` {list(DIFFICULTY_LEVELS)}",
                        law="B11.66 (H-496) -- the notice obstacle is a level the ladder names, sized by `difficulty_ob`, never a number made up here")
    if DEFAULT_FIXTURES.get("guard_ob") not in DIFFICULTY_LEVELS:
        raise Forbidden(f"`Fixtures guard_ob` is {DEFAULT_FIXTURES.get('guard_ob')!r}", "data/fixtures.py",
                        needs=f"a level of `difficulty_levels` {list(DIFFICULTY_LEVELS)}",
                        law="B37.14 (H-1322) -- the access draw's obstacle is a level the ladder names, sized by `difficulty_ob`, never a number made up here")
    if DEFAULT_FIXTURES.get("surprise_level") is not None and DEFAULT_FIXTURES.get("surprise_level") not in LEVEL_SIGMA:
        raise Forbidden(f"`Fixtures surprise_level` is {DEFAULT_FIXTURES.get('surprise_level')!r}", "data/fixtures.py",
                        needs=f"None or a level of `sigma_leverage.LEVEL_SIGMA` {list(LEVEL_SIGMA)}",
                        law="B37.15 (H-1323) -- the opener's edge is a level the one level table names, never a sigma made up here")
    road_ob, road_fall = DEFAULT_FIXTURES.get("road_step_ob"), DEFAULT_FIXTURES.get("road_step")
    if (DEFAULT_FIXTURES.get("road_base") not in DIFFICULTY_LEVELS or isinstance(road_ob, bool) or not isinstance(road_ob, (int, float)) or road_ob < 0
            or isinstance(road_fall, bool) or not isinstance(road_fall, int) or road_fall <= 0):
        raise Forbidden(f"`Fixtures road_base` is {DEFAULT_FIXTURES.get('road_base')!r}, `road_step_ob` {road_ob!r}, `road_step` {road_fall!r}", "data/fixtures.py",
                        needs=f"a level of `difficulty_levels` {list(DIFFICULTY_LEVELS)}, a number of obstacle that is not negative, and a body fall that is a positive whole number",
                        law="B12b.08 (`16_PESSIMIST_WR_A` edit 1) -- the road's difficulty is a level the ladder names (A-29: the step a declared float), never a number made up here")
    kinds, stakes = set(roster("tenure_kinds")), set(DEFAULT_FIXTURES.get("stakes_ob"))
    verbs = stakes - kinds                 # B12c.13: a size keyed by a VERB that weighs a store taken (`requisition`), held to the `graded_tasks` roster
    if stakes - verbs != kinds or not verbs <= set(roster_map("graded_tasks", "values")):
        raise Forbidden(f"`Fixtures stakes_ob` sizes {sorted(stakes)}, and `rosters.yaml: tenure_kinds` names {sorted(kinds)}", "data/fixtures.py",
                        needs="one size per Tenure kind, and beside them a size per `graded_tasks` verb that weighs what it takes",
                        law="T13 T4 -- stakes are keyed by Tenure kind; a kind with no size is read by nothing, a size for no kind is read by nothing (B12c.13: or for a verb that is no task)")
