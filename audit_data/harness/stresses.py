"""Stress setups. Each is a perturbation of the realm as built; `note` states exactly what it does, and goes into the output."""
from collections import Counter

import simlib as S
from engine.season.boot.chooser import seat_space
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision.sheet import take_ranked
from engine.season.loop.matter import _die
from engine.season.state.carriers import Claim


class Base:
    note = "control: the realm as built"

    def setup(self, run):
        pass

    def before(self, run, k):
        pass

    def after(self, run, k, dg):
        return []


def kill_in_matter(run, pids, season_k):
    """Kill `pids` inside the MATTER step of season `season_k`, through the engine's one death owner (`loop/matter.py::_die`)."""
    d, w = run.d, run.w
    orig = d.matter
    state = {"k": 0}

    def matter(token, actorless):
        state["k"] += 1
        killed = []
        if state["k"] == season_k:
            mark = len(w.log)
            w.step = Step.MATTER        # the step the engine's own matter() sets first thing; a death may be written only inside it
            for pid in pids:
                if pid in w.persons:
                    _die(w, token, pid)
            killed = list(w.log[mark:])
        return killed + orig(token, actorless)
    d.matter = matter


def before_matter(run, fn):
    d = run.d
    orig = d.matter

    def matter(token, actorless):
        fn(run)
        return orig(token, actorless)
    d.matter = matter


def holder(run, office):
    from engine.season.queries import world_q
    t = world_q.hold_force(run.w, office)
    return t.subject if t else None


class KingDies(Base):
    note = "the King (holder of off_king) is killed in season 1's MATTER step, through loop/matter.py::_die"

    def setup(self, run):
        self.pid = holder(run, "off_king")
        kill_in_matter(run, [self.pid], 1)


class GreatOfficesVacated(Base):
    note = ("the Duke of Varfell and the Confessor (head of the Church) are killed in season 1's MATTER step, "
            "and the Duchess of Hafenmark in season 3's")

    def setup(self, run):
        kill_in_matter(run, [holder(run, "off_duke_varfell"), holder(run, "off_confessor")], 1)
        kill_in_matter(run, [holder(run, "off_duchess_hafenmark")], 3)


class StoresEmptied(Base):
    note = "every store on every rung is emptied once, before season 1 (direct assignment rung.stores = {})"

    def setup(self, run):
        for r in run.w.rungs.values():
            if r.stores:
                r.stores.clear()


def under(w, root):
    kids = {}
    for t in w.tenures:
        if t.live and t.kind == "contain":
            kids.setdefault(t.object, []).append(t.subject)
    out, stack = [], [root]
    while stack:
        x = stack.pop()
        out.append(x)
        stack.extend(kids.get(x, ()))
    return out


class DuchyStarved(Base):
    note = ("before EVERY season's MATTER step, every store under the Duchy of Varfell is emptied and every Site there "
            "is set to condition 0 (nothing can be grown)")

    def setup(self, run):
        def starve(run):
            w = run.w
            rungs = set(under(w, "duchy_varfell"))
            for rid in rungs:
                r = w.rungs.get(rid)
                if r is not None and r.stores:
                    r.stores.clear()
            for s in w.sites.values():
                if getattr(s, "rung", None) in rungs:
                    s.condition = 0
        before_matter(run, starve)


class ForcedPick(Base):
    """`seats` take every offered candidate of `verbs` first, then the shipped order. `seats` None = every person."""
    verbs: tuple = ()

    def seats(self, run):
        return None

    def after(self, run, k, dg):
        note = (f"season {k}: forced verbs on the sheets of the seats, cumulative: "
                f"{dict((v, n) for v, n in sorted(self.taken.items()))}")
        return [note]

    def setup(self, run):
        self.offered = Counter()
        self.taken = Counter()
        want = set(self.verbs)

        def pick(sheet):
            vs = [c.verb for c in sheet.candidates]
            run._watch(None, None, sheet.candidates, None, None)
            first = [i for i, v in enumerate(vs) if v in want]
            # one row per verb first, so one forced verb with many rows does not starve the others
            seen, lead, rest = set(), [], []
            for i in first:
                (rest if vs[i] in seen else lead).append(i)
                seen.add(vs[i])
            for i in lead:
                self.taken[vs[i]] += 1
            return lead + rest + [i for i in take_ranked(sheet) if i not in first]

        space = seat_space(run.w, pick, run.verbs)
        seats = self.seats(run)
        seats = list(run.w.persons) if seats is None else [s for s in seats if s]
        for pid in seats:
            run.overrides[pid] = space


class WarForced(ForcedPick):
    verbs = ("declare", "march", "recruit", "form_unit", "assign_troops", "order_unit", "marshal", "seize", "seize_place", "capture", "surrender")
    note = ("the four heads of faction (King, Duke of Varfell, Duchess of Hafenmark, Confessor) take `declare`, `march` and the army verbs "
            "whenever the engine offers them; everyone else chooses as built")

    def seats(self, run):
        return [holder(run, o) for o in ("off_king", "off_duke_varfell", "off_duchess_hafenmark", "off_confessor")]


class ForceRest(ForcedPick):
    """Every verb that did not fire in seeds 0-3 is taken by everyone who is offered it."""
    verbs: tuple = ()
    note = "every person takes, whenever offered, the verbs that had not been tried in the long runs (set by FORCE_VERBS in the environment)"

    def setup(self, run):
        import os
        self.verbs = tuple(os.environ["FORCE_VERBS"].split(","))
        super().setup(run)
        self.note = "every person takes first, whenever the engine offers it, one row of each of: " + ", ".join(self.verbs)


class GrievanceFlood(Base):
    TARGET = "off_duke_valorsmark"
    KINDS = ("record.forged", "record.seized", "rung.razed", "site.razed", "riot.made", "sabotage.seen")
    note = ("before season 1 every living person is given the same six first-hand claims that the Duke of Valorsmark forged, seized, razed, "
            "rioted and sabotaged (planted in each ledger; not true of the world)")

    def setup(self, run):
        w = run.w
        self.target = holder(run, self.TARGET)
        for p in w.persons.values():
            if p.id == self.target:
                continue
            for k in self.KINDS:
                p.ledger.append(Claim(f"c_flood_{p.id}_{k}", p.id, self.target, k, True, w.tick, "firsthand", 100, "own"))


class NobodyActsSeat(Base):
    note = "control with no chooser at all: every person takes nothing"

    def setup(self, run):
        run.choose = lambda p, v, s, ask: []


SCENARIOS = {c.__name__: c for c in (Base, KingDies, GreatOfficesVacated, StoresEmptied, DuchyStarved, WarForced, GrievanceFlood, ForceRest, NobodyActsSeat)}
