"""THE DAYS OF A SEASON (v17 M.C): the one owner of the arithmetic of a day. A day is `(season, day)`, days counted from `FIRST_DAY`, compared in that order.

A season is `Fixtures season_days` days long and is run in `Fixtures season_laps` STRETCHES, runs of consecutive days in each of which everyone chooses once.
Pure functions over the settings: the current day is the driver's (`loop/driver.py::SeasonDriver.day`), and a carrier stores only the day something happened or is due."""

from __future__ import annotations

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


def due_day(date: dict) -> int:
    """The day of its season a `Date` falls on: `due_day`, else the season's first (a Date that names only its season)."""
    return int(date.get("due_day") or FIRST_DAY)
