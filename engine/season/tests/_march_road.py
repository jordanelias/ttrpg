"""v17 M.D7: a march is declared one day and fought the day its army comes up, ten days a leg later. A test about the field and not the road folds the act and brings the army up at once."""

from ..data.days import season_days
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..queries import world_q


def comes_up(w, d, depth=2, host=None) -> list:
    """Every army on its road comes up, on the season's last day, and is fought. The Events of it; `[]` where none is on one. The driver's day is put back."""
    if all(world_q.marching(p) is None for p in w.persons.values()):
        return []
    was, d.day = d.day, season_days(w.fixtures)
    out = d.encounter(mint_token(w, WriteClass.ACTS), [], depth, host)
    d.day = was
    return out
