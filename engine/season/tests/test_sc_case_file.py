"""v12 B24a.05 (CR-61) -- THE CASE FILE IS A `Record` OF KIND `case`, ITS STAGES THE RITE'S, AND `determine` ASKS FOR IT.

`open_case` mints the file through the one mint with the stage list of the rite its docket item is heard under (`rites:`' `issues`, `arrangements.yaml`: a computed
item, naming no row, reads `default`), where it wound `record_stages_default` stages labelled `stage1..` (`H-80`); `determine`'s fifth conjunct, `case`, asks that the
file the item names is still held; a matter whose file is gone is restarted by a new `open_case` (a new file, not the burned one); `_mint_document` declines an id
already taken; `forge` copies a held case file as a forgery. THE WORLD is `test_u7_remit.py`'s `tiny_world`; the Duke `p_high` opens the case, holds the file and judges.

FALSIFIERS (each seen red with its mechanism absent): burning the file leaves `determine` admitted; a second `open_case` after the burn is refused; a taken id is
overwritten by a second mint; forge refuses a case file. CONTROLS: the file intact, `determine` is not refused for want of it; a `text` mint still winds the H-80 labels.
"""

from __future__ import annotations

import pytest

from ..data.arrangements import ARRANGEMENTS, RITES
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from ..queries import world_q
from ..queries.world_q import WorldReader
from ..state.carriers import Act, Claim, is_clock_stage
from .test_u7_remit import DUKE, PARTY, TREASURY, _determine, _fold, _kinds, _open, _ready, _world

pytestmark = pytest.mark.flat_fold


def _file_of(w, matter=PARTY):
    item, = world_q.docketed(w, matter)
    return world_q.case_file_of(w, item)


def _burn(w, d, rid):
    """The holder burns the file: `destroy_record`, a hand-built act (nothing computed forms it)."""
    assert _kinds(_fold(w, d, Act(id=f"burn:{rid}", actor=DUKE, verb="destroy_record", via=None, payload={"subject": rid}))) == ["record.destroyed"]
    assert rid not in w.records


def test_the_case_file_is_a_case_with_the_rites_stages():
    """A computed `open_case` mints kind `case` whose stages are `default`'s issues, one per due tick, none labelled `stageN`; the same act under `inquisition_hearing`
    winds that rite's two."""
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    case = w.records[_file_of(w)]
    assert case.kind == "case" and case.subject_matter == {"terms": PARTY, "charge": None, "arrangement": None, "accuser": DUKE}   # B25.09: a hand-built act carries no `said`, so no charge
    assert [st[1] for st in case.stages] == list(RITES["default"]["issues"]) and all(is_clock_stage(st) for st in case.stages), case.stages
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc", arrangement="inquisition_hearing"))) == ["case.opened"]
    rite = RITES[ARRANGEMENTS["inquisition_hearing"]["rite"]]["issues"]
    assert [st[1] for st in w.records[_file_of(w)].stages] == list(rite) and len(rite) != len(RITES["default"]["issues"])


def test_burning_the_case_file_stalls_determine():
    """The file intact, `determine` is not refused; burned, the `case` conjunct fails and the determination is refused, the edge unopened."""
    w, d = _ready("determine")
    rid = _file_of(w)
    assert WorldReader(w, DUKE).read(PARTY, f"case_file:{DUKE}") is True
    _burn(w, d, rid)
    assert WorldReader(w, DUKE).read(PARTY, f"case_file:{DUKE}") is False
    assert _kinds(_fold(w, d, _determine("dt"))) == ["determine.refused"]
    assert not [t for t in w.tenures if t.kind == "oblige" and t.subject == PARTY]
    w, d = _ready("determine")                                                      # CONTROL: the same world, the file kept
    assert _kinds(_fold(w, d, _determine("dt"))) != ["determine.refused"]


def test_a_restart_is_a_new_case():
    """A matter whose file is burned is opened afresh: a new file the item names, one live item, and the determination is no longer stalled. With the file kept, a second
    opening is still refused."""
    w, d = _ready("determine")
    old = _file_of(w)
    assert _kinds(_fold(w, d, _open("again"))) == ["case.refused"]                  # CONTROL: the file kept
    _burn(w, d, old)
    assert _kinds(_fold(w, d, _open("restart"))) == ["case.opened"]
    new = _file_of(w)
    assert new != old and new in w.records and w.records[new].kind == "case", (old, new)
    assert _kinds(_fold(w, d, _determine("dt"))) != ["determine.refused"]


def test_an_overdue_stage_matures_once_when_its_holder_returns():
    """CR-55's lapse on a rite-wound file: while the holder is not a person of the world nothing matures; when he is back the overdue stages mature at the next barrier and
    not again."""
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc"))) == ["case.opened"]
    rid = _file_of(w)
    w.tick = max(st[0] for st in w.records[rid].stages) + 1
    away = w.persons.pop(DUKE)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert not [e for e in w.log if e.kind == "term.matured"], "a stage matured with its holder gone"
    w.persons[DUKE] = away
    d.matter(mint_token(w, WriteClass.MATTER), [])
    matured = lambda: [e for e in w.log if e.kind == "term.matured" and e.changes[0].subject == rid]
    assert len(matured()) == len(w.records[rid].stages), "one maturation for each overdue stage"
    w.tick += 1
    d.matter(mint_token(w, WriteClass.MATTER), [])
    assert len(matured()) == len(w.records[rid].stages), "a stage matured twice"


def test_mint_declines_an_existing_id():
    """A second mint naming a taken Record id is refused and leaves the first as it was (it overwrote it); a `text` mint still winds `H-80`'s labels (CONTROL)."""
    w, d = _world()
    mk = lambda key, **kw: Act(id=key, actor=DUKE, verb="create_record", via=None, payload={"record": "rec:x", "rung": TREASURY, **kw})
    assert _kinds(_fold(w, d, mk("m1"))) == ["record.created"]
    first = w.records["rec:x"]
    assert [st[1] for st in first.stages] == ["stage1", "stage2", "stage3"]
    assert _kinds(_fold(w, d, mk("m2", kind="petition"))) == ["create_record.refused"]
    assert w.records["rec:x"] is first and first.kind == "text"


def test_forge_accepts_a_case():
    """A holder of a case file forges a copy: a new Record of kind `case` in his hand carrying the band's forgery quality, the original untouched."""
    w, d = _ready("determine")
    rid = _file_of(w)
    w.persons[DUKE].ledger.append(Claim("c_knows_file", DUKE, rid, "exists:case", 1, 0, "firsthand", 100, "own"))
    before = dict(w.records)
    out = _fold(w, d, Act(id="fg", actor=DUKE, verb="forge", via=None, payload={"subject": rid, "to": DUKE}))     # B26.09: the copy names the forger as the party
    assert _kinds(out) == ["record.forged"], _kinds(out)
    made, = [r for k, r in w.records.items() if k not in before]
    assert made.kind == "case" and made.forgery_quality >= 1 and made.rung == w.records[rid].rung
    assert made.subject_matter == {**w.records[rid].subject_matter, "terms": DUKE} != w.records[rid].subject_matter
    assert any(t.subject == DUKE and t.object == made.id and t.kind == "hold" and t.live for t in w.tenures)
    assert w.records[rid] is before[rid] and w.records[rid].forgery_quality == 0
