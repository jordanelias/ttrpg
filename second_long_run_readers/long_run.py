"""SECOND LONG RUN reader (the first run's reader, with meetings and written pieces counted): `harness/soak.py` unchanged, plus one read-only snapshot of the world after each season.

usage: PYTHONHASHSEED=0 python3.11 long_run.py --repo DIR --who all|crowd --seed S --seasons N --out DIR

`--who crowd` is the control decision B7 names (only the town crowds choose), built here the way the B trial built it
(`open_rulings/trials/b_land_food_riots/scripts/land.py`): named people are asked nothing and choose nothing.
The snapshot writes nothing to the world. The check is that the season hashes equal a plain `soak` run's.
"""
import argparse, json, sys, time
from collections import Counter
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True)
ap.add_argument("--who", choices=("all", "crowd"), required=True)
ap.add_argument("--seed", type=int, required=True)
ap.add_argument("--seasons", type=int, required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
sys.path.insert(0, a.repo)

from engine.season.harness import soak
from engine.season.data.days import MET, LETTERS
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
from engine.season.state.gate import is_plot
from engine.season.data.fixtures import SITE_YIELD
from engine.season.trace_log import TRACE

world_dir = Path(a.out).resolve() / f"seed{a.seed}_first"
seen = {"log": 0, "records": set(), "acts": 0}


def towns_of(w):
    return sorted(r.id for r in w.rungs.values() if r.kind == Q.HUNGER_KIND)


def snapshot(w, wall):
    new = list(w.log[seen["log"]:]); seen["log"] = len(w.log)
    named = {p.id: p.name for p in w.persons.values() if not p.is_cohort}
    crowds = [p for p in w.persons.values() if p.is_cohort]
    draw = Q.subsistence_draw(w)
    towns = towns_of(w)
    bands = {t: Q.hunger(w, t, draw)[0] for t in towns}
    lived = Counter(Q.settlement_at(w, home) for pid, home in Q.residence_of(w).items() if pid in w.persons)
    ratio = dict(Q.labour_ratios(w))
    cond = {}
    for s in w.sites.values():
        if SITE_YIELD.get(s.kind):
            cond.setdefault(s.kind, []).append((s.condition, ratio.get(s.rung, 0) >= 1))
    plots = []
    for pid, prop in w.propositions.items():
        if is_plot(prop):
            live = [p.id for p in w.persons.values()
                    if any(t.kind == "commit" and t.live and t.object == pid for t in p.tenures)]
            if live:
                plots.append(pid)
    new_records = Counter()
    for rid, rec in w.records.items():
        if rid not in seen["records"]:
            seen["records"].add(rid)
            sm = rec.subject_matter if isinstance(rec.subject_matter, dict) else {}
            new_records[f"{rec.kind}/{sm.get('form')}" if hasattr(rec, "kind") else str(sm.get("form"))] += 1
    refusals = []
    for e in new:
        if e.kind.endswith((".refused", ".ignored", ".declined", ".unauthorized", ".failed", ".resisted")):
            refusals.append({"id": e.id, "kind": e.kind,
                             "observed": [(o.subject, o.predicate, str(o.value)) for o in (e.observed or ())]})
    # a meeting: a scene with an act whose form is still `met` when the season ends (the driver takes the form off one that was turned away)
    acts = list(w.acts); fresh = acts[seen["acts"]:]; seen["acts"] = len(acts)
    meetings = {x.scene for x in fresh if x.form == MET}
    row = {
        "meetings": len(meetings), "meetings_by_named": len({x.scene for x in fresh if x.form == MET and x.actor in named}),
        "written": sum(1 for x in fresh if x.form in LETTERS),
        "tick": w.tick, "wall_s": wall,
        "heads": sum(p.weight for p in crowds), "crowds": len(crowds),
        "named": named, "persons": len(w.persons),
        "towns": towns, "bands": bands, "empty_of_residents": [t for t in towns if not lived.get(t)],
        "cond": {k: {"all_mean": sum(c for c, _ in v) / len(v), "n": len(v),
                     "full_n": sum(1 for _, f in v if f),
                     "full_mean": (sum(c for c, f in v if f) / sum(1 for _, f in v if f)) if any(f for _, f in v) else None}
                 for k, v in cond.items()},
        "offices": len(w.offices), "vacant": sorted(o for o in w.offices if Q.hold_force(w, o) is None),
        "troubles": [list(t) for t in Q.troubles(w)],
        "endings_reached": [e.ending for e in Q.endings_reached(w, w.tick - 1)],
        "endings_near": [(e.ending, [(f, len(p)) for f, p in e.places], list(e.troubles)) for e in Q.endings_near(w)],
        "plots_live": sorted(plots),
        "new_records": dict(new_records),
        "events": dict(Counter(e.kind for e in new)),
        "hunger_began": [(e.observed[0].subject, e.observed[1].value) for e in new if e.kind == "hunger.began"],
        "hunger_ended": [e.observed[0].subject for e in new if e.kind == "hunger.ended"],
        "ledger": {p.id: len(p.ledger) for p in w.persons.values()},
        "refusals": refusals,
    }
    with open(world_dir / "reader.jsonl", "a") as f:
        f.write(json.dumps(row, default=str) + "\n")
    majors = [t for t in row["troubles"] if t[7]]
    print(f"[{a.who} seed{a.seed}] season {w.tick}: wall={wall:.0f}s heads={row['heads']} named={len(named)} "
          f"hungry={sum(1 for b in bands.values() if b == 'starving')}/{len(towns)} vacant={len(row['vacant'])} "
          f"major_open={sum(1 for t in majors if t[5] is None)} major_closed={sum(1 for t in majors if t[5] is not None)} "
          f"plots={len(plots)} endings={row['endings_reached']} mem_max={max(row['ledger'].values())}", flush=True)


orig_season = SeasonDriver.season
state = {"first": True}


def season(self, *args, **kw):
    if state["first"]:
        state["first"] = False
        mark_rows, mark_gaps = len(TRACE.rows), len(TRACE.gaps)
        snapshot(self.w, 0.0)
        del TRACE.rows[mark_rows:]; del TRACE.gaps[mark_gaps:]
    t0 = time.time()
    out = orig_season(self, *args, **kw)
    wall = time.time() - t0
    mark_rows, mark_gaps = len(TRACE.rows), len(TRACE.gaps)
    snapshot(self.w, wall)
    del TRACE.rows[mark_rows:]; del TRACE.gaps[mark_gaps:]
    return out


SeasonDriver.season = season

if a.who == "crowd":
    def barrier(self):
        ws = self.w
        flows = Q.flows_in(ws) if ws.fixtures.get("stamp_flow_within") else None
        Q.practice_index(ws); Q.keep_strife(ws)
        extra = () if flows is None else (flows,)
        return {p.id: (Q.questions_for(ws, p, self._deliberated_at.get(p.id), *extra) if p.is_cohort else [])
                for p in ws.persons.values()}
    SeasonDriver._questions_at_barrier = barrier
    make = soak.P.chooser

    def crowd_chooser(w, *args, **kw):
        inner = make(w, *args, **kw)

        def ch(p, v, s, b):
            return inner(p, v, s, b) if p.is_cohort else []
        ch.answer = inner.answer
        return ch
    soak.P.chooser = crowd_chooser

sys.exit(soak.main(["--seed", str(a.seed), "--arm", "first", "--batches", str(a.seasons), "--seasons-per-batch", "1",
                    "--season-wall-ceiling", "36000", "--out", a.out]))
