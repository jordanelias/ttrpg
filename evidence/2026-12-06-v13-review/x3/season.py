# X3 season activation probe: build_realm(seed), apply a scratch arm (fixtures sweep / module dict / scratch build), run N seasons with the
# shipped chooser (watch hook only), then report formed/attempted/executed for the war verbs, event kinds, deaths, turnover, strife codes,
# invariants, the post-run content hash (content_hash folds NO fixtures, state/world.py:1919-1943, so equal hashes = identical state).
import sys, time, collections, json, dataclasses
sys.path.insert(0,'/home/user/ttrpg')
seed=int(sys.argv[1]); seasons=int(sys.argv[2]); arm=sys.argv[3]; mods=set(arm.split('+')) - {'ship'}
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness.corpus_run import attempts
from engine.season.harness import invariants as INV, strife as STR
from engine.season.data.rosters import ARMY_VERBS, FACTION_BY_PROP
from engine.season.data.verbs import VERB_TABLE
from engine.season.queries import world_q, faction_q
from engine.season.state.gate import seat_faction, may_wage, _seat_grants, MUSTER_ACT
import engine.season.decision.choose as CH
from modules.mass_battle import config as MBCFG
import modules.mass_battle.massbattle as MB
t0=time.time()
w=build_realm(seed)
fx=w.fixtures
notes=[]
if 'rel2' in mods: fx=fx.sweep('withheld_verbs', ('destroy_record', *ARMY_VERBS))
if 'relall' in mods: fx=fx.sweep('withheld_verbs', ())
if 'relarmy' in mods: fx=fx.sweep('withheld_verbs', ('destroy_record','marshal','surrender'))
if 'relmil' in mods: fx=fx.sweep('withheld_verbs', ('destroy_record',))
if 'castot' in mods: fx=fx.sweep('field_casualty_model', 'total')
if 'provoff' in mods: fx=fx.sweep('field_provisioning', False)
if 'gain04' in mods: fx=fx.sweep('field_morale_loyalty_gain', 0.4)
if 'tvw' in mods: fx=fx.sweep('turmoil_vassal_war_on', True)
if 'risk' in mods: fx=fx.sweep('risk_gain', 1.0)
w.fixtures=fx
if 'obey' in mods: MBCFG.ORDER_OBEY['arm']='on'
fieldcalls=collections.Counter()
_rf=MB.resolve_field
def rf(inp,*a,**k):
    o=_rf(inp,*a,**k); fieldcalls['resolve_field']+=1
    fieldcalls['cmd_rec_A' if inp.commanders[0] is not None else 'no_cmd_A']+=1
    fieldcalls['orders' if inp.orders else 'no_orders']+=1
    fieldcalls['troops_fed' if k.get('troops_a') is not None else 'troops_weight']+=1
    fieldcalls['ended:'+(o.ended if not isinstance(o,dict) else 'refused')]+=1
    return o
MB.resolve_field=rf
import modules.mass_battle.core.contact as CT
_ob=CT.obey
def ob(*a,**k):
    v=_ob(*a,**k); fieldcalls['obey:'+v]+=1; return v
CT.obey=ob
if 'presets' in mods:
    from engine.season.harness.army_presets import install
    got=install(w)
    notes.append(('presets', {f:collections.Counter(k) for f,k in got.items()}))
holders=[]
for pid,p in w.persons.items():
    for t in p.tenures:
        if t.kind=="hold" and t.live and t.object in w.offices and _seat_grants(w,pid,t.object,MUSTER_ACT):
            holders.append((pid,t.object))
if 'creed' in mods:
    # SCRATCH SEED (not in the repo): each muster-seat holder has heard every rostered rival faction's creed at build -- a told claim, copied from
    # one of his own claims (so the shape is a real deposit), subject = the rival faction Proposition, doer None.
    added=0
    for pid,seat in holders:
        p=w.persons[pid]; own=seat_faction(w,seat)
        tmpl=next((c for c in p.ledger if c.doer!=pid), None) or (p.ledger[0] if p.ledger else None)
        if tmpl is None: continue
        for f in FACTION_BY_PROP:
            if f!=own and f in w.propositions:
                p.ledger.append(dataclasses.replace(tmpl, id=f"x3creed_{pid}_{f}", subject=f, predicate='creed', value=f, doer=None, chain=()))
                added+=1
    wt={pid: world_q.war_targets(w,w.persons[pid],world_q.propositions_heard(w,w.persons[pid])) for pid,_ in holders}
    notes.append(('creed_seed', added, 'holders with war_targets', sum(1 for v in wt.values() if v), {k:v for k,v in wt.items() if v}))
import os as _os, hashlib as _hl
if _os.environ.get('X3DIAG'):
    from engine.season.state.world import _entity_digest as _ed
    PRE={pid: _hl.md5(_ed(w.persons[pid])).hexdigest()[:12] for pid,_ in holders}
war_set={}
if 'war' in mods:
    from engine.season.state.carriers import Act
    from engine.season.tests.test_march import _fold_one
    ev=_fold_one(w, Act(id="x3war", actor="p_npc_020", verb="declare", payload={"subject":"fac_hafenmark"}, via="off_king"))
    for e in ev: w.log.append(e)
    notes.append(('war', [e.kind for e in ev if 'war' in e.kind or 'declare' in e.kind], faction_q.at_war(w,"fac_valorsmark","fac_hafenmark")))
B=float([m for m in mods if m.startswith('mterm')][0][5:] or 10) if any(m.startswith('mterm') for m in mods) else None
if B is not None:
    # SCRATCH TERM (not in the repo, licensed-term stand-in): a march candidate whose subject is in the marcher's war_fields gets +B on the duty slot.
    _st=CH.score_terms
    cache={}
    def st(p,c,fx_,memo,odds=None,q=None):
        r=_st(p,c,fx_,memo,odds,q)
        if c.verb=='march':
            key=(p.id,w.tick)
            if key not in cache: cache[key]=set(world_q.war_fields(w,p))
            if c.subject in cache[key]:
                r=r[:5]+(r[5]+B,)
        return r
    CH.score_terms=st
WATCH=('march','declare','marshal','surrender','raze','seize','retain','capture','challenge','accept','fight','muster','requisition',*ARMY_VERBS)
formed=collections.defaultdict(set); ncand=collections.Counter(); top1=collections.Counter(); best=collections.defaultdict(lambda:-1e9); tops=[]
def watch(p,q,ranked,terms,sampled):
    if ranked: tops.append(CH.score_total(terms[0]))
    for i,(c,tm) in enumerate(zip(ranked,terms)):
        formed[c.verb].add(p.id)
        if c.verb in WATCH:
            ncand[c.verb]+=1; best[c.verb]=max(best[c.verb],CH.score_total(tm))
            if i==0: top1[c.verb]+=1
d=SeasonDriver(w); ch=chooser(w, verbs=resolvable_verbs(), watch=watch)
persons0=set(w.persons)
t1=time.time()
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
t2=time.time()
rows=attempts(w, seasons)
att=collections.Counter(); exe=collections.Counter(); ref=collections.Counter()
for a,made,no in rows:
    att[a.verb]+=1
    if made: exe[a.verb]+=1
    if no: ref[a.verb]+=1
kinds=collections.Counter(e.kind for e in w.log)
fold=resolvable_verbs()
never=sorted(v for v in fold if att[v]==0)
rd=STR.readers_for(w); seen=collections.Counter(); actc=collections.Counter(); res=collections.Counter()
for e in w.log: STR.count_event(e, rd, seen, actc, res)
sig={g["code"] for g in STR.SIGNATURES}
codes=sorted(r["code"] for r in STR.MOVES if STR.grade(r, seen, actc, r["code"] in sig)[0]=="OBSERVED" and STR.grade(r, seen, actc, r["code"] in sig)[1]>0)
viol=INV.violations(w)
out=dict(arm=arm, seed=seed, seasons=seasons, build_s=round(t1-t0,1), season_s=round(t2-t1,1), resolved=len(d.resolved), attempted=len(rows), hash=w.content_hash(),
         notes=notes, fieldcalls=dict(fieldcalls),
         war_verbs={v:dict(formed_persons=len(formed.get(v,())), cands=ncand[v], top1=top1[v], best=round(best[v],3) if v in best else None, att=att[v], exe=exe[v], ref=ref[v]) for v in WATCH},
         top_median=sorted(tops)[len(tops)//2] if tops else None,
         never_attempted=len(never), never_list=never, verbs_attempted=len([v for v in fold if att[v]]),
         kinds={k:v for k,v in kinds.items() if k.split('.')[0] in ('field','army','march','war','declare','order','surrender','raze','seize','person','tenure','commitment','siege','unit','troops','retain','marshal','challenge','accept','duel','capture')},
         deaths=kinds.get('person.died',0), tenure_closed=kinds.get('tenure.closed',0), persons_lost=len(persons0-set(w.persons)),
         strife_codes=codes, n_strife=len(codes), invariant_violations=len(viol), viol_sample=[str(v)[:160] for v in viol[:3]])
print(json.dumps(out, default=str))
import os, pickle
if os.environ.get('X3DIAG'):
    from engine.season.state.world import _entity_digest
    import hashlib
    diag={}
    for coll in ('persons','rungs','offices','sites','records','propositions','dates'):
        diag[coll]={k: hashlib.md5(_entity_digest(v)).hexdigest()[:12] for k,v in getattr(w,coll).items()}
    diag['tenures']=[(t.id, hashlib.md5(_entity_digest(t)).hexdigest()[:12]) for t in sorted(w.tenures, key=lambda t: t.id)]
    diag['log']=[(e.id, e.kind) for e in w.log]
    diag['docket']=list(getattr(w,'docket',[]))
    diag['pre']=PRE
    diag['ledger020']=[(c.id,c.subject,c.predicate,str(c.value)[:60],c.when,c.source,c.confidence,c.lap,c.doer) for c in w.persons['p_npc_020'].ledger]
    diag['tenures020']=[(t.id,t.kind,t.object,t.since,t.until) for t in w.persons['p_npc_020'].tenures]
    diag['stance020']=list(w.persons['p_npc_020'].stance or [])
    diag['fields020']={f: repr(getattr(w.persons['p_npc_020'],f))[:300] for f in w.persons['p_npc_020'].__dataclass_fields__}
    pickle.dump(diag, open(os.environ['X3DIAG'],'wb'))
