"""Hand-built: may a judge judge (1) someone in town, (2) someone in another town of the court's land, (3) someone on a road? And does a sentence of custody hold someone who is not there?"""
import os,sys; sys.path.insert(0,os.environ.get("VTREE","."))
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
from engine.season.state import gate as G
from engine.season.state.carriers import Act, Underway, Tenure
from engine.season.state.ids import H
w=build_realm(0)
duke=next(p for p in w.persons.values() if p.name=='Magnus Vaynard')
seat=next(t.object for t in duke.tenures if t.kind=='hold' and t.live and t.object in w.offices and w.rungs[w.offices[t.object].rung].kind=='duchy')
land=w.offices[seat].scope_rung
towns=[r for r in w.rungs if w.rungs[r].kind=='settlement' and land in Q.ancestry(w,r)]
print('judge',duke.name,'court land',land,'towns in it',len(towns),'judge stands in',Q.settlement_at(w,Q.place_of(w,duke.id)))
who=[p for p in w.persons.values() if not p.is_cohort and p.id!=duke.id and land in Q.ancestry(w,Q.place_of(w,p.id) or '')]
near=[p for p in who if Q.settlement_at(w,Q.place_of(w,p.id))==Q.settlement_at(w,Q.place_of(w,duke.id))]; far=[p for p in who if p not in near]
for label,p in (('same town',near[0] if near else None),('another town of the land',far[0])):
    if p: print(label,p.name,'may be judged:',G.may_determine(w,duke.id,seat,p.id))
p=far[0]; here=Q.place_of(w,p.id)
from engine.season.loop.effects_migration import _set_out
w.step=None
try:
    for t in w.tenures:
        if t.subject==p.id and t.kind=='contain' and t.live: t.until=w.tick
    p.under_way=Underway(Act('x',p.id,'move'),None,here,(0,1),(0,22),to=towns[0])
    Q.cache; w.discard_caches()
except Exception as e: print('setup',repr(e))
print('on a road:',p.name,'place',Q.place_of(w,p.id),'may be judged:',G.may_determine(w,duke.id,seat,p.id),'| by the place his matter waits at:',G.may_determine(w,duke.id,seat,p.id,at=Q.waits_at(w,p.id)),'which is',Q.waits_at(w,p.id)==here and 'where he set out from')
