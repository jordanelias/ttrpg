"""C-SUCC run 2: hand-built acts past each break (EXECUTES), on the realm with the King's death planted through matter._die.
usage: cs2.py SEED N"""
import sys, json, time, copy, collections
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
from engine.season.queries import world_q, person_q
from engine.season.queries.person_q import vacant_named
from engine.season.loop import matter as M
from engine.season.state import gate as G
seed=int(sys.argv[1]); N=int(sys.argv[2])
T=['off_heir','off_widow_regent','off_princess','off_duchess_hafenmark','off_duke_varfell']
base=build_realm(seed,None)
_dc=copy.deepcopy
def _cp(x):
    y=_dc(x)
    y.log._act_ids=(lambda y=y: y.acts.ids())
    return y
class _C: pass
copy=_C(); copy.deepcopy=_cp
out={}
def resolve(w,acts):
    d=SeasonDriver(w); w.step=Step.RESOLVE; w.frozen=False
    ev=d.resolve(mint_token(w,WriteClass.ACTS),acts,contest_max_depth=w.fixtures.get('contest_max_depth'))
    w.log.extend(ev); return d,ev
def ek(ev): return [(e.kind, getattr(e,'subject',None)) for e in ev]
king=holder(base,'off_king'); cl={s:holder(base,s) for s in T}
heir=cl['off_heir']; rival=cl['off_duke_varfell']
# ---- L1c DEPOSAL before any death: who may revoke the throne? (gate's own may_revoke over every seat-holder x seat)
w=copy.deepcopy(base)
pairs=[]
for t in [t for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices]:
    if 'revoke' in t.granted_acts:
        pairs.append((t.subject,t.object))
out['revoke_granted_seats']=pairs
out['king_seat_conferral']=w.offices['off_king'].conferral
try:
    adm=[(a,s) for a,s in pairs if G.may_revoke(w,a,s,w.offices['off_king'])]
except Exception as e:
    adm=f'ERR {e}'
out['may_revoke_throne']=adm
regent=cl['off_widow_regent']
d,ev=resolve(w,[Act(id='cs_rv',actor=regent,verb='revoke',via='off_widow_regent',payload={'subject':'off_king'})])
out['revoke_throne_by_regent']=ek(ev)
# positive control: any (revoker, appointed seat) the gate admits
pos=None
for a,s in pairs:
    for o in sorted(w.offices):
        if o==s or holder(w,o) is None or holder(w,o)==a: continue
        try:
            if G.may_revoke(w,a,s,w.offices[o]): pos=(a,s,o); break
        except Exception: pass
    if pos: break
out['revoke_positive_pair']=pos
if pos:
    w2=copy.deepcopy(base); bands=collections.Counter()
    for i in range(N):
        w2=copy.deepcopy(base)
        d,ev=resolve(w2,[Act(id=f'cs_rvp{i}',actor=pos[0],verb='revoke',via=pos[1],payload={'subject':pos[2]})])
        bands[tuple(sorted(set(k for k,_ in ek(ev))))]+=1
    out['revoke_positive_bands']={str(k):v for k,v in bands.items()}
# ---- plant the death
w=copy.deepcopy(base); n0=len(w.log)
w.step=Step.MATTER; w.frozen=False
M._die(w, mint_token(w,WriteClass.MATTER), king)
ev=list(w.log[n0:]); out['death_events']=ek(ev)
d=SeasonDriver(w); w.step=Step.RESOLVE; d.witness(mint_token(w,WriteClass.INTERIOR),ev)
dead=copy.deepcopy(w)
out['vacant_after_death']=[s for s in ['off_king','off_duke_valorsmark'] if holder(w,s) is None]
# ---- L6d FORCE: a rival with no title; seize on the throne
lord=holder(w,'off_lord_steward') or sorted(w.persons)[0]
w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id='cs_usurp',actor=lord,verb='succeed',payload={'subject':'off_king'})]); out['succeed_by_untitled_lord_steward']=ek(ev)
issuers=[(t.subject,t.object) for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices and 'issue' in t.granted_acts]
if issuers:
    a,s=issuers[0]; w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id='cs_seize',actor=a,verb='seize',via=s,payload={'subject':'off_king'})]); out['seize_throne']=(a,s,ek(ev))
# ---- L3/L4 CLAIM draw: heir alone vs rival alone, n trials each; same act ids across arms (paired)
def trials(who,tag):
    c=collections.Counter(); ex=None
    for i in range(N):
        w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id=f'cs_claim{i}',actor=who,verb='succeed',payload={'subject':'off_king'})])
        k=tuple(sorted(set(x for x,_ in ek(ev)))); c[k]+=1
        if ex is None: ex=[(e.kind, {kk:vv for kk,vv in (getattr(e,'payload',{}) or {}).items() if kk in ('band','net','ob','degree','status')}) for e in ev][:3]
    return {str(k):v for k,v in c.items()}, ex
out['claim_heir'],out['claim_heir_example']=trials(heir,'h')
out['claim_rival_varfell'],_=trials(rival,'r')
# ---- L5 SIDES: deterministic pair, same act id; sworn vassals' stance toward the heir set +25 vs -25 (valence 5 x weight 5)
sworn=[t.subject for t in G.sworn_to(dead,'off_king')]
def sided(val):
    c=collections.Counter()
    for i in range(N):
        w=copy.deepcopy(dead)
        for s in sworn:
            if s in w.persons: w.persons[s].stance=list(w.persons[s].stance)+[(heir,val,5)]
        d,ev=resolve(w,[Act(id=f'cs_claim{i}',actor=heir,verb='succeed',payload={'subject':'off_king'})])
        c[tuple(sorted(set(x for x,_ in ek(ev))))]+=1
    return {str(k):v for k,v in c.items()}
out['n_sworn']=len(sworn); out['claim_heir_vassals_love']=sided(5); out['claim_heir_vassals_hate']=sided(-5)
# ---- simultaneous claims, both orders
for order,tag in (([heir,rival],'heir_first'),([rival,heir],'rival_first')):
    c=collections.Counter()
    for i in range(N):
        w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id=f'cs_s{tag}{i}{j}',actor=a,verb='succeed',payload={'subject':'off_king'}) for j,a in enumerate(order)])
        c[str(holder(w,'off_king')==heir and 'heir' or holder(w,'off_king')==rival and 'rival' or 'vacant')]+=1
    out['simultaneous_'+tag]=dict(c)
# ---- L7-L9 after one successful heir claim
won=None
for i in range(4*N):
    w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id=f'cs_win{i}',actor=heir,verb='succeed',payload={'subject':'off_king'})])
    if holder(w,'off_king')==heir: won=(w,d,ev); break
if won:
    w,d,ev=won; out['win_events']=ek(ev)
    old=[t for t in base.tenures if t.kind=='hold' and t.object=='off_king' and t.live][0]
    new=[t for t in w.tenures if t.kind=='hold' and t.object=='off_king' and t.live][0]
    out['grant_old']=sorted(old.granted_acts); out['grant_new']=sorted(new.granted_acts)
    out['seats_held_by_new_king']=sorted(t.object for t in w.seat_holds(heir))
    out['off_heir_holder_after']=holder(w,'off_heir'); out['off_duke_valorsmark_holder_after']=holder(w,'off_duke_valorsmark')
    out['sworn_to_throne_before_after']=(len(G.sworn_to(base,'off_king')),len(G.sworn_to(w,'off_king')))
    out['sworn_subjects_same']=sorted(t.subject for t in G.sworn_to(base,'off_king'))==sorted(t.subject for t in G.sworn_to(w,'off_king'))
    # regard before (dead world, pre-claim) vs after witness of the claim, for the other claimants and sworn vassals
    pre={p:person_q.regard(dead.persons[p],heir,dead.fixtures) for p in list(cl.values())+sworn if p and p in dead.persons and p!=heir}
    d.witness(mint_token(w,WriteClass.INTERIOR),list(ev))
    post={p:person_q.regard(w.persons[p],heir,w.fixtures) for p in pre}
    out['regard_to_new_king_delta']={p:round(post[p]-pre[p],3) for p in pre}
    out['who_hears_claim']=sum(1 for p in w.persons.values() if any(getattr(c,'kind',None)=='succession.claimed' or 'succession' in str(getattr(c,'predicate','')) for c in p.ledger))
    # enemies of old king: persons with regard(old king)<0 at build, and their regard toward the new king
    enemies=[p for p in base.persons if p!=king and person_q.regard(base.persons[p],king,base.fixtures)<0]
    out['n_enemies_of_old_king']=len(enemies)
    out['enemies_regard_new_king']=sorted(round(person_q.regard(w.persons[p],heir,w.fixtures),2) for p in enemies if p in w.persons)[:30]
    win=w.fixtures.get('estimate_window_seasons')
    out['legit_new_king_by_sworn']=sorted(round(person_q.legitimacy(w.persons[p],heir,win),2) for p in sworn if p in w.persons and p!=heir)[:20]
    from engine.season.decision.options import person_side_eligible
    from engine.season.data.verbs import VERB_TABLE as VERBS
    out['remit_new_king_eligible']={v:person_side_eligible(w.persons[heir],VERBS[v]) for v in ('issue','confer','revoke','convene','determine','declare')}
# same for a rival win (usurper vs heir: legitimacy contrast)
won=None
for i in range(4*N):
    w=copy.deepcopy(dead); d,ev=resolve(w,[Act(id=f'cs_rwin{i}',actor=rival,verb='succeed',payload={'subject':'off_king'})])
    if holder(w,'off_king')==rival: won=(w,d,ev); break
if won:
    w,d,ev=won; out['rival_win_events']=ek(ev); out['rival_seats_after']=sorted(t.object for t in w.seat_holds(rival))
    out['heir_seats_after_rival_win']=sorted(t.object for t in w.seat_holds(heir))
    pre={p:person_q.regard(dead.persons[p],rival,dead.fixtures) for p in [heir]+sworn if p in dead.persons and p!=rival}
    d.witness(mint_token(w,WriteClass.INTERIOR),list(ev))
    out['regard_to_usurper_delta']={p:round(person_q.regard(w.persons[p],rival,w.fixtures)-pre[p],3) for p in pre}
    win=w.fixtures.get('estimate_window_seasons')
    out['legit_usurper_by_sworn']=sorted(round(person_q.legitimacy(w.persons[p],rival,win),2) for p in sworn if p in w.persons and p!=rival)[:20]
out['secs']=round(time.time()-t0)
print(json.dumps(out,indent=1,default=str))
