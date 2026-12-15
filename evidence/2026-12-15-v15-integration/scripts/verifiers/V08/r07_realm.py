import sys, collections
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
from engine.season.loop.driver import resolvable_verbs
from engine.season.queries import person_q as PQ
from engine.season.state.carriers import Receipt  # may fail
seed = int(sys.argv[1]); seasons = int(sys.argv[2])
w = build_realm(seed)
st0 = {pid: tuple(p.stance) for pid, p in w.persons.items()}
bondkin = sum(1 for p in w.persons.values() for c in p.ledger if c.predicate == "bond:kin")
bondall = collections.Counter(c.predicate for p in w.persons.values() for c in p.ledger if str(c.predicate).startswith("bond:"))
print("persons", len(w.persons), "stance-holders at build", sum(1 for s in st0.values() if s), "bond claims", dict(bondall))
ids = list(w.persons)
reg0 = {(a,b): PQ.regard(w.persons[a], b, w.fixtures) for a in ids for b in ids if a != b}
d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
for i in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
st1 = {pid: tuple(p.stance) for pid, p in w.persons.items()}
changed = [pid for pid in st1 if pid in st0 and st1[pid] != st0[pid]]
print("persons whose stance rows changed over", seasons, "seasons:", len(changed), changed[:10])
kinds = collections.Counter(e.kind for e in w.log)
for k in sorted(kinds):
    if any(s in k for s in ("field.","stance","term.","duty.","news.","scar","conviction","pursuit","proposition","finding","person.died","war.","march","succession","forgive","compliance")):
        print("  ", k, kinds[k])
for e in w.log:
    if e.kind.startswith("field."):
        print("FIELD EVENT", e.kind, "changes:", [(type(c).__name__, getattr(c,'field',None), getattr(c,'subject',None)) for c in e.changes][:12])
# told claims vs teller own
told = [(pid, c) for pid, p in w.persons.items() for c in p.ledger if getattr(c, "source", None) == "told_by" or getattr(c, "chain", None)]
diff = 0; checked = 0
for pid, c in told:
    teller = c.chain[0] if c.chain else None
    if teller in w.persons:
        own = [x for x in w.persons[teller].ledger if x.subject == c.subject and x.predicate == c.predicate and not x.chain]
        if own:
            checked += 1
            if all(x.value != c.value for x in own): diff += 1
print("told claims", len(told), "with teller's own claim on same cell", checked, "told value differs from teller's own", diff)
ids1 = [i for i in ids if i in w.persons]
moved = 0; stored_moved = 0; mx = 0.0
for a in ids1:
    for b in ids1:
        if a == b: continue
        r1 = PQ.regard(w.persons[a], b, w.fixtures)
        if abs(r1 - reg0[(a,b)]) > 1e-12:
            moved += 1; mx = max(mx, abs(r1 - reg0[(a,b)]))
print("ordered pairs", len(ids1)*(len(ids1)-1), "regard changed", moved, "max |delta|", round(mx,3))
print("hash", w.content_hash())
