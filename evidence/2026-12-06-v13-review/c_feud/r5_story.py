"""R5 (FIRES on the fixture, and L13): tiny_world, all five persons pursuits {justice: 3}; 3 seasons with the game's chooser
(probes.chooser, resolvable_verbs). Arms: 0 control (no wrong); W real wrong (hand-built fight A->B before season 0); P planted grievance
(B holds a correctly attributed deed of A + stored row -4: L2 planted past). Count challenge/accept/duel acts and who did them to whom;
print the feud events with causes[]; hash twice for arm P (determinism)."""
import sys, collections, time; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
from engine.season.loop.driver import resolvable_verbs
arm = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 3
t0 = time.time()
w, d = world()
for pid in w.persons: w.persons[pid].pursuits = {'justice': 3.0}
if arm == 'W':
    run(w, d, Act(id="wrong0", actor=A, verb="fight", payload={"subject": B}))
if arm == 'P':
    p = w.persons[B]
    p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    p.stance = list(p.stance) + [(A, -4.0, 1.0)]
pre_log = len(w.log)
ch = P.chooser(w, verbs=resolvable_verbs())
for s in range(S):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print('season', s, 'done', round(time.time() - t0, 1), 'alive', sorted(w.persons), flush=True)
verbs = collections.Counter(a.verb for a in d.resolved)
print('ARM', arm, 'resolved', len(d.resolved), 'verbs', dict(verbs.most_common(15)))
FEUD = ('challenge', 'accept', 'fight', 'forgive', 'conspire', 'speak', 'capture', 'tend')
for a in d.resolved:
    if a.verb in FEUD:
        print('  ACT', a.id[:14], a.actor, a.verb, {k: v for k, v in (a.payload or {}).items() if k in ('subject', 'to', 'stakes')})
KK = ('challenge.issued', 'challenge.refused', 'accept.declared', 'accept.refused', 'duel.yielded', 'body.changed', 'person.died', 'fight.declared', 'stance.moved', 'contest.undecided')
for e in w.log[pre_log:]:
    if e.kind in KK:
        print('  EV', e.kind, 'causes', [c[:14] for c in e.causes], 'ending', getattr(e, 'ending', None))
print('disputes now:', {(x, y): disp(w, x, y) for x in w.persons for y in w.persons if x != y and disp(w, x, y)})
print('HASH', w.content_hash() if hasattr(w, 'content_hash') else None, 'elapsed', round(time.time() - t0, 1))
