"""quick.py -- a season in which only the named persons act (everyone else takes nothing): cheap hand-built runs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from engine.season.boot.chooser import seat_space
from engine.season.decision.sheet import take_ranked


def idle(p, v, s, ask_budget, auto=None):
    return []


def quiet_run(seed=0, actors=None, world=None):
    """actors: {person id: pick(sheet)->indices}. Everyone else idles."""
    run = S.Run(seed, world=world)
    actors = actors or {}
    for pid in run.w.persons:
        run.overrides[pid] = idle
    for pid, pick in actors.items():
        run.overrides[pid] = seat_space(run.w, pick, run.verbs)
    return run


def prefer(*verbs, only=True, test=None, taken=None, n=3, seen=None):
    """pick rows of `verbs` first (up to n per deliberation); `only`: nothing else."""
    def pick(sheet):
        cs = sheet.candidates
        if seen is not None:
            for c in cs:
                if c.verb in verbs:
                    seen[c.verb] = seen.get(c.verb, 0) + 1
        idx = [i for i, c in enumerate(cs) if c.verb in verbs and (test is None or test(c))]
        idx.sort(key=lambda i: (verbs.index(cs[i].verb), i))
        out, per = [], {}
        for i in idx:
            v = cs[i].verb
            if per.get(v, 0) < 1:
                out.append(i); per[v] = per.get(v, 0) + 1
            if len(out) >= n:
                break
        if taken is not None:
            for i in out:
                taken[cs[i].verb] = taken.get(cs[i].verb, 0) + 1
        return out if only else out + [i for i in take_ranked(sheet) if i not in out]
    return pick
