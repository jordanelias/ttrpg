"""`check_requirements` resolves each conjunct's `argv` to something that exists (`IS-A-01`, the
nine-gate's edit 1), and reads `scales[].conjunct` (`IS-A-04`).

A planted scratch file per case, through the helpers of `test_register_reading.py`. The register
executes nothing: it asks whether the command named is one it can find. Arms: B a module that does
not exist; C a `-k` whose only name is `import`; D `argv: ["true"]`; the control is the shipped file.
"""
from __future__ import annotations


from engine.season.harness import register
from engine.season.tests.test_register_reading import conjunct, refused, row

TEST_FILE = "engine/season/tests/test_register_reading.py"


def one(argv, holds="yes", rid="R-01", status="met"):
    return [row(rid, status, [conjunct(rid + ".a", holds=holds, argv=argv)])]


def _py(*args):
    return ["python", *args]


def _k(expr, path=TEST_FILE):
    return _py("-m", "pytest", path, "-k", expr)


#: (case, rows, the text a refusal must name -- or None where the register must exit zero)
ARGV_CASES = [
    ("all met with a missing module", [row(f"R-0{n}", "met", [conjunct(f"R-0{n}.a", argv=_py("-m", "engine.season.harness.no_such_module"))])
                                       for n in range(1, 10)], ("no_such_module", "does not exist")),
    ("a module that exists", one(_py("-m", "engine.season.harness.storybar")), None),
    ("a module under a missing parent is a violation, not a crash", one(_py("-m", "no_such_pkg.no_such_module")), ("no_such_pkg.no_such_module",)),
    ("a path that exists", one(_py("tools/m1_acceptance.py")), None),
    ("a path that does not", one(_py("tools/no_such_tool.py")), ("tools/no_such_tool.py", "does not exist")),
    ("-k naming only import", one(_k("zz_no_such_test or import")), ("zz_no_such_test",)),
    # each name must be found; the boolean is not evaluated (an `and` of names in two tests passes here)
    ("-k with two real names", one(_k("the_register_accepts_a_row and the_oldest_reading")), None),
    ("-k needs every name, not one", one(_k("the_register_accepts_a_row or zz_no_such_test")), ("zz_no_such_test",)),
    ("-k does not resolve a name under not", one(_k("the_register_accepts_a_row and not zz_no_such_test")), None),
    ("-k reads only the test files named", one(_k("test_shipped_file_exits_zero")), ()),
    ("-k over the directory finds the other file's name", one(_k("test_shipped_file_exits_zero", "engine/season/tests")), None),
    ("a pytest file that is missing", one(_py("-m", "pytest", "engine/season/tests/test_no_such_file.py", "-k", "x")), ("test_no_such_file.py",)),
    ("`true` is no command", one(["true"]), ("not a command this check can find",)),
    # `IS-A-02` writes conjuncts whose instrument a later batch builds: an `unread` one carries an argv but is not resolved
    ("an unread conjunct is not resolved", one(_py("-m", "engine.season.harness.no_such_module"), holds="unread", rid="R-05", status="not_met"), None),
    # a row's `measure:` goes through the one resolver a conjunct's `argv` does; the text after `#` is the row's note
    ("a measure that resolves, with a note", [row(measure="python -m engine.season.harness.register --requirements  # a note with `-k nothing_here`")], None),
    ("a measure whose -k names no test", [row(measure="python -m pytest engine/season/tests -k 'zzz_no_such_test_anywhere'")], ("R-01",)),
    ("a measure whose module does not exist", [row(measure="python -m engine.season.harness.no_such_module")], ("R-01",)),
    ("a measure the check cannot find", [row(measure="true")], ("R-01",)),
]


def test_a_conjuncts_argv_and_a_rows_measure_resolve_or_are_refused(tmp_path, monkeypatch, capsys):
    failures = []
    for name, rows, says in ARGV_CASES:
        rc, out = refused(tmp_path, monkeypatch, capsys, rows)
        if says is None:
            if rc != 0:
                failures.append(f"{name}: refused: {out}")
        else:
            if rc == 0:
                failures.append(f"{name}: not refused: {out}")
            failures += [f"{name}: the refusal lacks {t!r}: {out}" for t in says if t not in out]
    assert not failures, failures


def test_a_scales_row_names_an_r04_conjunct_or_is_refused(tmp_path, monkeypatch, capsys):
    rows = [row("R-04", "partial", [conjunct("R-04.a"), conjunct("R-04.b", holds="unread")])]
    rc, out = refused(tmp_path, monkeypatch, capsys, rows,
                      scales=[{"scale": "x", "conjunct": "R-04.a"}])
    assert rc == 0, out
    rc, out = refused(tmp_path, monkeypatch, capsys, rows,
                      scales=[{"scale": "x", "conjunct": "R-04.c9"}])
    assert rc != 0 and "R-04.c9" in out, out
    # B02.31 gave each scale its conjunct, so a row without the key is a violation.
    rc, out = refused(tmp_path, monkeypatch, capsys, [row()], scales=[{"scale": "x"}])
    assert rc != 0 and "names no conjunct" in out, out


def test_shipped_file_exits_zero(capsys):
    """The control: the shipped file satisfies the register (B02.38 wrote the nine's conjuncts and
    B02.31 the scales' keys)."""
    assert register.check_requirements() == 0, capsys.readouterr().out
