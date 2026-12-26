"""Baseline: seeds, N seasons, snapshot per season, and a tally of what the chooser saw."""
import pickle, time
from common import *
from collections import Counter, defaultdict
from engine.season.harness import storybar as SB
from engine.season.state.world import encode
from engine.season.decision.choose import deciding_term, TERM_NAMES, own_temperature
from engine.season.data.verbs import counterparty_of
seed=int(sys.argv[1]); N=int(sys.argv[2]); out=R
w=SB.build_realm(seed,None)
open(f"{out}/s{seed}_0.bin","wb").write(encode(w))
rec=[]
def watch(p,q,ranked,terms,sampled):
    if not sampled: return
    idx={id(c):i for i,c in enumerate(ranked)}
    scores=[sum(t) for t in terms]
    top=sampled[0]; ti=idx.get(id(top))
    d=deciding_term(ranked,terms,top if ti is not None else None,own_temperature(p,w.fixtures)) if ti is not None else {}
    # forms: groups of same verb, subject, counterparty with more than one candidate
    g=defaultdict(list)
    for i,c in enumerate(ranked): g[(c.verb,c.subject,counterparty_of(c.verb,c.operands))].append(i)
    forms=Counter(); eq=Counter(); 
    for k,ix in g.items():
        if len(ix)>1:
            forms[k[0]]+=1
            if max(scores[i] for i in ix)-min(scores[i] for i in ix)<1e-9: eq[k[0]]+=1
    toptie=None
    if ti is not None:
        ix=g[(top.verb,top.subject,counterparty_of(top.verb,top.operands))]
        toptie=(len(ix), sum(abs(scores[i]-scores[ti])<1e-9 for i in ix))
    rec.append(dict(t=w.tick,p=p.id,src=getattr(q,'source',None),about=str(getattr(q,'about',None))[:80],n=len(ranked),
        verb=top.verb,subj=top.subject,ops={k:str(v)[:60] for k,v in (top.operands or {}).items()},
        terms=terms[ti] if ti is not None else None, dec=d.get('decider'),kind=d.get('draw_kind'),margin=d.get('margin'),
        maxt=[max(abs(t[k]) for t in terms) for k in range(len(TERM_NAMES))], forms=dict(forms),eq=dict(eq),toptie=toptie,
        first=[(c.verb,c.subject,{k:str(v)[:40] for k,v in (c.operands or {}).items()},[round(x,3) for x in terms[idx[id(c)]]] if id(c) in idx else None) for c in sampled[:4]]))
t0=time.process_time()
def on_season(w,summ,n):
    open(f"{out}/s{seed}_{w.tick}.bin","wb").write(encode(w))
    pickle.dump(rec,open(f"{out}/s{seed}_rec.pkl","wb"))
    print(seed,w.tick,n,round(time.process_time()-t0),w.content_hash(),flush=True)
SB.drive(seed,N,"off",None,on_season=on_season,world=w,watch=watch)
