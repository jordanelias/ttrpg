"""modules.mass_battle.troop_types.presets -- the order of battle a faction raises for itself (ED-IN-0306, phase 5c).

A faction the player does not play still needs an army. This is the rule for the one it raises: a PURE PLAN from what a
faction's cohorts can raise to the commands that mint-fill-organise an army, as the commands a player would give
(`recruit`, `form_unit`, `assign_troops`, and `order_unit` for a doctrine that gives orders, B20.10; the army's strategy is set when it is minted). It reads no `World` and draws nothing, so the same facts give
the same army. The engine side (`engine/season/boot/army_presets.py`) turns the plan into acts for the faction's
leader; the verbs refuse what the world does not allow, so this plan adds no rule of its own beyond WHAT TO ASK FOR.

THE SHARES (ASSUMPTION; medium; Jordan to correct -- `balanced`'s are the common shape of the Romance of the Three Kingdoms and
Total War armies Jordan named): a battle line of the best heavy foot the faction can train, missile troops behind it,
horse for the flanks, and levy filling whatever room is left, as the reserve. THEY ARE DATA (B22.32): each doctrine of
`references/troops.yaml: doctrines` names the shares an army is raised in (`troop_types/table.py::doctrine_shares`), `balanced` 45% heavy foot, a quarter
missile, a fifth horse and the rest levy, and `q.doctrine` is the army's own.

Each cohort gives each class its share of its own peace strength (`armyrecord.FOOTING_SHARE`), in the best type of that class its Sites allow. A
type the faction has no Site for is skipped (`recruitment.recruit_limit` reads 0), so a realm without a barracks, a
range or a stable fields levy alone -- which holds a line and cannot press an attack (a named limit, HANDOFF_MB).
An army that would come to fewer than `BLOCK_SIZE` troops is not raised at all (it routs at once). A group of fewer than `UNIT_ROUT_FLOOR` troops is not raised: it would rout at the first check, and
its room goes to the levy.

[canonical: none -- every share and the type order are this module's; the troop types, their roles and the floors are
the registry's and `config.py`'s. Revert: a faction's army is whatever its leader orders.]
"""
from __future__ import annotations

from modules.mass_battle.armies import UNIT_CAP
from modules.mass_battle.armyrecord import DEFAULT_FOOTING, FOOTING_SHARE, cohort_claims, deal, units_to_form
from modules.mass_battle.config import BLOCK_SIZE, UNIT_ROUT_FLOOR
from modules.mass_battle.orderofbattle import doctrine_orders
from modules.mass_battle.troop_types import table
from modules.mass_battle.troop_types.recruitment import recruit_limit, under_arms_cap

__all__ = ['ROLE_OF', 'plan']

#: type -> the role its unit takes, from `roles_for(type)`: a plain line for the heavy foot, volleys for the
#: bows, the flank for the horse, the reserve for the levy ([ASSUMPTION; medium; Jordan to correct; revert: 'Hold', B22.32's reading of a levy as a standing line: the preset army with sites then wins 1 of 16 seeds against a town's levy where it won 14 of 16 with Reserve, `test_army_menu_presets`]). None is a plain Line.
ROLE_OF = {
    'heavy_infantry': None, 'spearmen': None, 'pike': None, 'light_infantry': None,
    'crossbow': 'Support', 'archers': 'VolleyLine', 'sling': 'Support', 'skirmishers': 'Skirmish',
    'knights_templar': 'Support', 'cavalry': 'Flanker', 'light_cavalry': 'Flanker',
    'levy': 'Reserve',
}


def plan(q) -> tuple:
    """THE ENTRY (`mass_battle.army_preset`, a `query` composition row): `((verb, payload), ...)` that raise and organise
    an army for `q.faction`, in the order they must be given. `payload` carries everything but the army's `subject`,
    which the host adds. `q` is `engine/season/queries/inputs.py::ArmyPresetQuery`: `faction`, `cohorts`
    (`((cohort id, weight, {site kind: condition}), ...)`, those the faction may raise), `full` (the condition scale)
    and `others` (the other armies' records, whose claims on a cohort count against it). An empty plan means the
    faction can raise nobody."""
    cohorts = sorted(q.cohorts)
    footing = FOOTING_SHARE[DEFAULT_FOOTING]             # peace; W6: an army is raised to its peace strength, so a war has someone to recruit
    shares = table.doctrine_shares(q.doctrine)
    given = {c: cohort_claims(None, q.others, c) for c, _w, _s in cohorts}
    raised: list = []                                   # (cohort, type, count) in the order asked for

    def room(c, w, sites, t):
        return recruit_limit(t, w, sites, given[c], q.full)

    def take(c, t, n):
        given[c][t] = given[c].get(t, 0) + n
        raised.append((c, t, n))

    # Each class in turn, and from EVERY cohort its share of that cohort's cap (a cohort's people are split across the
    # arms, so a class filled from the first cohorts alone would leave the later classes nothing to stand on). A trial pass
    # sees what the class WOULD raise; a type that comes to less than a unit can stand on is dropped, then the real
    # pass. `given` is restored between, so both passes see the same rooms.
    for _cls, share, types in shares:
        trial = []
        snapshot = {c: dict(g) for c, g in given.items()}
        for c, w, sites in cohorts:
            want = int(under_arms_cap(w) * share * footing)
            for t in types:
                n = min(want, room(c, w, sites, t))
                if n > 0:
                    trial.append((c, t, n))
                    given[c][t] = given[c].get(t, 0) + n
                    break
        for c, snap in snapshot.items():
            given[c].clear()
            given[c].update(snap)
        by_t: dict = {}
        for _c, t, n in trial:
            by_t[t] = by_t.get(t, 0) + n
        for c, t, n in trial:
            if by_t[t] >= UNIT_ROUT_FLOOR:
                take(c, t, n)
    # The levy takes the rest of every cohort's peace strength, as the reserve, if it comes to a standing unit.
    levy = []
    for c, w, sites in cohorts:
        n = min(room(c, w, sites, 'levy'), int(under_arms_cap(w) * footing) - sum(m for k, _t, m in raised if k == c))
        if n > 0:
            levy.append((c, 'levy', n))
    if sum(n for _c, _t, n in levy) >= UNIT_ROUT_FLOOR:
        for c, t, n in levy:
            take(c, t, n)
    if not raised:
        return ()
    if sum(n for _c, _t, n in raised) < BLOCK_SIZE:       # `armyrecord.options` calls this `army_routs`: not worth raising
        return ()
    order = [x for _k, _s, ts in shares for x in ts] + ['levy']        # the doctrine's order, the reserve last
    types = sorted({t for _c, t, _n in raised}, key=order.index)
    cmds = [('recruit', {'cohort': c, 'troop_type': t, 'count': n}) for c, t, n in raised]
    totals = {t: sum(n for _c, k, n in raised if k == t) for t in types}
    new_units = units_to_form(totals, {}, UNIT_CAP)     # W6: each type cut under the ceiling; what the cap leaves no unit for waits trained
    names = {t: [t if k == 0 else f'{t}-{k + 1}' for k in range(new_units.count(t))] for t in types}
    for t in types:
        role = ROLE_OF[t]
        cmds += [('form_unit', {'name': nm, 'troop_type': t, **({'role': role} if role else {})}) for nm in names[t]]
    for t in types:
        cmds += [('assign_troops', {'name': nm, 'cohort': c, 'count': n})
                 for nm, c, n in deal([(nm, 0, 0) for nm in names[t]], [(c, n) for c, k, n in raised if k == t])]
    for t in types:                                     # B20.10: the doctrine's orders, each unit by the row of its class (`balanced` has none: no command)
        post, orders = doctrine_orders(q.doctrine, t)
        if orders:
            cmds += [('order_unit', {'name': nm, 'standing_orders': orders, **({'post': post} if post else {})}) for nm in names[t]]
    return tuple(cmds)
