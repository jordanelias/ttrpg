"""`every_reason(monkeypatch)`: every paper and every challenge term has its reason, for a test whose subject is the fan, the mint or the fold and not WHY a person would draw one up
(`decision/options.py::FORM_REASONS`, v19 FORMS; the reasons themselves are `test_accord.py`'s)."""

from __future__ import annotations

from ..decision import options
from ..loop import effects_governance


def every_reason(monkeypatch) -> None:
    for name in options.FORM_REASONS:
        monkeypatch.setitem(options.FORM_REASONS, name, lambda o, subject, to: True)      # `never` too: a `tribute`'s clauses are read by the fold whether or not one is offered
    monkeypatch.setattr(options, "_term_reason", lambda p, when, against, fx, tick: True)
    monkeypatch.setattr(options, "_trade", lambda p, frm, to, fx: None if frm is None else (fx.get("default_store_kind"), fx.get("default_return_kind"), fx.get("default_transfer_amount")))      # v19 TRADE
    monkeypatch.setattr(options, "_known_want", lambda p, place, kind: 10 ** 9)      # v19 SUPPLY: a levy is for something; here something lacks without bound, so every share is offered
    monkeypatch.setattr(effects_governance, "_need", lambda w, rid, kind: 10 ** 9)      # and the store that is fed is still short at the fold
