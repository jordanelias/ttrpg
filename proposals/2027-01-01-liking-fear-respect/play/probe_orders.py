"""The orders of the saved worlds (every `dispatch`), answered by 08's rule with fear and respect in it. Harm and trouble are not in the saves: INVENTED, said where used."""
from probe_design import *
OATH, UNDER, LAND_, TROUBLE, LIE, HALF = 3.0, 2.0, 1.0, 1.0, 1.0, 0.5
def acts(w): return [w.acts.get(i) for i in (w.acts.ids() if callable(w.acts.ids) else w.acts.ids)]
def sworn(m, x): return any(t.live and getattr(t, 'sworn', False) and t.object in m.seats.get(x, set()) for t in m.p.tenures)
def weigh(m, x, w, deed=0.0, trouble=TROUBLE, parts=('liking', 'owed', 'respect', 'fear'), civil=False):
    """`civil`: being received, and talk, where place is due from anybody. Obedience is owed only to a place above one's own."""
    place, shown, manner = m.respect_parts(x, w); seats = m.seats.get(x, set())
    if not civil and max((place_due(s) for s in seats), default=0) <= max((place_due(s) for s in m.posts), default=0): place = 0.0
    owed = max(OATH if sworn(m, x) else 0, UNDER if seats & m.over_post else 0, LAND_ if seats & m.over_home else 0, place)
    v = dict(deed=deed, trouble=-trouble, liking=clip(Q.regard(m.p, x, w.fixtures), -SELF, SELF), owed=owed, respect=shown + manner, fear=m.fear(x, w))
    return {k: (0.0 if k in ('liking', 'owed', 'respect', 'fear') and k not in parts else z) for k, z in v.items()}
def heart(v): return sum(v.values()) - v['fear']
def answer(v, last=False):
    """does it = heart + fear; puts it off = half of heart + fear, once, and only where the heart is half a step or more against it; refuses = 0."""
    h, f = heart(v), v['fear']
    got = {'does it': h + f, 'refuses': 0.0}
    if h < -HALF and not last: got['puts it off'] = h / 2 + f
    return max(got, key=lambda k: (got[k], k == 'does it'))
def full(v):
    a = answer(v)
    return a if a != 'puts it off' else 'puts it off, then ' + answer(v, True)
def middle(v):                                                             # talk: a part of it, in the same place
    h, f = heart(v), v['fear']
    got = {'tells': h + f, 'will not say': 0.0, 'lies': f - max(0, v['liking']) - max(0, v['respect']) - LIE}
    if h < -HALF: got['tells a part'] = h / 2 + f
    return max(got, key=lambda k: (got[k], k == 'tells'))
def cornered(v, worst): return v['deed'] < 0 and worst > 0 and -v['deed'] >= worst
def real(seeds=(0, 1, 2)):
    done = set()
    for seed in seeds:
        for k in (1, 2, 3, 4):
            w, minds, _ = survey(seed, k)
            for a in acts(w):
                who = a.payload.get('subject') if a.verb == 'dispatch' else None
                if who is None or (seed, a.id) in done or who not in minds or a.actor not in minds or a.actor == who: continue
                done.add((seed, a.id)); yield seed, k, w, minds[who], a.actor, a.payload.get('deed')
if __name__ == '__main__':
    tot, ch, n = Counter(), Counter(), 0
    for seed, k, w, m, x, deed in real():
        n += 1; v = weigh(m, x, w)
        print(f'  W{seed} s{k} {w.persons[x].name} -> {m.p.name}: {deed}', {a: round(b, 1) for a, b in v.items() if b}, m.fear_parts(x)[1], '|', full(v), '| hurts a friend (-4):', full({**v, 'deed': -4.0}), f"| today {2*Q.regard(m.p, x, w.fixtures):+.1f}")
        for nm, d in (('plain', 0.0), ('-4', -4.0), ('-10', -10.0)):
            u = weigh(m, x, w, d); tot[nm, full(u)] += 1; ch[nm] += full(u) != full(weigh(m, x, w, d, parts=('liking', 'owed')))
    print(n, 'orders to named people', dict(tot)); print('changed by fear and respect:', dict(ch))
    print('THREE LORDS, 3 steps of one feeling each, a stranger of middle temper:')
    for nm, d in (('an errand', 0), ('hurts a little, -2', -2), ('hurts a friend, -4', -4)):
        print('  ', nm, {f: full({**dict(deed=d, trouble=-1, liking=0, owed=0, respect=0, fear=0), f: 3}) for f in ('liking', 'respect', 'fear')}, '| no feeling:', full(dict(deed=d, trouble=-1, liking=0, owed=0, respect=0, fear=0)))
    print('TALK, the same three, +1 for civility:')
    for nm, d in (('the road', 0), ("a friend's debts, -2", -2), ('where a dear friend hides, -6', -6)):
        print('  ', nm, {f: middle({**dict(deed=d, civil=1, liking=0, owed=0, respect=0, fear=0), f: 3}) for f in ('liking', 'respect', 'fear')}, '| no feeling:', middle(dict(deed=d, civil=1, liking=0, owed=0, respect=0, fear=0)))
