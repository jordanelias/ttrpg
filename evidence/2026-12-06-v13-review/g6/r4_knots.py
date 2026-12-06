# R4: knots.py at module scale + the conviction late-import cut proxy. No season loop reaches knots.py (R3: sys.modules systems.* = []).
import sys, hashlib, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.dice_engine.draw import Draw
def rng(*k): return Draw(hashlib.blake2b("|".join(map(str,k)).encode(),digest_size=8).hexdigest())
from systems.fieldwork.sim import knots as K
class A:
    def __init__(s,**kw): s.__dict__.update(kw)
good=A(bonds=6,disposition=6,spirit=4,ts=40); partner=A(bonds=6,disposition=6,spirit=4,ts=0)
# (1) self-knot (H-332 edge 1: 'formed 216 of 300')
K.reset_knots(); print("(1) self-knot formed:",sum(K.form_knot("a","a",actor_a_obj=good,actor_b_obj=good,rng=rng("s",i)) is not None for i in range(300)),"of 300")
# (2) formation with prerequisites, and controls
def formed(a_obj,b_obj,n=300,tag="f"):
    c=collections.Counter()
    for i in range(n):
        K.reset_knots(); k=K.form_knot("a","b",actor_a_obj=a_obj,actor_b_obj=b_obj,rng=rng(tag,i)); c[k.tier if k else None]+=1
    return dict(c)
print("(2) all prereqs:",formed(good,partner),"| bonds 4:",formed(A(bonds=4,disposition=6,spirit=4,ts=40),partner),"| neither ts>=30:",formed(A(bonds=6,disposition=6,spirit=4,ts=20),partner))
print("    swap strong/weak (only a's bonds/disp/spirit read):",formed(partner,good,tag="sw"))
# (3) break of a Close knot at positive strain -> conviction scar in the ORACLE's store (not Person.scar)
from systems.characters.sim import conviction as CV
def close_break(world=None):
    K.reset_knots()
    for i in range(2000):
        k=K.form_knot("a","b",actor_a_obj=good,actor_b_obj=partner,rng=rng("c",i))
        if k and k.tier=="Close": break
        K.reset_knots()
    st=K.sustain_knot(k.knot_id,+7,"strain")
    return k, st, K.apply_knot_loss("a",k.knot_id,"break")
CV._store(None).clear() if hasattr(CV,'_store') else None
k,st,cons=close_break()
s=CV._store(None).get("a") if hasattr(CV,'_store') else None
print("(3) tier",k.tier,"strain_after",st.strain_after,"broke",st.broke,"| consequences.conviction_scar =",cons["conviction_scar"],"| oracle scar store for 'a':",getattr(s,'scars',None))
# (4) PROXY CUT of conviction.py: block the import, repeat the break
for m in [m for m in list(sys.modules) if m.startswith("systems.characters")]: del sys.modules[m]
sys.modules["systems.characters.sim.conviction"]=None   # import now raises ImportError
k,st,cons=close_break()
print("(4) conviction.py CUT (import blocked): consequences.conviction_scar =",cons["conviction_scar"],"-> reported, no scar anywhere, no error raised")
# (5) rupture -> coherence oracle (distance model)
from systems.threadwork.sim import coherence as C
C.reset_all(); K.reset_knots()
k=None
for i in range(2000):
    k=K.form_knot("a","b",actor_a_obj=good,actor_b_obj=partner,rng=rng("r",i))
    if k: break
    K.reset_knots()
r=K.check_knot_rupture(k.knot_id,"partner_death"); cons=K.apply_knot_loss("a",k.knot_id,"rupture")
cs=C.get_state("a"); print("(5) rupture:",r.ruptured,"consequences.coherence_delta",cons["coherence_delta"],"| coherence oracle: resting",cs.resting_point,"elastic",cs.elastic_displacement,"band",cs.band)
print("(6) knots.COHERENCE_BAND_STRAIN_PACING keys (read by nothing):",list(K.COHERENCE_BAND_STRAIN_PACING), "vs coherence bands:",[C.BAND_STABLE,C.BAND_DISSONANT,C.BAND_FRAGMENTED,C.BAND_FRACTURED,C.BAND_FAILURE])
