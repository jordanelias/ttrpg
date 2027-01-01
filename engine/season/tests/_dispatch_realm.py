"""THE SHIPPED REALM, WITH THE TWO MARCH SEATS SEATED AS THE ROWS THAT NAME `dispatch` DO (B21.03 fallout; one owner).

A seat holds a remit act iff its row names it (B21.03), and `off_spymaster` and `off_cardinal_prudence` name `[issue]` alone, so the
shipped Spymaster (`p_npc_033`) and Cardinal (`p_npc_013`) no longer hold the `dispatch` that `march` reads, while the fixtures of
the files that import this march them through those seats. Those files observe the march mechanics (the field, the feed, the cohorts),
never who may march, so the one realm they build seats the two grants: the seat's remit gains `dispatch` and the sitting `hold` is
re-stamped through `World._grant_remit(force=True)`, the writer `establish` uses, not a hand-written payload. `offices.yaml` is
untouched (which rows name `dispatch` is ruled); `off_parliamentary_clerk` is left without it (`test_march.py`'s refusal test)."""
from __future__ import annotations

from contextlib import contextmanager

from ..boot.realm import build_realm as _shipped_realm
from ..data.fixtures import DEFAULT_FIXTURES, REALM_SWEEP
from ..harness.flat_fold import flat_fold_fixtures

MARCH_SEATS = (("p_npc_033", "off_spymaster"), ("p_npc_013", "off_cardinal_prudence"))

def armyless_fixtures():
    """B22.33: THE SHIPPED REALM'S FIXTURES AT `armies_at_build: off` (the control), read at call time as `build_realm` reads its own (`DEFAULT_FIXTURES.sweep(*REALM_SWEEP)`: a mark that sets a `DEFAULT_FIXTURES` value, `flat_fold`'s, is covered; `REALM_FIXTURES` is a copy made at import, and
    is not). For a test whose world mints, plants or compares the armies itself; one owner of the sweep."""
    return DEFAULT_FIXTURES.sweep(*REALM_SWEEP).sweep("armies_at_build", "off")


@contextmanager
def undrawn(w):
    """`w` with the task draw off for the length of a `with`, then its own fixtures again: for a MINT that is a test's premise. `create_record` is a drawn task (v12 B26.07; `verb_table.yaml`, the row's `admits_unsaid_note`: a mint folded at shipped fixtures can come out
    `record.spoiled`), and its draw is keyed on an act id hashed from the payload, so a premise left to the draw turns on fields the test does not ask about. The draws the test does ask about run outside the `with`."""
    shipped, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)
    try:
        yield w
    finally:
        w.fixtures = shipped


def realm_seating_dispatch(seed, **kw):
    # B22.33: the shipped realm is made with armies; these files observe the march mechanics on a headcount line (the control, `armies_at_build: off`), so they build it there unless a caller names its own fixtures
    kw.setdefault("fixtures", armyless_fixtures())
    w = _shipped_realm(seed, **kw)
    for pid, seat_id in MARCH_SEATS:
        seat = w.offices[seat_id]
        seat.remit_acts = list(seat.remit_acts) + ["dispatch"]
        held = [t for t in w.persons[pid].tenures if t.kind == "hold" and t.object == seat_id and t.live]
        assert len(held) == 1, f"fixture moved: {pid} no longer sits in {seat_id}; re-read it"
        w._grant_remit(held[0], force=True)
        assert "dispatch" in held[0].granted_acts
    return w


def mend_order(w, giver, man, dest):
    """A `dispatch` payload the fold admits: `man` is sent to `dest` to mend it, on `giver`'s own news that a producing site there is worn (a harbour is built
    there where none stands). `dest` is inside the exercised seat's purview and not where `man` stands, or the fold refuses it."""
    from ..queries import world_q
    from ..state.carriers import Claim, Site
    if dest not in world_q.worn_known(w, w.persons[giver]):
        site = next((s for s in w.sites.values() if s.rung == dest and world_q.SITE_YIELD.get(s.kind)), None)
        if site is None:
            site = w.sites[f"works_{dest}"] = Site(f"works_{dest}", dest, "harbour", condition=40)
        w.persons[giver].ledger.append(Claim(f"c_worn_{site.id}", giver, site.id, world_q.SITE_WORN_PREDICATE, 40, w.tick, "firsthand", 100, "own"))
    return {"subject": man, "dest": dest, "deed": "mend"}
