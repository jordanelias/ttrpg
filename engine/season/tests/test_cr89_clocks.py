"""v12 B21d.02 (CR-89 commit (1); ED-IN-0343, ED-IN-0345): A CLOCK AS A ROW AND ONE FOLD OF THE LOG.

A clock is a row of `rosters.yaml: tables.clocks` (loaded by `data/rosters.py::clocks`) plus one pure fold,
`queries/clock.py::clock_fold`. Nothing stores it: the STORE is `w.log`. `world_q.clock(w, name, tick)` folds the log's
Events, each attributed to its causing act's actor and his faction at the Event's tick (an Event no act caused is not
counted); `person_q.believed_clock(p, name, of_claim)` folds the same attributed Events, only those `p` holds a claim of,
each Event once however many of his claims report it (`ED-IN-0322`). The Events are planted on the built realm (seed 0)
with their causing acts, as the fold would log them; nothing here runs a season.
"""
from __future__ import annotations


from engine.season.boot.realm import build_realm
from engine.season.data.rosters import clocks
from engine.season.harness.probes import apparatus_receipt
from engine.season.queries import world_q as Q
from engine.season.queries.clock import ClockEvent, clock_fold
from engine.season.queries.person_q import believed_clock
from engine.season.state.carriers import Act, Claim, Event
from engine.season.state.ids import ROOT

CI = "church_influence"
CHURCH, CROWN = "fac_church_of_solmund", "fac_valorsmark"
CLERIC = "p_npc_004"            # a Church member at build (`faction_holding`)
KING = "p_npc_020"              # the Crown's holder of `terr_T1` .. `terr_T14` at build
HEARER = "p_npc_034"            # the person whose ledger the believed fold reads


def _plant(w, n, kind, actor=CLERIC, verb="seize", subject="terr_T1", changed=(), tick=None, act=True):
    """Log one Event of `kind` as the fold would: its causing act (when `act`) in the act store and in `causes`, each id of
    `changed` a gate receipt on it. Returns the Event."""
    tick = w.tick if tick is None else tick
    causes = []
    if act:
        a = Act(f"a_cr89_{n}", actor, verb, payload={"subject": subject})
        w.acts.append(a)
        causes = [a.id]
    else:
        causes = [ROOT]
    e = Event(f"ev_cr89_{n}", kind, [apparatus_receipt(w, c, "set", "Act", "until") for c in changed], causes, tick)
    w.log.append(e)
    return e


def _hold(pid, e, w, n, found=None):
    """`pid` holds a claim of `e`, deposited as WITNESS deposits one: the event-kind claim in his ledger and the
    `claim.deposited` Event naming it, caused by `e` (`loop/witness.py::_deposit`); `found`: the finding Event's id; as a FINDING deposits it (ED-FI-0002,
    `_deposit(..., also=(f.id,))`), an earlier Event first (the finding) and the uncovered Event `e` second."""
    cid = f"c_cr89_{n}"
    w.persons[pid].ledger.append(Claim(cid, pid, CLERIC, e.kind, True, e.emitted_at, "firsthand", 100, "own"))
    w.log.append(Event(f"ev_dep_cr89_{n}", "claim.deposited", [apparatus_receipt(w, cid, "set", "Event", "claim_ledger")],
                       [found, e.id] if found else [e.id], e.emitted_at))


def test_a_hand_built_log_folds_to_its_known_value_and_clamps_at_cap_and_range():
    """Hand-built attributed Events folded by the shipped row: three Church seizures in season 0 read the start + 3; seven in one season read start + the season cap (5),
    not + 7; seizures every season for forty read its range's top (100) and stop."""
    ci = clocks()[CI]
    seize = lambda t: ClockEvent(f"e{t}", t, "rung.seized", CHURCH, frozenset())
    assert clock_fold([], ci) == ci.start == 28
    assert clock_fold([seize(0)] * 3, ci) == 31
    assert clock_fold([seize(0)] * 7, ci) == 28 + ci.season_cap == 33, "the season cap did not bind"
    assert clock_fold([seize(0)] * 7 + [seize(1)] * 7, ci) == 38, "the cap is per season"
    assert clock_fold([seize(t) for t in range(40) for _ in range(5)], ci) == ci.hi == 100, "the clock passed its range"


def test_a_person_holding_claims_of_half_the_events_believes_half():
    """Four Church seizures in the log; `HEARER` holds claims of two of them, one of the two by two claims, and of a third as a FOUND claim
    (the finding Event caused the deposit first, the seizure second). The world reads the start + 4; he believes + 3 -- each Event once, a found
    claim counted, and none he holds no claim of."""
    w = build_realm(0)
    evs = [_plant(w, i, "rung.seized", changed=()) for i in range(4)]
    _hold(HEARER, evs[0], w, 0)
    _hold(HEARER, evs[1], w, 1)
    _hold(HEARER, evs[1], w, 2)
    _hold(HEARER, evs[2], w, 3, found=_plant(w, 9, "claim.deposited", act=False, changed=()).id)
    assert Q.clock(w, CI) == 32
    of_claim = Q.clock_events_by_claim(w)
    assert believed_clock(w.persons[HEARER], CI, of_claim) == 31
    assert believed_clock(w.persons[KING], CI, of_claim) == 28, "a man holding no claim believes the start"


def test_an_event_with_no_causing_act_is_not_counted():
    """A feeder-kind Event (`rung.seized`) whose causes name no act moves no clock; the same Event with its act does."""
    w = build_realm(0)
    _plant(w, 1, "rung.seized", act=False)
    assert Q.clock(w, CI) == 28, "an Event no act caused was counted"
    _plant(w, 2, "rung.seized")
    assert Q.clock(w, CI) == 29, "control failed -- the act-caused Event was not counted either"
