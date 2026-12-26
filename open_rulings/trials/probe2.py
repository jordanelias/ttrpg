"""One run on the tree VTREE; after each season, answers D's questions from that season's own records."""
import os,sys,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from collections import Counter,defaultdict
from engine.season.queries import world_q as Q
from engine.season.state.attribution import causing_act
from engine.season.state.carriers import subject_of
from engine.season.data.verbs import VERB_TABLE
seed,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; os.makedirs(out,exist_ok=True)
r=S.Run(seed); w=r.w
town=lambda pl: None if pl is None else Q.settlement_at(w,pl)
def nm(x): return r.names.n(x)
for k in range(1,n+1):
    tick=w.tick; mark=len(w.log)
    t=time.process_time(); dg=r.season(); dg["cpu"]=time.process_time()-t; S.save(dg,f"{out}/s{k:02d}.pkl")
    log=[e for e in list(w.log)[mark:] if e.kind!='claim.deposited']
    print(f"== seed {seed} season {k} cpu {dg['cpu']:.0f} acts {dg['res']['acts']} hash {dg['hash']}")
    w.tick-=1      # the season's own days are read as that season's
    # Q5 covenants drawn up with the other away
    c=Counter()
    for a in w.acts:
        if a.day and a.verb=='covenant' and any(causing_act(w,e) is a for e in ()): pass
    seen=set()
    for e in log:
        a=causing_act(w,e)
        if a is None or a.id in seen or a.verb!='covenant' or not e.kind.startswith('covenant.'): continue
        seen.add(a.id); pl=w.places_on(e) or {}
        o=(a.payload or {}).get('to'); c[(e.kind,'together' if town(pl.get(a.actor))==town(pl.get(o)) and town(pl.get(o)) else 'other away',a.form)]+=1
    print('  covenants',dict(c))
    # Q10 journeys
    j=Counter(); 
    for e in log:
        a=causing_act(w,e)
        if e.kind=='travel.set_out' and a is not None: j[(a.verb,'set out',e.degree)]+=1
        if e.kind.startswith('travel.') and e.kind!='travel.set_out': j[(a.verb if a else None,e.kind,e.degree)]+=1
    print('  journeys',dict(j))
    # Q4 who hears first
    late=[]; wide=Counter()
    for e in log:
        if e.kind not in ('tenure.closed','tenure.opened','war.declared','revocation.resisted'): continue
        a=causing_act(w,e); 
        if a is None or not e.changes: continue
        who=a.sent_to or (a.payload or {}).get('to')
        ids={ch.subject for ch in e.changes}
        first={}
        for ev in w.log:
            pass
        wide[(e.kind,a.verb,a.form)]+=1
    print('  office/war events',dict(wide))
    w.tick+=1
    # Q2 courts
    for did,d in w.dates.items():
        if d['due_at']!=tick or 'called' not in d: continue
        day=d.get('due_day') or 1; pl=w.places_at(day)
        there=[p for p in d['called'] if p in w.persons and Q.in_court(w,p,d['venue'],pl)]
        items=[x for x in w.docket if x.get('date')==did and x.get('matter')]
        print('  court',nm(d['venue']),'day',day,'by',nm(d['caller']),'called',len(d['called']),'came',len(there),'still on its docket',[nm(x['matter']) for x in items])
    dl=[(x.get('date') is not None, nm(x['matter'])) for x in w.docket if x.get('matter')]
    print('  docket at season end',len(dl),dl[:8])
    for e in log:
        a=causing_act(w,e)
        if a is not None and a.verb in('determine','speak') and e.kind!='scar.healed' and not e.kind.startswith('capab'):
            m=subject_of(a); case=[w.records[x['case']].subject_matter.get('accuser') for x in w.docket if x.get('case') in w.records and x.get('matter')==m]
            print('   ',e.day,nm(a.actor),a.verb,nm(m),a.form,e.kind,e.degree,[(str(o.predicate).split(':')[0],str(o.value)[:12]) for o in (e.observed or ())][-2:])
    sys.stdout.flush()
