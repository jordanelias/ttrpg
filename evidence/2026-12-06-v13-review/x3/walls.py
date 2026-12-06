# X3 field_walls_dr / garrison grading: module entry, attacker NA_A v defender NA_D (weight 1 each), T1, paired seeds; fort f and walls_dr as field_input builds them (int(dr*f)).
import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import MassBattleInput
from engine.season.data.geography import geography
from engine.dice_engine import draw
from modules.mass_battle.massbattle import resolve_field
geo=geography()
N=int(sys.argv[1]); NA=int(sys.argv[2]); ND=int(sys.argv[3])
def band(o):
    a=o.attacker.routed or o.attacker.conceded; b=o.defender.routed or o.defender.conceded
    return "Won" if b and not a else "Lost" if a and not b else "Drawn"
for spec in sys.argv[4].split(','):
    f,dr=spec.split(':'); f=float(f); dr=None if dr=='None' else int(int(dr)*f)   # field_input: int(field_walls_dr * fort)
    c=collections.Counter(); sh=[0,0]; t=time.time()
    for i in range(N):
        inp=MassBattleInput(weights=((1,)*NA,(1,)*ND), territory="T1", fort_level=f, stances=(0.0,0.0), walls_dr=dr, origin=None,
            loyalties=(0.0,0.0), loyalty_gain=0.0, geography=geo, condition_scale=1000,
            members=(tuple(f"a{k}" for k in range(NA)), tuple(f"b{k}" for k in range(ND))), units="person", max_bouts=6)
        o=resolve_field(inp, draw.seeded(draw.H2("x3walls",i)))
        if isinstance(o,dict): c['REFUSED']+=1; continue
        c[band(o)]+=1; sh[0]+=o.attacker.share; sh[1]+=o.defender.share
    print(f"fort={f} walls_dr={dr} {dict(c)} meanshare A={sh[0]/N:.0f} D={sh[1]/N:.0f} {time.time()-t:.0f}s"); sys.stdout.flush()
