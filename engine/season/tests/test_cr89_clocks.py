"""v12 B21d.02 (CR-89 commit (1); ED-IN-0343, ED-IN-0345): A CLOCK AS A ROW AND ONE FOLD OF THE LOG.

A clock is a row of `rosters.yaml: tables.clocks` (loaded by `data/rosters.py::clocks`) plus one pure fold,
`queries/clock.py::clock_fold`. Nothing stores it: the STORE is `w.log`. `world_q.clock(w, name, tick)` folds the log's
Events, each attributed to its causing act's actor and his faction at the Event's tick (an Event no act caused is not
counted). The Events are planted on the built realm (seed 0)
with their causing acts, as the fold would log them; nothing here runs a season.
"""
from __future__ import annotations


from engine.season.boot.realm import build_realm
from engine.season.data.rosters import clocks
from engine.season.harness.probes import apparatus_receipt
from engine.season.queries import world_q as Q
from engine.season.queries.clock import ClockEvent, clock_fold
from engine.season.state.carriers import Act, Event, Record, Tenure
from engine.season.state.ids import ROOT

CI = "church_influence"
CHURCH, CROWN = "fac_church_of_solmund", "fac_valorsmark"
CLERIC = "p_npc_004"            # a Church member at build (`faction_holding`)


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


def test_a_hand_built_log_folds_to_its_known_value_and_clamps_at_cap_and_range():
    """Hand-built attributed Events folded by the shipped row: one Church seizure in season 0 reads the start + 3, what land weighs; seven in one season read start + the season cap (5),
    not + 21; seizures every season for forty read its range's top (100) and stop."""
    ci = clocks()[CI]
    seize = lambda t: ClockEvent(f"e{t}", t, "rung.seized", CHURCH, frozenset())
    assert clock_fold([], ci) == ci.start == 28
    assert clock_fold([seize(0)], ci) == 31
    assert clock_fold([seize(0)] * 7, ci) == 28 + ci.season_cap == 33, "the season cap did not bind"
    assert clock_fold([seize(0)] * 7 + [seize(1)] * 7, ci) == 38, "the cap is per season"
    assert clock_fold([seize(t) for t in range(40) for _ in range(5)], ci) == ci.hi == 100, "the clock passed its range"


def test_an_event_with_no_causing_act_is_not_counted():
    """A feeder-kind Event (`rung.seized`) whose causes name no act moves no clock; the same Event with its act does."""
    w = build_realm(0)
    _plant(w, 1, "rung.seized", act=False)
    assert Q.clock(w, CI) == 28, "an Event no act caused was counted"
    _plant(w, 2, "rung.seized")
    assert Q.clock(w, CI) == 31, "control failed -- the act-caused Event was not counted either"


def _pledge(w, n, pid, faction, kind="commitment.made", close=None):
    """`pid` pledges to `faction` in the log, closing `close` with the same Event, as `commit` does."""
    t = Tenure(f"t_cr89_{n}", pid, faction, "commit", w.tick)
    w.add_tenure(t)
    if close is not None:
        close.until = w.tick
    return _plant(w, n, kind, actor=pid, verb="commit", subject=faction, changed=(t.id, *(() if close is None else (close.id,))))


def _pledged(w, pid, faction):
    return next(t for t in w.persons[pid].tenures if t.kind == "commit" and t.object == faction and t.live)


def test_the_churchs_own_business_does_not_move_its_influence():
    """A proclamation, a pledge renewed and a sentence on its own member are the Church's own affair: start, and no more. CONTROL: the same sentence on a Crown man reads 2, and a Crown man's pledge 1.
    FALSIFIER: the reading of before, under which the churchmen's proclamations alone filled the cap in every season of every world."""
    w = build_realm(0)
    for i in range(6):
        _plant(w, f"said{i}", "proposition.uttered", verb="utter", subject=CHURCH)
    _pledge(w, "again", CLERIC, CHURCH, close=_pledged(w, CLERIC, CHURCH))
    ban = lambda n, pid: w.add_tenure(Tenure(f"t_cr89_{n}", pid, "off_confessor", "ban", w.tick)).id
    _plant(w, "own", "matter.determined", verb="determine", subject="p_npc_038", changed=(ban("own", "p_npc_038"),))
    assert Q.clock(w, CI) == 28
    _plant(w, "theirs", "matter.determined", verb="determine", subject="p_npc_037", changed=(ban("theirs", "p_npc_037"),))
    assert Q.clock(w, CI) == 30
    _pledge(w, "joins", "p_npc_036", CHURCH, close=_pledged(w, "p_npc_036", CROWN))
    assert Q.clock(w, CI) == 31


def test_it_falls_when_the_church_is_defied_and_rises_when_it_is_obeyed():
    """A tithe refused and an order defied each take 1, an order obeyed gives 1; an offer turned down is no defiance, nor is a churchman's own answer to his superior."""
    w = build_realm(0)
    for i, (who, kind, form, moves) in enumerate((("p_npc_052", "terms.declined", "tithe", -1), ("p_npc_050", "terms.declined", "homage", 0), ("p_npc_020", "compliance.withheld", None, -1),
                                                  ("p_npc_037", "compliance.given", None, 1), (CLERIC, "compliance.withheld", None, 0))):
        before, rid = Q.clock(w, CI), f"rec:cr89_{i}"
        w.records[rid] = Record(rid, "p_npc_021", "dispensation", subject_matter={"terms": "church_tithe", "to": [who], "at": None, "force": None, **({"form": form} if form else {})})
        _plant(w, f"made{i}", "record.created", actor="p_npc_021", verb="issue", subject="church_tithe", changed=(rid,))
        _plant(w, f"answer{i}", kind, actor=who, verb="comply", subject=rid)
        assert Q.clock(w, CI) - before == moves, (who, kind, form)


def test_a_deed_is_read_by_whose_people_they_were_when_it_was_done():
    """Stripped of a lordship on one day and sworn to the Church on a later one of the same season, a lady lost the post as the Duchess's: the Church gains a person and loses no post.
    CONTROL: the same two deeds the other way about, and it is the Church's woman who is put out."""
    def moved(order):
        w = build_realm(0)
        lady, hold = "p_npc_081", next(t for t in w.persons["p_npc_081"].tenures if t.kind == "hold" and t.object.startswith("off_lord_"))
        for step in order:
            if step == "stripped":
                hold.until = w.tick
                _plant(w, step, "tenure.revoked", actor="p_npc_050", verb="revoke", subject=hold.object, changed=(hold.id,))
            else:
                _pledge(w, step, lady, CHURCH, close=_pledged(w, lady, "fac_hafenmark"))
        return Q.clock(w, CI) - 28
    assert (moved(("stripped", "joins")), moved(("joins", "stripped"))) == (1, -1)
