"""G5 E1 -- planted preconditions on the authored realm, ONE season each, the shipped unrestricted chooser,
an observer `watch` (B09.13: copies, return ignored, moves no hash) recording every formed candidate of a strife-ladder
verb (rank, score, terms) and what was resolved. Usage: e1.py <arm> <seed>. Writes g5/e1_<arm>_<seed>.json. No repo edits."""
import sys, json, time, statistics as st
from collections import Counter, defaultdict
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.boot.chooser import chooser
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act, Claim
from engine.season.decision.choose import score_total
from engine.season.queries import world_q as Q
from engine.season.state import gate
from engine.season.harness import strife as S
from engine.season.harness.strife_data import MOVES
from engine.season.data.rosters import SEEN_PREDICATE
from engine.season.epistemic import Seen

arm, seed = sys.argv[1], int(sys.argv[2])
WATCH = {"recruit","form_unit","assign_troops","order_unit","marshal","convene","march","raze","seize","evade / defy",
         "sabotage","requisition","establish","found","move","migrate","give","surrender","release","forgive","arrest",
         "capture","fight","accept","challenge","declare","conspire","dispatch","succeed","pardon","determine","commit"}
t0 = time.time()
w = build_realm(seed)
d = SeasonDriver(w)
KING, VARF, HAFN, REST, KATE = "p_npc_020", "p_npc_052", "p_npc_050", "p_npc_003", "p_npc_089"
notes = []

def fold(*acts):
    w.step = Step.RESOLVE; w.frozen = False
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out); d.witness(mint_token(w, WriteClass.INTERIOR), list(out))
    return [e.kind for e in out]

def seat_with(pid, act):
    return next((t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object in w.offices
                 and act in t.granted_acts), None)

def plant_grievance():
    for who in (VARF, HAFN, REST):
        p = w.persons[who]
        p.stance = list(p.stance) + [(KING, -5, 5), ("fac_valorsmark", -5, 5)]
        # the engine's own occasion for war (test_cp_t09_declare::_wound): a firsthand claim of one of his own men wounded
        # by a member of the disliked faction, with the `seen.who` pairing
        own = Q.faction_of(w, who) if hasattr(Q, "faction_of") else None
        mates = [m for m in Q.members(w, own)] if own else []
        victim = next((m for m in mates if m != who), None)
        if victim:
            p.ledger += [Claim(f"c_g5w_{who}", who, victim, Q.WOUND_KIND, True, 0, "firsthand", 100, "own", 0, doer=KING),
                         Claim(f"c_g5s_{who}", who, victim, SEEN_PREDICATE, Seen(stratum="contested_physical", marks=(), who=KING),
                               0, "firsthand", 100, "own", 0)]
    notes.append(f"grievance: stance (King,-5,5)+(fac_valorsmark,-5,5) and a wound-by-King claim planted on {VARF},{HAFN},{REST}")

def plant_vacancy():
    w.step = Step.RESOLVE; w.frozen = False
    out = fold(Act(id="g5_rel_king", actor=KING, verb="release", payload={"subject": "off_king"}))
    out2 = fold(Act(id="g5_rel_duke", actor=KING, verb="release", payload={"subject": "off_duke_valorsmark"}))
    notes.append(f"vacancy: King released off_king -> {out}; off_duke_valorsmark -> {out2}")

def plant_war(declarer, seat_act="dispatch", target="fac_valorsmark"):
    seat = seat_with(declarer, seat_act)
    out = fold(Act(id=f"g5_decl_{declarer}", actor=declarer, verb="declare", payload={"subject": target}, via=seat))
    own = gate.seat_faction(w, seat) if seat else None
    notes.append(f"war: {declarer} via {seat} ({own}) declares on {target} -> {out}; at_war={Q.at_war(w, own, target) if own else None}")

def unwithhold():
    w.fixtures = w.fixtures.sweep("withheld_verbs", ("destroy_record",))
    notes.append("unwithheld: withheld_verbs=('destroy_record',) (army verbs, marshal, surrender formable)")

if arm == "grievance": plant_grievance()
elif arm == "vacancy": plant_vacancy()
elif arm == "war": plant_war(VARF)
elif arm == "foreign": plant_war(KATE)
elif arm == "unwithheld": unwithhold()
elif arm == "all": plant_grievance(); plant_war(VARF); plant_war(KATE); unwithhold()
elif arm in ("proxy195", "proxyonly"):
    # PROXY, labelled: H-195's absent `holder` operand stood in by WORLD TRUTH (not the person's own held_by claim, which
    # the real carrier would read): a Rung subject's stance term reads regard toward the rung's holding faction and its
    # holder person, signed by the row. In-process monkeypatch of decision/choose.py::_stance_arm; nothing in the repo changes.
    if arm == "proxy195": plant_grievance(); plant_war(VARF); unwithhold()
    import engine.season.decision.choose as CH
    from engine.season.queries.person_q import regard as _regard
    from engine.season.data.verbs import VERB_TABLE as _VT
    _orig = CH._stance_arm
    def _arm195(p, c, fx, memo):
        sub = c.subject or ""
        if sub in w.rungs and w.rungs[sub].kind not in ("person",) and sub not in w.persons:
            fac = Q.holder_faction_of(w, sub); hf = Q.hold_force(w, sub)
            r = (_regard(p, fac, fx) if fac else 0.0) + (_regard(p, hf.subject, fx) if hf is not None and hf.subject in w.persons else 0.0)
            row = _VT.get(c.verb)
            return (row.regard_sign * r) if row is not None else r
        return _orig(p, c, fx, memo)
    CH._stance_arm = _arm195
    notes.append("PROXY H-195: Rung-subject stance = regard(holder faction)+regard(holder person), world truth, x regard_sign")
elif arm != "control": raise SystemExit("arm?")

rec = defaultdict(lambda: {"formed": 0, "delibs": 0, "actors": set(), "ranks": [], "scores": [], "top": 0, "terms": [0.0]*6, "subj": Counter()})
tops = []
FOCUS = {KING, VARF, HAFN, REST, KATE}
dump = []
def watch(p, q, ranked, terms, sampled):
    if not ranked: return
    top = score_total(terms[0]); tops.append(top)
    if p.id in FOCUS:
        pos = {v: next((i for i, c in enumerate(ranked) if c.verb == v), None) for v in ("march","declare","raze","conspire","fight","arrest","capture","seize","recruit","surrender","succeed","establish")}
        dump.append({"p": p.id, "tick": w.tick, "src": getattr(q, "source", None), "n": len(ranked),
                     "top6": [(c.verb, str(c.subject)[:20], round(score_total(t), 2), [round(x, 2) for x in t[:6]]) for c, t in list(zip(ranked, terms))[:6]],
                     "chosen": (sampled[0].verb, str(sampled[0].subject)[:20]) if sampled else None,
                     "pos": {k: v for k, v in pos.items() if v is not None},
                     "scores": {k: round(score_total(terms[v]), 3) for k, v in pos.items() if v is not None}})
    seen = set()
    for i, (c, t) in enumerate(zip(ranked, terms)):
        if c.verb not in WATCH: continue
        r = rec[c.verb]; r["formed"] += 1; r["actors"].add(p.id); r["ranks"].append(i / len(ranked)); r["scores"].append(score_total(t))
        r["terms"] = [a + b for a, b in zip(r["terms"], t[:6])]; r["subj"][str(c.subject)[:24]] += 1
        if c.verb not in seen: r["delibs"] += 1; seen.add(c.verb)
    if sampled and sampled[0].verb in WATCH: rec[sampled[0].verb]["top"] += 1

ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
n0, a0 = len(w.log), len(d.resolved)
for _ in range(int(sys.argv[3]) if len(sys.argv) > 3 else 1):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
new = w.log[n0:]
res = Counter(a.verb for a in d.resolved[a0:])
kinds = Counter(e.kind for e in new)
rd = S.readers_for(w)
codes = Counter()
for e in new:
    for code, side in S.classify(e, rd): codes[f"{code}{'-'+side if side else ''}"] += 1
strife_kinds = sorted({k for r in MOVES for k in r.get("kinds", [])} | {"person.captured","place.surrendered","war.declared","plot.laid","order.marshaled","army.recruited","army.formed","army.assigned"})
out = {"arm": arm, "seed": seed, "secs": round(time.time() - t0), "notes": notes, "events": len(new), "acts": sum(res.values()),
       "median_top": st.median(tops) if tops else None, "delibs": len(tops),
       "resolved_watch": {v: n for v, n in res.most_common() if v in WATCH},
       "strife_kinds": {k: kinds[k] for k in strife_kinds if kinds[k]},
       "refusals": {k: n for k, n in kinds.items() if (k.endswith(".refused") or k.endswith(".unauthorized")) and k.split(".")[0] in {v.split()[0] for v in WATCH} | {"kill","travel","plot","compliance"}},
       "signature_codes": dict(codes),
       "focus": dump, "formed": {v: {"formed": r["formed"], "delibs": r["delibs"], "actors": len(r["actors"]),
                      "med_rank": round(st.median(r["ranks"]), 2), "max_score": round(max(r["scores"]), 3),
                      "med_score": round(st.median(r["scores"]), 3), "top": r["top"],
                      "mean_terms": [round(x / r["formed"], 3) for x in r["terms"]], "subj": r["subj"].most_common(3)}
                  for v, r in sorted(rec.items())}}
json.dump(out, open(f"/tmp/claude-0/s/820534643000/scratchpad/g5/e1_{arm}_{seed}.json", "w"), indent=1, default=str)
print(json.dumps({k: out[k] for k in ("arm", "secs", "notes", "acts", "resolved_watch", "strife_kinds", "signature_codes")}, default=str))
