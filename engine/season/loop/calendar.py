"""`loop/calendar.py` -- CALENDAR -- barrier 1. `04 §A.2`: owns `Date.fired`, `DocketItem`, `ConveningCondition`; emits `date.fired` / `docket.formed`; token CALENDAR.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.calendar = calendar`, so `SeasonDriver.calendar` IS this
function and `inspect.getsource(SeasonDriver.calendar)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints a CALENDAR `Token`
through `loop/driver.py::mint_token` and passes it as `token`; every gate write below presents
it, but for `fall_due` (v17 M.D3), which the driver hands the ACTS token at the head of each day it folds. This module constructs none and calls no minter -- `tests/test_g2_token.py` fails if it does.
"""

from __future__ import annotations

from dataclasses import replace

from ..data.days import YES, due_day, stretch_days
from ..data.matrix import Step
from ..data.rosters import APPROACH_LAPSED
from ..data.requires import Observation
from ..data.verbs import act_key
from ..queries import world_q
from ..queries.world_q import FIRED_KIND
from ..state.carriers import Asked, Event, Scene, in_custody, subject_of
from ..state.gate import Token
from ..state.ids import H, ROOT
from ..trace_log import TRACE



def _reslot(w, item: dict, slot: dict) -> None:
    """v11 CR-56: the waiting `item` TAKES the open `slot`'s place, dated with the slot's `date`, and leaves
    its own -- one docket item per matter, as `open_case`'s fill leaves it. The item moves whole, so no key is
    written into an item another step formed (CR-55's lapse removes an item whole under the same cell)."""
    w.docket[:] = [{**item, "date": slot["date"]} if d is slot else d for d in w.docket if d is not item]


# -- CALENDAR -- barrier 1 -- DECIDES NOTHING (S24) ----------------------
def calendar(self, token: Token, lap: int = 0) -> list[Event]:
    """v17 M.C: CALENDAR OPENS EACH STRETCH. A Date fires in the stretch that holds its day (`data/days.py::due_day`), its Events carrying that day; one overdue from an
    earlier season fires at the first barrier that reaches it, on that stretch's first day. A waiting matter is re-slotted once a season, in the first stretch (M.D6 widens this)."""
    w = self.w
    first, last = stretch_days(w.fixtures, lap)
    w.step = Step.CALENDAR
    TRACE.step("CALENDAR", "enter"); TRACE.barrier(1, "CALENDAR")
    w.discard_caches()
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


# -- WHAT WAS SET FOR A DAY, ON THAT DAY (v17 M.D3) -----------------------
def due_days(w, first: int, last: int) -> set:
    """The days of this season from `first` to `last` on which something falls due (`fall_due`), so the driver folds them whether or not anybody acts on them."""
    return {b["day"] for b in w.booked if b["season"] == w.tick and first <= b["day"] <= last}


def fall_due(self, token: Token, day: int) -> tuple:
    """`(events, scenes)`: what had been set for `day` of this season and falls on it, called by the driver at the head of each day it folds, with the ACTS token: the Events of it, for the
    log and for WITNESS, and the Scenes to be folded with the day's own.

    A MEETING PUT OFF TO THIS DAY (`World.booked`) is held: its acts are minted again as this day's, and it is one of the asker's five from now and not before. Where either of the two has
    died, is in custody, or does not stand where the other does, it lapses: `approach.lapsed`, which carries who was missing and why, spends nothing and takes no day."""
    w = self.w
    due = [b for b in w.booked if (b["season"], b["day"]) == (w.tick, day)]
    if not due:
        return [], []
    w.step, w.frozen = Step.RESOLVE, False          # barrier 3's own writes, a moment before RESOLVE opens the day: a departure from `04` §A.2's row for this module, whose token is CALENDAR's (CONVENTION)
    w.write("booked", token, lambda: w.booked.__setitem__(slice(None), [b for b in w.booked if b not in due]),
            record_kind="Booking", fieldname="day", driver="Event")
    events, scenes = [], []
    for b in due:
        asking, asker, asked = w.acts.get(b["act"]), b["asker"], b["asked"]
        missing = [(who, why) for who in (asked, asker) if (why := _not_there(w, who))]
        if not missing and not world_q.stand_together(w, asker, asked):
            missing = [(asked, "elsewhere")]
        if missing:
            read = tuple(o for who, why in missing for o in ((Observation(who, APPROACH_LAPSED, why),)
                                                             + ((Observation(who, "exists:Person", 0),) if why == "dead" else ())))
            e = Event(H(w.world_seed, w.tick, asker, f"{APPROACH_LAPSED}:{asking.id}"), APPROACH_LAPSED, [], [asking.id], w.tick, observed=read)
            self.act_of[e.id], self._asked[e.id] = asking, asked
            events.append(e)
            continue
        was = w.acts.scene_of(asking.id)
        sid = H(w.world_seed, w.tick, asker, f"scene:booked:{asking.id}")
        acts = [replace(a, id=H(w.world_seed, w.tick, asker, f"act:{a.verb}:{act_key(a.verb, subject_of(a), a.payload)}:d{day}"), scene=sid, day=day, prompt=None)
                for a in b["acts"]]
        scenes.append(Scene(sid, asker, acts, occasion=None if was is None else was.occasion, day=day, days=b["days"],
                            asked=Asked(asked, YES, (w.tick, day), b["days"])))
    return events, scenes


def _not_there(w, pid: str) -> str:
    """Why a person cannot be met at all: dead, or held; "" where they can."""
    p = w.persons.get(pid)
    return "dead" if p is None else "held" if in_custody(p.tenures) else ""
