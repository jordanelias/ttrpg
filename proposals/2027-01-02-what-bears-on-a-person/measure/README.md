# How the figures in `../01_DESIGN.md` were made

Main `9b646a4c`, seeds 1, 2 and 3, two seasons, `PYTHONHASHSEED=0`, run from an empty folder holding these files with `PYTHONPATH=<repository>:.`. Readings only; no game code or test uses them.

1. `play.py <seed> 2 w<seed>.pkl` plays and saves a world (about 4 minutes each).
2. `measure.py w<seed>.pkl w<seed>.json`: who each happening touched, by what tie, who knew, took it up, acted. Kin who knew: rows tied `kin`.
3. `thirty.py`: the thirty followed (reads the three `.json` files).
4. `proto.py w<seed>.pkl`: the first draft of the reading; its speed, nearer matters passed over, memory by tie.
5. `third.py <seed>`: grave harms taken up; acts whose loudest reason was a prompt.
6. `zero.py <seed>`: matters that touch nothing of the person's, and echoes of their own acts.
7. `second.py w1.pkl`: matters on a mind, what memory is made of, where today's lists disagree (seed 1 only).
8. `book.py <seed>`: what common knowledge would add at the opening (`../02_COMMON_KNOWLEDGE.md`); needs no saved world.
