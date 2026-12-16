"""v12 B26.12 (`14_VERBS_MATERIAL_E` §2): `research` TEACHES WHAT IT READ, ON A PAPER A MAN HAS HEARD OF THAT LIES WHERE HE STANDS.

`queries/world_q.py::papers_consulted` stamps the Records his own ledger names, that he does not hold and that are at his rung, as the bare `Record`, which `research` alone keeps;
the look the row's `observes:` takes (`loop/witness.py`) then deposits the paper's `content:<kind>` as its holder would hold it, WITHOUT the hold."""
from __future__ import annotations

from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Act, Claim, Said
from .test_playable_inquiry import _look

WRITER, READER = "p_low", "p_mid"          # both stand at `Hh` in `tiny_world`; `p_high` stands at `S`
GRAIN = ("Hh", "stores:grain")


def _world_with_account():
    from .test_vm_mat_d_paper import _write, _writer_holds
    w = P.tiny_world()
    d = SeasonDriver(w)
    rec = _write(w, d, "Success", _writer_holds(w))
    return w, d, rec.id


def _forgets(w, pid, rid):
    """`pid` holds no claim about the paper (the writing was witnessed where he stood, so he heard of it as it was made)."""
    w.persons[pid].ledger[:] = [c for c in w.persons[pid].ledger if c.subject != rid]


def _researches(w, pid):
    from ..decision.options import opening_set
    from ..state.carriers import View
    p = w.persons[pid]
    return [c.operands.get("subject") for q in world_q.questions_for(w, p)
            for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "research"]


def test_research_forms_on_papers_he_has_heard_of_where_he_stands_and_teaches_content_without_the_hold(monkeypatch):
    """The writer holds two accounts; the reader saw both written and stands at their rung. Through the real formation `research` forms on both; at `Success` the reader
    then holds the paper's `content:account` claim and no `hold`, at `Failure` he holds nothing of it. CONTROLS: with `papers_consulted` emptied the same reader is
    offered no `research` on either (the term is what forms it); the man who has heard of the paper but stands at another rung (`p_high`) is stamped none; and a reader
    holding no claim about a paper is stamped none."""
    from .test_vm_mat_d_paper import _write
    w, d, rid = _world_with_account()
    rid2 = _write(w, d, "Success", Said(*GRAIN, 41, 90, ()), key="acct2").id
    assert set(_researches(w, READER)) == {rid, rid2}
    assert world_q.papers_consulted(w, w.persons[READER]) == (rid, rid2)
    w.persons["p_high"].ledger.append(Claim("c_heard", "p_high", rid, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    assert world_q.papers_consulted(w, w.persons["p_high"]) == (), "control: the paper is at another rung"
    w.persons[READER].ledger[:] = [c for c in w.persons[READER].ledger if c.subject != rid2]
    assert world_q.papers_consulted(w, w.persons[READER]) == (rid,), "control: no claim, no stamp"
    w.persons[READER].ledger[:] = [c for c in w.persons[READER].ledger if c.subject != rid]
    assert world_q.papers_consulted(w, w.persons[READER]) == ()
    w.persons[READER].ledger.append(Claim("c_heard2", READER, rid, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    w.persons[READER].ledger.append(Claim("c_heard3", READER, rid2, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    monkeypatch.setattr(world_q, "papers_consulted", lambda w, p: ())
    assert _researches(w, READER) == [], "control: the term is what forms it"
    monkeypatch.undo()
    checked = 0
    for band, taught in (("Success", True), ("Failure", False)):
        w2, d2, rid3 = _world_with_account()
        _look(w2, d2, Act(id="rs", actor=READER, verb="research", payload={"subject": rid3}), band)
        content = [c for c in w2.persons[READER].ledger if c.subject == rid3 and c.predicate == "content:account"]
        assert bool(content) == taught, (band, content)
        assert world_q.hold_force(w2, rid3).subject == WRITER, band
        assert not [t for t in w2.persons[READER].tenures if t.kind == "hold" and t.object == rid3], band
        checked += 1
    assert checked == 2
