import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision import choose as CH
from engine.season.decision.options import project
from engine.season.data.verbs import align
from engine.season.data.pursuits import _AXES
from engine.season.state.ids import draw_factory
w=build_realm(int(sys.argv[1])); fx=w.fixtures; draw=draw_factory(w.world_seed,lambda:w.tick)
def pj(p): return project(p,fx.get("scar_weight_shift"),hold=fx.get("scar_hold"),mass=fx.get("scar_primary_mass"))
def raw(c,x):
    s=sum(x[a]*align(c.verb,a) for a in _AXES); ch=CH.chosen_values(c)
    if ch: s+=sum(x[a]*sum(CH.choice_lean(k,v,a) for k,v in ch) for a in _AXES)
    return s
T=Counter(); n=0
def watch(p,q,ranked,terms,sampled):
    global n
    if len(ranked)<=1 or not p.pursuits: return
    n+=1; full=dict(p.pursuits); ax=pj(p)
    def first(f):
        sc={id(c):f(c,t) for c,t in zip(ranked,terms)}
        return CH._sample_order(CH.score_order(ranked,sc),lambda c:sc[id(c)],p,fx,draw)[0]
    def scorer(k,ax2,st):
        def f(c,t):
            o=raw(c,ax); r=raw(c,ax2)
            pt=(t[0]*r/o if o else 0.0)*k
            return CH.score_total((pt,(t[1] if st is None else st[id(c)]))+tuple(t[2:]))
        return f
    def stances():
        m={}; return {id(c):CH.stance_term(p,c,fx,m)*CH.admission_weight(p,c,fx) for c in ranked}
    b=sampled[0]
    T['control']+= first(scorer(1,ax,stances())) is not b
    base10=first(scorer(10,ax,None))
    base5=first(scorer(30,ax,None))
    for name,keep in(('top2',2),('top3',3)):
        try:
            object.__setattr__(p,'pursuits',dict(sorted(full.items(),key=lambda kv:-float(kv[1]))[:keep])); ax2=pj(p); st=stances()
        finally: object.__setattr__(p,'pursuits',full)
        T[name+' choice term only']+= first(scorer(1,ax2,None)) is not b
        T[name+' incl. regard']+= first(scorer(1,ax2,st)) is not b
        T[name+' if pull x10']+= first(scorer(10,ax2,None)) is not base10
        T[name+' if pull x10 incl regard']+= first(scorer(10,ax2,st)) is not base10
        T[name+' if pull x30']+= first(scorer(30,ax2,None)) is not base5
d=SeasonDriver(w); d.season(chooser(w,verbs=resolvable_verbs(),watch=watch),question=None,contest_max_depth=fx.get("contest_max_depth"))
print('n',n); [print(k,v,round(100*v/n,1)) for k,v in T.items()]
