"""usage: crowd.py REPO TAG SEED SEASONS : only the town crowds choose; heads, hungry crowds, pleas and risings a season."""
import sys, time; from collections import Counter
repo, tag, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sys.path.insert(0, repo)
from engine.season.boot.realm import build_realm
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
def barrier(self):
    ws=self.w; fl=Q.flows_in(ws) if ws.fixtures.get("stamp_flow_within") else None
    Q.practice_index(ws); Q.keep_strife(ws); ex=() if fl is None else (fl,)
    return {p.id:(Q.questions_for(ws,p,self._deliberated_at.get(p.id),*ex) if p.is_cohort else []) for p in ws.persons.values()}
SeasonDriver._questions_at_barrier=barrier
w=build_realm(seed); w.fixtures=w.fixtures.sweep("question_aggregation_rule","first"); d=SeasonDriver(w); inner=P.chooser(w,verbs=resolvable_verbs())
def ch(p,v,s,b): return inner(p,v,s,b) if p.is_cohort else []
ch.answer=inner.answer; seen=0; tot=Counter()
for k in range(1,n+1):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
    c=Counter(e.kind for e in list(w.log)[seen:] if e.kind.startswith(("riot","petition.filed","hunger"))); seen=len(w.log); tot+=c
    if k in(5,8,10,12,14,16) or c.get("hunger.began"): print(tag,seed,"season",k,"heads",sum(p.weight for p in w.persons.values() if p.is_cohort),"hungry crowds",sum(p.id in w._subsistence_shortfall for p in w.persons.values() if p.is_cohort),dict(c),flush=True)
print(tag,seed,"TOTAL",dict(tot))
