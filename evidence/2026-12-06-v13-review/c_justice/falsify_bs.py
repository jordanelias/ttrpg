"""C-JUSTICE falsifier for BS-1/BS-1b/BS-2 (IN-MEMORY patch of VERB_TABLE rows; scratch, never written to the repo):
arm 0 shipped; arm 1 open_case referent_class -> Disputant (the duel's standing occasion, reused; beside-him filter kept);
arm 2 = arm 1 + regard_sign -1; arm 3 = arm 2 + counterparty subject. What is the Duke offered on the clerk / himself?"""
import sys, dataclasses
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W
from engine.season.data import verbs
from engine.season.data.verbs import DISPUTANT_CLASS
from engine.season.queries import world_q
from engine.season.decision import assemble, opening_set
from engine.season.decision.choose import score_terms, deliberation_memo, score_total
ship = verbs.VERB_TABLE["open_case"]
arms = [("0 shipped", {}), ("1 class=Disputant", {"referent_class": DISPUTANT_CLASS}),
        ("2 +regard_sign -1", {"referent_class": DISPUTANT_CLASS, "regard_sign": -1}),
        ("3 +counterparty subject", {"referent_class": DISPUTANT_CLASS, "regard_sign": -1, "counterparty": "subject"})]
for name, rep in arms:
    verbs.VERB_TABLE["open_case"] = dataclasses.replace(ship, **rep)
    for crime in (True, False):
        w, d, _ = W.base(crime)
        for pid in (W.DUKE, W.KING):
            p = w.persons[pid]; memo = deliberation_memo(p, w.fixtures)
            oc, top = [], None
            for q in world_q.questions_for(w, p):
                cands = opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
                sc = sorted(((round(score_total(score_terms(p, c, w.fixtures, memo, None, q)), 3), c.verb, c.subject) for c in cands), reverse=True)
                if top is None or (sc and sc[0][0] > top[0]): top = sc[0] if sc else top
                oc += [(s, sub, i) for i, (s, v, sub) in enumerate(sc) if v == "open_case"]
            print(f"  {name:24} crime={crime!s:5} {pid}: open_case (score, subject, rank) {sorted(set(oc), reverse=True)[:4]} | his top {top}")
verbs.VERB_TABLE["open_case"] = ship
