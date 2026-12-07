"""B12c.11 -- THE `distinct` COLUMN AND ITS LOADER CHECK (`14_VERBS_MATERIAL_B` §2 "Formation", §5 step 1).

A verb row may declare `distinct: [from, to]` (a column, CR-49's *read from a row column, never from the verb's name*): a bag whose two named operands are
equal forms no Candidate (`decision/options.py::opening_set`), and the loader refuses a `distinct` member that is not an operand the row binds
(`data/verbs.py`). No shipped row declares it yet, so the realm hash does not move; the tests rebind a row.

This is the batch's gate file for `14_VERBS_MATERIAL_B`: later items of B12c (`transfer`, `requisition`, `exchange`) add their tests to this module.
"""

from __future__ import annotations

import copy
from unittest import mock

import pytest
import yaml

from ..data import verbs as V
from ..decision.options import opening_set
from ..harness import probes as P
from ..state.carriers import Question, View

_SRC = yaml.safe_load(V.VERB_TABLE_YAML.read_text())


def _loads(mutate):
    """`_load_verb_table` over the shipped table with `mutate` applied; the SystemExit text, or None when it loads."""
    doc = copy.deepcopy(_SRC)
    mutate(doc)
    with mock.patch.object(V, "VERB_TABLE_YAML") as fake:
        fake.exists.return_value = True
        fake.read_text.return_value = yaml.safe_dump(doc, allow_unicode=True)
        try:
            V._load_verb_table()
        except SystemExit as e:
            return str(e)
    return None


def _row(doc, verb):
    return next(r for r in doc["verbs"] if r["verb"] == verb)


def test_distinct_member_not_an_operand_is_refused_at_load():
    # CONTROL: the shipped table loads, and no shipped row declares the column (the hash-equal premise)
    assert _loads(lambda doc: None) is None
    assert not [n for n, r in V.VERB_TABLE.items() if r.distinct], "a shipped row declares `distinct` already"
    # the column is read, not an unknown key: `exchange`'s cell binds both `from` and `to`
    assert _loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "to"])) is None
    # `transfer`'s cell binds `from` and not `to`, so a member it does not bind is refused naming the row and the member
    msg = _loads(lambda doc: _row(doc, "transfer").update(distinct=["from", "to"]))
    assert msg and "'transfer'" in msg and "distinct" in msg and "'to'" in msg, msg
    # a typo, and a column that is not a pair of two different names, are refused the same way
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "tooo"])) or "")
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from"])) or "")
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "from"])) or "")


def _formed(w, pid, referents, verb):
    q = Question("q:b12c11", "need", tuple(referents))
    got = opening_set(w.persons[pid], View(pid, [], w.fixtures.get("view_k")), q, w.fixtures)
    return [c for c in got if c.verb == verb]


def test_distinct_equal_operands_form_no_candidate(monkeypatch):
    import dataclasses
    w = P.tiny_world()
    # p_low's own rung is `Hh` (`from`); asked about `Hh`, `to` is `Hh` too: the bag's two operands are equal
    base = _formed(w, "p_low", ("Hh",), "exchange")
    transfer_before = [c.operands for c in _formed(w, "p_low", ("Hh",), "transfer")]
    assert base and all(c.operands["from"] == c.operands["to"] == "Hh" for c in base), "FALSIFIER's premise: the shipped row forms the equal bag"
    monkeypatch.setitem(V.VERB_TABLE, "exchange", dataclasses.replace(V.VERB_TABLE["exchange"], distinct=("from", "to")))
    assert _formed(w, "p_low", ("Hh",), "exchange") == []
    # CONTROL: a bag whose operands differ is still formed, and a row not declaring the column keeps its equal bag
    other = _formed(w, "p_low", ("S",), "exchange")
    assert other and all(c.operands["from"] != c.operands["to"] for c in other)
    assert [c.operands for c in _formed(w, "p_low", ("Hh",), "transfer")] == transfer_before and transfer_before
