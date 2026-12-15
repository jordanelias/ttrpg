import pytest
@pytest.fixture(autouse=True)
def _wrap(request, monkeypatch):
    mod = request.module
    if mod.__name__.endswith("test_march") and hasattr(mod, "_fold_one"):
        orig = mod._fold_one
        from engine.season.state.carriers import Receipt
        def wrapped(w, act, contest_max_depth=2):
            ev = orig(w, act, contest_max_depth)
            print("\nPROBE kinds:", [(e.kind, e.degree) for e in ev])
            for e in ev:
                rf = [(c.field, c.subject, str(getattr(c,"delta",""))[:60]) for c in e.changes if isinstance(c, Receipt)]
                if rf: print("PROBE", e.kind, "receipt fields", rf)
            print("PROBE stance.moved emitted:", any(e.kind == "stance.moved" for e in ev))
            return ev
        monkeypatch.setattr(mod, "_fold_one", wrapped)
    yield
