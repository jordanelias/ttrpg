import json,subprocess
S="/tmp/claude-0/s/442496415335/scratchpad"; P="engine/engine_params/oracle_pins.json"
old=json.loads(subprocess.run(["git","show","1257f0a9c:"+P],cwd="/home/user/ttrpg",capture_output=True,text=True).stdout); b=json.load(open(S+"/pb/"+P))
print("top keys",{k:(list(v)[:4] if isinstance(v,dict) else str(v)[:40]) for k,v in old.items()})
def seeds(d,blk,s): return (d.get(blk) or {}).get("seeds",{}).get(s,{})
for blk,sl,part in(("slice1",1,"-"),("slice2",2,"run"),("surface",2,"surface")):
    for s in "012":
        try: n=json.load(open(f"{S}/out/blk_{s}_{sl}_{part}.json"))
        except Exception as e: print(blk,s,"unread",e); continue
        o,q=seeds(old,blk,s),seeds(b,blk,s); row=[]
        for k in n:
            st=o.get(k)!=n[k]; mv=q.get(k)!=n[k]; bs=q.get(k)!=o.get(k)
            row.append(f"{k}: stored {'wrong' if st else 'right'} (before the wave {'wrong' if bs else 'right'}; wave {'moved' if mv else 'did not move'} it)")
        print(blk,s,*row,sep="\n    ")
for k in old:
    if k not in("slice1","slice2","surface"): print(k,"stored = before" if old[k]==b.get(k) else "already stale before the wave")
