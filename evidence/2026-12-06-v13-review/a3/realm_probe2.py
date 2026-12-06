import sys, time, collections
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
import sys as _s
w=build_realm(seed)
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
# trace which modules got imported/called: setprofile only on seam combat/mass_battle providers
called=collections.Counter()
def prof(frame,event,arg):
    if event=="call":
        n=frame.f_code.co_name; f=frame.f_code.co_filename
        if n=="resolve" and f.endswith("wrappers/combat.py"): called["combat_seam.resolve"]+=1
        if n=="resolve" and f.endswith("wrappers/mass_battle.py"): called["mass_battle_seam.resolve"]+=1
        if n=="fight" and f.endswith("modules/combat/fight.py"): called["combat.fight"]+=1
        if n=="resolve_field": called["resolve_field"]+=1
_s.setprofile(prof)
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
_s.setprofile(None)
print("calls",dict(called))
vc=collections.Counter(a.verb for a in d.resolved)
print({v:n for v,n in vc.items() if v in ("fight","accept","challenge","capture","march","tend","train","forgive","arrest","besiege","muster")})
kinds=collections.Counter(e.kind for e in w.log)
print({k:n for k,n in kinds.items() if any(x in k for x in ("died","body","fight","duel","contest","captured","field","army","won","lost","drawn","capab","scar","kill","yield","refused"))})
print("persons",len(w.persons), "alive", sum(1 for p in w.persons.values()))
print("body != 1000:", [(p.id if hasattr(p,'id') else k, p.body) for k,p in w.persons.items() if p.body!=1000][:10])
for e in w.log:
    if e.kind in ("duel.yielded","person.died","body.changed","contest.undecided","fight.declared","kill.refused","accept.refused"):
        print(e.kind, e.degree, e.causes[:2], getattr(e,'ending',None))
print("sys.modules has threadwork/characters sim:", [m for m in sys.modules if m.startswith("systems.threadwork") or m.startswith("systems.characters")])
print("modules.mass_battle loaded:", len([m for m in sys.modules if m.startswith("modules.mass_battle")]), "modules.combat loaded:", len([m for m in sys.modules if m.startswith("modules.combat")]))
