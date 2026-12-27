import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; repo=S+"/after"; sys.path.insert(0,repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import cloudpickle as pickle; from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.queries import world_q as Q, person_q as PQ
from engine.season.seam.contest import Resolution
from engine.season.state import gate
from engine.season.state.carriers import Act
from engine.season.tests.test_in12_raze import _occupy, TOWN, ACTOR, SEAT, CROWN
from engine.season.tests.test_in10_record_operands import _formed
w=build_realm(0); d=SeasonDriver(w); KING="p_npc_020"; DUCH="p_npc_050"; HAF="fac_hafenmark"
nm=lambda i:(w.persons[i].name if i in w.persons else i)
def fold(act,band="Success",wit=True):
    w.step,w.frozen=Step.RESOLVE,False
    out=d._fold(w,mint_token(w,WriteClass.ACTS),act,Resolution(band,{})); w.log.extend(out)
    if wit: d.witness(mint_token(w,WriteClass.INTERIOR),out)
    return [e.kind for e in out]
def offered(pid,verbs):
    return sorted({(c.verb,str(c.subject),str((c.operands or {}).get("form"))) for q in Q.questions_for(w,w.persons[pid]) for c in _formed(w,pid,q) if c.verb in verbs})
kseat=next((t.object for t in w.persons[KING].tenures if t.kind=="hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts),None)
print("1 declare via",kseat,fold(Act("a_decl",KING,"declare",payload={"subject":HAF},via=kseat)),"at war",Q.at_war(w,CROWN,HAF))
war=next(p.id for p in w.propositions.values() if p.mood==Q.WAR_MOOD)
n0=len(w.log); _occupy(w); new=w.log[n0:]; print("2 march",[e.kind for e in new]); d.witness(mint_token(w,WriteClass.INTERIOR),new)
print("  occupies",Q.occupies(w,TOWN,CROWN),"may seize by",Q.place_seizable_by(w,SEAT,TOWN))
print("3 seize",fold(Act("a_sz",ACTOR,"seize_place",payload={"subject":TOWN},via=SEAT)),"holder now",Q.holder_faction_of(w,TOWN))
hear=lambda pid:sorted({(c.predicate,str(c.subject)) for c in w.persons[pid].ledger if (c.subject in(TOWN,war) or "seized" in str(c.predicate) or "declared" in str(c.predicate) or "field." in str(c.predicate))})
for who in (DUCH,KING,ACTOR): print("  at once",nm(who),"holds",hear(who)[:8])
print("  know the town fell:",sum(any(c.predicate=="rung.seized" for c in p.ledger) for p in w.persons.values() if not p.is_cohort))
print("4 offered to the Duchess:",offered(DUCH,("covenant","surrender","march","declare","commit","release"))[:14])
print("  offered to the King:",offered(KING,("covenant","release"))[:14])
pickle.dump(w,open(S+"/out/war_mid.pkl","wb"))
print("5 peace by letter",fold(Act("a_cov",DUCH,"covenant",via="off_duchess_hafenmark",payload={"subject":war,"to":KING,"form":"peace_letter"})))
print("  the King is offered to accept",offered(KING,("commit",)), "answers",fold(Act("a_acc",KING,"commit",payload={"subject":war})),"at war",Q.at_war(w,CROWN,HAF),[t for t in Q.troubles(w) if "war" in t.kind][:1])
print("  occupation still open:",[(t.kind,t.place,t.closed) for t in Q.troubles(w) if t.kind=="occupation"],"holder",Q.holder_faction_of(w,TOWN))
