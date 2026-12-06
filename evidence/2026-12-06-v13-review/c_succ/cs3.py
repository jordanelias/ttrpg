"""C-SUCC run 3: plant past the claim break -- the King dies (matter._die), the heir's claim is hand-built and lands, then ONE seeded
season under the real chooser: does the new holder act with the seat's power, is his laid-down title refilled, do the losing claimants
and the old King's enemies turn on him? usage: cs3.py SEED ARM (ARM: heir | rival)"""
import sys, json, time, collections
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.boot.chooser import chooser
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
from engine.season.queries import world_q, person_q
from engine.season.queries.person_q import vacant_named
from engine.season.loop import matter as M
from engine.season.state import gate as G
seed=int(sys.argv[1]); arm=sys.argv[2]
T=['off_heir','off_widow_regent','off_princess','off_duchess_hafenmark','off_duke_varfell']
w=build_realm(seed,None)
king=holder(w,'off_king'); cl={s:holder(w,s) for s in T}
who={'heir':cl['off_heir'],'rival':cl['off_duke_varfell'],'control':king}[arm]
others=[v for v in cl.values() if v and v!=who]
enemies=[p for p in w.persons if p!=king and person_q.regard(w.persons[p],king,w.fixtures)<0]
out={'seed':seed,'arm':arm,'king':king,'new':who,'n_enemies_old_king':len(enemies)}
d=SeasonDriver(w)
if arm!='control':
    n0=len(w.log); w.step=Step.MATTER; w.frozen=False
    M._die(w, mint_token(w,WriteClass.MATTER), king); ev=list(w.log[n0:])
    w.step=Step.RESOLVE; d.witness(mint_token(w,WriteClass.INTERIOR),ev)
landed=None
for i in (range(80) if arm!='control' else []):
    import copy
    # the claim is a draw: try act ids in order on the same world until one lands; a refused/contested one writes nothing but its Event
    n1=len(w.log); w.step=Step.RESOLVE; w.frozen=False
    e2=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id=f'cs3_claim{i}',actor=who,verb='succeed',payload={'subject':'off_king'})],contest_max_depth=w.fixtures.get('contest_max_depth'))
    w.log.extend(e2); d.witness(mint_token(w,WriteClass.INTERIOR),list(e2))
    if holder(w,'off_king')==who: landed=(i,[e.kind for e in e2]); break
out['claim_landed_at_try']=landed
out['contested_before_landing']=sum(1 for e in w.log if e.kind=='succession.contested')
out['new_seats']=sorted(t.object for t in w.seat_holds(who))
out['vacant_after']=[s for s in sorted(w.offices) if holder(w,s) is None]
pre_reg={p:round(person_q.regard(w.persons[p],who,w.fixtures),3) for p in others+enemies if p in w.persons}
rows=collections.defaultdict(list)
def watch(p,q,ranked,terms,sampled):
    for i,c in enumerate(ranked):
        if c.verb in ('confer','issue','revoke','convene','declare','conspire','succeed','oblige') :
            if c.verb=='confer' and p.id==who: rows['newking_confer'].append((c.subject,i,len(ranked)))
            if c.verb=='conspire' and c.subject==who: rows['conspire_vs_new'].append((p.id,i,len(ranked)))
            if c.verb=='succeed': rows['succeed'].append((p.id,c.subject,i,len(ranked)))
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
res=[a for a in d.resolved]
out['new_holder_acts']=collections.Counter(a.verb for a in res if a.actor==who).most_common(12)
out['new_holder_acts_via_throne']=collections.Counter(a.verb for a in res if a.actor==who and getattr(a,'via',None)=='off_king').most_common()
out['newking_confer_formed']=len(rows['newking_confer']); out['newking_confer_on_off_heir']=[r for r in rows['newking_confer'] if r[0]=='off_heir'][:5]
out['off_heir_holder_end']=holder(w,'off_heir')
out['conspire_vs_new_formed']=len(rows['conspire_vs_new']); out['conspire_vs_new_resolved']=sum(1 for a in res if a.verb=='conspire' and (a.payload or {}).get('subject')==who)
out['conspirators_vs_new']=sorted({a.actor for a in res if a.verb=='conspire' and (a.payload or {}).get('subject')==who})
out['conspire_vs_new_by_rival_claimants']=sum(1 for a in res if a.verb=='conspire' and (a.payload or {}).get('subject')==who and a.actor in others)
out['acts_by_others_on_new']=collections.Counter(a.verb for a in res if a.actor in others and (a.payload or {}).get('subject')==who).most_common()
out['regard_delta_season']={p:round(person_q.regard(w.persons[p],who,w.fixtures)-pre_reg[p],3) for p in pre_reg if p in w.persons and p in others}
out['enemies_now_negative_to_new']=sum(1 for p in enemies if p in w.persons and person_q.regard(w.persons[p],who,w.fixtures)<0)
out['succeed_formed_end']=len(rows['succeed'])
kinds=collections.Counter(e.kind for e in w.log)
out['kinds']={k:kinds.get(k,0) for k in ['succession.claimed','succession.contested','tenure.opened','tenure.closed','plot.laid','dispensation.issued','confer.refused','person.died']}
out['secs']=round(time.time()-t0); out['hash']=w.content_hash()
print(json.dumps(out,indent=1,default=str))
