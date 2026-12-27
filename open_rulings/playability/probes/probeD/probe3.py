# Per-deliberation counterfactuals on the shipped chooser (observer hook only; nothing steered).
import sys, math, dataclasses, types, json
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision import choose as CH
from engine.season.decision.options import project
from engine.season.data.verbs import align
from engine.season.data.pursuits import _AXES
from engine.season.state.ids import draw_factory

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 0
SEASONS = int(sys.argv[2]) if len(sys.argv) > 2 else 1
w = build_realm(SEED)
fx = w.fixtures
draw = draw_factory(w.world_seed, lambda: w.tick)
mean = Counter()
people = [p for p in w.persons.values() if p.pursuits]
for p in people:
    for k, v in p.pursuits.items(): mean[k] += float(v) / len(people)

C = Counter(); top1 = Counter(); top5 = Counter(); deciders = Counter(); verbs_top = Counter()
mags = {i: [] for i in range(6)}; nz = Counter(); ncands = []
repro_fail = 0
seen_parts = set(); partsnz = Counter(); partsmax = {}

def w_of(p):
    return project(p, fx.get("scar_weight_shift"), hold=fx.get("scar_hold"), mass=fx.get("scar_primary_mass"))

def raw(c, axw, alignf=align):
    s = sum(axw[a] * alignf(c.verb, a) for a in _AXES)
    ch = CH.chosen_values(c)
    if ch:
        s += sum(axw[a] * sum(CH.choice_lean(k, v, a) for k, v in ch) for a in _AXES)
    return s

class P:  # shallow person view with other pursuits
    def __init__(self, p, pursuits=None, scar=None):
        self._p = p; self._pu = pursuits; self._sc = scar
    def __getattr__(self, n):
        if n == "pursuits" and self._pu is not None: return self._pu
        if n == "scar" and self._sc is not None: return self._sc
        return getattr(self._p, n)

def watch(p, q, ranked, terms, sampled):
    global repro_fail
    C["delib"] += 1; ncands.append(len(ranked))
    if not ranked: return
    base = {id(c): CH.score_total(t) for c, t in zip(ranked, terms)}
    order = CH._sample_order(CH.score_order(ranked, base), lambda c: base[id(c)], p, fx, draw)
    if order[0] is not sampled[0]: repro_fail += 1
    b1 = sampled[0]; b5 = {id(c) for c in sampled[:5]}
    C["multi"] += len(ranked) > 1
    if len(ranked) <= 1: return
    deciders[CH.deciding_term(ranked, terms, b1, CH.own_temperature(p, fx))["decider"]] += 1
    verbs_top[b1.verb] += 1
    for c, t in zip(ranked, terms):
        nz["cands"] += 1
        for i in range(6):
            if t[i]: mags[i].append(abs(t[i]))

    def trial(name, scores):
        o = CH._sample_order(CH.score_order(ranked, scores), lambda c: scores[id(c)], p, fx, draw)
        top1[name] += o[0] is not b1
        top5[name] += {id(c) for c in o[:5]} != b5

    from engine.season.queries import person_q as PQ
    pmemo = {}
    def stance_under(fx2):
        memo = {}
        return {id(c): CH.score_total((t[0], CH.stance_term(p, c, fx2, memo) * CH.admission_weight(p, c, fx2)) + tuple(t[2:])) for c, t in zip(ranked, terms)}
    trial("control: recompute stance", stance_under(fx))
    for name in ("judged_gain", "told_valence_gain", "sentence_gain", "dues_valence", "heritage_gain"):
        trial("regard without " + name, stance_under(fx.sweep(name, 0.0)))
    trial("stance_gain 0 (weight 1)", stance_under(fx.sweep("stance_gain", 0.0)))
    trial("hostile_stance_gain off", stance_under(fx.sweep("hostile_stance_gain", None)))
    trial("stance_clamp off", stance_under(fx.sweep("stance_clamp", False)))
    # temper: draw at the realm temperature, no per-person factor
    so = CH.score_order(ranked, base)
    o = CH._sample_order(so, lambda c: base[id(c)], p, fx.sweep("temper_gain", 0.0), draw)
    top1["temper off (Focus)"] += o[0] is not b1; top5["temper off (Focus)"] += {id(c) for c in o[:5]} != b5
    memo = CH.deliberation_memo(p, fx)
    trial("refusal_memory 0", {id(c): CH.score_total(tuple(x / (CH.admission_weight(p, c, fx, memo) or 1.0) for x in t)) for c, t in zip(ranked, terms)})
    for c, t in zip(ranked, terms):
        if t[1] and c.subject:
            key = (p.id, c.subject)
            if key not in seen_parts:
                seen_parts.add(key)
                parts = PQ.regard_parts(p, CH.stance_referent(p, c, fx), fx)
                for nm, v in parts._asdict().items():
                    partsnz[nm] += bool(v); partsmax[nm] = max(partsmax.get(nm, 0.0), abs(v))
                partsnz["pairs"] += 1

real = chooser(w, verbs=resolvable_verbs(), watch=watch)
d = SeasonDriver(w)
for _ in range(SEASONS):
    d.season(real, question=None, contest_max_depth=fx.get("contest_max_depth"))

n = C["multi"]
print("seed", SEED, "seasons", SEASONS, "deliberations", C["delib"], "with >1 candidate", n, "repro_fail", repro_fail)
print("median candidates", sorted(ncands)[len(ncands)//2], "max", max(ncands))
print("deciding term:", deciders.most_common())
for i, nm in enumerate(CH.TERM_NAMES):
    m = sorted(mags[i])
    print(f"term {nm}: nonzero on {len(m)}/{nz['cands']} candidates; median |x| {m[len(m)//2] if m else 0:.2f} max {m[-1] if m else 0:.2f}")
print(f"{'variant':45s} top1 changed   top5-set changed")
for k in top5:
    print(f"{k:45s} {top1[k]:5d} {100*top1[k]/n:5.1f}%   {top5[k]:5d} {100*top5[k]/n:5.1f}%")
print("top verbs", verbs_top.most_common(12))
sc = [p for p in w.persons.values() if p.scar]
print("persons", len(w.persons), "cohorts", sum(p.weight > 1 for p in w.persons.values()), "with scar", len(sc), "max scar", max((max(p.scar.values()) for p in sc), default=0))
print("regard parts nonzero over (person,referent) pairs", dict(partsnz)); print("max |part|", partsmax)
