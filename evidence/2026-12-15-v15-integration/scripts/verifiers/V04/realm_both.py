import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.harness import populated
from engine.season.queries import world_q
seed = int(sys.argv[1]); seasons = int(sys.argv[2])
w = build_realm(seed)
before = collections.Counter(p for p in w.persons)
# the wrong, before play: who holds a dispute (a wrong done to him) against whom
acc0 = {pid: world_q.accusables_held(w, p) for pid, p in w.persons.items() if not p.is_cohort}
print('persons', len(w.persons), 'holding a dispute at build', sum(1 for v in acc0.values() if v), 'pairs', sum(len(v) for v in acc0.values()))
r = populated.run(seasons, seed, w=w)
acc1 = {pid: world_q.accusables_held(w, p) for pid, p in w.persons.items() if not p.is_cohort}
print('after play: holding a dispute', sum(1 for v in acc1.values() if v), 'pairs', sum(len(v) for v in acc1.values()))
k = collections.Counter(e.kind for e in w.log)
want = [x for x in sorted(k) if any(s in x for s in ('case.','matter.','petition','conclusion','finding.','arrest','captur','detain','inquiry','interview','record.forged','sentence','verdict','warrant','confess','argument.','person.died','carry','trial','hearing'))]
for x in want: print('  ', x, k[x])
from engine.season.harness import scenarios as S
concl = sum(len(S.concluded(w, pid)) for pid in w.persons)
print('concluded: claims across all persons', concl)
print('docket items', len(w.docket), 'with matter', sum(1 for i in w.docket if i.get('matter')))
# open_case attempts and fate
rows = [a for a in w.acts if a.verb in ('open_case','determine','petition','carry','speak','convene')]
print('acts', collections.Counter(a.verb for a in rows))
for a in rows:
    if a.verb=='open_case':
        evs=[e for e in w.log if a.id in (e.causes or ())]
        print('  open_case', a.actor, getattr(a,'payload',None) and 'payload', [ (e.kind, getattr(e,'observed',None)) for e in evs][:3])
print('hash', w.content_hash())

tot=ok=0; per=[]
seen=set()
for pid,p in sorted(w.persons.items()):
    if p.is_cohort: continue
    seats=[t.object for t in p.tenures if t.kind=='hold' and t.live and t.object in w.offices and 'determine' in t.granted_acts]
    if not seats: continue
    acc=world_q.accusables_held(w,p)
    n=len(acc); good=0
    for r in acc:
        pl=world_q.place_of(w,r)
        if any(world_q.scope_reaches(w,w.offices[s],pl) for s in seats): good+=1
    tot+=n; ok+=good; per.append((pid,len(seats),n,good))
print('persons holding a determine seat',len(per))
print('(opener, seats, accusables held, of them inside some seat scope):',per)
print('total pairs',tot,'inside scope',ok)
