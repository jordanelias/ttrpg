"""B27.07 -- A LOST ARGUMENT MOVES THE ARGUER; A HALF-LANDED ONE IS CALLED HELD (SC_D edit 1; A-80, A-81; closes F-PES-SC-06, premise-check E10).

Every test drives `argue` on the HAND-BUILT `probes.tiny_world` (`test_in12_step9.py`'s argue world: the arguer `p_low` holds `{a: 0.9, b: 0.1}`, the hearer
`p_mid` `{a: 0.1, b: 0.9}`, a Proposition the arguer uttered) through the real fold (`SeasonDriver.resolve`, the gate, the social contest seam) and, where a
claim is read, the real WITNESS barrier. The band is the draw's, keyed by the act id; nothing here plants a band.

What the row now says, read off the fold's output: at `Failure` the ARGUER moves `|DEGREE_STEP[Failure]| x argue_backstep` ladder steps toward the hearer
(`argument.lost`, `pursuit.moved`); at `Partial` nobody moves and the Event is `argument.held`, witnessed into the hearer's ledger; at `Success` and
`Overwhelming` the hearer moves, as before (`test_in12_step9.py` block 3 holds that half).
"""

from __future__ import annotations

import dataclasses
import functools
from types import SimpleNamespace

import pytest

from engine.substrate.descriptors import ATTRIBUTES

from ..data.matrix import WriteClass
from ..data.rosters import DEGREE_STEP, PURSUITS
from ..data.verbs import VERB_TABLE
from ..harness import probes as P
from ..loop.driver import mint_token
from ..loop.effects import EFFECTS
from ..queries.person_q import argued_pursuits
from ..seam.wrappers import pool
from ..state.carriers import Act, Person
from .test_in10_record_operands import _resolve
from .test_in12_step9 import ARGUER, HEARER, _argue, _argue_world, _kinds
from .test_sc_proceeding_host import _card, _planted, _world

pytestmark = pytest.mark.flat_fold

MOVED_BY_BAND = {"Failure": {ARGUER}, "Partial": set(), "Success": {HEARER}, "Overwhelming": {HEARER}}


def _one(world, key):
    """Fold one `argue` (act id `key`) on `world` = `(w, d, pid, keys)`: `(band, kinds, before, after)`, the pursuits of both persons either side."""
    w, d, pid, _ = world
    before = {who: dict(w.persons[who].pursuits) for who in (ARGUER, HEARER)}
    out = _resolve(w, d, _argue(pid, key))
    bands = {e.degree for e in out}
    assert len(bands) == 1, [(e.kind, e.degree) for e in out]
    return out, bands.pop(), before, {who: dict(w.persons[who].pursuits) for who in (ARGUER, HEARER)}


def _centred(world):
    """A-79's centre: both persons hold every attribute at the scale's mid-point (`pool.attribute_midpoint()`), authored key by key because the share is read
    at the even matchup, not over generated pairs (that curve is B01a's instrument)."""
    w = world[0]
    for who in (ARGUER, HEARER):
        w.persons[who].attributes = {k: pool.attribute_midpoint() for k in ATTRIBUTES}
    return world


@functools.lru_cache(maxsize=None)
def _sample(n, centred=False):
    """`n` arguments, each on a fresh world, keyed `ar7_<i>`: a tuple of `(band, kinds, before, after)`."""
    rows = []
    for i in range(n):
        world = _argue_world()
        out, band, before, after = _one(_centred(world) if centred else world, f"ar7_{i}")
        rows.append((band, tuple(_kinds(out)), before, after))
    return tuple(rows)


def test_failure_moves_arguer_one_step_toward_hearer():
    """Every `Failure` emits `argument.lost` and `pursuit.moved`, leaves the hearer where he stood, and moves each pursuit the arguer holds exactly one
    `pursuit_shift` step of the gap toward the hearer's weight (`|DEGREE_STEP[Failure]|` = 1 at `argue_backstep` 1.0, the shipped value)."""
    fx = P.DEFAULT_FIXTURES
    gain, steps = fx.get("pursuit_shift"), abs(DEGREE_STEP["Failure"]) * fx.get("argue_backstep")
    assert steps == 1.0, steps
    checked = 0
    for band, kinds, before, after in _sample(60):
        if band != "Failure":
            continue
        assert kinds == ("argument.lost", "pursuit.moved"), kinds
        assert after[HEARER] == before[HEARER], (before, after)
        b, h = before[ARGUER], before[HEARER]
        assert after[ARGUER] == {e: v + float(gain) * steps * (h.get(e, 0.0) - v) for e, v in b.items()}, (before, after)
        assert all(abs(after[ARGUER][e] - h[e]) < abs(b[e] - h[e]) for e in b), (before, after)   # toward the hearer, on every held key
        checked += 1
    assert checked >= 10, checked


def test_partial_emits_argument_held_and_moves_nobody():
    """Every `Partial` emits `argument.held` alone (no `argument.won`, no `pursuit.moved`) and neither person's pursuits move."""
    checked = 0
    for band, kinds, before, after in _sample(60):
        if band != "Partial":
            continue
        assert kinds == ("argument.held",), kinds
        assert after == before, (before, after)
        checked += 1
    assert checked >= 3, checked


def test_partial_deposits_a_claim_in_the_hearers_ledger():
    """A-81: the Partial band's write is the claim deposited. After WITNESS, the hearer holds an `argument.held` claim of the act; before it he holds none
    (the control: the deposit is the barrier's, not the fold's)."""
    checked = 0
    for i in range(60):
        world = _argue_world()
        w, d = world[0], world[1]
        out, band, _before, _after = _one(world, f"ar7_{i}")   # the same keys as `_sample(60)`, on fresh worlds: the same draws
        if band != "Partial":
            continue
        assert not [c for c in w.persons[HEARER].ledger if c.predicate == "argument.held"]
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        assert [c for c in w.persons[HEARER].ledger if c.predicate == "argument.held"], [c.predicate for c in w.persons[HEARER].ledger]
        checked += 1
    assert checked >= 3, checked


def test_backstep_zero_reproduces_todays_failure(monkeypatch):
    """THE CONTROL. At `argue_backstep` 0 the Failure write declines (`NO_CHANGE`), which the row's write-refusal turns into `argument.refused`; so the
    control arm is run with edit 1's Failure cells reverted (`writes.Failure: []`, `emits.Failure: ["argument.lost"]`), and there every Failure is
    `argument.lost` alone with neither person moved -- the row before this item."""
    row = VERB_TABLE["argue"]
    monkeypatch.setitem(VERB_TABLE, "argue", dataclasses.replace(
        row, writes_by_degree={**row.writes_by_degree, "Failure": ()}, emits_by_degree={**row.emits_by_degree, "Failure": ("argument.lost",)}))
    fx = P.DEFAULT_FIXTURES.sweep("argue_backstep", 0)
    checked = 0
    for i in range(40):
        world = _argue_world()
        world[0].fixtures = fx                     # the swept setting on the planted world (the utter that seeded it reads no `argue_backstep`)
        out, band, before, after = _one(world, f"ar7_{i}")
        if band != "Failure":
            continue
        assert _kinds(out) == ["argument.lost"], _kinds(out)
        assert after == before, (before, after)
        checked += 1
    assert checked >= 10, checked


def test_somebody_moves_in_every_decided_argument():
    """SC_D (a), restated as a test (`_part2` §5.8): over 300 planted arguments at A-79's centre, "who changed" is the arguer in every Failure row, the hearer
    in every Success and Overwhelming row, and nobody in every Partial row; so the share of arguments in which somebody moved is `1 - P(Partial)`."""
    rows = _sample(300, centred=True)
    counts: dict = {}
    moved = 0
    for band, kinds, before, after in rows:
        changed = {who for who in (ARGUER, HEARER) if after[who] != before[who]}
        assert changed == MOVED_BY_BAND[band], (band, kinds, before, after)
        counts[band] = counts.get(band, 0) + 1
        moved += bool(changed)
    checked = sum(counts.values())
    assert checked >= 300, checked
    shares = {b: counts[b] / checked for b in sorted(counts)}
    print(f"B27.07 band shares at A-79's centre over {checked} arguments: {shares}; somebody moved {moved / checked:.3f}")
    assert moved == checked - counts.get("Partial", 0)
    assert counts.get("Failure") and counts.get("Partial"), counts


def test_a_rally_lost_to_two_hearers_moves_the_arguer_once_for_each():
    """Under a `hearers` close each verdict is read at its own band (B24p.20), so an arguer who loses to two hearers has lost twice: he moves toward the
    first, then from THERE toward the second (verdict order), and neither lost verdict overwrites the other. FALSIFIER: moves keyed by the mover's id
    with the second computed from his stored map (B27.05's shape) leaves only the move toward the second hearer, from his start."""
    w = _world()
    a, b = sorted(PURSUITS)[:2]
    w.persons["p_low"].pursuits = {a: 1.0, b: 0.0}
    w.persons["p_mid"].pursuits = {a: 0.2, b: 0.8}
    w.persons["p_other"].pursuits = {a: 0.0, b: 0.4}
    result = _planted([], read=("p_mid", "p_other"), who=("p_low", "p_mid", "p_other"), verdicts=(("p_mid", -1.0), ("p_other", -1.0)))
    result["card"] = _card(close="hearers")
    act = Act(id="a27r", actor="p_low", verb="argue", payload={"to": "p_mid", "subject": "m1"})
    change = EFFECTS["argue"](w, act, SimpleNamespace(degree="Failure", result=result))
    change.apply()
    gain, steps = w.fixtures.get("pursuit_shift"), abs(DEGREE_STEP["Failure"]) * w.fixtures.get("argue_backstep")
    start = Person("s", "s")
    start.pursuits = {a: 1.0, b: 0.0}
    first = Person("f", "f")
    first.pursuits = argued_pursuits(start, w.persons["p_mid"], steps, gain)
    twice = argued_pursuits(first, w.persons["p_other"], steps, gain)
    assert {s.id for s in change.subjects} == {"p_low"}
    assert w.persons["p_low"].pursuits == twice, (w.persons["p_low"].pursuits, twice)
    assert twice != argued_pursuits(start, w.persons["p_other"], steps, gain)          # the overwrite's reading differs, so the assertion can see it
    assert w.persons["p_mid"].pursuits == {a: 0.2, b: 0.8} and w.persons["p_other"].pursuits == {a: 0.0, b: 0.4}


def test_after_200_arguments_the_arguer_has_moved():
    """SC_D (d): 200 arguments in one fold, one world, the same two persons. Before this item a failure cost the arguer nothing and his pursuits ended where
    they began; now every lost argument moves him, so after 200 his pursuits differ from where he started and stand nearer the hearer's start."""
    world = _argue_world()
    w = world[0]
    start = {who: dict(w.persons[who].pursuits) for who in (ARGUER, HEARER)}
    lost = 0
    for i in range(200):
        _out, band, _before, _after = _one(world, f"ar7_run_{i}")
        lost += band == "Failure"
    end = dict(w.persons[ARGUER].pursuits)
    assert lost, "no argument of 200 was lost"
    assert end != start[ARGUER], (start, end)
    a, b = sorted(start[ARGUER])
    gap = lambda p: abs(p[a] - start[HEARER][a]) + abs(p[b] - start[HEARER][b])
    assert gap(end) < gap(start[ARGUER]), (start, end)
