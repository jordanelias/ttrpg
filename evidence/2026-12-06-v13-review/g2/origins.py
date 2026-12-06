"""FIRES: how many of a holder's deed claims are same-origin repeats (claim_origin, the rule ED-IN-0322's _support uses), and how much of
regard's dynamic half they supply. build_realm seed S, N seasons, real chooser."""
import sys, copy, time
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.queries.person_q import regard_parts, is_deed, claim_origin, attributed_deeds
seed, n = int(sys.argv[1]), int(sys.argv[2])
w = build_realm(seed, None); d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs())
for s in range(n): d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
fx = w.fixtures; persons = w.persons
copies = Counter(); origins_per_triple = Counter(); src = Counter()
full = dedup = 0.0; npairs = 0; big = []
for pid, p in persons.items():
    groups = defaultdict(list)
    for c in p.ledger:
        if is_deed(c): groups[(c.subject, c.predicate, str(c.value))].append(c)
    keep = set(); 
    for t, cs in groups.items():
        copies[min(len(cs), 6)] += 1
        org = {claim_origin(c.chain, pid) for c in cs}
        origins_per_triple[min(len(org), 6)] += 1
        seen = set()
        for c in cs:
            src[(c.source, 'chain' if c.chain else 'nochain')] += 1
            o = (claim_origin(c.chain, pid), c.source == 'firsthand' and not c.chain)
            if o not in seen: seen.add(o); keep.add(id(c))
    q = copy.copy(p); q.ledger = [c for c in p.ledger if not is_deed(c) or id(c) in keep]
    subs = {c.subject for c in p.ledger if c.subject in persons} - {pid}
    for s_ in subs:
        a = regard_parts(p, s_, fx); b = regard_parts(q, s_, fx)
        fa, fb = a.judged + a.told, b.judged + b.told
        if fa or fb:
            npairs += 1; full += abs(fa); dedup += abs(fb)
            if abs(fa) > 2 * abs(fb) + 0.05: big.append((pid, s_, round(fa, 3), round(fb, 3)))
print(f"seed {seed} seasons {n}: deed triples by copies held {dict(sorted(copies.items()))}")
print(f"  distinct origins (claim_origin) per triple {dict(sorted(origins_per_triple.items()))}")
print(f"  deed claim source/chain {dict(src)}")
print(f"  pairs {npairs}: sum |judged+told| as shipped {full:.2f}; with one copy per (triple, origin, firsthand) {dedup:.2f}; ratio {full/max(1e-9,dedup):.2f}")
print(f"  pairs where shipped > 2x deduped: {len(big)}; examples {big[:6]}")
