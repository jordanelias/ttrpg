"""B30.05 (the squad proposal, gates 1 to 4 and 6; UMR section 3 rows 2 to 4): A FIELD OF NAMED PERSONS IS THE SQUAD ENTRY'S, AND THE ENTRY IS THE DUEL ROUND ON A FORMATION OF PLACES.

Lane: mass_battle (`modules/mass_battle/squad.py::resolve_squad` and the scale rule in `seam/wrappers/mass_battle.py::resolve`). Class: game state throughout (a field the entry
fought: its parts' shares, its pairings, its trace; the world a march folded).

GATE 1 READING. `build_realm(2)` at one season fights NO field (nothing is pinned here for that: `engine/season/hole_register.yaml` H-943 (B20's close reading) records that the realm fights none at one season; at two seasons seeds 0 and 2 each fire one squad field, H-1621), so no squad field forms there and gate 1 is read on a HAND-BUILT three-against-two world folded through the real driver (`test_march.py`'s `_fold_one`).
"""
from __future__ import annotations

import importlib

import pytest

from dataclasses import replace

from engine.dice_engine import draw
from engine.season.queries import world_q
from engine.season.loop.driver import SeasonDriver
from engine.season.loop.effects_shared import EFFECTS
from engine.season.queries.inputs import DuelRoundOutcome, PersonalCombatInput, SquadInput, SquadMember
from engine.season.seam.contest import ContestError, Resolution, nested_entry
from engine.season.seam.ladder import field_degree
from engine.season.seam.wrappers import mass_battle as MB
from engine.substrate import combat_kit

from ._dispatch_realm import realm_seating_dispatch as build_realm
from .test_march import CHURCH, CROWN, _fold_one, _march_act, _station, _weigh
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

WQ = ("felled", "wounds", "max_wounds", "health_remaining", "health_full")
SCALE = 100000
FX = {"contest_max_depth": 2}
ARMOR = combat_kit.DEFAULTS["armor"]


def _member(pid, row, file, weapon, orders=()):
    kit = (weapon, None, ARMOR)
    half = PersonalCombatInput(claimants=(pid, pid), ends=(5, 5), wound_quantities=WQ, kits=(kit, kit))
    return SquadMember(pid, row, file, orders, half)


def _input(attackers, defenders):
    return SquadInput((tuple(attackers), tuple(defenders)), (attackers[0].person, defenders[0].person), SCALE)


def _fight(inp, seed, duel=None, deciders=None):
    resolve_squad = importlib.import_module("modules.mass_battle.squad").resolve_squad  # by string: `engine/` imports no module code
    return resolve_squad(inp, draw.seeded(draw.H2("b30_05", seed)), duel=duel or nested_entry("combat.round", 1, FX), deciders=deciders)


def _shares(out):
    return {p.id: p.share for side in (out.attacker, out.defender) for p in side.parts}


def _direct(w, claimants, actor="p_npc_033", via="off_spymaster", target="set_s_036", subject=CHURCH):
    """THE FIGHT, HANDED TO THE RESOLVER (v19 TOWN WALLS: a march of persons without soldiers is refused, so no march reaches a squad field): the act and what `resolve` returns for the two sides of persons."""
    SeasonDriver(w)                       # the registrar fills `MODULE_ENTRIES` at construction
    w.fixtures = w.fixtures.sweep("entry_draw", "off")          # a march onto another's land is never read as a visit
    act = _march_act(actor, target, via)
    w.acts.append(act)
    return act, MB.resolve(w, claimants, [act.id], MB._PRIZE, subject=subject, rung=target, via=via,
                           rng=draw.seeded(draw.H2("v19_direct", f"{w.world_seed}|{actor}|{act.id}")))


def _refused(events) -> bool:
    kinds = [e.kind for e in events]
    return "march.refused" in kinds and not [k for k in kinds if k.startswith("field.")]


def _three_against_two():
    """The Crown's three standing at `set_s_014` against the Church's two at `set_s_036`, every one a weight-1 person (a squad, no cohort): the realm's two march
    seats as `test_march.py` builds them, one more Crown member stationed at the origin and the Church's other four moved off the target."""
    w = build_realm(0)
    crown_here = world_q.mustered(w, "set_s_014", CROWN)
    church = world_q.mustered(w, "set_s_036", CHURCH)
    spare = [p for p in world_q.members(w, CROWN) if p not in crown_here][0]
    _station(w, [spare], "set_s_014", "t_squad_a")
    _station(w, church[2:], "set_s_014", "t_squad_b")
    attackers, defenders = world_q.mustered(w, "set_s_014", CROWN), world_q.mustered(w, "set_s_036", CHURCH)
    assert (len(attackers), len(defenders)) == (3, 2) and "p_npc_033" in attackers, (attackers, defenders)
    _weigh(w, [*attackers, *defenders], 1)
    return w, attackers, defenders


def test_seed2_field_is_a_fought_squad_band(monkeypatch):
    """GATE 1 (read on the hand-built world named in the module docstring): a march of three persons on two folds a FOUGHT field; every person's `body` moves by what his own
    part says and by nothing else (`max(1, body x share // scale)`, `_eff_march`'s own floor), and the five persons do not all lose one side's constant (the F-MB-02 artefact: two named people read as a headcount).
    The trace is the squad's alone: every draw the report holds is a `duel` draw (the cell engine's are `stand`, `close`, `obey` ...), the falsifier 'a squad exchange that draws
    from the cell engine'."""
    SQ = importlib.import_module("modules.mass_battle.squad")  # by string: `engine/` imports no module code
    got = []
    real = SQ._Field.outcome
    monkeypatch.setattr(SQ._Field, "outcome", lambda self, n, scale: got.append(real(self, n, scale)) or got[-1])
    w, attackers, defenders = _three_against_two()
    before = {p: w.persons[p].body for p in (*attackers, *defenders)}
    act, result = _direct(w, attackers)
    assert len(got) == 1, "the fight did not reach the squad entry"
    out = got[0]
    EFFECTS["march"](w, act, Resolution(field_degree(result), result)).apply()      # what `march` writes of a fought field
    assert out.ended in ("rout", "concession", "time")
    parts = {p.id: p for side in (out.attacker, out.defender) for p in side.parts}
    assert set(parts) == {*attackers, *defenders}
    assert out.report.draws and {kind for *_x, kind, _band in out.report.draws} == {"duel"}
    checked = 0
    for pid, was in before.items():
        assert w.persons[pid].body == max(1, was * parts[pid].share // w.fixtures.get("condition_scale")), (pid, was, parts[pid].share, w.persons[pid].body)
        checked += 1
    assert checked == 5
    assert len({p.share for p in parts.values()}) > 1, "every person reads one share: the field is a constant again"


def test_two_sheets_hurt_different_persons():
    """GATE 2: one seed, two sheets for one side that differ in the place of its leader alone (`a1` in the front place against in the rear, `a2` the other way; the people, their order
    and their kits are the same, so no draw's key moves): the persons hurt differ. CONTROL: one sheet fought twice at one seed is the same field to the share, so the
    difference is the place and no noise."""
    def side(first_row, second_row):
        return [_member("a1", first_row, 1, "arming"), _member("a2", second_row, 1, "arming"), _member("a3", "front", 2, "arming")]
    foes = [_member("b1", "front", 1, "arming"), _member("b2", "front", 2, "arming"), _member("b3", "rear", 1, "arming")]
    differ = 0
    for seed in range(6):
        a, b = _fight(_input(side("front", "rear"), foes), seed), _fight(_input(side("rear", "front"), foes), seed)
        assert _shares(a) == _shares(_fight(_input(side("front", "rear"), foes), seed))
        differ += _shares(a) != _shares(b)
    assert differ >= 1, "no seed read a different field when a member's place changed"


def _spy(wounded=()):
    """A `duel` that fights nobody: states and measure pass through, the persons in `wounded` read at half Health and everyone else whole, nobody felled. It records each call."""
    calls = []

    def duel(i, _rng):
        a, b = i.fighters.claimants
        calls.append((a, b, tuple(i.states), i.fighters.kits))
        wounds = {p: dict(felled=False, wounds=int(p in wounded), max_wounds=4, health_remaining=5 if p in wounded else 10, health_full=10) for p in (a, b)}
        return DuelRoundOutcome(states=i.states, wounds=wounds, felled=None, yielded=None, closed=False, trace=(), ended_by="clean_defence", exchanges=0, attempts={})
    return duel, calls


def test_rear_member_unreachable_by_melee():
    """GATE 3 and the row rule's two falsifiers. A rear-row member whose file's front place holds a standing member is paired with no striker whose weapon in hand does not
    reach behind (a sword), and IS paired with one whose weapon does (a spear); a rear member whose front place is empty is paired with a sword. Every pairing of every exchange is
    read, counted (`checked`, `admitted`), so the loop cannot pass by not running. The `weakest` orders point every striker at the wounded rear members, so the rule, and no
    liking for the front, is what keeps the sword off them."""
    weak = (("round", "weakest"),)
    attackers = [_member("a1", "front", 1, "arming", weak), _member("a2", "front", 2, "spear", weak), _member("a3", "front", 3, "arming", weak)]
    defenders = [_member("b1", "front", 1, "arming"), _member("b2", "rear", 1, "arming"), _member("b3", "rear", 2, "arming"), _member("b4", "rear", 3, "arming")]
    # b1 shields b2; the files 2 and 3 have no front member: their rear members stand unshielded.
    duel, calls = _spy(wounded=("b2", "b3", "b4"))
    out = _fight(_input(attackers, defenders), 0, duel=duel)
    assert not out.unresolved_contacts
    rear, shielded = {"b2", "b3", "b4"}, {"b2"}
    checked = admitted_open = admitted_pole = 0
    for striker, target, _states, kits in calls:
        if striker not in {"a1", "a2", "a3"} or target not in rear:
            continue
        weapon = kits[0][0]      # the pair's kits are (striker's, target's), `(weapon, secondary, armor)`
        checked += 1
        if target in shielded:
            assert weapon == "spear", f"{striker} ({weapon}) struck the shielded rear member {target} through a standing front"
            admitted_pole += 1
        else:
            admitted_open += weapon == "arming"
    assert checked >= 1, "no rear member was ever struck: the loop did not run"
    assert admitted_open >= 1, "an unshielded rear member was never struck by a sword: the rule refuses what it should admit"
    assert admitted_pole >= 1, "the spear never reached the shielded rear member"


def test_decider_equal_to_standing_orders_changes_nothing():
    """GATE 4: a decider that answers each member's own standing-order response gives the same field (to the share) and the same draws (the keys of every round) as no decider.
    CONTROL: a decider answering a different word (`leader`) changes the pairings, so the equality is observed and was not trivially true."""
    sheet = (("round", "weakest"),)
    attackers = [_member("a1", "front", 1, "arming", sheet), _member("a2", "front", 2, "arming", sheet), _member("a3", "rear", 1, "arming", sheet)]
    defenders = [_member("b1", "front", 1, "arming"), _member("b2", "front", 2, "arming"), _member("b3", "rear", 1, "arming")]
    inp = _input(attackers, defenders)

    def keys_of(deciders):
        seen = []

        def duel(i, rng):
            seen.append((i.fighters.claimants, rng.key))
            return nested_entry("combat.round", 1, FX)(i, rng)
        return _fight(inp, 3, duel=duel, deciders=deciders), seen
    none_out, none_keys = keys_of(None)
    same = {m.person: (lambda v: "weakest" if v.round >= 2 else None) for m in attackers}
    same_out, same_keys = keys_of(same)
    assert none_keys and (same_out, same_keys) == (none_out, none_keys)
    other_out, other_keys = keys_of({m.person: (lambda v: "leader") for m in attackers})
    assert other_keys != none_keys, "a decider naming another target moved nothing: the decider is not read"


def test_one_cohort_member_routes_to_resolve_field(monkeypatch):
    """GATE 6 and its control: a side with one cohort member (weight above 1) is not a squad, so the march reaches `resolve_field` and the squad entry is never built; the same march
    with every member a weight-1 person builds it. The control is the second half: a routing that never routed to the squad would pass the first alone."""
    SQ = importlib.import_module("modules.mass_battle.squad")  # by string: `engine/` imports no module code
    built = []
    real = SQ._Field.__init__
    monkeypatch.setattr(SQ._Field, "__init__", lambda self, *a, **k: built.append(1) or real(self, *a, **k))
    w, attackers, defenders = _three_against_two()
    _weigh(w, [attackers[0]], 2)
    _fold_one(w, _march_act("p_npc_033", "set_s_036", "off_spymaster"))
    assert not built, "a field with a cohort member was fought as a squad"
    w, attackers, defenders = _three_against_two()
    assert _refused(_fold_one(w, _march_act("p_npc_033", "set_s_036", "off_spymaster"))) and not built, "a march of persons without soldiers is refused"
    w, attackers, defenders = _three_against_two()
    _direct(w, attackers)
    assert built, "the all-persons control never reached the squad entry"


def test_a_pairing_refused_at_the_depth_cap_is_reported_unfought():
    """UMR's gate: with the cap at one (`contest_max_depth` 1) the nested round is refused; the entry returns the end state with every pairing reported unresolved, nobody hurt and
    nobody out, the typed refusal in the report. The control is the same field at the shipped cap fighting."""
    attackers = [_member("a1", "front", 1, "arming"), _member("a2", "front", 2, "arming")]
    defenders = [_member("b1", "front", 1, "arming"), _member("b2", "front", 2, "arming")]
    capped = _fight(_input(attackers, defenders), 0, duel=nested_entry("combat.round", 1, {"contest_max_depth": 1}))
    assert capped.unresolved_contacts and all(isinstance(r, ContestError) for *_x, r in capped.unresolved_contacts)
    assert set(_shares(capped).values()) == {SCALE} and capped.ended == "time" and not (capped.attacker.routed or capped.defender.routed)
    assert not _fight(_input(attackers, defenders), 0).unresolved_contacts


def test_the_formation_is_read_from_the_data_and_a_side_past_it_is_no_squad(monkeypatch):
    """The formation of places is `deployment.rows` by `deployment.files`: planted at one row of two, three attackers are no squad (the field is `resolve_field`'s person arm, as before the
    squad entry) and two are laid on two front places in claimant order; at the shipped two by three the same three are placed, front row first. A `rows` value past the closed set of row
    names is refused by name."""
    w, attackers, defenders = _three_against_two()
    from engine.season.seam.wrappers.mass_battle import field_input
    inp = field_input(w, attackers, defenders, "set_s_036", factions=(CROWN, CHURCH), actor="p_npc_033", via="off_spymaster")
    assert MB.squad_field(w, inp)
    placed = MB.squad_input(w, inp, "set_s_036", "p_npc_033")
    assert [(m.person, m.row, m.file) for m in placed.sides[0]] == [(attackers[0], "front", 1), (attackers[1], "front", 2), (attackers[2], "front", 3)]
    monkeypatch.setattr(MB._troops, "ROWS", 1)
    monkeypatch.setattr(MB._troops, "FILES", 2)
    assert not MB.squad_field(w, inp)                       # three against two places: the person arm's, not the squad's
    two_v_two = replace(inp, members=(inp.members[0][:2], inp.members[1]))
    assert MB.squad_field(w, two_v_two)
    two = MB.squad_input(w, two_v_two, "set_s_036", "p_npc_033")
    assert [(m.row, m.file) for m in two.sides[0]] == [("front", 1), ("front", 2)]
    monkeypatch.setattr(MB._troops, "ROWS", 3)
    with pytest.raises(ValueError, match="deployment.rows is 3"):
        MB.squad_places()


def test_the_estimate_of_a_march_of_persons_without_soldiers_is_refused():
    """A-30 with v19 TOWN WALLS: `field_estimate` goes by a march, and a march of persons without soldiers is refused, so there is no squad field to estimate; asking writes nothing."""
    w, _attackers, _defenders = _three_against_two()
    SeasonDriver(w)                       # the registrar fills `MODULE_ENTRIES` at construction; `field_estimate` looks the field entry up there
    held = w.content_hash()
    got = MB.field_estimate(w, "p_npc_033", "off_spymaster", "set_s_036")
    assert got["status"] == "PARTY-GAP", got
    assert w.content_hash() == held


def test_the_squad_scenarios_march_is_refused_and_its_fight_still_hurts_different_persons():
    """B30.06 on the scenario's own world (`harness/field_scene.py::build_squad`), with v19 TOWN WALLS: its march, persons without soldiers, is refused; handed to the resolver under `leader_front` and under
    `leader_rear` the same three and two fight a field at each seed 0-19, and at some seed the persons hurt differ between the two. CONTROL: the same fight twice at one seed is one result."""
    from engine.season.harness import field_scene as FS

    def seat(policy):
        return "off_duchess_hafenmark" if policy.leader == FS.SQUAD_LEADERS[0] else "off_military_commander_hm"

    def fight(seed, policy):
        w = FS.build_squad(seed)
        _act, result = _direct(w, list(FS.SQUAD_ATTACKERS), actor=policy.leader, via=seat(policy), target=FS.TARGET, subject=world_q.holder_faction_of(w, FS.TARGET))
        out = result["result"]
        assert out is not None, f"seed {seed}: no field was fought"
        shares = _shares(out)
        return shares, frozenset(p for p, share in shares.items() if share < w.fixtures.get("condition_scale"))
    checked, differ = 0, 0
    for seed in range(20):
        (front, hf), (_rear, hr) = fight(seed, FS.POLICIES["leader_front"]), fight(seed, FS.POLICIES["leader_rear"])
        assert fight(seed, FS.POLICIES["leader_front"])[0] == front, f"seed {seed}: one fight twice is two results"
        differ += hf != hr
        checked += 1
    assert checked >= 20 and differ >= 1, (checked, differ)
    policy = FS.POLICIES["leader_front"]
    assert _refused(_fold_one(FS.build_squad(0), _march_act(policy.leader, FS.TARGET, seat(policy))))


def test_a_grid_attack_is_the_duel_round_at_the_same_key():
    """B30.07 (PB section 6; `IS-PC-02`): the squad host's first pairing round IS `fight_round` called directly on the same input at the key `(field key, exchange 1, the pair)` --
    the outcomes equal field by field and the draw counts (`Draw.n`) equal -- over seeds 0-19. The direct call is built here from the two persons' halves, not through the host.
    CONTROL (the nearest honest one: `fight_round` reads no `plans` yet, so a plan changed on one side cannot change the round): the direct call at a different key differs at some seed."""
    from engine.season.queries.inputs import DuelRoundInput, DuelState
    fight_round = importlib.import_module("modules.combat.fight").fight_round  # by string: `engine/` imports no module code
    attackers, defenders = [_member("a1", "front", 1, "arming", (("front_empty", "aggressive"),))], [_member("b1", "front", 1, "arming", (("front_empty", "defensive"),))]
    checked, moved = 0, 0
    for seed in range(20):
        field_rng = draw.seeded(draw.H2("b30_07", seed))
        seen = []

        def duel(i, rng):
            out = nested_entry("combat.round", 1, FX)(i, rng)
            seen.append((i, rng.key, out, rng.n))
            return out
        resolve_squad = importlib.import_module("modules.mass_battle.squad").resolve_squad  # by string: `engine/` imports no module code
        resolve_squad(_input(attackers, defenders), field_rng, duel=duel)
        assert seen, "the host fought no round"
        i, key, hosted, hosted_draws = seen[0]
        assert key == draw.H2(field_rng.key, "squad|1|a1|b1")
        half = lambda m: m.combat
        direct_in = DuelRoundInput(fighters=replace(half(attackers[0]), claimants=("a1", "b1"), ends=(5, 5), kits=(half(attackers[0]).kits[0], half(defenders[0]).kits[0])),
                                   states=(DuelState(), DuelState()), plans=({1: "aggressive"}, {}), round=1, prev_closed=False)
        assert direct_in.fighters == i.fighters and direct_in.states == i.states and direct_in.round == i.round
        rng = draw.seeded(draw.H2(field_rng.key, "squad|1|a1|b1"))
        direct = fight_round(direct_in, rng)
        assert direct == hosted and rng.n == hosted_draws, f"seed {seed}: the host's round is not the duel round at its key"
        other = fight_round(direct_in, draw.seeded(draw.H2(field_rng.key, "squad|2|a1|b1")))
        moved += other != direct
        checked += 1
    assert checked >= 20 and moved >= 1, (checked, moved)


def test_a_side_with_no_person_and_a_played_party_are_not_squad_fields(monkeypatch):
    """Two reasons a field of persons is NOT the squad's, each against the control that it is. (1) A side whose claimants hold no `World` person has `members == ()`: `all(...)` over it is
    vacuously true, and `squad_input` would take `members[0][0]` of nothing; `squad_field` refuses it, so it reaches `resolve_field` as before the squad entry. (2) A field whose party the host
    plays keeps its decider's windows (REM-31) on `resolve_field`, which the squad entry cannot give: the stand-in headcount entry is the one called, handed the `decide` it was built with."""
    from engine.season.seam.wrappers.mass_battle import field_input
    w, attackers, defenders = _three_against_two()
    inp = field_input(w, attackers, defenders, "set_s_036", factions=(CROWN, CHURCH), actor="p_npc_033", via="off_spymaster")
    assert MB.squad_field(w, inp)                                                    # control
    assert not MB.squad_field(w, replace(inp, members=((), inp.members[1])))
    assert not MB.squad_field(w, replace(inp, members=(inp.members[0], ())))
    seen, squad_calls = [], []
    from types import SimpleNamespace
    from ._field_outcomes import field_outcome

    def headcount(inp_, rng, **kw):
        seen.append(kw)
        return field_outcome(1.0, 0.5, defender_out=True)
    monkeypatch.setattr(MB, "entry_for", lambda prize, module: (SimpleNamespace(fn=headcount), None))
    real_squad = importlib.import_module("modules.mass_battle.squad").resolve_squad
    monkeypatch.setattr(importlib.import_module("modules.mass_battle.squad"), "resolve_squad", lambda *a, **k: squad_calls.append(1) or real_squad(*a, **k))
    sentinel = lambda *a, **k: None
    monkeypatch.setattr(MB, "_field_decider", lambda *a, **k: sentinel)
    _direct(w, attackers)
    assert seen and seen[0].get("decide") is sentinel and not squad_calls, (seen, squad_calls)
