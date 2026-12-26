# Trials behind the nine decisions on people, houses and power

The scripts that gave the figures in `open_rulings/decisions/decisions_c.md`, kept so that a figure can be checked or a trial run again after a
repair. They change the game's rules in memory only. No game file is touched, nothing in the game calls them, and they can be deleted once the
decisions are built.

**To run.** Python 3.11 with `PYTHONHASHSEED=0`, from this folder; the game's code as at `main` 303638db. Saved worlds go to the folder named by
`TRIAL_RUNS` (a temporary folder if unset), 50 to 120 MB a season, and are not committed.

    python run_today.py <world> <seasons>                    # today's game; tag "s"
    python run_trial.py <world> <changes> <seasons> <tag> [other dice]
    python run_dukes_dead.py 0 off_duke_varfell,off_duchess_hafenmark 3 dk
    python read_....py                                       # reads the saved worlds; arguments are in each script's first line

| question | run | read with |
|---|---|---|
| 1 lands of an heirless house | `run_dukes_dead.py` | `read_dukes_lands.py` |
| 2 joining a faction | `run_trial.py <w> ask 2 aq`; `admit` for the written offer | `read_would_be_joiners.py`, `read_joins_and_forms.py` |
| 3 plots | `run_today.py <w> 2` | `read_plots.py`, `read_king_and_plots.py` |
| 4 new people, 7 violence | `run_today.py <w> 3` | `read_violence.py`, `read_king_and_plots.py <w> 3` |
| 5 calling the King to account | none needed for the rolls | `roll_king_removal.py`, `read_king_and_plots.py` |
| 6 private wants | `wants` (tag wa); `wants,aim,plan` (w3); `wants,strong,aim,plan` (w5); `none` with dice 77 (dr) | `read_wanted_acts.py`, `read_want_turns.py`, `read_wants_kept.py` |
| 8 offices for enemies | `enemy,own,gift` (ow); `enemy` alone (en) | `read_kings_appointments.py`, `read_appointments.py`, `read_regard_causes.py` |
| 9 ties | `ties` (ti); `rev` (rv); `ties,rev` (tr) | `read_ties.py`, `read_joins_and_forms.py` |

`want_targets.py` holds my reading of what 29 of the 46 wants are about. It served the trial and is not proposed as data. `results.txt` holds each
run's fingerprint and what the readers print.

## Found after the decisions were written

**Most people give up their own want in the first stretch of the first season, and my trial did not notice.** Of 46 people, 25, 27 and 28 no longer hold their
opening want after one season in worlds 0, 1 and 2; all but one of those 80 let go in the first eighteen days. The critic found the same fault by another road.
It bears on question 6 in two ways.

- Giving the want the first stretch and more weight did not stop it: 25, 27 and 27 still gave theirs up in the trial, and 25 and 27 at the heavier weight.
- The trial went on weighing acts by a want its holder had already dropped. Its figures therefore show what a want would do *if it were kept*. They do not show
  that the decision works while people still throw their wants away. The repair the critic puts first has to come first, and the trial should be run again after it.

## Seen in passing

- **A season costs more each time**, in processor time, with these scripts watching and other runs alongside: 111, 227 and 430 seconds for seasons 1 to 3 in world 0; 129, 168 and 316 in world 1; 123, 234 and
  476 in world 2. The number of events logged does not rise with it (48,313, then 30,273, then 36,940 in world 0), so the growth comes from somewhere other than how
  much people do. This bears on D11.
- Taking enemies off the King's list changed nothing whatever in world 1, where the fingerprint is the same as today's.
- The heavier weight for a want was tried in worlds 0 and 1 only.
