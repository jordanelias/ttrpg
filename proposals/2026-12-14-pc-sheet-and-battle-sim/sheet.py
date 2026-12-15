"""sheet.py — the character sheet: what a person is when a fight reads them, and what the tradition suite (#679) adds. PROPOSED, NOT WIRED.

THE SHEET IS A VIEW, NOT A STORE. `characters.json` holds only what is chosen about a person (attributes, skills, axes, learned
abilities, kit, convictions); every other figure on the sheet is DERIVED, at print time, by the live engine: the `Combatant` for
health, wound interval, stamina and concentration; `suite.py` (the data owner of #679) for abilities, gates, families and
capabilities; `engine.substrate.descriptors` for the attribute, skill, pursuit and trait rosters; `engine.substrate.combat_kit` for
the carry rule. Nothing is copied from those owners, so a change there moves the sheet.

THE THREE STATES OF AN ABILITY (the one honest thing a proposal-stage sheet must say):
  engine  the ability is learned, every gate holds, and its lever exists in the engine: it moves a fight today (via the process copy
          of the ability tables that `suite_installed` lays down, as suite.py's own checks do).
  paper   learned and every gate holds, but it needs a lever or a gate the module does not have (#679's M-1, M-3): it does nothing yet.
  inert   learned but a gate fails (not this tradition's, the weapon in hand lacks a capability, the skill tier is not met, or a
          prerequisite is not held): the engine would skip it. The skill tier gate is #679's proposal (M-4); this file applies it to the
          kit it hands the engine, so a sheet fights as the proposed rule would let it.

    python -I sheet.py --check     the roster validates; the sheet's figures equal what the fight's own record builds; states are observable
    python -I sheet.py --md        the rendered sheets (stdout); `01_sheets.md` is this, committed
    python -I sheet.py --show ID   one sheet
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)   # `python -I` puts nothing on the path
sys.path.insert(0, os.path.join(ROOT, 'systems', 'combat', 'combat_engine_v1', 'workbench'))

import designs as DS                                    # noqa: E402  the weapon and ability designers, and the one install
from engine.substrate import combat_kit as CK            # noqa: E402  the carry rule (B18.06)
from engine.substrate import descriptors as D            # noqa: E402  the attribute, skill, pursuit and trait rosters
from modules.combat import ability_primitives as AP      # noqa: E402
from modules.combat import attributes as AT              # noqa: E402
from modules.combat import combatant as CB               # noqa: E402
from modules.combat import core as CORE                  # noqa: E402  the pool's one owner
from modules.combat import combat_systems as SYS         # noqa: E402
from modules.combat import vocabulary as V               # noqa: E402
from modules.combat import weapons as WPN                # noqa: E402
from modules.combat.config import CFG                    # noqa: E402


SUITE, SCENARIO = DS.SUITE, DS.SCENARIO   # #679's data owner and the scenario, loaded once in designs.py
suite_installed = DS.installed                    # the one install: the suite's abilities and every design


def _json(name):
    with open(os.path.join(HERE, name)) as fh:
        return json.load(fh)


ROSTER = {c['id']: c for c in _json('characters.json')['characters']}
RULES = SCENARIO['rules']
COMBAT_ATTR = {s.registry_key: s.key for s in AT.SPEC if s.registry_key}       # registry key -> the engine's attribute key
NON_COMBAT = [k for k in D.ATTRIBUTES if k not in COMBAT_ATTR]                  # the attributes the fight does not read
COMBAT_AXES = tuple(SUITE.SKILL_AXES)                                           # balance, parry, dodge, bind, grab
AXIS_MAX = 3                                                                     # the workbench's +1/+2/+3 rows; the top tier of SUITE.TIER


# ── VALIDATION ────────────────────────────────────────────────────────────────────────────────────────────────────
def validate(raw):
    """Every refusal of one roster entry, as a list of strings (empty = valid). The rosters it checks against are the owners'."""
    p, who = [], raw.get('id', '?')
    bad = lambda m: p.append(f"{who}: {m}")
    if set(raw['attributes']) != set(D.ATTRIBUTES):
        bad(f"attributes must be exactly the registry's ten; off by {sorted(set(raw['attributes']) ^ set(D.ATTRIBUTES))}")
    for k, v in raw['attributes'].items():
        if not (isinstance(v, int) and D.ATTRIBUTE_FLOOR <= v <= D.ATTRIBUTE_CEILING): bad(f"attribute {k}={v} is off the {D.ATTRIBUTE_FLOOR}-{D.ATTRIBUTE_CEILING} scale")
    if not (isinstance(raw['disposition'], int) and 1 <= raw['disposition'] <= 7): bad("disposition is off the 1-7 scale")
    for k, v in raw['skills'].items():
        if not D.rank_in_scale(k, v): bad(f"skill {k}={v} is not a rank of a registry capability")
    if 'arms' not in raw['skills']: bad("no `arms` skill: it is the fight's skill score")
    for k, v in raw['axes'].items():
        if k not in COMBAT_AXES or not (isinstance(v, int) and 0 <= v <= AXIS_MAX): bad(f"axis {k}={v}: axes are {COMBAT_AXES}, bonus 0-{AXIS_MAX}")
    if raw['tradition'] not in SUITE.TRADITIONS: bad(f"tradition {raw['tradition']} is not in the suite")
    for aid, lv in raw['learned'].items():
        a = SUITE.ABILITIES.get(aid)
        if a is None or a['tradition'] != raw['tradition']: bad(f"learned {aid}: not an ability of {raw['tradition']}")
        if not (isinstance(lv, int) and 1 <= lv <= AP.MAX_INVESTMENT_LEVEL): bad(f"learned {aid} level {lv} is off 1-{int(AP.MAX_INVESTMENT_LEVEL)}")
    kit = raw['kit']
    for w in (kit['weapon'], kit['secondary']):
        if w is not None and (w not in WPN.WEAPONS or w.endswith('_halfsword')): bad(f"weapon {w} is not a weapon record")
    if kit['armour'] not in V.ARMOUR_TIERS: bad(f"armour {kit['armour']} is not a tier")
    for k, v in raw['convictions'].items():
        if k not in D.PURSUITS or not (0 <= v <= 1): bad(f"conviction {k}={v} is not a registry pursuit at weight 0-1")
    if raw['trait'] not in D.TRAITS: bad(f"trait {raw['trait']} is not a registry trait")
    return p


# ── THE ENGINE'S VIEW: ABILITY STATES, THE COMBATANT, THE FIGURES ─────────────────────────────────────────────────
def ability_states(raw):
    """One row per ability of the person's tradition, in suite order. The gates are #679's proposal (weapon capability, skill tier,
    prerequisites), evaluated here; `state` is engine / paper / inert / unlearned (see the module docstring)."""
    tid, caps = raw['tradition'], SUITE.CAPS[raw['kit']['weapon']]
    need_t = SUITE.TRADITIONS[tid][2]
    rows = []
    for aid, a in SUITE.ABILITIES.items():
        if a['tradition'] != tid:
            continue
        level = raw['learned'].get(aid, 0)
        axis, tier = a['skill'] if a['skill'] else (None, 0)
        have = raw['axes'].get(axis, 0) if axis else None
        g = {'weapon': need_t <= caps and a['needs'] <= caps,
             'skill': axis is None or have >= SUITE.TIER[tier],
             'prerequisites': all(r in raw['learned'] for r in a['req'])}
        why = [f"the {raw['kit']['weapon']} lacks {sorted((need_t | a['needs']) - caps)}" if not g['weapon'] else None,
               f"needs {axis} {tier}, has {have}" if not g['skill'] else None,
               f"needs {', '.join(r for r in a['req'] if r not in raw['learned'])}" if not g['prerequisites'] else None]
        why = '; '.join(w for w in why if w)
        lever_st = SUITE.lever_status(a['lever'])
        paper = [f"lever `{a['lever']}` is not in the engine"] if lever_st == 'NEW' else []
        paper += [f"opens `{o}` (a gate the engine lacks)" for o in a['opens']]
        if level == 0: state = 'unlearned'
        elif why: state = 'inert'
        elif lever_st == 'LIVE': state = 'engine'
        else: state = 'paper'
        rows.append(dict(id=aid, role=a['role'], level=level, state=state, lever=a['lever'], op=a['op'], value=a['value'],
                         lever_status=lever_st, opens=a['opens'], gates=g, why=why, paper=paper, text=(f"[designed variant of {a['variant_of']}] " if a.get('variant_of') else '') + a['text'],
                         req=a['req'], skill=a['skill'], have=have,
                         figure=None if not a['lever'] else (a['value'] ** level if a['op'] == '*' else a['value'] * level) if level else None))
    return rows


def equipped(raw):
    """`{ability: level}` the engine is handed: the abilities in state `engine`, and the lever half of any that also open a gate."""
    return {r['id']: r['level'] for r in ability_states(raw) if r['state'] == 'engine' or (r['state'] == 'paper' and r['lever_status'] == 'LIVE')}


def combatant(raw, with_abilities=True):
    """The `Combatant` this sheet fights as, built from the sheet alone. Its label is the sheet's id."""
    a = {COMBAT_ATTR[k]: v for k, v in raw['attributes'].items() if k in COMBAT_ATTR}
    a['disp'] = raw['disposition']
    k = raw['kit']
    return CB.Combatant(raw['id'], attrs=a, weapon=k['weapon'], secondary=k['secondary'], armor=k['armour'], skills=dict(raw['axes']),
                        equipped=equipped(raw) if with_abilities else {}, tradition=raw['tradition'], score=raw['skills']['arms'])


def figures(raw, c=None):
    """Everything derived. `move` and `range` are the strategy layer's (scenario.json `rules`); the rest is the engine's."""
    c = c or combatant(raw)
    k, wt = raw['kit'], c.wt
    short = CK.short_pair(k['weapon'], k['secondary'], k['armour'], c.strength)[0]
    m = RULES['move']
    move = max(m['floor'], m['base'] + (c.agi - m['agility_neutral']) // m['agility_per_step'] - math.ceil(short * m['carry_shortfall_cost']))
    caps = SUITE.CAPS[k['weapon']]
    return dict(health=wt.health_full, wound_interval=wt.wi, max_wounds=wt.max_wounds, stamina=c.stamina_max, concentration=c.conc_max,
                lean=round((c.disp - AT.NEUTRAL['disp']) / 3, 2), pool=CORE.resolution_pool(c.score),
                reach=round(SYS.reach_base(c, CFG), 2), family=SUITE.FAMILY[k['weapon']], capabilities=sorted(caps), short=round(short, 2),
                move=move, range=RULES['range']['reach_long'] if 'reach_long' in caps else RULES['range']['default'])


def growth(raw):
    """What could be learned next: the unlearned abilities whose prerequisites are held, and what each lacks of its weapon or skill gate."""
    out = []
    for r in ability_states(raw):
        if r['state'] == 'unlearned' and r['gates']['prerequisites']:
            out.append((r['id'], r['why'] or 'no gate lacking'))
    return out



def card(raw):
    """The sheet as a plain dict, for the replay's unit card: what a reader of the map needs, from the same derivations `render` prints."""
    c, f = combatant(raw), figures(raw)
    return dict(id=raw['id'], name=raw['name'], side=raw['side'], role=raw['role'], tradition=SUITE.TRADITIONS[raw['tradition']][0],
                weapon=raw['kit']['weapon'], armour=raw['kit']['armour'], family=f['family'], figures=f,
                attributes={COMBAT_ATTR[k]: v for k, v in raw['attributes'].items() if k in COMBAT_ATTR} | {'disp': raw['disposition']},
                arms=raw['skills']['arms'], axes={k: v for k, v in raw['axes'].items() if v},
                abilities=[dict(id=r['id'], level=r['level'], state=r['state'], text=r['text'], gate='; '.join(x for x in [r['why'], *r['paper']] if x))
                           for r in ability_states(raw) if r['level']])


# ── RENDER ────────────────────────────────────────────────────────────────────────────────────────────────────────
OPGLYPH = {'*': '×', '+': '+'}
STATE_TEXT = {'engine': 'ENGINE (moves a fight today)', 'paper': 'PAPER (needs a lever or gate the module lacks)',
              'inert': 'INERT (a gate fails)', 'unlearned': 'not learned'}


def render(raw):
    c, f = combatant(raw), figures(raw)
    k, L = raw['kit'], []
    P = L.append
    P(f"## {raw['name']} — {SUITE.TRADITIONS[raw['tradition']][0]} (`{raw['id']}`, {raw['side']})\n")
    P(f"**{raw['role']}, {raw['age']}.** {raw['background']}\n")
    P("### Attributes (the registry's ten, scale 1-7)\n")
    P("| attribute | value | read by the fight? | what it is |\n|---|---|---|---|")
    for key in D.ATTRIBUTES:
        P(f"| {key.split('.')[-1]} | {raw['attributes'][key]} | {'yes (' + COMBAT_ATTR[key] + ')' if key in COMBAT_ATTR else 'no'} | {D.ATTRIBUTE_GLOSSES[key]} |")
    P(f"| disposition | {raw['disposition']} | yes (disp; lean {f['lean']:+.2f}) | Temperament, 1-7: positive commits deeper and reaches less for counters. No registry key yet. |\n")
    P("### Skills (the registry's capabilities, scale 0-7) and combat axes\n")
    P("| skill | rank | what it is |\n|---|---|---|")
    for s, row in D.CAPABILITIES.items():
        P(f"| {s}{' (the fight\'s skill score)' if s == 'arms' else ''} | {raw['skills'].get(s, 0)} | {row.gloss} |")
    P("\n| combat axis | bonus | read at |\n|---|---|---|")
    for ax in COMBAT_AXES:
        P(f"| {ax} | {raw['axes'].get(ax, 0)} | {SUITE.SKILL_AXES[ax]} |")
    P("\n### Derived by the engine (never stored)\n")
    P(f"- Health {f['health']} (a wound every {f['wound_interval']}, felled at the last; most wounds {f['max_wounds']}). Stamina {f['stamina']:.0f}. Concentration {f['concentration']:.0f}. Dice pool {f['pool']:g}.")
    P(f"- Weapon `{k['weapon']}`: family {f['family']}, reach {f['reach']}; capabilities {', '.join(f['capabilities'])}. Armour `{k['armour']}`; short of the carry demand by {f['short']} Strength.")
    P(f"- On the map (scenario rules, not engine): moves {f['move']}, strikes at range {f['range']}.\n")
    P(f"### Tradition and abilities — {SUITE.TRADITIONS[raw['tradition']][0]} (home family {SUITE.TRADITIONS[raw['tradition']][1]})\n")
    P("| ability | role | level | state | effect | gates | what it does |\n|---|---|---|---|---|---|---|")
    for r in ability_states(raw):
        eff = '—' if not r['lever'] else f"{r['lever']} {OPGLYPH[r['op']]}{r['value']}" + (f" = {r['figure']:.3g} at level {r['level']}" if r['figure'] is not None else '')
        if r['opens']: eff += f"; opens {', '.join(r['opens'])}"
        gate = '; '.join(x for x in [r['why'], *r['paper']] if x) or ('all held' if r['level'] else '—')
        P(f"| `{r['id']}` | {r['role']} | {r['level'] or '—'} | {STATE_TEXT[r['state']]} | {eff} | {gate} | {r['text']} |")
    nxt = growth(raw)
    P(f"\n**Next to learn:** {'; '.join(f'`{a}` ({w})' for a, w in nxt) if nxt else 'nothing whose prerequisites are held.'}\n")
    P("### Kit, temperament and standing\n")
    P(f"- In hand `{k['weapon']}`; carried `{k['secondary'] or 'nothing'}`; harness `{k['armour']}`.")
    P(f"- Convictions (not read by the fight; read by the season's `choose`): {', '.join(f'{n} {w:g}' for n, w in sorted(raw['convictions'].items(), key=lambda x: -x[1]))}.")
    P(f"- Moved by: {raw['trait'].replace('moved_by_', '')} — {D.TRAITS[raw['trait']].gloss}")
    P("- Condition: unwounded at the start of a scenario; the battle simulator carries damage, Stamina, Concentration and poise between fights (`DuelState`).\n")
    return '\n'.join(L)


def render_all():
    head = ("# Character sheets — generated by `sheet.py --md`; do not edit\n\n"
            "## Status: PROPOSED. Persons, values and backgrounds are INV and [ASSUMPTION; low] (`characters.json`). Every figure not in that file is derived "
            "by the live engine or by #679's `suite.py` in this run. **ENGINE** = moves a fight today; **PAPER** = learned, every gate holds, but it needs a "
            "lever or gate the module lacks (#679 M-1, M-3); **INERT** = a gate fails, so the proposed rule would skip it.\n\n")
    with suite_installed():
        return head + '\n'.join(render(r) for r in ROSTER.values())


# ── CHECK ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def check():
    from modules.combat import fight as ENTRY
    import fight_record as FR
    fails = []
    ck = lambda cond, msg: None if cond else fails.append(msg)
    with suite_installed():
        for raw in ROSTER.values():
            fails.extend(validate(raw))
    ck(len({r['id'] for r in ROSTER.values()}) == len(ROSTER) and all(r['name'] for r in ROSTER.values()), "ids or names repeat")
    ck(all(r['side'] in ('player', 'enemy') for r in ROSTER.values()) and {r['side'] for r in ROSTER.values()} == {'player', 'enemy'}, "sides")
    ck(set(SCENARIO['deployment']) == set(ROSTER), "scenario deployment does not name exactly the roster")
    seen = {'engine': 0, 'paper': 0, 'inert': 0, 'unlearned': 0}
    with suite_installed():
        for raw in ROSTER.values():
            rows = ability_states(raw)
            for r in rows: seen[r['state']] += 1
            c = combatant(raw)
            # the sheet must show what the fight reads: build the fight's own record and take the Combatants the fight builds from it
            rec = FR.record_of(FR.party_of_combatant(c), FR.party_of_combatant(combatant({**ROSTER['konrad'], 'id': raw['id'] + '_x'})))
            A, _ = ENTRY._combatants(rec, CFG)
            f = figures(raw, c)
            ck(A.wt.health_full == f['health'] and A.wt.wi == f['wound_interval'] and A.wt.max_wounds == f['max_wounds'], f"{raw['id']}: record health differs from the sheet")
            ck(A.stamina_max == f['stamina'] and A.conc_max == f['concentration'], f"{raw['id']}: record stamina or concentration differs")
            ck((A.weapon, A.armor, A.tradition, A.score) == (raw['kit']['weapon'], raw['kit']['armour'], raw['tradition'], raw['skills']['arms']), f"{raw['id']}: record kit differs")
            ck(dict(A.attrs) == dict(c.attrs) and dict(A.skills) == dict(raw['axes']), f"{raw['id']}: record attributes or axes differ")
            ck(dict(A.equipped) == equipped(raw), f"{raw['id']}: record abilities {dict(A.equipped)} differ from the sheet's {equipped(raw)}")
            for r in rows:   # a learned ability whose gates fail never reaches the engine; one whose lever is live does
                ck((r['id'] in A.equipped) == (r['state'] == 'engine' or (r['state'] == 'paper' and r['lever_status'] == 'LIVE')), f"{raw['id']}.{r['id']}: state {r['state']} disagrees with the engine kit")
            ck(f['move'] >= RULES['move']['floor'], f"{raw['id']}: move under the floor")
    # a DESIGNED weapon reaches a sheet: Konrad's `bh_ridge` is inert on a longsword (no spine) and fights on the designed back-sword, which has one
    with suite_installed():
        konrad = ROSTER['konrad']
        swap = {**konrad, 'kit': {**konrad['kit'], 'weapon': 'back_sword'}}
        st = {r['id']: r['state'] for r in ability_states(swap)}
        ck(st['bh_ridge'] == 'engine' and 'bh_ridge' in combatant(swap).equipped, f"a designed weapon does not unlock its ability: {st}")
        ck({r['id']: r['state'] for r in ability_states(konrad)}['bh_ridge'] == 'inert', "bh_ridge should be inert on a longsword")
        ck(not validate(swap), f"a sheet with a designed weapon does not validate: {validate(swap)}")
        rec = FR.record_of(FR.party_of_combatant(combatant(swap)), FR.party_of_combatant(combatant(ROSTER['garrick'])))
        ck(ENTRY._combatants(rec, CFG)[0].weapon == 'back_sword', "the fight's record does not carry the designed weapon")
    # the states can fail: each is observed somewhere in the roster, and `inert` is shown to be caused by the gate, not by absence
    ck(all(seen[s] > 0 for s in ('engine', 'paper', 'inert')), f"a state is never observed in the roster: {seen}")
    ck(os.path.exists(os.path.join(HERE, '01_sheets.md')) and open(os.path.join(HERE, '01_sheets.md')).read() == render_all() + '\n', "01_sheets.md is not what --md prints")
    return fails, seen


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else '--check'
    if arg == '--md':
        sys.stdout.write(render_all() + '\n')
    elif arg == '--show':
        with suite_installed():
            print(render(ROSTER[sys.argv[2]]))
    else:
        f, seen = check()
        for m in f: print('FAIL', m)
        print(f"{len(f)} failures; {len(ROSTER)} characters; ability states observed {seen}")
        sys.exit(1 if f else 0)
