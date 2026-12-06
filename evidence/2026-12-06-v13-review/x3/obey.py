# X3 OBEDIENCE: module entry resolve_field, paired seeds across arms. Arms vary ORDER_OBEY (arm/in_contact), standing retreat orders, commanders.
import sys, collections, time, json
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import MassBattleInput, CommandRecord, FieldOrder
from engine.season.data.geography import geography
from engine.dice_engine import draw
from engine.dice_engine.sigma_leverage import even_line, opposed_ob
from modules.mass_battle import config as CFG
import modules.mass_battle.core.contact as CT
import modules.mass_battle.orchestration as OR
from modules.mass_battle.massbattle import resolve_field
import modules.mass_battle.massbattle as MB
from modules.mass_battle.hierarchy.units import Order
_ro=MB._retreat_orders
# SCRATCH DOCTRINE (not in the repo): 'X' = every unit carries "press the attack (stance aggressive) once the enemy is within 8 cells";
# 'F' = a feigned retreat at tick 3. Stands in for the B20 standing orders no season field carries today.
def ro_w(r):
    if r=='X': return (Order('enemy_range:8', {'stance':'aggressive'}),)
    if r=='F': return (Order('tick:3', {'feign_retreat': True}),)
    return _ro(r)
MB._retreat_orders=ro_w
geo=geography()
# season values (build0.out): pool_pair(field)=(6,5), untrained 2, opposition_rate 0.4
POOL_ADD, POOL_FLOOR = 6, 5
OBEY_TASK = even_line(POOL_ADD) + opposed_ob(2, 0.4)
cnt=collections.Counter()
_obey=CT.obey
def obey_w(order, roller, sub, army, t, link=0, enemy_cells=()):
    v=_obey(order, roller, sub, army, t, link, enemy_cells); cnt['obey:'+v]+=1; return v
CT.obey=obey_w
_cr=CT.command_roll
def cr_w(army, step, rng=None):
    cnt['command_roll']+=1; return _cr(army, step, rng)
CT.command_roll=cr_w; OR.command_roll=cr_w
def rec(name, score, addends, levels): return CommandRecord(person=name, score=score, addends=addends, levels=levels, post=None, fed_by=())
CMD={'none':None,
     'strongR':rec('a',2,0,1.25),    # realm best: edge +1.0 sigma + seat 'minor' level (King via off_king), score 2 untrained (46/46 persons)
     'weakR':rec('b',2,0,-1.25),     # realm worst edge (p_npc_034)
     'extreme':rec('a',12,3,2.0),    # O6 M2's strong (a trained general the realm does not hold)
     'defrec':rec('a',4,0,0.0)}      # the module's _DEFAULT_ROLLER as a record: isolates skill from the pool_add/obey_task context    # O6 M2's strong (a trained general the realm does not hold)
N=int(sys.argv[1]); NA=int(sys.argv[2]); arms=sys.argv[3].split(',')
def one(i, ca, cb, orders, task):
    inp=MassBattleInput(weights=((1,)*NA,(1,)*NA), territory="T1", fort_level=0.0, stances=(0.0,0.0), walls_dr=None, origin=None,
        loyalties=(0.0,0.0), loyalty_gain=0.0, geography=geo, condition_scale=1000,
        members=(tuple(f"a{k}" for k in range(NA)), tuple(f"b{k}" for k in range(NA))), units="person", max_bouts=6,
        orders=orders, commanders=(CMD[ca],CMD[cb]),
        pool_add=POOL_ADD if (ca,cb)!=('none','none') else 0, pool_floor=POOL_FLOOR if (ca,cb)!=('none','none') else 0,
        obey_task=task if (ca,cb)!=('none','none') else 0.0)
    return resolve_field(inp, draw.seeded(draw.H2("x3obey",i)))
def band(o):
    a=o.attacker.routed or o.attacker.conceded; b=o.defender.routed or o.defender.conceded
    return "Won" if b and not a else "Lost" if a and not b else "Drawn"
base={}
for arm in arms:
    # arm syntax: obey(off|on|onC)/orders(none|r50|r25)/cmdA/cmdB[/task+k]
    parts=arm.split('/'); ob,ordk,ca,cb=parts[:4]; tk=float(parts[4]) if len(parts)>4 else 0.0
    CFG.ORDER_OBEY['arm']='on' if ob.startswith('on') else 'off'
    CFG.ORDER_OBEY['in_contact']=1 if ob=='onC' else 0
    orders=None if ordk=='none' else (FieldOrder(None,{'r50':'0.5','r25':'0.25','X':'X','F':'F'}[ordk]),)*2 if ordk in ('r50','r25','X') else (FieldOrder(None,'X'),None) if ordk=='XA' else (FieldOrder(None,'F'),None)
    cnt.clear(); c=collections.Counter(); ended=collections.Counter(); sh=[0,0]; bf=collections.Counter(); bouts=0; outs=[]; t=time.time()
    for i in range(N):
        o=one(i,ca,cb,orders,OBEY_TASK+tk)
        if isinstance(o,dict): c['REFUSED']+=1; outs.append(None); continue
        c[band(o)]+=1; ended[o.ended]+=1; sh[0]+=o.attacker.share; sh[1]+=o.defender.share; bouts+=o.bouts
        bf['A_broke_first' if o.attacker.broke_first else 'B_broke_first' if o.defender.broke_first else 'none']+=1
        outs.append((o.ended,o.attacker.share,o.defender.share,o.bouts,band(o)))
    key=(ordk,)
    same='-'
    if ob=='off' and (ca,cb)==('defrec','none'): base[ordk]=outs
    elif ordk in base: same=sum(1 for x,y in zip(outs,base[ordk]) if x==y)
    print(f"{arm:28s} {dict(c)} ended={dict(ended)} meanshare A={sh[0]/N:.0f} B={sh[1]/N:.0f} bouts={bouts/N:.2f} broke={dict(bf)} draws={dict(cnt)} identical_to_off/defrec/none({ordk})={same} outhash={hash(tuple(outs))&0xffffff:06x} {time.time()-t:.0f}s"); sys.stdout.flush()
CFG.ORDER_OBEY['arm']='off'; CFG.ORDER_OBEY['in_contact']=0
