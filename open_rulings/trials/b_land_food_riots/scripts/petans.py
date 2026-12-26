import sys; sys.path.insert(0,os.environ['TREE'])
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q as Q
from engine.season.queries.world_q import questions_for
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
def qs(self):
    ws=self.w; Q.practice_index(ws); Q.keep_strife(ws)
    return {p.id:(questions_for(ws,p,self._deliberated_at.get(p.id)) if p.is_cohort else []) for p in ws.persons.values()}
orig=SeasonDriver._questions_at_barrier; SeasonDriver._questions_at_barrier=qs
w=build_realm(2); d=SeasonDriver(w); inner=chooser(w,verbs=resolvable_verbs())
ch=lambda p,v,s,b: inner(p,v,s,b) if p.is_cohort else []
ch.answer=inner.answer
for n in range(8): d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
pets=[r for r in w.records.values() if r.kind=='petition']
print('petitions',len(pets),Counter(str((r.subject_matter or {}).get('to')) for r in pets).most_common(6))
rung=[r for r in pets if (r.subject_matter or {}).get('terms') in w.rungs]
print('about a town',len(rung), 'example',rung[0].subject_matter if rung else None)
Q.practice_index(w); Q.keep_strife(w)
for pid in ('p_npc_020','p_npc_050','p_npc_052'):
    p=w.persons[pid]; held=Q.petitions_held(w,p)
    towns=[h for h in held if h in w.rungs]
    c=Counter(); on=Counter()
    for q in questions_for(w,p):
        for cand in opening_set(p,assemble(p,q,12),q,w.fixtures):
            sub=cand.operands.get('subject',cand.subject)
            if sub in towns or cand.operands.get('to') in towns: on[cand.verb]+=1
    print(pid,'holds petitions about',len(towns),'towns; acts on the list that name one of those towns:',dict(on))
ans=Counter(e.kind for e in w.log if e.kind.startswith(('petition','matter','transfer')))
print(dict(ans))
