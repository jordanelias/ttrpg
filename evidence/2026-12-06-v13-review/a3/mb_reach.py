import sys, os, ast, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
root='/home/user/ttrpg/'
reached=set()
def prof(frame,event,arg):
    if event=="call":
        f=frame.f_code.co_filename
        if "/modules/mass_battle/" in f: reached.add((os.path.relpath(f,root),frame.f_code.co_name,frame.f_code.co_firstlineno))
def season_fold(wa,wd,units,rich=True):
    w=build_realm(1)
    if rich:
        for r in w.rungs.values():
            if r.stores is not None and "grain" in r.stores: r.stores["grain"]=10**7
    _weigh(w,T.MARCHERS,wa); _weigh(w, world_q.mustered(w,"set_s_036","fac_church_of_solmund"), wd)
    w.fixtures=w.fixtures.sweep("field_units",units)
    return _fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT),contest_max_depth=2)
# shipped setting: field_units default, shipped treasuries (rich=False)
sys.setprofile(prof); season_fold(6,2,"side",rich=False); sys.setprofile(None)
a=set(reached); reached.clear()
sys.setprofile(prof); season_fold(6,2,"person",rich=True); sys.setprofile(None)
b=set(reached)
# defined functions per file
per={}; defs={}
for dp,_,fs in os.walk(root+'modules/mass_battle'):
    for fn in fs:
        if fn.endswith('.py'):
            p=os.path.join(dp,fn); t=ast.parse(open(p).read())
            names=[(x.name,x.lineno) for x in ast.walk(t) if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef))]
            defs[os.path.relpath(p,root)]=names
tot=sum(len(v) for v in defs.values())
print("defined functions/methods in modules/mass_battle:",tot)
print("reached shipped-setting season fold (side units, shipped treasuries):",len(a),"distinct code objects (module-level <module> bodies included)")
print("reached rich/person arm:",len(b),"; union:",len(a|b))
fa=collections.Counter(r[0] for r in (a|b))
for f,n in sorted(defs.items(), key=lambda x:-len(x[1])):
    print(f"{f:55s} def {len(n):3d}  reached {fa.get(f,0):3d}")
# which unreached functions have big bodies? list names of reached
import json
json.dump(sorted(map(list,(a|b))),open('/tmp/claude-0/s/820534643000/scratchpad/a3/mb_reached.json','w'))
