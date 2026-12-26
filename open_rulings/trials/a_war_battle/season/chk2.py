import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
w=pickle.load(open('g_s1_t3.pkl','rb'))
for e in w.log:
    if e.emitted_at==2 or e.emitted_at==1:
        a=next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
        t=(a.payload or {}).get('subject') if a else None
        if t in('set_s_005','set_s_002'):
            print(e.emitted_at,getattr(e,'day',''),e.kind,a.verb,a.actor,t,str(getattr(e,'reason','') or '')[:120],[ (c.subject,c.field,str(getattr(c,'delta',None) or getattr(c,'value',None))[:60]) for c in e.changes][:4])
for t in('set_s_005','set_s_002'):
    r=w.rungs[t]; print(t,{k:v for k,v in vars(r).items() if k in('fort','walls','stock','condition','sites')} if hasattr(r,'__dict__') else r)
