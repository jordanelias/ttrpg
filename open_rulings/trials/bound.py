"""At the start of worlds 0..2: of pairs (judging seat with a holder, named person of its land), how many already owe that seat service."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from engine.season.state import gate
for seed in (0,1,2):
    r = S.Run(seed); w = r.w if hasattr(r, "w") else r.world
    owes = {(t.subject, t.object) for t in w.tenures if t.kind == "oblige" and t.live}
    holders = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    named = [p for p in w.persons.values() if not getattr(p, "is_cohort", False) and not p.id.startswith("cohort")]
    tot = bound = 0; parties = set(); pb = set()
    for seat, j in holders.items():
        for p in named:
            if p.id == j: continue
            try: ok = gate.may_determine(w, j, seat, p.id)
            except TypeError as e: print(e); sys.exit()
            if ok:
                tot += 1; parties.add(p.id)
                if (p.id, seat) in owes: bound += 1; pb.add(p.id)
    print(seed, "named", len(named), "judge/party pairs", tot, "already owe that seat", bound, "people", len(parties), len(pb), "oblige ties of named", sum(1 for s,o in owes if not s.startswith('cohort')))
