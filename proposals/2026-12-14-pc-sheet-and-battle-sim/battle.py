"""battle.py — the strategy-RPG layer over the personal-combat engine. PROPOSED, NOT WIRED.

A map, two sides, a turn of two phases; each unit moves, then may attack. THE STRATEGY LAYER RESOLVES NOTHING: an attack order is ONE
call of `modules/combat/fight.py::fight_round` (one engagement: the two close, exchange blows, separate), on the keyed round draw
the engine's own fight uses, with each unit's `DuelState` (damage, Stamina, Concentration, poise) carried from fight to fight in this
loop's frame, as that function's docstring licenses for "a skirmish's or a field's own loop". The defender's answer is not a rule
here: it is the engine's exchange (the aggressors alternate, the defender may parry, dodge, wind or riposte). Nothing in this file
computes a probability of a blow; the FORECAST is a Monte-Carlo of the same `fight_round` on keys the played battle does not use.

THE VOCABULARY, one word per level (the engine's `turn` argument is its round index, so the map's "turn" is a different thing):
  exchange  one blow and its answer (the engine's `outcome` event, with its commit, read, mode and roll)
  round     one unit's action: an engagement (`fight_round`), or a move that fights no one
  phase     one side's whole action: PLAYER phase, then ENEMY phase
  turn      both phases

WHAT IT DOES NOT DO, and says so (00_head.md carries the list): terrain gives no combat bonus (the engine has no ground input); the
engine's coin, not the attacker, decides who strikes first in a round (`keyed_first`); a felled unit is incapacitated, not dead (the
mortal-wound draw is the season's, not this loop's); both sides are played by the AI below, so no human order is taken yet.

    python -I battle.py --check              determinism, legality of every order, the duel equivalence, the forecast control
    python -I battle.py --text               the scenario as plain lines
    python -I battle.py --html 02_replay.html    the replay (one file; steps by exchange, round, phase or turn)
    python -I battle.py --forecast ID ID     the forecast panel for one clash at full health
"""
import heapq
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # `python -I` puts nothing on the path
import sheet as SH   # noqa: E402  (sheet.py puts the repository root and the workbench on sys.path)
from engine.dice_engine import draw as KD                             # noqa: E402
from engine.season.queries.inputs import DuelRoundInput, DuelState   # noqa: E402
from modules.combat import fight as ENTRY                            # noqa: E402
from modules.combat import wrapper as W                              # noqa: E402
import fight_record as FR                                            # noqa: E402

HERE = SH.HERE
SC = SH.SCENARIO
MAP = SC['map']
W_TILES, H_TILES = len(MAP[0]), len(MAP)
R = SH.RULES


# ── THE MAP ───────────────────────────────────────────────────────────────────────────────────────────────────────
def tile_cost(x, y):
    """Cost to enter (x, y), or None where it cannot be entered (a wall, or off the map)."""
    if not (0 <= x < W_TILES and 0 <= y < H_TILES):
        return None
    return R['terrain_cost'].get(MAP[y][x])   # '#' has no cost row: a wall


def neighbours(x, y):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if tile_cost(x + dx, y + dy) is not None:
            yield x + dx, y + dy


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reach_field(sources):
    """Terrain distance from the nearest of `sources` to every tile, ignoring units (how far an enemy is, for an advance)."""
    d, pq = {}, [(0, s) for s in sources]
    heapq.heapify(pq)
    while pq:
        c, t = heapq.heappop(pq)
        if t in d:
            continue
        d[t] = c
        for n in neighbours(*t):
            if n not in d:
                heapq.heappush(pq, (c + tile_cost(*n), n))
    return d


# ── UNITS ─────────────────────────────────────────────────────────────────────────────────────────────────────────
class Unit:
    """One sheet on the map. `state` is the engine's `DuelState`; `status` is active, felled or yielded; the Combatant and its record party are
    built once from the sheet (`sheet.combatant`), exactly what the fight builds its own Combatants from."""

    def __init__(self, raw, pos):
        self.raw, self.id, self.name, self.side = raw, raw['id'], raw['name'], raw['side']
        self.c = SH.combatant(raw)
        self.party = FR.party_of_combatant(self.c)
        self.fig = SH.figures(raw, self.c)
        self.pos, self.state, self.status = tuple(pos), DuelState(), 'active'

    @property
    def hp(self):
        return max(0, self.fig['health'] - self.state.cumulative_damage)

    @property
    def active(self):
        return self.status == 'active'


def reachable(u, units):
    """`{tile: (cost, previous tile, may_stop)}` over the tiles `u` can walk through this phase. It cannot enter a wall or a tile an enemy holds,
    may pass through a friend and may not stop on one (`may_stop` is false there)."""
    foe = {v.pos for v in units if v.active and v.side != u.side}
    friend = {v.pos for v in units if v.active and v.side == u.side and v is not u}
    best, prev, pq = {u.pos: 0}, {u.pos: None}, [(0, u.pos)]
    while pq:
        c, t = heapq.heappop(pq)
        if c > best[t]:
            continue
        for n in neighbours(*t):
            nc = c + tile_cost(*n)
            if n in foe or nc > u.fig['move'] or nc >= best.get(n, 1e9):
                continue
            best[n], prev[n] = nc, t
            heapq.heappush(pq, (nc, n))
    return {t: (c, prev[t], t not in friend) for t, c in best.items()}


def path_to(tile, table):
    out = []
    while tile is not None:
        out.append(tile)
        tile = table[tile][1]
    return out[::-1]


# ── THE ENGINE CALL, AND THE FORECAST ─────────────────────────────────────────────────────────────────────────────
def root_key():
    return KD.H2(SC['seed'], 0)


def clash(att, dfn, states, rnd, draw_, prev_closed=False):
    """ONE engine round between `att` (claimant A) and `dfn`, from `states` (a pair of DuelState, A's first), on the round draw `draw_`."""
    rec = FR.record_of(att.party, dfn.party)
    return ENTRY.fight_round(DuelRoundInput(fighters=rec, states=states, plans=({}, {}), round=rnd, prev_closed=prev_closed), draw_)


def forecast(att, dfn, tag, samples=None):
    """The Monte-Carlo of one clash from the units' CURRENT states: `samples` rounds of the same entry on keys `forecast:<tag>:i`, none of them
    a key the played battle uses. Per side: chance to fell, to yield, to land a blow (wounds per attempt), mean damage per wound and per round,
    chance a blow is Overwhelming (the engine's top degree), and the share of rounds it opens."""
    n = samples or SC['forecast']['samples']
    base = KD.H2(root_key(), f"forecast:{tag}")
    ids = (att.id, dfn.id)
    acc = {i: dict(fell=0, yld=0, wounds=0, dmg=0, tries=0, rolls=0, over=0, first=0) for i in ids}
    ex = 0
    for i in range(n):
        out = clash(att, dfn, (att.state, dfn.state), 1, KD.seeded(KD.H2(base, i)))
        ex += out.exchanges
        if out.felled: acc[out.felled]['fell'] += 1
        if out.yielded: acc[out.yielded]['yld'] += 1
        for pid in ids: acc[pid]['tries'] += out.attempts.get(pid, 0)
        for e in out.trace:
            if e['kind'] == 'wound' and e['by'] in acc:
                acc[e['by']]['wounds'] += 1; acc[e['by']]['dmg'] += e['damage']
            elif e['kind'] == 'roll':
                acc[e['aggressor']]['rolls'] += 1; acc[e['aggressor']]['over'] += e['degree'] == 'overwhelming'
            elif e['kind'] == 'round_start':
                acc[e['first']]['first'] += 1
    f = {'samples': n, 'exchanges': round(ex / n, 2)}
    for u in (att, dfn):
        a = acc[u.id]
        f[u.id] = dict(hp=u.hp, hp_full=u.fig['health'], fell=a['fell'] / n, yield_=a['yld'] / n,
                       hit=a['wounds'] / a['tries'] if a['tries'] else 0.0, dmg=a['dmg'] / a['wounds'] if a['wounds'] else 0.0,
                       dmg_round=a['dmg'] / n, over=a['over'] / a['rolls'] if a['rolls'] else 0.0, attempts=a['tries'] / n, first=a['first'] / n)
    return f


# ── A ROUND'S TRACE AS STEPS ──────────────────────────────────────────────────────────────────────────────────────
def steps_of_round(trace, names, full):
    """The engine's trace for one round as replay steps: approach, stop-hit, exchange (commit, read, mode, roll, wounds, outcome), disengage and the
    ending. Pure; it reads the events and invents none. `full` is `{id: health_full}`, for the health a wound leaves."""
    steps, buf, wounds = [], [], []
    N = lambda i: names.get(i, i)

    def hp_after(ws):
        return {w['victim']: max(0, full[w['victim']] - w['cumulative']) for w in ws}

    def take_wounds():
        ws, wounds[:] = list(wounds), []
        return ws

    for e in trace:
        k = e['kind']
        if k == 'round_start':
            steps.append(dict(k='open', first=e['first'], text=f"{N(e['first'])} has the first move of the round."))
        elif k == 'engagement_start':
            steps.append(dict(k='measure', text=f"They meet at {'close' if e['closed'] else 'open'} measure: {N(e['longer'])}'s weapon is the longer by "
                                                 f"{abs(e['reach_A'] - e['reach_B']):.2f}."))
        elif k == 'approach':
            steps.append(dict(k='approach', text=f"{N(e['shorter'])} closes on {N(e['longer'])}; "
                                                 f"{'inside the point' if e['just_closed'] else 'the gap is ' + str(e['gap'])}; a stop-hit is {e['stophit_p']:.0%} likely."))
        elif k == 'stophit':
            steps.append(dict(k='stophit', who=e['longer'], text=f"{N(e['longer'])} stop-hits as {N(e['shorter'])} closes ({e['degree']} at pool {e['pool']:g})."))
        elif k == 'disengage':
            steps.append(dict(k='disengage', text=f"{N(e['shorter'])} tries to break off; {'it works' if e['ok'] else 'it does not, and ' + N(e['longer']) + ' follows'}."))
        elif k in ('commit', 'read', 'mode', 'roll', 'contact', 'turned'):
            buf.append(e)
        elif k == 'wound':
            wounds.append(e)
            if steps and steps[-1]['k'] in ('stophit', 'disengage'):   # a blow struck outside an exchange belongs to the step that struck it
                steps[-1].setdefault('dmg', []).append([e['by'], e['victim'], e['damage'], e['source']])
                steps[-1]['hp'] = {**steps[-1].get('hp', {}), **hp_after([e])}
                steps[-1]['text'] += f" It wounds {N(e['victim'])} for {e['damage']}."
                wounds.pop()
        elif k == 'outcome':
            ev = {x['kind']: x for x in buf}
            ws = take_wounds()
            c, rd, md, ro = ev.get('commit', {}), ev.get('read', {}), ev.get('mode', {}), ev.get('roll', {})
            agg, dfn = e['aggressor'], e['defender']
            verb = {'parry': 'parries', 'dodge': 'dodges', 'wind': 'winds'}[e['mode']]
            # `degree` is the STRIKER's roll (defence enters it as a sigma term and the Ob): a read only picks the defender's mode, it does not win the exchange.
            line = [f"{N(agg)} strikes with a {'deep' if c.get('commit', 0) >= c.get('deep', 9) else 'shallow'} commit ({c.get('commit')}); "
                    f"{N(dfn)} {'reads it' if rd.get('read_win') else 'does not read it'} and {verb}."]
            line.append(f"{N(agg)}'s strike roll: {e['degree']}" + (f" — {N(dfn)}'s {e['mode']} does not hold." if ws else "."))
            if e['degree'] == 'fail': line[-1] = f"{N(agg)}'s strike roll: fail — {N(dfn)}'s {e['mode']} holds."
            if ws: line.append(' '.join(f"{N(w['victim'])} takes {w['damage']} ({w['source']})." for w in ws))
            if e.get('bind'): line.append("The blades bind.")
            if e.get('riposte'): line.append(f"{N(dfn)} ripostes.")
            if not ws and not e.get('bind') and not e.get('riposte'): line.append("Nothing lands.")
            steps.append(dict(k='exchange', agg=agg, dfn=dfn, mode=e['mode'], degree=e['degree'], commit=c.get('commit'), deep=c.get('deep'),
                              read=rd.get('read_win'), p_read=rd.get('p_read_win'), pool=ro.get('pool'), net=ro.get('net'), ob=ro.get('ob'),
                              bind=e['bind'], riposte=e['riposte'], dmg=[[w['by'], w['victim'], w['damage'], w['source']] for w in ws],
                              hp=hp_after(ws), contact=ev.get('contact', {}).get('outcome'), text=' '.join(line)))
            buf = []
        elif k == 'separation':
            steps.append(dict(k='separate', reason=e['reason'], text=f"They come apart: {e['reason'].replace('_', ' ')}."))
        elif k in ('shaken', 'rallied'):
            steps.append(dict(k=k, who=e['by'], text=f"{N(e['by'])} is {k}."))
        elif k == 'yield':
            steps.append(dict(k='yield', who=e['by'], text=f"{N(e['by'])} yields."))
        elif k == 'round_end' and e['felled']:
            steps.append(dict(k='felled', who=e['felled'], text=f"{N(e['felled'])} is felled."))
    return steps


# ── THE SCENARIO LOOP ─────────────────────────────────────────────────────────────────────────────────────────────
def build_units():
    return [Unit(r, SC['deployment'][r['id']]) for r in SH.ROSTER.values()]


def pick_order(u, units, fc_cache):
    """The AI's one decision for `u`: (target, tile, forecast) of the best attack that clears `attack_floor`, else None. Score = chance to fell the
    target less the chance to be felled, plus the share of the target's health the round is forecast to take less the share of its own."""
    table = reachable(u, units)
    best = None
    for v in units:
        if not v.active or v.side == u.side:
            continue
        rng = u.fig['range']
        spots = sorted((c, t[1], t[0], t) for t, (c, _, ok) in table.items() if ok and dist(t, v.pos) <= rng)
        if not spots:
            continue
        key = (u.id, v.id, u.state.cumulative_damage, v.state.cumulative_damage, u.state.stamina, v.state.stamina)
        if key not in fc_cache:
            fc_cache[key] = forecast(u, v, f"ai:{u.id}:{v.id}:{u.state.cumulative_damage}:{v.state.cumulative_damage}")
        f = fc_cache[key]
        a, d = f[u.id], f[v.id]
        score = (d['fell'] - a['fell']) + (d['dmg_round'] / d['hp_full'] - a['dmg_round'] / a['hp_full'])
        if score >= SC['ai']['attack_floor'] and (best is None or score > best[0]):
            best = (score, v, spots[0][3], f)
    return None if best is None else best[1:]


def run():
    """Play the scenario to its end: the log (units, map, steps). Deterministic in the scenario's seed."""
    units = build_units()
    by = {u.id: u for u in units}
    names = {u.id: u.name for u in units}
    full = {u.id: u.fig['health'] for u in units}
    steps, pair_n, fc_cache = [], {}, {}
    state = dict(turn=0, phase='')

    def emit(**kw):
        steps.append(dict(t=state['turn'], ph=state['phase'], **kw))

    def side_out(side):
        return not any(u.active and u.side == side for u in units)

    winner = None
    with SH.suite_installed():
        for turn in range(1, SC['turns'] + 1):
            state['turn'] = turn
            for side in ('player', 'enemy'):
                state['phase'] = side
                emit(k='phase_start', text=f"Turn {turn} — {side.upper()} PHASE")
                for u in [x for x in units if x.side == side and x.active]:
                    order = pick_order(u, units, fc_cache)
                    table = reachable(u, units)
                    if order is None:   # advance on the nearest enemy, or hold
                        field = reach_field([v.pos for v in units if v.active and v.side != u.side])
                        goal = min((t for t, row in table.items() if row[2]), key=lambda t: (field.get(t, 1e9), table[t][0], t[1], t[0]))
                        moved = goal != u.pos
                        if moved:
                            emit(k='move', unit=u.id, path=path_to(goal, table), text=f"{u.name} advances to {goal}.")
                            u.pos = goal
                        emit(k='unit_done', unit=u.id, action='advance' if moved else 'hold', text='' if moved else f"{u.name} holds.")
                        continue
                    target, tile, f = order
                    if tile != u.pos:
                        emit(k='move', unit=u.id, path=path_to(tile, table), text=f"{u.name} moves to {tile} to strike {target.name}.")
                        u.pos = tile
                    emit(k='forecast', agg=u.id, dfn=target.id, f=f, text=f"Forecast: {u.name} against {target.name}.")
                    pair = (u.id, target.id)
                    pair_n[pair] = pair_n.get(pair, 0) + 1
                    fkey = KD.seeded(KD.H2(root_key(), f"battle:{u.id}:{target.id}"))
                    emit(k='battle_start', agg=u.id, dfn=target.id, text=f"{u.name} attacks {target.name}.")
                    out = clash(u, target, (u.state, target.state), pair_n[pair], W.round_draw(fkey, pair_n[pair]))
                    for s in steps_of_round(out.trace, names, full):
                        emit(**s)
                    u.state, target.state = out.states
                    for v, tag in ((u, out.felled or out.yielded), (target, out.felled or out.yielded)):
                        if tag == v.id:
                            v.status = 'felled' if out.felled == v.id else 'yielded'
                    emit(k='battle_end', agg=u.id, dfn=target.id,
                         units={v.id: dict(hp=v.hp, stamina=round(v.state.stamina or v.c.stamina_max, 1), conc=round(v.state.conc if v.state.conc is not None else v.c.conc_max, 1), status=v.status)
                                for v in (u, target)},
                         text=f"{u.name} {u.hp}/{full[u.id]} — {target.name} {target.hp}/{full[target.id]}.")
                    emit(k='unit_done', unit=u.id, action='attack', text='')
                    if side_out('player') or side_out('enemy'):
                        break
                emit(k='phase_end', text=f"End of the {side} phase.")
                if side_out('player') or side_out('enemy'):
                    break
            emit(k='turn_end', text=f"End of turn {turn}.")
            if side_out('player') or side_out('enemy'):
                break
        winner = 'player' if side_out('enemy') and not side_out('player') else 'enemy' if side_out('player') and not side_out('enemy') else None
        emit(k='end', winner=winner, text={'player': 'The player side holds the field.', 'enemy': 'The enemy side holds the field.', None: f"No side is routed after {SC['turns']} turns."}[winner])
        cards = {u.id: SH.card(u.raw) for u in units}
    return dict(scenario=SC['name'], seed=SC['seed'], map=MAP, terrain=R['terrain_name'], units=[dict(id=u.id, name=u.name, side=u.side, start=SC['deployment'][u.id], hp=u.fig['health'], move=u.fig['move'], range=u.fig['range'], card=cards[u.id]) for u in units],
                steps=steps, winner=winner)


# ── OUTPUT ────────────────────────────────────────────────────────────────────────────────────────────────────────
def text(log):
    out = [f"# {log['scenario']} (seed {log['seed']})"]
    for s in log['steps']:
        if s['k'] == 'forecast':
            a, d = s['f'][s['agg']], s['f'][s['dfn']]
            out.append(f"   forecast  fell {a['fell']:.0%} / {d['fell']:.0%}   hit {a['hit']:.0%} / {d['hit']:.0%}   dmg/round {a['dmg_round']:.1f} / {d['dmg_round']:.1f}")
        else:
            if s['text']:
                out.append(('' if s['k'] in ('phase_start', 'turn_end', 'end') else '   ') + s['text'])
    return '\n'.join(out)


def html(log):
    with open(os.path.join(HERE, 'replay.html.tmpl')) as fh:
        tmpl = fh.read()
    return tmpl.replace('/*LOG*/', json.dumps(log, separators=(',', ':'), sort_keys=True).replace('</', '<\\/'))


# ── CHECK ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def check():
    import hashlib
    fails = []
    ck = lambda cond, msg: None if cond else fails.append(msg)
    log = run()
    steps = log['steps']
    ck(hashlib.sha256(json.dumps(run(), sort_keys=True).encode()).hexdigest() == hashlib.sha256(json.dumps(log, sort_keys=True).encode()).hexdigest(), "two runs of one seed differ")

    # LEGALITY of every order, replayed from the log alone against the rules
    pos = {u['id']: tuple(u['start']) for u in log['units']}
    side = {u['id']: u['side'] for u in log['units']}
    move = {u['id']: u['move'] for u in log['units']}
    rng_ = {u['id']: u['range'] for u in log['units']}
    hp = {u['id']: u['hp'] for u in log['units']}
    out, acted, battles, exchanges = set(), set(), 0, 0
    for s in steps:
        if s['k'] == 'phase_start': acted = set()
        if s['k'] == 'move':
            u, p = s['unit'], [tuple(t) for t in s['path']]
            ck(u not in out and p[0] == pos[u], f"{u} moves from the wrong tile or after leaving the field")
            ck(all(tile_cost(*t) is not None for t in p) and all(dist(a, b) == 1 for a, b in zip(p, p[1:])), f"{u} walks through a wall or skips a tile")
            ck(sum(tile_cost(*t) for t in p[1:]) <= move[u], f"{u} moves farther than its move")
            ck(all(pos_ != p[-1] for k_, pos_ in pos.items() if k_ != u and k_ not in out), f"{u} stops on another unit")
            pos[u] = p[-1]
        if s['k'] == 'battle_start':
            a, d = s['agg'], s['dfn']
            battles += 1
            ck(a not in out and d not in out and side[a] != side[d], f"{a} attacks {d}: out of the fight, or a friend")
            ck(dist(pos[a], pos[d]) <= rng_[a], f"{a} attacks {d} from {dist(pos[a], pos[d])} tiles, range {rng_[a]}")
            ck(a not in acted, f"{a} attacks twice in one phase"); acted.add(a)
        if s['k'] in ('exchange', 'stophit', 'disengage'):
            exchanges += s['k'] == 'exchange'
            for v, h in s.get('hp', {}).items():
                ck(h <= hp[v], f"{v}'s health rises from {hp[v]} to {h}"); hp[v] = h
        if s['k'] == 'battle_end':
            for v, st in s['units'].items():
                ck(st['hp'] == hp[v], f"{v}: the trace's health {hp[v]} differs from the engine's state {st['hp']}")
                if st['status'] != 'active': out.add(v)
    ck(battles >= 3 and exchanges >= 10, f"the scenario is too thin to test anything: {battles} battles, {exchanges} exchanges")
    ck(all(hp[v] > 0 for v in hp if v not in out) , "an active unit has no health")

    # THE EQUIVALENCE: the layer adds nothing to the engine. A duel played round by round through `clash` equals `fight.fight`'s own trace.
    def kinds(tr):
        return [(e['kind'], tuple(sorted((k, v) for k, v in e.items() if k != 'kind' and not isinstance(v, (dict, list))))) for e in tr if e['kind'] != 'fight_start']
    with SH.suite_installed():
        us = {u.id: u for u in build_units()}
        pairs = [('konrad', 'garrick'), ('mira', 'odalys'), ('brand', 'hakon'), ('tove', 'ysolt'), ('ysolt', 'brand')]
        same = total = 0
        for a, b in pairs:
            for s in range(12):
                rng = KD.seeded(KD.H2(root_key(), f"equiv:{a}:{b}:{s}"))
                whole = ENTRY.fight(FR.record_of(us[a].party, us[b].party), KD.seeded(rng.key))
                fkey = W.fight_draw(KD.seeded(rng.key))
                states, closed, mine = (DuelState(), DuelState()), False, []
                for r in range(1, W.DEFAULT_ROUNDS + 1):
                    o = clash(us[a], us[b], states, r, W.round_draw(fkey, r), closed)
                    mine += o.trace; states, closed = o.states, o.closed
                    if o.felled or o.yielded or any(e['kind'] == 'fight_result' for e in o.trace): break
                whole_tr = [e for e in whole.trace if e['kind'] != 'fight_result']
                total += 1; same += kinds(whole_tr) == kinds([e for e in mine if e['kind'] != 'fight_result'])
        ck(same == total, f"the loop's duel differs from fight.fight on {total - same} of {total} fights")

        # THE FORECAST CONTROL: it predicts what the engine does from the same state, and it can fail. Matched = the played battle's own state;
        # control = the same forecast with the states swapped for fresh ones. Observed = 1500 plays on keys the forecast never draws.
        a, b = us['konrad'], us['hakon']
        a.state = DuelState(cumulative_damage=44, stamina=a.c.stamina_max * 0.6)   # a nearly felled, tired Konrad against a fresh Hakon (6 of 50 health left)
        f = forecast(a, b, 'control', 400)
        fresh = forecast(Unit(SH.ROSTER['konrad'], (0, 0)), b, 'control', 400)
        n, o = 1500, dict(fell_a=0, fell_b=0)
        base = KD.H2(root_key(), 'observe')
        for i in range(n):
            r = clash(a, b, (a.state, b.state), 1, KD.seeded(KD.H2(base, i)))
            o['fell_a'] += r.felled == a.id; o['fell_b'] += r.felled == b.id
        tol = 0.05
        ck(abs(f[a.id]['fell'] - o['fell_a'] / n) <= tol and abs(f[b.id]['fell'] - o['fell_b'] / n) <= tol,
           f"the forecast misses the observed frequency: {f[a.id]['fell']:.3f}/{f[b.id]['fell']:.3f} vs {o['fell_a'] / n:.3f}/{o['fell_b'] / n:.3f}")
        ck(abs(fresh[a.id]['fell'] - o['fell_a'] / n) > tol, f"the control cannot fail: a forecast from the wrong state ({fresh[a.id]['fell']:.3f}) is as close as the right one")
        ck(abs(sum(f[i]['first'] for i in (a.id, b.id)) - 1) < 1e-9, "the opening shares do not sum to 1")
    # the generated replay is the committed one
    path = os.path.join(HERE, '02_replay.html')
    ck(os.path.exists(path) and open(path).read() == html(log), "02_replay.html is not what --html prints")
    return fails, log, dict(battles=battles, exchanges=exchanges, equivalence=f"{same}/{total}", forecast=(round(f[a.id]['fell'], 3), round(o['fell_a'] / n, 3), round(fresh[a.id]['fell'], 3)))


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else '--check'
    if arg == '--text':
        print(text(run()))
    elif arg == '--html':
        sys.stdout.write(html(run()))
    elif arg == '--forecast':
        with SH.suite_installed():
            us = {u.id: u for u in build_units()}
            f = forecast(us[sys.argv[2]], us[sys.argv[3]], 'cli')
            print(json.dumps(f, indent=1))
    else:
        f, log, info = check()
        for m in f: print('FAIL', m)
        print(f"{len(f)} failures; {len(log['steps'])} steps; winner {log['winner']}; {info}")
        sys.exit(1 if f else 0)
