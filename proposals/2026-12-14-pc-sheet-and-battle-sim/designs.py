"""designs.py — the WEAPON DESIGNER and the ABILITY DESIGNER, and the one install that lets a sheet or the battle simulator use what they make.
PROPOSED, NOT WIRED. Both read `designs.json`; neither writes anything outside this directory; both end in a plain-language report.

A DESIGN IS A RECORD OF PRIMITIVES, NEVER A NUMBER FOR A RESULT. The weapon designer takes what a weapon IS in the engine's own record: located, materialed
parts (striking elements, guards, a haft, a pommel or butt: position, extent, mass), the five geometry primitives, the grip count, and the head token (which the
engine calls an authoring judgment). Everything the parts fix (head length, grip length, mass, bladed or hafted, hand-protection) is DERIVED from them by one
rule each, and each rule is checked against the whole roster (`--derive`). It then builds the same record `modules/combat/weapons.py` holds for every roster
weapon, bakes it as that file's import loop does, and lets the ENGINE say what it is
(reach, balance, heft, handling, spine, edges, capabilities, family, who can practise it). The ability designer takes a lever, an op and a value
inside #679's grammar and lets #679's own `suite.py --check` say whether it conforms. Both then FIGHT the design against references on paired seeds
(the same instrument as `suite.py --measure` and `probe.py`) and place it among the roster: a design is judged by what it does, not by what it claims.

THE INSTALL (`installed`): the engine's tables are process-wide dicts, so a design is laid into this process's copy and taken out on exit (nothing is
written to disk), as `suite.py --check` does for its abilities. A designed weapon joins `weapons.WEAPONS`, `weapons.GEOMETRY`, the carry rule's
weapon table and the suite's capability and family tables; a designed ability joins the suite's tables as a VARIANT (an extra learnable ability in its
tradition, leaving the suite's own four untouched) and, where its lever is live, the engine's ability tables.

WHAT THE DESIGNERS DO NOT DO: a weapon with a second fight-mode (`mode_elements`) or a half-sword grip is not designable here (each needs a second
record or a mapping in `weapons.py`); a designed weapon with `grippable` is refused rather than shown a capability that would act on nothing.

    python -I designs.py --check               the shipped designs conform, install and fight; the generated report equals what --md prints
    python -I designs.py --derive              each derivation rule against the whole roster
    python -I designs.py --weapon ID           the weapon report (engine figures, neighbours, who can practise it, its rank against the roster)
    python -I designs.py --ability ID          the ability report (the suite's own check on the swapped suite, and the fight measure)
    python -I designs.py --md                  `03_designs.md`
"""
import contextlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'systems', 'combat', 'combat_engine_v1', 'workbench'))

from engine.dice_engine import draw as KD                 # noqa: E402
from engine.substrate import combat_kit as CK             # noqa: E402
from modules.combat import ability_primitives as AP       # noqa: E402
from modules.combat import combat_systems as SYS          # noqa: E402
from modules.combat import geometry as GEO                # noqa: E402
from modules.combat import vocabulary as V                # noqa: E402
from modules.combat import weapon_physics as WP           # noqa: E402
from modules.combat import weapons as WPN                 # noqa: E402
from modules.combat import wrapper as W                   # noqa: E402
from modules.combat.combatant import Combatant            # noqa: E402
from modules.combat.config import CFG                     # noqa: E402


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SUITE = _load(os.path.join(HERE, '..', '2026-12-14-pc-tradition-suite', 'suite.py'), 'tradition_suite')   # #679's data owner, read not restated
with open(os.path.join(HERE, 'designs.json')) as _fh:
    DESIGNS = json.load(_fh)
with open(os.path.join(HERE, 'scenario.json')) as _fh:
    SCENARIO = json.load(_fh)
RULES = SCENARIO['rules']
ROSTER_WEAPONS = tuple(SUITE._WEAPONS)                    # the 50 weapon records the suite partitions (a half-sword form is a grip, not a weapon)
REFERENCES = tuple(DESIGNS['_measure']['references'])     # the opponents a weapon design is fought against
BAKED = ('gap', 'geo', '_derived', 'hand_guard', 'blade_guard')


# ══ THE WEAPON DESIGNER ═══════════════════════════════════════════════════════════════════════════════════════════
DER = DESIGNS['_derive']
PART_KEYS = {'element': {'x_m', 'mass_kg', 'extent_m', 'orient_deg', 'material'}, 'guard': {'x_m', 'mass_kg', 'extent_m', 'orient_deg', 'material', 'type'},
             'haft': {'x_m', 'mass_kg', 'extent_m'}, 'pommel': {'x_m', 'mass_kg'}, 'butt': {'x_m', 'mass_kg'}}


def parts_of(rec):
    """A roster or designed record as the flat part list a design is written in (`kind` + the part's own fields)."""
    return ([dict(kind='element', **e) for e in rec['elements']] + [dict(kind='guard', **g) for g in rec.get('guards', [])] + [dict(kind='haft', **rec['haft'])] +
            [dict(kind=k, **rec[k]) for k in ('pommel', 'butt') if k in rec])


def derived_fields(parts):
    """What the parts alone fix, by one rule each (x = 0 at the working hand, + toward the tip): `head_len` is the farthest tip of any striking element;
    `grip_len` the farthest point behind the hand (the haft's rear end, or a pommel or butt); `mass` the sum of the parts; `hafted` whether the haft runs
    beyond the grip; `hilt` the hand-protection (a hafted weapon, or a bladed one with no guard or a head no longer than the dagger limit, has none;
    a ring, shell or crescent guard is compound; any other guard is simple). The rules are fitted to the roster and checked against it (`derivation_check`)."""
    els = [p for p in parts if p['kind'] == 'element']
    haft = next(p for p in parts if p['kind'] == 'haft')
    guards = [p for p in parts if p['kind'] == 'guard']
    tip = max(e['x_m'] + e['extent_m'] / 2 for e in els)
    grip = -min([haft['x_m'] - haft['extent_m'] / 2] + [p['x_m'] for p in parts if p['kind'] in ('pommel', 'butt')])
    hafted = haft['extent_m'] > grip + DER['length_tol_m']
    if hafted: hilt = V.HILT_NONE
    elif {g['type'] for g in guards} & set(DER['compound_guard_types']): hilt = V.HILT_COMPOUND
    elif not guards or tip <= DER['hilt_none_max_head_len_m']: hilt = V.HILT_NONE
    else: hilt = V.HILT_SIMPLE
    return dict(head_len=round(tip, 4), grip_len=round(grip, 4), mass=round(sum(p['mass_kg'] for p in parts), 4), hafted=hafted, hilt=hilt)


def weapon_record(spec):
    """The located-part record for one weapon design: its parts as written, the five geometry primitives and the grip count, with `head_len`, `grip_len`,
    `mass`, `hilt` and the bladed-or-hafted class taken from the parts (`derived_fields`). Only the head token (the engine calls it an authoring judgment) and,
    for a hafted weapon, which hafted class it is (`hafted_class`, default `hafted_tip`) are stated."""
    parts, d = spec['parts'], derived_fields(spec['parts'])
    rec = dict(head_len=d['head_len'], grip_len=d['grip_len'], mass=d['mass'], hands=spec['hands'], head=spec['head'], hilt=d['hilt'],
               wclass=spec.get('hafted_class', 'hafted_tip') if d['hafted'] else 'bladed', geometry=dict(spec['geometry']),
               elements=[{k: v for k, v in p.items() if k != 'kind'} for p in parts if p['kind'] == 'element'],
               haft={k: v for k, v in next(p for p in parts if p['kind'] == 'haft').items() if k != 'kind'})
    for k in ('guard', 'pommel', 'butt'):                       # a part kind the weapon lacks leaves no key, as in the roster
        found = [{x: v for x, v in p.items() if x != 'kind'} for p in parts if p['kind'] == k]
        if found: rec[k + 's' if k == 'guard' else k] = found if k == 'guard' else found[0]
    if spec.get('reach_adj'): rec['reach_adj'] = spec['reach_adj']
    return rec


def weapon_problems(spec):
    """Every refusal of a weapon design, as strings: the parts' shape, the record's schema (`weapons.py`'s docstring and its build assertions) and the
    physical sanity a derivation would otherwise hide (a part outside the weapon, a fractional mass)."""
    p, bad = [], lambda m: p.append(f"{spec.get('id', '?')}: {m}")
    wid = spec.get('id', '')
    if not wid.isidentifier() or wid.endswith('_halfsword'): bad("id must be a plain identifier and not a half-sword form")
    if wid in WPN.WEAPONS and wid not in DESIGNS['weapons']: bad("id collides with a roster weapon")
    parts = spec.get('parts', [])
    kinds = [x.get('kind') for x in parts]
    if set(kinds) - set(PART_KEYS): bad(f"unknown part kind(s) {sorted(set(kinds) - set(PART_KEYS), key=str)}")
    if kinds.count('haft') != 1 or kinds.count('element') < 1 or kinds.count('pommel') > 1 or kinds.count('butt') > 1: bad("a weapon is one haft, one or more striking elements, and at most one pommel and one butt")
    for x in parts:
        miss = PART_KEYS.get(x.get('kind'), set()) - set(x)
        if miss: bad(f"a {x.get('kind')} part lacks {sorted(miss)}")
    if p: return p
    rec, d = weapon_record(spec), derived_fields(parts)
    if spec['head'] not in V.HEADS - {V.HEAD_CUT}: bad(f"head {spec['head']} is not a native head token")
    if 'hafted_class' in spec and not d['hafted']: bad("`hafted_class` is for a hafted weapon; the haft ends at the grip, so this one is bladed")
    if rec['wclass'] not in ('bladed', 'hafted_tip', 'hafted_block'): bad(f"class {rec['wclass']}")
    if rec['hands'] not in (1, 2): bad("hands must be 1 or 2")
    if spec.get('grippable'): bad("grippable (a half-sword grip) needs a second record and a `HALFSWORD_FORM` row in weapons.py; not designable here")
    g = rec['geometry']
    if set(g) != {'curvature', 'point_concentration', 'cross_section', 'edge_keenness', 'strike_concentration'} or not all(0 <= v <= 1 for v in g.values()): bad("geometry must be the five primitives, each 0-1")
    haft = rec['haft']
    if not haft['x_m'] - haft['extent_m'] / 2 < 0 <= haft['x_m'] + haft['extent_m'] / 2 + DER['length_tol_m']: bad("the haft must run through the working hand (x = 0)")
    if any(x['x_m'] > 0 for x in parts if x['kind'] in ('pommel', 'butt')): bad("a pommel or butt lies behind the hand")
    edged = [e for e in rec['elements'] if e.get('edges')]
    for e in edged:
        ed = e['edges']
        if ed['sides'] not in (0, 1, 2): bad("edges.sides must be 0, 1 or 2")
        if ed['sides'] == 0 and g['edge_keenness'] > 0.1: bad("an edgeless element must have edge_keenness <= 0.1 (test_combat_edges)")
        if ed.get('false_edge_frac', 0) > 0 and ed['sides'] != 1: bad("a false edge needs a single-edged blade (sides = 1)")
    if spec['head'] == V.HEAD_BLUNT and edged: bad("a blunt head carries no edges row (no element has one; a weapon with an edged and a blunt element needs `mode_elements`, not designable here)")
    if spec['head'] != V.HEAD_BLUNT and not edged: bad("a cutting or thrusting head needs an `edges` row on a striking element")
    if spec['head'] == V.HEAD_BLUNT and not d['hafted']: bad("a blunt head sits on a haft that runs beyond the grip (every blunt roster weapon is hafted)")
    if rec['wclass'] == 'hafted_block' and spec['head'] != V.HEAD_BLUNT: bad("hafted_block is the blunt-headed class")
    if min(x['mass_kg'] for x in parts if x['kind'] in ('element', 'haft')) <= 0: bad("the striking element and the haft need mass")
    if not 0.2 <= rec['mass'] <= 8: bad(f"total mass {rec['mass']} kg is outside 0.2-8")
    if not 0.1 <= rec['head_len'] <= 3 or not 0.05 <= rec['grip_len'] <= 1.2: bad("head or grip length is outside 0.1-3 m and 0.05-1.2 m")
    return p


def derivation_check():
    """Each `derived_fields` rule against every roster record (the half-sword forms are grips, not weapons): `{field: [weapons it does not reproduce]}`, plus the
    two laws `weapon_problems` enforces (a blunt head is hafted; with no `mode_elements`, a head is blunt exactly when no element carries an edges row)."""
    miss = {k: [] for k in ('head_len', 'grip_len', 'mass', 'hafted', 'hilt', 'law_blunt_hafted', 'law_blunt_edgeless')}
    tol = DER['length_tol_m']
    for n, r in WPN.WEAPONS.items():
        if n.endswith('_halfsword') or n in DESIGNS['weapons']: continue
        d = derived_fields(parts_of(r))
        if abs(d['head_len'] - r['head_len']) > tol: miss['head_len'].append(n)
        if abs(d['grip_len'] - r['grip_len']) > tol: miss['grip_len'].append(n)
        if abs(d['mass'] - r['mass']) > tol: miss['mass'].append(n)
        if d['hafted'] != (r['wclass'] != 'bladed'): miss['hafted'].append(n)
        if d['hilt'] != r['hilt']: miss['hilt'].append(n)
        if r['head'] == V.HEAD_BLUNT and r['wclass'] == 'bladed': miss['law_blunt_hafted'].append(n)
        if not r.get('mode_elements') and (r['head'] == V.HEAD_BLUNT) != (not any(e.get('edges') for e in r['elements'])): miss['law_blunt_edgeless'].append(n)
    return miss


def head_neighbours(spec_geometry, exclude=()):
    """The roster weapons whose five geometry primitives lie nearest a design's, as `[(weapon, head)]`: a cross-check on the stated head token, not a derivation
    (the roster's tokens are not a function of the geometry: a greatsword is `straight_cut` and a longsword `cut_thrust` on near-equal geometry)."""
    ks = ('curvature', 'point_concentration', 'cross_section', 'edge_keenness', 'strike_concentration')
    near = sorted((n for n, r in WPN.WEAPONS.items() if not n.endswith('_halfsword') and n not in DESIGNS['weapons'] and n not in exclude),
                  key=lambda n: sum((WPN.WEAPONS[n]['geometry'][k] - spec_geometry[k]) ** 2 for k in ks))
    return [(n, WPN.WEAPONS[n]['head']) for n in near[:DER['head_neighbours']]]


def bake(rec):
    """Bake one record as `weapons.py`'s import loops bake the roster (geometry surface, mass-family statistics, then the two guard sums). This is a
    one-record copy of that module's module-level loops (which have no function to call): a second owner, named here, owed a `bake(record)` in weapons.py."""
    rec = {k: v for k, v in rec.items() if k not in BAKED}
    b = GEO.bake(rec['geometry'])
    rec['gap'], rec['geo'] = b['gap'], b
    rec['_derived'] = WP.derive(rec)
    rec['hand_guard'] = round(WP.hand_guard(rec), 4)
    rec['blade_guard'] = round(WP.blade_guard(rec), 4)
    return rec


# ══ THE INSTALL ═══════════════════════════════════════════════════════════════════════════════════════════════════
@contextlib.contextmanager
def installed(designs=True, weapons=None, abilities=None):
    """Lay into this process's copy of the engine's tables (and take out again on exit): the suite's LIVE-lever abilities (as suite.py's own checks do);
    with `designs`, every designed weapon and every designed ability (as a variant): those of `designs.json`, or `weapons` / `abilities` (`{id: spec}`) where given. Re-entrant; nothing is written to disk."""
    saved = dict(ab=dict(AP.ABILITIES), kit={k: list(v) for k, v in AP.TRADITION_KIT.items()}, w=dict(WPN.WEAPONS), geo=dict(WPN.GEOMETRY),
                 ck=dict(CK._WEAPON_RECORDS), caps=dict(SUITE.CAPS), fam=dict(SUITE.FAMILY), wl=list(SUITE._WEAPONS), sab=dict(SUITE.ABILITIES))
    try:
        if designs:
            for wid, spec in (DESIGNS['weapons'] if weapons is None else weapons).items():
                if spec.get('expect') == 'fail': continue   # a design meant to be refused is never installed
                rec = bake(weapon_record({**spec, 'id': wid}))
                WPN.WEAPONS[wid], WPN.GEOMETRY[wid] = rec, rec['geometry']
                CK._WEAPON_RECORDS[wid] = {k: v for k, v in rec.items() if k not in BAKED}
                SUITE.CAPS[wid], SUITE.FAMILY[wid] = SUITE.capabilities(wid), SUITE.family(wid)
                SUITE._WEAPONS[:] = sorted(set(SUITE._WEAPONS) | {wid})
            for aid, spec in (DESIGNS['abilities'] if abilities is None else abilities).items():
                if spec.get('expect') != 'fail':
                    SUITE.ABILITIES[aid] = ability_entry(aid, spec)
        for aid, a in SUITE.ABILITIES.items():
            if SUITE.lever_status(a['lever']) == 'LIVE' and aid not in AP.ABILITIES:
                AP.ABILITIES[aid] = dict(tradition=a['tradition'], grade='SUITE', lever=a['lever'], op=a['op'], value=a['value'], desc=a['text'])
                AP.TRADITION_KIT.setdefault(a['tradition'], []).append(aid)
        yield
    finally:
        for tbl, key in ((AP.ABILITIES, 'ab'), (WPN.WEAPONS, 'w'), (WPN.GEOMETRY, 'geo'), (CK._WEAPON_RECORDS, 'ck'), (SUITE.CAPS, 'caps'), (SUITE.FAMILY, 'fam'), (SUITE.ABILITIES, 'sab')):
            tbl.clear(); tbl.update(saved[key])
        AP.TRADITION_KIT.clear(); AP.TRADITION_KIT.update(saved['kit'])
        SUITE._WEAPONS[:] = saved['wl']


# ══ THE ABILITY DESIGNER ══════════════════════════════════════════════════════════════════════════════════════════
# An ability is written in #679's own primitives: the lever it moves, the op and value, the gates it opens, the weapon capabilities it needs, a skill tier,
# the abilities it requires, and the tradition (taken from the requirement where there is one). Its ROLE comes from the depth of its requirement chain, its
# skill AXIS from the axis its lever's own site reads, and its label from the lever and value; each rule is checked against the suite's 52 (`ability_derivation_check`).
def value_bands(lever):
    """The placement ranges a value may take on `lever`, as `[(op, low, high)]`: the five heavy levers take a factor 1.03-1.15; every other lever an additive
    0.10-0.25, an amplifier 1.15-1.60 or a mitigator 0.40-0.90 (`suite.check`'s own rule, read there and restated here so a design can be refused without a fight)."""
    if lever is None: return []
    return [('*', 1.03, 1.15)] if lever in SUITE.HEAVY else [('+', 0.10, 0.25), ('*', 1.15, 1.60), ('*', 0.40, 0.90)]


def chain_depth(spec, known=None):
    """Depth of a design's requirement chain: 1 with none, else 1 + the deepest requirement (`suite.depth`'s rule, for a spec not yet in the suite)."""
    known = known or SUITE.ABILITIES
    return 1 + max((SUITE.depth(r) for r in spec.get('req', ()) if r in known), default=0)


def ability_derived(spec):
    """What the primitives fix: the tradition (a requirement's), the role (F, D or K by chain depth), the skill (axis from the lever, or stated for a gate-only
    ability, with the stated tier), the label, the status of its lever, and the weapons it can act on."""
    req = [r for r in spec.get('req', ()) if r in SUITE.ABILITIES]
    trad = SUITE.ABILITIES[req[0]]['tradition'] if req else spec.get('tradition')
    lever, tier = spec.get('lever'), spec.get('skill_tier')
    axis = SUITE.LEVER_SKILL.get(lever) if lever else (spec.get('skill') or [None])[0]
    if not lever and spec.get('skill'): tier = spec['skill'][1]
    skill = (axis, tier) if axis and tier else None
    d = chain_depth(spec)
    bits = ([f"{lever} {spec['op']}{spec['value']}"] if lever else []) + [f"opens {o}" for o in spec.get('opens', ())]
    needs = set(SUITE.TRADITIONS[trad][2]) | set(spec.get('needs', ())) if trad in SUITE.TRADITIONS else set()
    return dict(tradition=trad, role='FDK'[min(d, 3) - 1], depth=d, skill=skill, label=', '.join(bits) or 'nothing',
                lever_status=SUITE.lever_status(lever) if lever else None,
                usable=[w for w in SUITE._WEAPONS if needs <= SUITE.CAPS[w]] if needs else [])


def ability_entry(aid, spec):
    """One ability design as the suite's own record (`suite._ab`'s fields), the derived fields filled from the primitives."""
    d = ability_derived(spec)
    return dict(tradition=d['tradition'], role=d['role'], lever=spec.get('lever'), op=spec.get('op'), value=spec.get('value'), opens=tuple(spec.get('opens', ())),
                needs=set(spec.get('needs', ())), skill=d['skill'], req=tuple(spec.get('req', ())), text=spec.get('note') or d['label'], variant_of=spec.get('replaces'))


def ability_problems(aid, spec):
    """Every refusal that needs no fight: the primitives' shape and `suite.check`'s per-ability rules (restated here so a design can be refused at once;
    `ability_derivation_check` shows they accept all 52 suite abilities), and the slot (`replaces` must be an ability of the same tradition and role).
    The suite's whole-suite check, which fights, is `suite_check_with`."""
    p, bad = [], lambda m: p.append(f"{aid}: {m}")
    if aid in SUITE.ABILITIES and aid not in DESIGNS['abilities']: bad("id collides with a suite ability")
    if aid in AP.ABILITIES and AP.ABILITIES[aid].get('grade') != 'SUITE': bad("id collides with an engine ability")
    if not aid.isidentifier(): bad("id must be a plain identifier")
    lever, op, value = spec.get('lever'), spec.get('op'), spec.get('value')
    opens = tuple(spec.get('opens', ()))
    if lever is None and not opens: bad("an ability moves a lever or opens a gate; this does neither")
    if lever is not None and SUITE.lever_status(lever) == 'MISSING': bad(f"lever {lever} is neither live nor specified")
    if lever is not None and (op is None or value is None): bad("a lever effect needs an op and a value")
    if lever is None and (op is not None or value is not None): bad("a gate-only ability has no op or value")
    if any(o not in SUITE.ACTIONS for o in opens): bad(f"unknown gate in {sorted(opens)}; the four are {sorted(SUITE.ACTIONS)}")
    if lever is not None and op is not None and value is not None and not any(o == op and lo <= value <= hi for o, lo, hi in value_bands(lever)):
        bad(f"value {op}{value} is outside the placement range for `{lever}`: " + ', '.join(f"{o}{lo}-{hi}" for o, lo, hi in value_bands(lever)))
    req = list(spec.get('req', ()))
    if any(r not in SUITE.ABILITIES for r in req): bad(f"requirement not in the suite: {[r for r in req if r not in SUITE.ABILITIES]}")
    d = ability_derived(spec) if not p else None
    if d is None: return p
    if not d['tradition'] or d['tradition'] not in SUITE.TRADITIONS: bad("a tradition is needed (taken from a requirement, or stated)")
    elif any(SUITE.ABILITIES[r]['tradition'] != d['tradition'] for r in req if r in SUITE.ABILITIES): bad("requirements must all be of one tradition")
    if d['depth'] > 3: bad(f"requirement chain depth {d['depth']} is deeper than 3")
    if spec.get('needs') and not set(spec['needs']) <= set().union(*SUITE.CAPS.values()): bad(f"unknown weapon capability in {sorted(spec['needs'])}")
    if d['tradition'] in SUITE.TRADITIONS and not d['usable']: bad("no roster weapon can practise this tradition with these needs: it could never act")
    ax = SUITE.LEVER_SKILL.get(lever) if lever else None
    if lever and spec.get('skill_tier') and not ax: bad(f"`{lever}` has no skill axis its site reads, so it takes no skill tier")
    if lever and spec.get('skill'): bad("`skill` is for a gate-only ability; a lever ability takes `skill_tier` and its axis comes from the lever")
    if not lever and spec.get('skill') and (spec['skill'][0] not in SUITE.SKILL_AXES or spec['skill'][1] not in SUITE.TIER): bad(f"bad skill {spec['skill']}")
    if d['skill'] and d['skill'][1] not in SUITE.TIER: bad(f"skill tier {d['skill'][1]} is not one of {sorted(SUITE.TIER)}")
    if 'grab_open' in opens and d['usable'] and not any('short' not in SUITE.CAPS[w] for w in d['usable']): bad("grab_open is already open on every weapon it acts on")
    if 'replaces' not in spec: bad("`replaces` names the suite ability this one takes the place of")
    else:
        old = SUITE.ABILITIES.get(spec['replaces'])
        if old is None or old['tradition'] != d['tradition'] or old['role'] != d['role']:
            bad(f"`replaces` must name an ability of {d['tradition']} in role {d['role']} (the role is fixed by the requirement chain: depth {d['depth']})")
        owners = sorted(h for h, n in SUITE.LINEAGE.items() if n == spec['replaces'])
        if owners: bad(f"`{spec['replaces']}` is the suite's lineage target of {', '.join(owners)} (a live authored ability); replacing it orphans that lineage (suite.py's own check would crash on it)")
    return p


def ability_derivation_check():
    """Each ability rule against the suite's 52: `{rule: [abilities not reproduced]}` (role by chain depth; skill axis equals the lever's; the shape and value rules
    accept it). The shape rules are run on each suite ability as if it were a design replacing itself."""
    miss = {'role_by_depth': [], 'skill_axis': [], 'ability_problems': []}
    for aid, a in SUITE.ABILITIES.items():
        if a.get('variant_of'): continue
        spec = dict(tradition=a['tradition'], lever=a['lever'], op=a['op'], value=a['value'], opens=list(a['opens']), needs=sorted(a['needs']), req=list(a['req']), replaces=aid)
        if a['skill']:
            spec['skill_tier' if a['lever'] else 'skill'] = a['skill'][1] if a['lever'] else list(a['skill'])
        d = ability_derived(spec)
        if d['role'] != a['role']: miss['role_by_depth'].append(aid)
        if d['skill'] != a['skill']: miss['skill_axis'].append(aid)
        pr = [m for m in ability_problems(aid, spec) if 'lineage target' not in m and 'collides' not in m]
        if pr: miss['ability_problems'].append(aid)
    return miss


def suite_check_with(aid, spec):
    """`suite.py --check` run on the suite with `aid` in the place of `spec['replaces']` (the suite's own whole-suite conformance: structure, one ability per
    lever, chain depth, skill axis, value range, lineage, distinctness, and every live-lever ability fought). The one failure that is not the design's is
    the generated tables file, which differs by construction, and is dropped. Returns the failures."""
    saved = dict(SUITE.ABILITIES)
    try:
        new = {}
        for k, v in saved.items():
            if k == spec['replaces']: new[aid] = ability_entry(aid, spec)
            else: new[k] = v
        real_tables, SUITE.tables = SUITE.tables, (lambda: '')   # the generated-tables comparison cannot run on a swapped suite (and raises where a lineage target is gone)
        SUITE.ABILITIES.clear(); SUITE.ABILITIES.update({k: (dict(v, req=tuple(aid if r == spec['replaces'] else r for r in v['req'])) if spec['replaces'] in v['req'] else v) for k, v in new.items()})
        return [f for f in SUITE.check() if not f.startswith('01_suite_tables.md')]
    finally:
        SUITE.tables = real_tables
        SUITE.ABILITIES.clear(); SUITE.ABILITIES.update(saved)


def fight_pair(a_kw, b_kw, seeds, tag):
    """Paired seeds, both orders: A's mean result (+1 win, 0 unresolved, -1 loss) over `2 * seeds` fights of `a_kw` against `b_kw`. `*_kw` are Combatant keywords."""
    tot = 0
    for s in range(seeds):
        for flip in (0, 1):
            key = KD.seeded(KD.H2(KD.H2('designs', 0), f"{tag}:{s}:{flip}"))
            A, B = Combatant('A', **a_kw), Combatant('B', **b_kw)
            r = W.fight(A, B, CFG, key) if not flip else -W.fight(B, A, CFG, key)
            tot += r
    return tot / (2 * seeds)


def measure_ability(aid, spec, seeds=None):
    """The ability's effect when held at level 1 by a fighter of its tradition against the same fighter untaught, on four weapons (its tradition's
    representative weapon and the reference set's first three), paired seeds. Returns [(weapon, d_score_pts, flip_pct)], or None where the ability
    acts on no live lever (a gate or a new lever: it cannot be measured, and says so)."""
    if SUITE.lever_status(spec.get('lever')) != 'LIVE':
        return None
    n = seeds or DESIGNS['_measure']['ability_seeds']
    trad = ability_derived(spec)['tradition']
    return [measure_on(aid, spec, w, n) for w in dict.fromkeys([SUITE.TRADITIONS[trad][3], *REFERENCES[:3]])]


def measure_on(aid, spec, w, n):
    """The ability held at level 1 by a fighter of its tradition against the same fighter untaught, both on weapon `w`, `n` paired seeds: `(w, d score in points,
    results that flip in %)`. The lever must be live."""
    trad = ability_derived(spec)['tradition']
    on = off = flips = 0
    with installed(designs=False):
        AP.ABILITIES[aid] = dict(tradition=trad, grade='SUITE', lever=spec['lever'], op=spec['op'], value=spec['value'], desc=ability_entry(aid, spec)['text'])
        AP.TRADITION_KIT.setdefault(trad, []).append(aid)
        for s in range(n):
            key = lambda: KD.seeded(KD.H2(KD.H2('designs', 1), f"{aid}:{w}:{s}"))
            r1 = W.fight(Combatant('A', weapon=w, tradition=trad, equipped={aid: 1}), Combatant('B', weapon=w), CFG, key())
            r0 = W.fight(Combatant('A', weapon=w, tradition=trad), Combatant('B', weapon=w), CFG, key())
            on += r1; off += r0; flips += r1 != r0
    return (w, (on - off) / n * 100, flips / n * 100)


def ability_report(aid):
    spec = DESIGNS['abilities'][aid]
    L, P = [], lambda s='': L.append(s)
    d = ability_derived(spec)
    P(f"### Ability `{aid}` — {spec.get('note') or d['label']}\n")
    old = SUITE.ABILITIES.get(spec.get('replaces'))
    P(f"- **Written as:** lever `{spec.get('lever')}` {spec.get('op')}{spec.get('value')}; opens {', '.join(spec.get('opens', [])) or 'nothing'}; needs {', '.join(spec.get('needs', [])) or 'nothing'}; skill tier {spec.get('skill_tier') or spec.get('skill') or 'none'}; requires {', '.join(spec.get('req', [])) or 'nothing'}; replaces `{spec.get('replaces')}`.")
    P(f"- **Taken from the primitives:** tradition {SUITE.TRADITIONS[d['tradition']][0] if d['tradition'] in SUITE.TRADITIONS else '?'}; role {d['role']} (requirement chain depth {d['depth']}); skill {d['skill'] or 'none'}; lever {d['lever_status'] or 'none'}; can act on {len(d['usable'])} of {len(SUITE._WEAPONS)} roster weapons." +
      (f" The slot it takes holds `{old['lever']}` {old['op']}{old['value']}." if old else ''))
    probs = ability_problems(aid, spec)
    fails = suite_check_with(aid, spec) if spec.get('replaces') in SUITE.ABILITIES else []
    P(f"- **Conformance** (the suite's own `--check`, on the suite with this ability in that slot): {'PASSES' if not (probs or fails) else 'FAILS'}.")
    for f in probs + fails: P(f"  - {f}")
    m = measure_ability(aid, spec)
    if m is None:
        P("- **Effect measured:** none; its lever or gate is not in the engine, so no fight can show it (PAPER).")
    else:
        P(f"- **Effect measured** (level 1, against the same fighter untaught, paired seeds, n = {DESIGNS['_measure']['ability_seeds']} per weapon; about ±{DESIGNS['_measure']['noise_pts']} points of noise on a difference; #679's one-technique band is {DESIGNS['_measure']['band_pts']} points):\n")
        P("| weapon | d score (points) | results that flip (%) |\n|---|---|---|")
        for w, d, fl in m: P(f"| {w} | {d:+.1f} | {fl:.1f} |")
        mean = sum(d for _, d, _ in m) / len(m)
        P(f"\n  Mean {mean:+.1f}: " + ('inside the noise at this n: a fight cannot tell it from nothing.' if abs(mean) <= DESIGNS['_measure']['noise_pts'] else
                                     'within the one-technique band.' if abs(mean) <= DESIGNS['_measure']['band_pts'] + DESIGNS['_measure']['noise_pts'] else 'ABOVE the one-technique band: too strong for one ability.'))
    P("")
    return '\n'.join(L), (probs + fails)


# ══ THE WEAPON REPORT ═════════════════════════════════════════════════════════════════════════════════════════════
def weapon_figures(wid):
    """Everything the engine derives for one installed weapon (call inside `installed`)."""
    c = Combatant('x', weapon=wid)
    w, r = c.w, WPN.WEAPONS[wid]
    return dict(mass=r['mass'], length=round(r['head_len'] + r['grip_len'], 2), head_len=r['head_len'], hands=r['hands'], wclass=r['wclass'], head=r['head'],
                pob_cm=round(w['_derived']['PoB_cm'], 1), reach=round(SYS.reach_base(c, CFG), 2), heft=round(WP.heft(w), 3), handling=round(WP.handling(w), 3),
                spine=round(WP.spine(w), 2), edge_lines=round(WP.edge_lines(w), 2), choke=round(WP.grip_choke_max(w), 2), heads=sorted(SYS.afforded_heads(w, CFG)),
                caps=sorted(SUITE.CAPS[wid]), family=SUITE.FAMILY[wid])


def roster_scores(seeds):
    """Every roster weapon's mean result against each reference, in the same instrument as a design (equal default fighters, light harness). `{weapon: mean}`."""
    out = {}
    for wid in ROSTER_WEAPONS:
        out[wid] = sum(fight_pair(dict(weapon=wid), dict(weapon=r), seeds, f"r:{wid}:{r}") for r in REFERENCES if r != wid) / sum(1 for r in REFERENCES if r != wid)
    return out


def weapon_report(wid, base=None):
    spec = DESIGNS['weapons'][wid]
    L, P = [], lambda s='': L.append(s)
    probs = weapon_problems({**spec, 'id': wid})
    P(f"### Weapon `{wid}` — {spec['title']}\n")
    kinds = [x['kind'] for x in spec['parts']]
    P(f"- Parts: {', '.join(f'{kinds.count(k)} {k}' for k in PART_KEYS if k in kinds)}; {spec['hands']} hand(s); stated head `{spec['head']}`. {spec['note']}")
    if not any(m.endswith('cannot build the record') for m in probs) and all(kinds.count(k) for k in ('haft', 'element')):
        d = derived_fields(spec['parts'])
        P(f"- **Taken from the parts:** head length {d['head_len']} m, grip length {d['grip_len']} m, mass {d['mass']} kg, {'hafted' if d['hafted'] else 'bladed'}, hilt `{d['hilt']}`.")
    P(f"- **Conformance** (the record's schema and the build assertions of `weapons.py`): {'PASSES' if not probs else 'FAILS'}.")
    for f in probs: P(f"  - {f}")
    if probs:
        P('')
        return '\n'.join(L), probs
    n = DESIGNS['_measure']['weapon_seeds']
    nb = head_neighbours(spec['geometry'])
    P(f"- **Head cross-check:** the roster weapons nearest in the five geometry primitives are {', '.join(f'{a} (`{h}`)' for a, h in nb)}; the stated head `{spec['head']}` " +
      ('matches at least one.' if spec['head'] in {h for _, h in nb} else 'matches none of them (a judgment worth a second look; the roster itself is not a function of geometry).'))
    with installed():
        f = weapon_figures(wid)
        P(f"- **Derived by the engine:** mass {f['mass']} kg, length {f['length']} m, balance {f['pob_cm']} cm from the hand, reach {f['reach']}, heft {f['heft']}, handling {f['handling']}, spine {f['spine']}, edge lines {f['edge_lines']}, choke {f['choke']}; heads afforded {', '.join(f['heads'])}.")
        P(f"- **Capabilities:** {', '.join(f['caps'])}. **Family:** {f['family']}. On the map: range {RULES['range']['reach_long'] if 'reach_long' in f['caps'] else RULES['range']['default']}.")
        roster = {k: weapon_figures(k) for k in ROSTER_WEAPONS if k != wid}
        keys = ('reach', 'mass', 'pob_cm')
        span = {k: (max(r[k] for r in roster.values()) - min(r[k] for r in roster.values())) or 1 for k in keys}
        near = sorted(roster, key=lambda r: sum(((roster[r][k] - f[k]) / span[k]) ** 2 for k in keys))[:3]
        P(f"- **Nearest roster weapons** (reach, mass, balance): {', '.join(near)}.")
        pr = [t for t in SUITE.TRADITIONS if SUITE.TRADITIONS[t][2] <= SUITE.CAPS[wid]]
        P(f"- **Traditions that can practise it:** {', '.join(SUITE.TRADITIONS[t][0] for t in pr) or 'none'}. " +
          f"Abilities it unlocks that a longsword does not: {', '.join(a for a, v in SUITE.ABILITIES.items() if v['tradition'] in pr and v['needs'] <= SUITE.CAPS[wid] and not v['needs'] <= SUITE.CAPS['longsword']) or 'none'}.")
        mine = sum(fight_pair(dict(weapon=wid), dict(weapon=r), n, f"d:{wid}:{r}") for r in REFERENCES) / len(REFERENCES)
        base = base or roster_scores(n)
        ranked = sorted([*base.values(), mine], reverse=True)
        P(f"- **Fought** (equal default fighters, light harness, paired seeds, both orders, n = {2 * n} per reference, against {', '.join(REFERENCES)}): mean result {mine:+.3f}; "
          f"rank {ranked.index(mine) + 1} of {len(ranked)} against the roster's own {len(base)} weapons (roster span {min(base.values()):+.3f} to {max(base.values()):+.3f}; the noise on one mean is about ±0.04).")
    P("")
    return '\n'.join(L), probs


def derivation_md():
    m, N = derivation_check(), len([n for n in WPN.WEAPONS if not n.endswith('_halfsword') and n not in DESIGNS['weapons']])
    rows = [('head_len', 'the farthest tip of any striking element'), ('grip_len', 'the farthest point behind the hand (haft rear, pommel, butt)'), ('mass', 'the sum of the part masses'),
            ('hafted', 'the haft runs beyond the grip'), ('hilt', f"hafted: none; ring, shell or crescent guard: compound; no guard or head <= {DER['hilt_none_max_head_len_m']} m: none; else simple"),
            ('law_blunt_hafted', 'a blunt head sits on a hafted weapon'), ('law_blunt_edgeless', 'with no `mode_elements`, a head is blunt exactly when no element carries an edges row')]
    L = ["## What the parts fix, checked against the roster\n",
         f"A weapon design is written as parts, the five geometry primitives, the grip count and a head token. These fields are taken from the parts by one rule each, "
         f"and each rule is run on all {N} roster records. The head token is not derived: the roster's tokens are not a function of the geometry (see each weapon's head cross-check).\n",
         "| field | rule | roster records reproduced | not reproduced (hand-authored in the roster) |", "|---|---|---|---|"]
    for k, rule in rows: L.append(f"| `{k}` | {rule} | {N - len(m[k])} of {N} | {', '.join(m[k]) or 'none'} |")
    am, NA = ability_derivation_check(), len([a for a, v in SUITE.ABILITIES.items() if not v.get('variant_of')])
    L += ["\n## What the primitives fix in an ability, checked against the suite\n",
          f"An ability is written as a lever, an op and a value, the gates it opens, the weapon capabilities it needs, a skill tier and the abilities it requires (and a tradition where it requires none). "
          f"The rest is taken from those, and each rule is run on the suite's {NA} abilities.\n",
          "| field | rule | suite abilities reproduced | not reproduced |", "|---|---|---|---|"]
    for k, rule in (('role_by_depth', 'role F, D or K by the depth of the requirement chain (1, 2, 3)'), ('skill_axis', "the skill axis is the one the lever's own site reads (a gate-only ability states its axis)"),
                    ('ability_problems', 'the shape rules (value inside the lever\'s placement range, known gates, one tradition, chain depth, a weapon it can act on) accept it')):
        L.append(f"| `{k}` | {rule} | {NA - len(am[k])} of {NA} | {', '.join(am[k]) or 'none'} |")
    return '\n'.join(L) + '\n'


# ══ OUTPUT AND CHECK ══════════════════════════════════════════════════════════════════════════════════════════════
def md():
    head = ("# Designs — generated by `designs.py --md`; do not edit\n\n"
            "## Status: PROPOSED. The designs are in `designs.json` and are INV and [ASSUMPTION; low]; every figure below is derived or fought by the live engine and "
            "#679's `suite.py` in this run. A design that FAILS is shown failing: that is the designers working.\n\n")
    out, base = [head, derivation_md(), "## Weapons\n"], None
    base = roster_scores(DESIGNS['_measure']['weapon_seeds'])
    for wid in DESIGNS['weapons']:
        out.append(weapon_report(wid, base)[0])
    out.append("## Abilities\n")
    for aid in DESIGNS['abilities']:
        out.append(ability_report(aid)[0])
    return '\n'.join(out)


def check():
    fails = []
    ck = lambda cond, msg: None if cond else fails.append(msg)
    n_ok = 0
    for wid, spec in DESIGNS['weapons'].items():
        probs = weapon_problems({**spec, 'id': wid})
        if spec.get('expect') == 'fail': ck(bool(probs), f"weapon {wid} is meant to be refused and was not")
        else: ck(not probs, f"weapon {wid}: {probs}"); n_ok += not probs
    for aid, spec in DESIGNS['abilities'].items():
        probs = ability_problems(aid, spec)
        got = probs + (suite_check_with(aid, spec) if 'replaces' in spec and spec['replaces'] in SUITE.ABILITIES else [])
        if spec.get('expect') == 'fail': ck(bool(got), f"ability {aid} is meant to be refused and was not")
        else: ck(not got, f"ability {aid}: {got}")
    # the derivation rules reproduce the roster except where it is hand-authored, and the exceptions are real (a pinned exception the rule now reproduces is stale)
    m = derivation_check()
    for k, v in m.items(): ck(v == sorted(DER['exceptions'].get(k, [])) or sorted(v) == sorted(DER['exceptions'].get(k, [])), f"derivation `{k}` reproduces the roster except {v}, not the pinned {DER['exceptions'].get(k, [])}")
    # the derivation can fail: moving the pommel changes the grip, dropping the guard changes the hilt, lengthening the haft makes a bladed weapon hafted
    base = DESIGNS['weapons']['back_sword']['parts']
    move = [dict(x, x_m=x['x_m'] - 0.1) if x['kind'] == 'pommel' else x for x in base]
    ck(derived_fields(move)['grip_len'] != derived_fields(base)['grip_len'], "moving the pommel did not move the grip: the derivation cannot see it")
    ck(derived_fields([x for x in base if x['kind'] != 'guard'])['hilt'] != derived_fields(base)['hilt'], "dropping the guard did not change the hilt")
    ck(derived_fields([dict(x, extent_m=1.5, x_m=0.5) if x['kind'] == 'haft' else x for x in base])['hafted'], "a haft running past the grip did not make the weapon hafted")
    ck(weapon_problems({**DESIGNS['weapons']['back_sword'], 'id': 'x1', 'hafted_class': 'hafted_tip'}), "a bladed weapon with a `hafted_class` was not refused")
    ck(weapon_problems({**DESIGNS['weapons']['back_sword'], 'id': 'x2', 'parts': [x for x in base if x['kind'] != 'haft']}), "a weapon with no haft was not refused")
    am = ability_derivation_check()
    for k, v in am.items(): ck(not v, f"ability rule `{k}` does not reproduce the suite's {v}")
    ab = DESIGNS['abilities']['rs_second_cut']
    ck(ability_problems('x3', {**ab, 'replaces': 'rs_reach'}), "a role-D design replacing a role-F ability was not refused: the role is not read from the chain")
    ck(ability_problems('x4', {**ab, 'skill_tier': 2}), "a skill tier on a lever with no axis was not refused")
    ck(ability_problems('x5', {**ab, 'value': 1.5}), "a heavy lever at x1.5 was not refused")
    ck(ability_derived({**ab, 'req': ['rs_reach']})['role'] == 'D' and ability_derived({**ab, 'req': ['rs_follow']})['role'] == 'K', "role does not follow the chain depth")
    # the install is real and reversible: a designed weapon is in the engine's tables inside, out of them after, and the engine's own tables are unchanged
    before = (set(WPN.WEAPONS), set(AP.ABILITIES), set(SUITE.ABILITIES), dict(SUITE.CAPS).keys())
    with installed():
        for wid in DESIGNS['weapons']:
            if wid not in WPN.WEAPONS: continue
            r, _ = (W.fight(Combatant('A', weapon=wid), Combatant('B', weapon='arming'), CFG, KD.seeded(KD.H2('designs', 9))), 0)
            ck(r in (-1, 0, 1), f"{wid}: a fight with the designed weapon did not resolve")
            ck(CK.short_pair(wid, None, 'light', 4)[0] >= 0, f"{wid}: the carry rule cannot read the designed weapon")
    ck(before == (set(WPN.WEAPONS), set(AP.ABILITIES), set(SUITE.ABILITIES), dict(SUITE.CAPS).keys()), "the install left something behind")
    ck(n_ok >= 1 and any(s.get('expect') == 'fail' for s in [*DESIGNS['weapons'].values(), *DESIGNS['abilities'].values()]), "the shipped designs include no refusal: the check cannot show it refuses")
    path = os.path.join(HERE, '03_designs.md')
    ck(os.path.exists(path) and open(path).read() == md() + '\n', "03_designs.md is not what --md prints")
    return fails


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else '--check'
    if arg == '--md':
        sys.stdout.write(md() + '\n')
    elif arg == '--derive':
        print(derivation_md())
    elif arg == '--weapon':
        print(weapon_report(sys.argv[2])[0])
    elif arg == '--ability':
        print(ability_report(sys.argv[2])[0])
    else:
        f = check()
        for m in f: print('FAIL', m)
        print(f"{len(f)} failures; {len(DESIGNS['weapons'])} weapon designs, {len(DESIGNS['abilities'])} ability designs")
        sys.exit(1 if f else 0)
