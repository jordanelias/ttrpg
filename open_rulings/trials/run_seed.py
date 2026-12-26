"""Drive the current main for SEED, N seasons; save a digest per season, the pickled world, and process seconds."""
import os, sys, time, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S
seed, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)
t=time.process_time(); r = S.Run(seed); print("build", round(time.process_time()-t,1), flush=True)
S.save({"state": r.snapshot(), "names": r.names.names}, f"{out}/s00.pkl")
for k in range(1, n+1):
    t=time.process_time(); dg = r.season(); cpu=time.process_time()-t
    dg["cpu"]=cpu; S.save(dg, f"{out}/s{k:02d}.pkl")
    try:
        with open(f"{out}/w{k:02d}.pkl","wb") as f: pickle.dump(r.w, f, protocol=5)
        ok="pickled"
    except Exception as e: ok=f"nopickle {e!r}"[:200]
    print(f"season {k}: cpu={cpu:.0f}s acts={dg['res']['acts']} events={dg['res']['events']} log={dg['log_len']} ndelib={dg['ndelib']} offered={sum(dg['offered'].values())} hash={dg['hash']} {ok}", flush=True)
