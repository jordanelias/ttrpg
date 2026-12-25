"""v16 B51.05 (J-2): A STRAND LAPSES. Lane: the season loop (`world_q.strand_state`, `strand_ended` and the two present-tense readers that call it,
`presented` and `flow_stakes_within`, on hand-built logs: a lapse of two seasons or more cannot be observed in a realm run under the two-season cap).

A strand of the world reading lapses when no living person holds it open, no restraint, war or docketed matter among its parties is live, and its last move is
`Fixtures strand_lapse` or more seasons old; `None` is the control and the revert.
"""
from __future__ import annotations

from ..harness import storybar as SB
from ..harness import strife as H
from ..queries import world_q as W
from .test_strife_flows import _world, ev, hold
from .test_strife_instrument import _arrested, _known

LAPSE = 3


def _quiet(lapse=LAPSE, tick=1):
    """A strand of one move (a field lost at the settlement `S`, at season 1), no restraint anywhere and every ledger empty of it, read at `tick`."""
    w = _world()
    w.fixtures = w.fixtures.sweep("strand_lapse", lapse)
    ev(w, "e1", "field.lost", ["S", "S2"], tick=1)
    w.tick = tick
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    return w, s


def _state(w, s):
    return W.strand_state(w, s, _known(w))


def test_a_forgotten_quiet_strand_lapses_after_its_silence():
    w, s = _quiet(tick=1 + LAPSE - 1)
    assert not W.concluded(w, s) and not W.held_by_anyone(w, s, _known(w)) and not W.open_referents(w, s.parties, s.referents, frozenset(m.event for m in s.moves))
    assert _state(w, s) == "dormant" and not W.strand_ended(w, s, _known(w))        # silent for one season short of the count
    w.tick += 1
    assert _state(w, s) == "lapsed" and W.strand_ended(w, s, _known(w))
    assert W.strand_ended(w, s) and W.strand_ended(w, s, W.lazy_known(w))            # the three ways `known` is given read alike
    w.fixtures = w.fixtures.sweep("strand_lapse", None)                              # the control: at `None` it never lapses, however long it is silent
    w.tick += 50
    assert _state(w, s) == "dormant" and not W.strand_ended(w, s, _known(w))


def test_a_remembered_strand_never_lapses():
    w, s = _quiet(tick=1 + 10 * LAPSE)
    assert _state(w, s) == "lapsed"                                                  # the control: nobody holds it
    hold(w, "p_mid", "S", "field.lost", when=1)                                      # one living person still holds a claim of it
    assert W.held_by_anyone(w, s, _known(w))
    assert _state(w, s) == "open" and not W.strand_ended(w, s, _known(w))


def test_a_strand_with_a_live_detain_never_lapses():
    w, s = _arrested()
    w.fixtures = w.fixtures.sweep("strand_lapse", LAPSE)
    w.tick = 1 + 10 * LAPSE
    assert all(not ss for ss in _known(w).values()) and W.open_referents(w, s.parties, s.referents, frozenset(m.event for m in s.moves))   # every ledger emptied, a live restraint its own act made
    assert _state(w, s) == "dormant" and not W.strand_ended(w, s, _known(w))
    next(t for t in w.tenures if t.id == "t_det").until = 2                           # the control: the restraint is lifted, the strand is then forgotten
    assert not W.open_referents(w, s.parties, s.referents, frozenset(m.event for m in s.moves))
    assert _state(w, s) == "lapsed" and W.strand_ended(w, s, _known(w))


def test_a_new_move_resets_the_count():
    w, s = _quiet(tick=1 + LAPSE)
    assert _state(w, s) == "lapsed"
    ev(w, "e2", "field.lost", ["S", "S2"], tick=w.tick)                              # a person's act: the last move is now this season
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    assert len(s.moves) == 2 and _state(w, s) != "lapsed" and W.strand_ended(w, s, _known(w)) == W.concluded(w, s)   # ended only by its own terminal, never by the clock


def test_a_lapsed_strand_moved_again_reads_revived_lapsed_and_the_instruments_xp_row_reads_it(monkeypatch):
    w, s = _quiet(tick=1 + LAPSE)
    early = SB.strand_life(w)
    assert [st for st, _n, _k in early.values()] == ["lapsed"]
    ev(w, "e2", "field.lost", ["S", "S2"], tick=w.tick)
    late = SB.strand_life(w)
    first, second = SB.life_summary([early, late])
    assert first["revived_lapsed"] == 0 and second["revived_lapsed"] == 1 and second["revived"] == 0
    assert "revived_lapsed=1" in SB.life_lines([first, second])[1]
    assert SB.life_summary([early, early])[1]["revived_lapsed"] == 0                  # control: lapsed and unmoved

    # the instrument: `strife.measure` over the planted world reads the count under XP's row (the realm's run is replaced by the two planted seasons)
    def planted_run(seasons, seed, cap=None, w=None, on_season=None):
        on_season(w)                                                                 # the season's end: lapsed
        ev(w, "e2", "field.lost", ["S", "S2"], tick=w.tick)                          # a move by the next
        on_season(w)
        return {}
    monkeypatch.setattr(H, "build_realm", lambda seed, cap=None: _quiet(tick=1 + LAPSE)[0])
    monkeypatch.setattr(H.populated, "run", planted_run)
    m = H.measure(2, (0,))
    row = next(r for r in m["rows"] if r[0]["code"] == "XP")
    assert m["act"][("XP", None)] == 1 and row[1] == "OBSERVED" and row[2] == 1


def test_the_lapse_reaches_the_slot_and_the_stamp_and_none_leaves_both_as_they_were():
    w, s = _quiet(tick=1 + LAPSE)
    p = w.persons["p_other"]
    flows = W.flows_in(w, H.terminal_for(w))
    held = {}
    for arm, lapse in (("none", None), ("not yet", 10 * LAPSE), ("lapsed", LAPSE)):
        w.fixtures = w.fixtures.sweep("strand_lapse", lapse)
        slots, grouped = W.presented(w, flows)
        held[arm] = (sum(len(v) for v in slots.values()) + len(grouped), W.flow_stakes_within(w, p, flows))
    assert held["none"] == held["not yet"] and held["none"][0] == 1 and held["none"][1], held     # the control: shown, and stamped
    assert held["lapsed"] == (0, ()), held                                                  # lapsed: it holds no slot and stamps nothing


def test_the_entry_draws_strand_level_stops_counting_a_lapsed_strand(monkeypatch):
    """`open_strands_between` (the `strands` level of `entry_ending`'s tension pool, `entry_draw` shipped on) is the one reader that carries a lapse into shipped play: a strand
    between two factions counts while it is only dormant, and not once it has lapsed (the two factions are stand-ins, `test_strife_flows`' precedent)."""
    monkeypatch.setattr(W, "faction_of", lambda w_, x: {"p_high": "fac_a", "p_low": "fac_b"}.get(x))
    w, s = _arrested()
    w.fixtures = w.fixtures.sweep("strand_lapse", LAPSE)
    w.tick = 1 + 10 * LAPSE
    assert W.open_strands_between(w, "fac_a", "fac_b") == 1                          # a live detain holds it: dormant, not lapsed, still counted
    next(t for t in w.tenures if t.id == "t_det").until = 2
    assert _state(w, s) == "lapsed" and W.open_strands_between(w, "fac_a", "fac_b") == 0
    w.fixtures = w.fixtures.sweep("strand_lapse", None)                              # the control: at None the same strand counts again
    assert W.open_strands_between(w, "fac_a", "fac_b") == 1
