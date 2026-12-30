"""`harness.troubles` -- HOW OFTEN EACH KIND OF TROUBLE PASSES ITS LINE, AND WHETHER IT IS ONLY A DATE (strife decks S1).

An INSTRUMENT, like `harness/strife.py`: it reads the log and the world and writes nothing, so it moves no hash. After each season it reads `world_q.every_trouble` as of the season just
closed and counts the troubles that passed their line (`rosters.yaml: trouble_kinds`) in it, each spell once: a kind, a place and its sides that stood past the line last season pass nothing new.

    by season   how many passed in each season, summed over the worlds
    a world     how many passed in each world
    everywhere  of those, how many passed at the same place, between the same sides, in the same season in EVERY world: a line all of whose crossings are so is a DATE, and is struck
    open        the most that stood past the line at once, in any one world
    of its own  how many were over no other trouble (`world_q.trouble_over`)
    heard       of those at a place somebody holds, how many its holder had heard of when the season closed, and by the last season

It also prints how many troubles that play a card passed their line in each season of each world, which is what the number of cards allowed to stand open is to be set from.

    python -m engine.season.harness.troubles <seasons> <seed> [seed ...]
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from typing import NamedTuple, Optional

from ..boot.realm import build_realm
from ..data.rosters import TROUBLE_KINDS
from ..queries import world_q
from . import populated


class Passed(NamedTuple):
    """One trouble that passed its line: `over` is the kind it is over, `heard` the season the holder of its place heard of it (`None`: nobody holds it, or they have not), `at_once` that it was
    by the season's close."""
    kind: str
    place: Optional[str]
    level: Optional[str]
    sides: tuple
    season: int
    over: Optional[str]
    held: bool
    at_once: bool
    heard: bool


def _holder(w, place: Optional[str]):
    held = world_q.governing_hold(w, place) if place in w.rungs else None
    return w.persons.get(held.subject) if held is not None else None


def read(w, now: int, stood: set) -> tuple:
    """`(the troubles that passed their line in the season `now`, the keys of those standing past it, how many of each kind stand)`; `stood` is last season's keys."""
    rows = world_q.every_trouble(w, now)
    past = [t for t in rows if world_q.past_line(t, now)]
    key = lambda t: t[:3]
    standing = {key(t) for t in past if t.closed_season is None}
    new = [t for t in past if world_q.line_season(t) == now and key(t) not in stood]
    return rows, list(dict.fromkeys(new)), standing, Counter(k for k, *_ in standing)


def run(seed: int, seasons: int) -> dict:
    """One world: `{passed: [Passed], open: {kind: most at once}}`."""
    w, found, stood, most = build_realm(seed), [], set(), Counter()

    def after(w) -> None:
        nonlocal stood
        now = w.tick - 1
        rows, new, stood, count = read(w, now, stood)
        most.update({k: n - most[k] for k, n in count.items() if n > most[k]})
        for t in new:
            over, lord = world_q.trouble_over(w, t, rows), _holder(w, t.place)
            heard = lord is not None and bool(world_q.troubles_known(w, lord, [t]))
            found.append((t, over.kind if over is not None else None, lord.id if lord is not None else None, heard, now))
    populated.run(seasons, seed, w=w, on_season=after)
    out = []
    for t, over, lord, heard, now in found:
        late = heard or (lord in w.persons and bool(world_q.troubles_known(w, w.persons[lord], [t])))
        out.append(Passed(t.kind, t.place, w.rungs[t.place].kind if t.place in w.rungs else None, t.sides, now, over, lord is not None, heard, late))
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
            rows[(p.kind, p.level if "of" in TROUBLE_KINDS[p.kind].line else "")].append((seed, p))
    for kind, row in TROUBLE_KINDS.items():
        levels = sorted(lv or "" for k, lv in rows if k == kind) or [""]
        for level in levels:
            got = rows.get((kind, level), [])
            seen = defaultdict(set)
            for seed, p in got:
                seen[(p.place, p.sides, p.season)].add(seed)
            same = sum(len(s) for s in seen.values() if len(s) == len(worlds) > 1)
            held = [p for _, p in got if p.held]
            by, a_world = Counter(p.season for _, p in got), Counter(s for s, _ in got)
            out.append(f"{row.deck:<13} {kind:<18} {level:<11} " + "".join(f"{by[n] or '.':>3}" for n in range(seasons)) + " " + f"{' '.join(str(a_world[s]) for s in worlds):<14} "
                       + (f"{same:>6} {max(g['open'][kind] for g in worlds.values()):>4} {sum(p.over is None for _, p in got):>4} "
                          f"{f'{sum(p.at_once for p in held)}, {sum(p.heard for p in held)} of {len(held)}':>13}" if got else "never")
                       + ("   A DATE" if got and same == len(got) else ""))
    over = Counter((p.kind, p.over) for g in worlds.values() for p in g["passed"] if p.over is not None)
    out += ["", "what they are over: " + "; ".join(f"{k} over {o} {n}" for (k, o), n in over.most_common())]
    for seed, g in worlds.items():
        cards = Counter(p.season for p in g["passed"] if TROUBLE_KINDS[p.kind].card is not None)
        out.append(f"cards a season, world {seed}: " + " ".join(str(cards[n]) for n in range(seasons)))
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
