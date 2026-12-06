"""G10 horizon driver (scratch, not repo). One seed, one World, one SeasonDriver, up to MAX seasons.

mode inst : aperture.instrumented_season's OWN source (read with inspect at run time, so it is the
            current instrument), with only its season loop restructured so a hook runs after each
            season and the post-loop block can be evaluated at checkpoints. Per season: a JSON line.
            At checkpoints: aperture report (realm + spine), strife report with --strands block,
            chronicle (deepest consequence chain, consequence_chains min_depth 2/3), storybar summary.
mode plain: populated.run's composition line for line (SeasonDriver + probes.chooser), per-season
            hash/wall/cpu only -- the cross-process determinism arm.
usage: python run.py MODE SEED MAX_SEASONS OUTDIR CPU_CAP_S WALL_CAP_S
"""
import sys, os, time, json, inspect, textwrap, traceback, resource
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")

mode, seed, maxs, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cpu_cap, wall_cap = float(sys.argv[5]), float(sys.argv[6])
os.makedirs(outdir, exist_ok=True)
T0, C0 = time.time(), time.process_time()

from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import aperture as AP, populated as POP, strife as S, storybar as SB
from engine.season.harness import chronicle as CH, arc as ARC, governance_spine as GS, soak as SOAK
from engine.season.harness import probes as P
from engine.season.harness.strife_data import MOVES, SIGNATURES
from engine.season.data.verbs import VERB_TABLE
from engine.season.state.gate import PERSON_DIED

LOG = open(os.path.join(outdir, "seasons.jsonl"), "a")
META = open(os.path.join(outdir, "meta.txt"), "a")


def meta(*a):
    print(*a, file=META, flush=True)


meta(f"mode={mode} seed={seed} max={maxs} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')} pid={os.getpid()}")


class Stop(Exception):
    pass


tb = time.time()
_fx = os.environ.get("G10_FX")
if _fx:
    from engine.season.data.fixtures import REALM_FIXTURES
    _n, _v = _fx.split("=")
    w = build_realm(seed, fixtures=REALM_FIXTURES.sweep(_n, int(_v)))
    meta(f"FIXTURE SWEEP {_n}={int(_v)} on REALM_FIXTURES")
else:
    w = build_realm(seed)
meta(f"build {time.time()-tb:.1f}s persons={len(w.persons)} offices={len(w.offices)} log={len(w.log)}")


def holders(w):
    m = {}
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons:
            m.setdefault(t.object, []).append(t.subject)
    return {o: tuple(sorted(v)) for o, v in m.items()}


def stores_total(w):
    tot, grain_by = Counter(), Counter()
    for r in w.rungs.values():
        for k, v in (r.stores or {}).items():
            tot[k] += v
            if k == "grain":
                grain_by[r.kind] += v
    return dict(tot), dict(grain_by)


state = {"bounds": [len(w.log)], "n_log": len(w.log), "n_res": 0, "n_acts": len(list(w.acts)),
         "holders": holders(w), "alive": set(w.persons), "t": time.time(), "c": time.process_time(),
         "strife_seen": Counter(), "strife_act": Counter(), "strife_res": Counter(),
         "costs": [], "mixes": [], "office_holders_ever": {o: set(h) for o, h in holders(w).items()}}


def snap0(w):
    tot, grain_by = stores_total(w)
    try:
        c = POP.census(w)
        cen = {k2: c.get(k2) for k2 in ("persons", "cohorts", "cohort_weight", "eaters_short",
                                       "hunger_by_settlement", "uncontrolled_in_realm")}
    except Exception as ex:
        cen = {"census_error": repr(ex)}
    LOG.write(json.dumps({"season": 0, "build_hash": w.content_hash(), "persons": len(w.persons),
                          "seats_held": len(holders(w)), "offices": len(w.offices), "stores_total": tot,
                          "grain_by_kind": grain_by, "census": cen,
                          "tenures_live": dict(Counter(t.kind for t in w.tenures if t.live)),
                          "claims_total": sum(len(p.ledger) for p in w.persons.values())}, default=str) + "\n")
    LOG.flush()


def snapshot(w, d, k, so):
    now, cnow = time.time(), time.process_time()
    wall, cpu = now - state["t"], cnow - state["c"]
    new_ev = w.log[state["n_log"]:]
    kinds = Counter(e.kind for e in new_ev)
    new_res = d.resolved[state["n_res"]:]
    acts_all = list(w.acts)
    new_acts = acts_all[state["n_acts"]:]
    hnow = holders(w)
    hprev = state["holders"]
    changed = sorted(o for o in set(hnow) | set(hprev) if hnow.get(o) != hprev.get(o))
    vacant = sorted(o for o in w.offices if o not in hnow)
    for o, h in hnow.items():
        state["office_holders_ever"].setdefault(o, set()).update(h)
    removed = sorted(state["alive"] - set(w.persons))
    added = sorted(set(w.persons) - state["alive"])
    tot, grain_by = stores_total(w)
    tc = time.process_time()
    try:
        c = POP.census(w)
        cen = {k2: c.get(k2) for k2 in ("persons", "cohorts", "cohort_weight", "eaters_short",
                                       "hunger_by_settlement", "uncontrolled_in_realm",
                                       "unheld_for_want_of_a_head")}
        sm = c.get("settlement_motion")
        cen["settlement_motion"] = sm if isinstance(sm, (dict, list, str, int, float)) else str(sm)
    except Exception as ex:  # report, do not hide
        cen = {"census_error": repr(ex)}
    census_cpu = time.process_time() - tc
    rd = S.readers_for(w)
    for e in new_ev:
        S.count_event(e, rd, state["strife_seen"], state["strife_act"], state["strife_res"])
    tenure_live = Counter(t.kind for t in w.tenures if t.live)
    row = {"season": k, "wall_s": round(wall, 1), "cpu_s": round(cpu, 1),
           "hash": so.get("hash") if isinstance(so, dict) else None,
           "so_acts": so.get("acts") if isinstance(so, dict) else None,
           "events": len(new_ev), "log_len": len(w.log), "acts_store_len": len(acts_all),
           "resolved_len": len(d.resolved), "persons": len(w.persons),
           "removed": removed, "added": added, "deaths": kinds.get(PERSON_DIED, 0),
           "seats_held": len(hnow), "offices": len(w.offices), "vacant": vacant,
           "seat_changes": changed, "stores_total": tot, "grain_by_kind": grain_by,
           "census": cen, "census_cpu_s": round(census_cpu, 1), "tenures_live": dict(tenure_live),
           "fold_mix": dict(Counter(a.verb for a in new_res)),
           "attempt_mix": dict(Counter(a.verb for a in new_acts)),
           "kinds": dict(kinds), "claims_total": sum(len(p.ledger) for p in w.persons.values()),
           "rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024}
    LOG.write(json.dumps(row, default=str) + "\n")
    LOG.flush()
    state["costs"].append(cpu)
    state["mixes"].append(row["fold_mix"])
    state["n_log"], state["n_res"], state["n_acts"] = len(w.log), len(d.resolved), len(acts_all)
    state["holders"], state["alive"] = hnow, set(w.persons)
    state["bounds"].append(len(w.log))


def strife_and_chronicle(w, d, k):
    t = time.process_time()
    seen, act, residue = Counter(), Counter(), Counter()
    rd = S.readers_for(w)
    for e in w.log:
        S.count_event(e, rd, seen, act, residue)
    sig_codes = {g["code"] for g in SIGNATURES}
    rows = []
    for r in MOVES:
        st, n = S.grade(r, seen, act, r["code"] in sig_codes)
        rows.append((r, st, n, S.route(r)))
    m = {"seasons": k, "seeds": (seed,), "seen": seen, "act": act, "residue": residue, "rows": rows}
    try:
        m["strands"] = S.strands_block(w, seed)
    except Exception:
        m["strands"] = ["STRANDS ERROR", traceback.format_exc()]
    open(os.path.join(outdir, f"strife_{k}.txt"), "w").write(S.report(m))
    t1 = time.process_time()
    bounds = state["bounds"][:k]
    out = []
    try:
        consequence = ARC.consequence_acts(w, d.act_of)
        cut = frozenset(a for a in {a.id for a in d.act_of.values()} if a not in consequence)
        res = SB.read(w.log, d.act_of, bounds, cut)
        rows_c = res["executed"]
        chain = CH.deepest_chain(rows_c)
        out.append(f"chronicle seed={seed} seasons={k} acts={len(res['acts'])} depth={len(chain)} "
                   f"consequence_acts={len(consequence)} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
        out.append(CH.render(w.log, d.act_of, rows_c, w.persons, w.acts))
        if chain:
            out.append(CH.render_for(w, chain))
        for md in (2, 3, 4):
            out.append(CH.render_chains(seed, md, CH.consequence_chains(w, d.act_of, bounds, md)))
        allsum = SB.summarise(res["acts"].values())
        exsum = SB.summarise({**r, "cls": "cross" if r["cross"] else "none"} for r in rows_c.values())
        out.append(f"storybar ALL acts: {json.dumps(allsum)}")
        out.append(f"storybar CONSEQUENCE-executed acts (cls approximated cross/none): {json.dumps(exsum)}")
        persea = Counter((r["season"], r["depth"]) for r in res["acts"].values())
        out.append("all-acts depth by season: " + json.dumps({f"{s}:{dd}": n for (s, dd), n in sorted(persea.items())}))
    except Exception:
        out.append("CHRONICLE ERROR\n" + traceback.format_exc())
    open(os.path.join(outdir, f"chronicle_{k}.txt"), "w").write("\n".join(out))
    meta(f"ckpt {k}: strife {t1-t:.0f}s cpu, chronicle {time.process_time()-t1:.0f}s cpu")


def soak_grades(k):
    cost = SOAK.grade_cost(state["costs"], 2.0)
    mix = SOAK.grade_mix(state["mixes"], 0.2, 0.5)
    open(os.path.join(outdir, f"soak_{k}.txt"), "w").write(
        "soak grades on this run's per-season CPU costs and fold mixes (ceilings are G10's, stated: "
        "cost growth 2.0x, mix drift TV 0.2, top share 0.5)\n"
        f"cost: {json.dumps(cost)}\nmix: {json.dumps(mix)}\ncosts: {[round(c,1) for c in state['costs']]}\n")


# -------- aperture realm dict pieces, read on the BUILT world exactly as measure_world does --------
persons0 = sorted(w.persons)
held0 = AP.seats(w)
elig0 = AP.eligible(w)
depth0 = {oid: AP.seat_depth(w, oid) for offs in held0.values() for oid in offs}
posts0 = {oid: w.offices[oid].post for offs in held0.values() for oid in offs}
granted0 = {pid: sorted({a for t in w.persons[pid].tenures
                         if t.kind == "hold" and t.live and t.object in w.offices
                         for a in t.granted_acts}) for pid in held0}


def aperture_report(w, d, k, post):
    t = time.process_time()
    run = post(k)
    m = {"seed": seed, "seasons": k, "persons": persons0, "survivors": len(w.persons), "seats": held0,
         "depth": depth0, "posts": posts0, "granted": granted0, "eligible": elig0, **run,
         "engines": None, "engines_why": "not run in the G10 horizon driver",
         "settlement_motion": POP.settlement_motion(w),
         "control": {"acts": run["acts"],
                     "claim_sources": dict(Counter(c.source for p in w.persons.values() for c in p.ledger)),
                     "hash": run["hash"]}}
    t1 = time.process_time()
    spine = AP.measure_world(GS.build, seed, k)
    res = {"verbs": sorted(VERB_TABLE), "resolvable": sorted(resolvable_verbs()), "realm": m, "spine": spine}
    txt = "\n".join(AP.report(res))
    txt = ("NOTE (G10): the REALM CONTROL line below is SELF-REFERENTIAL in this driver (no second arm in-process);"
           " the control for this run is the cross-process plain arm's per-season hash.\n" + txt)
    open(os.path.join(outdir, f"aperture_{k}.txt"), "w").write(txt)
    meta(f"ckpt {k}: aperture post {t1-t:.0f}s cpu, spine {time.process_time()-t1:.0f}s cpu, realm hash {run['hash']}")


CKPT_SC = {2, 4, 6, 8, 10, 12, 14, 16}
CKPT_AP = {4, 8, 12, 16}


def over_cap():
    return (time.process_time() - C0) > cpu_cap or (time.time() - T0) > wall_cap


def hook(w, d, k, so, post):
    snapshot(w, d, k, so)
    stop = over_cap() or k >= maxs
    tag = k in CKPT_SC or stop
    if tag:
        for f, a in ((strife_and_chronicle, (w, d, k)), (soak_grades, (k,))):
            try:
                f(*a)
            except Exception:
                meta(f"CKPT ERROR {f.__name__} at {k}:\n" + traceback.format_exc())
    if k in CKPT_AP or stop:
        try:
            aperture_report(w, d, k, post)
        except Exception:
            meta(f"CKPT ERROR aperture at {k}:\n" + traceback.format_exc())
    state["t"], state["c"] = time.time(), time.process_time()   # checkpoint cost excluded from next season
    if stop:
        meta(f"STOP after season {k}: cpu {time.process_time()-C0:.0f}s wall {time.time()-T0:.0f}s "
             f"({'cap' if k < maxs else 'max reached'})")
        return True
    return False


if mode in ("inst", "lite"):
    snap0(w)
state["t"], state["c"] = time.time(), time.process_time()
if mode == "inst":
    src =textwrap.dedent(inspect.getsource(AP.instrumented_season))
    loop_old = ("    for _ in range(seasons):\n"
                "        marks.append((len(w.log), seats(w)))\n"
                "        d.season(watched_choose, question=None,\n"
                "                 contest_max_depth=fx.get(\"contest_max_depth\"))\n")
    assert src.count(loop_old) == 1, "instrument loop moved; refusing to guess"
    head, tail = src.split(loop_old)
    post_body = textwrap.indent(tail.strip("\n"), "    ")
    new = (head + "    def _post(seasons):\n" + post_body + "\n"
           "    for _i in range(seasons):\n"
           "        marks.append((len(w.log), seats(w)))\n"
           "        _so = d.season(watched_choose, question=None,\n"
           "                 contest_max_depth=fx.get(\"contest_max_depth\"))\n"
           "        if _G10_HOOK(w, d, _i + 1, _so, _post):\n"
           "            return None\n"
           "    return None\n")
    ns = dict(AP.__dict__)
    ns["_G10_HOOK"] = hook
    exec(compile(new, "<g10 instrumented_season>", "exec"), ns)
    ns["instrumented_season"](w, maxs)
elif mode == "lite":
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    for k in range(1, maxs + 1):
        so = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        snapshot(w, d, k, so)
        stop = over_cap() or k >= maxs
        if k in CKPT_SC or stop:
            for f, a in ((strife_and_chronicle, (w, d, k)), (soak_grades, (k,))):
                try:
                    f(*a)
                except Exception:
                    meta(f"CKPT ERROR {f.__name__} at {k}:\n" + traceback.format_exc())
        state["t"], state["c"] = time.time(), time.process_time()
        if stop:
            meta(f"STOP after season {k}: cpu {time.process_time()-C0:.0f}s wall {time.time()-T0:.0f}s "
                 f"({'cap' if k < maxs else 'max reached'})")
            break
elif mode == "plain":
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    for k in range(1, maxs + 1):
        t, c = time.time(), time.process_time()
        so = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        LOG.write(json.dumps({"season": k, "wall_s": round(time.time() - t, 1),
                              "cpu_s": round(time.process_time() - c, 1), "hash": so.get("hash"),
                              "chash": w.content_hash(), "log_len": len(w.log),
                              "persons": len(w.persons)}) + "\n")
        LOG.flush()
        if over_cap():
            meta(f"STOP after season {k} (cap)")
            break
meta(f"done cpu {time.process_time()-C0:.0f}s wall {time.time()-T0:.0f}s")
