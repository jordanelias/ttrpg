"""designs.py — the WEAPON DESIGNER and the ABILITY DESIGNER, and the one install that lets a sheet or the battle simulator use what they make.
PROPOSED, NOT WIRED. Both read `designs.json`; neither writes anything outside this directory; both end in a plain-language report.

A DESIGN IS A RECORD OF PRIMITIVES, NEVER A NUMBER FOR A RESULT. The weapon designer takes lengths, masses and a head, builds the same located-part
record `modules/combat/weapons.py` holds for every roster weapon, bakes it as that file's import loop does, and lets the ENGINE say what it is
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
def weapon_record(spec):
    """The located-part record for one weapon design, laid out by the conventions every roster record follows (x = 0 at the working hand, + toward the
    tip): a `blade` build puts the blade centred along `head_len` with the grip and pommel behind the hand; a `pole` build puts the striking element at the
    tip of a shaft that runs `head_len` ahead of the hand and `grip_len` behind it. `mass` is the sum of the parts, as the roster's is."""
    b, m = spec['build'], spec['material']
    if b == 'blade':
        L, g = spec['blade_len_m'], spec['grip_len_m']
        el = dict(x_m=round(L / 2, 4), mass_kg=spec['blade_mass_kg'], extent_m=L, orient_deg=0, material=m)
        rec = dict(head_len=L, grip_len=g, wclass='bladed', elements=[el],
                   guards=[dict(x_m=0.0, mass_kg=spec['guard']['mass_kg'], extent_m=spec['guard']['extent_m'], type=spec['guard']['type'], orient_deg=90, material=m)] if spec.get('guard') else [],
                   haft=dict(x_m=round(-g / 2, 4), mass_kg=spec['grip_mass_kg'], extent_m=g))
        if spec['pommel_mass_kg']: rec['pommel'] = dict(x_m=-g, mass_kg=spec['pommel_mass_kg'])
    elif b == 'pole':
        H, g, e = spec['head_len_m'], spec['grip_len_m'], spec['head_element_len_m']
        el = dict(x_m=round(H - e / 2, 4), mass_kg=spec['head_mass_kg'], extent_m=e, orient_deg=spec.get('head_orient_deg', 0), material=m)
        rec = dict(head_len=H, grip_len=g, wclass=spec['wclass'], elements=[el], haft=dict(x_m=round((H - g) / 2, 4), mass_kg=spec['shaft_mass_kg'], extent_m=round(H + g, 4)))
        if spec['butt_mass_kg']: rec['butt'] = dict(x_m=-g, mass_kg=spec['butt_mass_kg'])
    else:
        raise ValueError(f"build must be 'blade' or 'pole', not {b!r}")
    if spec.get('edges'): el['edges'] = dict(spec['edges'])
    parts = [rec['elements'][0]['mass_kg'], rec['haft']['mass_kg']] + [x['mass_kg'] for x in rec.get('guards', [])] + [rec.get(k, {}).get('mass_kg', 0) for k in ('pommel', 'butt')]
    rec.update(mass=round(sum(parts), 4), hands=spec['hands'], head=spec['head'], hilt=spec['hilt'], geometry=dict(spec['geometry']))
    if spec.get('reach_adj'): rec['reach_adj'] = spec['reach_adj']
    return rec


def weapon_problems(spec):
    """Every refusal of a weapon design, as strings: the record's schema (`weapons.py`'s docstring and its build assertions) and the physical sanity a
    derivation would otherwise hide (a fractional mass, a part outside the weapon)."""
    p, bad = [], lambda m: p.append(f"{spec.get('id', '?')}: {m}")
    wid = spec.get('id', '')
    if not wid.isidentifier() or wid.endswith('_halfsword'): bad("id must be a plain identifier and not a half-sword form")
    if wid in WPN.WEAPONS and wid not in DESIGNS['weapons']: bad("id collides with a roster weapon")
    try:
        rec = weapon_record(spec)
    except (KeyError, ValueError) as e:
        return p + [f"{wid}: cannot build the record: {e!r}"]
    if spec['head'] not in V.HEADS - {V.HEAD_CUT}: bad(f"head {spec['head']} is not a native head token")
    if rec['wclass'] not in ('bladed', 'hafted_tip', 'hafted_block'): bad(f"wclass {rec['wclass']}")
    if rec['hilt'] not in (V.HILT_COMPOUND, V.HILT_SIMPLE, V.HILT_NONE): bad(f"hilt {rec['hilt']}")
    if rec['hands'] not in (1, 2): bad("hands must be 1 or 2")
    if spec.get('grippable'): bad("grippable (a half-sword grip) needs a second record and a `HALFSWORD_FORM` row in weapons.py; not designable here")
    g = rec['geometry']
    if set(g) != {'curvature', 'point_concentration', 'cross_section', 'edge_keenness', 'strike_concentration'} or not all(0 <= v <= 1 for v in g.values()): bad("geometry must be the five primitives, each 0-1")
    ed = rec['elements'][0].get('edges')
    if ed:
        if ed['sides'] not in (0, 1, 2): bad("edges.sides must be 0, 1 or 2")
        if ed['sides'] == 0 and g['edge_keenness'] > 0.1: bad("an edgeless element must have edge_keenness <= 0.1 (test_combat_edges)")
        if ed.get('false_edge_frac', 0) > 0 and ed['sides'] != 1: bad("a false edge needs a single-edged blade (sides = 1)")
    if spec['head'] == V.HEAD_BLUNT and ed: bad("a blunt head carries no edges row")
    if spec['head'] != V.HEAD_BLUNT and not ed: bad("a cutting or thrusting head needs an `edges` row")
    if min(x['mass_kg'] for x in [rec['elements'][0], rec['haft']]) <= 0: bad("the striking element and the haft need mass")
    if not 0.2 <= rec['mass'] <= 8: bad(f"total mass {rec['mass']} kg is outside 0.2-8")
    if not 0.1 <= rec['head_len'] <= 3 or not 0.05 <= rec['grip_len'] <= 1.2: bad("head or grip length is outside 0.1-3 m and 0.05-1.2 m")
    if rec['wclass'] == 'hafted_block' and spec['head'] != V.HEAD_BLUNT: bad("hafted_block is the blunt-headed class")
    return p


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
def installed(designs=True):
    """Lay into this process's copy of the engine's tables (and take out again on exit): the suite's LIVE-lever abilities (as suite.py's own checks do);
    with `designs`, every designed weapon and every designed ability (as a variant). Re-entrant; nothing is written to disk."""
    saved = dict(ab=dict(AP.ABILITIES), kit={k: list(v) for k, v in AP.TRADITION_KIT.items()}, w=dict(WPN.WEAPONS), geo=dict(WPN.GEOMETRY),
                 ck=dict(CK._WEAPON_RECORDS), caps=dict(SUITE.CAPS), fam=dict(SUITE.FAMILY), wl=list(SUITE._WEAPONS), sab=dict(SUITE.ABILITIES))
    try:
        if designs:
            for wid, spec in DESIGNS['weapons'].items():
                if spec.get('expect') == 'fail': continue   # a design meant to be refused is never installed
                rec = bake(weapon_record({**spec, 'id': wid}))
                WPN.WEAPONS[wid], WPN.GEOMETRY[wid] = rec, rec['geometry']
                CK._WEAPON_RECORDS[wid] = {k: v for k, v in rec.items() if k not in BAKED}
                SUITE.CAPS[wid], SUITE.FAMILY[wid] = SUITE.capabilities(wid), SUITE.family(wid)
                SUITE._WEAPONS[:] = sorted(set(SUITE._WEAPONS) | {wid})
            for aid, spec in DESIGNS['abilities'].items():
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
def ability_entry(aid, spec):
    """One ability design as the suite's own record (`suite._ab`'s fields)."""
    return dict(tradition=spec['tradition'], role=spec['role'], lever=spec.get('lever'), op=spec.get('op'), value=spec.get('value'), opens=tuple(spec.get('opens', ())),
                needs=set(spec.get('needs', ())), skill=tuple(spec['skill']) if spec.get('skill') else None, req=tuple(spec.get('req', ())), text=spec['text'], variant_of=spec.get('replaces'))


def ability_problems(aid, spec):
    """Refusals the suite's whole-suite check cannot give for ONE candidate: a malformed design, and `replaces` naming nothing in the same tradition and role."""
    p, bad = [], lambda m: p.append(f"{aid}: {m}")
    if aid in SUITE.ABILITIES and aid not in DESIGNS['abilities']: bad("id collides with a suite ability")
    if aid in AP.ABILITIES and AP.ABILITIES[aid].get('grade') != 'SUITE': bad("id collides with an engine ability")
    need = {'tradition', 'role', 'text', 'replaces'}
    if need - set(spec): bad(f"missing {sorted(need - set(spec))}")
    if p: return p
    old = SUITE.ABILITIES.get(spec['replaces'])
    if old is None or old['tradition'] != spec['tradition'] or old['role'] != spec['role']: bad(f"`replaces` must name an ability of {spec['tradition']} in role {spec['role']}")
    if spec['role'] not in ('F', 'D', 'K'): bad("role is F, D or K")
    owners = sorted(h for h, n in SUITE.LINEAGE.items() if n == spec['replaces'])
    if owners: bad(f"`{spec['replaces']}` is the suite's lineage target of {', '.join(owners)} (a live authored ability); replacing it orphans that lineage (suite.py's own check would crash on it)")
    return p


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
    rep = SUITE.TRADITIONS[spec['tradition']][3]
    out = []
    with installed(designs=False):
        AP.ABILITIES[aid] = dict(tradition=spec['tradition'], grade='SUITE', lever=spec['lever'], op=spec['op'], value=spec['value'], desc=spec['text'])
        AP.TRADITION_KIT.setdefault(spec['tradition'], []).append(aid)
        for w in dict.fromkeys([rep, *REFERENCES[:3]]):
            on = off = flips = 0
            for s in range(n):
                key = lambda: KD.seeded(KD.H2(KD.H2('designs', 1), f"{aid}:{w}:{s}"))
                r1 = W.fight(Combatant('A', weapon=w, tradition=spec['tradition'], equipped={aid: 1}), Combatant('B', weapon=w), CFG, key())
                r0 = W.fight(Combatant('A', weapon=w, tradition=spec['tradition']), Combatant('B', weapon=w), CFG, key())
                on += r1; off += r0; flips += r1 != r0
            out.append((w, (on - off) / n * 100, flips / n * 100))
    return out


def ability_report(aid):
    spec = DESIGNS['abilities'][aid]
    L, P = [], lambda s='': L.append(s)
    P(f"### Ability `{aid}` — {spec['text']}\n")
    P(f"- Slot: {SUITE.TRADITIONS[spec['tradition']][0]}, role {spec['role']}; replaces `{spec['replaces']}` (`{SUITE.ABILITIES[spec['replaces']]['lever']}` {SUITE.ABILITIES[spec['replaces']]['op']}{SUITE.ABILITIES[spec['replaces']]['value']}).")
    P(f"- Effect: lever `{spec.get('lever')}` ({SUITE.lever_status(spec.get('lever'))}) {spec.get('op')}{spec.get('value')}; opens {', '.join(spec.get('opens', [])) or 'nothing'}; needs {', '.join(spec.get('needs', [])) or 'nothing'}; skill gate {spec.get('skill') or 'none'}; requires {', '.join(spec.get('req', [])) or 'nothing'}.")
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
    P(f"- Build: {spec['build']}, {spec['hands']} hand(s), `{spec['head']}` head, `{spec['wclass'] if spec['build'] == 'pole' else 'bladed'}`. {spec['note']}")
    P(f"- **Conformance** (the record's schema and the build assertions of `weapons.py`): {'PASSES' if not probs else 'FAILS'}.")
    for f in probs: P(f"  - {f}")
    if probs:
        P('')
        return '\n'.join(L), probs
    n = DESIGNS['_measure']['weapon_seeds']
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


# ══ OUTPUT AND CHECK ══════════════════════════════════════════════════════════════════════════════════════════════
def md():
    head = ("# Designs — generated by `designs.py --md`; do not edit\n\n"
            "## Status: PROPOSED. The designs are in `designs.json` and are INV and [ASSUMPTION; low]; every figure below is derived or fought by the live engine and "
            "#679's `suite.py` in this run. A design that FAILS is shown failing: that is the designers working.\n\n")
    out, base = [head, "## Weapons\n"], None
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
    elif arg == '--weapon':
        print(weapon_report(sys.argv[2])[0])
    elif arg == '--ability':
        print(ability_report(sys.argv[2])[0])
    else:
        f = check()
        for m in f: print('FAIL', m)
        print(f"{len(f)} failures; {len(DESIGNS['weapons'])} weapon designs, {len(DESIGNS['abilities'])} ability designs")
        sys.exit(1 if f else 0)
