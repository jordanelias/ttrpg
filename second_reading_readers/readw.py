"""usage: readw.py REPO TAG SEED SEASONS -> readings off the pickled worlds of one run."""
import sys, os, json
repo, tag, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
S="/tmp/claude-0/s/442496415335/scratchpad"
sys.path.insert(0, repo); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle
from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q
from engine.season.data.rosters import is_faction_proposition, FACTION_BY_PROP
def load(k): return pickle.load(open(f"{S}/out/{tag}_s{seed}_t{k}.pkl","rb"))
def aims(w):
    out=set()
    for p in w.persons.values():
        if p.is_cohort: continue
        for t in p.tenures:
            if t.kind=="commit" and t.live and t.object in w.propositions and t.object not in FACTION_BY_PROP: out.add((p.id,t.object))
    return out
w0,_,_=load(0); w,res,act_of=load(n)
o={"tag":tag,"seed":seed,"seasons":n}
a0,a1=aims(w0),aims(w); o["aims_build"]=len(a0); o["aims_kept"]=len(a0&a1); o["aims_end"]=len(a1)
acts=list(w.acts); o["acts"]=len(res)
V=Counter(a.verb for a in res)
o["verbs"]={k:V[k] for k in ("release","raze","seize","surrender","declare","march","challenge","covenant","give","commit","issue","petition","riot","open_case","determine","fight","argue","tell","create_record","forge","speak","utter")}
o["wrote"]=sum(1 for a in res if getattr(a,"form",None)=="wrote")
forms=Counter(); 
for r in w.records.values():
    sm=r.subject_matter if isinstance(r.subject_matter,dict) else {}
    if r.id in w0.records: continue
    if r.kind=="dispensation":
        forms[(Q.minting_verb(w,r.id) or "?", sm.get("form") or "BLANK")]+=1
    if r.kind=="challenge": forms[("challenge",sm.get("stakes") or "unnamed")]+=1
o["forms"]={f"{a}/{b}":c for (a,b),c in sorted(forms.items())}
# agreements
fin=handed=acc=force=met=0; bound_unheld=0; adj=0; anyforce=0
for r in w.records.values():
    sm=r.subject_matter if isinstance(r.subject_matter,dict) else {}
    if r.id in w0.records or r.kind!="dispensation" or Q.minting_verb(w,r.id)!="covenant": continue
    fin+=1; to=[t for t in Q.addressees_of(sm)]; maker=Q.issuer_of(w,r.id)
    h=any(t.subject in to for t in Q.edges_to(w,"hold",r.id))
    handed+=h
    c=any(t.subject in to and t.live for t in Q.edges_to(w,"commit",sm.get("terms")))
    acc+= (c and h)
    f=Q.covenant_in_force(w,r.id)>0; force+=f; bound_unheld+= (f and not h)
    a=w.acts.get(r.id.removeprefix("rec:")); met+= (getattr(a,"form",None)=="met")
o["agree"]=dict(finished=fin,drawn_in_meeting=met,handed=handed,word_and_held=acc,in_force=force,bound_never_held=bound_unheld)
K=Counter(e.kind for e in w.log)
o["events"]={k:v for k,v in sorted(K.items()) if any(x in k for x in ("razed","seized","war.","peace","surrender","case.","matter.","riot","petition","hunger","succe","vacan","died","field.","army.","occup","wound","excomm","detain","arrest","verdict"))}
# troubles
T=Q.troubles(w)
o["ntroubles"]=Counter(str(t[0]) for t in T)
o["disputes"]=None
print(json.dumps(o,default=str))
