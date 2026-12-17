"""B22.06 -- `move` FORMS ONLY ON PLACES (`14_VERBS_MILITARY_A` Edits 1 and 2, §4: one function per reading; later items of B22 add their readings here).

`move`'s `referent_class: Rung` is fed by `places_named`, and (B22.06) by two more resolver-side terms of `questions_for`: `home_when_away` (his own `reside` rung while he stands
elsewhere) and `whereabouts_named` (the rung the newest `at` claim in his OWN ledger gives for a person the question names). Both read as `Rung`, so the row forms on a place and never
on the person or the record a question is about. Each reading runs the realm `aperture 2 s` (two seasons, s = 0, 1, 2) with a spy on `move`'s effect, and (ii) also reads the stamp on
a hand-built world, where the realm's ledgers hold no `at` claim for the terms to read.
"""

from __future__ import annotations

import functools
from unittest import mock

from ..boot.realm import build_realm
from ..data.rosters import ARRIVAL_ONLY_KINDS
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..loop.effects_shared import EFFECTS
from ..queries import world_q
from ..state.carriers import Claim, View
from ..state.gate import NO_CHANGE
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree

SEEDS = (0, 1, 2)
_FAILURE = DEGREE_LABEL[Degree.FAILURE]


@functools.lru_cache(maxsize=None)
def _moves(seed: int) -> tuple:
    """`((actor, rung he stood in, `to`, executed), ...)` for every `move` that reached its effect over `aperture 2 <seed>`; the spy reads the mover's own home before the effect runs.
    EXECUTED is a journey made: the effect changed something AND the draw was not Failure (a Failure-band move returns a Change too, `_turned_back`, and goes nowhere)."""
    seen: list = []
    real = EFFECTS["move"]

    def spy(w, a, res=None):
        before = world_q.home_of(w).get(a.actor)
        ch = real(w, a, res)
        seen.append((a.actor, before, (a.payload or {}).get("to"), ch is not NO_CHANGE and getattr(res, "degree", None) != _FAILURE))
        return ch
    with mock.patch.dict(EFFECTS, {"move": spy}):
        w = build_realm(seed)
        d = SeasonDriver(w)
        chooser = P.chooser(w, verbs=resolvable_verbs())
        for _ in range(2):
            d.season(chooser, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return tuple(seen), frozenset(w.persons), frozenset(w.records), frozenset(r for r, rung in w.rungs.items() if rung.kind in ARRIVAL_ONLY_KINDS)


def test_move_forms_on_no_arrival_only_rung_and_march_still_forms_on_one():
    """S-R04.c6.01 part 2 (H-1347): a man told of every rung of the governance spine is stamped `Rung` on a territory (`places_named`), and `move` forms on none of the places `rosters.yaml:
    arrival_only_kinds` names -- a territory is reached only by a march's arrival, so `_eff_move` always declined it -- while it still forms on every other rung he was told of (the
    hearths and the towns). `march` forms on the same territory, as a `Field` (`fields_in_reach`'s class, which this filter never touches). The realm's seed-0 two seasons then decline no
    `move` for its destination's kind: the 126 of 169 H-1347 read. GAME-STATE, lane in_season. FALSIFIER: `move` declaring `Rung` again -> a territory forms and 126 declines read."""
    import dataclasses
    from ..data import verbs as V
    from ..decision import assemble as _assemble
    from ..decision import options as _options
    from ..harness import governance_spine as G
    from . import test_migrate_capacity as M
    w, _d = M._world(lambda: G.build(0))
    M._told_of(w, M.WHO, *sorted(w.rungs))
    p = w.persons[M.WHO]
    named = world_q.places_named(w, p)
    arrival = [r for r in named if w.rungs[r].kind in ARRIVAL_ONLY_KINDS]
    assert arrival and [r for r in named if w.rungs[r].kind not in ARRIVAL_ONLY_KINDS], "premise: the channel names a territory and a place beside it"
    q = M._asked(w, M.WHO)[0]
    assert all((r, "Rung") in q.classes for r in arrival), "premise: the territory is stamped `Rung`, as every row declaring it reads"
    forms = lambda q_, verb: [c for c in _options.opening_set(p, _assemble(p, q_, 12), q_, w.fixtures) if c.verb == verb]
    to = {c.operands["to"] for c in forms(q, "move")}
    assert to and not to & set(arrival), f"move formed on an arrival-only rung: {sorted(to & set(arrival))}"
    assert to & {r for r in named if w.rungs[r].kind not in ARRIVAL_ONLY_KINDS}, "move formed on no place beside the territory"
    assert V.VERB_TABLE["march"].referent_class == "Field"
    field = dataclasses.replace(q, classes=q.classes + tuple((r, "Field") for r in arrival))
    assert {c.subject for c in forms(field, "march")} >= set(arrival), "march no longer forms on a territory stamped `Field`"
    seen, _persons, _records, arrival_ids = _moves(0)
    assert len(seen) > 0 and arrival_ids, "no move reached its effect at seed 0"
    assert [m for m in seen if m[2] in arrival_ids] == [], "a move to an arrival-only rung reached the effect"


def test_moves_go_to_another_rung_and_none_to_the_same():
    """(i) Over `aperture 2 s`, s = 0, 1, 2: no move EXECUTES (a journey made: not declined and not turned back) aimed at the rung the mover stands in (H-329). Such a move is still
    formed -- B22.08's Partial `migrate` lodges a man where he does not live, so his home rung is a place to go back to -- and B12c's H-140 backstop declines it at the effect. And moves
    executed to a rung other than the mover's own are above 0 over the three seeds pooled. ⚠ POOLED, NOT PER SEED, as the item's gate reads (B22.06 measured seed 2 with every move refused).
    At the B22 close, one non-Failure move per seed executed (seeds 0, 1, 2). GAME-STATE, lane in_season."""
    executed = 0
    for seed in SEEDS:
        seen, _persons, _records, _arrival = _moves(seed)
        executed += len([m for m in seen if m[3] and m[2] != m[1]])
        assert not [m for m in seen if m[3] and m[2] == m[1]], f"seed {seed}: a move to the rung the mover stands in executed"
    assert executed > 0, "no move executed to another rung at any seed"


def test_no_move_attempted_on_a_person_or_record():
    """(ii) No `move` is attempted whose `to` is a person or a Record, in the realm (`aperture 2 s`, s = 0, 1, 2); and on a hand-built world the stamp itself: the newest `at` claim
    about a person names the RUNG he is at, `move` forms on that rung and on no person, and a claim naming the rung the asker stands in names no place."""
    attempted = 0
    for seed in SEEDS:
        seen, persons, records, _arrival = _moves(seed)
        attempted += len(seen)
        assert not [m for m in seen if m[2] in persons or m[2] in records], f"seed {seed}: a move was attempted on a person or a Record"
    assert attempted > 0, "no move reached its effect at any seed"
    w = P.tiny_world()
    p = w.persons["p_low"]                                  # stands in, and lives in, `Hh`
    p.ledger.append(Claim("c_old", "p_low", "p_high", "at", "Hh", 0, "told", 5, "own"))
    p.ledger.append(Claim("c_new", "p_low", "p_high", "at", "S", 1, "told", 5, "own"))
    assert world_q.whereabouts_named(w, p, ("p_high", "p_other")) == ("S",)
    question = world_q.questions_for(w, p)[0]               # the stamp rides the first question, the one `out[0]` names the person on
    assert "p_high" in question.referents, question.referents
    got = opening_set(p, View("p_low", [], w.fixtures.get("view_k")), question, w.fixtures)
    targets = [c.operands["to"] for c in got if c.verb == "move"]
    assert targets == ["S"], targets
    p.ledger.append(Claim("c_here", "p_low", "p_other", "at", "Hh", 1, "told", 5, "own"))
    assert world_q.whereabouts_named(w, p, ("p_other",)) == ()


def test_a_traveller_is_believed_at_his_destination():
    """B22.07 (14-VM-A Edit 3): after one `move` through the fold, the `travel.moved` Event carries `(mover, "at", dest)` and a witness holds that claim -- the claim `whereabouts_named` reads back.
    Hand-built world (`observation_deposit_mode: total`, so the bystander who is no actor is deposited to). FALSIFIER: a `travel.moved` Event with no `at` Observation; a mover who is not believed at `dest`."""
    from ..harness.scenarios import step
    from ..state.carriers import Act
    from .test_fi03_trail import tiny
    w = tiny()
    w.fixtures = w.fixtures.sweep("observation_deposit_mode", "total")
    d = SeasonDriver(w)
    mover, dest = "p_high", "Hh"                            # `p_high` stands at `S`; `p_low` stands in `Hh`, where he arrives
    out = step(w, d, Act(id="mv_at", actor=mover, verb="move", payload={"to": dest}))
    moved = [e for e in out if e.kind == "travel.moved"]
    assert len(moved) == 1, [e.kind for e in out]
    assert [(o.subject, o.predicate, o.value) for o in moved[0].observed if o.predicate == "at"] == [(mover, "at", dest)], moved[0].observed
    for pid in ("p_low", mover):
        assert [c.value for c in w.persons[pid].ledger if c.subject == mover and c.predicate == "at"] == [dest], pid


def _journey(verb: str, n: int, mover: str = "p_high", dest: str = "Hh"):
    """B22.08: ONE JOURNEY through the fold on a fresh hand-built world with the draw ARMED (no `flat_fold`): act id `n` varies the roll key (`roll:<prize>:<act id>`). Returns
    `(w, the Event the act emitted, legs laid, where the mover stands afterwards, where he lives afterwards)`. `p_high` stands at `S` and lives there; `p_low` stands in `Hh`."""
    from ..harness.scenarios import step
    from ..state.carriers import Act
    w = P.tiny_world()
    w.tick = n % 7
    d = SeasonDriver(w)
    (e,) = step(w, d, Act(id=f"jr_{verb}_{n}", actor=mover, verb=verb, payload={"to": dest}))
    return w, e, len(w.persons[mover].travel_leg), world_q.place_of(w, mover), world_q.residence_of(w).get(mover)


def test_each_band_of_move_occurs():
    """B22.08 (14-VM-A Edit 1, reading (iii)): `move` is ONE draw, written by band -- over hand-built worlds each of its four bands occurs, and each writes its own cells:
    Overwhelming arrives with no leg laid, Success arrives with one, Partial arrives with two, Failure is turned back (`travel.turned_back`, one leg, he still stands where he did).
    GAME-STATE, lane in_season. FALSIFIER: `_eff_move` ignoring `res.degree` -> no `travel.turned_back`; `legs` dropped -> Partial and Success leave equal `travel_leg` lengths."""
    seen: dict = {}
    for n in range(80):
        _w, e, legs, at, _home = _journey("move", n)
        seen.setdefault(e.degree, []).append((e.kind, legs, at))
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"}, {b: len(v) for b, v in seen.items()}
    assert set(seen["Overwhelming"]) == {("travel.moved", 0, "Hh")}, seen["Overwhelming"]
    assert set(seen["Success"]) == {("travel.moved", 1, "Hh")}, seen["Success"]
    assert set(seen["Partial"]) == {("travel.moved", 2, "Hh")}, seen["Partial"]
    assert set(seen["Failure"]) == {("travel.turned_back", 1, "S")}, seen["Failure"]


def test_a_partial_migrate_lodges_and_does_not_house():
    """B22.08 (14-VM-A Edit 5, reading (iv)): a `migrate` that draws Partial makes the journey (`travel.moved`, he stands in the destination `S`, two legs) and leaves his `reside` edge
    where it was; Overwhelming and Success settle him (`residence.changed`, residence moved); Failure turns him back. Act ids are drawn until all four bands have occurred. GAME-STATE, lane in_season."""
    seen: dict = {}
    n = 0
    while len(seen) < 4 and n < 400:
        _w, e, legs, at, home = _journey("migrate", n, mover="p_other", dest="S")
        seen.setdefault(e.degree, []).append((e.kind, legs, at, home))
        n += 1
    assert set(seen) == {"Overwhelming", "Success", "Partial", "Failure"}, {b: len(v) for b, v in seen.items()}
    assert set(seen["Partial"]) == {("travel.moved", 2, "S", "Hh")}, seen["Partial"]
    assert set(seen["Success"]) == {("residence.changed", 1, "S", "S")}, seen["Success"]
    assert set(seen["Failure"]) == {("travel.turned_back", 1, "Hh", "Hh")}, seen["Failure"]
    assert set(seen["Overwhelming"]) == {("residence.changed", 0, "S", "S")}, seen["Overwhelming"]


def test_a_lodged_migrant_settles_without_a_second_journey():
    """B22.08 close (`H-140`, `_eff_move`'s backstop on `_eff_migrate`): a Partial `migrate` lodges `p_other` in `S`; a Success `migrate` to `S` from there settles him (his
    `reside` edge opens on `S`, `residence.changed`) and makes no second journey -- his `contain` edge is the one the Partial opened and `travel_leg` is unchanged. Both acts are
    folded at a fixed band (`d._fold`, `scenarios.hand_over`'s shape). GAME-STATE, lane in_season. FALSIFIER: the backstop removed -> a new `contain` id and one more leg."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    from ..seam import Resolution
    from ..state.carriers import Act
    from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
    w = P.tiny_world()
    d = SeasonDriver(w)

    def fold(n: int, degree) -> list:
        w.step = Step.RESOLVE
        out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id=f"mg_{n}", actor="p_other", verb="migrate", payload={"to": "S"}), Resolution(DEGREE_LABEL[degree], {}))
        w.log.extend(out)
        return out
    contain = lambda: [t.id for t in w.tenures if t.subject == "p_other" and t.kind == "contain" and t.until is None]
    fold(1, Degree.PARTIAL)
    assert world_q.place_of(w, "p_other") == "S" and world_q.residence_of(w).get("p_other") == "Hh", "control failed -- the Partial did not lodge him"
    edge, legs = contain(), list(w.persons["p_other"].travel_leg)
    out = fold(2, Degree.SUCCESS)
    assert [e.kind for e in out] == ["residence.changed"], [e.kind for e in out]
    assert world_q.residence_of(w).get("p_other") == "S"
    assert contain() == edge and w.persons["p_other"].travel_leg == legs, (edge, contain(), legs, w.persons["p_other"].travel_leg)
