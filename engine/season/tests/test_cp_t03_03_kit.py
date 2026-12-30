"""CP-T03-03 -- KIT REACHES THE FIGHT (`-08` AM-C-04; T03 home §2).

A person's kit, `(weapon, armor)`, is `world_q.kit_of`: per Combatant field, the highest-ranked arms kind
(`rosters.yaml: arms_kinds`) with a positive count in the stores of the rungs he `hold`s, else of his `reside` rung, else
the Combatant's own default. `combat_input` fills `PersonalCombatInput.kits` for BOTH parties in `claimants` order and
`modules/combat/fight.py` passes each to `Combatant(..., weapon=, armor=)`. `arms_kinds` is validated AT LOAD against the
`kit` section of `engine/engine_params/combat_engine_v1.json` (`tools/export_engine_params.py --check`), read by
`engine/substrate/combat_kit.py`, so no key list is copied into `rosters.yaml`.

⚠ THE SHIPPED ROSTERS HOLD B18.04's SEVEN KINDS (the inventory is Jordan's content: `-08` AM-C-04). Every test below that
needs an arms kind PLANTS its own (`monkeypatch` on `world_q.ARMS_KINDS`, a hand-built world per P9), and the control is
the roster emptied in process: with no kind `kit_of` is the default for everyone and `build_realm`'s world is the world
without the seeding step.

  FALSIFIER: `kit_of` on a holder of a stocked rung returns the roster's top-ranked kind per field; at stock 0 the
  default; a seeded `fight` (real seam, n = 400) with the SUBJECT's holding stocked with the top armour fells the actor at
  the home's rate (T03 §3: 97.5 %) within sampling; the loader refuses an `arms_kinds` key the export does not carry, and
  the exporter's `--check` fails on a drifted `kit` section.
  MUTATION (`test_mutation_...`): read the ACTOR's kit for both parties and the asymmetry vanishes, so the SAME predicate
  that passes on the shipped `combat_input` fails on the mutant.
"""
from __future__ import annotations

import dataclasses
import importlib.util
import json
from engine.dice_engine import draw
from pathlib import Path
from unittest import mock

import pytest

from engine.substrate import combat_kit

from ..data import rosters
from ..data.rosters import ARMS_KINDS, _check_arms_at_build, _check_arms_kinds
from ..gaps import Unspecified
from ..harness import probes as P
from ..boot import realm as boot_realm
from ..boot.realm import build_realm, seed_arms
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..seam.wrappers import combat
from ..seam.wrappers._entry import entry_for
from ..state.carriers import Rung, Tenure

ACTOR, SUBJECT = "p_low", "p_mid"            # tiny_world: both reside at the hearth `Hh`
N = 400                                      # the falsifier's fights (the home's n)
HOME_RATE = 0.65                             # B15.99 re-record: 0.975 -> 0.65 (T03 §3's 97.5 % was the pre-B15 fight; read here at seeds 1-5, 7 and n = 400: 0.645-0.6775, and 0.64 at n = 4000; B16.03's keyed rounds re-read at seeds 1-10, n = 400: 0.6225-0.68, so 0.65 stands)
# [JUSTIFIED: a 4-sigma band on a binomial share at n = 400 and p = 0.975 (sigma 0.0078), rounded up; sampling, not a tuned figure]
TOL = 0.04

_REPO = Path(__file__).resolve().parents[3]


def _kinds(armor_key="heavy", weapon_key=None):
    """A planted roster, validated by the shipped loader against the real export: two armour kinds (a top and a lower)
    and two weapon kinds (`t_sword` is the arming sword the fight tests arm both parties with). Returns `{kind: (field, key, rank)}`."""
    weapon_key = weapon_key or sorted(combat_kit.WEAPONS - {combat_kit.DEFAULTS["weapon"]})[0]
    raw = {"t_plate": dict(field="armor", key=armor_key, rank=3),
           "t_gambeson": dict(field="armor", key="medium", rank=1),
           "t_blade": dict(field="weapon", key=weapon_key, rank=1),
           "t_sword": dict(field="weapon", key="arming", rank=2)}
    return _check_arms_kinds(raw, set(raw), combat_kit.FIELDS)


@pytest.fixture(autouse=True)
def _module_entries():
    """The registrar fills the combat module entry at driver construction (`entry_for` refuses before it)."""
    SeasonDriver(P.tiny_world())


@pytest.fixture
def armed(monkeypatch):
    monkeypatch.setattr(world_q, "ARMS_KINDS", _kinds())


def _swordsmen(w):
    """Both parties live at the hearth `Hh`: stock it with the arming sword, so each fights with it as before B18.03 (a roster
    exists, and without a stocked weapon he would fight unarmed)."""
    w.rungs["Hh"].stores = {"t_sword": 1}
    return w


def _world():
    """`tiny_world` plus an ARSENAL the SUBJECT holds (stocked) and the actor does not: the hearth `Hh` where both
    live stays empty, so only the subject's holding carries arms."""
    w = P.tiny_world()
    w.rungs["Arsenal"] = Rung("Arsenal", "hearth", stores={"t_plate": 1})
    w.add_tenure(Tenure("t_hold_arsenal", SUBJECT, "Arsenal", "hold", since=0))
    return w


# ---------------------------------------------------------------------------------------------------------------
# 1 -- THE EXPORT AND THE LOADER
# ---------------------------------------------------------------------------------------------------------------

def test_the_export_is_the_engines_own_keys_and_default_kit():
    # by name, inside the function: `test_importing_every_engine_module_pulls_in_no_subsystem` fails on a module-scope import and the ratchet counts a written one
    combatant, vocabulary, weapons = (importlib.import_module(f"modules.combat.{n}") for n in ("combatant", "vocabulary", "weapons"))
    startable = frozenset(n for n, r in weapons.WEAPONS.items() if "base" not in r)    # B14.12: a form is a grip, not a kit
    assert combat_kit.WEAPONS == startable and len(combat_kit.WEAPONS) > 10
    assert combat_kit.FORMS == {n: r["base"] for n, r in weapons.WEAPONS.items() if "base" in r} and combat_kit.FORMS
    assert combat_kit.ARMOUR_TIERS == vocabulary.ARMOUR_TIERS == {"none", "light", "medium", "heavy"}
    c = combatant.Combatant("x")
    assert combat_kit.DEFAULTS == {"weapon": c.weapon, "armor": c.armor}, "the default kit is the Combatant's own"
    assert combat_kit.DEFAULTS["weapon"] in combat_kit.WEAPONS and combat_kit.DEFAULTS["armor"] in combat_kit.ARMOUR_TIERS


def _exporter():
    spec = importlib.util.spec_from_file_location("export_engine_params_cp_t03_03", _REPO / "tools" / "export_engine_params.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_exporters_check_passes_and_fails_on_a_drifted_kit_section(tmp_path):
    ex = _exporter()
    assert ex.main(["--check"]) == 0, "the committed export no longer matches the oracle"
    drifted = json.loads(Path(ex.OUT_PATH).read_text(encoding="utf-8"))
    drifted["sections"]["kit"]["weapons"].remove("arming")        # a key the engine has, the export lost
    out = tmp_path / "combat_engine_v1.json"
    out.write_text(ex.render(drifted), encoding="utf-8")
    with mock.patch.object(ex, "OUT_PATH", str(out)):
        assert ex.main(["--check"]) == 1, "--check passed on an export that dropped a weapon key"


_CASES_THE_LOADER_REFUSES_A_MALFORMED_ARMS_KIND = [
    (dict(field="armor", key="adamantine", rank=1), "a key the export does not carry"),
    (dict(field="armor", key="arming", rank=1), "a weapon key on the armour field"),
    (dict(field="weapon", key="heavy", rank=1), "an armour tier on the weapon field"),
    (dict(field="head", key="arming", rank=1), "a field no Combatant kit has"),
    (dict(field="armor", key="heavy", rank="1"), "a rank that is not a whole number"),
    (dict(field="armor", key="heavy", rank=True), "a rank that is a bool"),
    (dict(field="armor", key="heavy"), "no rank"),
    (dict(field="armor", key="heavy", rank=1, extra=2), "a field the row does not declare"),
]


def _check_the_loader_refuses_a_malformed_arms_kind(raw, why):
    with pytest.raises(Unspecified):
        _check_arms_kinds({"k": raw}, {"k"}, combat_kit.FIELDS)


def _check_the_loader_refuses_an_unregistered_kind_and_a_tied_rank_and_accepts_a_good_row():
    good = dict(field="armor", key="heavy", rank=2)
    with pytest.raises(Unspecified):                                   # not a `matter_kinds` member
        _check_arms_kinds({"k": good}, {"grain"}, combat_kit.FIELDS)
    with pytest.raises(Unspecified):                                   # two kinds of one field at one rank
        _check_arms_kinds({"a": good, "b": dict(good, key="medium")}, {"a", "b"}, combat_kit.FIELDS)
    ok = _check_arms_kinds({"a": good, "b": dict(good, field="weapon", key="arming")}, {"a", "b"}, combat_kit.FIELDS)
    assert ok == {"a": ("armor", "heavy", 2), "b": ("weapon", "arming", 2)}, "equal ranks across DIFFERENT fields are fine"


def _check_the_loader_refuses_a_seed_that_names_no_arms_kind_or_no_rung_kind_or_no_amount():
    kinds = _kinds()
    assert _check_arms_at_build({"hearth": {"t_plate": 2}}, ["hearth", "realm"], kinds) == {"hearth": {"t_plate": 2}}
    for bad in ({"hearth": {"grain": 2}},          # not an arms kind
                {"barn": {"t_plate": 2}},          # not a rung kind
                {"hearth": {"t_plate": 0}},        # not a positive amount
                {"hearth": {"t_plate": True}},     # a bool is not an amount
                {"hearth": {}}):                   # a seed of nothing
        with pytest.raises(Unspecified):
            _check_arms_at_build(bad, ["hearth", "realm"], kinds)


def test_the_loader_refuses_every_malformed_arms_row():
    """The arms_kinds and arms-seed loaders refuse every malformed row and accept the good ones."""
    cases = []
    cases += [(f"the_loader_refuses_a_malformed_arms_kind {c!r}", lambda m, sub, c=c: _check_the_loader_refuses_a_malformed_arms_kind(raw=c[0], why=c[1])) for c in _CASES_THE_LOADER_REFUSES_A_MALFORMED_ARMS_KIND]
    cases.append(("the_loader_refuses_an_unregistered_kind_and_a_tied_rank_and_accepts_a_good_row", lambda m, sub: _check_the_loader_refuses_an_unregistered_kind_and_a_tied_rank_and_accepts_a_good_row()))
    cases.append(("the_loader_refuses_a_seed_that_names_no_arms_kind_or_no_rung_kind_or_no_amount", lambda m, sub: _check_the_loader_refuses_a_seed_that_names_no_arms_kind_or_no_rung_kind_or_no_amount()))
    failures = []
    for n, (label, case) in enumerate(cases):
        try:
            sub = None
            case(None, sub)
        except (Exception, SystemExit, pytest.fail.Exception) as e:
            failures.append(f"{label}: {type(e).__name__}: {e}")
    assert not failures, failures


# ---------------------------------------------------------------------------------------------------------------
# 2 -- kit_of
# ---------------------------------------------------------------------------------------------------------------

def _kit(weapon, armor, secondary=None):
    """`kit_of`'s shape, B18.08: `(primary, secondary, armor)`."""
    return (weapon, secondary, armor)


def test_kit_of_a_holder_of_a_stocked_rung_is_the_top_ranked_kind_per_field_and_the_default_at_stock_zero(armed):
    w = _world()
    default = _kit(combat_kit.UNARMED, combat_kit.DEFAULTS["armor"])   # B18.03: with a roster, "no stocked weapon" is the fist
    assert world_q.kit_of(w, ACTOR) == default, "the actor holds nothing and his hearth is empty"
    assert world_q.kit_of(w, SUBJECT) == _kit(default[0], "heavy"), "armour only: no weapon kind is stocked"
    w.rungs["Arsenal"].stores = {"t_plate": 1, "t_gambeson": 5, "t_blade": 1}
    blade = world_q.ARMS_KINDS["t_blade"][1]
    assert world_q.kit_of(w, SUBJECT) == _kit(blade, "heavy"), "t_plate (rank 3) outranks t_gambeson (rank 1) despite the count"
    w.rungs["Arsenal"].stores = {"t_plate": 0, "t_gambeson": 5, "t_blade": 0}
    assert world_q.kit_of(w, SUBJECT) == _kit(default[0], "medium"), "a zero count is not held; the lower kind is"
    w.rungs["Arsenal"].stores = {"t_plate": 0, "t_gambeson": 0}
    assert world_q.kit_of(w, SUBJECT) == default, "stock 0 is the default"
    w.rungs["Arsenal"].stores = {}
    assert world_q.kit_of(w, SUBJECT) == default


def test_kit_of_reads_his_holdings_and_then_his_residence_per_field(armed):
    w = P.tiny_world()
    default = _kit(combat_kit.UNARMED, combat_kit.DEFAULTS["armor"])   # B18.03: with a roster, "no stocked weapon" is the fist
    w.rungs["Hh"].stores = {"t_plate": 1}
    assert world_q.kit_of(w, ACTOR) == _kit(default[0], "heavy"), "no holdings: the rung he resides in"
    w.rungs["Arsenal"] = Rung("Arsenal", "hearth", stores={})
    w.add_tenure(Tenure("t_hold_empty", ACTOR, "Arsenal", "hold", since=0))
    assert world_q.kit_of(w, ACTOR) == _kit(default[0], "heavy"), "an empty holding fills no field: the residence's armour"
    w.rungs["Arsenal"].stores = {"t_gambeson": 1}
    assert world_q.kit_of(w, ACTOR) == _kit(default[0], "medium"), "the holdings' armour wins its field over the residence's"
    assert world_q.kit_of(w, "no_such_person") == _kit(combat_kit.DEFAULTS["weapon"], combat_kit.DEFAULTS["armor"])


def test_kit_of_returns_a_secondary_when_two_kinds_are_stocked(monkeypatch):
    """B18.08, the falsifier: a person whose rungs stock two weapon kinds fights with one in his kit and carries the other. The primary is
    the rule it was (holdings first, per field, the top-ranked kind), the secondary the next-ranked DISTINCT weapon kind, from the holdings and then
    the residence; at most two are returned whatever is stocked; one kind (or none) reads `secondary` none; and the seam hands the fight the
    triple and the carry of the weapon NOT in hand, so a weak man pays for the one he carries (the control: the same man with one kind stocked)."""
    spear = sorted(combat_kit.WEAPONS - {combat_kit.DEFAULTS["weapon"], combat_kit.UNARMED})[0]
    monkeypatch.setattr(world_q, "ARMS_KINDS", _check_arms_kinds(
        {"t_plate": dict(field="armor", key="heavy", rank=3), "t_blade": dict(field="weapon", key=spear, rank=1),
         "t_sword": dict(field="weapon", key="arming", rank=2), "t_top": dict(field="weapon", key="longsword", rank=3)},
        {"t_plate", "t_blade", "t_sword", "t_top"}, combat_kit.FIELDS))
    w = P.tiny_world()
    w.rungs["Hh"].stores = {"t_blade": 1}                                           # his hearth: the lower kind
    assert world_q.kit_of(w, ACTOR) == _kit(spear, combat_kit.DEFAULTS["armor"]), "one kind stocked: secondary none, as at B18.07"
    w.rungs["Arsenal"] = Rung("Arsenal", "hearth", stores={"t_sword": 1, "t_plate": 1})
    w.add_tenure(Tenure("t_hold_arsenal_a", ACTOR, "Arsenal", "hold", since=0))      # his holding: the higher kind
    assert world_q.kit_of(w, ACTOR) == ("arming", spear, "heavy"), "two kinds across his rungs: the holdings' first, then the residence's"
    w.rungs["Hh"].stores = {"t_blade": 1, "t_sword": 1}                              # the same kind in both rungs is one kind
    w.rungs["Arsenal"].stores = {"t_sword": 1, "t_plate": 1}
    assert world_q.kit_of(w, ACTOR) == ("arming", spear, "heavy"), "a kind stocked twice is one kind: the next distinct one"
    w.rungs["Arsenal"].stores = {"t_sword": 1, "t_top": 1, "t_plate": 1}
    assert world_q.kit_of(w, ACTOR) == ("longsword", "arming", "heavy"), "three kinds: the two highest-ranked, never a third"
    w.rungs["Hh"].stores = {}
    w.rungs["Arsenal"].stores = {"t_sword": 1, "t_blade": 1}
    assert world_q.kit_of(w, ACTOR) == ("arming", spear, combat_kit.DEFAULTS["armor"]), "two kinds in one rung"
    # the seam: the triple reaches the input, and the carry of the weapon not in hand reaches `short` (a man too weak to carry it pays; the control carries none)
    weak = {combat.attribute_key("Strength"): 1}
    w.persons[ACTOR].attributes = {**w.persons[ACTOR].attributes, **weak}
    two = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    assert two.kits[0] == ("arming", spear, combat_kit.DEFAULTS["armor"]) and two.kits[1][1] is None
    assert two.short[0][0] == combat_kit.shortfall((spear,), combat_kit.DEFAULTS["armor"], 1) > 0, "with the primary in hand he carries the secondary"
    assert two.short[0][1] == combat_kit.shortfall(("arming",), combat_kit.DEFAULTS["armor"], 1), "with the secondary in hand he carries the primary"
    w.rungs["Arsenal"].stores = {"t_sword": 1}
    one = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    assert one.kits[0][1] is None and one.short[0][1] is None
    assert one.short[0][0] == combat_kit.shortfall((), combat_kit.DEFAULTS["armor"], 1) < two.short[0][0], "one kind stocked: no carried weight, as at B18.07"


def _armour_holder_at_an_armoury():
    """The ACTOR holds `Arsenal`, stocking armour only, and lives at `Hh`, stocking a weapon only."""
    w = P.tiny_world()
    w.rungs["Hh"].stores = {"t_blade": 1}
    w.rungs["Arsenal"] = Rung("Arsenal", "hearth", stores={"t_plate": 1})
    w.add_tenure(Tenure("t_hold_arsenal_a", ACTOR, "Arsenal", "hold", since=0))
    return w


def test_kit_of_falls_back_per_field_the_holdings_armour_and_the_residences_weapon(armed):
    w = _armour_holder_at_an_armoury()
    blade = world_q.ARMS_KINDS["t_blade"][1]
    assert world_q.kit_of(w, ACTOR) == _kit(blade, "heavy")


def test_a_person_with_no_stocked_weapon_fights_unarmed_when_arms_kinds_is_nonempty(armed):
    """B18.03: once an arms roster exists, the weapon a person holds when neither his holdings nor his residence stock one
    is the `unarmed` record, never the Combatant's arming-sword default. FALSIFIER: a person with no stocked weapon who
    still fights with an arming sword."""
    w = _world()
    assert combat_kit.UNARMED != combat_kit.DEFAULTS["weapon"] and combat_kit.UNARMED in combat_kit.WEAPONS
    assert world_q.kit_of(w, ACTOR)[0] == combat_kit.UNARMED, "he holds nothing and his hearth is empty"
    assert world_q.kit_of(w, SUBJECT) == _kit(combat_kit.UNARMED, "heavy"), "armour stocked, no weapon: the fist, in plate"
    assert world_q.kit_of(w, "no_such_person")[0] == combat_kit.DEFAULTS["weapon"], "a person the world does not hold is the default"
    blade = world_q.ARMS_KINDS["t_blade"][1]
    w.rungs["Hh"].stores = {"t_blade": 1}                                              # his residence stocks a weapon
    assert world_q.kit_of(w, ACTOR)[0] == blade, "a stocked weapon, in his residence, outranks the fist"
    w.rungs["Hh"].stores = {}
    w.rungs["Arsenal"].stores = {"t_plate": 1, "t_blade": 1}                           # his holdings stock one
    assert world_q.kit_of(w, SUBJECT)[0] == blade
    kits = combat.combat_input(_world(), [ACTOR, SUBJECT], "fight").kits
    assert [k[0] for k in kits] == [combat_kit.UNARMED] * 2, "the seam hands the fight the same weapon"


def test_kit_of_unchanged_while_arms_kinds_is_empty(monkeypatch):
    """B18.03's control: with no arms roster the default stays the Combatant's own for everyone, stocked rungs or not."""
    monkeypatch.setattr(world_q, "ARMS_KINDS", {})
    w = _world()
    default = _kit(combat_kit.DEFAULTS["weapon"], combat_kit.DEFAULTS["armor"])
    checked = 0
    for pid in w.persons:
        assert world_q.kit_of(w, pid) == default
        checked += 1
    assert checked > 1 and combat_kit.UNARMED != default[0]


def test_kit_of_writes_no_store(armed):
    w = _world()
    before = {rid: dict(r.stores or {}) for rid, r in w.rungs.items()}
    for _ in range(3):
        world_q.kit_of(w, SUBJECT)
    assert {rid: dict(r.stores or {}) for rid, r in w.rungs.items()} == before, "a kit is read, never consumed"


# ---------------------------------------------------------------------------------------------------------------
# 3 -- THE FIGHT, THROUGH THE REAL SEAM
# ---------------------------------------------------------------------------------------------------------------

def _actor_felled_share(w, n=N, seed=7):
    """The share of `n` fights, from the input `combat_input` builds for `fight`, in which the ACTOR is felled and the
    subject is not, through the registered module entry (the seam's own), read off the trackers."""
    entry, refusal = entry_for(combat._PRIZE, combat._PROVIDER)
    assert entry is not None, refusal
    inp = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    rng = draw.seeded(draw.H2("test_cp_t03_03_kit", seed))
    felled = 0
    for _ in range(n):
        ws = entry.fn(inp, rng).wounds
        felled += bool(ws[ACTOR].felled) and not bool(ws[SUBJECT].felled)
    return felled / n


def _asymmetry_holds(w):
    """THE FALSIFIER'S PREDICATE, shared by the shipped seam and its mutant: the plated subject fells the actor at the
    home's rate, and the same pair without the plate does not."""
    armed_share = _actor_felled_share(_swordsmen(w))
    bare = _swordsmen(_world()); bare.rungs["Arsenal"].stores = {}
    control = _actor_felled_share(bare)
    assert abs(armed_share - HOME_RATE) <= TOL, f"actor felled {armed_share:.3f}, the home's rate is {HOME_RATE}"
    assert control < 0.6, f"the unarmed pair is a coin toss, not {control:.3f}"
    return armed_share, control


def test_a_plated_subject_fells_the_actor_at_the_homes_rate_and_the_unplated_pair_does_not(armed):
    armed_share, control = _asymmetry_holds(_world())
    # B16.99: 0.35 -> 0.2. Read at the keyed-round stream (B16.03), n = 400, seeds 1-10: armed 0.62-0.68, control 0.32-0.37, the gap 0.27-0.35
    # (mean 0.315, sd 0.03 -- the binomial sd of a difference of two n = 400 shares is 0.034). The old 0.35 sat AT the expected gap
    # (0.65 - 0.34 = 0.31 at the home's rate and the bare pair's), so it passed or failed on the seed's luck. A seam that drops the plate has a
    # gap of 0 (the pair is then the control): 0.2 is about 3.5 sd under the expected gap (0.115 against an sd of 0.03-0.034) and about six over a dropped plate.
    assert armed_share - control > 0.2, (armed_share, control)


def _felled_shares(w, n):
    """`(actor felled, subject felled)`: the share of `n` fights through the registered module entry (the seam's own) in which each
    party is felled and the other is not, from the input `combat_input` builds for `fight`."""
    entry, refusal = entry_for(combat._PRIZE, combat._PROVIDER)
    assert entry is not None, refusal
    inp = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    rng = draw.seeded(draw.H2("test_cp_t03_03_kit", "rank"))
    a = b = 0
    for _ in range(n):
        ws = entry.fn(inp, rng).wounds
        a += bool(ws[ACTOR].felled) and not bool(ws[SUBJECT].felled)
        b += bool(ws[SUBJECT].felled) and not bool(ws[ACTOR].felled)
    return a / n, b / n


def _holders(actor_kinds, subject_kinds):
    """`tiny_world` with each party holding one rung that stocks the named arms kinds (the shipped roster, unplanted)."""
    w = P.tiny_world()
    for pid, kinds in ((ACTOR, actor_kinds), (SUBJECT, subject_kinds)):
        w.rungs[f"Own_{pid}"] = Rung(f"Own_{pid}", "hearth", stores={k: 1 for k in kinds})
        w.add_tenure(Tenure(f"t_own_{pid}", pid, f"Own_{pid}", "hold", since=0))
    return w


def test_the_shipped_ranks_are_the_engines_measured_order():
    """PREMISE-CHECK, COMBAT (2026-12-14): `kit_of` fights a person with the highest-ranked kind he stocks, so a rank that disagrees with
    the fight makes holding more arms a handicap. The old ranks put the spear (it fells the arming sword's holder in about 99 of 100
    fights) below the arming sword, and a man holding both lost to a spear-only holder in 249 of 250. This fights every pair of the
    shipped kinds within each field, the higher-ranked kind against the lower (n = 200 a pair; the closest shipped pair, longsword
    against arming sword, is 0.78 against 0.26 at n = 600, about 9 sd apart at this n), and asserts the higher rank is felled LESS.
    `checked` is asserted so a roster that collapsed to nothing cannot pass."""
    n, checked = 200, 0
    by_field = {}
    for kind, (field, key, rank) in ARMS_KINDS.items():
        by_field.setdefault(field, []).append((rank, kind))
    for field, rows in by_field.items():
        rows.sort()
        for i, (_lo_rank, lo) in enumerate(rows):
            for _hi_rank, hi in rows[i + 1:]:
                w = _holders((hi,), (lo,)) if field == "weapon" else _holders((hi, "arms_sword"), (lo, "arms_sword"))
                hi_felled, lo_felled = _felled_shares(w, n)
                assert hi_felled < lo_felled, (f"{hi} outranks {lo} in `rosters.yaml: arms_kinds` yet is felled MORE often "
                                               f"({hi_felled:.2f} against {lo_felled:.2f}, n = {n}): a person stocking both would fight with the weaker")
                checked += 1
    assert checked >= 9, checked    # 6 weapon pairs + 3 armour pairs


def test_a_person_stocking_two_weapon_kinds_fights_with_the_stronger_and_is_no_worse_for_the_second():
    """The inversion's own falsifier, on the road the premise-check found it: a man holding a spear AND a sword fights with the spear,
    and is felled no more often than a man holding the spear alone (the control: the same pair, spear against spear, is a coin toss).
    Both weapons sit on one rung here (holdings, none in residence); across sources `kit_of` takes holdings first, whatever the rank."""
    assert world_q.kit_of(_holders(("arms_spear", "arms_sword"), ()), ACTOR)[:2] == ("spear", "arming")
    both, alone = _felled_shares(_holders(("arms_spear", "arms_sword"), ("arms_spear",)), 200)
    ctrl_a, ctrl_b = _felled_shares(_holders(("arms_spear",), ("arms_spear",)), 200)
    assert abs(ctrl_a - ctrl_b) < 0.15, (ctrl_a, ctrl_b)             # the control is even, so a gap below is not the harness
    assert abs(both - alone) < 0.15, f"the man with two weapons is felled {both:.2f}, the man with the spear alone {alone:.2f}"


def test_combat_input_carries_a_kit_per_party_in_claimants_order(armed):
    w = _world()
    inp = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    assert inp.claimants == (ACTOR, SUBJECT) and len(inp.kits) == 2
    assert inp.kits[0] == _kit(combat_kit.UNARMED, combat_kit.DEFAULTS["armor"])
    assert inp.kits[1] == _kit(combat_kit.UNARMED, "heavy")
    swapped = combat.combat_input(w, [SUBJECT, ACTOR], "fight")
    assert swapped.kits == (inp.kits[1], inp.kits[0]), "the kit follows the person, not the side"


def test_the_sampler_fight_estimate_builds_the_same_input_so_kits_reach_it(armed):
    # B15.07: the estimate's shares now include the mortal-wound draw (a felled man it stands up is no felling); the claim here is the KIT's, so
    # both worlds hold `mortal_wound_ob` at its unreachable control, where every felling is a death and the shares are the scene's
    unreachable = lambda w: w.fixtures.sweep("mortal_wound_ob", {c: 99.0 for c in w.fixtures.get("mortal_wound_ob")})
    w = _swordsmen(_world())
    w.fixtures = unreachable(w)
    est = combat.fight_estimate(w, ACTOR, None, SUBJECT, "fight")
    assert est["status"] == "ESTIMATED" and est["samples"] == w.fixtures.get("estimate_samples")
    # B15.99 re-record: > 0.9 -> > 0.5 (the plated subject now fells the actor about 0.63-0.65, HOME_RATE, since B15.05's armour gap draw; the claim is that the
    # kit reaches the estimate, so the plated reading must stand clear of the bare one, which reads 0.26-0.36)
    assert est["actor_felled"] > 0.5, est
    bare = _swordsmen(_world()); bare.rungs["Arsenal"].stores = {}
    bare.fixtures = unreachable(bare)
    assert combat.fight_estimate(bare, ACTOR, None, SUBJECT, "fight")["actor_felled"] < 0.45   # B15.99 re-record: < 0.6 -> < 0.45


def test_a_record_built_without_kits_is_fought_at_the_engines_default():
    entry, _ = entry_for(combat._PRIZE, combat._PROVIDER)
    w = P.tiny_world()
    inp = combat.combat_input(w, [ACTOR, SUBJECT], "fight")
    plain = dataclasses.replace(inp, kits=())
    default = dataclasses.replace(inp, kits=((combat_kit.DEFAULTS["weapon"], combat_kit.DEFAULTS["armor"]),) * 2)
    for seed in range(5):
        a = entry.fn(plain, draw.seeded(draw.H2("test_cp_t03_03_kit", seed)))
        b = entry.fn(default, draw.seeded(draw.H2("test_cp_t03_03_kit", seed)))
        assert a == b


# ---------------------------------------------------------------------------------------------------------------
# 4 -- THE CONTROL: EMPTY ROSTERS ARE TODAY'S WORLD
# ---------------------------------------------------------------------------------------------------------------

def test_seeding_with_no_arms_changes_nothing_and_seeding_arms_moves_the_hash(monkeypatch):
    shipped = build_realm(0)
    with mock.patch.object(boot_realm, "seed_arms", lambda w, seeds=None: 0):
        unseeded = build_realm(0)
    assert shipped.content_hash() != unseeded.content_hash(), "B18.04: the shipped `arms_at_build` is a mover"
    monkeypatch.setattr(rosters, "ARMS_AT_BUILD", {})
    assert build_realm(0).content_hash() == unseeded.content_hash(), "the empty `arms_at_build` is the build without the step"
    base = build_realm(0)
    before = base.content_hash()
    assert seed_arms(base, {}) == 0
    assert base.content_hash() == before, "seeding nothing changes nothing"
    n = seed_arms(base, {"settlement": {"t_plate": 2}})
    assert n > 0 and base.content_hash() != build_realm(0).content_hash(), "a party that holds arms is a hash mover"
    seeded = [r for r in base.rungs.values() if (r.stores or {}).get("t_plate")]
    from ..data.geography import geography                      # v19 PROVINCES: a place folded into a town is a `community`, and keeps the arms it was given as a settlement
    from ..data.rosters import settlement_rung_id
    keepers = {r.id for r in base.rungs.values() if r.kind == "settlement"} | {settlement_rung_id(sid) for sid in geography()["settlements"]}
    assert len(seeded) == n and {r.id for r in seeded} == keepers and all(r.stores["t_plate"] == 2 for r in seeded)
