"""B38.64 (`30_WR_C` commit 2): a strand's STATE -- open, concluded, dormant, revived -- as the instrument reads it.

`world_q.strand_state` / `held_by_anyone` (the readers, amended v14 §16.12 to sit in `world_q`; `harness/strife.py::strands_block` prints them) and
`harness/storybar.py::strand_life` / `life_summary` (`--strands-life`: dormant and revived per season, the open strands per rung kind). Every case
is planted on a hand-built world; the instrument reads and writes nothing.
"""
from engine.season.harness import storybar as SB
from engine.season.harness import strife as H
from engine.season.queries import world_q as W
from engine.season.state.carriers import Tenure
from engine.season.data.rosters import DETAIN_KIND
from engine.season.tests.test_strife_flows import _world, ev, hold


def _arrested():
    """An `arrest.made` in the log and its live `detain` edge: a strand of one move, open in the world reading."""
    w = _world()
    w.add_tenure(Tenure("t_det", "p_low", "off_duke", DETAIN_KIND, 0))
    ev(w, "arrest", "arrest.made", ["t_det"], actor="p_high", verb="arrest", payload={"subject": "p_low"}, tick=1)
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    return w, s


def _known(w):
    return {pid: W.flows_known(w, p) for pid, p in w.persons.items()}


def test_a_strand_nobody_remembers_reads_dormant():
    w, s = _arrested()
    assert not W.concluded(w, s) and s.subject                                  # open in the world reading, about something
    assert all(not ss for ss in _known(w).values())                             # every ledger emptied of it
    assert W.strand_state(w, s, _known(w)) == "dormant" and not W.held_by_anyone(w, s, _known(w))
    hold(w, "p_mid", "p_low", "arrest.made", when=1)                           # control: one living person holds a claim of it
    assert W.strand_state(w, s, _known(w)) == "open" and W.held_by_anyone(w, s, _known(w))
    checked = 0
    for pid in ("p_low", "p_other"):                                            # a person who holds it only as his own claim also holds it open
        w2, s2 = _arrested()
        hold(w2, pid, "p_low", "arrest.made", when=1)
        assert W.strand_state(w2, s2, _known(w2)) == "open"
        checked += 1
    assert checked == 2


def test_a_concluded_strand_reads_concluded_whoever_holds_it():
    w = _world()
    ev(w, "e1", "field.lost", ["S", "S2"], tick=1)
    ev(w, "e2", "rung.ceded", ["S", "S2"], tick=2)
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    assert W.concluded(w, s) and W.strand_state(w, s, _known(w)) == "concluded"


def test_a_new_move_on_a_dormant_strand_reads_revived():
    quiet = {"a": ("dormant", 2, "territory"), "b": ("open", 3, "hearth")}
    moved = {"a": ("open", 3, "territory"), "b": ("open", 4, "hearth")}
    still = {"a": ("dormant", 2, "territory"), "b": ("open", 3, "hearth")}
    first, second = SB.life_summary([quiet, moved])
    assert first == {"dormant": 1, "revived": 0, "open": {"hearth": 1}}
    assert second == {"dormant": 0, "revived": 1, "open": {"hearth": 1, "territory": 1}}   # `b` gained a move but was open: not revived
    assert SB.life_summary([quiet, still])[1]["revived"] == 0                              # control: dormant and unmoved
    assert SB.life_summary([quiet, {}])[1]["revived"] == 0                                 # a strand that left the reading is not revived
    lines = SB.life_lines(SB.life_summary([quiet, moved]))
    assert lines[0].startswith("  strands-life season 0: revived=0 dormant=1") and "territory" not in lines[0]
    assert "revived=1 dormant=0" in lines[1] and "territory 1" in lines[1] and "hearth 1" in lines[1]


def test_the_state_reading_writes_nothing():
    w, s = _arrested()
    before = (w.content_hash(), len(w.log))
    W.strand_state(w, s, _known(w))
    SB.strand_life(w)
    assert (w.content_hash(), len(w.log)) == before
    (state, moves, kind), = SB.strand_life(w).values()
    assert (state, moves) == ("dormant", 1) and kind is not None
