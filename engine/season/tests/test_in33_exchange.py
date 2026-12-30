"""v9 IN-33 (H-58), RESTORED at v10 REM-2B (checkpoints `ad2f930f`..`b5c4685d`): `exchange` ON ITS TWO COINED
OPERANDS, `return_kind` AND `return_amount`.

The row's cell is W3's own -- *both sides' stores cover their side of the exchange* -- as two
`scalar_threshold` conjuncts: `stores(from, kind) >= amount` (the actor's side, `transfer`'s cell)
and `stores(to, return_kind) >= return_amount` (the other side). `loop/effects_economy.py::
_eff_exchange` moves both sides with `_shift`. The person derives `return_kind` from his own `stores:` claims
(B12c.14, `stock_sourced`; since v19 TRADE the reason `_trade` reads, stubbed here by `every_reason`) and `return_amount` from
`default_transfer_amount` (`decision/options.py::_derive_operand`; DECISION at `hole_register.yaml` H-58). Since
B12c.14 the row forms on a `Market`-classed referent alone, so the formation helper below stamps one.

  (a) THE CLOSURE STILL BINDS: a cell naming an operand outside `requires_operands` refuses at load.
  (b) THE FOLD, ON A HAND-BUILT WORLD WHERE THE CAUSE IS CONTROLLED: both sides move, each kind is
      conserved; the controls (a kind nobody holds, a kind for itself, a rung with itself, a side
      short of stock) refuse and move nothing.
  (c) FORMATION: a Candidate carries the two new operands from the fixtures.
  (d) THE REALM HALF IS NOT HERE. v9 built `exchange`, measured it at 0 executions through the real
      chooser, and reverted it; REM-2B restores it WITHOUT requiring a realm execution (P9), so no test
      here asks the real chooser to execute one. The trajectory it moves is read at `aperture 4 0`
      (the commit body), not asserted.

MUTATIONS, run at the restore (the commit body): the roster's two names removed reddens (a) and (c);
`_eff_exchange`'s second `_shift` deleted reddens (b)'s conservation; the `kind == back` decline in
`decision/options.py::_operands` deleted reddens (c)'s like-for-like test.
"""
import pytest

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.matrix import Step, WriteClass
from engine.season.data.requires import REQUIRES_OPERANDS, build_typed_requires
from engine.season.data.verbs import VERB_TABLE
from engine.season.decision.options import opening_set
from engine.season.tests._every_reason import every_reason
from engine.season.harness import probes as P
from engine.season.loop.effects import EFFECTS
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam.contest import contest
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act, Claim, Question, Tenure, View
from engine.season.state.gate import NO_CHANGE


VERB = "exchange"
MADE, REFUSED = "exchange.made", "exchange.refused"


# (a) THE CLOSURE ---------------------------------------------------------------------------------

def _two_sided(key, threshold):
    return {"all": [
        {"form": "scalar_threshold", "of": "from", "scalar": "stores", "key": "kind",
         "threshold": "amount"},
        {"form": "scalar_threshold", "of": "to", "scalar": "stores", "key": key,
         "threshold": threshold}]}


def test_in33_a_an_operand_outside_the_roster_still_refuses_at_load():
    """FALSIFIER (the plan's): an operand outside the closed roster -> the loader refuses. The two
    coined names load; an unlisted name in the same position does not."""
    assert {"return_kind", "return_amount"} <= set(REQUIRES_OPERANDS)
    req = build_typed_requires(VERB, _two_sided("return_kind", "return_amount"))
    assert req.operands() == ("from", "kind", "amount", "to", "return_kind", "return_amount")
    with pytest.raises(SystemExit, match="not in rosters.yaml's requires_operands"):
        build_typed_requires(VERB, _two_sided("counter_kind", "counter_amount"))


# (b) THE FOLD, HAND-BUILT --------------------------------------------------------------------------

def _at_resolve(hh=None, s=None):
    """`tiny_world` at a RESOLVE barrier with the two larders set by hand AFTER MATTER ran, so no
    yield moves them under the act."""
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step = Step.RESOLVE
    w.rungs["Hh"].stores = dict(hh if hh is not None else {"grain": 8})
    w.rungs["S"].stores = dict(s if s is not None else {"grain": 40, "salt": 5})
    return w, d


def _fold(w, d, **over):
    """The act folded where the other holder agreed (REFUSE/4: a contested act carries its band)."""
    payload = {"subject": "S", "from": "Hh", "to": "S", "kind": "grain", "amount": 2,
               "return_kind": "salt", "return_amount": 1, **over}
    out = d._fold(w, mint_token(w, WriteClass.ACTS),
                  Act(id="ex", actor="p_low", verb=VERB, payload=payload), Resolution("Success", {}))
    return [e.kind for e in out]


def _stores(w):
    return {r: dict(w.rungs[r].stores) for r in ("Hh", "S")}


def test_in33_b_an_exchange_moves_both_sides_and_conserves_each_kind():
    w, d = _at_resolve(s={"grain": 32, "salt": 40})                      # B12c.16: what comes back is the other side's prices' (`price_of`, over S and the hearth under it: 40 grain with Hh's 8, 40 salt), equal, so 2 grain is 2 salt
    before = _stores(w)
    kinds = _fold(w, d)
    assert MADE in kinds and REFUSED not in kinds, kinds
    after = _stores(w)
    assert after["Hh"] == {"grain": 6, "salt": 2}, after
    assert after["S"] == {"grain": 34, "salt": 38}, after
    for k in ("grain", "salt"):
        assert (sum(s.get(k, 0) for s in before.values())
                == sum(s.get(k, 0) for s in after.values())), k


def _check_in33_b_the_controls_refuse_and_move_nothing(why, over, hh, s):
    w, d = _at_resolve(hh, s)
    before = _stores(w)
    kinds = _fold(w, d, **over)
    assert REFUSED in kinds and MADE not in kinds, (why, kinds)
    assert _stores(w) == before, why


_IN33_B_THE_CONTROLS_REFUSE_AND_MOVE_NOTHING_CASES = [
    ("the other side holds none of the kind it gives back (the `coin` control arm)",
     {"return_kind": "coin"}, None, None),
    ("a kind traded for itself", {"return_kind": "grain"}, None, None),
    ("a rung trading with itself", {"to": "Hh", "subject": "Hh"}, {"grain": 8, "salt": 5}, None),
    ("the actor's side is short", {"amount": 9}, None, None),
    ("the other side is short", {"return_amount": 6}, None, None),
    ("a person-rung that holds none of the return kind (refused at the cell: `tiny_world` gives every person a rung)",
     {"to": "p_mid", "subject": "p_mid"}, None, None),
]


def test_in33_b_the_controls_refuse_and_move_nothing():
    failures = []
    for why, over, hh, s in _IN33_B_THE_CONTROLS_REFUSE_AND_MOVE_NOTHING_CASES:
        try:
            _check_in33_b_the_controls_refuse_and_move_nothing(why=why, over=over, hh=hh, s=s)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(why, over, hh, s,)!r}: {e}")
    assert not failures, "\n".join(failures)


def test_in33_b_the_effect_declines_a_side_that_is_no_rung_when_it_is_called_directly():
    """`_eff_exchange`'s own decline (`src is None or dst is None`): the fold stops a non-rung side at the cell
    (it reads UNKNOWN), so only a direct call reaches the effect. An id that is no rung at all returns
    `NO_CHANGE` and moves nothing -- an exchange does not half-happen."""
    w, _ = _at_resolve()
    before = _stores(w)
    assert "not_a_rung" not in w.rungs
    act = Act(id="ex_nr", actor="p_low", verb=VERB, payload={
        "subject": "S", "from": "Hh", "to": "not_a_rung", "kind": "grain", "amount": 2,
        "return_kind": "salt", "return_amount": 1})
    assert EFFECTS[VERB](w, act) is NO_CHANGE
    assert _stores(w) == before


# (c) FORMATION -----------------------------------------------------------------------------------

def _believes_stocked(w, pid):
    """v19 TRADE: a trade is offered only from a store he believes holds the goods."""
    w.persons[pid].ledger.append(Claim(id=f"c_in33_stock_{pid}", holder=pid, subject="Hh", predicate=f"stores:{w.fixtures.get('default_store_kind')}", value=5,
                                       when=0, source="seen", confidence=1, visibility="own"))


def _formed(w, pid, referents):
    # B12c.14: `exchange` is offered to `Market`, so the rungs asked about ride the question as that class (the stamp `world_q.markets_known` makes in play)
    q = Question("q:in33", "need", tuple(referents), classes=tuple(dict.fromkeys((r, "Market") for r in referents if r in w.rungs)))
    _believes_stocked(w, pid)
    return opening_set(w.persons[pid], View(pid, [], w.fixtures.get("view_k")), q, w.fixtures)


def test_in33_c_a_candidate_carries_what_comes_back_from_the_fixtures(monkeypatch):
    every_reason(monkeypatch)          # v19 TRADE: these worlds give nobody a reason to trade
    w = P.tiny_world()
    got = [c for c in _formed(w, "p_low", ("S",)) if c.verb == VERB]
    assert got, "no `exchange` formed on a rung referent"
    for c in got:
        assert c.operands["to"] == "S" and c.operands["from"] == "Hh", c.operands
        assert c.operands["return_kind"] == "salt"
        assert c.operands["return_amount"] == w.fixtures.get("default_transfer_amount")
        assert c.operands["return_kind"] != c.operands["kind"], c.operands


def test_in33_c_a_question_naming_a_stores_claim_binds_no_kind_and_a_market_reads_the_ledger(monkeypatch):
    """B12c.14 retires the old reading (the question's own `stores:<kind>` claim named `kind`, so a claim naming the return kind formed no `exchange`): the row is `Market`-classed, so a question about a claim
    forms none unless the rung is stamped, and a stamped one reads `kind` and `return_kind` off the ledger (`stock_sourced`). Here the only claim is salt at `S`: salt is what it holds and `Hh` lacks,
    so salt is asked in return; `transfer`, with its referent stamped `Needy`, still forms (control)."""
    every_reason(monkeypatch)          # v19 TRADE: these worlds give nobody a reason to trade
    w = P.tiny_world()
    p = w.persons["p_low"]
    back = "salt"
    c = Claim(id="c_in33", holder="p_low", subject="S", predicate=f"stores:{back}", value=5,
              when=0, source="seen", confidence=1, visibility="own")
    p.ledger.append(c)
    _believes_stocked(w, "p_low")
    q = Question("q:in33k", "claim_landed", ("S",), about="c_in33")
    got = opening_set(p, View("p_low", [], w.fixtures.get("view_k")), q, w.fixtures)
    assert not [x for x in got if x.verb == VERB], [x.operands for x in got if x.verb == VERB]
    market = Question("q:in33k", "claim_landed", ("S",), about="c_in33", classes=(("S", "Market"),))
    (ex,) = [x for x in opening_set(p, View("p_low", [], w.fixtures.get("view_k")), market, w.fixtures) if x.verb == VERB]
    assert (ex.operands["kind"], ex.operands["return_kind"]) == (w.fixtures.get("default_store_kind"), back)
    p.ledger.append(Claim(id="c_in33h", holder="p_low", subject="Hh", predicate=f"stores:{w.fixtures.get('default_store_kind')}", value=5, when=0, source="seen", confidence=1, visibility="own"))   # B11F1.09: `transfer` gives only from a rung his ledger holds stock of
    needy = Question("q:in33k", "claim_landed", ("S",), about="c_in33", classes=(("S", "Needy"),))
    again = opening_set(p, View("p_low", [], w.fixtures.get("view_k")), needy, w.fixtures)
    assert [x for x in again if x.verb == "transfer"] and not [x for x in again if x.verb == VERB], "control"


# (e) AN AMOUNT IS A POSITIVE WHOLE NUMBER (H-306; 07_SE_kernel_repairs A) ------------------------------

def _check_in33_e_only_a_whole_positive_amount_moves_stock_on_either_side(side, value):
    """Through the real fold on `scarce.build`: each side's amount swept over the row's own values. Only `1`
    moves stock; every other value emits `exchange.refused`, and every rung's stores and the content hash equal
    the no-act arm. Before the edit `-5` and `2.5` move stock and `0` and `True` half-happen (H-306)."""
    from engine.season.harness import scarce as S

    def at_resolve():
        w = S.build()
        d = SeasonDriver(w)
        d.matter(mint_token(w, WriteClass.MATTER), [])
        w.step = Step.RESOLVE
        w.rungs[S.HUNGRY].stores = {"grain": 20, "salt": 20}
        return w, d

    control, _ = at_resolve()
    w, d = at_resolve()
    payload = {"subject": S.GRANARY, "from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": 1,
               "return_kind": "salt", "return_amount": 1, side: value}
    out = d._fold(w, mint_token(w, WriteClass.ACTS),
                  Act(id="ex_whole", actor=S.STEWARD, verb=VERB, payload=payload), Resolution("Success", {}))
    kinds = [e.kind for e in out]
    stores = {r: dict(w.rungs[r].stores) for r in (S.GRANARY, S.HUNGRY)}
    before = {r: dict(control.rungs[r].stores) for r in stores}
    if value == 1 and value is not True:
        assert MADE in kinds and REFUSED not in kinds, kinds
        assert stores != before
    else:
        assert REFUSED in kinds and MADE not in kinds, (side, value, kinds)
        assert stores == before, (side, value)
        assert w.content_hash() == control.content_hash(), (side, value)


_CASES_IN33_E_ONLY_A_WHOLE_POSITIVE_AMOUNT_MOVE_0 = ["amount", "return_amount"]
_CASES_IN33_E_ONLY_A_WHOLE_POSITIVE_AMOUNT_MOVE_1 = [-5, 0, 1, 2.5, True]


def test_in33_e_only_a_whole_positive_amount_moves_stock_on_either_side():
    failures = []
    for side in _CASES_IN33_E_ONLY_A_WHOLE_POSITIVE_AMOUNT_MOVE_0:
        for value in _CASES_IN33_E_ONLY_A_WHOLE_POSITIVE_AMOUNT_MOVE_1:
            try:
                _check_in33_e_only_a_whole_positive_amount_moves_stock_on_either_side(side=side, value=value)
            except (AssertionError, pytest.fail.Exception) as e:
                failures.append(f"{(side, value,)!r}: {e}")
    assert not failures, "\n".join(failures)


# (f) v17 REFUSE/4: THE OTHER SIDE IS ASKED --------------------------------------------------------------

LORD = "p_high"


def _market(seed=0, lord=LORD, **fx):
    """`tiny_world` at RESOLVE, `S` held by `lord` (nobody where None), who stands at `D`, out of sight of the trader's hearth."""
    fixtures = DEFAULT_FIXTURES
    for k, v in fx.items():
        fixtures = fixtures.sweep(k, v)
    w = P.tiny_world(fixtures)
    w.world_seed = seed
    if lord is not None:
        w.add_tenure(Tenure("t_hold_S", lord, "S", "hold", since=0))
    for t in w.persons[LORD].tenures:
        if t.kind == "contain" and t.live:
            t.until = 0
    w.add_tenure(Tenure("t_lord_at_D", LORD, "D", "contain", since=0))
    w.step = Step.RESOLVE
    w.rungs["Hh"].stores, w.rungs["S"].stores = {"grain": 20}, {"grain": 20, "salt": 40}
    return w, SeasonDriver(w)


def _offer(w, d, actor="p_low", **over):
    """One offer put through the contest, as RESOLVE does: the Events."""
    act = Act(id="offer", actor=actor, verb=VERB, payload={"subject": "S", "from": "Hh", "to": "S", "kind": "grain", "amount": 2, "return_kind": "salt", "return_amount": 1, **over})
    d.acts = [act]
    return act, d._contest(w, mint_token(w, WriteClass.ACTS), act, [VERB_TABLE[VERB].contests], 3)


def test_refuse4_two_stores_neither_of_which_is_his_do_not_swap():
    w, d = _market()
    w.add_tenure(Tenure("t_away", "p_other", "D", "contain", since=0))
    for t in w.persons["p_other"].tenures:
        if t.kind == "reside" and t.live:
            t.until = 0
    before = _stores(w)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="x", actor="p_other", verb=VERB, payload={
        "from": "Hh", "to": "S", "kind": "grain", "amount": 2, "return_kind": "salt", "return_amount": 1}), Resolution("Success", {}))
    assert [e.kind for e in out] == [REFUSED] and out[0].observed[-1].predicate == "keeps:p_other", out[0].observed
    assert _stores(w) == before


def _check_refuse4_a_store_nobody_else_holds_has_nobody_to_bargain_with(lord):
    """No holder at all, or the trader himself: refused, nothing moves. CONTROL: held by another man it is dealt a band."""
    w, d = _market(lord=lord)
    before = _stores(w)
    _, out = _offer(w, d)
    assert [e.kind for e in out] == [REFUSED] and out[0].degree is None and _stores(w) == before
    w, d = _market()
    _, out = _offer(w, d)
    assert out[0].degree is not None, out


_CASES_REFUSE4_A_STORE_NOBODY_ELSE_HOLDS_HAS_NO = [None, "p_low"]


def test_refuse4_a_store_nobody_else_holds_has_nobody_to_bargain_with():
    failures = []
    for lord in _CASES_REFUSE4_A_STORE_NOBODY_ELSE_HOLDS_HAS_NO:
        try:
            _check_refuse4_a_store_nobody_else_holds_has_nobody_to_bargain_with(lord=lord)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(lord,)!r}: {e}")
    assert not failures, "\n".join(failures)


def _odds(ask, **fx):
    """The dealt odds `(declined, partial, success, overwhelming)` of an offer of 2 grain for `ask` salt by an able trader to a holder easily persuaded."""
    from engine.season.seam.wrappers.sigma import odds_of
    w, _ = _market(**fx)
    for who, n in (("p_low", 7), (LORD, 1)):
        w.persons[who].attributes = dict.fromkeys(("attr.mind.acuity", "attr.social.charisma"), n)
    return odds_of(w, Act(id="o", actor="p_low", verb=VERB, payload={
        "from": "Hh", "to": "S", "kind": "grain", "amount": 2, "return_kind": "salt", "return_amount": ask}))


def test_refuse4_an_unfair_price_is_refused_more_often_than_a_fair_one():
    """Asking 1 salt for 2 grain, and asking 20. CONTROL: at `unfair_step` 0 the two asks are refused alike."""
    fair, unfair = _odds(1)[0], _odds(20)[0]
    assert fair + 0.02 < unfair < 1, (fair, unfair)
    assert _odds(1, unfair_step=0)[0] == _odds(20, unfair_step=0)[0] == fair


def test_refuse4_an_unfair_offer_is_the_holders_to_accept():
    """One grain, cheap at `S`, for one salt, dear there: worth less than a unit. It is dealt, not refused out of hand, and where he agrees one salt comes back. CONTROL: a kind `S` puts no price on
    settles nothing, and he is not told of a bargain that could not be struck."""
    from engine.season.loop import resolve as R
    from engine.season.queries.world_q import price_of
    w, d = _market()
    w.rungs["S"].stores = {"grain": 60, "salt": 4}
    assert 0 < price_of(w, "S", "grain") < price_of(w, "S", "salt")
    with pytest.MonkeyPatch.context() as m:
        m.setattr(R, "degree_of", lambda *a, **k: "Success")
        act, out = _offer(w, d, amount=1)
        assert [e.kind for e in out] == [MADE] and w.rungs["Hh"].stores["salt"] == 1, out
        w, d = _market()
        w.rungs["S"].stores = {"grain": 10 ** 6, "salt": 4}
        assert price_of(w, "S", "grain") == 0
        act, out = _offer(w, d, amount=1)
    assert [e.kind for e in out] == [REFUSED]
    assert not _heard(w, d, act, out)


def _heard(w, d, act, out):
    """What the lord's ledger gains when WITNESS runs on `out`."""
    w.acts.append(act)
    for e in out:
        w.log.append(e)
        d.act_of[e.id] = act
    w.step = Step.WITNESS
    n = len(w.persons[LORD].ledger)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [c for c in w.persons[LORD].ledger[n:] if c.predicate in {e.kind for e in out}]


def test_refuse4_a_declined_offer_moves_nothing_and_a_struck_one_moves_both_stores():
    seen = set()
    for seed in range(120):
        w, d = _market(seed)
        w.persons["p_low"].attributes = dict.fromkeys(("attr.mind.acuity", "attr.social.charisma"), 7)
        before = _stores(w)
        (kind,) = [e.kind for e in _offer(w, d)[1]]
        assert kind in (MADE, "exchange.declined"), kind
        assert (_stores(w) != before) == (kind == MADE), (seed, kind)
        seen.add(kind)
    assert seen == {MADE, "exchange.declined"}, seen


def _check_refuse4_the_other_holder_hears_the_offer_and_whose_it_was(beside):
    """Struck or declined, out of sight or standing beside the trader, his ledger names the man who made the offer: he is a party to it and draws no notice. Twelve seeds, since a bystander's
    draw would let some of them pass."""
    from engine.season.loop import resolve as R
    checked = 0
    for band, kind in (("Success", MADE), ("Failure", "exchange.declined")):
        for seed in range(12):
            w, d = _market(seed)
            if beside:
                next(t for t in w.persons[LORD].tenures if t.kind == "contain" and t.live).object = "Hh"
            with pytest.MonkeyPatch.context() as m:
                m.setattr(R, "degree_of", lambda *a, **k: band)
                act, out = _offer(w, d)
            assert [e.kind for e in out] == [kind]
            assert "p_low" in {c.subject for c in _heard(w, d, act, out)}, (kind, seed)
            checked += 1
    assert checked == 24


_CASES_REFUSE4_THE_OTHER_HOLDER_HEARS_THE_OFFER = [False, True]


def test_refuse4_the_other_holder_hears_the_offer_and_whose_it_was():
    failures = []
    for beside in _CASES_REFUSE4_THE_OTHER_HOLDER_HEARS_THE_OFFER:
        try:
            _check_refuse4_the_other_holder_hears_the_offer_and_whose_it_was(beside=beside)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(beside,)!r}: {e}")
    assert not failures, "\n".join(failures)


def test_refuse4_a_bargain_nobody_can_answer_is_not_thought_certain():
    """The chooser weighs a swap by its believed chance, and an unknown chance counts as certain. At a place with nobody to bargain with, or his own, he expects what he would of any stranger, so a
    hopeless swap is weighed neither above nor below one that can be struck, whatever he thinks of trade."""
    from engine.season.seam.wrappers.sigma import believed_chance
    chance = {}
    for lord in (LORD, None, "p_low"):
        w, _ = _market(lord=lord)
        act = Act(id="o", actor="p_low", verb=VERB, payload={"subject": "S", "from": "Hh", "to": "S", "kind": "grain", "amount": 2, "return_kind": "salt", "return_amount": 1})
        chance[lord] = believed_chance(w, w.persons["p_low"], act, ("Overwhelming", "Success", "Partial"))
    assert 0 < chance[LORD] < 1 and chance[None] == chance["p_low"] == chance[LORD], chance


def _check_refuse4_a_swap_that_could_not_be_struck_carries_no_band(band):
    """`S` puts no price on grain: refused won or lost, and with no band, so the driver closes it until news of `S` and he does not try it again every lap. CONTROL: a declined offer keeps its band."""
    from engine.season.loop import resolve as R
    for grain, want in ((10 ** 6, (REFUSED, None)), (20, (MADE if band == "Success" else "exchange.declined", band))):
        w, d = _market()
        w.rungs["S"].stores = {"grain": grain, "salt": 40}
        with pytest.MonkeyPatch.context() as m:
            m.setattr(R, "degree_of", lambda *a, **k: band)
            _, out = _offer(w, d)
        assert [(e.kind, e.degree) for e in out] == [want]


_CASES_REFUSE4_A_SWAP_THAT_COULD_NOT_BE_STRUCK_ = ["Success", "Failure"]


def test_refuse4_a_swap_that_could_not_be_struck_carries_no_band():
    failures = []
    for band in _CASES_REFUSE4_A_SWAP_THAT_COULD_NOT_BE_STRUCK_:
        try:
            _check_refuse4_a_swap_that_could_not_be_struck_carries_no_band(band=band)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(band,)!r}: {e}")
    assert not failures, "\n".join(failures)


def test_a_trade_both_gain_by_is_agreed_without_a_roll_and_a_grievance_brings_the_roll_back(monkeypatch):
    """v19 TRADE: each side holds past its need what it gives and is short of what it gets, so the keeper agrees; with a stance against the trader he is asked as before."""
    monkeypatch.setattr("engine.season.loop.effects_economy.stores_need", lambda w, place, kind, draw=None: 5)
    for grudge in (False, True):
        w, d = _market()
        w.rungs["Hh"].stores, w.rungs["S"].stores = {"grain": 20}, {"salt": 6}      # one unit past what it needs
        if grudge:
            w.persons[LORD].stance = [*w.persons[LORD].stance, ("p_low", -2.0, 1.0)]
        rolled = []
        monkeypatch.setattr("engine.season.loop.resolve.contest", lambda *a, _real=contest, **k: rolled.append(1) or _real(*a, **k))
        _, out = _offer(w, d, amount=2, return_amount=2)
        assert bool(rolled) is grudge, (grudge, rolled)
        if not grudge:
            assert [e.kind for e in out] == [MADE] and (w.rungs["Hh"].stores["salt"], w.rungs["S"].stores["salt"]) == (1, 5), (out, w.rungs["S"].stores)
