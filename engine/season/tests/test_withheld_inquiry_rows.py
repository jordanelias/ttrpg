"""B26.06: `reconstruct` and `thread_read` carry no typed write at any band, so the shipped arm holds them out of formation
(`Fixtures withheld_verbs`); `interview` has a graded write since B26.01 and is not held. Observed on a seeded realm's resolved acts."""
from collections import Counter

from engine.season.boot.realm import build_realm
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs

HELD = ("reconstruct", "thread_read")


def _verbs_resolved(held):
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("withheld_verbs", tuple(v for v in w.fixtures.get("withheld_verbs") if v in held or v not in HELD))
    d = SeasonDriver(w)
    d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return Counter(a.verb for a in d.resolved)


def test_inquiry_rows_without_a_product_form_nothing_at_the_shipped_arm():
    w = build_realm(0)
    assert set(HELD) <= set(w.fixtures.get("withheld_verbs")) and "interview" not in w.fixtures.get("withheld_verbs")
    shipped = _verbs_resolved(HELD)
    assert shipped["reconstruct"] == 0 and shipped["thread_read"] == 0, shipped
    # CONTROL: without the hold the same realm forms `reconstruct`, so the zero above is the hold and not an idle verb
    control = _verbs_resolved(())
    assert control["reconstruct"] > 0, control


def test_held_rows_are_not_deleted():
    assert all(v in VERB_TABLE and v in resolvable_verbs() for v in HELD)
