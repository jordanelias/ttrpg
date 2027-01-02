"""`loop/calendar.py` -- CALENDAR -- barrier 1. `04 §A.2`: owns `Date.fired`, `DocketItem`, `ConveningCondition`; emits `date.fired` / `docket.formed`; token CALENDAR.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.calendar = calendar`, so `SeasonDriver.calendar` IS this
function and `inspect.getsource(SeasonDriver.calendar)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2).** `SeasonDriver.season` mints a CALENDAR `Token`
through `loop/driver.py::mint_token` and passes it as `token`; every gate write below presents
it, but for `fall_due` (v17 M.D3) and `work_due` (v17 M.D8), which the driver hands the ACTS token at the head of each day it folds. This module constructs none and calls no minter -- `tests/test_g2_token.py` fails if it does.
"""

from __future__ import annotations

from dataclasses import replace

from ..data.days import FIRST_DAY, MET, NO_END, SITTING, WORK, YES, day_after, day_from, due_day, stretch_days
from ..data.days import REPLY
from ..data.matrix import Step
from ..data.requires import Observation
from ..data.rosters import ARMY_PASSED, APPROACH_LAPSED, MOTION_LAPSED, SITTING_PUT_OFF, SITTING_UNKEPT, VOTE_UNCAST
from ..queries import world_q
from ..queries.world_q import FIRED_KIND
from ..state.carriers import Act, Asked, Event, Scene, in_custody, subject_of
from ..state.gate import Token, held_by_name, seat_faction
from ..state.ids import H, ROOT
from ..trace_log import TRACE
from .deliberate import id_on_day
from .effects_shared import set_under_way
from .effects_migration import arrival, turning_back
from .effects_economy import deliveries, on_the_road



def _draw_up_lists(w, token: Token, first: int, lapsing: set) -> None:
    """v19 COURT (D2): THE LIST OF A CALLED COURT IS ITS DOCKET ITEMS. Each item on no court (`world_q.undrawn`: no date, or a court that is over) whose matter a court still to sit lists
    (`Date["list"]`, drawn when it was called) takes that court's date; a case opened after the call waits for the next one [ASSUMPTION; D2 would add it to a court already called that both sides can still reach, which needs a second summons and is not built], whose summons it can be in."""
    pending = [(k, d) for k, d in w.dates.items() if not d.get("fired") and d.get("list")]
    for item in list(w.docket) if pending else ():
        matter = item.get("matter")
        if matter is None or not world_q.undrawn(w, item, (w.tick, first)):
            continue
        new = next((k for k, d in pending if matter in d["list"]
                    and world_q.stored_court(w, matter) in (None, d["venue"]) and world_q.bringer_of(w, matter) in (None, *d["called"])), None)      # the list names a person: this case, not a later one of theirs
        if new is None:
            continue
        if id(item) in lapsing:       # an item the lapse is about to take (MATTER runs next) is not listed
            continue
        said = w.last_emission_of(world_q.SCHEDULED_KIND, new)
        d = w.dates[new]
        keys = {"date": new}
        old = w.dates.get(item.get("date")) or {}
        lent = old.get(world_q.DOCKET_RIG) and (item.get(world_q.DOCKET_ARRANGER), item.get(world_q.DOCKET_RIG)) == (old.get(world_q.DOCKET_ARRANGER), old.get(world_q.DOCKET_RIG))      # the rig of the court it was on, which goes with that court
        if lent or (d.get(world_q.DOCKET_RIG) and not item.get(world_q.DOCKET_RIG)):      # B24p.24: an opener who rigged nothing leaves the forum to the one who called the court, where he rigged it
            keys.update({world_q.DOCKET_ARRANGER: d.get(world_q.DOCKET_ARRANGER, item.get(world_q.DOCKET_ARRANGER)), world_q.DOCKET_RIG: float(d.get(world_q.DOCKET_RIG, 0.0))})
        w.write("DocketItem", token, lambda item=item, keys=keys: item.update(keys),
                record_kind="DocketItem", fieldname="matter", driver="Event",
                emits="docket.formed", subject=d["venue"], causes=[said] if said else [ROOT])


def _reslot(w, item: dict, slot: dict) -> None:
    """v11 CR-56: the waiting `item` TAKES the open `slot`'s place, dated with the slot's `date`, and leaves
    its own -- one docket item per matter, as `open_case`'s fill leaves it. The item moves whole, so no key is
    written into an item another step formed (CR-55's lapse removes an item whole under the same cell)."""
    w.docket[:] = [{**item, "date": slot["date"]} if d is slot else d for d in w.docket if d is not item]


# -- LONG WORK (v17 M.D8) -- the ACTS token, at the head of each day the driver folds: `fall_due`'s departure from `04` §A.2's row for this module, and for its reason (CONVENTION) ------
NO_DAY = (-1, FIRST_DAY)      # of a Date that does not say when it was named (one the world was built with)


def work_due(w, token: Token, day: int, scenes: dict, lent: dict) -> tuple:
    """v17 M.D8: `(the scenes of `day` that can happen, the acts of long work that ends today, {person: days he gives to others from today})`, before the day is folded.

    Someone at work starts nothing else, so a scene of his that cannot be done beside it is left out (a visitor made the work a day longer after he had chosen). Each day he gives to a
    meeting, his own or a visitor's who stands in the same settlement, a fight brought to him included, or to a court that calls him there, makes the work that much longer (X4), however many come that day and however their
    meetings overlap: `lent` is `{person: the days of this season he has already given}`, kept by the driver and added to here. Work that no longer holds him ends with nothing left (`world_q.at_work`). Work whose last day this is, is handed over to be folded; a watch, folded on its first day, just ends."""
    w.step, w.frozen = Step.RESOLVE, False
    w.discard_caches()
    w._last_watch.clear()
    scenes = {sid: sc for sid, sc in scenes.items() if all(a.form != SITTING or world_q.sits_today(w, subject_of(a), day) for a in sc.acts)}       # nobody is heard at a court that is not held (`_without_their_caller`)
    held = {}
    for p in w.persons.values():
        if p.under_way is None or p.under_way.place is None:        # a journey (M.D1) is held in no place
            continue
        if (u := world_q.at_work(w, p)) is not None:
            if u.until != NO_END:           # a siege (M.D7) bars its commander from nothing, and no visit moves an end it has not
                held[p.id] = u
        else:
            set_under_way(w, token, p, replace(p.under_way, until=min(p.under_way.until, (w.tick, day - 1))))
            set_under_way(w, token, p, None)
    sits = {pid: world_q.courts_of(w, w.persons[pid], (w.tick, day)) for pid in held}
    begins = {sc.actor for sc in scenes.values() if any(a.form == WORK for a in sc.acts)}      # one who begins today may be visited today too
    now, kept, given = (w.tick, day), {}, {}
    opened = max(first for first, _last in (stretch_days(w.fixtures, n) for n in range(int(w.fixtures.get("season_laps")))) if first <= day)
    fresh = {d["caller"] for d in w.dates.values() if d.get("named_at", NO_DAY) >= (w.tick, opened)}       # who has named a day in this stretch
    for pid, courts in sits.items():
        if held[pid].until >= now and any(when == now for _did, when in courts):          # he sits in the court of the place he works in, whether or not he judges anything there
            given.setdefault(pid, set()).update(range(day, day + world_q.COURT_DAYS))
    calls: dict = {}        # who calls a sitting today: `[(the soonest its day could be, its venue), ...]`
    for sc in scenes.values():
        for a in sc.acts:
            calls.setdefault(sc.actor, []).extend(world_q.day_to_be_named(w, a, now))
    for sid, sc in scenes.items():
        # Long work or a journey chosen before he had named a day, which would keep him from it, waits: he weighs the two when he next chooses (`choose.road_to_court`).
        named = calls.get(sc.actor, []) + (world_q.days_named(w, sc.actor) if sc.actor in fresh else [])
        if named and any(world_q.keeps_from(w, sc.actor, a.form, a.verb, a.payload, now, sc.days, named) for a in sc.acts):
            continue
        if sc.actor in held and held[sc.actor].until >= now:
            reach = world_q.reach_query(w, w.persons[sc.actor], {}, sits[sc.actor])
            if not all(reach(a.verb, a.payload, a.via).beside for a in sc.acts):
                continue
            given.setdefault(sc.actor, set()).update(range(day, day + sc.days))
        kept[sid] = sc
        # Whoever gave him the day is counted with him: one who was asked and said yes, or one a fight is brought to, who is not asked.
        others = [] if sc.actor not in w.persons else ([sc.asked.who] if sc.asked.said == YES else []) if sc.asked is not None else [        # a visitor who died before the day gives nobody one
            world_q.other_party(w, a.verb, a.payload) for a in sc.acts if a.form == MET]
        for other in others:
            if (other in held or other in begins) and other != sc.actor and other in w.persons and world_q.stand_together(w, sc.actor, other):
                given.setdefault(other, set()).update(range(day, day + sc.days))
    for pid, days in given.items():
        given[pid] = len(days - lent.setdefault(pid, set()))
        lent[pid] |= days
    ends = []
    for pid, u in held.items():
        p = w.persons[pid]
        longer = day_after(w.fixtures, u.until, given.get(pid, 0))
        if world_q.keeps_from(w, pid, WORK, u.act.verb, None, longer, 1, world_q.days_named(w, pid)):      # one who would then be late for a day they called makes up the hours instead
            longer = u.until
        if u.until >= now and longer != u.until:
            set_under_way(w, token, p, replace(u, until=longer))
        elif u.until <= now:
            if u.act.form == WORK and u.act.id not in w.acts:
                ends.append(replace(u.act, day=day))          # `loop/resolve.py::resolve` clears the state as it folds the act
            else:
                w._last_watch.add(u.act.id)                   # it lasts through today (`epistemic.py::_watches`)
                set_under_way(w, token, p, None)
    return kept, ends, given


# -- CALENDAR -- barrier 1 -- DECIDES NOTHING (S24) ----------------------
def calendar(self, token: Token, lap: int = 0) -> list[Event]:
    """v17 M.C: CALENDAR OPENS EACH STRETCH. A Date fires in the stretch that holds its day (`data/days.py::due_day`), its Events carrying that day; one overdue from an
    earlier season fires at the first barrier that reaches it, on that stretch's first day. A waiting matter is re-slotted when one does, and at the season's opening."""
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
    lapsing = {id(i) for i, _ in world_q.lapsing_items(w, w.fixtures.get("docket_lapse"))}
    _draw_up_lists(w, token, first, lapsing)
    for did, d in list(w.dates.items()):
        due = d.get("due_at")
        if d.get("fired") or due is None or (due, due_day(d)) > (w.tick, last):
            continue
        if "list" in d and not world_q.list_waits(w, did, lapsing):       # v19 COURT: nothing on its list is left -- it closes and does not sit
            w.write("Date", token, lambda d=d: d.update(fired=True, closed=True), record_kind="Date", fieldname="fired", driver="Event")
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
        if not vacant and "list" not in d:       # v19 COURT: a called court has its list, drawn above; only a date nobody called opens an empty slot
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
    if lap and len(w.log) == _mark:         # v17 M.D6: a waiting matter is re-slotted whenever a date comes due, and at the season's opening, when a slot emptied since may take it
        TRACE.step("CALENDAR", "leave")
        return []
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
    """The days of this season from `first` to `last` on which something falls due (`fall_due`, `work_due`), so the driver folds them whether or not anybody acts on them."""
    ends = (day_from(w.fixtures, w.tick, p.under_way.until) for p in w.persons.values() if p.under_way is not None)       # v17 M.D8: the last day of long work
    meets = (day for p in w.persons.values() for day in world_q.gives_way(w, p))                   # the day an army on its road meets an enemy's
    sits = (when[1] for p in w.persons.values() if world_q.held_until(w, p) for _did, when in world_q.courts_of(w, p, (w.tick, first)) if when[0] == w.tick)         # a court calls a man from his long work for its days
    motions = (due_day(d) for d in w.dates.values() if "named_by" in d and not d.get("closed") and d["due_at"] == w.tick)     # v19 MOTION: a motion's day is folded to count it, and a court's to see whether its caller came
    lands = (due[1] for _sent, _act, due in on_the_road(w) if due is not None and due[0] == w.tick)      # v19 TRANSFER: the day goods are due
    passes = (day for day, _town, _act in world_q.passes(w))                     # v19: the day an army comes to a town on its road
    owed = (first,) if world_q.choosings_owed(w) or any("chosen" in d or d["due_at"] < w.tick for d in world_q.choosings(w)) else ()      # ED-FA-0178: the electors of an empty seat are called together as soon as one of them knows
    return {day for day in (*owed, *(b["day"] for b in w.booked if b["season"] == w.tick), *ends, *meets, *passes, *sits, *motions, *lands) if first <= day <= last}


def fall_due(self, token: Token, day: int) -> tuple:
    """`(events, scenes)`: what had been set for `day` of this season and falls on it, called by the driver at the head of each day it folds, with the ACTS token: the Events of it, for the
    log and for WITNESS, and the Scenes to be folded with the day's own.

    A MEETING PUT OFF TO THIS DAY (`World.booked`) is held: its acts are minted again as this day's, and it is one of the asker's five from now and not before. Where either of the two has
    died, is in custody, or does not stand where the other does, it lapses: `approach.lapsed`, which carries who was missing and why, spends nothing and takes no day."""
    w = self.w
    due = [b for b in w.booked if (b["season"], b["day"]) == (w.tick, day)]
    unkept = _without_their_caller(self, token, day)
    events, scenes = _motions(self, day)
    chosen, called = _choosings(self, token, day)
    events, scenes = unkept + events + chosen, scenes + called
    if not due:
        return events, scenes
    w.step, w.frozen = Step.RESOLVE, False          # barrier 3's own writes, a moment before RESOLVE opens the day: a departure from `04` §A.2's row for this module, whose token is CALENDAR's (CONVENTION)
    w.write("booked", token, lambda: w.booked.__setitem__(slice(None), [b for b in w.booked if (b["season"], b["day"]) != (w.tick, day)]),
            record_kind="Booking", fieldname="day", driver="Event")
    for b in due:
        asking, asker, asked = w.acts.get(b["act"]), b["asker"], b["asked"]
        missing = [(who, "held") for who in (asked, asker) if who in w.persons and in_custody(w.persons[who].tenures)] or world_q.missing_from(w, asker, asked, b["at"])
        if missing:
            e = Event(H(w.world_seed, w.tick, asker, f"{APPROACH_LAPSED}:{asking.id}"), APPROACH_LAPSED, [], [asking.id], w.tick, observed=world_q.lapse_reads(missing))
            self.act_of[e.id], self._asked[e.id] = asking, asked
            events.append(e)
            continue
        sid = H(w.world_seed, w.tick, asker, f"scene:booked:{asking.id}")
        acts = [replace(a, id=id_on_day(a, day, w), scene=sid, day=day, prompt=None)
                for a in b["acts"]]
        papers = {f"rec:{was.id}": f"rec:{now.id}" for was, now in zip(b["acts"], acts)}      # a paper drawn in this meeting goes by its maker's new id (`deliberate.py::_qualify_by_day`)
        for a in acts:
            if isinstance(a.payload, dict) and a.payload.get("subject") in papers:      # in place: the payload is the handle the instruments trace an act by
                a.payload["subject"] = papers[a.payload["subject"]]
        scenes.append(Scene(sid, asker, acts, occasion=b["occasion"], forgone=b["forgone"], day=day, days=b["days"],
                            asked=Asked(asked, YES, (w.tick, day), b["days"])))
    return events, scenes


def _tell(self, kind: str, did: str, d: dict, who, observed: tuple = ()) -> list:
    """One Event of `kind` for each of `who`, about the Date `d`, citing the act that named its day (`loop/witness.py` hands each theirs)."""
    w, asking, out = self.w, self.w.acts.get(d["named_by"]), []
    for pid in dict.fromkeys(who):
        e = Event(H(w.world_seed, w.tick, pid, f"{kind}:{did}"), kind, [], [asking.id], w.tick, observed=observed)
        self.act_of[e.id], self._asked[e.id] = asking, pid
        out.append(e)
    return out


def _without_their_caller(self, token: Token, day: int) -> list:
    """THE SITTINGS OF `day` THAT CANNOT BE HELD AS THEY WERE CALLED: the caller is not there, or has lost the seat they called it through, or nobody who came may judge (a man called one over his own case).
    A court another judge has come to is held by them; a plot's motion is brought by its mover or not at all. Else a caller who could not come names it a new day, once (`world_q.PUT_OFF_FOR`), and word of
    the first day is word of the new one (`world_q.tells_of_sitting`); one who chose to be elsewhere, or cannot say when they will be free, does not, and its matters wait for another court. All who had heard
    of it learn which, and why. [ASSUMPTION; Jordan to correct: put off once, to the first day they can be reckoned to keep]"""
    w, out = self.w, []
    for did, d in list(w.dates.items()):
        if "named_by" not in d or d.get("closed") or (d["due_at"], due_day(d)) != (w.tick, day) or world_q.for_parliament(w, d) or d.get("choosing"):      # nor does a choosing wait on whoever called it
            continue
        caller, why = d["caller"], world_q.why_absent(w, d)
        matters = [i for i in w.docket if i.get("date") == did and i.get("matter") is not None]
        bench = {i["matter"]: world_q.judges_at(w, did, i["matter"]) for i in matters}
        judges = {x for there in bench.values() for x in there}
        if judges and not all(bench.values()):       # asked before the day's meetings are taken up: one who agreed to meet somebody today is not at the court
            w.step, w.frozen = Step.RESOLVE, False
            w.write("Date", token, lambda d=d, bench=bench: d.update(unheard=tuple(m for m, there in bench.items() if not there)), record_kind="Date", fieldname="due_at", driver="Act", actor=caller)
        if caller in judges or (why is None and (judges or d.get("motion"))) or ("list" in d and not matters):       # held as it was called, or nothing is left to hear
            continue
        why, later = why or "no_judge", None
        kind = SITTING_UNKEPT
        if not judges and why in world_q.PUT_OFF_FOR and "adjourned_from" not in d:
            kind = SITTING_PUT_OFF
            due = world_q.first_court_day(w, caller, world_q.earliest_sitting(w, caller, d["venue"], (w.tick, day), list(d["called"])), d["venue"])
            # roster-exempt: MECHANISM -- a Date's own field names, the shape `_eff_convene` writes.
            later = {**d, "id": H(w.world_seed, w.tick, caller, f"put_off:{did}"), "due_at": due[0], "due_day": due[1], "fired": False, "adjourned_from": (did,)}
        told = [x for x in d["called"] if world_q._heard_of_court(w, x, did)]
        if not judges:
            def close(d=d, later=later, matters=matters) -> None:
                d["closed"] = True
                if later is not None:
                    w.dates[later["id"]] = later
                    for item in matters:
                        item["date"] = later["id"]
            w.step, w.frozen = Step.RESOLVE, False          # as `fall_due`'s own writes; and under `Date.due_at`'s row, whose act is the caller's own of calling it (CONVENTION: nobody acts today)
            w.write("Date", token, close, record_kind="Date", fieldname="due_at", driver="Act", actor=caller)
            w.discard_caches()
        out += _tell(self, kind, did, d, told, world_q.lapse_reads([(caller, why)], kind))
    return out


def _choosings(self, token: Token, day: int) -> tuple:
    """ED-FA-0182: `(events, scenes)` of the seats whose holder is chosen by voices. Their electors are called together as soon as one of them knows the seat is empty (`world_q.choosings_owed`), by a `motion` act of the longest-sitting of them.
    AT THE HEAD OF THE DAY THE VOICES ARE COUNTED and written on the Date, so that nothing done later that day changes them. Whoever was chosen takes the seat by a `succeed` act of their own, that day or, from the road, on the first folded day they are off it.
    Neither act has a `form`, so neither spends anybody's five: custom asks for both. A day no elector came to, or whose chosen can no longer take the seat, is `motion.lapsed`, learned by those called, and they are called again."""
    w, events, out = self.w, [], []

    def mint(who: str, verb: str, payload: dict) -> Act:
        sid = H(w.world_seed, w.tick, who, f"scene:choosing:{day}:{payload['subject']}")
        act = Act(H(w.world_seed, w.tick, who, f"act:choosing:{day}:{verb}:{payload['subject']}"), who, verb, payload=payload, day=day, scene=sid)
        out.append(Scene(sid, who, [act], day=day))
        return act

    def mark(d: dict, **what) -> None:      # as `_without_their_caller` closes a court nobody kept
        w.step, w.frozen = Step.RESOLVE, False
        w.write("Date", token, lambda: d.update(what), record_kind="Date", fieldname="due_at", driver="Act", actor=d["caller"])
        w.discard_caches()
    for seat, caller in world_q.choosings_owed(w):
        mint(caller, "motion", {"subject": seat})
    for d in world_q.choosings(w):
        if (d["due_at"], due_day(d)) > (w.tick, day):
            continue
        if "chosen" not in d and not held_by_name(w, d["choosing"]):
            winner, voices, reasons = world_q.the_choice(w, d["id"])
            if winner is not None:
                mark(d, chosen=winner, voices=voices, reasons=reasons, votes={x: "for" if v == winner else "against" for x, v in voices.items()})
        winner = d.get("chosen")
        if winner is None or held_by_name(w, d["choosing"]) or not world_q.electable(w, winner, d["choosing"]):
            mark(d, closed=True)
            events += _tell(self, MOTION_LAPSED, d["id"], d, d["called"])
        elif w.persons[winner].under_way is None or w.persons[winner].under_way.place is not None:
            mint(winner, "succeed", {"subject": d["choosing"], world_q.MOTION_KEY: d["id"]})
    return events, out


def _motions(self, day: int) -> tuple:
    """v19 MOTION: `(events, scenes)` of the motions named for `day`. A Scene is the `motion` act that counts one (`_eff_motion`): the mover's, or, for Parliament's, that of whoever presides, whether or not the mover is
    there; it has no `form`, so it spends nobody's five. The calendar draws nothing and chooses nothing. A day that cannot be counted -- the holder out of the seat, the plot over, its mover dead, held or still
    on the road; a leave no longer lacked; nobody free to preside -- is `motion.lapsed`, learned by the mover and by everyone in the plot, so no named day ends in silence. Each holder of towns with nobody named to vote for
    them is told the count went on without them (`vote.uncast`)."""
    w, events, out = self.w, [], []
    for did, d in w.dates.items():
        if not d.get("motion") or d.get("closed") or (d["due_at"], due_day(d)) != (w.tick, day):
            continue
        parliament = world_q.for_parliament(w, d)
        counter, via = (world_q.presiding(w, did) or (None, None)) if parliament else (d["caller"], None)
        count = None if counter not in w.persons else Act(H(w.world_seed, w.tick, counter, f"act:motion:{did}:count"), counter, "motion", payload={"subject": d["against"], world_q.MOTION_KEY: did}, via=via, day=day)
        if parliament:
            stands = count is not None and world_q.question_stands(w, d)
        else:
            stands = (count is not None and not in_custody(w.persons[counter].tenures) and not world_q.on_road(w.persons[counter], count) and world_q.motion_record(w, d["seat"], d["against"]) is not None
                      and world_q.plot_joined(w, w.persons[counter], d["against"]) is not None)
        if not stands:
            events += _tell(self, MOTION_LAPSED, did, d, (d["caller"], *(world_q.plot_members(w, d["motion"]) if d["motion"] in w.propositions else ())))
            continue
        if parliament:
            events += _tell(self, VOTE_UNCAST, did, d, sorted({head for head, voter, named in world_q.town_votes(w).values() if named and head is not None and (voter is None or not world_q.motion_present(w, voter, did))}))
        sid = H(w.world_seed, w.tick, counter, f"scene:motion:{did}")
        out.append(Scene(sid, counter, [replace(count, scene=sid)], day=day))
    return events, out


# -- v17 M.D1 -- what somebody was in the middle of falls due -----------------------------------------
def _passing(self) -> list:
    """v19 A TOWN CAN FALL: AN ARMY ON ITS ROAD COMES TO A TOWN TODAY AND IS SEEN THERE: one `army.passed` for each town between the ends of its road (`world_q.passes`), caused by the march and showing about how many soldiers
    went by. Nothing is written: they do not stop. Once a town, however often the day is folded."""
    w, out = self.w, []
    for day, town, a in world_q.passes(w):
        eid = H(w.world_seed, w.tick, a.actor, f"{ARMY_PASSED}:{a.id}:{town}")
        if day != self.day or town not in w.rungs or eid in self.act_of:
            continue
        men = world_q.host_men(w, [x.id for x in w.persons.values() if (on := world_q.marching(x)) is not None and on.id == a.id], seat_faction(w, a.via))
        out.append(Event(eid, ARMY_PASSED, [], [a.id], w.tick, observed=(Observation(town, f"{world_q.PASSING_STEM}:{a.id}", world_q.one_figure(men)),)))
        self.act_of[eid] = a
    return out


def arrivals(self, token: Token) -> list[Event]:
    """v17 M.D1: ON THE DAY BEING FOLDED (`SeasonDriver.day`), WHO ARRIVES, AND WHO IS STOPPED ON THE WAY. The driver calls it as each day opens and again as it closes, with the ACTS
    token: the arrival is the end of the act that set him out (`Underway.act`), and its Event cites that act, so what a `move` is read by reads this. Several who arrive on one
    day are taken in a keyed order, never by their names, since the first may fill the last room. It returns its Events; the driver logs them.

    LAYER 1 (`04` §A.2 gives CALENDAR its own token and state): it is a RESOLVE-class write made on a day of the calendar, as `loop/effects_migration.py` writes under."""
    w, now, out = self.w, (self.w.tick, self.day), []
    passed = _passing(self)               # before anybody moves: an army that turns back in the town it has come to was seen there
    homeward = {p.id for p in w.persons.values() if self.day in world_q.gives_way(w, p)}       # read before anybody moves, so a host turns home whole
    for p in sorted((p for p in w.persons.values() if p.under_way is not None and p.under_way.place is None),
                    key=lambda p: H(w.world_seed, w.tick, p.id, f"order:arrive:{p.under_way.act.id}")):
        u = p.under_way
        change = turning_back(w, p.id, p.id in homeward)
        spent = self.day + 1                    # turned back: today is gone too
        if change is None:
            if u.until > now or world_q.marching(p) is not None:         # an army that has come up is fought for its place, and not let in (M.D7, `loop/encounter.py`)
                continue
            change, spent = arrival(w, p.id), self.day
        if not out:
            w.step, w.frozen = Step.RESOLVE, False
            w.discard_caches()
        got = w.write("under_way", token, None, record_kind="Person", fieldname="under_way", driver="Act", actor=p.id, change=change)
        w.discard_caches()
        self._busy.setdefault(p.id, set()).update(range(max(FIRST_DAY, day_from(w.fixtures, w.tick, u.begun)), spent))
        for s, receipt in got:
            e = Event(H(w.world_seed, w.tick, p.id, f"{s.earns}:{u.act.id}"), s.earns, [receipt], [u.act.id], w.tick, observed=s.observed, ending=change.ending)
            self.act_of[e.id] = u.act
            out.append(e)
    for sent, act, change in deliveries(w, now):      # v19 TRANSFER: goods whose road ends today are set down
        if not out:
            w.step, w.frozen = Step.RESOLVE, False
            w.discard_caches()
        got = w.write("stores", token, None, record_kind="Rung", fieldname="stores", driver="Act", actor=act.actor, change=change)
        for s, receipt in got:
            e = Event(H(w.world_seed, w.tick, act.actor, f"{s.earns}:{act.id}"), s.earns, [receipt], [sent.id, act.id], w.tick, observed=s.observed)
            self.act_of[e.id] = act
            out.append(e)
    return out + passed
