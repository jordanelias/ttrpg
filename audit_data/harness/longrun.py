"""One seeded long run; writes a pickled digest per season into OUT.
    python longrun.py SEED SEASONS OUT [SCENARIO]
SCENARIO is a name in stresses.SCENARIOS (default none: the realm as built)."""
import os
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S  # noqa: E402


def main():
    seed, seasons, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    scen = sys.argv[4] if len(sys.argv) > 4 else None
    budget = float(os.environ.get("BUDGET_S", "1e9"))
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    run = S.Run(seed)
    hooks = None
    if scen:
        import stresses
        hooks = stresses.SCENARIOS[scen]()
        hooks.setup(run)
    S.save({"seed": seed, "scenario": scen, "build_s": run.build_s, "state": run.snapshot(), "names": run.names.names,
            "setup_note": getattr(hooks, "note", "") if hooks else ""}, f"{out}/s00.pkl")
    for k in range(1, seasons + 1):
        try:
            if hooks:
                hooks.before(run, k)
            dg = run.season()
            if hooks:
                dg["hook_notes"] = hooks.after(run, k, dg)
        except BaseException as e:  # noqa: BLE001
            tb = traceback.format_exc()
            print(f"SEASON {k} CRASHED: {e!r}\n{tb}", flush=True)
            S.save({"season": k, "error": repr(e), "traceback": tb}, f"{out}/crash.pkl")
            raise
        S.save(dg, f"{out}/s{k:02d}.pkl")
        st = dg["state"]
        print(f"season {k}: {dg['seconds']:.0f}s acts={dg['res']['acts']} events={dg['res']['events']} "
              f"deposits={dg['res']['deposits']} persons={len(st['persons'])} log={dg['log_len']} hash={dg['hash']}", flush=True)
        el = time.time() - t0
        if el + dg["seconds"] * 1.25 > budget and k < seasons:
            print(f"stopping at season {k}: budget {budget:.0f}s, elapsed {el:.0f}s", flush=True)
            break
    print(f"DONE elapsed {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
