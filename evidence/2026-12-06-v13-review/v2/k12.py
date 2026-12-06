import hashlib, random, collections
from engine.season.decision import choose as C
from engine.season.data.fixtures import REALM_FIXTURES as FX, DEFAULT_FIXTURES
from engine.season.state.carriers import Candidate

class P:  # minimal stub person
    id = "p1"
def draw(pid, purpose):
    return random.Random(int(hashlib.sha256(f"{pid}|{purpose}|{draw.seed}".encode()).hexdigest(),16))
tau = FX.get("choice_temperature")
print("tau", tau)
try:
    print("own_temperature", C.own_temperature(P(), FX))
except Exception as e:
    print("own_temperature failed with stub:", type(e).__name__, e)
