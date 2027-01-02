"""B09.17 -- A WITNESS MAY CONNECT WHAT HE HOLDS: `Seen.why` is a claim in the witness's own ledger, by a keyed draw.

`why` (`epistemic._term_why`) is the id of a claim the witness HOLDS that was deposited from an antecedent Event of the one he
witnessed, filled where his channel supplies the term (`rosters.yaml: observation_terms.supplied_by`) and `connection_chance`
(`data/fixtures.py`, `H-458`) says he connects them. At the control 0.0 nothing is read, nothing is drawn, and the realm is today's.
The shipped value is 0.6 (B98.06); the CONTROL arm is the sweep to 0.0 (`DEFAULT_FIXTURES.sweep("connection_chance", 0.0)`).

Five claims, each executed and each able to fail:
  1. at 0.0 no draw is taken, no `seen` claim carries `why`, and the hash equals a run whose `why` reader is replaced by `None`;
  2. every `why` read on-arm names a claim the holder held AT THE READ (the barrier before that Event's deposits), `checked >= 100`;
  3. over the eligible deposits (he holds an antecedent and his channel supplies `why`), each drawn under sixteen world seeds, the share that connect is
     inside the binomial 99% band of the fixture's chance, and is neither 0 nor 1 (the draw is a draw, not decoration);
  4. a witness admitted by the document channel alone never carries `why`, and the run holds at least one such witness;
  5. `chronicle(p).threads` is empty for everyone at the control and non-empty on-arm, each thread a `seen` claim and the claim it
     names, both held.
"""
from __future__ import annotations

import math

import pytest

from .. import epistemic
from ..boot.realm import build_realm
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import FINDING_TERMS
from ..decision.sheet import chronicle
from ..harness import probes as P
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..state.attribution import actor_of, causing_act, event_by_id

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

CHANCE = DEFAULT_FIXTURES.get("connection_chance")   # the shipped on-arm; the control is the sweep to 0.0 (not the notice arm)
STRETCHES = 2                 # of the shipped 5 (`season_laps`): the first leaves the antecedents and the second reads them (0 eligible witnesses at 1, 804 at 2)
SEASONS = 1                   # the fewest that give `checked >= 100` (CLAUDE.md §0.4 pt 6)
SEED = 0                     # the one-seed fixtures' realm; the band claim (3) is NOT read off one seed: it pools BAND_SEEDS (below)
BAND_SEEDS = tuple(range(64))    # the world seeds each eligible witness of the ONE realm is drawn under (`_Tap.redrawn`): the draw is keyed on the world seed, so each is its own sample (one seed's draws alone would pick the band's seed). Four times the sixteen it was, and so half the band: of one world the first sixteen alone gave 0.588, the next 0.609, all 0.599


def _play(chance=None, seasons=SEASONS, seed=SEED):
    base = DEFAULT_FIXTURES.sweep("notice_arm", "off").sweep("season_laps", STRETCHES)        # R07.fi B98.18: the arm ships `on`; the barrier here reads every deposit
    fx = base if chance is None else base.sweep("connection_chance", chance)
    w = build_realm(seed, fixtures=fx)
    d = SeasonDriver(w)
    ch = P.chooser(w, verbs=resolvable_verbs())
    for _ in range(seasons):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return w


class _Tap:
    """What the barrier reads, recorded at the read: every `why` reader result with whether the holder held it THEN, every
    antecedent look-up, and every draw requested."""

    def __init__(self):
        self.reads, self.antecedents, self.draws, self.redrawn = [], {}, 0, []


def _tapped(chance, mp, seasons=SEASONS, seed=SEED, redraw=False):
    tap = _Tap()
    real_why, real_ante = epistemic.TERM_READERS["why"], epistemic._antecedent_claim
    real_draw = epistemic.draw_factory

    def why(w, e, act, pid):
        res = real_why(w, e, act, pid)
        held = res is None or any(c.id == res for c in w.persons[pid].ledger)
        tap.reads.append((pid, e.id, res, held))
        if redraw and actor_of(w, e) != pid and tap.antecedents.get((pid, e.id)) is not None:      # an eligible witness: the real reader asked again, at the same moment, under each other world seed
            own = w.world_seed
            try:
                for w.world_seed in BAND_SEEDS:
                    tap.redrawn.append((w.world_seed, real_why(w, e, act, pid), tap.antecedents[(pid, e.id)]))
            finally:
                w.world_seed = own
        return res

    def ante(w, e, pid):
        res = real_ante(w, e, pid)
        tap.antecedents[(pid, e.id)] = res
        return res

    def draw_factory(*a, **k):
        real = real_draw(*a, **k)

        def draw(subject_id, purpose):          # B26.15: the module draws for the watch channel too; only a `why:` draw is the term's
            if purpose.startswith("why:"):
                tap.draws += 1
            return real(subject_id, purpose)
        return draw

    mp.setitem(epistemic.TERM_READERS, "why", why)
    mp.setattr(epistemic, "_antecedent_claim", ante)
    mp.setattr(epistemic, "draw_factory", draw_factory)
    return tap, _play(chance, seasons, seed)


def _antecedent_pairs(tap):
    return [key for key, claim in tap.antecedents.items() if claim is not None]


def _why_claims(w):
    return [c for p in w.persons.values() for c in p.ledger
            if c.predicate == epistemic.SEEN_PREDICATE and getattr(c.value, "why", None) is not None]


@pytest.fixture(scope="module")
def control():
    """The control (chance swept to 0.0), tapped, and the same world with the `why` reader replaced by `None`."""
    mp = pytest.MonkeyPatch()
    try:
        tap, w = _tapped(0.0, mp)
    finally:
        mp.undo()
    mp = pytest.MonkeyPatch()
    try:
        mp.setitem(epistemic.TERM_READERS, "why", lambda w, e, act, pid: None)
        w_none = _play(0.0)
    finally:
        mp.undo()
    return tap, w, w_none


@pytest.fixture(scope="module")
def on_arm():
    mp = pytest.MonkeyPatch()
    try:
        tap, w = _tapped(CHANCE, mp, redraw=True)
    finally:
        mp.undo()
    return tap, w


def test_control_chance_zero_takes_no_draw_and_hash_equal(control):
    tap, w, w_none = control
    assert DEFAULT_FIXTURES.get("connection_chance") == 0.6, "the shipped value is the on-arm"
    assert len(w.log) > 1000, "the control run barely happened: this proves nothing"
    assert tap.draws == 0, "a chance of 0.0 takes no draw"
    assert not _why_claims(w), "no `seen` claim carries `why` at the control"
    assert w.content_hash() == w_none.content_hash()


def test_every_why_names_a_claim_in_the_holders_ledger(on_arm):
    tap, w = on_arm
    checked = 0
    for pid, eid, res, held in tap.reads:
        if res is None:
            continue
        checked += 1
        assert held, f"{pid}'s `why` for {eid} names {res}, which his ledger did not hold at the read"
    assert checked >= 100, f"only {checked} `why` read: the loop checked too little to mean anything"
    assert _why_claims(w), "the on-arm deposited no `seen` claim carrying `why`"


def test_share_with_why_inside_binomial_band(on_arm):
    """The eligible witnesses of one season, each drawn under every seed of `BAND_SEEDS` by the real reader at the moment he read (`_Tap.redrawn`), pooled: four times the draws
    sixteen realms gave, off the one the other tests read."""
    drawn = on_arm[0].redrawn
    assert {seed for seed, _, _ in drawn} == set(BAND_SEEDS)
    assert all(res == antecedent for _, res, antecedent in drawn if res is not None), "a connection names the antecedent"
    n, k = len(drawn), sum(1 for _, res, _ in drawn if res is not None)
    assert n >= 100 * len(BAND_SEEDS), f"{n} eligible draws over {len(BAND_SEEDS)} seeds: too few for a band to mean anything"
    band = 2.576 * math.sqrt(CHANCE * (1 - CHANCE) / n)           # the 99% band (z = 2.576)
    assert 0 < k < n, f"{k} of {n} eligible witnesses connected: the draw is decoration"
    assert abs(k / n - CHANCE) <= band, f"{k}/{n} = {k / n:.3f} is outside {CHANCE} +/- {band:.3f}"


def test_document_channel_never_carries_why(on_arm):
    """A witness the DOCUMENT channel alone admits, holding an antecedent, at the chance 1.0 at which every eligible witness connects:
    his `seen` carries no `why`. The same witness admitted by presence instead does (the control that makes the first observable)."""
    _, w = on_arm
    fx = w.fixtures
    w.fixtures = fx.sweep("connection_chance", 1.0)
    mp = pytest.MonkeyPatch()
    try:
        w.discard_caches()
        pairs = []
        for pid, eid in _antecedent_pairs(on_arm[0]):
            e = event_by_id(w, eid)
            if e is not None and pid in w.persons and epistemic._antecedent_claim(w, e, pid) is not None \
                    and causing_act(w, e) is not None and actor_of(w, e) != pid:
                pairs.append((pid, e))
        assert len(pairs) >= 20, f"{len(pairs)} witnesses hold an antecedent at the end: too few for the claim to be observable"
        for pid, e in pairs[:20]:
            act = causing_act(w, e)
            for ch in epistemic.WITNESS_CHANNELS:
                mp.setitem(epistemic.CHANNEL_PREDICATES, ch, lambda w, e, pid, ch=ch: ch == "document_key")
            assert epistemic.seen_of(w, e, act, pid, "all_five").why is None, f"{pid} holds a `why` through the document channel"
            for ch in epistemic.WITNESS_CHANNELS:
                mp.setitem(epistemic.CHANNEL_PREDICATES, ch, lambda w, e, pid, ch=ch: ch == "co_located")
            assert epistemic.seen_of(w, e, act, pid, "all_five").why is not None, f"{pid}, present, did not connect at chance 1.0"
    finally:
        mp.undo()
        w.fixtures = fx
        w.discard_caches()


def test_chronicle_threads_empty_at_control(control, on_arm):
    _, w, _ = control
    for p in w.persons.values():
        assert chronicle(p, w.fixtures).threads == ()
    _, won = on_arm
    threaded = 0
    for p in won.persons.values():
        held = {c.id: c for c in p.ledger}
        for claim_id, why_id in chronicle(p, won.fixtures).threads:
            threaded += 1
            assert claim_id in held and why_id in held, "a thread names a claim he no longer holds"
            assert held[claim_id].predicate == epistemic.SEEN_PREDICATE and held[claim_id].value.why == why_id
    assert threaded > 0, "no person's chronicle holds a thread on-arm: the control's emptiness is unobserved"


def test_the_overwhelming_finding_shows_why_and_success_does_not(on_arm):
    """S-R04.c7.01: the finder's mask is `finding_terms[band]`, read through `seen_showing` as `loop/witness.py::_found_claims` reads it. At the chance 1.0 at
    which every eligible witness connects, a finder holding an antecedent of a deed carries `why` at Overwhelming and carries none at Success or Partial, the other
    terms of the two upper bands being the same. CONTROL: the same finders at the control chance 0.0 carry none at any band (the knob is the whole of the difference)."""
    _, w = on_arm
    fx = w.fixtures
    w.fixtures = fx.sweep("connection_chance", 1.0)
    try:
        w.discard_caches()
        checked = 0
        for pid, eid in _antecedent_pairs(on_arm[0]):
            e = event_by_id(w, eid)
            act = causing_act(w, e) if e is not None else None
            if act is None or pid not in w.persons or actor_of(w, e) == pid or epistemic._antecedent_claim(w, e, pid) is None:
                continue
            shown = {b: epistemic.seen_showing(w, e, act, pid, set(FINDING_TERMS[b])) for b in ("Overwhelming", "Success", "Partial")}
            assert shown["Overwhelming"].why is not None and shown["Success"].why is None and shown["Partial"].why is None, (pid, eid)
            assert shown["Overwhelming"].who == shown["Success"].who
            checked += 1
            if checked >= 20:
                break
        assert checked >= 20, f"{checked} finders hold an antecedent: too few for the claim to be observable"
        w.fixtures = fx.sweep("connection_chance", 0.0)
        w.discard_caches()
        e = event_by_id(w, eid)
        assert epistemic.seen_showing(w, e, act, pid, set(FINDING_TERMS["Overwhelming"])).why is None, "at chance 0.0 `why` is still read"
    finally:
        w.fixtures = fx
        w.discard_caches()
