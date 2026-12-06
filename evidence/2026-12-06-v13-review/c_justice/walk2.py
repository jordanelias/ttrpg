"""C-JUSTICE walk, part 2: PLANT PAST the accusation (labelled), then walk trial -> verdict -> sentence -> pardon ->
memory -> record. World as walk.py (crime world vs honest-record control). Read-only scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W
import a_custody as A
from collections import Counter
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import WriteClass, Step
from engine.season.state.carriers import Act

RECS = []
_base_fold = SeasonDriver._fold
def _rec_fold(self, w, token, a, resolution=None):
    if a.verb == "determine" and resolution is not None and getattr(resolution, "degree", None) != "Declared":
        RECS.append((a.id, getattr(resolution, "degree", None), getattr(resolution, "result", None)))
    return _base_fold(self, w, token, a, resolution)
SeasonDriver._fold = _rec_fold

def fold(w, d, a):
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    out2 = d.encounter(mint_token(w, WriteClass.ACTS), out, w.fixtures.get("contest_max_depth"))
    w.log.extend(out2)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), list(out) + list(out2))
    return [e.kind for e in out] + [e.kind for e in out2]

def open_case(w, d, judge, seat, accused, key="oc"):
    A.PIN["on"] = True
    return fold(w, d, Act(id=key, actor=judge, verb="open_case", via=seat, payload={"subject": accused}))

def chain_back(w, ev, depth=8):
    by_id = {e.id: e for e in w.log}
    acts = {a.id: a for a in w.acts}
    out, frontier = [], list(ev.causes or ())
    seen = set()
    while frontier and len(out) < 40:
        c = frontier.pop(0)
        if c in seen: continue
        seen.add(c)
        if c in by_id:
            e = by_id[c]; out.append(("event", e.kind)); frontier += list(e.causes or ())
        elif c in acts:
            a = acts[c]; out.append(("act", a.verb, a.actor, (a.payload or {}).get("subject")))
        else:
            out.append(("?", c))
    return out

if __name__ == "__main__":
    print("=== P0 the planted step: the Duke (witness + judge) opens a case on the forger (hand-built, PROXY for the accusation)")
    w, d, _ = W.base(True)
    k = open_case(w, d, W.DUKE, "off_duke", W.CLERK)
    print("  open_case ->", k, "| docket:", [(it["matter"], it.get("case"), it.get("petition")) for it in w.docket])
    ev = next(e for e in w.log if e.kind == "case.opened")
    print("  case.opened chain back:", chain_back(w, ev))
    case = w.docket[0].get("case")
    print("  case file stages:", w.records[case].stages if case in w.records else None)
    print("  who holds a case.opened claim:", sorted(p for p, pp in w.persons.items() if any(c.predicate == 'case.opened' for c in pp.ledger)))

    print("\n=== P1 TRIAL at each PINNED band on the forger (judge = the Duke via off_duke)")
    for band in ("Failure", "Partial", "Success", "Overwhelming"):
        w, d, _ = W.base(True)
        open_case(w, d, W.DUKE, "off_duke", W.CLERK)
        k = W.fold_at(w, d, band, Act(id="dt", actor=W.DUKE, verb="determine", via="off_duke", payload={"subject": W.CLERK}))
        print(f"  {band:12} -> {k} | clerk edges {W.edges(w, W.CLERK)} | docket {[it['matter'] for it in w.docket if it.get('matter')]}")

    print("\n=== P2 PROVED OR DISPROVED? determine DRAWN (as shipped), 60 fresh worlds per arm, same act ids per arm")
    arms = [("G-forger  (crime; accused = forger; judge = witness Duke)", True, W.CLERK, W.DUKE, "off_duke"),
            ("G-innocent(crime; accused = copyist witness; judge = Duke)", True, W.COPYIST, W.DUKE, "off_duke"),
            ("I-control (no crime; accused = clerk; judge = Duke)", False, W.CLERK, W.DUKE, "off_duke"),
            ("K-forger  (crime; accused = forger; judge = King, knows nothing)", True, W.CLERK, W.KING, "off_king")]
    for label, crime, accused, judge, seat in arms:
        c = Counter(); rec0 = None
        for i in range(60):
            RECS.clear()
            w, d, _ = W.base(crime)
            ko = open_case(w, d, judge, seat, accused, key=f"oc{i}")
            if "case.opened" not in ko:
                c[("open_case", tuple(ko))] += 1; continue
            A.PIN["on"] = False
            k = fold(w, d, Act(id=f"dt{i}", actor=judge, verb="determine", via=seat, payload={"subject": accused}))
            A.PIN["on"] = True
            c[tuple(x for x in k if x in ("matter.determined", "matter.undetermined", "determine.refused"))] += 1
            if rec0 is None and RECS:
                r = RECS[0][2] if isinstance(RECS[0][2], dict) else {}
                rec0 = {kk: r.get(kk) for kk in ("pool", "ob", "levels", "leverage", "proofs", "terms", "net") if kk in r}
        print(f"  {label}: {dict(c)}")
        print(f"      first roll record: {rec0}")
