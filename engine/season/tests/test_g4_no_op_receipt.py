"""G4 -- `NoOpReceipt` and the final effect contract. Plan position 7.

`04 §C.2`: *"before = get(); store._set(); after = get() -- THE GATE APPLIES THE WRITE / before ==
after or raise NoOpReceipt -- F9"*, and `04:559-564`: *"A receipt with `before == after` IS minted
by the gate -- so `work` emitting `site.worked` while accumulating no delta, which is the instance
`ID-9` is written from, passes the check unchanged. The append-side test could not observe the
failure it excludes; the write side can."*

What each block proves, and the control that stops it passing vacuously:

  1. THE PLAN'S FALSIFIER, SHARPENED. An effect that names a subject and moves nothing is refused:
     at least one refusal Event for the act, and ZERO `set` receipts on that subject in anything
     the fold emits. Control, in the same test: with the gate's comparison switched off (every
     read unequal -- the pre-G4 contract), the same planted effect SUCCEEDS with a receipt on the
     subject, so the assertion can observe the failure it excludes.
  2. AN EFFECT STILL ON THE RETIRED CONTRACT (mutate, return ids) is refused by TYPE, not admitted
     as a closure.
  3. F3 BEFORE F9. An effect that names an unmoved subject AND writes somebody else's edge with no
     basis is `NotYours`, and the edge is put back -- never excused as a no-op that left it
     standing. The control: the same effect minus the unlawful write is `NoOpReceipt`.
  4. A NO-OP PUTS BACK THE TENURES ITS CLOSURE TOUCHED, even lawful ones, so a refusal Event never
     stands beside an edge the refused write opened.
  5. PER-EFFECT DECISIONS, EACH WITH ITS CONTROL: `fight` (renamed from `kill / wound`, plan
     `FIGHT-RENAME`) judges body and existence, and a refused wound scars nobody (IN-08 H3); a second identical `convene` in
     one season is refused and a reschedule is not; a
     `transfer` from a rung to itself is refused and a real one is made.

`work`'s own falsifier -- per act AND per site, both judgments -- is
`test_season_shape.py::test_w8_work_emits_a_success_only_when_the_site_moves`.
"""
import pytest

from engine.season.data.matrix import Step, WriteClass
from engine.season.gaps import InstrumentDefect
from engine.season.harness import probes as P
from engine.season.loop import effects as _effects
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.state.carriers import Act, Receipt, Tenure
from engine.season.state.gate import Change, NoOpReceipt, Subject
from engine.season.state.world import World
from engine.season.trace_log import TRACE

from ._scar_helpers import wounded as _wounded
from .test_u7_remit import _waits


def _driver(w):
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    return d


# B25.06 (S2B §1): `utter`, the host, is TYPED (`holds`: the speaker holds a claim on what he speaks of) and DRAWN (`contests: "a standing"`). The host act
# therefore names a subject `p_low` holds a claim on, and folds at a PLANTED Partial -- the band whose kinds are the old undrawn act's (`proposition.uttered`
# alone) -- through the same fold and gate (`_fold`), so every assertion below reads what it read before.
HOST_SUBJECT = "Hh"


def _host_act(w, act_id):
    from engine.season.state.carriers import Claim
    w.persons["p_low"].ledger.append(Claim(f"c_host_{act_id}", "p_low", HOST_SUBJECT, "seen", True, 0, "firsthand", 100, "own"))
    return Act(id=act_id, actor="p_low", verb="utter", payload={"subject": HOST_SUBJECT})


def _fold_host(w, act_id, d=None):
    """The host `utter` folded at a planted Partial through the real fold and gate; the Events."""
    from engine.season.seam.contest import Resolution
    d = d or _driver(w)
    w.step, w.frozen = Step.RESOLVE, False
    return d._fold(w, mint_token(w, WriteClass.ACTS), _host_act(w, act_id), Resolution("Partial", {}))


def _set_receipts_on(evs, sid):
    return [c for e in evs for c in e.changes
            if isinstance(c, Receipt) and c.subject == sid and c.mode == "set"]


def _plant(monkeypatch, verb, effect):
    monkeypatch.setitem(_effects.EFFECTS, verb, effect)


# ======================================================================================
# 1 -- THE PLAN'S FALSIFIER, SHARPENED, WITH ITS CONTROL
# ======================================================================================

def test_g4_an_effect_that_names_a_subject_and_moves_nothing_is_refused(monkeypatch):
    """`utter` is the host because only a WAR utterance meets a precondition (B21.62), so nothing but the gate stands
    between the planted effect and a success; its refusal is the row's own `utter.refused`. The
    planted effect names the rung `Hh` -- a real, present entity -- and writes nothing."""
    _plant(monkeypatch, "utter",
           lambda w, a, res=None: Change((Subject.entity("rungs", "Hh"),), lambda: None))
    w = P.tiny_world()
    evs = _fold_host(w, "g4_plant")
    mine = [e for e in evs if e.causes and e.causes[0] == "g4_plant"]
    refused = [e for e in mine if e.kind == "utter.refused"]
    assert len(refused) >= 1, [e.kind for e in mine]
    assert not [e for e in mine if e.kind == "proposition.uttered"], [e.kind for e in mine]
    assert _set_receipts_on(evs, "Hh") == [], (
        "a `set` receipt names `Hh` though nothing wrote it -- the gate minted for a no-op")

    # THE CONTROL: the gate compares nothing (every read unequal), which is the contract before
    # G4 -- the fold minted for whatever the effect named. The same plant must now SUCCEED with a
    # receipt on `Hh`; if it did not, the assertions above could not tell G4 from a broken effect.
    monkeypatch.setattr(World, "state_of", lambda self, s: object())
    w = P.tiny_world()
    evs = _fold_host(w, "g4_plant")
    assert [e.kind for e in evs] == ["proposition.uttered"], [e.kind for e in evs]
    assert len(_set_receipts_on(evs, "Hh")) == 1


def test_g4_an_effect_still_on_the_retired_contract_is_refused_by_type(monkeypatch):
    """The pre-G4 shape -- mutate (here: nothing) and return the ids -- must not slip back in as a
    closure the gate does not judge. `World.write` refuses a change that is not a `Change`."""
    _plant(monkeypatch, "utter", lambda w, a, res=None: ["Hh"])
    w = P.tiny_world()
    with pytest.raises(InstrumentDefect) as e:
        _fold_host(w, "g4_old")
    assert "Change" in str(e.value), str(e.value)


# ======================================================================================
# 2 -- F3 IS ASKED BEFORE F9, AND A NO-OP PUTS BACK WHAT IT TOUCHED
# ======================================================================================

def test_g4_an_unlawful_edge_write_is_not_yours_even_when_nothing_named_moved(monkeypatch):
    """The effect names `Hh` (unmoved) and, unnamed, closes `p_high`'s seat on `off_duke` -- an
    edge `p_low` has no basis to write (no seat in `via`). If F9 were asked first the write would
    be refused as a NO-OP and, F9 not being an authority check, the order of the two raises would
    decide whether the closure is put back. It must be the gate's `NotYours` -- which the fold
    emits as the row's refusal (`utter.refused`, since B21.62: it was the fold's `act.refused` while the row declared none), H-143 -- and the seat must
    be live."""
    def plant(w, a, res=None):
        seat = next(t for t in w.tenures if t.id == "t9")
        return Change((Subject.entity("rungs", "Hh"),), lambda: setattr(seat, "until", w.tick))
    _plant(monkeypatch, "utter", plant)
    w = P.tiny_world()
    with TRACE.recording():
        start = len(TRACE.rows)
        evs = _fold_host(w, "g4_ny")
        decided = [r.what for r in TRACE.rows[start:] if r.channel == "DECISION"]
    assert [e.kind for e in evs] == ["utter.refused"], [e.kind for e in evs]    # H-143: emitted, not raised
    assert [t.live for t in w.tenures if t.id == "t9"] == [True], "the unlawful closure stood"
    # WHICH raise it was: both `NotYours` and `NoOpReceipt` end as `utter.refused` with the seat put back,
    # so the Event and the seat cannot tell F3-before-F9 from F9-alone; the fold's own decision row can.
    assert decided.count("utter: the gate refused the write") == 1, decided
    assert "utter wrote nothing" not in decided, decided

    # CONTROL: the same effect without the unlawful write is a plain no-op -- raised raw at the
    # gate as `NoOpReceipt`, and folded into the refusal -- so the `NotYours` above came from the
    # edge, not from the unmoved subject.
    _plant(monkeypatch, "utter",
           lambda w, a, res=None: Change((Subject.entity("rungs", "Hh"),), lambda: None))
    w = P.tiny_world()
    d = _driver(w)
    with pytest.raises(NoOpReceipt):
        w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Proposition",
                fieldname="exists", driver="Act", actor="p_low",
                change=_effects.EFFECTS["utter"](w, Act(id="g4_raw", actor="p_low", verb="utter")))
    evs = _fold_host(w, "g4_ny2", d)
    assert [e.kind for e in evs] == ["utter.refused"], [e.kind for e in evs]


def test_g4_a_no_op_puts_back_a_lawful_edge_its_closure_opened(monkeypatch):
    """`p_low` opening a `hold` of his own on the rung `Hh` is `T-m` -- lawful. The effect names
    `S`, which it does not move. The write is a no-op on everything it named, so it is refused, and
    the edge it opened beside the refusal is removed with it: a refusal Event must not stand beside
    a Tenure the refused write created."""
    def plant(w, a, res=None):
        t = Tenure("g4_side_hold", "p_low", "Hh", "hold", w.tick)
        return Change((Subject.entity("rungs", "S"),), lambda: w.add_tenure(t))
    _plant(monkeypatch, "utter", plant)
    w = P.tiny_world()
    evs = _fold_host(w, "g4_side")
    assert [e.kind for e in evs] == ["utter.refused"], [e.kind for e in evs]
    assert not [t for t in w.tenures if t.id == "g4_side_hold"], "the refused write's edge stood"

    # CONTROL: name the edge itself, and the same write is a success that keeps it.
    def named(w, a, res=None):
        t = Tenure("g4_side_hold", "p_low", "Hh", "hold", w.tick)
        return Change((Subject.edge(t),), lambda: w.add_tenure(t))
    _plant(monkeypatch, "utter", named)
    w = P.tiny_world()
    evs = _fold_host(w, "g4_side")
    assert [e.kind for e in evs] == ["proposition.uttered"], [e.kind for e in evs]
    assert [t.live for t in w.tenures if t.id == "g4_side_hold"] == [True]


# ======================================================================================
# 3 -- PER-EFFECT DECISIONS
# ======================================================================================

def _kill(w, aid, res):
    d = _driver(w)
    return [e.kind for e in d._fold(w, mint_token(w, WriteClass.ACTS),
                                    Act(id=aid, actor="p_low", verb="fight",
                                        payload={"subject": "p_mid"}), res)]


def test_g4_kill_is_judged_on_body_and_existence_and_a_refused_wound_scars_nobody():
    """`_eff_kill`'s subject is the victim read as presence and `body` -- not the whole Person.

      * A `Wounded` scene that took NO health leaves `body` where it was: refused, not
        `body.changed` (the old contract published the success over an unchanged body).
      * RE-RECORDED AT IN-08 H3. This arm swept `scar_step = 10` and asserted the scar WAS written
        on the refused wound -- a rider inside `_eff_kill`. H3 retires `_scar` and `scar_step`: the
        fold scars the act's OBSERVERS only after an outcome that MOVED state, so a refused wound
        now scars nobody. Asserted over every person, so a scar landing on anyone fails it.
      * CONTROL: a scene that took half the health moves `body` and is `body.changed` -- and DOES
        scar an observer, so the no-scar arm above can fail (`tiny_world`'s persons hold no
        pursuits, so every person is given all fifteen; without that both arms read empty)."""
    from engine.substrate import descriptors
    from ..data.rosters import PURSUITS
    from ..data.verbs import VERB_CAPABILITY
    key = VERB_CAPABILITY["fight"]

    def _with_pursuits(ceiling=True):
        """B05.09 mints a first `arms` rank for each surviving party of a `Wounded` or `Felled` fight (`_grown`), which is a
        write, so a no-op wound between non-holders is no longer a no-op act. The parties are held at the `arms` ceiling,
        where nothing is raised, so `_eff_kill`'s own judgment is what this test reads (B05.99 rewrite)."""
        w = P.tiny_world()
        w.fixtures = w.fixtures.sweep("scar_hold", "any")        # equal weights: at the shipped `primary` the first few pursuits alone scar, and `fight` need not violate them
        for p in w.persons.values():
            p.pursuits = {e: 0.5 for e in PURSUITS}
            if ceiling:
                p.capability = {key: descriptors.capability(key).ceiling}
        return w

    w = _with_pursuits(ceiling=False)                  # the new rule, read once: the non-holders' first ranks are the write
    assert _kill(w, "g4_k0n", _wounded("p_mid", 10, 10)) == ["capability.raised"]
    w = _with_pursuits()
    body = w.persons["p_mid"].body
    assert _kill(w, "g4_k0", _wounded("p_mid", 10, 10)) == ["fight.refused"]
    assert w.persons["p_mid"].body == body
    scarred = {pid: p.scar for pid, p in w.persons.items() if p.scar}
    assert not scarred, f"a refused wound scarred {scarred}"

    w = _with_pursuits()
    assert _kill(w, "g4_k2", _wounded("p_mid", 10, 5)) == ["body.changed"]
    assert w.persons["p_mid"].body == body // 2
    assert any(p.scar for p in w.persons.values()), (
        "a wound that moved `body` scarred nobody, so the refused arm's empty scar proves nothing")


def test_g4_a_second_identical_convening_is_refused_and_one_for_another_season_is_not():
    """`convene`'s Date id names the seat, the venue and the day (v17 M.D6), so a second identical act in one
    season finds the date already due when it says: nothing moves, `convene.refused` -- where it
    used to publish a second `date.scheduled`. A different `when` is a second court: a success."""
    w = P.tiny_world()
    d = _driver(w)
    _waits(w)          # v19 COURT: a court is called only where something waits
    fold = lambda aid, when: [e.kind for e in d._fold(
        w, mint_token(w, WriteClass.ACTS),
        Act(id=aid, actor="p_high", via="off_duke", verb="convene",
            payload={"subject": "S", "when": when}))]
    assert fold("g4_c0", 3) == ["date.scheduled"]
    assert fold("g4_c1", 3) == ["convene.refused"]
    _waits(w)          # a second court needs a second thing waiting
    assert fold("g4_c2", 4) == ["date.scheduled"]
    assert [x["due_at"] for x in w.dates.values()] == [3, 4]


def test_g4_a_transfer_from_a_rung_to_itself_is_refused_and_a_real_one_is_made():
    """The corpus's own case (628 of its 900 `transfer` effect calls, `r_hearth -> r_hearth`): the
    decrement and the increment land on one store and cancel. Refused, the store unmoved, no
    receipt. CONTROL: `Hh -> S` moves one grain each way and is `transfer.made`."""
    w = P.tiny_world()
    d = _driver(w)
    pay = lambda to: {"from": "Hh", "to": to, "kind": "grain", "amount": 1, "subject": to}
    evs = d._fold(w, mint_token(w, WriteClass.ACTS),
                  Act(id="g4_t0", actor="p_low", verb="transfer", payload=pay("Hh")))
    assert [e.kind for e in evs] == ["transfer.refused"], [e.kind for e in evs]
    assert w.rungs["Hh"].stores == {"grain": 8} and _set_receipts_on(evs, "Hh") == []
    evs = d._fold(w, mint_token(w, WriteClass.ACTS),
                  Act(id="g4_t1", actor="p_low", verb="transfer", payload=pay("S")))
    assert [e.kind for e in evs] == ["transfer.made"], [e.kind for e in evs]
    assert (w.rungs["Hh"].stores, w.rungs["S"].stores) == ({"grain": 7}, {"grain": 41})
    assert len(_set_receipts_on(evs, "Hh")) == 1 and len(_set_receipts_on(evs, "S")) == 1


# ======================================================================================
# 6 -- B09.11: A SCAR IS RECORDED AND WITNESSED BY NOBODY
# ======================================================================================

def _scarring_fight(monkeypatch, aid="g4_scar"):
    """`test_h11_affiliation_scar`'s scene: a fight seen by persons whose held affiliations the rebound
    engagement table says it violates, so `_scar_witnesses` writes `(Person, scar)` for each observer.
    The act is in the act store, as at the driver, so the Events it causes resolve. Returns the world and
    the Events the fold RETURNS (what WITNESS reads); the log holds those and whatever else was emitted."""
    from ..data import affiliations as A
    from ..data.rosters import AFFILIATIONS
    from engine.substrate.descriptors import AFFILIATION_CEILING
    from ._scar_helpers import fight, rebound
    monkeypatch.setattr(A, "ENGAGEMENT", rebound(**{A.SHARED_COLUMN: {"fight": -0.3}}))
    w = P.tiny_world()
    for q in w.persons.values():
        q.pursuits = {}
        q.conviction = {a: AFFILIATION_CEILING for a in sorted(AFFILIATIONS)[:2]}
    w.add_tenure(Tenure("t_g4_knot", "p_low", "p_high", "knot", since=0))
    w.step = Step.RESOLVE
    w.acts.append(Act(id=aid, actor="p_low", verb="fight", payload={"subject": "p_mid"}))
    out = fight(w, aid)
    for e in out:
        w.log.append(e)
    return w, out


def test_scar_taken_event_deposits_no_claim(monkeypatch):
    """B09.11. The `scar.taken` Event is in the log and is NOT in the list RESOLVE returns, which is
    what WITNESS reads, so it deposits no claim about a scarred observer. The observer: after WITNESS
    over the returned list, no `claim.deposited` Event names the scar Event among its causes. CONTROL, in
    the same test: handing WITNESS the scar Event as well DOES deposit about it, so the assertion can
    observe the failure it excludes (a gate-emitted Event reaching WITNESS by a path nobody saw)."""
    w, out = _scarring_fight(monkeypatch)
    scar_evs = [e for e in w.log if e.kind == "scar.taken"]
    assert len(scar_evs) == 1, [e.kind for e in w.log]
    (scar,) = scar_evs
    returned = {e.id for e in out}
    assert scar.id not in returned, "the scar Event rides RESOLVE's returned list"
    d = SeasonDriver(w)
    act = Act(id="g4_scar", actor="p_low", verb="fight", payload={"subject": "p_mid"})
    for e in out:
        d.act_of[e.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    deposits = [e for e in w.log if e.kind == "claim.deposited"]
    assert [e for e in deposits if returned & set(e.causes)], (
        "the act's own Events deposited nothing, so the assertion below would be vacuous")
    assert not [e for e in deposits if scar.id in e.causes], "WITNESS deposited about the scar Event"
    d.act_of[scar.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), [scar])
    assert [e for e in w.log if e.kind == "claim.deposited" and scar.id in e.causes], (
        "the control: handed the scar Event, WITNESS deposits nothing, so the arm above cannot fail")


def test_gate_emitted_event_names_persons_only_in_changes(monkeypatch):
    """B09.11. An `Event` has no `actor`, `target` or `subject` field (`state/carriers.py::Event`); the
    persons scarred are named by the receipts in `changes[]` and nowhere else. The one `scar.taken`
    Event carries exactly the receipts the gate minted for the scarred, one per person, each on
    `(Person, scar)`, and those persons are exactly the ones whose `scar` the write moved. Its cause
    is the act. CONTROL: a person who holds no scar is named by no receipt."""
    import dataclasses
    from ..state.carriers import Event
    from ._scar_helpers import scars
    w, _out = _scarring_fight(monkeypatch, "g4_scar2")
    fields = {f.name for f in dataclasses.fields(Event)}
    assert not fields & {"actor", "target", "subject"}, fields
    (scar,) = [e for e in w.log if e.kind == "scar.taken"]
    assert scar.causes == ["g4_scar2"]
    assert all(isinstance(c, Receipt) and w.gate.issued(c) for c in scar.changes)
    assert {c.field for c in scar.changes} == {"scar"}
    named = [c.subject for c in scar.changes]
    assert len(named) == len(set(named)) and named, named
    scarred = set(scars(w))
    assert set(named) == scarred, (named, scarred)
    unscarred = set(w.persons) - scarred
    assert unscarred, "everyone is scarred, so the control below names nobody"
    assert not unscarred & set(named)
