"""G1 probe D -- forgive (EXECUTES + why it is never chosen: its score parts), punishment -> resentment
(arrest/determine then WITNESS: what the punished man comes to hold), interrogate's confession deposit,
the case file and destroy_record, a determine disposing `ban` and what the ban bars. Hand-built (tiny_world). Scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A
import b_forms as B
from engine.season.data.matrix import WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.loop import resolve as R
from engine.season.seam import Resolution
from engine.season.state.carriers import Question
from engine.season.decision import assemble, opening_set
from engine.season.decision.choose import score_terms, deliberation_memo, score_total, stance_term

def fold_at(w, d, band, a):
    out = R._fold(d, w, mint_token(w, WriteClass.ACTS), a, Resolution(band, {}))
    w.log.extend(out)
    return out

def witness(w, d, events):
    return d.witness(mint_token(w, WriteClass.INTERIOR), list(events))

def stance_rows(w, who):
    return list(w.persons[who].stance)

def claims_of(w, who, needle):
    return [(c.subject, c.predicate, c.value) for c in w.persons[who].ledger if needle in str(c.predicate)]

if __name__ == "__main__":
    print("=== D1 forgive EXECUTES: the clerk holds -1 toward the copyist; forgive removes it; N: nothing held -> refused")
    w, d = A.world()
    w.persons["p_mid"].stance = [("p_low", -1.0, 1.0), ("p_king", 0.5, 1.0)]
    print("  forgive ->", A.fold(w, d, A.act("f1", "forgive", "p_mid", None, subject="p_low")), "stance after:", stance_rows(w, "p_mid"))
    print("  N forgive again ->", A.fold(w, d, A.act("f2", "forgive", "p_mid", None, subject="p_low")))
    print("\n=== D2 why forgive is never chosen: score parts of every Candidate the clerk forms on a question about the copyist")
    for grudge in (0.0, -1.0, -4.0):
        w, d = A.world()
        p = w.persons["p_mid"]
        if grudge:
            p.stance = [("p_low", grudge, 1.0)]
        q = Question("q:g1", "claim_landed", ("p_low",), None)
        cands = opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
        memo = deliberation_memo(p, w.fixtures)
        rows = []
        for c in cands:
            t = score_terms(p, c, w.fixtures, memo, None, q)
            rows.append((round(score_total(t), 3), c.verb, round(stance_term(p, c, w.fixtures, memo, q), 3)))
        rows.sort(reverse=True)
        fz = [r for r in rows if r[1] == "forgive"]
        print(f"  grudge {grudge:5}: {len(rows)} candidates; forgive {fz}; rank of forgive {[i for i, r in enumerate(rows) if r[1]=='forgive']}; top 4 {rows[:4]}")

    print("\n=== D3 punishment -> resentment: arrest, then WITNESS; what do the Duke / clerk hold afterwards?")
    w, d = A.world()
    A.warrant(w, d, A.DUKE)
    before = stance_rows(w, A.DUKE)
    ev = fold_at(w, d, "Success", A.act("a1", "arrest", A.WATCHMAN, "off_watch", subject=A.DUKE))
    print("  arrest ->", [e.kind for e in ev], "observers deposited:", witness(w, d, ev))
    print("  Duke stance before/after:", before, "->", stance_rows(w, A.DUKE))
    print("  Duke's arrest claims:", claims_of(w, A.DUKE, "arrest"), "| King's:", claims_of(w, A.KING, "arrest"), "| clerk's:", claims_of(w, A.CLERK, "arrest"))
    print("  determine on the clerk (Success) then WITNESS:")
    w, d = A.world()
    A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.CLERK))
    ev = fold_at(w, d, "Success", A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK))
    print("   ", [e.kind for e in ev], "deposits:", witness(w, d, ev), "| clerk stance:", stance_rows(w, A.CLERK),
          "| clerk claims about determine:", claims_of(w, A.CLERK, "determined")[:3])

    print("\n=== D4 interrogate's confession, then WITNESS: who holds it?")
    w, d = A.held_world(); B.charge(w)
    ev = fold_at(w, d, "Success", A.act("iq", "interrogate", A.KING, "off_king", subject=A.DUKE))
    print("  interrogate ->", [e.kind for e in ev], "deposits:", witness(w, d, ev))
    for who in (A.KING, A.DUKE, A.CLERK, A.WATCHMAN):
        print(f"   {who} confession claims: {claims_of(w, who, 'confession')}")
    print("  N: interrogate a free man (no detain) ->", end=" ")
    w2, d2 = A.free_world(); B.charge(w2)
    print([e.kind for e in fold_at(w2, d2, "Success", A.act("iq2", "interrogate", A.KING, "off_king", subject=A.DUKE))])
    print("  N: interrogate a held man with no charge docketed ->", end=" ")
    w3, d3 = A.held_world()
    print([e.kind for e in fold_at(w3, d3, "Success", A.act("iq3", "interrogate", A.KING, "off_king", subject=A.DUKE))])
    print("  (H-313) interrogate by the WATCHMAN's seat (no determine) ->", end=" ")
    w4, d4 = A.held_world(); B.charge(w4)
    print(A.fold(w4, d4, A.act("iq4", "interrogate", A.WATCHMAN, "off_watch", subject=A.DUKE)))
    print("  (H-313) interrogate by the DUKE's seat (custody is the King's) ->", end=" ")
    w5, d5 = A.held_world(); B.charge(w5)
    w5.persons[A.CLERK]  # noop
    from engine.season.state.carriers import Tenure
    # a second determine-seat holder, not the custodian: the Dicastery (determine, no rung) held by the copyist
    w5.add_tenure(Tenure("t_dic", "p_low", "off_dicastery", "hold", since=0))
    print([e.kind for e in fold_at(w5, d5, "Success", A.act("iq5", "interrogate", "p_low", "off_dicastery", subject=A.DUKE))])

    print("\n=== D5 the case file: open_case, destroy the case file, then determine")
    w, d = A.world()
    A.fold(w, d, A.act("oc", "open_case", A.KING, "off_king", subject=A.CLERK))
    case = w.docket[0].get("case")
    print("  case file:", case, w.records[case].kind if case in w.records else None, "holder:",
          [t.subject for t in w.tenures if t.kind == "hold" and t.object == case and t.live])
    print("  destroy_record(case file) by the King ->", A.fold(w, d, A.act("dr", "destroy_record", A.KING, None, subject=case)),
          "| record still exists:", case in w.records and getattr(w.records[case], "exists", True), "| docket:", [it["matter"] for it in w.docket])
    print("  determine after (PINNED Success) ->", [e.kind for e in fold_at(w, d, "Success", A.act("dt", "determine", A.KING, "off_king", subject=A.CLERK))])
