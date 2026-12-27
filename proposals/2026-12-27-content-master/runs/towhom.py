"""Is the reader for "to whom" built and only switched off? Four deeds by the King, each done to a friend and to a foe of the watcher; how far does the watcher's view of the King move? Arms: paired_only (as shipped) / person_subject."""
import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from probe import *
from engine.season.queries import person_q as pq
from engine.season.queries.world_q import home_of
import dataclasses
seat='off_knight_of_the_peace'; watch=['p_npc_021','p_npc_050','p_npc_052','p_npc_070','p_npc_032']
def go(arm,to,verb):
    sc=Scene(); w=sc.w; w.fixtures=w.fixtures.sweep('deed_counterparty',arm)
    for p in watch+[to]: sc.meet(p,A)
    for p in watch: sc.knows(p,to)
    b={p:pq.regard(w.persons[p],A,w.fixtures) for p in watch}
    for k in range(12):
        r=sc.do(A,'confer',subject=seat,via='off_king',to=to,_id=f'c{k}') if verb=='confer' else sc.do(A,verb,subject=to,_id=f'{verb}{k}')
        if r['ok']: break
    sc.d.witness(mint_token(w,WriteClass.INTERIOR),sc.last)
    return r['ok'],{p:round(pq.regard(w.persons[p],A,w.fixtures)-b[p],3) for p in watch},{p:round(pq.stance_toward(w.persons[p],to),1) for p in watch}
print('watchers',[BASE.persons[p].name for p in watch])
for verb in ('confer','forgive','train'):
    for arm in ('paired_only','person_subject'):
        for to in ('p_npc_003','p_npc_038','p_npc_002'):
            ok,d,st=go(arm,to,verb); print(f"{verb:8}{arm:15} to {BASE.persons[to].name:18} ok={ok} move={list(d.values())} own feeling for them={list(st.values())}")
print('kinds the shipped reader covers:', sorted(pq.PERSON_SUBJECT_KINDS))
