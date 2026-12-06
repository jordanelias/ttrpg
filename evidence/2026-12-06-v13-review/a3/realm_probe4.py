import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
w=build_realm(int(sys.argv[1]))
before={pid:(p.body,list(p.stance or []),dict(p.scar or {}),len(p.ledger)) for pid,p in w.persons.items()}
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
for s in range(2):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
acts={a.id:a for a in d.resolved}
duel=[a for a in d.resolved if a.verb in ("challenge","accept","fight","capture","march")]
print("combat-verb acts:",[(a.id,a.verb,a.actor,(a.payload or {}).get("subject"),(a.payload or {}).get("stakes") or (a.payload or {}).get("terms")) for a in duel])
evs=[e for e in w.log if any(c in {a.id for a in duel} for c in e.causes)]
for e in evs: print("EV",e.id[:8],e.kind,e.degree,"causes",[c[:8] for c in e.causes],"emitted_at",e.emitted_at,"changes",[(c.subject,c.field if hasattr(c,'field') else '',) for c in e.changes][:4])
party={a.actor for a in duel}|{(a.payload or {}).get("subject") for a in duel}
print("parties",party)
for pid in party:
    if pid in w.persons:
        p=w.persons[pid]; b=before[pid]
        print(pid,"body",b[0],"->",p.body,"| stance",len(b[1]),"->",len(p.stance or []),"| scar",b[2],"->",dict(p.scar or {}),"| ledger",b[3],"->",len(p.ledger))
# witnesses: persons whose ledger gained a claim about the duel events
ek={e.id for e in evs}
seen=[pid for pid,p in w.persons.items() if any(getattr(c,'event',None) in ek or getattr(c,'about',None) in ek for c in p.ledger)]
print("persons holding a claim of the duel events (best-effort field names):",len(seen))
# what did parties/others do afterwards? acts whose actor in party, after the duel
import itertools
later=[(a.verb,a.actor) for a in d.resolved if a.actor in party]
print("parties' acts across two seasons:",collections.Counter(v for v,_ in later).most_common(8))
# stance changes anywhere toward parties
tow=collections.Counter()
for pid,p in w.persons.items():
    old={t for t,_,_ in before[pid][1]}
    for row in (p.stance or []):
        if row[0] in party and row not in before[pid][1]: tow[row[0]]+=1
print("new stance rows pointing at duel parties:",dict(tow))
print("deed/regard fields:", [x for x in dir(w.persons['p_npc_010']) if not x.startswith('_')][:60])

# claims about the duel parties' body events held by OTHER persons
duel_ids={a.id for a in duel}
tot=collections.Counter()
for pid,p in w.persons.items():
    for c in p.ledger:
        if c.subject in party and c.predicate in ("person.died","body.changed","duel.yielded","challenge.issued","fight.declared","accept.declared") and pid not in party:
            tot[c.predicate]+=1
print("claims about duel parties' fight events held by non-parties:",dict(tot), "holders:",len({pid for pid,p in w.persons.items() if pid not in party and any(c.subject in party and c.predicate in ('duel.yielded','body.changed') for c in p.ledger)}))
print("deaths in run:", 86-len(w.persons))
