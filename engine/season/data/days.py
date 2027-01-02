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


def day_from(fx, season: int, when: tuple) -> int:
    """`when` as a day counted on from the first of `season`: day 5 of the season after is day 95. What a sum over days of one season compares."""
    return (when[0] - season) * season_days(fx) + when[1]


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


def next_opening(fx, when: tuple) -> tuple:
    """The first day of the next stretch after `when`: when whoever hears of something on that day next chooses."""
    season, day = when
    opens = next((first for first, _last in (stretch_days(fx, n) for n in range(int(fx.get("season_laps")))) if first > day), None)
    return (season + 1, FIRST_DAY) if opens is None else (season, opens)


#: v17 M.D7: the last day of what has no last day set, a siege: it stands until something lifts it (`queries/world_q.py::at_work`).
NO_END = (1 << 40, FIRST_DAY)   # [JUSTIFIED: not a game value: a season no game reaches, standing for "no last day set"]


def due_day(date: dict) -> int:
    """The day of its season a `Date` falls on: `due_day`, else the season's first (a Date that names only its season)."""
    return int(date.get("due_day") or FIRST_DAY)


# v17 M.C: WHAT ONE ACT IS, FOR WHAT ITS DOER MAY STILL DO (`Act.form`). `MET`: a day two people give each other, a fight included; one meeting spends one of the five he may
# start (R11), whatever is done in it, where something in it is marked `scene` (v19 FREE WORDS), else one of his five small meetings. `WROTE`: one of his five written pieces (R1, R2). `ORDER`: written to someone under him, and `REPLY`, the first piece written to someone since that person
# last wrote to him, spend neither (R13, X5, X21). `SMALL`: a small thing said or asked. `SITTING`: done at a court somebody called. `ROAD`: a journey to another settlement, `days` its road (M.D1). `OWN`: his own business. These spend days alone.
# `WORK` (M.D8): long work, more than one day's of something done at a place: it holds him there until its days are done (`state/carriers.py::Underway`).
MET, WROTE, ORDER, REPLY, SMALL, SITTING, ROAD, OWN, WORK = "met", "wrote", "order", "reply", "small", "sitting", "road", "own", "work"
TALK = "talk"       # v19 FREE WORDS: not a form -- what a meeting with nothing marked `scene` in it spends, one of his small meetings
# FORGERY: one of his five written pieces that stays in his hand (a forgery): counted with `WROTE`, sent to nobody, so no `LETTERS` member.
DRAFT = "draft"
LETTERS = (WROTE, ORDER, REPLY)                 # what is sent in writing


# v17 M.D3: WHAT A PERSON SAYS TO SOMEONE WHO COMES TO THEM: yes, no, or another day.
YES, NO, LATER = "yes", "no", "later"


class Reach(NamedTuple):
    """How one act reaches, for one doer at one time: its `form`, the days it takes, the other party (`None`: nobody), and whether it may be done `beside` long work, in the place
    that holds him: he may write, meet who is there and sit in a court there, and starts nothing else (M.D8)."""
    form: str
    days: int
    other: Optional[str] = None
    beside: bool = False
    court: int = 0               # M.D6: the day of the court it is done at, where he has promised that court its days
    calls: bool = False          # it calls a court, which is one of his five meetings (M.D6) though the calling is written
    marches: bool = False       # it is an army's to somewhere else (M.D7): one of his five fights, and a road as well
    shut: bool = False          # v19 COURT: it cannot be done now at all (a matter spoken to or ruled on away from its court), so it is not packed
    walks: bool = False         # ED-IN-0630: he goes somewhere inside the town he is in, which takes no day; it waits out long work, and one such walk a day is folded
    misses: bool = False        # it would keep them from a day they called others to (`world_q.days_named`): weighed against that day (`choose.road_to_court`); a road that strands a plot's mover is `shut` instead
    visits: bool = False        # ED-FI-0059: a day or less with somebody of the town he is in who does not stand above him, and not done through a post: a day's visit can hold it

    @property
    def leaves(self) -> bool:
        """He sets out on a road, and does nothing here after it: a journey (M.D1), or a march."""
        return self.marches or self.form == ROAD


def after_work_on(r: Reach, matter, begun) -> Reach:
    """`r`, or the same not beside their long work where it is done alone on the very thing that work is on (`begun`): nobody carries out a commission they are still reading."""
    return r._replace(beside=False) if r.form == OWN and r.days and matter is not None and matter in begun else r


def take_days(day: int, held: int, days: int, form: str, beside: bool, walks: bool = False) -> tuple:
    """`(the day a thing begins, the first day free after it, the last day long work holds him)`, for one who is free from `day` and held by long work until `held` (0: by none).
    The one reckoning of a person's days, asked by the packer and again at the release. Long work takes the day it begins and holds him for the rest; what may be done beside it is done
    on the next day and makes it that much longer (X4); anything else waits until it ends. What takes no days is done where he stands in them, but for a walk (`walks`, ED-IN-0630),
    which takes him away from the work and so waits for its end, taking no day of its own."""
    if not days:
        return (max(day, held + 1) if walks else day), day, held
    at = day if beside else max(day, held + 1)
    if form == WORK:
        return at, at + 1, at + days - 1
    return at, at + days, held + days if held >= at else held
