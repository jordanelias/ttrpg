"""B10.56 (`02_CHAR_choice_alignment` edits 1-4) -- A CHOICE VALUE SCORED BY ALIGNMENT CELLS: `data/verbs.py::align_choice(key, value, axis)` beside `align`,
read by `decision/choose.py::score_terms`' `pursuit` for each `choice_sourced` key a candidate's operands carry. Lane: the season loop.

THE FALSIFIER: two persons of opposite weight on one axis ranking two `retreat_at` values of one `marshal` question the same way with a cell authored
on that axis (the term does not reach the score), or differently with no cell (the order is not content-blind where no cell is authored). The cell is
PLANTED here through the loader's own `choices=`; the shipped roster carries two `retreat_at` cells (BA1.04: `none` on `rigid_flexible` and `grandiose_humble`, and `"0.5"` on `rigid_flexible` and `selfish_selfless`); the weights here sit on `grandiose_humble` only, so the shipped `"0.5"` cell adds nothing to the bare arm below; the pair read here is `'0.5'` and `'0.25'` (`ORDER_RETREAT_AT`), so the `none` cell, which IS on this axis, is outside it. That holds only while no shipped cell of the pair is on this test's axis.
"""
from __future__ import annotations

from types import SimpleNamespace

from ..data import verbs as V
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import PURSUIT_AXES
from ..decision import choose as CH
from ..state.carriers import Candidate, Person

_AXIS = "grandiose_humble"
_SUBJECT = "p_choice_x"
_ROLE = V.CHOICE_RANGES["role"][0]
_EARLY, _LATE = V.CHOICE_RANGES["retreat_at"][1], V.CHOICE_RANGES["retreat_at"][2]   # two of the key's closed set, in its order


def _rank(p, weights, monkeypatch):
    """`make_ranker`'s real order of the two `marshal` forms (one per `retreat_at` value) for a person whose axis weights are `weights`; temperature 0."""
    forms = [Candidate("marshal", _SUBJECT, {"role": _ROLE, "retreat_at": v}) for v in (_EARLY, _LATE)]
    monkeypatch.setattr(CH, "opening_set", lambda person, view, question, fx: list(forms))
    monkeypatch.setattr(CH, "project", lambda person, shift=0.0, **read: weights)
    fx = DEFAULT_FIXTURES.sweep("choice_temperature", 0).sweep("odds_weighting", "none")
    return [c.operands["retreat_at"] for c in CH.make_ranker(fx)(p, SimpleNamespace(question=object(), odds=None))]


def test_opposite_temperaments_rank_two_retreat_at_values_in_opposite_order(monkeypatch):
    assert _AXIS in PURSUIT_AXES
    plus = {ax: (1.0 if ax == _AXIS else 0.0) for ax in PURSUIT_AXES}
    minus = {ax: -w for ax, w in plus.items()}
    a, b = Person(id="p_choice_a", name="a"), Person(id="p_choice_b", name="b")

    bare = (_rank(a, plus, monkeypatch), _rank(b, minus, monkeypatch))
    assert bare[0] == bare[1] == [_EARLY, _LATE], bare          # no cell on this axis for the pair: the two persons rank alike (the shipped cells sit on other axes; a shipped `grandiose_humble` cell on `"0.5"` would redden this control)

    cell = {"retreat_at": {_EARLY: {_AXIS: 0.3}, _LATE: {_AXIS: -0.4}}}
    monkeypatch.setattr(V, "ALIGNMENT", V._load_alignment(choices=cell))
    assert V.align_choice("retreat_at", _EARLY, _AXIS) == 0.3
    ranked = (_rank(a, plus, monkeypatch), _rank(b, minus, monkeypatch))
    assert ranked == ([_EARLY, _LATE], [_LATE, _EARLY]), ranked  # one cell on one axis, opposite weights: opposite orders


def test_window_responses_refuses_an_unknown_kind_post_or_arg():
    """B20.19 (`IS-MB-03` step 3): `rosters.yaml: window_responses` is the one owner of how a commander nobody plays responds at a window, and the CHAR content pass will author its
    rows; the loader refuses, naming the row, a `kind` outside the module's closed kinds (`window_kinds`), a `post` outside the formation's posts, an `arg` outside the standing
    order's behaviours, and a lull kind at a window that is no lull (which the field would refuse at the window). Control: the shipped table (none) and a well-formed row load,
    and the row a refusal is cut from loads untouched. Observes the loader, a closed set a later row could break; not a game state (lane: character, `choice_alignment`'s
    suite, beside the cell loader's own refusals)."""
    from ..data import rosters
    from ..gaps import Unspecified
    good = {"window": "bout", "own": "broken", "value": {"kind": "order", "post": "left", "arg": {"stance": "hold"}}, "weight": 0.5}
    assert rosters._load_window_responses(None) == () == rosters._load_window_responses([]) == rosters.WINDOW_RESPONSES
    (loaded,) = rosters._load_window_responses([good])
    assert (loaded.kind, loaded.post, loaded.arg, loaded.weight) == ("order", "left", {"stance": "hold"}, 0.5)
    refused = {
        "kind": dict(good, value={"kind": "charge", "post": "left", "arg": {"stance": "hold"}}),
        "post": dict(good, value={"kind": "order", "post": "vanguard", "arg": {"stance": "hold"}}),
        "arg": dict(good, value={"kind": "order", "post": "left", "arg": {"valour": "high"}}),
        "lull": dict(good, value={"kind": "commit", "post": "reserve"}),
        "weight": dict(good, weight=float("nan")),
    }
    for what, row in refused.items():
        try:
            rosters._load_window_responses([good, row])
        except Unspecified as e:
            assert "row 1" in str(e) and "row 0" not in str(e), (what, str(e))
        else:
            raise AssertionError(f"a `window_responses` row with a bad {what} loaded")
