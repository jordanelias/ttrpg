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


def test_a_strand_nobody_remembers_reads_dormant_and_a_concluded_one_concluded():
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
    # CONCLUDED: whoever holds it.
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
    assert first == {"dormant": 1, "revived": 0, "revived_lapsed": 0, "open": {"hearth": 1}}
    assert second == {"dormant": 0, "revived": 1, "revived_lapsed": 0, "open": {"hearth": 1, "territory": 1}}   # `b` gained a move but was open: not revived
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


# ---------------------------------------------------------------------------------------------------------------------------------------
# B11F2.03 (CR-97): PLOT POINTS AND OFFICE INFLUENCE -- the columns `harness/strife.py::strands_block` gained. Every arm is planted (a hand-built
# world or log); the reading computes from the finished log and the act store and writes nothing. Each loop asserts that it asserted (§0.1 pt 2).
# ---------------------------------------------------------------------------------------------------------------------------------------
import pytest

from engine.season.data import rosters as R
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness import probes as P
from engine.season.harness.arc import shuffled_causes
from engine.season.state.carriers import Act, Event, Office, Person, Rung
from engine.season.state.containment import ancestry
from engine.season.state.ids import ROOT
from engine.season.tests import test_cr104_influence_rung as C104
from engine.season.tests.test_strife_flows import _petition

ACTOR = "p_high"            # the doer of every planted act: a fixture person of `tiny_world`, never read by id by the reading


def _put(w, eid, kind, refs=(), causes=(), actor=None, verb="tell", via=None, cells=(), tick=1, degree=None):
    """One Event on the log, with its act when `actor` is given. `refs` are named by an `about` receipt (no write), `cells` are `(subject, field)` writes."""
    cs = [ROOT]
    if actor is not None:
        w.acts.append(Act(id=f"a_{eid}", actor=actor, verb=verb, payload={}, via=via))
        cs = [f"a_{eid}"]
    changes = [P.about(w, r) for r in refs] + [P.apparatus_receipt(w, s, "set", "Event", f) for s, f in cells]
    e = Event(eid, kind, changes, cs + list(causes), tick, degree)
    w.log.append(e)
    return e


DOERS = ("p_high", "p_king", "p_far", "p_other")          # one doer per planted strand: a doer who opens two strands links them (`_links`' same-doer clause)


def _line(w, tag, who, place, doer):
    """One strand: an opening (a field lost), a TURN (a custody edge on `who` ends: the edge's `until`) caused by it, and a consequence act (a write to
    `who`'s own body by another's act) caused by the turn. Returns the tenure id."""
    t = f"t_{tag}"
    w.add_tenure(Tenure(t, who, place, DETAIN_KIND, 0))
    _put(w, f"{tag}1", "field.lost", [who, place], actor=doer, verb="fight")
    _put(w, f"{tag}2", "detention.ended", [], causes=[f"{tag}1"], actor=doer, verb="release", cells=[(t, "until")], tick=2)
    _put(w, f"{tag}3", "field.lost", [who], causes=[f"{tag}2"], actor=doer, verb="fight", cells=[(who, "body")], tick=3)
    return t


def _lines_world(k=3):
    w = _world()
    for tag, who, place, doer in list(zip(("x", "y", "z"), ("p_low", "p_mid", "p_other"), ("S", "S2", "S3"), DOERS))[:k]:
        _line(w, tag, who, place, doer)
    return w


def _reading(w, causes=None, redeal=None):
    strands = W.flows_in(w, H.terminal_for(w)).strands
    if redeal is not None:
        strands = H.redealt(strands, redeal)
    return strands, H.plot_reading(w, strands, causes_log=causes)


def test_cr97_arm_1_opening_turn_consequence_reads_share_one_and_the_shuffled_causes_arm_reads_lower():
    w = _lines_world()
    strands, got = _reading(w)
    assert len(strands) == 3 and got["strands"] == 3, strands                       # three strands, none linked to another
    assert got["with_plot_point"] == 3 and got["turns"] == 3 and got["turns_from_opening"] == 3
    assert got["moves"] == 9 and got["consequence_moves"] >= 3                       # the third move of each line writes another's record
    lower = 0
    for seed in range(5):
        _, shuf = _reading(w, causes=shuffled_causes(w.log, seed))
        assert shuf["with_plot_point"] <= got["with_plot_point"]
        lower += shuf["with_plot_point"] < got["with_plot_point"]
    assert lower >= 1, "the shuffled-causes arm never read lower: the control observes nothing"


def test_cr97_arm_2_a_strand_of_petitions_reads_no_turn_and_a_restraint_opened_then_closed_still_reads_its_turn():
    w = _world()
    _petition(w, "rec_1", "p_low", "S", 1)
    _petition(w, "rec_2", "p_mid", "S", 2)
    strands, got = _reading(w)
    assert len(strands) == 1 and got["turns"] == 0 and got["with_plot_point"] == 0
    # the variant: a custody edge opened by an arrest and closed again; at the END no restraint stands, and the turns are still two, read from the log
    v = _world()
    v.add_tenure(Tenure("t_cr97", "p_low", "S", DETAIN_KIND, 0))
    _put(v, "v1", "arrest.made", ["p_low", "S"], actor=ACTOR, verb="arrest", cells=[("t_cr97", "since")])
    _put(v, "v2", "detention.ended", [], causes=["v1"], actor=ACTOR, verb="release", cells=[("t_cr97", "until")], tick=2)
    next(t for t in v.tenures if t.id == "t_cr97").until = 2                                                           # the edge is closed in the finished world
    (s,) = W.flows_in(v, H.terminal_for(v)).strands
    assert W.open_referents(v, s.parties, s.referents, frozenset(m.event for m in s.moves)) == []   # live state shows nothing restrained: a reading of it would find 0
    assert H.strand_turns(v, s) == frozenset({"v1", "v2"})                            # the log still holds both turns (the MUTATION reads 0 here)


def test_cr97_arm_3_a_strand_ended_by_an_actorless_event_reads_threshold_by_a_contest_roll_and_by_an_uncontested_act_decider():
    prize = next(v for v, row in VERB_TABLE.items() if row.contests)
    plain = next(v for v, row in VERB_TABLE.items() if not row.contests and v not in R.GRADED_TASKS)
    got, open_ = {}, None
    for name, actor, verb in (("threshold", None, "tell"), ("decider", ACTOR, plain), ("roll", ACTOR, prize)):
        w = _world()
        _put(w, "e1", "field.lost", ["S", "S2"], actor=ACTOR, verb="fight", degree="Success")
        _put(w, "e2", "rung.ceded", ["S", "S2"], causes=["e1"], actor=actor, verb=verb, tick=2, degree="Success")
        (s,) = W.flows_in(w, H.terminal_for(w)).strands
        assert W.concluded(w, s), name
        got[name] = H.closure_class(w, s)
        if open_ is None:
            lone = _world()
            _put(lone, "e1", "field.lost", ["S", "S2"], actor=ACTOR, verb="fight", degree="Success")
            (s1,) = W.flows_in(lone, H.terminal_for(lone)).strands
            open_ = H.closure_class(lone, s1)
    assert got == {"threshold": "threshold", "decider": "decider", "roll": "roll"} and open_ == "open", (got, open_)


def _office_world(n=lambda s: s, swap=False):
    """Two seats at two rungs and one move through each (`via`), on one strand: `(w, {seat: its kind as the reading must give it})`."""
    w = _world()
    kinds = {"duchy": "D", "settlement": "S"}                                         # the rung of each seat, by KIND
    rung_of = dict(kinds) if not swap else {"duchy": "S", "settlement": "D"}
    for kind, rid in (("duchy", "D"), ("settlement", "S")):
        oid = n(f"off_{kind}")
        w.offices[oid] = Office(oid, f"a seat {kind}", rung_of[kind], ["issue"], faction="Valorsmark")
    for i, kind in enumerate(("duchy", "settlement")):
        _put(w, f"m{i}", "field.lost", ["S", "S2"], actor=ACTOR, verb="fight", via=n(f"off_{kind}"), tick=i + 1, causes=[f"m{i - 1}"] if i else [])
    return w


def _seat_kinds(w):
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    return [r["seat_kind"] for r in H.move_rows(w, [s])]


def test_cr97_arm_4_swapping_two_seats_rungs_swaps_their_rows_and_arm_5_the_rename_falsifier_changes_no_row():
    plain = _seat_kinds(_office_world())
    swapped = _seat_kinds(_office_world(swap=True))
    assert plain == [w_kind for w_kind in ("duchy", "settlement")] and swapped == ["settlement", "duchy"], (plain, swapped)   # structure: the row follows the seat
    renamed = _seat_kinds(_office_world(n=lambda s: f"zz_{s}"))
    assert renamed == plain                                                            # the rename falsifier: ids changed, rows did not
    rows = H.move_rows(*(lambda w: (w, W.flows_in(w, H.terminal_for(w)).strands))(_office_world()))
    assert len(rows) == 2 and all(r["act"] and r["via"] for r in rows)
    w = _office_world()
    _put(w, "m9", "field.lost", ["S", "S2"], causes=["m1"], tick=3)                    # a move no act caused: counted as act=None, not read as a seat
    (s,) = W.flows_in(w, H.terminal_for(w)).strands
    assert [r["act"] for r in H.move_rows(w, [s])] == [True, True, False]


def test_cr97_arm_6_the_emergence_row_reads_exactly_the_holders_of_head_seats_with_a_duchy_or_realm_influence(monkeypatch):
    C104._plant(monkeypatch)
    expect = {(("TA1", "TA2"), "duchy"): True, ((), "territory"): False, (("TA1", "TB1"), "realm"): True}
    checked = 0
    for (sites, kind), listed in expect.items():
        w, head, prop, _ = C104._world(seat_rung="TA1", sites=sites)
        assert w.rungs[C104._read(w, head)].kind == kind
        got = H.emergence_row(w)
        assert got == ([("p_head", "holder head")] if listed else []), (sites, got)
        checked += 1
    assert checked == 3
    for mod in (R, C104.faction_q):                                                     # the control: with no head seat planted there is nobody to list
        monkeypatch.setattr(mod, "HEAD_SEAT", {})
    w, *_ = C104._world(seat_rung="TA1", sites=("TA1", "TB1"))
    assert H.emergence_row(w) == []


def test_cr97_arm_7_the_field_dose_is_bounded_by_the_capacity_of_the_kinds_in_a_persons_ancestry():
    w = _world()
    k = 4
    for i in range(k):
        for side in "ab":
            sid = f"S_{side}{i}"
            w.rungs[sid] = Rung(sid, "settlement")
            w.add_tenure(Tenure(f"t_k_{side}{i}", sid, "D", "contain", 0))
        _put(w, f"k{i}", "field.lost", [f"S_a{i}", f"S_b{i}"], actor=DOERS[i], verb="fight", tick=i + 1)
    fl = W.flows_in(w, H.terminal_for(w))
    assert len(fl.strands) == k and all(w.rungs[s.rung].kind == "duchy" for s in fl.strands)
    seen = 0
    for pid in ("p_low", "p_mid"):                                                       # each lives at a hearth under the settlement under the duchy
        d = H.field_dose(w, fl, pid)
        kinds = {w.rungs[r].kind for r in ancestry(w, pid) if r in w.rungs}
        cap = sum(W.flow_capacity(kd) for kd in kinds)
        assert d["open_within"] == k and d["presented_within"] <= W.flow_capacity("duchy") < k, d
        assert d["presented_within"] <= cap
        assert set(d["stamp"]) <= {x for s in fl.strands for x in s.referents | s.parties}
        seen += 1
    assert seen == 2


def test_cr97_arm_8_the_shuffled_membership_control_keeps_strand_sizes_and_the_matched_holder_control_matches_on_acts_and_verbs():
    w = _lines_world()
    strands = W.flows_in(w, H.terminal_for(w)).strands
    shuf = H.redealt(strands, 0)
    assert sorted(len(s.moves) for s in shuf) == sorted(len(s.moves) for s in strands)
    assert sorted(m.event for s in shuf for m in s.moves) == sorted(m.event for s in strands for m in s.moves)
    assert [m.event for s in shuf for m in s.moves] != [m.event for s in strands for m in s.moves] or len(strands) == 1
    holders = {"p_a", "p_b"}
    acts = [("p_a", "x"), ("p_a", "y"), ("p_b", "x"), ("p_c", "x"), ("p_c", "y"), ("p_d", "x"), ("p_e", "z")]
    assert H.matched_holders(holders, acts) == {"p_a": "p_c", "p_b": "p_d"}             # same count and same verb mix, never a holder
    assert H.matched_holders({"p_e"}, acts) == {}                                       # nobody else acts in that mix: no match is claimed


def test_cr97_the_block_prints_columns_a_to_h_and_the_spread_and_writes_nothing():
    w = _lines_world()
    before = (w.content_hash(), len(w.log))
    nums = {}
    text = "\n".join(H.strands_block(w, 0, numbers=nums))
    for col in ("(a) PLOT POINTS", "(a') CLOSURE CLASS", "(b) CHAINS", "(c) OFFICE INFLUENCE", "(d) REFERENT BREADTH", "(e) DISSEMINATION",
                "(f) PRESENCE", "(g) THE FIELD", "(h) EMERGENCE", "CONTROLS"):
        assert col in text, col
    assert (w.content_hash(), len(w.log)) == before                                    # CONTROL: the reading writes nothing
    assert nums["strands"] == 3 and nums["plot_share"] == 1.0
    spread = "\n".join(H.spread_lines({0: nums, 1: {**nums, "plot_share": 0.5}}))
    assert "plot_share" in spread and "min 0.5" in spread and "max 1" in spread and "spread 0.5" in spread


# B11F2.06 (CR-99): the strife guard as a function over two arms' per-seed terminal-code histograms. The arms are PLANTED
# (the source: "only the planted arms are asserted"; the realm's own reading stays a reading, never a test of a count);
# the codes are the instrument's own terminal codes, not literals.
_A, _B, _C = sorted(H.terminal_codes(H.MOVES))[:3]


def test_strife_guard_reads_fail_blind_or_pass_over_planted_arms():
    """FAIL on a planted concentrator or a closed route, BLIND on a one-code off arm, PASS on two identical arms."""
    off = {0: {_A: 5, _B: 5}, 1: {_A: 6, _B: 4}, 2: {_A: 5, _B: 5}}
    spread = {0: {_A: 6, _B: 4}, 1: {_A: 5, _B: 5}}
    assert H.strife_guard(off, spread)[0] == "PASS" and H.strife_guard(off, spread)[1] == 2   # control: movement inside the off arm's own spread
    lost = {s: {_A: 10} for s in off}                                                       # clause 1: a code reached off is not reached on
    assert H.strife_guard(off, lost) == ("FAIL", 2)
    conc = {s: {_A: 9, _B: 1} for s in off}                                                 # every off code still reached; one code's share rises past the spread
    assert H.strife_guard(off, conc) == ("FAIL", 2)
    # an on-arm key holding an explicit zero count reaches nothing: `Counter.update` keeps the key, but a code with no endings on is not reached on
    off3 = {0: {_A: 6, _B: 2, _C: 2}, 1: {_A: 2, _B: 6, _C: 2}}
    zero = {0: {_A: 4, _B: 4, _C: 0}, 1: {_A: 4, _B: 4, _C: 0}}
    assert H.strife_guard(off3, zero) == ("FAIL", 3)
    assert H.strife_guard(off3, {s: {c: n for c, n in h.items() if n} for s, h in zero.items()}) == ("FAIL", 3)   # control: the same arm without the zero key reads as ever
    assert H.strife_guard(off3, {0: {_A: 3, _B: 3, _C: 1}, 1: {_A: 3, _B: 3, _C: 1}})[0] == "PASS"            # control: a nonzero count of every code reached off is no closed route
    # a closed route is seen even by a one-code off arm, which cannot judge a concentration (BLIND replaces PASS, never FAIL)
    assert H.strife_guard({0: {_A: 10}}, {0: {_B: 10}}) == ("FAIL", 1)
    assert H.strife_guard({0: {_A: 5, _B: 5}, 1: {}}, {0: {_A: 100, _B: 1}}) == ("FAIL", 2)      # a seed that reached no terminal does not widen the spread and hide a concentrator
    # BLIND: an off arm that saw one code saw nothing.
    off = {0: {_A: 10}, 1: {_A: 8}}
    assert H.strife_guard(off, {s: dict(h) for s, h in off.items()}) == ("BLIND", 1)        # identical arms, but a guard that saw one code saw nothing
    assert H.strife_guard(off, {0: {_A: 5, _B: 5}, 1: {_A: 5, _B: 5}}) == ("BLIND", 1)      # an on arm that concentrates nothing and spreads out is still unread
    assert H.strife_guard({0: {}, 1: {}}, {0: {_A: 1}}) == ("BLIND", 0)                      # no terminal at all in the off arm
    # PASS: two identical arms.
    off = {0: {_A: 4, _B: 3, _C: 1}, 1: {_A: 2, _B: 4, _C: 2}}
    assert H.strife_guard(off, {s: dict(h) for s, h in off.items()}) == ("PASS", 3)


def test_a_death_that_empties_a_seat_reads_as_a_turn_though_the_dead_mans_tenure_left_the_store():
    """`_is_turn` reads the Receipt a death's `tenure.closed` writes on the Office (`death_seats` reads the same), since `World.remove_person` took the holder's `hold` edge out of `w.tenures`
    with him. The Office's Receipt carries field `exists`, the shape MATTER's `_die` writes."""
    from engine.season.data.matrix import Step, WriteClass
    from engine.season.harness.corpus_run import death_seats
    from engine.season.loop.driver import mint_token
    w = _world()
    assert any(t.kind == "hold" and t.subject == "p_high" and t.object == "off_duke" and t.live for t in w.tenures)
    w.step = Step.MATTER
    w.write("exists", mint_token(w, WriteClass.MATTER), lambda: w.remove_person("p_high"), record_kind="Person", fieldname="exists", driver="Event",
            emits="person.died", subject="p_high", causes=[ROOT])
    assert "p_high" not in w.persons and not any(t.object == "off_duke" for t in w.tenures)      # the seat's edge left the store with its holder
    w.acts.append(Act(id="a_kill", actor="p_low", verb="fight", payload={"subject": "p_high"}))
    w.log.append(Event("d1", "person.died", [P.apparatus_receipt(w, "p_high", "set", "Event", "exists")], ["a_kill"], 1, None))
    w.log.append(Event("d2", "tenure.closed", [P.apparatus_receipt(w, "off_duke", "set", "Event", "exists")], ["a_kill"], 1, None))
    assert death_seats(w)["d1"] == frozenset({"off_duke"})                            # (the write's own `person.died` stays in the log, naming no seat)
    (s,) = [x for x in W.flows_in(w, H.terminal_for(w)).strands if "d2" in {m.event for m in x.moves}]
    assert [m.event for m in s.moves][-2:] == ["d1", "d2"] and "off_duke" in s.referents
    assert H.strand_turns(w, s) == frozenset({"d2"})                                  # the seat's closing is a turn; the death before it is not
