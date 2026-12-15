import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import scenarios as S
seasons = int(sys.argv[1]); seeds = range(int(sys.argv[2]), int(sys.argv[3]))
c = collections.Counter(); n=0; concl=0; ev=collections.Counter()
for s in seeds:
    r = S.run('inquiry', s, seasons)
    c[(r['ending'], r['kind'])] += 1; n += 1
    w = r['world']
    inv = r['seat']
    concl += len(S.concluded(w, inv))
    for e in w.log:
        if e.kind in ('conclusion.reached','finding.made','finding.none','matter.determined','case.opened'): ev[e.kind]+=1
print('seasons', seasons, 'seeds', list(seeds)[0], list(seeds)[-1], 'n', n)
print('endings', dict(c)); print('concluded claims in investigator ledger', concl); print('events', dict(ev))
