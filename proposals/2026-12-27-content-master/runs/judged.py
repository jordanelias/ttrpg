"""Prototype, in memory only: a speech carries what it bears on; whoever heard it judges it by their own creed; speech the Church forbids may be charged.
usage: judged.py ARM DRAW   ARM = shipped | heresy | obedience | leanonly (judged by creed, not chargeable) | chargeonly (chargeable, not judged by creed)"""
import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    from heresy import *
from collections import Counter
from engine.season.decision import options as OP
from engine.season.loop import effects_information as EI
from engine.season.harness import storybar as SB
from engine.season.state.carriers import subject_of
arm,draw=sys.argv[1],int(sys.argv[2]); GAIN=2.0
SIDE={'heresy':{"solmund_orthodoxy":-1,"einhir_restoration":1},'obedience':{"solmund_orthodoxy":1,"einhir_restoration":-1},'shipped':{}}[{'leanonly':'heresy','chargeonly':'heresy'}.get(arm,arm)]
s=Scene(); [stand(s,x,CHURCH) for x in [YRSA]+WHO]; s.knows(YRSA,YRSA)
r=s.do(YRSA,"utter",YRSA,_id="spb6",**(ORTHO if arm=='obedience' else HERESY)); wit(s,s.last)
PROP=next(p for p in s.w.propositions if p not in BASE.propositions)
RP=PQ.regard_parts
def heard(led): return any(c.subject==PROP and c.predicate=='proposition.uttered' for c in led)
def rp(p,ref,fx=None):
    x=RP(p,ref,fx)
    if arm!='chargeonly' and ref==YRSA and SIDE and p.id!=YRSA and heard(p.ledger):
        x=x._replace(judged=x.judged+GAIN*sum(PQ.conviction_stand(p,a)*v for a,v in SIDE.items()))
    return x
PQ.regard_parts=rp
CO=PQ.charge_offence
def co(led,matter,said):
    if arm!='leanonly' and SIDE.get('solmund_orthodoxy',0)<0 and matter==YRSA and isinstance(said,Said) and said.predicate in('proposition.uttered','proposition.believed') and heard(led): return True,'heresy'
    return CO(led,matter,said)
for m in (PQ,OP,EI): m.charge_offence=co
before={x:rg(s,x,YRSA) for x in WHO}
w,d,b=SB.drive(int(os.environ.get('WSEED','0')),1,"off",world=s.w,draw_seed=draw)
ref=SB.refusal_sets(w,max(w.tick,0))[0]; seen={}
for e in w.log:
    a=d.act_of.get(e.id)
    if a: seen[a.id]=a
at=[(a.actor,a.verb,a.id not in ref) for a in seen.values() if a.actor!=YRSA and a.actor.startswith('p_npc') and YRSA in (str(subject_of(a)),str((a.payload or {}).get('to')) if isinstance(a.payload,dict) else '')]
hearers={i for i,p in w.persons.items() if i!=YRSA and heard(p.ledger)}
print(json.dumps(dict(arm=arm,seed=int(os.environ.get('WSEED','0')),draw=draw,regard={BASE.persons[k].name:v for k,v in before.items()},end={BASE.persons[k].name:rg(s,k,YRSA) for k in WHO},heard=len(hearers),
 four=[f"{BASE.persons[a].name.split()[-1]} {v}{'' if ok else ' (refused)'}" for a,v,ok in at if a in WHO],others=Counter(v for a,v,ok in at if a not in WHO).most_common(8),
 cases=[(c.subject_matter.get('terms'),c.subject_matter.get('offence')) for c in w.records.values() if c.kind=='case'])))
