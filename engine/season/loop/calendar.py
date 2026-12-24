"""`loop/calendar.py` -- CALENDAR -- barrier 1. `04 §A.2`: owns `Date.fired`, `DocketItem`, `ConveningCondition`; emits `date.fired` / `docket.formed`; token CALENDAR.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.calendar = calendar`, so `SeasonDriver.calendar` IS this
function and `inspect.getsource(SeasonDriver.calendar)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints a CALENDAR `Token`
through `loop/driver.py::mint_token` and passes it as `token`; every gate write below presents
it. This module constructs none and calls no minter -- `tests/test_g2_token.py` fails if it does.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Optional

from ..data.days import MET, WORK, day_after, due_day, stretch_days
from ..data.matrix import Step
from ..queries import world_q
from ..queries.world_q import FIRED_KIND
from ..state.carriers import Event, Person, Underway
from ..state.gate import Token
from ..state.ids import ROOT
from ..trace_log import TRACE



def _reslot(w, item: dict, slot: dict) -> None:
    """v11 CR-56: the waiting `item` TAKES the open `slot`'s place, dated with the slot's `date`, and leaves
    its own -- one docket item per matter, as `open_case`'s fill leaves it. The item moves whole, so no key is
    written into an item another step formed (CR-55's lapse removes an item whole under the same cell)."""
    w.docket[:] = [{**item, "date": slot["date"]} if d is slot else d for d in w.docket if d is not item]


# -- WHAT FALLS DUE ON A DAY (v17 M.D8) -- the acts' token, at the head of each day the driver folds ----------------------
def set_under_way(w, token: Token, p: Person, u: Optional[Underway]) -> None:
    """The one writer of `Person.under_way`. What it replaces with nothing is kept until the stretch's WITNESS has run (`World._ended`)."""
    if u is None:
        w._ended.append((p.id, p.under_way))
    w.write("under_way", token, lambda: setattr(p, "under_way", u), record_kind="Person", fieldname="under_way", driver="Act", actor=p.id)


def fall_due(w, token: Token, day: int, scenes: dict) -> tuple:
    """v17 M.D8: `(the scenes of `day` that can happen, the acts of long work that ends today, {person: days he gives to others from today})`, before the day is folded.

    Someone at work starts nothing else, so a scene of his that cannot be done beside it is left out (a visitor made the work a day longer after he had chosen). Each day he gives to a
    meeting, his own or a visitor's who stands in the same settlement, a fight brought to him included, makes the work that much longer (X4), however many come that day; two meetings of several days that overlap
    are both counted. Work that no longer holds him ends with nothing left (`world_q.at_work`). Work whose last day this is, is handed over to be folded; a watch, folded on its first day, just ends."""
    w.step, w.frozen = Step.RESOLVE, False
    w.discard_caches()
    held = {}
    for p in w.persons.values():
        if p.under_way is None or p.under_way.place is None:        # a journey (M.D1) is held in no place
            continue
        if (u := world_q.at_work(w, p)) is not None:
            held[p.id] = u
        else:
            set_under_way(w, token, p, replace(p.under_way, until=min(p.under_way.until, (w.tick, day - 1))))
            set_under_way(w, token, p, None)
    begins = {sc.actor for sc in scenes.values() if any(a.form == WORK for a in sc.acts)}      # one who begins today may be visited today too
    if not held and not begins:
        return scenes, [], {}
    now, kept, given = (w.tick, day), {}, {}
    for sid, sc in scenes.items():
        if sc.actor in held and held[sc.actor].until >= now:
            reach = world_q.reach_query(w, w.persons[sc.actor], {})
            if not all(reach(a.verb, a.payload, a.via).beside for a in sc.acts):
                continue
            given[sc.actor] = max(given.get(sc.actor, 0), sc.days)
        kept[sid] = sc
        for a in sc.acts:
            other = world_q.other_party(w, a.verb, a.payload) if a.form == MET else None
            if (other in held or other in begins) and other != sc.actor and sc.actor in w.persons and world_q.home_settlement(w, sc.actor) == world_q.home_settlement(w, other):
                given[other] = max(given.get(other, 0), sc.days)
    ends = []
    for pid, u in held.items():
        p = w.persons[pid]
        if u.until >= now and given.get(pid):
            set_under_way(w, token, p, replace(u, until=day_after(w.fixtures, u.until, given[pid])))
        elif u.until <= now:
            if u.act.form == WORK and u.act.id not in w.acts:
                u.act.day = day
                ends.append(u.act)          # `loop/resolve.py::resolve` clears the state as it folds the act
            else:
                set_under_way(w, token, p, None)
    return kept, ends, given


# -- CALENDAR -- barrier 1 -- DECIDES NOTHING (S24) ----------------------
def calendar(self, token: Token, lap: int = 0) -> list[Event]:
    """v17 M.C: CALENDAR OPENS EACH STRETCH. A Date fires in the stretch that holds its day (`data/days.py::due_day`), its Events carrying that day; one overdue from an
    earlier season fires at the first barrier that reaches it, on that stretch's first day. A waiting matter is re-slotted once a season, in the first stretch (M.D6 widens this)."""
    w = self.w
    first, last = stretch_days(w.fixtures, lap)
    w.step = Step.CALENDAR
    TRACE.step("CALENDAR", "enter"); TRACE.barrier(1, "CALENDAR")
    w.discard_caches()
    w._ended.clear()        # v17 M.D8: the works and watches the last stretch ended were read by its WITNESS
    # ⚠ RETURNS ITS OWN EMISSIONS, SO `season()` CAN HAND THEM TO WITNESS BESIDE MATTER'S (IN-29).
    # `World.write` buffers an emission for fan-out ONLY at `Step.MATTER` (`state/world.py`, the
    # `_emitted_by_write` guard, which exists to keep WITNESS's own `claim.deposited` from looping),
    # so CALENDAR's `date.fired` would reach `w.log` and nothing else. The log tail since this mark is
    # exactly what this barrier's writes emitted -- nothing else writes between here and the return.
    _mark = len(w.log)
    for did, d in list(w.dates.items()):
        due = d.get("due_at")
        if d.get("fired") or due is None or (due, due_day(d)) > (w.tick, last):
            continue
        day, _at = (max(first, due_day(d)) if due == w.tick else first), len(w.log)
        vacant = not d.get("holder")
        TRACE.decision(f"date {did} came due", "S24",
                       chose="fire-and-lapse" if vacant else "fire-as-sitting",
                       alternatives=["block until a holder exists", "defer to next season"])
        # ⚠ CHAINED ON THE VENUE, NOT `did` -- `last_emission_of`'s second argument must equal
        # the write's own `subject=`, because it matches `anchor_of(...) == subject` and
        # `anchor_of`'s tier 2 reads back exactly the `subject=` a write passed (`W4`,
        # `state/world.py:1042-1046`). Every MATTER clock this mirrors (`body.changed`/`pid`,
        # `stores.changed`/`yield.taken`/`rid` in `loop/matter.py`) uses the SAME value in both
        # places; chaining on `did` here would look for a prior Event whose subject is `did`,
        # which no `date.fired` Event ever carries (its subject is always the venue) -- so the
        # chain would silently never leave `[ROOT]`, on every date, forever.
        prior = w.last_emission_of(FIRED_KIND, d.get("venue"))
        w.write("Date", token, lambda d=d: d.__setitem__("fired", True),
                record_kind="Date", fieldname="fired", driver="Event",
                emits=FIRED_KIND, subject=d.get("venue"),
                causes=[prior] if prior else [ROOT])
        if not vacant:
            # `04 §A.2` and `write_matrix.yaml`'s (DocketItem, matter) row give CALENDAR `docket.formed`.
            # Chained on the `date.fired` just emitted
            # at this venue, under the same subject, so the antecedent is the firing that put the matter on the docket.
            fired = w.last_emission_of(FIRED_KIND, d.get("venue"))
            w.write("DocketItem", token,
                    lambda did=did: w.docket.append({"date": did, "matter": None}),
                    record_kind="DocketItem", fieldname="matter", driver="Event",
                    emits="docket.formed", subject=d.get("venue"),
                    causes=[fired] if fired else [ROOT])
        self.stamp_day(_at, day)
    if lap:
        TRACE.step("CALENDAR", "leave")
        return w.log[_mark:]
    # -- v11 CR-56: A WAITING MATTER IS RE-SLOTTED (reasons-to-convene §0 line 1, RL1's re-slot step;
    # [ASSUMPTION; medium; Jordan to correct; revert: drop this loop]). No act back-fills a matter already
    # waiting: `open_case` and `carry` both decline a docketed matter, and only `open_case` fills a slot, at
    # the case's opening. So each undated person-matter (`world_q.undated_matters`, oldest first) takes the
    # open slot `world_q.slot_for` finds for it -- the same nearest-sitting walk an opening case takes --
    # the waiting item taking the slot's place and its `date`, the dateless item gone.
    # ⚠ LAYER 1, GRADED CONVENTION (B10-13 Lens B; `04` §A.2:173 gives `loop/calendar` its own state, an R-1 subtree
    # aggregate and the calendar to read): `slot_for` reads a matter person's containment (`place_of`) and
    # `undated_matters` reads items RESOLVE formed. No scan sees the exceedance; it is recorded here, as
    # `loop/witness.py` records each of its own. The write below moves a whole item into the slot, so it
    # changes the item's `date` under the `(DocketItem, matter)` cell and gives the slot the RES-only
    # `arrangement` and `petition` keys; a `(DocketItem, date)` CAL row would be the conformant shape (not
    # taken: unmeasured against the hash).
    # Slots open here (the ones just formed) and wherever a determination emptied one (RESOLVE). One gate
    # write per matter, `docket.formed` at the venue, chained on that venue's firing as the slot's own is.
    # An item the lapse is about to take (MATTER runs next, this tick) is not re-slotted: it would fill a sitting's
    # slot only to leave with it, and the sitting forms no other (B10-13 Phase 3).
    lapsing = {id(i) for i, _ in world_q.lapsing_items(w, w.fixtures.get("docket_lapse"))}
    for item in world_q.undated_matters(w):
        if id(item) in lapsing:
            continue
        slot = world_q.slot_for(w, item["matter"])
        if slot is None:
            continue
        venue = world_q.slot_venue(w, slot)
        fired = w.last_emission_of(FIRED_KIND, venue)
        w.write("DocketItem", token,
                lambda item=item, slot=slot: _reslot(w, item, slot),
                record_kind="DocketItem", fieldname="matter", driver="Event",
                emits="docket.formed", subject=venue,
                causes=[fired] if fired else [ROOT])
    self.stamp_day(_mark, first)
    TRACE.step("CALENDAR", "leave")
    return w.log[_mark:]
