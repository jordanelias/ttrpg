"""In-memory trials on main: run_trial.py <world> <patches,comma> <seasons> <tag> [draw_seed]. No file of the game is changed.
rev: list handed over backwards. ties: the draw looks at the form. admit: a written offer counts as admission. ask: joining as decided in question 2.
wants: acts on the wanted thing gain weight (strong: 6.5 steps, else 2). aim: the want re-aimed. plan: the want takes the first stretch.
enemy: no post to someone at war with the giver. own: own side one step better liked. gift: being appointed is not a deed. none: nothing changed."""
from common import *
import pickle, time
import engine.season.decision.choose as C
from engine.season.state.world import encode
seed=int(sys.argv[1]); patches=set(sys.argv[2].split(',')); N=int(sys.argv[3]); tag=sys.argv[4]; ds=int(sys.argv[5]) if len(sys.argv)>5 else None
w=SB.build_realm(seed,None)
_orig=C._sample_order
stats=Counter()
def order(ranked,score,p,fx,draw):
    if 'enemy' in patches and any(c.verb=='confer' for c in ranked):
        foes=set(Q.enemies_heard(w,p)); n=len(ranked)
        ranked=[c for c in ranked if not(c.verb=='confer' and (c.operands or {}).get('to') in foes)]; stats['confer lines dropped']+=n-len(ranked)
    if 'rev' in patches: ranked=list(reversed(ranked))           # the list handed over backwards: an honest rule gives the same world
    if 'ties' in patches and draw is not None:
        # equal choices of one act, subject and person: ordered by a draw keyed on what the choice IS, not by where it stands in the list
        def key(c): return repr(sorted((str(k),str(v)) for k,v in (c.operands or {}).items()))
        ranked=sorted(ranked,key=lambda c: -C._gumbel(draw,p.id,f"form:{c.verb}:{c.subject or '-'}:{key(c)}"))   # stable input order for exact ties only: _orig sorts on its own key first
    return _orig(ranked,score,p,fx,draw)
C._sample_order=order
if 'admit' in patches:
    _adm=Q.admission_stands
    from engine.season.state.gate import may_admit
    from engine.season.queries.person_q import addressees_of
    def adm(w_,person,faction):
        if _adm(w_,person,faction): return True
        for rid,r in w_.records.items():
            sm=r.subject_matter
            if isinstance(sm,dict) and sm.get('terms')==faction and person in addressees_of(sm) and (m:=Q.issuer_of(w_,rid)) is not None and may_admit(w_,m,faction): return True
        return False
    Q.admission_stands=adm
if 'ask' in patches:                              # question 2 as decided: no post elsewhere, someone who may admit is known to them, and does not think ill of them
    _at=Q.admitted_to
    from engine.season.state.gate import may_admit, seat_faction
    def at2(w_,person,prop):
        if _at(w_,person,prop): return True
        if person not in w_.persons or prop not in Q.FACTION_BY_PROP: return False
        p=w_.persons[person]; stats['asked']+=1
        if p.is_cohort or any(seat_faction(w_,t.object) not in (None,prop) for t in w_.seat_holds(person)): stats['holds a post elsewhere']+=1; return False
        led=set(PQ.known_persons(p.ledger,person)); adm=[x for x in w_.persons if may_admit(w_,x,prop) and x in led]
        if not adm: stats['knows nobody to ask']+=1; return False
        ok=max(PQ.regard(w_.persons[x],person,w_.fixtures) for x in adm)>=0
        stats['yes' if ok else 'no']+=1; return ok
    Q.admitted_to=at2
WSTEP=6.5 if 'strong' in patches else 2.0
if 'wants' in patches:
    import want_targets
    WM=want_targets.build(w)
    _sa=C._stance_arm
    def sa(p,c,fx,memo):
        r=_sa(p,c,fx,memo)
        ws=WM.get(p.id)
        if not ws: return r
        row=C.VERB_TABLE.get(c.verb)
        if row is None: return r
        names={c.subject, C.stance_referent(p,c,fx,memo)}
        for ref,side in ws:
            if ref(w) & names: r+= side*WSTEP*row.regard_sign; stats['want scored']+=1; break
        return r
    C._stance_arm=sa
if 'aim' in patches:                                # the want's own object in place of the filler one, so the question it raises is about the right person or place
    import want_targets
    from engine.season.state.carriers import Proposition
    from dataclasses import replace
    n=0
    for pid,ws in want_targets.build(w).items():
        prop='prop_'+pid[2:] 
        q=w.propositions.get(prop)
        ids=[i for i in ws[0][0](w) if i in w.persons or i in w.rungs]
        if q is not None and ids: w.propositions[prop]=replace(q,subject=sorted(ids)[0]); n+=1
    stats['wants re-aimed']=n
if 'plan' in patches:                               # the season's first stretch is given to what the person wants for themselves
    import engine.season.loop.deliberate as DL, engine.season.loop.driver as DRV
    for M_ in (DL,DRV):
        if hasattr(M_,'questions_for'):
            def mk(orig):
                def qf(w_,p,since=None,*a,**k):
                    out=orig(w_,p,since,*a,**k)
                    if not p.is_cohort and out and (since is None or since[0]<w_.tick):
                        own=[q for q in out if q.source=='need' and str(q.about).startswith('prop_npc')]
                        if own and out[0] not in own:
                            from dataclasses import replace as _r
                            h=out[0]; stats['own want first']+=1      # the business of their post stays on the matter they take up first, as it does today
                            out=type(out)([_r(own[0],classes=h.classes,occasions=h.occasions,owed=h.owed,works=h.works,issuers=h.issuers,hearings=h.hearings),*[q for q in out if q not in own]])
                    return out
                return qf
            M_.questions_for=mk(M_.questions_for)
if 'gift' in patches:                               # being given a post is not a deed of the one who gets it
    _ds=PQ.deed_steps; _dt=PQ.deed_term
    PQ.deed_steps=lambda p,ax,c,*a,**k: 0.0 if c.predicate=='tenure.opened' else _ds(p,ax,c,*a,**k)
    PQ.deed_term=lambda p,ax,c,*a,**k: 0.0 if c.predicate=='tenure.opened' else _dt(p,ax,c,*a,**k)
if 'own' in patches:                                # a member of the giver's faction, or of the post's, is worth one step of liking when a post is filled
    _ft=C.fit_term
    def ft(p,c,fx):
        v=_ft(p,c,fx); to=(c.operands or {}).get('to')
        if c.verb=='confer' and to in w.persons and to!=p.id:
            mine={x for x in Q.FACTION_BY_PROP if p.id in Q.members(w,x)}|{Q.seat_faction(w,c.subject) if hasattr(Q,'seat_faction') else None}
            if any(x and to in Q.members(w,x) for x in mine): v+=float(fx.get('confer_fit_weight')); stats['own side']+=1
        return v
    C.fit_term=ft
rec=[]
def watch(p,q,ranked,terms,sampled):
    if sampled: rec.append((w.tick,p.id,getattr(q,'id',None),sampled[0].verb,sampled[0].subject,str((sampled[0].operands or {}).get('to'))))
t0=time.process_time()
def on_season(w,summ,n):
    open(f"{R}/{tag}{seed}_{w.tick}.bin","wb").write(encode(w)); pickle.dump(rec,open(f"{R}/{tag}{seed}_picks.pkl","wb"))
    print(tag,seed,w.tick,n,round(time.process_time()-t0),dict(stats),w.content_hash(),flush=True)
SB.drive(seed,N,"off",None,on_season=on_season,world=w,watch=watch,draw_seed=ds)
