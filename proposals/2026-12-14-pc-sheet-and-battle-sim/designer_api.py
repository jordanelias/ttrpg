"""designer_api.py — the call surface of the interactive designers (`designer.html.tmpl`), and nothing else.

Every function takes and returns JSON text, so a page can call it through Pyodide and a script can call it natively: the SAME code runs in both, which is how the page
is checked (`designer_build.py --check` compares a native result with the browser's). No rule lives here: each function wraps `designs.py`, the one owner of the
weapon and ability designers, and the engine `designs.py` installs into. A design arrives as the spec `designs.json` holds (parts, geometry, hands, head; or lever,
op, value, opens, needs, skill, req), is laid into the engine for the call (`designs.installed`) and taken out again.

    catalog()                          what a form needs: the roster as starting points, levers and their bands, gates, capabilities, traditions, references
    weapon_check(spec)                 refusals, and what the parts fix                              (no fight)
    weapon_evaluate(spec)              the engine's figures, capabilities, family, who can practise it (no fight)
    weapon_fight(spec, ref, n)         the design against one reference weapon, n paired seeds, both orders
    ability_check(spec)                refusals, and what the primitives fix                         (no fight)
    ability_measure(spec, weapon, n)   the ability held against the same fighter untaught, on one weapon, n paired seeds
    ability_suite_check(spec)          the suite's own whole-suite check with the design in its slot (slow: it fights)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import designs as D  # noqa: E402

WID, AID = 'custom', 'custom_ability'


def _out(x):
    return json.dumps(x, sort_keys=True, default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else list(o))


def catalog():
    S, V, WPN = D.SUITE, D.V, D.WPN
    ws = {}
    for n in D.ROSTER_WEAPONS:
        r = WPN.WEAPONS[n]
        ws[n] = dict(parts=D.parts_of(r), geometry=r['geometry'], hands=r['hands'], head=r['head'], hafted_class=r['wclass'] if r['wclass'] != 'bladed' else None,
                     modes=bool(r.get('mode_elements')), reach_adj=r.get('reach_adj', 0), caps=sorted(S.CAPS[n]), family=S.FAMILY[n])
    mats = sorted({p['material'] for r in WPN.WEAPONS.values() for k in ('elements', 'guards') for p in r.get(k, ())})
    guards = sorted({g['type'] for r in WPN.WEAPONS.values() for g in r.get('guards', ())})
    levers = {k: dict(status=S.lever_status(k), axis=S.LEVER_SKILL.get(k), heavy=k in S.HEAVY, bands=D.value_bands(k)) for k in sorted(set(S.LEVERS_LIVE) | set(S.LEVERS_NEW))}
    trads = {t: dict(title=v[0], home=v[1], needs=sorted(v[2]), rep=v[3]) for t, v in S.TRADITIONS.items()}
    abs_ = {a: dict(tradition=v['tradition'], role=v['role'], lever=v['lever'], op=v['op'], value=v['value'], opens=list(v['opens']), needs=sorted(v['needs']),
                    skill=list(v['skill']) if v['skill'] else None, req=list(v['req']), text=v['text']) for a, v in S.ABILITIES.items() if not v.get('variant_of')}
    return _out(dict(weapons=ws, heads=sorted(V.HEADS - {V.HEAD_CUT}), materials=mats, guard_types=guards, part_keys={k: sorted(v) for k, v in D.PART_KEYS.items()},
                     geometry_keys=['curvature', 'point_concentration', 'cross_section', 'edge_keenness', 'strike_concentration'],
                     levers=levers, gates={k: v['does'] for k, v in S.ACTIONS.items()}, capabilities=sorted(set().union(*S.CAPS.values())), traditions=trads,
                     abilities=abs_, skill_axes=sorted(S.SKILL_AXES), tiers=sorted(S.TIER), references=list(D.REFERENCES), measure=D.DESIGNS['_measure'],
                     derive=dict(D.DER), rules=D.RULES))


def weapon_check(spec):
    spec = {**json.loads(spec), 'id': WID}
    probs = D.weapon_problems(spec)
    out = dict(problems=probs, derived=None)
    try:
        out['derived'] = D.derived_fields(spec['parts'])
    except (KeyError, ValueError, TypeError, StopIteration):
        pass
    if not probs:
        out['head_neighbours'] = D.head_neighbours(spec['geometry'])
    return _out(out)


def weapon_evaluate(spec):
    spec = {**json.loads(spec), 'id': WID}
    probs = D.weapon_problems(spec)
    if probs:
        return _out(dict(problems=probs))
    S = D.SUITE
    with D.installed(weapons={WID: spec}, abilities={}):
        f = D.weapon_figures(WID)
        roster = {k: D.weapon_figures(k) for k in D.ROSTER_WEAPONS if k != WID}
        keys = ('reach', 'mass', 'pob_cm')
        span = {k: (max(r[k] for r in roster.values()) - min(r[k] for r in roster.values())) or 1 for k in keys}
        near = sorted(roster, key=lambda r: sum(((roster[r][k] - f[k]) / span[k]) ** 2 for k in keys))[:3]
        pr = [t for t in S.TRADITIONS if S.TRADITIONS[t][2] <= S.CAPS[WID]]
        unlocks = [a for a, v in S.ABILITIES.items() if v['tradition'] in pr and v['needs'] <= S.CAPS[WID] and not v['needs'] <= S.CAPS['longsword']]
        rng = D.RULES['range']['reach_long'] if 'reach_long' in f['caps'] else D.RULES['range']['default']
    return _out(dict(problems=[], figures=f, near=near, practise=[dict(id=t, title=S.TRADITIONS[t][0]) for t in pr], unlocks=unlocks, range=rng))


def weapon_fight(spec, ref, n):
    spec = {**json.loads(spec), 'id': WID}
    if D.weapon_problems(spec) or ref not in D.REFERENCES:
        return _out(dict(error='refused or unknown reference'))
    with D.installed(weapons={WID: spec}, abilities={}):
        mean = D.fight_pair(dict(weapon=WID), dict(weapon=ref), int(n), f"d:{WID}:{ref}")
    return _out(dict(ref=ref, n=int(n), mean=mean))


def ability_check(spec):
    spec = json.loads(spec)
    probs = D.ability_problems(AID, spec)
    return _out(dict(problems=probs, derived=D.ability_derived(spec) if not any('missing' in p or 'neither' in p for p in probs) else None))


def ability_measure(spec, weapon, n):
    spec = json.loads(spec)
    if D.ability_problems(AID, spec):
        return _out(dict(error='refused'))
    if D.SUITE.lever_status(spec.get('lever')) != 'LIVE':
        return _out(dict(paper=True))
    w, d, fl = D.measure_on(AID, spec, weapon, int(n))
    return _out(dict(weapon=w, n=int(n), d=d, flips=fl))


def ability_suite_check(spec):
    spec = json.loads(spec)
    if D.ability_problems(AID, spec):
        return _out(dict(error='refused'))
    return _out(dict(failures=D.suite_check_with(AID, spec)))
