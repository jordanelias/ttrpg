"""B11F2.05 (CR-98): the loops are declared as rows with a sign and a bound, and `harness/loops.py` derives them back.

Three readings of the shipped tree, each with its falsifier planted in the same test:
  (1) a LOOP row with its `sign:` removed fails G13 (the gate can see it), and every shipped `+` row is keyed or says why not;
  (2) the scar loop and the practice loop are DERIVED amplifiers (chooser read x the fold's writers), each declared with a bound,
      and removing the process that closes either one makes derived and declared differ;
  (3) the command exits 0 on the shipped tree -- no read table has drifted from the grammar -- and prints the signed share.
"""

import copy
import io
from contextlib import redirect_stdout

import pytest

from engine.season.harness import loops as L
from engine.season.harness import register as R


@pytest.fixture(scope="module")
def shipped():
    reg = R.load()
    procs, blind = L.build_processes()
    rows = L.loop_rows(reg)
    signs = {r: row.get("sign") for r, row in rows.items()}
    return reg, rows, signs, procs, blind, L.derive_cycles(procs)


def test_a_loop_row_without_sign_fails_g13(shipped):
    reg, rows, signs, *_ = shipped
    assert R.rule_G13(reg) == []                                   # control: the shipped rows hold G13
    new = [r for r, row in rows.items() if "CR-98" in str(row.get("source"))]
    assert len(new) == 7                                           # L1 to L5, the scar loop, the practice loop
    for rid in new:
        assert rid in L.DECLARED_CYCLES or rid in L.UNMAPPED, f"{rid} neither keyed nor given a reason"
    amp = next(r for r in new if signs[r] == "+")
    for plant in ("sign", "default"):
        bad = copy.deepcopy(reg)
        row = next(x for x in bad["rows"] if x["id"] == amp)
        if plant == "sign":
            del row["sign"]
        else:
            row["default"] = "none"
        found = R.rule_G13(bad)
        assert len(found) == 1 and found[0].startswith(amp), found   # only the plant is named


def test_scar_and_practice_loops_are_derived_amplifiers(shipped):
    _, rows, signs, procs, _, derived = shipped
    plus = {c["key"] for c in derived if c["sign"] == "+"}
    res = L.compare(derived, signs, L.DECLARED_CYCLES, L.UNMAPPED)
    assert res["equal"], res
    for node in ("Person.scar", L.PRACTICE):
        keyed = [r for r, ks in L.DECLARED_CYCLES.items() if any(node in k for k in ks)]
        assert keyed, f"no LOOP row keys a cycle through {node}"
        assert any(node in k for k in plus), f"{node}: no derived amplifier passes through it"
        for r in keyed:
            assert signs[r] == "+" and R.normalised_default(str(rows[r]["default"])) != "none", r
        # falsifier: take out each process that reads or writes the node on a cycle and the amplifier is no longer derived
        closing = [p for p in procs if any(q == node for q, _ in p.reads + p.writes)]
        assert closing
        for p in closing:
            cut = tuple(x for x in procs if x is not p)
            got = L.compare(L.derive_cycles(cut), signs, L.DECLARED_CYCLES, L.UNMAPPED)
            if not got["equal"]:
                assert any(node in k for k, _ in got["by_sign"]["+"]["underived"])
                break
        else:
            pytest.fail(f"no single process removal made the {node} loop underived")


def test_the_command_exits_clean_and_prints_the_signed_share(shipped):
    _, _, _, procs, blind, _ = shipped
    assert blind["drift"] == []                                    # a stem with no read map is invisible; none is
    out = io.StringIO()
    with redirect_stdout(out):
        code = L.main([])
    text = out.getvalue()
    assert code == 0, text
    typed, total = L.signed_share(procs)
    assert 0 < typed < total                                       # the share is neither empty nor total: it has something to say
    assert f"signed share {typed} / {total}" in text
    assert "derived == declared" in text
    # falsifier: typing one untyped link (a verb's write given a polarity) raises the numerator and leaves the denominator
    link = L.untyped_links(procs)[0]
    p = next(x for x in procs if any((q, r) == link for q, _ in x.reads for r, _ in x.writes))
    typed_p = L.Process(p.name, p.reads, tuple((r, "+") for r, _ in p.writes), p.step)
    t2, n2 = L.signed_share(tuple(typed_p if x is p else x for x in procs))
    assert n2 == total and t2 > typed
