"""give_probe.py -- after the King draws up an accord, is handing it over on any list he can be shown? Seed 0, season 1, second opening.
PYTHONHASHSEED=0 python audit_data/harness/give_probe.py"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simlib import *  # noqa: F401,F403
from engine.season.harness import play_surface as PS
from engine.season.decision.sheet import offer, situation
from engine.season.decision.budget import Allowance
from engine.season.state.carriers import interior_of
from engine.season.state.ids import draw_factory
W = []; n = [0]
def rows_of(w, sheet, i):
    p = interior_of(w.persons[sheet.person_id], w.tick, w.fixtures.claim_decay()); v, al = sheet.view, Allowance.of(sheet.budget, w.fixtures)
    return p, situation(p, v, lambda: sheet.budget), offer(p, v, w.fixtures, resolvable_verbs(), draw_factory(w.world_seed, lambda: w.tick), i, al.reach, al.court)
class Done(Exception): pass
def pick(sheet):
    n[0] += 1; w = W[0]
    if n[0] == 1:
        for i, c in enumerate(sheet.candidates):
            o = c.operands
            if c.verb == "covenant" and o.get("form") == "accord" and o.get("to") == "p_npc_050" and o.get("via") == "off_king" and "sovereignty" in str(c.subject):
                return [i]
    papers = [r.id for r in w.records.values() if r.kind == "dispensation" and (r.subject_matter or {}).get("form") == "accord"]
    print("accord papers in the world:", papers, flush=True)
    p, s, off = rows_of(w, sheet, 0)
    print("questions put to him:", len(s.asked), "| rows on the list he is shown:", len(off.rows), "| give rows on a paper:", sum(1 for r in off.rows if r.candidate.verb == "give" and r.candidate.subject in papers))
    hits = [i for i, a in enumerate(s.asked) if any(x in papers for x in a.question.referents) or a.question.about in papers or (a.claim is not None and a.claim.subject in papers)]
    print("questions that name the paper: numbers", hits, flush=True)
    for i in hits[:8]:
        _, _, o2 = rows_of(w, sheet, i)
        g = [(r.candidate.verb, r.candidate.operands.get("to"), r.odds) for r in o2.rows if r.candidate.subject in papers and r.candidate.verb == "give"]
        print("  question", i, "gives", len(o2.rows), "rows; handing the paper over:", g[:12], flush=True)
    raise Done
try:
    PS.surface_trace(0, 1, ["p_npc_020"], pick=pick, on_build=W.append)
except Done:
    pass
