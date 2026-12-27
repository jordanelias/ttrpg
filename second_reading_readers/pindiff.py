import json,subprocess
S="/tmp/claude-0/s/442496415335/scratchpad"
P="engine/engine_params/oracle_pins.json"
old=json.loads(subprocess.run(["git","show","1257f0a9c:"+P],cwd=S+"/pa",capture_output=True,text=True).stdout); a=json.load(open(S+"/pa/"+P)); b=json.load(open(S+"/pb/"+P))
def flat(x,p=""):
    if isinstance(x,dict):
        for k,v in x.items(): yield from flat(v,f"{p}.{k}" if p else k)
    elif isinstance(x,list): yield p,json.dumps(x)
    else: yield p,x
O,A,B=[dict(flat(z)) for z in(old,a,b)]
import collections
c=collections.Counter(); wave=collections.Counter()
for k in set(O)|set(A):
    g=".".join(k.split(".")[:4]) if k.startswith(("slice","surface")) else k.split(".")[0]+"."+k.split("/")[-1]
    if O.get(k)!=A.get(k): c[g]+=1
    if B.get(k)!=A.get(k): wave[g]+=1
print("fields",len(O),"stored != frozen",sum(c.values()),"before != frozen",sum(wave.values()))
for g in sorted(set(c)|set(wave)): print("  ",g,"stored!=now",c[g],"moved by the wave",wave[g])
