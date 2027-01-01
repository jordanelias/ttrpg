"""PROBE for "liking, fear and respect" (proposals/2027-01-01-liking-fear-respect), SECOND version, mended after one critic (the first is in v1/).
   python3 probe_design.py            yearly report      |  python3 probe_design.py drop=<dead|skill|will|rank|bold|presence|grace|deeds|place>   with one part left out
Reads saved worlds only. Who may dismiss whom comes from the game's own gate (`ask_game.py` -> ask_game.pkl). EVERY NUMBER IS AN ASSUMPTION."""
import sys, pickle, statistics as st
from collections import Counter, defaultdict
from functools import lru_cache
from load import AT, load
from engine.season.queries import person_q as Q
from engine.season.data import rosters as R, geography as G
DROP = {a.split('=')[1] for a in sys.argv[1:] if a.startswith('drop=')}
SEATS = R.SEAT_ROW_BY_ID
WILL, PRESENCE, GRACE, ATT = 'attr.spirit.will', 'attr.social.charisma', 'attr.social.grace', 'attr.social.attunement'
RULERS = {'King': 'p_npc_020', 'Duchess': 'p_npc_050', 'Duke': 'p_npc_052'}
HARM, SELF, CHARGE = R.HARM_GRADES, R.OWN_WORTH['self'], R.OWN_WORTH['charge']
GAME = pickle.load(open(AT + '/ask_game.pkl', 'rb'))[0]['dismiss']                # {seat: [the seats whose holder may dismiss its holder]}

# ---- the one new table: what a kind of deed shows of whoever did it
GOOD = {'argument.won', 'motion.carried', 'field.won', 'duel.fought', 'site.built', 'site.restored', 'finding.made', 'determine.declared', 'plea.granted', 'compliance.given', 'body.tended', 'peace.accepted'}
BAD = {'challenge.declined', 'conceal.failed', 'record.forged', 'confidence.broken', 'petition.ignored', 'requisition.taken', 'commitment.ended'}
BOLD = {'tenure.revoked', 'person.died', 'rung.seized', 'riot.put_down'}    # for the doer with those who look to results, against them with the principled
OWED = {'commitment.ended'}                                                  # a mark only where the claim names whom it was owed to
# ---- fear: for each thing feared, the deeds that show they do it, and the moves that came to nothing
SAME = {'post': ({'tenure.revoked'}, {'revocation.resisted'}), 'freedom': ({'arrest.made', 'person.captured'}, {'arrest.resisted', 'warrant.ignored'}),
        'town': ({'rung.seized', 'siege.pressed', 'rung.razed'}, {'field.lost'}), 'hand': ({'person.died', 'body.changed', 'person.captured'}, set())}
GUESS_IN, GUESS_OF, MARK_OF = 1, 4, 2        # fear: 08's 1 in 4, worth four sightings; respect: nothing known, worth two
TOWN = next((float(a[5:]) for a in sys.argv[1:] if a.startswith('town=')), 7.0)      # what a town one governs is worth: the war session's price (it was 4)
RUNG_STEP, SHOWN_MAX, MANNER, FEEL_GAIN, PRES_GAIN, BOLD_GAIN = 0.75, 4.0, 1.0, 0.5, 0.75, 4.0

def clip(v, lo=-1.0, hi=1.0): return max(lo, min(hi, v))
def about(v, gain): return 1 + gain * (v - 4) / 3                           # `about_mid`, 1..7
LAND = {s: SEATS[s]['rung']['territory'] for s in SEATS if s.startswith('off_lord_terr_')}
DUCHY = {t: SEATS[s]['faction'] for s, t in LAND.items()}
DUKE = {r['rung']['duchy']: s for s, r in SEATS.items() if 'duchy' in r['rung'] and 'revoke' in r['remit_acts']}
LEADERS = {*DUKE.values(), 'off_king'}

@lru_cache(None)
def place_due(s):
    if s not in SEATS: return RUNG_STEP if s.startswith('off_lord_terr_') else 0.0      # a lordship founded in play
    r = SEATS[s]; steps = R.seat_rank(s) - 3                                # rungs above a town
    if s in R.HEAD_SEATS and 'realm' in (r.get('scope') or {}): steps = 4   # a power whose head's reach is the realm: the Confessor
    if not {'issue', 'dispatch'} & set(r['remit_acts']): steps = max(1, steps // 2)      # a post that gives no orders counts half its rungs
    return RUNG_STEP * max(0, steps)

AREA = {t[0]: t[1] for t in G.territories()}
TOWN_LAND = {town: terr[5:] for terr, town in G.town_lands().items()}
def lords_of_land(terr):                                                    # the seats over a home, nearest first; a home abroad or unknown has none
    if terr is None or terr not in AREA: return []
    if terr == 'T9': return ['off_confessor']
    return list(dict.fromkeys(s for s in ('off_lord_terr_' + terr, 'off_lord_terr_' + AREA[terr], DUKE.get(DUCHY.get(AREA[terr])), 'off_king') if s))

class Mind:
    """One person, with what the feelings read of them filed once."""
    def __init__(self, p, terr_of, everybody=()):
        self.p, self.filed = p, Q._filed(p.ledger)
        self.posts = [t.object for t in p.tenures if t.live and t.kind == 'hold' and t.object in SEATS]
        self.land = next((TOWN_LAND[pl] for t in p.tenures if t.live and t.kind == 'reside' for pl in t.places if pl in TOWN_LAND), None)
        self.holder = {s: Q.thought_to_hold(p, s) for s in SEATS}
        self.seats = defaultdict(set)
        for s, x in self.holder.items():
            if x is not None: self.seats[x].add(s)
        self.over_post = {v for s in self.posts for v in GAME.get(s, ())} - set(self.posts)
        mine = max((place_due(s) for s in self.posts), default=0.0)
        for s in lords_of_land(self.land):
            if s not in self.holder and (x := Q.thought_to_hold(p, s)) is not None: self.holder[s] = x; self.seats[x].add(s)
        near = next((s for s in lords_of_land(self.land) if self.holder.get(s) not in (None, p.id) and place_due(s) > mine), None)
        self.over_home = {near} - {None}                                    # the nearest lord over my home who stands above me
        self.governs = any(t.kind == 'hold' and t.live and t.object.startswith('terr_') for t in p.tenures)
        ax = Q.projected_axes(p)
        self.rank_free = 0.0 if 'rank' in DROP else clip(2 * ax.get('hierarchical_equal', 0.0))
        self.results = 0.0 if 'bold' in DROP else clip(BOLD_GAIN * ax.get('deontological_instrumental', 0.0))
        self.will = p.attributes.get(WILL, 4)
        self.seen = {getattr(c.value, 'who', None) for c in p.ledger if c.predicate == Q.SEEN_PREDICATE and not c.chain}
        self.my_lords = {x for x, ss in self.seats.items() if ss & (self.over_post | self.over_home) and x != p.id}
        giver, at = {}, defaultdict(set)                                    # an order refused (never an offer declined), and by whom it was given
        for c in p.ledger:
            if c.predicate == 'order.given': at[c.when, c.lap, c.chain].add(c.subject)
        for ss in at.values():
            who = [s for s in ss if s in everybody]
            for r in ss:
                if r.startswith('rec:') and len(who) == 1: giver[r] = who[0]
        self.let_go = Counter(giver[r] for r in {c.subject for c in p.ledger if c.predicate == 'compliance.withheld' and c.subject in giver})
        self._d = {}

    def deeds(self, x):
        if x not in self._d:                                                # once for each kind and each one it touched; a wound in a duel accepted is no harm
            self._d[x] = {(c.predicate, Q._done_to(c)) for c in Q.attributed_deeds(self.p.ledger, x) if not Q._duel_hurt(c, self.filed)} if 'deeds' not in DROP else set()
        return self._d[x]

    def worst(self, x):
        out, seats = [(0.0, '')], self.seats.get(x, set())
        if seats & self.over_post: out.append((HARM['tenure.revoked'] * SELF, 'post'))
        if seats & self.over_home: out.append((HARM['arrest.made'] * SELF, 'freedom'))
        if self.governs and x not in self.my_lords and seats & LEADERS: out.append((TOWN, 'town'))
        out += [(HARM[k] * SELF, 'hand') for k, _ in self.deeds(x) if k in SAME['hand'][0]]
        return max(out, key=lambda z: (z[0], z[1] == 'post'))

    def fear_parts(self, x):
        cost, by = self.worst(x)
        if 'dead' not in DROP and Q.believed_dead(self.p, x, self.fx): return 0.0, '', 0.0      # one truly believed dead is not feared, until seen again
        if not cost: return 0.0, '', 0.0
        did_, came_ = SAME[by]
        did, came = sum(k in did_ for k, _ in self.deeds(x)), sum(k in came_ for k, _ in self.deeds(x)) + self.let_go.get(x, 0)
        return cost, by, (GUESS_IN + did) / (GUESS_OF + did + came)

    def fear(self, x, world, bare=False):
        cost, by, likely = self.fear_parts(x)
        if bare: return cost * likely
        will = 1.0 if 'will' in DROP else about(self.will, -FEEL_GAIN)
        return cost * likely * will * (about(world.persons[x].attributes.get(PRESENCE, 4), PRES_GAIN) if 'presence' not in DROP and x in self.seen else 1.0)

    def marks(self, x):
        up = down = 0.0
        for k, whom in self.deeds(x):
            if k in OWED and whom is None or whom == self.p.id and k in HARM: continue      # a harm to myself is weighed in liking, and not again here
            v = 1.0 if k in GOOD else -1.0 if k in BAD else self.results if k in BOLD else 0.0
            up, down = up + max(0, v), down - min(0, v)
        for c in self.p.ledger if "skill" not in DROP else ():                 # a skill believed at 5 or more, where the skills session has written one
            if c.subject == x and c.predicate.startswith(Q.CAPABILITY_CLAIM) and isinstance(c.value, (int, float)) and c.value >= 5: up += 1
        return up, down

    def respect_parts(self, x, world):
        place = max((place_due(s) for s in self.seats.get(x, ())), default=0.0)
        up, down = self.marks(x)
        shown = SHOWN_MAX * (up - down) / (up + down + MARK_OF)
        manner = MANNER * (world.persons[x].attributes.get(GRACE, 4) - 4) / 3 if 'grace' not in DROP and x in self.seen else 0.0
        return place * (1 - self.rank_free) * ('place' not in DROP), shown * (1 + self.rank_free), manner

    def respect(self, x, world): return sum(self.respect_parts(x, world))

def territories(w):
    return {pl: t.object[5:] for p in w.persons.values() for t in p.tenures if t.kind == 'hold' and t.object.startswith('terr_') for pl in t.places if pl.startswith('set_')}

def pearson(a, b):
    return st.correlation(a, b) if len(a) > 2 and len(set(a)) > 1 and len(set(b)) > 1 else float('nan')

@lru_cache(None)
def world(seed, k): return load(seed, k)

def survey(seed, k):
    w = world(seed, k); terr = {**territories(world(seed, 0)), **territories(w)}
    people = [i for i in w.persons if i.startswith('p_npc')]
    minds = {i: Mind(w.persons[i], terr, set(w.persons)) for i in people}
    for m in minds.values(): m.fx = w.fixtures
    return w, minds, [(i, x, Q.regard(m.p, x, w.fixtures), m.fear(x, w), m.respect(x, w), bool(m.deeds(x))) for i, m in minds.items() for x in people if x != i]

def yearly(seeds=(0, 1, 2), seasons=(0, 1, 2, 3, 4)):
    for s in seeds:
        for k in seasons:
            w, m, rows = survey(s, k)
            parts = {(i, x): m[i].respect_parts(x, w) for i, x, *_ in rows}
            kn = [r for r in rows if r[3] or r[4] or abs(r[2]) > 1e-9]; L, F, S = ([r[j] for r in kn] for j in (2, 3, 4))
            pl = [parts[r[0], r[1]][0] for r in kn]
            fr = [r for r in rows if r[3] > 0]
            ru = [parts[i, j] for i in RULERS.values() for j in RULERS.values() if i != j and i in m and j in m]
            earned = [b + c for a, b, c in parts.values() if b or c]
            lords = [x for x in m if x not in RULERS.values() and any(z in LAND for z in m[x].posts)]
            tops = {}
            for nm, j in (('fear', 3), ('respect', 4)):
                c = Counter()
                for i in m:
                    best = max(r[j] for r in rows if r[0] == i)
                    if best > 0:
                        t = [r[1] for r in rows if r[0] == i and abs(r[j] - best) < 1e-9]; c[t[0] if len(t) == 1 else 'tied'] += 1
                tops[nm] = (len([x for x in c if x != 'tied']), sum(c.values()), [(w.persons[x].name if x != 'tied' else 'tied', n) for x, n in c.most_common(2)])
            notrank = sum(1 for i in m if (b := max(r[4] for r in rows if r[0] == i)) > 0 and max(parts[i, x][0] for x in m if x != i) > max(parts[i, r[1]][0] for r in rows if r[0] == i and abs(r[4] - b) < 1e-9) + 1e-9)
            print(f'W{s} s{k}: L-F {pearson(L,F):.2f} L-R {pearson(L,S):.2f} F-R {pearson(F,S):.2f} (where feared {pearson([r[2] for r in fr],[r[3] for r in fr]):.2f}, {pearson([r[3] for r in fr],[r[4] for r in fr]):.2f}) | respect~place {pearson(pl,S):.2f}; earned part: {len(earned)} pairs, {sum(e>=.5 for e in earned)} up by half a step or more, {sum(e<=-.5 for e in earned)} down; most respected is not of the highest place for {notrank} | contempt {sum(r[4]<=-.5 for r in rows)} | rulers of one another {st.mean(sum(z) for z in ru):.2f} lowest {min(sum(z) for z in ru):.1f} (place {st.mean(z[0] for z in ru):.2f}), of other lords {st.mean(m[i].respect(x,w) for i in RULERS.values() if i in m for x in lords):.2f}')
            q = lambda f: sum(1 for r in rows if f(*r[2:5]))
            print(f'       liked not respected {q(lambda l,f,r: l>=1 and r<=0)} | respected not liked {q(lambda l,f,r: r>=1 and l<=0)} | feared not liked {q(lambda l,f,r: f>=1 and l<=0)} | pairs with fear {len(fr)}, median {st.median(r[3] for r in fr):.1f}, most {max(r[3] for r in fr):.1f} | most feared', tops['fear'], '| most respected', tops['respect'])
if __name__ == '__main__': yearly()
