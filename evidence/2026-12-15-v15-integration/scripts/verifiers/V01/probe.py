import sys, time
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import storybar as SB, strife, arc as ARC, chronicle as CH
from engine.season.queries import world_q
from engine.season.state.carriers import Receipt, interior_of
from engine.season.decision import sheet
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
from engine.season.seam.wrappers import sigma as SG
_orig=SG.proceeding_input
PI=Counter(); PIV=Counter()
def _wrap(*a, **k):
    import sys as _s
    PI[(_s._getframe(1).f_code.co_name)] += 1
    PIV[(k.get("verb"), (SG.ERA, SG.REGIME, SG.STRIFE))] += 1
    return _orig(*a, **k)
SG.proceeding_input=_wrap
t=time.time()
w,d,bounds = SB.drive(seed, seasons, "off", None)
print("drive", round(time.time()-t), "s; events", len(w.log), "acts", len(d.act_of), "hash", w.content_hash())
kinds=Counter(e.kind for e in w.log)
for k in ("petition.filed","petition.carried","riot.declared","compliance.withheld","era.turned","strand.concluded","convene.held","person.died","condition.band_crossed","body.changed","scar.taken","stance.moved","tenure.closed","office.established","commitment.ended","tenure.opened","covenant.offered","dispensation.issued","matter.determined","migrate.refused","war.declared","field.lost","field.won","field.unopposed","march.declared","record.given","accept.declared","duel.yielded"):
    print("KIND", k, kinds.get(k,0))
print("any kind riot/gather/rally/protest/era/strand/assembl/uprising/unrest:", {k:v for k,v in kinds.items() if any(s in k for s in ("riot","gather","rally","protest","era","strand","assembl","uprising","unrest"))})
verbs=Counter(a.verb for a in d.act_of.values())
for v in ("oblige","petition","carry","convene","evade / defy","comply","riot","transfer"):
    print("VERB", v, verbs.get(v,0))
print("VERBS top:", verbs.most_common(12))
print("\n".join(strife.strands_block(w, seed)[:6]))
fl = world_q.flows_in(w, strife.terminal_for(w))
print("strands", len(fl.strands), "eras", len(fl.eras), [ (e.id[:10], len(e.moves), e.concluded) for e in fl.eras])
for s in fl.strands:
    print("strand", s.id[:10], [(m.kind, m.terminal, m.opens) for m in s.moves])
print("concluded", [world_q.concluded(w, s) for s in fl.strands])
# matured term closures in strands
tot=0; mat=0
for s in fl.strands:
    for m in s.moves:
        tot+=1
print("strand moves total", tot)
from engine.season.queries.world_q import CONCLUDING_KINDS
k=Counter((e.kind, e.degree) for e in w.log if e.kind in CONCLUDING_KINDS)
print("CONCLUDING_KINDS", sorted(CONCLUDING_KINDS)); print("concluding-kind events by degree:", dict(k))
n=0; ns=0; subj_person=0
for a in d.act_of.values():
    n+=1
    p=a.payload
    if isinstance(p,dict) and p.get("subject"):
        ns+=1
        if p["subject"] in w.persons: subj_person+=1
print("acts", n, "with payload subject", ns, "subject is a person id", subj_person)
CLOSE = {("Tenure","until"),("Person","exists"),("DocketItem","matter"),("Rung","exists"),("Office","exists")}
recs = ARC._Records(w)
closing = Counter(); clock=Counter()
for ev in w.log:
    for r in ev.changes:
        if not isinstance(r, Receipt): continue
        pair,_ = recs.of(r, ev)
        if pair in CLOSE:
            (closing if ev.id in d.act_of else clock)[(ev.kind, pair)] += 1
print("CLOSE-CELL writes by ACT-emitted:", dict(closing), "sum", sum(closing.values()))
print("CLOSE-CELL by non-act:", dict(clock))
since=(0,0); rows=[]
for pid,p in w.persons.items():
    ip = interior_of(p, w.tick, w.fixtures.claim_decay())
    rows.append(len(sheet.account(ip, since)))
rows.sort()
print("persons", len(rows), ">=1 account row", sum(1 for r in rows if r>0), "median", rows[len(rows)//2], "max", rows[-1])
# chronicle
consequence = ARC.consequence_acts(w, d.act_of)
cut = frozenset(a for a in {a.id for a in d.act_of.values()} if a not in consequence)
res = SB.read(w.log, d.act_of, bounds, cut)
rowsx = res["executed"]
chain = CH.deepest_chain(rowsx)
print("chronicle depth", len(chain), "consequence_acts", len(consequence))
print(CH.render(w.log, d.act_of, rowsx, w.persons, w.acts))
cc = CH.consequence_chains(w, d.act_of, bounds, 2, w.log)
print("CHAINS", cc)
# matured term closures: tenure.closed with no act
mt = [e for e in w.log if e.kind=="tenure.closed"]
print("tenure.closed total", len(mt), "with act-cause?", sum(1 for e in mt if e.id in d.act_of))
# strand moves that are tenure.closed
for s in fl.strands:
    for m in s.moves:
        pass
print("PROCEEDING_INPUT by caller", dict(PI), "total", sum(PI.values())); print("by verb/context", dict(PIV))
print("DONE")
