# Trials behind letter D

The scripts, trial changes and raw figures behind `open_rulings/decisions_d.md`. Reference only: nothing here is part of the game, nothing in the game reads it, and none of the patches is meant to be merged. All runs were made on 26 December 2026 on `main` at `303638db`.

## Running one

    git worktree add /some/scratch/tree 303638db
    export VTREE=/some/scratch/tree PYTHONHASHSEED=0
    mkdir -p out/nest out/n2
    python3.11 open_rulings/trials/run_seed.py 0 1 out/seed0

Python 3.11 with numpy and pyyaml. `VTREE` names the copy of the game to run. One season takes about two minutes of processor time, the second about five. The same seed gives the same world fingerprint every time: world 0 is `8d153306...` after season 1 and `3f3bc8ab...` after season 2. To run a trial change, apply a patch to a scratch copy
(`patch -p1 < open_rulings/trials/patches/courts.patch`) and point `VTREE` at it. All three apply cleanly to `303638db`.

`simlib.py` is the shared harness the others load.

## Which script gave which figure

| question | script | what it shows | raw figures |
|---|---|---|---|
| all | `run_seed.py` | the plain game, by world | `logs/seed0.log`, `seed1.log`, `seed2.log` |
| 1 | `run_seed.py` on `patches/word_by_rank.patch` | words in passing, by rank | figures in the decision only; the log was not kept in full |
| 2 | `probe2.py`, plain and on `patches/courts.patch` | courts held, who came, what was decided | `logs/P0.log`, `P1.log` (plain), `F0.log`, `F1.log` (changed) |
| 2 | `hearing2.py` | the small hearing world: who speaks before the ruling | |
| 2 | `why.py`, `bound.py` | why a ruling that won is refused; how many already owe the judge's office | `logs/whyF0.log` |
| 3 | `road.py` | whether someone on a road may be judged | |
| 4 | `news3.py`, plain and on `patches/news_by_rider.patch` | who hears public news, and who hears first | `logs/news3_base0.log`, `news3_M0.log`, `news_base1.log`, `news_M1.log` |
| 7 | `ride.py` | the chance of a late ride, for each named person | |
| 8, 9 | `seat.py`, `letters.py`, `found2.py` | what a seated player is told; when a letter's writer learns its outcome; the hearth that is refused | `logs/letters.log` |
| 9, 11 | `prof.py` | where the time goes; how many options name somebody elsewhere | `logs/prof0.log` |
| 11 | `memo.py` | remembering answers while the world stands still: the same fingerprint, less time | `logs/memo0.log` |
| 11 | `cut.py` | the cost of two long lists | `logs/cut0.log` |
| 11 | `mem2.py` | what fills a person's memory | `logs/mem2_0.log`, `mem2_1.log` |
| 11 | `wait.py` | what a player waits for after Continue, their own page included | `logs/wait0.log` (two seasons; the third was stopped) |
| 14 | `calls.py`, `leads.py` | how much calls on each named person in a season | `logs/calls0b.log`, `calls1.log` |
| 15 | `nest.py`, then `done.py`, `tot.py`, `stop.py`, `char.py`, `nestread.py` | four ways of drawing a choice, and what people then did | `logs/ways_of_drawing.log` |

`nest.py` takes `today`, `kind`, `matter` or `way`, then a seed, a number of seasons and a file name to write to. `done.py`, `tot.py` and `stop.py` read what it wrote: `done.py` and `stop.py` from `out/n2`, `tot.py`, `char.py` and `nestread.py` from `out/nest`.

## What not to trust

- `patches/courts.patch` also stops whoever brought a case from judging it. `A-139` does not allow that, so it is **not** the rule decided on. It also uses a health of 500 as "badly hurt", which is a stand-in.
- `nest.py way` keeps the worthiest way and draws only between near-equals. The verdict corrects this: the way is to be drawn by how much each appeals.
- `tot.py` counts places on a person's list, not what they did. Use `done.py` for what they did; the two disagree, and the decision rests on `done.py`.
- Almost everything is one or two seasons of one to three worlds.

## Seen in passing, and in no decision

- A `seen` record is the evidence of who did a deed, not a note of where somebody was. Anything that trims memories must not drop them as out of date.
- In world 0's first season, two scenes in three were decided by chance, because many options are worth the same to a person.
- 28 of world 0's 100 agreements were the same homage offered to the same person a second time.
