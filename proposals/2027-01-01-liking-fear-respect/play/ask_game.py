"""Ask the game's own gate, on the three built worlds: who may dismiss whom, who may have whom taken, who may judge whom. Saved to ask_game.pkl for the probes."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 3)))
import pickle
from collections import Counter, defaultdict
from engine.season.harness import storybar as SB
from engine.season.state import gate as G
from engine.season.queries import world_q as W
from engine.season.data import rosters as R
out={}
for seed in (0,1,2):
    w=SB.drive(seed,0,'off',None)[0]
    print('world',seed,'record stages',w.fixtures.get('record_stages_default'),'term',w.fixtures.get('record_stage_term'))
    holds=[(t.subject,t.object) for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices and t.subject in w.persons]
    dis={s:sorted({v for h,v in holds if G.may_dismiss(w,h,v,off) and v!=s}) for s,off in w.offices.items()}
    named=[i for i in w.persons if i.startswith('p_npc')]
    take=defaultdict(set); over={}
    for p in named:
        for h,v in holds:
            if G.may_warrant(w,h,v,p): take[p].add(v)
        over[p]=W.seats_over(w, W.place_of(w,p)) if W.place_of(w,p) else []
    out[seed]=dict(dismiss=dis,take={k:sorted(v) for k,v in take.items()},home={p:G.home_of(w).get(p) for p in named})
    if seed==0:
        print('WARRANT_ACT',G.WARRANT_ACT)
        print('may take, seats per person:',Counter(len(v) for v in take.values()))
        for p in ('p_npc_020','p_npc_050','p_npc_052','p_npc_036','p_npc_008','p_npc_087','p_npc_041'): print('  ',w.persons[p].name,sorted(take.get(p,())))
        print('dismiss',{s:v for s,v in dis.items() if v})
pickle.dump(out,open(os.environ.get('WORLDS','.')+'/ask_game.pkl','wb'))
