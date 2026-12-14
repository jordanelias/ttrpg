"""suite.py — the tradition suite as DATA, and its checks. PROPOSED, NOT WIRED, Jordan-vetoable.

The single authored head of every tradition, ability, action and skill gate in this directory (`00_head.md` carries the
reasoning; `01_suite_tables.md` is GENERATED from this file, `python -I suite.py --tables`). Every figure lives here
and nowhere else. Nothing imports this file. It reads `modules/combat/` and edits nothing on disk.

THE GRAMMAR (Jordan, 2026-12-14: levers adjust probabilities, learned skills gate levers and behaviours in general,
weapons gate possibilities, abilities are specific actions, and an ability may both move a lever and open an action):

  WEAPON   a record of primitives. `capabilities(w)` DERIVES the closed set of things it permits from the record by the
           engine's own functions (`afforded_heads`, `affords_halfsword`, `weapon_physics.spine`, ...), never by name.
           A weapon gates which abilities can be used at all (`needs`) and so who may practise which tradition.
  SKILL    a general competence, the engine's own axis (`attributes.AXES`, plus `grab`, which the engine reads and the
           slot family withholds). A tier T means `Combatant.skill(axis) >= T` (the workbench's +1/+2/+3). A skill gates
           the abilities of the levers that axis already feeds; it is not tradition-specific.
  LEVER    a place where an ability moves a probability (`attributes.LEVERS`, 15 live) or a NEW one (`kits_draft.LEVERS_NEW`
           and `armour_work` below): one `ability_factor`/`ability_bonus` call at an existing function.
  ACTION   a behaviour an ability OPENS: a gate (an existing `if` an ability widens; closed by default, so an empty
           kit is today's fight) or a choice (a member offered to the fighter's per-round set, on B18.09's `switch`).
  ABILITY  one record: at most one lever effect AND/OR the actions it opens, with the weapon capability it needs, the skill
           tier that gates it and the abilities it requires. A TRADITION is a signature over these: a home weapon family,
           the capabilities it needs, and four abilities (foundation, two developments, a keystone).

Names are plain descriptions of the primitive role, not period terms (ED-PC-0026). Every value is `[SIM-CALIBRATE]`; every
entry is `INV` (invented to fill a role, no source) and `[ASSUMPTION; low]`: content is Jordan's.

    python -I suite.py --check     structure, derivations, distinctness, the live-lever abilities loaded into the engine, and
                                   that 01_suite_tables.md equals what --tables prints
    python -I suite.py --tables    the generated tables (stdout)
    python -I suite.py --measure   the live-lever part of each tradition against an untrained mirror (n=300 per row, ~2 min)
"""
import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)

from modules.combat import ability_primitives as AP   # noqa: E402
from modules.combat import attributes as AT           # noqa: E402
from modules.combat import combat_systems as S        # noqa: E402
from modules.combat import weapon_physics as WP       # noqa: E402
from modules.combat import weapons as WPN             # noqa: E402
from modules.combat.combatant import Combatant        # noqa: E402
from modules.combat.config import CFG                 # noqa: E402

# ── LEVERS ────────────────────────────────────────────────────────────────────────────────────────────────────────
LEVERS_LIVE = frozenset(s.key for s in AT.LEVERS)


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_KITS = _load(os.path.join(ROOT, 'proposals', '2026-11-10-personal-combat-tradition-sets', 'kits_draft.py'), 'kits_draft')
# the nine levers #600's kit draft specified (site and sign-safe form live there; read, not restated), plus ONE this suite adds.
LEVERS_NEW = dict(_KITS.LEVERS_NEW)
LEVERS_NEW['armour_work'] = dict(
    site='combat_systems.armor_defeat_sigma', point='exchange.roll',
    form='signed sigma: + ARMOUR_WORK_K * log(ability_factor(aggressor, "armour_work")); exactly neutral at 1.0',
    K='ARMOUR_WORK_K')   # the one lever hammers and maces lack: every other lever they could use needs an edge or a spine

# ── SKILLS ────────────────────────────────────────────────────────────────────────────────────────────────────────
# The axes the engine reads on `Combatant.skill` (verified at the sites below). `grab` is read by `contact.grab_sigma` but is
# withheld from `attributes.AXES` (R-PC-43), so a gate on it needs the slot family to take it (decision D-3).
SKILL_AXES = {'balance': 'combat_systems.balance_eff (foot, measure, pursuit)', 'parry': 'combat_systems.mode_sigma',
              'dodge': 'combat_systems.mode_sigma', 'bind': 'combat_systems.bind_sigma, mode_sigma (wind)',
              'grab': 'contact.grab_sigma (withheld from AXES)'}
TIER = {1: 1.0, 2: 2.0, 3: 3.0}   # skill bonus needed for tier T: the workbench's `skill bind +1/+2/+3` rows; [ASSUMPTION; low]

# ── WEAPONS ───────────────────────────────────────────────────────────────────────────────────────────────────────
REACH_CLOSE, REACH_LONG = 5.0, 7.0   # on combat_systems.reach_base; the roster's own gaps are 4.65|5.14 and none at 7.0 [SIM-CALIBRATE]
CUT_HEADS = {'cut', 'cut_thrust', 'curved_cut', 'straight_cut'}
FAMILIES = ('sword', 'fencing', 'spear', 'polearm', 'hammer_mace', 'other')
_WEAPONS = sorted(n for n in WPN.WEAPONS if not n.endswith('_halfsword'))   # a half-sword form is a grip, not a weapon


def capabilities(name):
    """What the weapon permits, DERIVED from its record by the engine's own functions. Pure."""
    c = Combatant('x', weapon=name)
    w, r = c.w, WPN.WEAPONS[name]
    heads, reach = set(S.afforded_heads(w, CFG)), S.reach_base(c, CFG)
    cap = set()
    if r['head_len'] <= CFG['GRAB_SHORT_REACH_M']:
        cap.add('short')                                  # contact.py's own dagger-class predicate
    elif r['wclass'] == 'bladed':
        cap.add('bladed')
    else:
        cap.add('hafted')
    cap.add('one_hand' if r['hands'] == 1 else 'two_hand')
    if 'point' in heads: cap.add('thrust')
    if heads & CUT_HEADS: cap.add('cut')
    if r['head'] == 'blunt': cap.add('percuss')           # native crushing head, not the weak reversed-grip option
    if S.affords_halfsword(w): cap.add('halfsword')
    if WP.spine(w) > 0: cap.add('spine')
    if WP.edge_lines(w) > 0: cap.add('edges')
    if WP.grip_choke_max(w) >= 0.5: cap.add('choke')
    if len(r.get('mode_elements') or []) >= 2: cap.add('multi_mode')
    cap.add('reach_close' if reach < REACH_CLOSE else 'reach_long' if reach >= REACH_LONG else 'reach_mid')
    if 'reach_long' in cap: cap.add('long')
    if reach >= REACH_CLOSE: cap.add('reach')            # not a close-range weapon
    if r['wclass'] == 'bladed' and 'short' in cap: cap.add('bladed')   # a dagger is a bladed weapon too
    return cap


def family(name):
    """The organising label, derived from primitives in a fixed order. A weapon belongs to one family; what it may PRACTISE
    is decided by capability (`practice`), so a poleaxe sits in hammer_mace and still practises a polearm tradition."""
    r, c = WPN.WEAPONS[name], capabilities(name)
    if 'short' in c: return 'other'                        # dagger-class and unarmed
    if r['wclass'] == 'bladed':
        if 'multi_mode' in c: return 'other'               # the hook sword: two fight-modes on one blade
        return 'fencing' if r['head'] == 'point' else 'sword'
    if r['head'] == 'blunt':
        return 'hammer_mace' if (r['wclass'] == 'hafted_block' or 'multi_mode' in c) else 'other'   # the bare staff is 'other'
    return 'spear' if r['head'] == 'point' else 'polearm'


CAPS = {n: capabilities(n) for n in _WEAPONS}
FAMILY = {n: family(n) for n in _WEAPONS}

# ── ACTIONS ───────────────────────────────────────────────────────────────────────────────────────────────────────
# kind: gate = an existing `if` a held ability widens (closed by default); choice = a member of the round's choice set
# (`wrapper.ROUND_CHOICES`, precedent B18.09 `switch`). status: what exists today. `site` was read on 6a0af85.
ACTIONS = {
    'counter_window': dict(kind='gate', status='NEEDS-GATE', site='wrapper.py:397 `if read_win and commit>=S.deep_commit(...)`',
                           does='when the holder wins the read, the counter attempt is offered at a shallower commit than the deep edge (splits the block from the steal)'),
    'steal_window': dict(kind='gate', status='NEEDS-GATE', site='wrapper.py:397, the Indes steal inside the same block',
                         does='when the holder wins the read, the initiative steal is offered at a shallower commit'),
    'grab_open': dict(kind='gate', status='NEEDS-GATE', site='contact.py:27-36 `grab_available`',
                      does='a grab is offered from a closed exchange without a prior opening (already open to dagger-class weapons, so useless to them)'),
    'disengage_open': dict(kind='gate', status='NEEDS-GATE', site='combat_systems.py:863 `disengage_attempt_p`',
                           does='a floor under the fighting withdrawal\'s attempt rate when the holder is not out-levered in the bind (the site is a continuous logistic, not an `if`: the gate is a floor on `bind_deficit`)'),
}

# ── LEVER -> SKILL DOMAIN ─────────────────────────────────────────────────────────────────────────────────────────
# The axis a lever's own site already reads (balance_eff, mode_sigma, bind_sigma, grab_sigma). A lever with no entry has no axis its
# site reads and carries NO skill gate: perceptual levers (`reading` is Perception alone, PC-18), the counter pair and `tempo`
# (reflex, tempo, disposition), `stophit`, `disengage`, `close`, `handling`, `armour_work`, and `edge_grab`, whose own term already
# subtracts skill('grab') (contact.py:45), so a grab tier on it would zero the effect. [ASSUMPTION; medium]
HEAVY = frozenset({'visual', 'precommit', 'tempo', 'balance', 'measure'})
LEVER_SKILL = {
    'balance': 'balance', 'measure': 'balance', 'pursuit': 'balance',           # balance_eff: foot_meas (reach_sigma), pursuit_sigma
    'tactile': 'bind', 'leverage': 'bind', 'spine_press': 'bind',              # bind_sigma reads skill('bind')
    'guard_prior_parry': 'parry', 'guard_prior_dodge': 'dodge', 'guard_prior_wind': 'bind',   # the mode the guard prior weights (mode_sigma)
    'grapple_control': 'grab',                                                  # grab_sigma
}

# ── TRADITIONS ────────────────────────────────────────────────────────────────────────────────────────────────────
# id: (title, home family, capabilities the tradition needs, representative weapon for --measure)
TRADITIONS = {
    'binding_hand':       ('The Binding Hand', 'sword', {'bladed', 'cut'}, 'longsword'),
    'commit_reader':      ('The Commit Reader', 'sword', {'bladed'}, 'arming'),
    'armoured_close':     ('Armoured Close Work', 'sword', {'halfsword'}, 'longsword'),
    'tempo_fencing':      ('Tempo Fencing', 'fencing', {'bladed', 'thrust', 'reach'}, 'rapier'),
    'blade_and_dagger':   ('Blade and Dagger', 'fencing', {'one_hand', 'thrust'}, 'rapier'),
    'point_and_distance': ('Point and Distance', 'spear', {'hafted', 'thrust', 'long'}, 'spear'),
    'shaft_and_bind':     ('Shaft and Bind', 'spear', {'hafted', 'choke'}, 'spear'),
    'reach_and_sweep':    ('Reach and Sweep', 'polearm', {'hafted', 'cut', 'long'}, 'glaive'),
    'inside_the_head':    ('Inside the Head', 'polearm', {'hafted', 'choke'}, 'glaive'),
    'weight_and_timing':  ('Weight and Timing', 'hammer_mace', {'percuss', 'hafted'}, 'bec_de_corbin'),
    'breaking_armour':    ('Breaking Armour', 'hammer_mace', {'percuss', 'hafted'}, 'mace'),
    'close_grappling':    ('Close Grappling', 'other', {'short'}, 'dagger'),
    'staff_and_pole':     ('Staff and Pole', 'other', {'hafted', 'percuss', 'choke'}, 'staff'),
}

# ── ABILITIES ─────────────────────────────────────────────────────────────────────────────────────────────────────
# role: F foundation, D development, K keystone. (lever, op, value): the one lever effect, or None for a gate-only ability.
# `skill` = (axis, tier) or None; `needs` = capabilities beyond the tradition's; `req` = abilities of the same tradition.
ABILITIES = {}


def _ab(tid, aid, role, lever, op, value, opens=(), needs=(), skill=None, req=(), text=''):
    assert aid not in ABILITIES, aid
    ABILITIES[aid] = dict(tradition=tid, role=role, lever=lever, op=op, value=value, opens=tuple(opens),
                          needs=set(needs), skill=skill, req=tuple(req), text=text)


# VALUES, all [SIM-CALIBRATE]. The five HEAVY levers (HEAVY, above) act on every draw and moved a mirror result by up to 9-19 points at x1.25 (00_head.md,
# measured on 6a0af85), so they take the factors the sweep put nearest the band (x1.05 to x1.12). Every other lever keeps kits_draft's
# placement rule: amplifiers 1.15-1.60, mitigators 0.40-0.90, additives 0.10-0.25.
_ab('binding_hand', 'bh_feel', 'F', 'tactile', '*', 1.20, skill=('bind', 1), text="feels the other blade's pressure and intent through the bind")
_ab('binding_hand', 'bh_wrest', 'D', 'leverage', '*', 1.20, skill=('bind', 2), req=('bh_feel',), text="turns a held bind to their disadvantage with the strong part of the blade")
_ab('binding_hand', 'bh_ridge', 'D', 'spine_press', '*', 1.50, needs=('spine',), skill=('bind', 2), req=('bh_feel',), text="presses along the back of a single-edged blade")
_ab('binding_hand', 'bh_take_the_lead', 'K', None, None, None, opens=('steal_window',), skill=('bind', 3), req=('bh_wrest',), text="feels a bind forming and, winning the read, takes the initiative from a shallower commit")

_ab('commit_reader', 'cr_whole_body', 'F', 'visual', '*', 1.05, text="watches the whole body, not the blade, so the coming action is seen earlier")
_ab('commit_reader', 'cr_wait', 'D', 'counter_select', '*', 1.30, req=('cr_whole_body',), text="reaches for the in-tempo counter more readily")
_ab('commit_reader', 'cr_answer', 'D', 'counter_success', '+', 0.12, req=('cr_whole_body',), text="lands the counter more often")
_ab('commit_reader', 'cr_early_door', 'K', 'anti_overcommit', '+', 0.20, opens=('counter_window',), req=('cr_wait', 'cr_answer'), text="counters off a shallower commit, and does not overextend doing it")

_ab('armoured_close', 'ac_shorten', 'F', 'balance', '*', 1.12, needs=('halfsword',), skill=('balance', 1), text="keeps a stable base inside, in the half-sword grip")
_ab('armoured_close', 'ac_gap_thrust', 'D', 'handling', '*', 0.80, needs=('halfsword',), req=('ac_shorten',), text="the shortened grip costs less weapon handling")
_ab('armoured_close', 'ac_wrestle', 'D', 'grapple_control', '*', 1.25, skill=('grab', 1), req=('ac_shorten',), text="controls the other fighter once in contact")
_ab('armoured_close', 'ac_close_throw', 'K', None, None, None, opens=('grab_open',), skill=('grab', 2), req=('ac_gap_thrust', 'ac_wrestle'), text="takes hold from a closed exchange with no opening made first")

_ab('tempo_fencing', 'tf_time', 'F', 'tempo', '*', 1.05, text="acts in the other's slow moments and keeps the initiative once taken")
_ab('tempo_fencing', 'tf_measure', 'D', 'measure', '*', 1.05, skill=('balance', 2), req=('tf_time',), text="holds the distance at which the point threatens and the other cannot")
_ab('tempo_fencing', 'tf_intent', 'D', 'precommit', '*', 1.08, req=('tf_time',), text="reads the attack in its preparation, before it is committed")
_ab('tempo_fencing', 'tf_stop', 'K', 'stophit', '*', 1.25, opens=('counter_window',), needs=('thrust',), req=('tf_measure', 'tf_intent'), text="meets the approach with the point, and answers a deep commit from a shallower one")

_ab('blade_and_dagger', 'bd_guard', 'F', 'guard_prior_parry', '*', 1.30, skill=('parry', 1), text="a habitual parry when the read is lost")
_ab('blade_and_dagger', 'bd_poise', 'D', 'balance', '*', 1.12, skill=('balance', 1), req=('bd_guard',), text="a narrow, stable stance behind the parry")
_ab('blade_and_dagger', 'bd_hidden', 'D', 'edge_read', '*', 1.25, needs=('edges',), req=('bd_guard',), text="hides the line of the return with a double edge")
_ab('blade_and_dagger', 'bd_riposte_hand', 'K', 'close', '*', 1.25, opens=('counter_window',), needs=('one_hand',), req=('bd_guard', 'bd_hidden'), text="the off-hand parry opens a counter from a shallower commit, and the closing step follows")

_ab('point_and_distance', 'pd_footing', 'F', 'balance', '*', 1.12, skill=('balance', 1), text="keeps a stable, mobile base")
_ab('point_and_distance', 'pd_break', 'D', 'disengage', '*', 1.25, req=('pd_footing',), text="breaks away cleanly from a lost bind")
_ab('point_and_distance', 'pd_threaten', 'D', 'stophit', '*', 1.25, req=('pd_footing',), text="the long point threatens whoever closes")
_ab('point_and_distance', 'pd_keep_away', 'K', 'guard_prior_dodge', '*', 1.25, opens=('disengage_open',), skill=('dodge', 2), req=('pd_break',), text="withdraws and re-presents the point without first being out-levered")

_ab('shaft_and_bind', 'sb_gather', 'F', 'choke_control', '*', 0.75, needs=('choke',), text="gathers a long shaft in without telegraphing it")
_ab('shaft_and_bind', 'sb_leverage', 'D', 'leverage', '*', 1.20, skill=('bind', 1), req=('sb_gather',), text="levers along the shaft")
_ab('shaft_and_bind', 'sb_wind_habit', 'D', 'guard_prior_wind', '*', 1.30, skill=('bind', 2), req=('sb_gather',), text="a habitual bind when the read is lost")
_ab('shaft_and_bind', 'sb_beat_aside', 'K', 'tactile', '*', 1.20, opens=('counter_window',), skill=('bind', 3), req=('sb_leverage', 'sb_wind_habit'), text="feels a deep thrust arrive along the shaft and answers it from a shallower commit")

_ab('reach_and_sweep', 'rs_reach', 'F', 'measure', '*', 1.05, skill=('balance', 1), text="uses the length: stays where only the head threatens")
_ab('reach_and_sweep', 'rs_weight', 'D', 'anti_overcommit', '+', 0.25, req=('rs_reach',), text="recovers a heavy head after a swing")
_ab('reach_and_sweep', 'rs_follow', 'D', 'tempo', '*', 1.05, req=('rs_reach',), text="follows one swing with the next before the other can answer")
_ab('reach_and_sweep', 'rs_sweep', 'K', 'leverage', '*', 1.20, opens=('steal_window',), skill=('bind', 2), req=('rs_weight', 'rs_follow'), text="answers a shallower commit with a sweep that takes the initiative")

_ab('inside_the_head', 'ih_gather', 'F', 'choke_control', '*', 0.75, needs=('choke',), text="gathers the shaft in to fight when closed upon")
_ab('inside_the_head', 'ih_shaft_lever', 'D', 'leverage', '*', 1.20, skill=('bind', 1), req=('ih_gather',), text="levers close along a gathered shaft")
_ab('inside_the_head', 'ih_butt', 'D', 'grapple_control', '*', 1.20, skill=('grab', 1), req=('ih_gather',), text="uses the butt and shaft in contact")
_ab('inside_the_head', 'ih_press', 'K', None, None, None, opens=('grab_open',), skill=('grab', 2), req=('ih_shaft_lever', 'ih_butt'), text="takes hold from a closed exchange with no opening made first")

_ab('weight_and_timing', 'wt_heft', 'F', 'handling', '*', 0.80, text="a heavy head demands less of the hands")
_ab('weight_and_timing', 'wt_recover', 'D', 'anti_overcommit', '+', 0.20, req=('wt_heft',), text="recovers a heavy head after a swing")
_ab('weight_and_timing', 'wt_poise', 'D', 'balance', '*', 1.12, skill=('balance', 2), req=('wt_heft',), text="swings from a stable base")
_ab('weight_and_timing', 'wt_rebound', 'K', 'counter_success', '+', 0.10, opens=('counter_window',), req=('wt_recover', 'wt_poise'), text="lets the rebound of a blocked blow answer from a shallower commit")

_ab('breaking_armour', 'ba_work', 'F', 'armour_work', '*', 1.20, text="places the blow where the harness gives")
_ab('breaking_armour', 'ba_feel', 'D', 'tactile', '*', 1.20, skill=('bind', 1), req=('ba_work',), text="feels where the plate gives under the head")
_ab('breaking_armour', 'ba_close', 'D', 'close', '*', 1.25, req=('ba_work',), text="closes on an armoured fighter")
_ab('breaking_armour', 'ba_shock', 'K', 'grapple_control', '*', 1.20, opens=('steal_window',), skill=('grab', 2), req=('ba_feel', 'ba_close'), text="answers a shallower commit with a crushing blow that takes the initiative, and the grip holds him there")

_ab('close_grappling', 'cg_grip', 'F', 'edge_grab', '*', 0.50, text="seizes a live blade with less hurt")
_ab('close_grappling', 'cg_inside', 'D', 'close', '*', 1.25, req=('cg_grip',), text="gets inside the longer weapon")
_ab('close_grappling', 'cg_hold', 'D', 'grapple_control', '*', 1.25, skill=('grab', 2), req=('cg_grip',), text="controls what it holds")
_ab('close_grappling', 'cg_throw', 'K', 'balance', '*', 1.12, opens=('steal_window',), skill=('balance', 2), req=('cg_inside', 'cg_hold'), text="a hold that puts the other down takes the initiative from a shallower commit")

_ab('staff_and_pole', 'sp_gather', 'F', 'choke_control', '*', 0.75, needs=('choke',), text="gathers a long shaft in without telegraphing it")
_ab('staff_and_pole', 'sp_measure', 'D', 'measure', '*', 1.05, skill=('balance', 1), req=('sp_gather',), text="keeps the other at the length of the staff")
_ab('staff_and_pole', 'sp_lever', 'D', 'leverage', '*', 1.20, skill=('bind', 1), req=('sp_gather',), text="levers with both hands along the shaft")
_ab('staff_and_pole', 'sp_keep_off', 'K', 'guard_prior_parry', '*', 1.25, opens=('disengage_open',), skill=('parry', 2), req=('sp_measure', 'sp_lever'), text="parries by habit and breaks away to the staff's length")


# Both parties wear it in --measure; the engine's default is 'light', which is not rigid, so the half-sword never fires and armour defeat sees no plate.
ARMOUR_VS = {'armoured_close': 'heavy', 'breaking_armour': 'heavy'}

# ── LINEAGE ───────────────────────────────────────────────────────────────────────────────────────────────────────
# Each of the nine abilities authored in `ability_primitives.ABILITIES` is a primitive this suite already holds: the suite
# ability on the SAME lever and op that would replace it. The historical name is lineage, not a tradition. (Two historical
# abilities, mezzo_tempo and zwerchhau, are one primitive.)
LINEAGE = {'indes': 'cr_answer', 'staerke_schwaeche': 'bh_wrest', 'mezzo_tempo': 'cr_wait', 'misura': 'tf_measure',
           'true_times': 'rs_weight', 'atajo': 'sb_leverage', 'shinogi': 'bh_ridge', 'zwerchhau': 'cr_wait',
           'ringen_am_schwert': 'cg_grip'}


# ── DERIVED ───────────────────────────────────────────────────────────────────────────────────────────────────────
def practice(tid):
    """The weapons that can practise tradition `tid`: every tradition need holds. Weapon gating, computed."""
    need = TRADITIONS[tid][2]
    return [n for n in _WEAPONS if need <= CAPS[n]]


def usable(aid, tid=None):
    """The weapons on which ability `aid` can act at all: the tradition's needs plus its own."""
    a = ABILITIES[aid]
    return [n for n in practice(a['tradition']) if a['needs'] <= CAPS[n]]


def lever_status(lever):
    return None if lever is None else 'LIVE' if lever in LEVERS_LIVE else 'NEW' if lever in LEVERS_NEW else 'MISSING'


def signature(tid):
    ab = [a for a in ABILITIES.values() if a['tradition'] == tid]
    return {a['lever'] for a in ab if a['lever']} | {o for a in ab for o in a['opens']}


def overlap(t1, t2):
    s1, s2 = signature(t1), signature(t2)
    return len(s1 & s2) / len(s1 | s2)


def depth(aid, seen=()):
    if aid in seen: raise ValueError(f"requirement cycle at {aid}")
    return 1 + max((depth(r, seen + (aid,)) for r in ABILITIES[aid]['req']), default=0)


# ── TABLES (generated) ────────────────────────────────────────────────────────────────────────────────────────────
def tables():
    L = []
    P = L.append
    P("# Generated tables — do not edit; `python -I suite.py --tables > 01_suite_tables.md`\n")
    P("## Weapon families (derived from the record by `family()`; capabilities by `capabilities()`)\n")
    P("| family | weapons (n) | members |\n|---|---|---|")
    for f in FAMILIES:
        m = [n for n in _WEAPONS if FAMILY[n] == f]
        P(f"| {f} | {len(m)} | {', '.join(m)} |")
    P("\n| weapon | family | capabilities |\n|---|---|---|")
    for n in _WEAPONS:
        P(f"| {n} | {FAMILY[n]} | {', '.join(sorted(CAPS[n]))} |")
    P("\n## Traditions\n")
    P("| tradition | home | needs | can practise (n) | lever signature | opens |\n|---|---|---|---|---|---|")
    for tid, (title, home, need, _rep) in TRADITIONS.items():
        ab = [a for a in ABILITIES.values() if a['tradition'] == tid]
        lv = sorted({a['lever'] for a in ab if a['lever']})
        op = sorted({o for a in ab for o in a['opens']})
        P(f"| {title} (`{tid}`) | {home} | {', '.join(sorted(need))} | {len(practice(tid))} | {', '.join(lv)} | {', '.join(op) or '-'} |")
    P("\n## Abilities\n")
    for tid, (title, home, need, _rep) in TRADITIONS.items():
        P(f"### {title} (`{tid}`, home {home}; practised on: {', '.join(practice(tid))})\n")
        P("| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |\n|---|---|---|---|---|---|---|---|---|")
        for aid, a in ABILITIES.items():
            if a['tradition'] != tid: continue
            eff = '-' if a['lever'] is None else f"{a['lever']} {a['op']}{a['value']} ({lever_status(a['lever'])})"
            sk = '-' if a['skill'] is None else f"{a['skill'][0]} {a['skill'][1]}"
            P(f"| `{aid}` | {a['role']} | {eff} | {', '.join(a['opens']) or '-'} | {', '.join(sorted(a['needs'])) or '-'} | {sk} | "
              f"{', '.join(a['req']) or '-'} | {len(usable(aid))} | {a['text']} |")
        P("")
    P("## What each part needs from the module\n")
    P("| item | kind | status | where | does |\n|---|---|---|---|---|")
    used_new = sorted({a['lever'] for a in ABILITIES.values() if lever_status(a['lever']) == 'NEW'})
    for lv in used_new:
        P(f"| `{lv}` | lever | NEEDS-LEVER | {LEVERS_NEW[lv]['site']} | {LEVERS_NEW[lv]['form']} |")
    used_act = sorted({o for a in ABILITIES.values() for o in a['opens']})
    for ac in used_act:
        P(f"| `{ac}` | {ACTIONS[ac]['kind']} | {ACTIONS[ac]['status']} | {ACTIONS[ac]['site']} | {ACTIONS[ac]['does']} |")
    P("| skill tier read | gate | NEEDS-GATE | `ability_primitives._invested` | an ability whose skill axis is below its tier is skipped, as an untaught one is |")
    P("| `grab` in `AXES` | slot | NEEDS-SLOT | `attributes.AXES` | the engine reads `skill('grab')` and the slot family withholds it (R-PC-43) |")
    live = [a for a in ABILITIES.values() if lever_status(a['lever']) == 'LIVE']
    P(f"\nAbilities: {len(ABILITIES)}; lever effect LIVE {len(live)}, NEW {sum(1 for a in ABILITIES.values() if lever_status(a['lever']) == 'NEW')}, "
      f"gate-only {sum(1 for a in ABILITIES.values() if a['lever'] is None)}; opening an action {sum(1 for a in ABILITIES.values() if a['opens'])}; "
      f"opening a gate {sum(1 for a in ABILITIES.values() if any(ACTIONS[o]['kind'] == 'gate' for o in a['opens']))}.")
    P("\n## Lineage: the nine live authored abilities and the suite ability on the same lever\n")
    P("| live ability | lever | suite ability | tradition |\n|---|---|---|---|")
    for old, new in LINEAGE.items():
        P(f"| `{old}` | {AP.ABILITIES[old]['lever']} {AP.ABILITIES[old]['op']}{AP.ABILITIES[old]['value']} | `{new}` | {ABILITIES[new]['tradition']} |")
    P("\n## Closest pairs by signature (levers and actions opened; Jaccard)\n")
    P("| pair | overlap | shared |\n|---|---|---|")
    pairs = sorted(((overlap(a, b), a, b) for a, b in itertools.combinations(TRADITIONS, 2)), reverse=True)[:8]
    for o, a, b in pairs:
        P(f"| {a} / {b} | {o:.2f} | {', '.join(sorted(signature(a) & signature(b)))} |")
    return "\n".join(L) + "\n"


# ── CHECKS ────────────────────────────────────────────────────────────────────────────────────────────────────────
def check():
    fails = []

    def ck(cond, msg):
        if not cond: fails.append(msg)

    # structure
    for tid, (_t, home, need, rep) in TRADITIONS.items():
        ab = {k: a for k, a in ABILITIES.items() if a['tradition'] == tid}
        ck(home in FAMILIES, f"{tid}: unknown home {home}")
        ck(len(ab) == 4, f"{tid}: {len(ab)} abilities, not 4")
        ck(sorted(a['role'] for a in ab.values()) == ['D', 'D', 'F', 'K'], f"{tid}: roles are not F, D, D, K")
        ck(any(a['opens'] for a in ab.values() if a['role'] == 'K'), f"{tid}: the keystone opens no action")
        lv = [a['lever'] for a in ab.values() if a['lever']]
        ck(len(lv) == len(set(lv)), f"{tid}: two abilities on one lever")
        ck(rep in practice(tid), f"{tid}: representative weapon {rep} cannot practise it")
        ck(rep in CAPS and FAMILY[rep] in FAMILIES, f"{tid}: bad representative {rep}")
        ck(any(FAMILY[n] == home for n in practice(tid)), f"{tid}: no weapon of its home family can practise it")
    for aid, a in ABILITIES.items():
        ck(a['tradition'] in TRADITIONS, f"{aid}: unknown tradition")
        ck(a['lever'] is None or lever_status(a['lever']) != 'MISSING', f"{aid}: lever {a['lever']} is neither live nor specified")
        ck(all(o in ACTIONS for o in a['opens']), f"{aid}: opens an unknown action")
        ck(a['lever'] is not None or a['opens'], f"{aid}: no lever and opens nothing")
        ck(a['skill'] is None or (a['skill'][0] in SKILL_AXES and a['skill'][1] in TIER), f"{aid}: bad skill {a['skill']}")
        ck(all(r in ABILITIES and ABILITIES[r]['tradition'] == a['tradition'] for r in a['req']), f"{aid}: bad requirement")
        ck(depth(aid) <= 3, f"{aid}: chain deeper than 3")
        ck(len(usable(aid)) >= 1, f"{aid}: no weapon it can act on")
        ck(aid not in AP.ABILITIES, f"{aid}: collides with a live ability")
        if a['lever'] is not None:   # no exemption for an ability that opens an action: a lever's skill is the axis its site reads, or none
            ck((a['skill'][0] if a['skill'] else None) == LEVER_SKILL.get(a['lever']), f"{aid}: skill {a['skill']} is not its lever's axis {LEVER_SKILL.get(a['lever'])}")
        if a['lever'] is not None:
            v, op = a['value'], a['op']
            ok = (1.03 <= v <= 1.15) if a['lever'] in HEAVY else (op == '+' and 0.10 <= v <= 0.25 or op == '*' and (1.15 <= v <= 1.60 or 0.40 <= v <= 0.90))
            ck(ok, f"{aid}: value {op}{v} outside the placement range for its lever")
        # a gate that is already open on every weapon the tradition can practise opens nothing (grab_open on dagger-class weapons)
        if 'grab_open' in a['opens']:
            ck(any('short' not in CAPS[n] for n in usable(aid)), f"{aid}: grab_open is already open on every weapon it acts on")
    authored = {k for k, a in AP.ABILITIES.items() if a['grade'] != 'GENERIC'}
    ck(set(LINEAGE) == authored, f"LINEAGE covers {sorted(set(LINEAGE) ^ authored)} wrongly: the live authored abilities are {sorted(authored)}")
    for old, new in LINEAGE.items():
        if old in AP.ABILITIES and new in ABILITIES:
            ck((AP.ABILITIES[old]['lever'], AP.ABILITIES[old]['op']) == (ABILITIES[new]['lever'], ABILITIES[new]['op']),
               f"lineage {old} -> {new}: lever or op differs")
    for lv in LEVERS_NEW:
        ck(lv not in LEVERS_LIVE, f"new lever {lv} is already live")
    # the ordered claims of the head: families partition the roster; distinctness
    ck(sum(1 for n in _WEAPONS if FAMILY[n] in FAMILIES) == len(_WEAPONS), "family() left a weapon out")
    for f in FAMILIES:
        ck(any(FAMILY[n] == f for n in _WEAPONS), f"family {f} is empty")
        homes = [t for t, v in TRADITIONS.items() if v[1] == f]
        ck(len(homes) >= 2, f"family {f} has {len(homes)} traditions, not at least 2")
        for a, b in itertools.combinations(homes, 2):
            ck(overlap(a, b) <= 0.34, f"{a}/{b}: same-family overlap {overlap(a, b):.2f} > 0.34")
    for a, b in itertools.combinations(TRADITIONS, 2):
        ck(overlap(a, b) <= 0.5, f"{a}/{b}: overlap {overlap(a, b):.2f} > 0.5")
    # the engine: load every live-lever ability into a process copy of the tables and fight
    saved_ab, saved_kit = dict(AP.ABILITIES), {k: list(v) for k, v in AP.TRADITION_KIT.items()}
    try:
        from engine.dice_engine import draw
        from modules.combat import wrapper as W
        for aid, a in ABILITIES.items():
            if lever_status(a['lever']) == 'LIVE':
                AP.ABILITIES[aid] = dict(tradition=a['tradition'], grade='SUITE', lever=a['lever'], op=a['op'], value=a['value'], desc=a['text'])
                AP.TRADITION_KIT.setdefault(a['tradition'], []).append(aid)
        crashed = 0
        for tid, (_t, _h, _n, rep) in TRADITIONS.items():
            eq = {k: 1 for k, a in ABILITIES.items() if a['tradition'] == tid and lever_status(a['lever']) == 'LIVE'}
            for s in range(30):
                try:
                    W.fight(Combatant('A', weapon=rep, tradition=tid, equipped=eq), Combatant('B', weapon=rep), CFG, draw.seeded(draw.H2("suite", s)))
                except Exception as e:   # noqa: BLE001
                    crashed += 1; fails.append(f"{tid}: fight raised {type(e).__name__}: {e}"); break
        # control: the same abilities held by a fighter of their OWN tradition change some result, so the inertness test below can fail
        moved = 0
        for tid, (_t, _h, _n, rep) in TRADITIONS.items():
            eq = {k: 1 for k, a in ABILITIES.items() if a['tradition'] == tid and lever_status(a['lever']) == 'LIVE'}
            for s in range(60):
                moved += (W.fight(Combatant('A', weapon=rep, tradition=tid, equipped=eq), Combatant('B', weapon=rep), CFG, draw.seeded(draw.H2("suite_inert", s)))
                          != W.fight(Combatant('A', weapon=rep, tradition=tid), Combatant('B', weapon=rep), CFG, draw.seeded(draw.H2("suite_inert", s))))
        ck(moved >= 10, f"control: taught abilities moved only {moved} results over 13 traditions x 60 seeds, so the inertness test cannot observe a leak")
        # inertness: the same abilities held by a fighter of ANOTHER tradition do nothing (the gate is tradition access)
        for tid, (_t, _h, _n, rep) in TRADITIONS.items():
            eq = {k: 1 for k, a in ABILITIES.items() if a['tradition'] == tid and lever_status(a['lever']) == 'LIVE'}
            other = 'german'
            same = 0
            for s in range(200):
                r1 = W.fight(Combatant('A', weapon=rep, tradition=other, equipped=eq), Combatant('B', weapon=rep), CFG, draw.seeded(draw.H2("suite_inert", s)))
                r0 = W.fight(Combatant('A', weapon=rep, tradition=other), Combatant('B', weapon=rep), CFG, draw.seeded(draw.H2("suite_inert", s)))
                same += (r1 == r0)
            ck(same == 200, f"{tid}: an untaught holder's result changed on {200 - same} of 200 seeds")
    finally:
        AP.ABILITIES.clear(); AP.ABILITIES.update(saved_ab)
        AP.TRADITION_KIT.clear(); AP.TRADITION_KIT.update(saved_kit)
    # the generated file
    path = os.path.join(HERE, '01_suite_tables.md')
    ck(os.path.exists(path) and open(path).read() == tables(), "01_suite_tables.md is not what --tables prints")
    return fails


def measure(n=300):
    """Each tradition's LIVE-lever abilities at level 1 against an untrained mirror on its representative weapon, paired seeds.
    Abilities on a NEW lever or opening an action are not in the engine and so are not in this figure."""
    wb = os.path.join(ROOT, 'systems', 'combat', 'combat_engine_v1', 'workbench')
    sys.path.insert(0, wb)
    from fight_trace import run_traced_fight
    saved_ab, saved_kit = dict(AP.ABILITIES), {k: list(v) for k, v in AP.TRADITION_KIT.items()}
    print("| tradition | weapon | armour | live-lever abilities held | dScore (pts) | flip % | texture % |\n|---|---|---|---|---|---|---|")
    try:
        for aid, a in ABILITIES.items():
            if lever_status(a['lever']) == 'LIVE':
                AP.ABILITIES[aid] = dict(tradition=a['tradition'], grade='SUITE', lever=a['lever'], op=a['op'], value=a['value'], desc=a['text'])
                AP.TRADITION_KIT.setdefault(a['tradition'], []).append(aid)
        for tid, (_t, _h, _n, rep) in TRADITIONS.items():
            eq = {k: 1 for k, a in ABILITIES.items() if a['tradition'] == tid and lever_status(a['lever']) == 'LIVE'}
            arm = ARMOUR_VS.get(tid, 'light')   # the two harness traditions are tested against a harness; `light` is the engine's default
            on, off, tex = [], [], 0
            for s in range(n):
                r1, e1 = run_traced_fight(Combatant('A', weapon=rep, tradition=tid, equipped=eq, armor=arm), Combatant('B', weapon=rep, tradition=tid, armor=arm), cfg=CFG, seed=s)
                r0, e0 = run_traced_fight(Combatant('A', weapon=rep, tradition=tid, armor=arm), Combatant('B', weapon=rep, tradition=tid, armor=arm), cfg=CFG, seed=s)
                on.append(r1); off.append(r0); tex += repr(e1) != repr(e0)
            d = (sum(on) - sum(off)) / n * 100
            flip = sum(a != b for a, b in zip(on, off)) / n * 100
            print(f"| {tid} | {rep} | {arm} | {len(eq)} | {d:+.1f} | {flip:.1f} | {tex / n * 100:.1f} |", flush=True)
    finally:
        AP.ABILITIES.clear(); AP.ABILITIES.update(saved_ab)
        AP.TRADITION_KIT.clear(); AP.TRADITION_KIT.update(saved_kit)


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else '--check'
    if arg == '--tables':
        sys.stdout.write(tables())
    elif arg == '--measure':
        measure()
    else:
        f = check()
        for m in f: print('FAIL', m)
        print(f"{len(f)} failures; {len(TRADITIONS)} traditions, {len(ABILITIES)} abilities, {len(CAPS)} weapons")
        sys.exit(1 if f else 0)
