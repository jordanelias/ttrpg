import sys; sys.path.insert(0,sys.argv[1])
from engine.season.harness import port_oracle as O
for s in (0,1,2):
    b=O.slice1(s,trace_functions=False)["noact"]; print(sys.argv[1].split("/")[-1],s,b["hash"],b["events"],flush=True)
