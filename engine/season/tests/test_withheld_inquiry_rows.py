"""B26.06: `thread_read` carries no typed write at any band, so the shipped arm holds it out of formation (`Fixtures withheld_verbs`); `interview` has a graded write since
B26.01 and is not held, and `reconstruct` left the hold at B26.13 (its winning bands deposit the conclusion to its maker). Observed on a seeded realm's resolved acts and,
since `thread_read` forms for nobody at seed 0 in either arm, on one person whose own state admits it."""
from collections import Counter

from engine.season.boot.realm import build_realm, seed_self_knowledge
from engine.season.data.verbs import VERB_TABLE
from engine.season.decision.options import opening_set
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.state.carriers import Question, View

HELD = ("thread_read",)


def _verbs_resolved():
    w = build_realm(0)
    d = SeasonDriver(w)
    d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return Counter(a.verb for a in d.resolved)


def _thread_read_forms(fx) -> bool:
    """A sensitive person who knows he is (`seed_self_knowledge`) forms `thread_read` under `fx`."""
    w = P.tiny_world()
    p = w.persons["p_low"]
    p.thread_sensitivity = P.DEFAULT_FIXTURES.get("thread_sensitivity_gate") + 10
    seed_self_knowledge(w)
    return any(c.verb == "thread_read" for c in opening_set(p, View(p.id, [], fx.get("view_k")), Question("q:held", "need", ("Hh",)), fx))


def test_inquiry_rows_without_a_product_form_nothing_at_the_shipped_arm():
    fx = build_realm(0).fixtures
    held = fx.get("withheld_verbs")
    assert set(HELD) <= set(held) and "interview" not in held and "reconstruct" not in held
    assert _verbs_resolved()["thread_read"] == 0
    assert not _thread_read_forms(fx)
    # CONTROL: without the hold the same person forms `thread_read`, so the zero above is the hold and not an idle verb
    assert _thread_read_forms(fx.sweep("withheld_verbs", tuple(v for v in held if v not in HELD)))


def test_held_rows_are_not_deleted():
    assert all(v in VERB_TABLE and v in resolvable_verbs() for v in HELD)
