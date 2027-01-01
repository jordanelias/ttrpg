"""`decision/` -- the `budget` member of `04_CODE_ARCHITECTURE.md` §A.2 (the `decision/` row).

`budget`, and the body-band penalty it applies. §A.2's table lists `budget` in `decision/`'s
members row (`04:133`) AND in its "may read" column -- both hold at once, not a contradiction: it
is a `decision/` member whose output `choose` reads, exactly as a `decision/` file's "may read"
column licenses.

AX-2 binds every file under `decision/`: no `World`, as an import, a name, an attribute or a
string. Enforced BY PATH over this directory (`04 §E.1`).
"""

from __future__ import annotations

from typing import Any, Callable, Iterable, Optional

from ..data.days import FIRST_DAY, MET, REPLY, ROAD, SITTING, SMALL, TALK, WROTE, Reach, season_days
from ..data.verbs import aimed_at, reach_of
from ..state.carriers import Act, Person, View, effort_of
from ..trace_log import TRACE


def budget(p: Person, v: View, k: int, fx: "Fixtures") -> int:
    """S26 / `H-28`: `budget : (Person, View) -> int`, PERSON-SIDE, NO WORLD. Returns SCENE
    ACTIONS, per Jordan's 2026-09-02 ruling. v17 M.C: asked once for each of his counts (`k` `scene_budget`: the meetings and fights he may
    start in a season; `k` `written_budget`: his written pieces), since a wound narrows both alike (and `k` `small_meetings`, v19 FREE WORDS).

    ⚠ IT READS ITS OWN ARGUMENTS, NOT AN INJECTED FIXTURE (a returned fixture is the FIELD S26.3
    forbids). S26 types it with no `World`, and S26.3 says it varies by condition and distance
    (its "office" clause is superseded by `04` §A.3 row 15, below). Distance is not here: a journey costs the days of its road, and a man on it is asked nothing
    (v17 M.D1). `(Person, body)` is a Part D row on Person, and it reads no
    tenure (B43.01: no seat buys a scene). That is PLAN §3.3's SMALLER AMENDMENT,
    and taking it is what lets `:634`'s "the ONE non-decision function permitted a `World`" stay
    true -- V2 §F3 took the larger one and made `budget` a second such function.

        budget = base - condition_penalty(own body band)

    No seat buys a scene (`04` §A.3 row 15): a seat's capacity is its establishment.

    `condition_penalty` COUNTS BANDS on the `band_floors["body"]` table the site gate already
    uses -- `H-38` closed with "`Site.condition` is the model", so this spends that closure
    rather than inventing a second band scheme. Floor of 1: a wounded duke gets fewer scenes,
    and a dying one still gets one, because a budget of 0 would delete the person from the
    season silently rather than narrowing them (S26.3's triage is the point).

    `k` remains the injected base so the sweep site is unchanged.

    ⚠ `fx` IS NOT A WORLD, and the distinction is the one L2 actually draws. A `World` is other
    people's state -- persons, rungs, sites, the tenure store -- and reading it person-side is
    what L2 forbids. `Fixtures` is the PARAMS REGISTRY: flat numbers, no entity, identical for
    every person in the season, and #353 §22 assigns them to `params` precisely so they are
    not world state. `k` was already one of them, handed in by the driver; `fx` generalises
    that rather than widening it. The AST proof below tests for a `World` ANNOTATION, so it
    would catch a real regression here and correctly passes this."""
    TRACE.query("budget", "person")
    b = k
    b -= body_band_penalty(p, fx)
    return max(1, b)


def bands_below(value, floors) -> int:
    """HOW MANY OF `floors` `value` IS BELOW: the one reading of a person-side band, order-free. Read by
    `body_band_penalty` (the body's operations) and `loop/matter.py::_standing_crossings` (the standing
    gap's bands, `H-223`)."""
    return sum(1 for f in floors if value < f)


def body_band_penalty(p: Person, fx: "Fixtures") -> int:
    """How many bands `p`'s body has fallen below the top, on `band_floors["body"]`.

    PERSON-SIDE: it reads `p.body` and a params table, never a World. `H-38` closed with *"the
    answer is YES -- `Site.condition` is the model"*, and this is that closure SPENT: the same
    floors table, the same "a band is a floor you are at or above" reading, one kind lower. A
    second band scheme would have been the invention `H-38` was closed to avoid.

    Returns 0 at full operations and rises by one per band crossed, so the order is FIXED and
    the narrowing is monotone -- which is the property `P32` names."""
    floors = fx.get("band_floors")["body"]
    # Descending, so "the top band" is unambiguous and the count is the number of floors passed.
    return bands_below(p.body, floors.values())


class Allowance(int):
    """v17 M.C: WHAT A PERSON MAY STILL DO, the answer to `ask_budget()`. It IS the number of meetings that cost a scene he may still start this season, as the budget has always been one
    number, and carries the rest: `wrote`, the written pieces he has left; `talks`, the small meetings (v19 FREE WORDS); `day`, his first free day; `last`, the last day of this stretch, after which nothing begins; `end`, the
    last day of the season, which nothing but long work may run past; `held`, the last day the long work he is in holds him (0: he is in none; past `end` it is the next season's, M.D8),
    all counted over the days he has free, as if those promised (v17 M.D3) were not there; and two questions he may ask, `reach(verb, payload, via)`, how an act would
    reach (`data/days.py::Reach`), and `done(verb, payload, via)`, whether he has done it already this season or been refused it with nothing new heard since. `court`: the place of a sitting he is called to and must set out for now,
    or be late; `away`: he is on his way to one, and may choose only what he will do at it (v17 M.D6); `named`: a sitting he called others to is still to come.

    Person-side: it holds numbers and two bound queries, as `View.odds` does, and no World. A plain number handed to `pack_scenes` reads as `of` has it."""

    def __new__(cls, met: int, *, wrote: int, day: int, last: int, end: int, held: int = 0, reach: Optional[Callable[..., Reach]] = None,
                done: Optional[Callable[..., bool]] = None, court: Optional[str] = None, away: bool = False, named: bool = False, talks: Optional[int] = None) -> "Allowance":
        self = super().__new__(cls, met)
        self.wrote, self.day, self.last, self.end, self.held = wrote, day, last, end, held
        self.talks = int(met) if talks is None else talks       # a hand-built allowance: as many small meetings as scenes
        self.reach = reach or row_reach
        self.court, self.away, self.named = court, away, named
        self.done = done or (lambda verb, payload, via: False)
        return self

    def left(self) -> dict:
        """What he has left to begin, `{form: n}` by `data/verbs.py::spends_form`."""
        return {MET: int(self), TALK: self.talks, WROTE: self.wrote}

    @classmethod
    def of(cls, n: Any, fx: "Fixtures") -> "Allowance":
        """`n` itself, or a plain number read as that many meetings with a whole season of days and written pieces before him."""
        if isinstance(n, cls):
            return n
        return cls(int(n), wrote=fx.get("written_budget"), day=FIRST_DAY, last=season_days(fx), end=season_days(fx))


def row_reach(verb: str, payload: Any, via: Optional[str]) -> Reach:
    """How an act reaches read off its row alone, as if whoever it is with stood beside him and was not under him: what a hand-built allowance answers."""
    return reach_of(verb, other=aimed_at(verb, payload), via=via)


def first_reply(r: Reach, matter: Any, answered: set) -> Reach:
    """`r`, or one of his five written pieces where it would be a second answer to one person on one matter (X5: the FIRST reply is free). `answered` holds the `(person, matter)`
    pairs he has answered in this stretch, which the letters read at its start (`queries/world_q.py::letters_sent`) cannot."""
    return r._replace(form=WROTE) if r.form == REPLY and (r.other, matter) in answered else r


def days_taken(acts: Iterable[Act], reaches: Iterable[Reach]) -> int:
    """THE DAYS ONE SCENE TAKES: a meeting, a sitting or a day about a place (v17 M.D9), those of the longest thing done in it; anything else, the sum of its acts'. In the second kind an act done with
    effort takes its days once more per slot of it, since it has no other slot to spend; on a journey, one day more per slot, whatever its road [ASSUMPTION; Jordan to correct]."""
    acts, reaches = list(acts), list(reaches)
    if any(r.form in (MET, SITTING, SMALL) for r in reaches):
        return max(r.days for r in reaches)
    return sum(r.days + effort_of(a) if r.form == ROAD else r.days * (1 + effort_of(a)) for a, r in zip(acts, reaches))
