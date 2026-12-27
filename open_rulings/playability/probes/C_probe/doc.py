import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
mix=[('spearmen',900),('light_infantry',500),('archers',500),('cavalry',600)]
def mk(doc=None):
    units=[]
    for t,n in mix:
        post,orders=(None,()) if doc is None else doctrine_orders(doc,t)
        units.append(UnitRow(name=t,troop_type=t,troops=n,role=ROLE_OF.get(t),post=post,standing_orders=orders))
    return OrderOfBattle(units=tuple(units))
for d in [None,'envelopment','refused_flank','stand_and_receive','hold_the_horse','feigned_flight','pursue_to_destruction','fighting_withdrawal']:
    print('%-22s (A) v balanced'%d, tally(mk(d), mk(None), 40), flush=True)
