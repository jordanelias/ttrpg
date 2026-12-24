"""THE DAYS OF A SEASON (v17 M.C): the one owner of the arithmetic of a day. A day is `(season, day)`, days counted from `FIRST_DAY`, compared in that order.

A season is `Fixtures season_days` days long and is run in `Fixtures season_laps` STRETCHES, runs of consecutive days in each of which everyone chooses once.
And what one act takes of them (`Reach`), whose one reading of a verb's row is `data/verbs.py::reach_of`.
Pure functions over the settings: the current day is the driver's (`loop/driver.py::SeasonDriver.day`), and a carrier stores only the day something happened or is due."""

from __future__ import annotations

from typing import NamedTuple, Optional

FIRST_DAY = 1       # a day of 0 on a carrier says it was given none (a hand-built act or Event); it sorts before every day


def season_days(fx) -> int:
    """The days in a season."""
    return int(fx.get("season_days"))


def stretch_days(fx, n: int) -> tuple:
    """`(first, last)`, the days of stretch `n` (from 0). The season divides as evenly as whole days allow, so every day is in exactly one stretch."""
    days, stretches = season_days(fx), int(fx.get("season_laps"))
    return n * days // stretches + FIRST_DAY, (n + 1) * days // stretches


def day_after(fx, when: tuple, days: int) -> tuple:
    """`(season, day)` that falls `days` after `when`: ten days after day 85 is day 5 of the next season."""
    season, day = when
    over, at = divmod(day - FIRST_DAY + days, season_days(fx))
    return season + over, at + FIRST_DAY


def span(when: tuple, days: int) -> set:
    """The `days` running days of one season that begin on `when`, each `(season, day)`."""
    return {(when[0], when[1] + n) for n in range(days)}


def first_free(fx, taken, when: tuple, days: int, last: Optional[tuple] = None) -> Optional[tuple]:
    """The first `(season, day)` from `when` on where `days` running days of one season are none of them in `taken` (a set of such days); `None` where it would begin after `last`."""
    while last is None or when <= last:
        season, day = when
        if day + days - 1 <= season_days(fx) and span(when, days).isdisjoint(taken):
            return when
        when = day_after(fx, when, 1)
    return None


def due_day(date: dict) -> int:
    """The day of its season a `Date` falls on: `due_day`, else the season's first (a Date that names only its season)."""
    return int(date.get("due_day") or FIRST_DAY)


# v17 M.C: WHAT ONE ACT IS, FOR WHAT ITS DOER MAY STILL DO (`Act.form`). `MET`: a day two people give each other, a fight included; one meeting spends one of the five he may
# start (R11), whatever is done in it. `WROTE`: one of his five written pieces (R1, R2). `ORDER`: written to someone under him, and `REPLY`, the first piece written to someone since that person
# last wrote to him, spend neither (R13, X5, X21). `SMALL`: a small thing said or asked. `SITTING`: done at a court somebody called. `OWN`: his own business. These spend days alone.
MET, WROTE, ORDER, REPLY, SMALL, SITTING, OWN = "met", "wrote", "order", "reply", "small", "sitting", "own"
LETTERS = (WROTE, ORDER, REPLY)                 # what is sent in writing


# v17 M.D3: WHAT A PERSON SAYS TO SOMEONE WHO COMES TO THEM: yes, no, or another day.
YES, NO, LATER = "yes", "no", "later"


class Reach(NamedTuple):
    """How one act reaches, for one doer at one time: its `form`, the days it takes, and the other party (`None`: nobody)."""
    form: str
    days: int
    other: Optional[str] = None
