"""O5 realm probe: seed, seasons, arm in {ship, noodds}. Records combat entry calls, accept/challenge score terms, records, claims."""
import sys, time, collections, json, pickle
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1]); seasons=int(sys.argv[2]); arm=sys.argv[3]
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
import engine.season.seam.wrappers.combat as CW
import engine.season.decision.choose as CH
import engine.season.manifest.registry as REG
calls=collections.Counter(); tcost=collections.Counter()
_fe=CW.fight_estimate
def fe(*a, **k):
    t=time.time(); r=_fe(*a, **k); tcost['believed' if k.get('believed') else 'display']+=time.time()-t
    calls['estimate_believed' if k.get('believed') else 'estimate_display']+=1
    calls['entry_runs_in_estimates']+=r.get('samples',0)
    return r
CW.fight_estimate=fe
_res=CW.resolve
odds_seen=[]
_be=CW.believed_estimate
def be(w,believer,act,claimants,bands):
    if arm=='noodds': 
        calls['believed_suppressed']+=1; return None
    r=_be(w,believer,act,claimants,bands); odds_seen.append((believer.id,act.verb,claimants[1] if len(claimants)>1 else None,tuple(bands),r)); return r
# re-register provider: find provider tables holding believed_estimate fn
n=0
for name in dir(REG):
    obj=getattr(REG,name)
    if isinstance(obj,dict):
        for k,v in list(obj.items()):
            if v is _be: obj[k]=be; n+=1
            elif isinstance(v,dict):
                for k2,v2 in list(v.items()):
                    if v2 is _be: v[k2]=be; n+=1
import engine.season.manifest.providers as PRV
for name in dir(PRV):
    obj=getattr(PRV,name)
    if isinstance(obj,dict):
        for k,v in list(obj.items()):
            if v is _be: obj[k]=be; n+=1
            elif isinstance(v,dict):
                for k2,v2 in list(v.items()):
                    if v2 is _be: v[k2]=be; n+=1
print("believed_estimate rebinds:",n); sys.stdout.flush()
terms_log=[]
_st=CH.score_terms
def st(p,c,fx,memo,odds=None,q=None):
    r=_st(p,c,fx,memo,odds,q)
    if c.verb in ('challenge','accept','fight','capture'):
        terms_log.append((p.id,c.verb,dict(c.operands or {}).get('to') or dict(c.operands or {}).get('subject'),tuple(round(x,4) for x in r)))
    return r
CH.score_terms=st
import modules.combat.fight as MF
_f=MF.fight
def ff(*a,**k):
    calls['entry_fight_total']+=1; return _f(*a,**k)
MF.fight=ff
t=time.time()
w=build_realm(seed)
before={pid:(p.body,list(p.stance or []),len(p.ledger)) for pid,p in w.persons.items()}
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print("season",s,"done",round(time.time()-t,1)); sys.stdout.flush()
vc=collections.Counter(a.verb for a in d.resolved)
print("ARM",arm,"seed",seed,"resolved",len(d.resolved),"hash",w.content_hash()[:16])
print("combat verbs:",{v:vc[v] for v in ('challenge','accept','fight','capture','march','tend','train','forgive')})
print("calls:",dict(calls),"est secs:",{k:round(v,1) for k,v in tcost.items()},"total secs",round(time.time()-t,1))
duel=[a for a in d.resolved if a.verb in ("challenge","accept","fight","capture")]
for a in duel: print("ACT",a.id[:10],a.verb,a.actor,{k:v for k,v in (a.payload or {}).items() if k in ('subject','to','stakes')})
# records of kind challenge
recs=getattr(w,'records',{})
ch_recs={rid:r for rid,r in recs.items() if getattr(r,'kind',None)=='challenge'}
print("challenge records:",len(ch_recs))
acc_by_rec=collections.Counter((a.payload or {}).get('subject') for a in d.resolved if a.verb=='accept')
print("accepts per challenge Record:",{str(k)[:12]:v for k,v in acc_by_rec.items()})
for rid,r in ch_recs.items():
    print("REC",rid[:12],{k:getattr(r,k,None) for k in ('kind','content','subject_matter','exists','until') if hasattr(r,k)})
party={a.actor for a in duel}|{(a.payload or {}).get('to') for a in duel if a.verb=='accept'}|{(a.payload or {}).get('subject') for a in duel if a.verb!='accept'}
party={p for p in party if p}
tow=collections.Counter()
for pid,p in w.persons.items():
    for row in (p.stance or []):
        if row[0] in party and row not in before[pid][1]: tow[(pid,row)]+=1
print("new stance rows pointing at duel parties:",len(tow), list(tow)[:6])
preds=collections.Counter(); holders=collections.defaultdict(set)
for pid,p in w.persons.items():
    for c in p.ledger:
        if c.subject in party and c.predicate in ('person.died','body.changed','duel.yielded','challenge.issued','accept.declared','fell_to','fell_to_hand','marked','blows_landed','fight_rounds','first_blood','lead_changes','body'):
            preds[(c.predicate, 'party' if pid in party else 'other')]+=1; holders[c.predicate].add(pid)
print("claims about duel parties by predicate/holder-class:",dict(preds))
print("holders per predicate:",{k:len(v) for k,v in holders.items()})
for pid in sorted(party):
    if pid in w.persons:
        p=w.persons[pid]; print("PARTY",pid,"body",before[pid][0],"->",p.body,"ceiling",p.body_ceiling,"cap",dict(p.capability or {}),"stance",len(before[pid][1]),"->",len(p.stance or []))
    else: print("PARTY",pid,"DEAD/removed")
# score terms summary
by=collections.defaultdict(list)
for pid,v,tgt,tr in terms_log: by[v].append(tr)
names=getattr(CH,'TERM_NAMES',None)
print("TERM_NAMES",names)
for v,L in by.items():
    import statistics as S
    cols=list(zip(*L))
    print("TERMS",v,"n",len(L),"means",[round(S.mean(c),3) for c in cols],"max",[round(max(c),3) for c in cols],"min",[round(min(c),3) for c in cols])
print("odds_seen n",len(odds_seen),"values",collections.Counter(round(x[4],2) if x[4] is not None else None for x in odds_seen).most_common(12))
pickle.dump(dict(terms=terms_log,odds=odds_seen,calls=dict(calls)),open(f'/tmp/claude-0/s/820534643000/scratchpad/o5/realm_{seed}_{arm}.pkl','wb'))
