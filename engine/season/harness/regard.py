"""`harness.regard` -- THE REGARD READER (T0.04): `RegardParts` per pair, season against season.

An INSTRUMENT, like `harness/arc.py` and `harness/aperture.py`: it reads and grades nothing, so it moves no hash.
Regard is COMPUTED WHEN READ (`queries/person_q.py::regard`, the sum of `regard_parts`'s addends), so a due, a sentence
or a judged deed that moves it leaves no Event and no `causes[]` entry, and `stance.moved` is declared only by `forgive`.
Nothing in the log says regard moved; this reads it where it lives, on the pairs a mechanism touched, at each season's end.

THE PAIRS: an ordered pair `(observer, referent)` for each act whose subject is another person, both ways round
(the one acted upon regards the actor, and the actor regards him). A MECHANISM touched a pair when an act named it; a pair
no act named is not read, so a move on an untouched pair is not seen (a stated limit).

THE READING: `regard_parts(observer, referent, fx)` for each pair at build and after each season; a season's row is the
count of pairs whose addends differ from the season before, by addend (`stored`, `judged`, `told`, `heritage`,
`sentenced`, `dues`, `harmed`, `own`). The pairs are named by a first pass of the same seed and the readings taken by a second, because a pair's
"before" cannot be read once its season has run; the two passes are the same run (a seed replays exactly).

`parts_between` is the one-pair read a counter would call: R-07.c's, which asks a fought field's LOSER's regard toward the
VICTOR. NOT YET WIRED: nothing calls it but `snapshot` here, and the `aperture.py` FOUGHT FIELDS counter still reads
`Receipt.field == 'stance'` (0 on the one fought field at seed 0; that the loser's write is labelled `body` is that counter's
reading `[UNVERIFIED: needs a fielded battle]`). R07.ch rewires the counter through it.
"""

from __future__ import annotations

import sys
from collections import Counter

from ..queries.person_q import RegardParts, regard_parts
from ..state.carriers import subject_of
from . import storybar as SB

#: The addends of `RegardParts`, in its order: what a season row counts by.
ADDENDS = RegardParts._fields


def parts_between(w, observer: str, referent: str) -> RegardParts:
    """`observer`'s regard for `referent` as its addends, at the world's fixtures. Reads only."""
    return regard_parts(w.persons[observer], referent, w.fixtures)


def touched_pairs(w) -> frozenset:
    """The ordered pairs `(observer, referent)` a person-subject act of the act store names, both ways round, both
    persons still in the world, never a person with himself."""
    out = set()
    for a in w.acts:
        t = subject_of(a)
        if t and t != a.actor and t in w.persons and a.actor in w.persons:
            out.add((a.actor, t))
            out.add((t, a.actor))
    return frozenset(out)


def snapshot(w, pairs) -> dict:
    """`{pair: RegardParts}` over the pairs both of whose persons `w` holds."""
    return {p: parts_between(w, *p) for p in pairs if p[0] in w.persons and p[1] in w.persons}


def moves(before: dict, after: dict) -> dict:
    """`{"pairs": n, "moved": n, "by_addend": {addend: n}}` over the pairs read in both: how many differ, and in which
    addend. Pure."""
    both = before.keys() & after.keys()
    by = Counter()
    moved = 0
    for pair in both:
        diff = [f for f, x, y in zip(ADDENDS, before[pair], after[pair]) if x != y]
        moved += bool(diff)
        by.update(diff)
    return {"pairs": len(both), "moved": moved, "by_addend": {f: by.get(f, 0) for f in ADDENDS}}


def read_regard(seed: int, seasons: int, arm: str = "off", cap=None) -> list:
    """`[moves(build, season 0), moves(season 0, season 1), ...]`, one row per season, on the pairs the run's acts touched."""
    pairs = touched_pairs(SB.drive(seed, seasons, arm, cap)[0])
    snaps: list = []
    w0 = SB.drive(seed, 0, arm, cap)[0]            # the built world with the arm's fixtures swept on, no season run
    snaps.append(snapshot(w0, pairs))
    SB.drive(seed, seasons, arm, cap, world=w0, on_season=lambda w, _s, _n: snaps.append(snapshot(w, pairs)))
    return [moves(snaps[i], snaps[i + 1]) for i in range(seasons)]


def lines(seed: int, seasons: int, rows: list) -> list:
    return [f"regard seed={seed} seasons={seasons} (pairs a person-subject act named, read at each season's end)"] + [
        f"  season {s}: pairs={r['pairs']} moved={r['moved']} | "
        + " ".join(f"{k}={v}" for k, v in r["by_addend"].items()) for s, r in enumerate(rows)]


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--arm", choices=SB.ARMS, default="off")
    ap.add_argument("--cap", type=int, default=None)
    args = ap.parse_args(argv)
    print("\n".join(lines(args.seed, args.seasons, read_regard(args.seed, args.seasons, args.arm, args.cap))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
