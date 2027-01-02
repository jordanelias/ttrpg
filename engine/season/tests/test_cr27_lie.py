"""v11 CR-27 (M9 taken (a)): `lie`, a spoken falsehood on a held cell claim (`H-357`; H-198 rule (i)).

`lie` is `tell`'s row with a false value: the same cell, the same contest, the same kinds, and a `said` that
`queries/person_q.py::lie_said_of` has made false at CHOOSE. It is offered while `Fixtures lie_offered` is True
(SHIPPED), `False` the swept control, and the offer is gated in `decision/options.py::opening_set`, not in
`loop/driver.py::resolvable_verbs()`. What is offered must gain its teller something, and who did a deed is lied about too (LIES, H-198: `test_lies.py`).

FALSIFIER: teller T holds `(Hh, stores:grain, 8)` firsthand, hearer H holds the same firsthand, hearer K holds
nothing on the cell. At True, T's `lie(Hh, to=K)` deposits a value other than 8 with K, T's cell claim is unchanged,
every emitted kind is one of `tell`'s where nobody there knows better, and after `lie(Hh, to=H)` H's `record(H, T)` reads below 1.0 while an honest
teller's reads 1.0 or more. PLANTED FAILURES (run 2026-11-08, each restored): `lie_said_of` returning `said_of`'s
true value reddens `test_a_lie_to_a_hearer_who_holds_nothing_...`, `test_a_lie_to_a_hearer_who_holds_the_cell_...`
and the unit tests; `opening_set`'s gate removed reddens `test_at_the_control_...`.
CONTROL: T forming `tell(Hh, to=K)` deposits 8; at False `lie` is absent from T's offered candidates, and the
realm at False is the pre-item realm (a scratch reading in the commit: `build_realm(0)` ×1 / ×2 at False equal the
base hashes).
"""
from __future__ import annotations

import dataclasses

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.verbs import LIE_VERBS, VERB_TABLE
from ..decision import options as OPT
from ..decision.options import opening_set, record
from ..epistemic import Seen
from ..harness import probes as P
from ..harness.play_surface import dispatching_chooser
from ..loop import witness as W
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..seam.wrappers import sigma
from engine.substrate import composition
from ..queries import person_q as PQ
from ..queries.inputs import Margin
from ..queries.person_q import drifted, lie_said_of, lossy_copy, said_of
from ..state.carriers import Act, Claim, Event, Question, Scene, View
from ..state.ids import H

T, HOLDER, KNOWNOT = "p_low", "p_mid", "p_other"     # all three stand in `Hh`
CELL = ("Hh", "stores:grain")
TRUE_VALUE = 8
TELL_KINDS = {k for row in (VERB_TABLE["tell"],) for k in (*row.emits, *row.emits_on_refusal)}


@pytest.fixture(autouse=True)
def _no_season_stock_report(monkeypatch):
    """This file isolates a lie's and a partial telling's deposit from every other claim: `stock_report` is `crossing` here (the control; B12c.34 shipped `season`, which deposits a `stores:grain`
    claim into a seat-holder's ledger at MATTER and moved what the liar and the knower hold)."""
    from engine.season.data.fixtures import DEFAULT_FIXTURES as _DF
    monkeypatch.setitem(_DF._v, "stock_report", "crossing")


def _world(lie_offered=True, record_gain=None):
    w = P.tiny_world()
    if record_gain is not None:
        w.fixtures = w.fixtures.sweep("record_gain", record_gain)
    w.fixtures = w.fixtures.sweep("lie_offered", lie_offered)
    for pid in (T, HOLDER):               # each looked on day 1, and T saw neither of the others there then
        w.persons[pid].ledger.append(Claim(f"c_held_{pid}", pid, *CELL, TRUE_VALUE, 0, "firsthand", 80, "own", 1))
    # LIES: `Hh` is T's home, and to T's knowledge each hearer holds an office and could ask for what is in it: so a lie that there is less serves T
    opened = PQ.TENURE_OPENED
    for day, (pid, seat) in enumerate(((HOLDER, "off_king"), (KNOWNOT, "off_senior_inquisitor")), 2):
        for x in (pid, seat):
            w.persons[T].ledger.append(Claim(f"c_seat_{x}", T, x, opened, True, 0, "firsthand", 80, "own", day))
    assert not [c for c in w.persons[KNOWNOT].ledger if c.subject == "Hh"], "fixture: K must hold nothing on Hh"
    for pid in (HOLDER, KNOWNOT):         # T knows both hearers (`known_persons`) and has seen each since he moved (`present_persons`, the shipped
                                          # `telling_hearers` arm `seen_since_move`), so `opening_set` forms a `to` for each
        w.persons[T].ledger.append(Claim(f"c_knows_{pid}", T, pid, PQ.KNOWN_PERSON_CLAIM["predicate"], True, 0,
                                         "firsthand", 80, "own"))
        w.persons[T].ledger.append(Claim(f"c_sees_{pid}", T, "Hh", PQ.SEEN_PREDICATE, Seen(who=pid), 0,
                                         "firsthand", 80, "own"))
    return w


def _cands(w, pid=T, subject="Hh"):
    p = w.persons[pid]
    q = Question("q_cr27", "claim_landed", (subject,), "")
    return opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures)


def _candidate(w, verb, to, subject="Hh"):
    got = [c for c in _cands(w, subject=subject) if c.verb == verb and c.subject == subject and c.operands.get("to") == to]
    return got[0] if got else None


def force_sitting(m, net, ob=2):
    """B24p.99: `lie` and `tell` proceed, so the margin the single roll's entry was planted with is planted on the sitting's own verdicts: each
    verdict of the real sitting becomes `Margin(net, ob)`, which the host grades on the one ladder as it grades any. `m` is a `monkeypatch`."""
    real = composition.require

    def forced(role):
        proceed = real(role)
        if role != sigma.PROCEEDING_ROLE:
            return proceed

        def entry(inp, rng):
            out = proceed(inp, rng)
            return dataclasses.replace(out, verdicts=tuple((i, Margin(net=net, ob=ob)) for i, _ in out.verdicts))
        entry.__module__ = proceed.__module__           # `_proceeding_module` reads the module off the entry
        return entry
    m.setattr(composition, "require", forced)


def _season(monkeypatch, w, verb, to, net=3, subject="Hh", operands=None):
    """One season in which T is handed the ONE act the offered candidate makes (payload as `pack_scenes` builds
    it) and nobody else chooses; the sitting's verdicts are forced to `net` against obstacle 2. Returns the events."""
    if operands is None:
        cand = _candidate(w, verb, to, subject)
        assert cand is not None, f"`{verb}` to {to} was not offered"
        operands = cand.operands
    d = SeasonDriver(w)                  # constructed first: the registrar fills the module table
    asked = []

    def choose(p, v, s, ask_budget, auto):
        if asked:
            return []
        asked.append(1)
        aid = H(w.world_seed, w.tick, p.id, f"act:{verb}:{to}")
        return [Scene(H(w.world_seed, w.tick, p.id, "scene:cr27"), p.id,
                      [Act(aid, p.id, verb, payload={"subject": subject, **operands})])]

    with monkeypatch.context() as m:
        force_sitting(m, net)
        d.season(dispatching_chooser(P.NOCHOOSE, {T: choose}), question=None,
                 contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert asked, "the teller was never asked"
    return [e for e in w.log if e.kind in TELL_KINDS or e.kind.startswith("lie")]


def _told(w, pid):
    return [c for c in w.persons[pid].ledger if c.source == "told_by" and (c.subject, c.predicate) == CELL]


def _teller_cell(w):
    return [(c.subject, c.predicate, c.value, c.confidence, c.source, c.chain)
            for c in w.persons[T].ledger if (c.subject, c.predicate) == CELL]


# ---- the falsifier ------------------------------------------------------------------------------

def test_a_lie_to_a_hearer_who_holds_nothing_deposits_a_false_value_and_leaves_the_teller(monkeypatch):
    w = _world()
    w.persons[HOLDER].ledger[:] = [c for c in w.persons[HOLDER].ledger if (c.subject, c.predicate) != CELL]      # nobody there knows better (`test_lies.py` has the one who does)
    before = _teller_cell(w)
    evs = _season(monkeypatch, w, "lie", KNOWNOT)
    told = _told(w, KNOWNOT)
    assert len(told) == 1 and told[0].value != TRUE_VALUE, [(c.value, c.chain) for c in told]
    assert told[0].value == 4, "ceil(0.5 * 8) = 4 below 8: one whole step of `told_drift_band`'s unit, and less, never more: that is what serves T (LIES)"
    assert told[0].chain == (T,), "the liar is the origin of what he says"
    assert _teller_cell(w) == before, "a lie changes nothing the liar holds"
    kinds = {e.kind for e in evs}
    assert "news.told" in kinds and kinds <= TELL_KINDS, kinds
    assert not any(e.kind.startswith("lie") for e in w.log), "nobody knew better, so nobody called it"


def test_a_lie_to_a_hearer_who_holds_the_cell_firsthand_lowers_the_liars_record_and_an_honest_teller_does_not(
        monkeypatch):
    w = _world(record_gain=0.5)
    _season(monkeypatch, w, "lie", HOLDER)
    told = _told(w, HOLDER)
    assert len(told) == 1 and told[0].value != TRUE_VALUE, "the lie must reach a hearer who already holds the truth"
    assert record(w.persons[HOLDER], T, w.fixtures) < 1.0
    honest = _world(record_gain=0.5)
    _season(monkeypatch, honest, "tell", HOLDER)
    assert record(honest.persons[HOLDER], T, honest.fixtures) >= 1.0


def _room_items(monkeypatch, verb):
    """Every item `_items_of` seats in a sitting the one act of `verb` opens (S-R04.c3.07's observer: the real sitting, not a call of the seam)."""
    seen, real = [], sigma._items_of

    def spy(*a, **k):
        out = real(*a, **k)
        seen.extend(out)
        return out
    monkeypatch.setattr(sigma, "_items_of", spy)
    _season(monkeypatch, _world(), verb, KNOWNOT)
    return seen


def test_v17_news5_a_newly_told_claim_is_set_against_what_the_hearer_already_saw():
    """v17 NEWS/5: he saw the cell BEFORE he last deliberated and hears of it now; the existing path reads only a look that lands after."""
    failures = []
    for name, saw_at, said, caught in (("a lie about what he saw", 5, 0, True), ("the truth", 5, 1, False), ("a sighting from an earlier season may be stale", 4, 0, False)):
        from ..queries import world_q
        w = P.tiny_world()
        p = w.persons["p_mid"]
        w.tick = 5
        p.ledger.append(Claim("c_saw", "p_mid", "Hh", "condition:granary", 1, saw_at, "firsthand", 1, "own", 0))
        p.ledger.append(Claim("c_told", "p_mid", "Hh", "condition:granary", said, 5, "told_by", 1, "own", 2, chain=("p_low",)))
        qs = world_q.contradicted_tellers(w, p, since=(5, 1))
        if bool(qs) is not caught:
            failures.append((name, qs))
            continue
        if caught:
            assert qs[0].about == "c_told" and tuple(qs[0].referents) == ("p_low",), qs
            p.ledger.append(Claim("c_told_again", "p_mid", "Hh", "condition:granary", 7, 5, "told_by", 1, "own", 2, chain=("p_low",)))
            assert [q.about for q in world_q.contradicted_tellers(w, p, since=(5, 1))] == ["c_told"], "one liar, two false figures of one cell: asked about once"
            p.ledger.append(Claim("c_look", "p_mid", "Hh", "condition:granary", 1, 5, "firsthand", 1, "own", 3))
            assert [(q.about, tuple(q.referents)) for q in world_q.contradicted_tellers(w, p, since=(5, 1))] == [("c_look", ("p_low",))], "one liar, two false figures and a look: asked about once"
    assert not failures, failures


def test_a_spoken_lie_brings_its_false_word_to_the_sitting_and_a_tell_does_not(monkeypatch):
    lied = _room_items(monkeypatch, "lie")
    assert any(i.sincere is False and i.kind == "testimony" and i.source == T for i in lied), lied
    told = _room_items(monkeypatch, "tell")
    assert not any(i.sincere is False for i in told), told


def test_the_control_tell_to_the_same_hearer_deposits_the_true_value(monkeypatch):
    w = _world()
    evs = _season(monkeypatch, w, "tell", KNOWNOT)
    told = _told(w, KNOWNOT)
    assert [c.value for c in told] == [TRUE_VALUE] and told[0].chain == (T,), told
    assert {e.kind for e in evs} <= TELL_KINDS


def test_at_the_control_lie_is_absent_from_the_offered_candidates_and_tell_is_not():
    off, on = _world(lie_offered=False), _world(lie_offered=True)
    assert not [c for c in _cands(off) if c.verb == "lie"]
    assert [c for c in _cands(off) if c.verb == "tell"], "the control must still offer `tell`"
    lies = [c for c in _cands(on) if c.verb == "lie"]
    assert lies and all(c.operands["said"].value != TRUE_VALUE for c in lies), lies
    assert DEFAULT_FIXTURES.get("lie_offered") is True, "SHIPPED True"


def test_the_offer_is_gated_in_opening_set_and_not_in_resolvable_verbs():
    assert "lie" in resolvable_verbs()          # `resolvable_verbs()` takes no fixtures: it cannot read the switch
    import inspect
    assert "lie_offered" not in inspect.getsource(resolvable_verbs)


# ---- the row ------------------------------------------------------------------------------------

def _less_own_kind(col, own=("scruple.overridden", "wrong.told", "warning.given")):
    """A column less `scruple.overridden` (B10.24), since `lie` may be a line of somebody's: the one kind of its own; and less `wrong.told` (FIELDWORK) and `warning.given` (ED-IN-0634), `tell`'s alone: a lie tells on nobody and warns nobody."""
    if isinstance(col, dict):
        return {k: _less_own_kind(v, own) for k, v in col.items()}
    return type(col)(k for k in col if k not in own) if isinstance(col, (tuple, list)) else col


def test_the_row_shares_tells_cell_and_kinds_and_mints_no_kind_of_its_own():
    lie, tell = VERB_TABLE["lie"], VERB_TABLE["tell"]
    for col in ("eligibility", "beneficiary", "counterparty", "contests", "requires_typed", "emits",
                "emits_on_refusal", "writes", "emits_by_degree", "refusals_by_clause"):
        assert _less_own_kind(getattr(lie, col)) == _less_own_kind(getattr(tell, col)), col
    assert "wrong.told" in tell.emits and "wrong.told" not in lie.emits
    assert all("warning.given" in kinds for kinds in tell.emits_by_degree.values()) and "warning.given" not in lie.emits      # ED-IN-0634: a lie warns nobody
    assert LIE_VERBS == {"lie"}
    assert {k for r in VERB_TABLE.values() for k in (*r.emits, *r.emits_on_refusal) if k.startswith("lie")} == {"lie.called"}


# ---- the false-value rule -----------------------------------------------------------------------

def _claim(pred, value, pid="x", chain=()):
    return Claim(f"c_{pred}_{value}", pid, "S", pred, value, 0, "firsthand", 70, "own", chain=chain)


def test_a_number_moves_one_whole_step_sign_preserving_and_never_across_zero():
    fx = DEFAULT_FIXTURES                                    # band 0.5
    got = {v: lie_said_of([_claim("stores:grain", v)], "S", fx) for v in (8, 1, -8, -1, 3, -3)}
    assert {v: [s.value for s in said] for v, said in got.items()} == {
        8: [12, 4], 1: [2], -8: [-4, -12], -1: [-2], 3: [5, 1], -3: [-1, -5]}       # one `Said` per direction; a step that would reach zero is dropped, not flipped
    for v, said in got.items():
        assert said, v
        for s in said:
            assert s.value != v and (s.value > 0) == (v > 0), (v, s.value)
            assert s.chain == () and s.confidence == 70 and (s.subject, s.predicate) == ("S", "stores:grain")


def test_a_lie_or_a_half_report_about_a_sites_condition_still_drifts_the_number():
    """GOODS/1: a Site's `condition` is an amount though no verb row compares it now -- a liar moves it a step either way (never `0 if held else 1`), and a lossy copy moves it too."""
    fx = DEFAULT_FIXTURES
    said = lie_said_of([_claim("condition", 900)], "S", fx)
    assert sorted(x.value for x in said) not in ([0], [1]) and len(said) == 2 and all(x.value > 0 for x in said), said
    assert any(lossy_copy("condition", 900, fx.get("told_drift_band"), sel) != 900 for sel in range(40))


def test_a_numeric_lie_has_both_directions_and_the_one_that_serves_is_offered():
    """B11.54: a liar of a held amount may say it moved either way -- `lie_said_of` gives one `Said` per direction (the upward whole step, then the downward), and since LIES `opening_set`
    forms the one that serves its teller, that there is less at home than there is; the control, a `tell` (a row not in `lie_verbs`), forms the one Candidate saying the held value as it holds it. A step that
    would reach zero comes back as the upward one, so a held 1 has one false number (2), not two."""
    fx = DEFAULT_FIXTURES                                    # band 0.5
    assert [s.value for s in lie_said_of([_claim("stores:grain", 8)], "S", fx)] == [12, 4]
    assert [s.value for s in lie_said_of([_claim("stores:grain", 1)], "S", fx)] == [2]
    assert [s.value for s in lie_said_of([_claim("stores:grain", -3)], "S", fx)] == [-1, -5]
    assert lie_said_of([_claim("stores:grain", 0)], "S", fx) == ()
    for said in lie_said_of([_claim("stores:grain", 8)], "S", fx):
        assert said.chain == () and said.confidence == 70 and (said.subject, said.predicate) == ("S", "stores:grain")
    w = _world()
    lies = [c.operands["said"].value for c in _cands(w) if c.verb == "lie" and c.operands.get("to") == KNOWNOT]
    assert set(lies) == {4}, lies
    told = [c.operands["said"] for c in _cands(w) if c.verb == "tell" and c.operands.get("to") == KNOWNOT]
    held = [(c.subject, c.predicate, c.value) for c in w.persons[T].ledger]
    assert told and all((s.subject, s.predicate, s.value) in held for s in told), told         # the control: a row not in `lie_verbs` says only what is held
    tells = [s.value for s in told if (s.subject, s.predicate) == CELL]         # B98.17 (`said_choices` 2): he may also tell a second claim of the subject
    assert tells and set(tells) == {TRUE_VALUE}, tells


def test_a_held_zero_a_band_of_zero_a_non_roster_value_and_a_non_cell_have_nothing_false_to_say():
    fx = DEFAULT_FIXTURES
    assert lie_said_of([_claim("stores:grain", 0)], "S", fx) == ()
    assert lie_said_of([_claim("stores:grain", 8)], "S", fx.sweep("told_drift_band", 0)) == ()
    assert lie_said_of([_claim("held_by:p", "a string")], "S", fx) == ()
    assert lie_said_of([_claim("person.died", True)], "S", fx) == ()            # a deed kind: no deed lie
    assert lie_said_of([_claim("seen", object())], "S", fx) == ()
    assert lie_said_of([], "S", fx) == ()


def test_a_truth_value_becomes_the_other_member_of_its_roster():
    fx = DEFAULT_FIXTURES
    assert [s.value for s in lie_said_of([_claim("held_by:p", True)], "S", fx)] == [False]
    assert [s.value for s in lie_said_of([_claim("held_by:p", False)], "S", fx)] == [True]


def test_a_cell_is_lied_about_even_when_a_deed_is_the_teller_s_newest_claim():
    deed = Claim("c_deed", "x", "S", "news.told", True, 9, "firsthand", 99, "own")
    got = lie_said_of([_claim("stores:grain", 8), deed], "S", DEFAULT_FIXTURES)
    assert got and {s.predicate for s in got} == {"stores:grain"} and [s.value for s in got] == [12, 4]


def test_the_liars_number_and_the_channels_lossy_copy_are_one_rule(monkeypatch):
    """No second copy of `_told_value`'s clauses: both call `person_q.drifted` (the told copy through `person_q.lossy_copy` since B26.07). Pinned by replacing the one owner."""
    assert drifted(8, 0.5, 0, whole_band=True) == 12
    held = Claim("c_h", "x", "S", "stores:grain", 8, 0, "firsthand", 70, "own")
    w = P.tiny_world()
    ev = Event("ev_x", "news.told", [], ["a_x"], 0, "Partial", ())
    assert W._told_value(w, "p_mid", ev, held) != 8, "the lossy copy at Partial drifts a number"
    monkeypatch.setattr(PQ, "drifted", lambda *a, **k: "owner")      # B26.07: `_told_value` reaches it through `person_q.lossy_copy`
    assert W._told_value(w, "p_mid", ev, held) == "owner"
    assert [s.value for s in lie_said_of([held], "S", DEFAULT_FIXTURES)] == ["owner"]


# ---- a rumour garbles only an amount (v12 B11.51, `16_PESSIMIST_FI_A` edits 1-3) ----------------------------------

def _partial_telling(w, hearer, held, n):
    """What `hearer` receives when the `n`th `Partial` telling of `held` reaches him (a distinct event id per hop, so a distinct draw)."""
    return W._told_value(w, hearer, Event(f"ev_hop{n}", "news.told", [], [f"a_hop{n}"], 0, "Partial", ()), held)




def test_unshared_first_prefers_a_deed_to_a_quantity_to_an_existence_reading():
    """B11.52: at `unshared_first` a teller holding a deed claim (OLDEST), a `stores` amount and a NEWER `exists:Person` reading says the deed; with the deed removed,
    the amount, not the newer existence reading (an existence reading is in `QUANTITY_STEMS`' complement, so it falls in `other`); at `newest` (the control) the newest."""
    from ..data.verbs import DEED_KINDS, QUANTITY_STEMS
    transport = {k for v in ("tell", "lie") for k in (*VERB_TABLE[v].emits, *VERB_TABLE[v].emits_on_refusal)}
    deed = sorted(DEED_KINDS - transport)[0]
    assert "exists" not in QUANTITY_STEMS and "stores" in QUANTITY_STEMS

    def claim(n, predicate, value, when):
        return Claim(f"c{n}", "T", "S", predicate, value, when, "firsthand", 100, "own")
    d, q, e = claim(1, deed, True, 1), claim(2, "stores:grain", 8, 3), claim(3, "exists:Person", 1, 5)
    fx = DEFAULT_FIXTURES.sweep("said_slant", "unshared_first")
    assert said_of([d, q, e], "S", fx).predicate == deed
    assert said_of([q, e], "S", fx).predicate == "stores:grain"
    assert said_of([e], "S", fx).predicate == "exists:Person"                       # an existence reading is still said when it is all he holds (`other`)
    assert said_of([d, q, e], "S", DEFAULT_FIXTURES).predicate == "stores:grain"      # v17 NEWS/2: nor does `newest` say it while he holds anything else




def test_existence_lie_is_a_negation():
    """A lie about an existence reading says the other truth value (`0` for `1`, `1` for `0`), never a whole-band drift of it (`2`)."""
    fx = DEFAULT_FIXTURES
    assert [s.value for s in lie_said_of([_claim("exists:Person", 1)], "S", fx)] == [0]
    assert [s.value for s in lie_said_of([_claim("exists:Person", 0)], "S", fx)] == [1]       # a held 0 has a false thing to say here, unlike an amount
    for v in (0, 1):
        (got,) = lie_said_of([_claim("exists:Record", v)], "S", fx)
        assert got.value in (0, 1) and got.value != v and (got.subject, got.predicate) == ("S", "exists:Record")
    assert [s.value for s in lie_said_of([_claim("stores:grain", 8)], "S", fx)] == [12, 4]      # the control: an amount moves one whole step each way


def test_partial_telling_passes_an_existence_reading_whole():
    """`(King, exists:Person, 1)` told at `Partial` down a six-hop chain reads `1` at every hop, at every hearer; no existence reading leaves {0, 1}."""
    w = P.tiny_world()
    held = Claim("c_king", "p_low", "p_king", "exists:Person", 1, 0, "firsthand", 80, "own")
    seen = []
    for hearer in ("p_mid", "p_high", "p_other"):
        for hop in range(6):
            held = dataclasses.replace(held, value=_partial_telling(w, hearer, held, hop))
            seen.append(held.value)
        held = dataclasses.replace(held, value=1)
    assert len(seen) == 18 and set(seen) == {1}, seen
    assert _partial_telling(w, "p_mid", Claim("c_k0", "p_low", "p_king", "exists:Person", 0, 0, "firsthand", 80, "own"), 0) == 0




def test_a_hand_built_lie_on_a_man_s_existence_declines_the_hearers_challenge_only_as_the_negation_it_is(monkeypatch):
    """`p1c_exists.py` (i), the lie produced by a hand-built `lie` and not a plant: T tells HOLDER `(p_other, exists:Person, v)`. After the lie HOLDER holds the
    negation `0` and his own ledger contradicts a `challenge` on `p_other` (§F1 clause 4: no such Candidate forms); after a `tell` (the control) he holds `1`
    and it does not. Before B11.51 the lie said `2`, which `exists` reads as `>= 1` -- a lie that declined nothing."""
    def hearer_declines_the_challenge(verb):
        w = _world()
        w.persons[T].ledger[:] = [c for c in w.persons[T].ledger if (c.subject, c.predicate) != ("p_other", "exists:Person")]
        w.persons[T].ledger.append(Claim("c_exists", T, "p_other", "exists:Person", 1, 0, "firsthand", 80, "own"))   # the reading a refused act's observation deposits: 0/1
        pick = lie_said_of if verb == "lie" else said_of
        said = pick([c for c in w.persons[T].ledger if c.id == "c_exists"], "p_other", w.fixtures)
        _season(monkeypatch, w, verb, HOLDER, subject="p_other", operands={"to": HOLDER, "said": said[0] if verb == "lie" else said})
        told = [c for c in w.persons[HOLDER].ledger if c.source == "told_by" and (c.subject, c.predicate) == ("p_other", "exists:Person")]
        assert len(told) == 1, told
        return told[0].value, PQ.belief_contradicts(w.persons[HOLDER], VERB_TABLE["challenge"], "p_other", {"subject": "p_other"})
    assert hearer_declines_the_challenge("lie") == (0, True)
    assert hearer_declines_the_challenge("tell") == (1, False)


# ---- a hearer who knows the figure hears it as he holds it (v12 B11.55, `16_PESSIMIST_SC_E` edit 1) ----------------

def test_knower_hears_true_on_a_partial_telling(monkeypatch):
    """B11.55, AMENDED BY LIES: a `Partial` telling of an amount (net 2 against obstacle 2) to a hearer who holds that cell FIRSTHAND is heard as it was said, never garbled. An honest
    teller (`tell`: 8) says his own figure, so no copy lands and his `record` does not fall. A liar (`lie`: 4) is heard to say 4, and his record falls: this pinned the opposite until LIES (a
    half-good lie was heard as the truth, so it was never caught by somebody who had seen it), against the ruling that what one has seen outweighs what one is told. A hearer
    who holds nothing on the cell still receives the drifted copy, so the arm touches the knower and nobody else."""
    for verb, heard in (("tell", []), ("lie", [4])):
        w = _world(record_gain=0.5)
        evs = _season(monkeypatch, w, verb, HOLDER, net=2)
        assert [e.degree for e in evs if e.kind == "news.told"] == ["Partial"], [(e.kind, e.degree) for e in evs]
        assert [c.value for c in _told(w, HOLDER)] == heard, (verb, [(c.value, c.chain) for c in _told(w, HOLDER)])
        assert (record(w.persons[HOLDER], T, w.fixtures) < 1.0) is (verb == "lie"), verb
    for verb in ("tell", "lie"):
        got = []
        for arm in (True, False):
            w = _world(record_gain=0.5)
            w.fixtures = w.fixtures.sweep("knower_hears_true", arm)
            _season(monkeypatch, w, verb, KNOWNOT, net=2)
            got.append([c.value for c in _told(w, KNOWNOT)])
        assert got[0] == got[1] and len(got[0]) == 1 and got[0][0] != (TRUE_VALUE if verb == "tell" else 4), (verb, got)   # the drifted copy, either arm
