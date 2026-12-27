"""B12c.19 -- `found` AND `build` FORM ONLY ON THEIR OWN WORKS (`14_VERBS_MATERIAL_C` §3 (a)(i), (b), the class; §4 step 2).

A `found` or `build` Candidate is formed only on a works its actor holds that is not yet made, and whose `plan` is a member of the roster the verb maps to
(`rosters.yaml: works_verbs`: `found` -> `rung_kinds`, `build` -> `site_kinds`). The first function is the reading itself (U3 §6.2's rule: the probe is not kept;
its reading is a test). This is the batch's gate file for `14_VERBS_MATERIAL_C`: later items of B12c (the standing question, the draw, `work`) add their tests here.
"""

from __future__ import annotations

from collections import Counter

import pytest

from ..boot.realm import build_realm
from ..data.rosters import RUNG_KINDS, SITE_KINDS
from ..decision import choose as _choose
from ..harness.populated import run as _run
from ..queries import world_q
from ..queries.world_q import works_target

_VERBS = ("found", "build")
_FAMILY = {"found": RUNG_KINDS, "build": SITE_KINDS}
_MADE = frozenset(("rung.founded", "site.built", "found.refused", "build.refused", "found.failed", "build.failed"))


def _reading(seed: int, seasons: int, monkeypatch) -> tuple:
    """`(subject-class counts of `found`/`build` Candidates, `(verb, plan)` counts of those on a works, executed kinds)` over `seasons` seasons of the realm at `seed`. A
    Candidate's subject class is the World's collection of its subject, a Record's with its kind (`Record:works`, `Record:text`): read at the moment `opening_set` forms it."""
    w = build_realm(seed)
    classes: Counter = Counter()
    plans: Counter = Counter()
    real = _choose.opening_set

    def spy(p, v, q, fx):
        out = real(p, v, q, fx)
        for c in out:
            if c.verb in _VERBS:
                rec = w.records.get(c.subject)
                classes[(c.verb, f"{w.class_of(c.subject)}:{rec.kind}" if rec is not None else w.class_of(c.subject))] += 1
                if rec is not None and works_target(rec.kind, rec.subject_matter)[0] is not None:
                    plans[(c.verb, works_target(rec.kind, rec.subject_matter)[0])] += 1
        return out
    monkeypatch.setattr(_choose, "opening_set", spy)
    _run(seasons, seed, w=w)
    monkeypatch.setattr(_choose, "opening_set", real)
    return classes, plans, Counter(e.kind for e in w.log if e.kind in _MADE)


@pytest.mark.stretches(2)
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_found_and_build_form_only_on_their_own_works(seed, monkeypatch):
    """THE READING (one season of two stretches): per seed, the subject-class counts of `found`/`build` Candidates read `Record:works` alone, and each row's Candidates are on a
    works that plans its own family (`found`: a `rung_kinds` member; `build`: a `site_kinds` member). Before the edit: formations on texts as well, and on works of the other
    verb's family (seeds 0-2: 14-21 text Candidates a verb, 20 on works). FALSIFIER: a `found` formed on a works that plans a Site kind (and a `build` on a Rung kind)."""
    classes, plans, _executed = _reading(seed, 1, monkeypatch)
    assert {k for (_v, k) in classes} == {"Record:works"}, dict(classes)      # `==`: the works ARE formed on (the reading is not vacuous)
    assert {v for (v, _k) in classes} == set(_VERBS), dict(classes)
    assert not [(v, pl) for (v, pl) in plans if pl not in _FAMILY[v]], dict(plans)


@pytest.mark.flat_fold          # the hand-built fold asks the verbs' fold, not the task draw (`test_works_founding.py`'s mark); B12c.21's draw is planted at `Success`
def test_a_found_never_forms_on_a_site_plan(monkeypatch):
    """THE FALSIFIER, HAND-BUILT (the maker's real `create_record`, WITNESS's content deposit, `questions_for`, `opening_set`, `pack_scenes`, the fold): a hearth works and a dwelling works are
    held by one maker. His question carries both as `Record` and `Record.works` (B25.15) with the plan on `Question.works`; `found` forms on the hearth works alone and `build` on the dwelling works alone -- never a `found` on
    the Site plan, never a `build` on the Rung plan, and neither on a `text` he holds. THE CONTROL, `not yet made`: once the hearth is founded its works is no longer carried and `found`
    forms on nothing."""
    from .test_works_founding import ABSENT, _fold, _formed_on, _kinds, _maker_declares_two_works, plant_band
    plant_band(monkeypatch)
    w, d = _maker_declares_two_works(world_q.WORKS_KIND)
    p = w.persons[ABSENT]
    head = world_q.questions_for(w, p)[0]
    assert dict(head.works) == {"wh": "hearth", "wd": "dwelling"}, head.works
    assert {("wh", "Record"), ("wd", "Record"), ("wh", "Record.works"), ("wd", "Record.works")} <= set(head.classes)      # B25.15: both pairs; `Record.works` replaced the interim class
    acts = _formed_on(w, ABSENT, "wh", ("found", "build"), q=head)
    assert sorted((a.payload["subject"], a.verb) for a in acts) == [("wd", "build"), ("wh", "found")], acts
    assert [_kinds(_fold(w, d, a)) for a in sorted(acts, key=lambda a: a.verb)] == [["site.built"], ["rung.founded"]]
    again = world_q.questions_for(w, p)[0]
    assert dict(again.works) == {} and not _formed_on(w, ABSENT, "wh", ("found", "build"), q=again), again.works
    w, d = _maker_declares_two_works("text")
    text_head = world_q.questions_for(w, w.persons[ABSENT])[0]
    assert text_head.works == () and not _formed_on(w, ABSENT, "wh", ("found", "build"), q=text_head)


@pytest.mark.stretches(2)
def test_control_planned_works_empty_forms_no_found_or_build(monkeypatch):
    """THE CONTROL (`venues.yaml: planned_works: []`, `test_in45_planned_works._build`'s arm): with no works in the realm no person holds one, so no `found` or `build` Candidate forms on
    any Record -- the formations of the shipped realm are the works', and nothing else's."""
    from ..boot import realm as boot_realm
    real = boot_realm._load
    monkeypatch.setattr(boot_realm, "_load", lambda rel: {**real(rel), "planned_works": []} if rel == boot_realm.VENUES else real(rel))
    classes, plans, executed = _reading(0, 1, monkeypatch)
    assert not classes and not plans and not executed, (dict(classes), dict(executed))


def test_a_master_of_an_unmade_works_holds_a_standing_question():
    """B12c.20 (`14_VERBS_MATERIAL_C` §3 (a)(ii)), HAND-BUILT (the maker's real `create_record`, WITNESS's content deposit, `questions_for`): a maker who holds a hearth works and a dwelling works holds one
    `claim_landed` question per works, `q:works:{rid}`, the works its one plain referent and `about` his OWN content claim on it. THE CONTROL: the same two Records declared `text` raise no such question
    (a text is no works), and a works whose made thing now stands raises none (`works_unmade` no longer names it)."""
    from .test_works_founding import ABSENT, _maker_declares_two_works
    w, _d = _maker_declares_two_works(world_q.WORKS_KIND)
    p = w.persons[ABSENT]
    by_id = {q.id: q for q in world_q.questions_for(w, p)}
    for rid in ("wh", "wd"):
        q = by_id[f"q:works:{rid}"]
        own = [c for c in p.ledger if c.subject == rid and c.predicate == f"content:{world_q.WORKS_KIND}"]
        assert (q.source, q.referents, len(own)) == ("claim_landed", (rid,), 1) and q.about == own[0].id, (q, own)
    assert not [i for i in by_id if i.startswith("q:need:w")], sorted(by_id)           # a claim-holding master has no `need` form
    w.rungs["hearth:wh"] = next(iter(w.rungs.values()))                                  # the hearth stands: the works is made
    assert "q:works:wh" not in {q.id for q in world_q.questions_for(w, p)} and "q:works:wd" in {q.id for q in world_q.questions_for(w, p)}
    w, _d = _maker_declares_two_works("text")
    assert not [q.id for q in world_q.questions_for(w, w.persons[ABSENT]) if q.id.startswith("q:works:")]


def test_an_authored_works_with_no_claim_gets_the_need_form():
    """B12c.20: THE REALM'S AUTHORED MASTERS (`p_npc_020`'s hearth, `p_npc_009`'s dwelling: minted with no Event, so no content claim in any ledger) are asked `q:need:{rid}`, `need`-sourced, the works the
    one plain referent and `about` itself, and no `q:works:` question. FALSIFIER: a `q:works:` question for a works whose master holds no content claim of it (its `about` would name no claim)."""
    w = build_realm(0)
    got = {}
    for pid in ("p_npc_020", "p_npc_009"):
        p = w.persons[pid]
        works = world_q.works_unmade(w, p)
        assert len(works) == 1, (pid, works)
        rid = works[0][0]
        assert not [c for c in p.ledger if c.subject == rid and c.predicate.startswith("content:")]      # the premise: no claim of it
        qs = {q.id: q for q in world_q.questions_for(w, p)}
        assert not [i for i in qs if i.startswith("q:works:")], sorted(qs)
        q = qs[f"q:need:{rid}"]
        got[pid] = (q.source, q.referents, q.about)
        assert got[pid] == ("need", (rid,), rid), got
    assert len(got) == 2


# ======================================================================================
# B12c.21 -- THE FOUNDING AND THE BUILDING ARE DRAWN (`14_VERBS_MATERIAL_C` §3 (c), (d), (e))
# ======================================================================================

_BANDS = ("Overwhelming", "Success", "Partial", "Failure")


def _one_works(verb: str, extra: int = 0, seed: int = 0):
    """`tiny_world` with ONE works its maker holds -- a hearth at `S` for `found`, a harbour at `Hh` for `build` -- its rung stocked with the plan's `works_cost` plus `extra` of each
    kind. Returns `(w, d, plan, payer rung, the act)`."""
    from .test_works_founding import ABSENT, HEARTH, SETTLEMENT, _build, _declare, _found, _stock, _world
    plan, at = ("hearth", SETTLEMENT) if verb == "found" else ("harbour", HEARTH)
    w, d = _world()
    w.world_seed = seed
    _declare(w, d, "wk", plan, at, actor=ABSENT)
    _stock(w, at, plan)
    payer = w.rungs[at]
    for k in w.fixtures.get("works_cost")[plan]:
        payer.stores[k] += extra
    return w, d, plan, payer, (_found if verb == "found" else _build)(f"{verb}_1", "wk")


def _held(w, kind: str) -> int:
    """Every rung's store of `kind`, summed: what the world holds of it."""
    return sum((r.stores or {}).get(kind, 0) for r in w.rungs.values())


@pytest.mark.parametrize("arm", ["shipped", "control"])
def test_the_debit_is_consumed_plus_carried_at_every_band(arm, monkeypatch):
    """THE FALSIFIER, *"stores of any kind created"*, AT EVERY BAND OF BOTH VERBS, read against arithmetic written here (ceil of per-mille), not `_cost`'s: the payer's debit is consumed plus
    carried, a founded Rung holds exactly the carried part, and the world's store of the kind falls by exactly the consumed part (nothing minted). A `Partial` the rung cannot meet is
    priced as `Failure` (nothing made, the `Failure` share lost). THE CONTROL (`arm` `control`, `works_outlay` found 0 / build 1000 and no `Failure` row): the arithmetic before the draw --
    a founding carries its whole stake, a building consumes its whole price, at every winning band -- and a lost draw is refused with nothing moved."""
    from .test_works_founding import CONTROL_OUTLAY, plant_band
    from ..data.fixtures import DEFAULT_FIXTURES
    table = CONTROL_OUTLAY if arm == "control" else DEFAULT_FIXTURES.get("works_outlay")
    made = {"found": "rung.founded", "build": "site.built"}

    def owed(verb, band, n):                       # `(consumed, carried)` of a price cell `n`: the per-mille share rounded up; the rest carried by a winning `found`
        consumed = -((-n * table[verb][band]) // 1000)
        return consumed, (n - consumed if verb == "found" and band != "Failure" else 0)
    checked = 0
    for verb in ("found", "build"):
        # each band on a rung that can meet it; then a `Partial` on a rung that cannot (`build`: the bare price against the overrun; `found`: one short of the stake)
        for band, extra in [(b, 10) for b in _BANDS] + [("Partial", 0 if verb == "build" else -1)]:
            plant_band(monkeypatch, band, table)
            w, d, plan, payer, act = _one_works(verb, extra)
            (kind, n), = w.fixtures.get("works_cost")[plan].items()
            before, world_before, rungs, sites = payer.stores[kind], _held(w, kind), set(w.rungs), set(w.sites)
            priced = "Failure" if band == "Partial" and before < sum(owed(verb, band, n)) else band
            out = [e.kind for e in _fold_of(w, d, act)]
            if priced not in table[verb]:                                     # the control's lost draw: refused, nothing moved
                assert out == [f"{verb}.refused"] and payer.stores[kind] == before and (set(w.rungs), set(w.sites)) == (rungs, sites), (verb, band, out)
                checked += 1
                continue
            consumed, carried = owed(verb, priced, n)
            assert out == ([made[verb]] if priced != "Failure" else [f"{verb}.failed"]), (arm, verb, band, extra, out)
            assert before - payer.stores.get(kind, 0) == consumed + carried, (arm, verb, band, before, payer.stores)
            assert world_before - _held(w, kind) == consumed, (arm, verb, band)
            new = set(w.rungs) - rungs
            if verb == "found":
                assert [w.rungs[r].stores for r in new] == ([{kind: carried}] if priced != "Failure" else []), (arm, band, new)
            else:
                assert len(set(w.sites) - sites) == (priced != "Failure"), (arm, band)
            if arm == "control":
                assert (consumed, carried) == ((0, n) if verb == "found" else (n, 0)), (verb, band)
            checked += 1
    assert checked == 10, checked


def _fold_of(w, d, act):
    from .test_works_founding import _fold
    return _fold(w, d, act)


def test_one_works_founds_once(monkeypatch):
    """THE FALSIFIER, *"a second `found` from one works executing"*: at a winning band a works founds once and a second `found` of it is refused, the rung count and the payer's stores
    unmoved. A LOST draw does not spend the works: it stays unmade, and the master founds it on a later try (*"can be tried again"*, §1)."""
    from .test_works_founding import ABSENT, _found, plant_band
    from ..data.fixtures import DEFAULT_FIXTURES
    shipped = DEFAULT_FIXTURES.get("works_outlay")
    plant_band(monkeypatch, "Failure", shipped)
    w, d, _plan, payer, act = _one_works("found", extra=10)
    assert [e.kind for e in _fold_of(w, d, act)] == ["found.failed"]
    assert [rid for rid, _p in world_q.works_unmade(w, w.persons[ABSENT])] == ["wk"], "a lost founding spent the works"
    plant_band(monkeypatch, "Success", shipped)
    assert [e.kind for e in _fold_of(w, d, _found("found_2", "wk"))] == ["rung.founded"]
    rungs, stores = len(w.rungs), dict(payer.stores)
    assert [e.kind for e in _fold_of(w, d, _found("found_3", "wk"))] == ["found.refused"]
    assert (len(w.rungs), payer.stores) == (rungs, stores)


def test_a_built_site_starts_at_condition_zero(monkeypatch):
    """THE FALSIFIER, *"a fabric minted above condition 0"*: at every winning band -- the cheap `Overwhelming` build among them -- the Site stands at condition 0."""
    from .test_works_founding import plant_band
    from ..data.fixtures import DEFAULT_FIXTURES
    got = {}
    for band in _BANDS[:3]:
        plant_band(monkeypatch, band, DEFAULT_FIXTURES.get("works_outlay"))
        w, d, plan, _payer, act = _one_works("build", extra=10)
        sites = set(w.sites)
        assert [e.kind for e in _fold_of(w, d, act)] == ["site.built"], band
        got[band] = [(w.sites[s].kind, w.sites[s].condition) for s in set(w.sites) - sites]
    assert got == {b: [("harbour", 0)] for b in _BANDS[:3]}, got


def test_the_payers_stores_spread_over_seeds():
    """§5: ACROSS SEEDS 0 TO 19 ON A ONE-WORKS FIXTURE THE STORES LEFT AT THE PAYER TAKE THREE OR MORE VALUES, through the real draw (nothing planted; `w.world_seed` the dice). The
    `build` works, stocked at its price plus 5: Overwhelming, Success, Partial and Failure each leave a different store (a `found`'s payer puts down the whole stake at every winning
    band, so its store takes two values by construction and cannot show the spread). Both kinds, the made and the lost, are among the Events."""
    left, kinds, checked = set(), set(), 0
    for seed in range(20):
        w, d, plan, payer, act = _one_works("build", extra=5, seed=seed)
        (kind, _n), = w.fixtures.get("works_cost")[plan].items()
        kinds.update(e.kind for e in _fold_of(w, d, act))
        left.add(payer.stores.get(kind, 0))
        checked += 1
    assert checked >= 20, checked
    assert len(left) >= 3, (sorted(left), kinds)
    assert {"site.built", "build.failed"} <= kinds, kinds
