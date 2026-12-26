import sys; sys.path.insert(0,'@WORK@/main')
import pickle
from engine.season.queries import world_q as q
F=('field.won','field.lost','field.drawn','field.unopposed')
for tag in 'wg':
  tot=0; sz=[]; wars=0; after=0; walls={}
  for s in (0,1,2):
    w=pickle.load(open(f'{tag}_s{s}_t3.pkl','rb')); 
    fe=[e for e in w.log if e.kind in F]; tot+=len(fe); wars+=sum(e.kind=='war.declared' for e in w.log)
    act=lambda e:next((w.acts.get(c) for c in (e.causes or []) if w.acts.get(c)),None)
    for e in fe:
        a=act(e); t=(a.payload or {}).get('subject') if a else None
        if t in w.rungs and w.rungs[t].kind=='settlement' and 'alt' not in t: walls[e.kind]=walls.get(e.kind,0)+1
    for e in w.log:
        if e.kind=='rung.seized':
            a=act(e); t=(a.payload or {}).get('subject')
            pr=[x for x in fe if act(x) and (act(x).payload or {}).get('subject')==t and x.emitted_at<=e.emitted_at]
            sz.append((s,e.emitted_at,getattr(e,'day',None),t,[ (x.kind,x.emitted_at,getattr(x,'day',None)) for x in pr]))
  print(tag,'fields',tot,'wars',wars,'settlement fields (not altonian)',walls,'seized',len(sz))
  for z in sz: print('   ',z)
