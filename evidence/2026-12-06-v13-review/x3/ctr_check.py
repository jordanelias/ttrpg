# Falsifier for season.py's resolve_field counter: patch exactly as season.py does (after build_realm), fold one fought march (O6 S1's), count.
import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.substrate import composition
w=build_realm(0)
print('cache holds field entry before patch:', 'mass_battle.resolve_field' in composition._CACHE)
import modules.mass_battle.massbattle as MB
n=collections.Counter(); _rf=MB.resolve_field
def rf(inp,*a,**k): n['calls']+=1; return _rf(inp,*a,**k)
MB.resolve_field=rf
from engine.season.tests.test_march import _fold_one, _march_act
from engine.season.tests import test_cr_24_winner_casualties as T
ev=_fold_one(w,_march_act(T.ACTOR,"set_s_036",T.SEAT),contest_max_depth=2)
print('kinds', [e.kind for e in ev if e.kind.startswith(('field','march','army'))], 'counter', dict(n), 'cache entry is wrapper:', composition._CACHE.get('mass_battle.resolve_field') is rf)
