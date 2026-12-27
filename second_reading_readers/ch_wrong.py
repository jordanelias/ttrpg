"""world 0 by hand: one person of name strikes another before a third; who may bring a case, where it waits, what a ruling does; then one season with Baralta sentenced."""
import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Act
from engine.season.tests.test_in10_record_operands import _formed
from engine.season.tests.test_sc_case_file import _kinds, _fold
w=build_realm(0); d=SeasonDriver(w); nm=lambda i:w.persons[i].name if i in w.persons else i
def go(act):
    w.step,w.frozen=Step.RESOLVE,False
    out=d.resolve(mint_token(w,WriteClass.ACTS),[act],w.fixtures.get("contest_max_depth"))
    if act.verb=="fight": out=out+d.encounter(mint_token(w,WriteClass.ACTS),out,w.fixtures.get("contest_max_depth"))
    w.log.extend(out); d.witness(mint_token(w,WriteClass.INTERIOR),out); return [e.kind for e in out]
rooms={}
for p in w.persons.values():
    if not p.is_cohort: rooms.setdefault(Q.place_of(w,p.id),[]).append(p.id)
seat=lambda p,g:[t.object for t in w.persons[p].tenures if t.kind=="hold" and t.live and t.object in w.offices and g in t.granted_acts]
room,ps=max(((r,v) for r,v in rooms.items() if any(seat(x,"determine") for x in v)),key=lambda x:len(x[1])); judge=next(x for x in ps if seat(x,"determine"))
import itertools
ps0=ps
for n,(a,b) in enumerate(itertools.permutations([x for x in ps0 if x!=judge],2)):
    w=build_realm(0); d=SeasonDriver(w); k=go(Act(f"f{n}",a,"fight",payload={"subject":b}))
    if a in w.persons and b in w.persons and w.persons[b].body<1000: break
ps=ps0; print("room",room,"striker",nm(a),"struck",nm(b),"tries",n+1,k,"looking on",[nm(x) for x in ps if x not in(a,b)])
print("body",w.persons[a].body,w.persons.get(b) and w.persons[b].body)
for x in ps:
    cl=[(c.predicate,nm(c.subject),c.doer) for c in w.persons[x].ledger if c.predicate in("body.changed","fight.won","person.died") ][:4]
    of=Counter((c.verb,nm(c.subject)) for q in Q.questions_for(w,w.persons[x]) for c in _formed(w,x,q) if c.verb in("open_case","petition","challenge","warrant") and c.subject in(a,b))
    print("  ",nm(x),"seats that open cases",seat(x,"determine"),"saw",cl,"offered",dict(of))
print("open:",go(Act("oc",judge,"open_case",via=seat(judge,"determine")[0],payload={"subject":a})),"docket",Q.docketed(w,a),"court",Q.court_of(w,a))
# sentence of Baralta and a season after
w=build_realm(0); d=SeasonDriver(w); K,B="p_npc_020","p_npc_050"
for i in range(20):
    w=build_realm(0); d=SeasonDriver(w); go(Act("oc",K,"open_case",via="off_king",payload={"subject":B}))
    if "matter.determined" in go(Act(f"dt{i}",K,"determine",via="off_king",payload={"subject":B})): break
print("Baralta at",Q.place_of(w,B),"edges",[(t.kind,t.object,t.term) for t in w.tenures if t.subject==B and t.live and t.kind in("detain","oblige","ban")],"seats",[t.object for t in w.persons[B].tenures if t.kind=="hold" and t.live and t.object in w.offices],flush=True)
w.fixtures=w.fixtures.sweep("question_aggregation_rule","first"); d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs()); d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
print("after a season Baralta at",Q.place_of(w,B),"held",[(t.kind,t.object,t.live) for t in w.tenures if t.subject==B and t.kind=="detain"],"detained since",[(t.since,(t.payload or {})) for t in w.tenures if t.subject==B and t.kind=="detain"],"determined on",[(x.day,nm(x.actor),[e.kind for e in w.log if x.id in e.causes]) for x in d.resolved if x.verb=="determine" and (x.payload or {}).get("subject")==B],"did, by day",[(x.day,x.verb,[e.kind for e in w.log if x.id in e.causes][-1:]) for x in d.resolved if x.actor==B],"knows of the sentence",[c.predicate for c in w.persons[B].ledger if "matter" in str(c.predicate) or "case" in str(c.predicate)][:5])
print("arrests, warrants",{k:v for k,v in Counter(e.kind for e in w.log).items() if any(x in k for x in("arrest","warrant","detent","captur","interrog"))},[(x.verb,nm(x.actor)) for x in d.resolved if x.verb in("arrest","warrant","interrogate") and B in str(x.payload)])
