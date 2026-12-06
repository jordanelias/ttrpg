"""G9 main run: realm seed S, N seasons, shipped chooser; records budget/triage, framing (stamped occasions
vs chosen), the interface handed to four seats, null scenes, chain depth, consequence chains; then a
nobody-acts control arm on a second build of the same seed. Read-only on the repo."""
import sys, time, json, os
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.harness.play_surface import dispatching_chooser
from engine.season.decision.sheet import situation, offer
from engine.season.harness import storybar as SB
from engine.season.harness import arc as ARC
from engine.season.harness import chronicle as CH
from engine.season.state.ids import draw_factory

seed = int(sys.argv[1]); n = int(sys.argv[2]); out = sys.argv[3]
t0 = time.time()
w = build_realm(seed, None); d = SeasonDriver(w)
fx = w.fixtures

# ---- seats for the interface reading
def holder(oid):
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object == oid:
            return t.subject
king = holder("off_king")
cohorts = [p.id for p in w.persons.values() if getattr(p, "is_cohort", False)]
settle = next((c for c in cohorts if c.startswith("cohort_set")), None)
guard = next((c for c in cohorts if c.startswith("cohort_guard")), None)
plain = next((p.id for p in w.persons.values() if not getattr(p, "is_cohort", False)
              and not any(t.kind == "hold" and t.live and t.object in w.offices for t in p.tenures)), None)
seats = {"king": king, "duchess": holder("off_duchess_hafenmark"), "settlement": settle, "guard": guard, "unseated": plain}
DRAW = draw_factory(w.world_seed, lambda: w.tick)
print("seats", seats, flush=True)

rec = []          # one row per watched ranking
def watch(p, q, ranked, terms, sampled):
    stamped = {r: c for r, c in (q.classes or ())} if q is not None else {}
    plainr = set(q.referents or ()) if q is not None else set()
    def where(c):
        ids = [c.subject] + [v for v in (c.operands or {}).values() if isinstance(v, str)]
        st = [stamped[i] for i in ids if i in stamped]
        if st:
            return "stamped:" + st[0]
        if any(i in plainr for i in ids):
            return "plain"
        return "other"
    cls = Counter(where(c) for c in ranked)
    ch = sampled[0] if sampled else None
    rec.append(dict(t=w.tick, lap=d.lap, p=p.id, src=q.source if q else None, mand=bool(getattr(q, "mandatory", False)),
                    n=len(ranked), n_stamped=len(stamped), stamped_classes=dict(Counter(stamped.values())),
                    n_plain=len(plainr), cand_where=dict(cls),
                    chosen=(ch.verb, ch.subject, where(ch)) if ch else None,
                    top_score=(round(sum(terms[0]), 4) if terms else None),
                    chosen_rank=(next((i for i, c in enumerate(ranked) if c is ch), None) if ch else None)))

base_ch = chooser(w, verbs=resolvable_verbs(), watch=watch)

iface = []        # what each seat is handed
def mk_cb(tag):
    def cb(p, v, s, ask_budget, auto):
        try:
            si = situation(p, v, ask_budget)
            of = offer(p, v, fx, resolvable_verbs(), DRAW)
            iface.append(dict(seat=tag, pid=p.id, t=w.tick, lap=d.lap, budget=si.budget, body=si.body,
                              holdings=len(si.holdings),
                              asked=[(a.question.source, len(a.question.referents), len(a.question.classes),
                                      bool(a.question.mandatory)) for a in si.asked],
                              n_rows=len(of.rows), n_withheld=len(of.withheld),
                              rows=[(r.candidate.verb, r.candidate.subject, r.occasion is not None,
                                     [round(x, 3) for x in r.terms], None if r.odds is None else round(r.odds, 3), r.cost)
                                    for r in of.rows[:8]],
                              verbs=sorted(Counter(r.candidate.verb for r in of.rows).items(), key=lambda x: -x[1])[:15]))
        except Exception as ex:  # an interface read that fails is itself a finding; never alter play
            iface.append(dict(seat=tag, pid=p.id, t=w.tick, err=repr(ex)[:300]))
        return auto(p, v, s, ask_budget)
    return cb
overrides = {pid: mk_cb(tag) for tag, pid in seats.items() if pid}
disp = dispatching_chooser(base_ch, overrides)

bud = []          # one row per choose call: remaining budget, scenes returned
def ch(p, v, s, ask_budget):
    b = ask_budget()
    res = disp(p, v, s, ask_budget)
    bud.append(dict(t=w.tick, lap=d.lap, p=p.id, b=b, q=v.question is not None, ret=len(res)))
    return res

print("built", round(time.time() - t0, 1), flush=True)
summ, spent, bounds = [], [], []
for s in range(n):
    bounds.append(len(w.log))
    r = d.season(ch, question=None, contest_max_depth=fx.get("contest_max_depth"))
    spent.append(dict(d._spent))
    summ.append(dict(acts=r["acts"], events=r["events"], hash=r["hash"], endings=[str(e) for e in r["endings"]],
                     near=[str(e) for e in r["near"]]))
    print("season", s, "t", round(time.time() - t0, 1), "acts", r["acts"], "events", r["events"], "hash", r["hash"],
          "endings", r["endings"], flush=True)

json.dump(dict(seats=seats, iface=iface, summ=summ), open(out, "w"), default=str)
print("done", round(time.time() - t0, 1), flush=True)
