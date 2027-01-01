"""`harness.troubles` -- HOW OFTEN EACH KIND OF TROUBLE PASSES ITS LINE, AND WHETHER IT IS ONLY A DATE (strife decks S1).

An INSTRUMENT, like `harness/strife.py`: it reads the log and the world and writes nothing, so it moves no hash. After each season it reads `trouble_q.every_trouble` as of the season just
closed and counts the troubles that passed their line (`states.yaml: troubles`) in it, each spell once: a kind, a place and its sides that stood past the line last season pass nothing new.

    by season   how many passed in each season, summed over the worlds
    a world     how many passed in each world
    everywhere  of those, how many passed at the same place, between the same sides, in the same season in EVERY world: a line all of whose crossings are so is a DATE, and is struck
    open        the most that stood past the line at once, in any one world
    of its own  how many were over no other trouble (`trouble_q.trouble_over`)
    heard       of those at a place somebody holds, how many its holder had heard of when the season closed, and by the last season

It also prints, for each season of each world, how many troubles that play a card passed their line, and in how many STRIFES (`trouble_q.strife_of`: troubles over one root) they were; and, over all the
seasons, how many strifes of each deck there were, and the most troubles one gathered.

    python -m engine.season.harness.troubles <seasons> <seed> [seed ...]
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from typing import NamedTuple, Optional

from ..boot.realm import build_realm
from ..data.states import TROUBLE_KINDS
from ..queries import trouble_q, world_q
from . import populated


class Passed(NamedTuple):
    """One trouble that passed its line: `over` is the kind it is over; `held`, that somebody holds its place; `at_once`, that they had heard of it when the season
    closed, and `heard`, by the last season; `strife`, the root of its strife: its kind and the Event that opened it."""
    kind: str
    place: Optional[str]
    level: str
    sides: tuple
    season: int
    over: Optional[str]
    held: bool
    at_once: bool
    heard: bool
    strife: tuple


def _holder(w, place: Optional[str]):
    held = world_q.governing_hold(w, place) if place in w.rungs else None
    return w.persons.get(held.subject) if held is not None else None


def level_of(w, kind: str, place: Optional[str]) -> str:
    """The kind of land a kind counted over lands stands in; blank for every other."""
    return w.rungs[place].kind if "of" in TROUBLE_KINDS[kind].line and place in w.rungs else ""


def read(w, now: int, stood: set) -> tuple:
    """`(every trouble, those that passed their line in the season `now`, the keys of those standing past it, how many stand of each kind at each level)`; `stood` is last season's keys."""
    rows = trouble_q.every_trouble(w, now)
    past = [t for t in rows if trouble_q.past_line(t, now)]
    key = lambda t: t[:3]
    standing = {key(t) for t in past if t.closed_season is None}
    new = [t for t in past if trouble_q.line_season(t) == now and key(t) not in stood]
    return rows, list(dict.fromkeys(new)), standing, Counter((k, level_of(w, k, place)) for k, place, _ in standing)


def run(seed: int, seasons: int) -> dict:
    """One world: `{passed: [Passed], open: {(kind, level): most at once}}`."""
    w, found, stood, most = build_realm(seed), [], set(), Counter()

    def after(w) -> None:
        nonlocal stood
        now = w.tick - 1
        rows, new, stood, count = read(w, now, stood)
        most.update({k: n - most[k] for k, n in count.items() if n > most[k]})
        knows: dict = {}
        for t in new:
            over, root, lord = trouble_q.trouble_over(w, t, rows), trouble_q.strife_of(w, t, rows), _holder(w, t.place)
            if lord is not None and lord.id not in knows:
                knows[lord.id] = {x[:2] + (x.opened,) for x, _ in trouble_q.troubles_known(w, lord, rows, now)}
            heard = lord is not None and t[:2] + (t.opened,) in knows[lord.id]
            found.append((t, over.kind if over is not None else None, lord.id if lord is not None else None, heard, now, level_of(w, t.kind, t.place), rows, (root.kind, root.opened)))
    populated.run(seasons, seed, w=w, on_season=after)
    out = []
    for t, over, lord, heard, now, level, rows, strife in found:
        late = heard or (lord in w.persons and any(x[:2] == t[:2] for x, _ in trouble_q.troubles_known(w, w.persons[lord], [r for r in rows if r == t or "of" in TROUBLE_KINDS[t.kind].line or t.kind == trouble_q.FAILING_PLACE], now)))
        out.append(Passed(t.kind, t.place, level, t.sides, now, over, lord is not None, heard, late, strife))
    return {"passed": out, "open": most}


def measure(seasons: int, seeds: tuple) -> dict:
    with ProcessPoolExecutor(len(seeds)) as pool:
        return dict(zip(seeds, pool.map(run, seeds, [seasons] * len(seeds))))


def report(worlds: dict, seasons: int) -> str:
    out = [f"troubles past their line: {seasons} seasons, seeds {list(worlds)}", "",
           f"{'deck':<13} {'kind':<18} {'at':<11} {'by season':<{3 * seasons}} {'a world':<14} {'every-':>6} {'open':>4} {'own':>4} {'heard':>13}"]
    rows: dict = defaultdict(list)
    for seed, got in worlds.items():
        for p in got["passed"]:
            rows[(p.kind, p.level)].append((seed, p))
    for kind, row in TROUBLE_KINDS.items():
        levels = sorted(lv for k, lv in rows if k == kind) or [""]
        for level in levels:
            got = rows.get((kind, level), [])
            seen = defaultdict(set)
            for seed, p in got:
                seen[(p.place, p.sides, p.season)].add(seed)
            same = sum(len(s) for s in seen.values() if len(s) == len(worlds) > 1)
            held = [p for _, p in got if p.held]
            by, a_world = Counter(p.season for _, p in got), Counter(s for s, _ in got)
            out.append(f"{row.deck:<13} {kind:<18} {level:<11} " + "".join(f"{by[n] or '.':>3}" for n in range(seasons)) + " " + f"{' '.join(str(a_world[s]) for s in worlds):<14} "
                       + (f"{same:>6} {max(g['open'][(kind, level)] for g in worlds.values()):>4} {sum(p.over is None for _, p in got):>4} "
                          f"{f'{sum(p.at_once for p in held)}, {sum(p.heard for p in held)} of {len(held)}':>13}" if got else "never")
                       + ("   A DATE" if got and same == len(got) else ""))
    over = Counter((p.kind, p.over) for g in worlds.values() for p in g["passed"] if p.over is not None)
    out += ["", "what they are over: " + "; ".join(f"{k} over {o} {n}" for (k, o), n in over.most_common())]
    for seed, g in worlds.items():
        cards = [p for p in g["passed"] if TROUBLE_KINDS[p.kind].card is not None]
        out.append(f"cards a season, world {seed}: " + " ".join(f"{sum(p.season == n for p in cards)} in {len({p.strife for p in cards if p.season == n})}" for n in range(seasons)))
        strifes = Counter(p.strife for p in g["passed"])
        decks = Counter(TROUBLE_KINDS[kind].deck for kind, _ in strifes)
        out.append(f"strifes, world {seed}: {len(strifes)} of {len(g['passed'])} troubles, the largest {max(strifes.values(), default=0)}; " + ", ".join(f"{d} {n}" for d, n in decks.most_common()))
    return "\n".join(out)


def main(argv=None) -> int:
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) < 2:
        print("usage: python -m engine.season.harness.troubles <seasons> <seed> [seed ...]")
        return 2
    print(report(measure(int(a[0]), tuple(int(x) for x in a[1:])), int(a[0])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
