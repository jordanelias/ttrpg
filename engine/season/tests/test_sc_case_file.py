"""v12 B24a.05 (CR-61) -- THE CASE FILE IS A `Record` OF KIND `case`, ITS STAGES THE RITE'S, AND `determine` ASKS FOR IT.

`open_case` mints the file through the one mint with the stage list of the rite its docket item is heard under (`rites:`' `issues`, `arrangements.yaml`: a computed
item, naming no row, reads `default`), where it wound `record_stages_default` stages labelled `stage1..` (`H-80`); `determine`'s fifth conjunct, `case`, asks that the
file the item names is still held; a matter whose file is gone is restarted by a new `open_case` (a new file, not the burned one); `_mint_document` declines an id
already taken; `forge` copies a held case file as a forgery. THE WORLD is `test_u7_remit.py`'s `tiny_world`; the Duke `p_high` opens the case, holds the file and judges.

FALSIFIERS (each seen red with its mechanism absent): burning the file leaves `determine` admitted; a second `open_case` after the burn is refused; a taken id is
overwritten by a second mint; forge refuses a case file. CONTROLS: the file intact, `determine` is not refused for want of it; a `text` mint still winds the H-80 labels.

v16 R04.c3 B28.33 (CR-61's citation clause): the opening also cites the party -- a `dispensation` addressed to him whose `terms` is the file, minted into the OPENER's hand
(never the party's), served by `give`; served and unanswered past its window, it lapses in sight (`citation.lapsed`, deposited by WITNESS to every holder of a claim of it).
"""

from __future__ import annotations

import pytest

from ..data.arrangements import ARRANGEMENTS, RITES
from ..data.matrix import Step, WriteClass
from ..loop.driver import mint_token
from ..queries import world_q
from ..queries.world_q import WorldReader
from ..state.gate import may_determine
from ..state.carriers import Act, Claim, Office, is_clock_stage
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
    """A computed `open_case` names its opener's court (v19 COURT NAMED; a Duke's is `legal_trial`) and mints kind `case` whose stages are that rite's issues, one per due tick, none labelled `stageN`; the same act under `inquisition_hearing`
    winds that rite's two."""
    w, d = _world()
    assert _kinds(_fold(w, d, _open("oc", arrangement=None))) == ["case.opened"]
    case = w.records[_file_of(w)]
    assert case.kind == "case" and case.subject_matter == {"terms": PARTY, "charge": None, "arrangement": "legal_trial", "accuser": DUKE, "offence": None}   # B25.09: a hand-built act carries no `said`, so no charge
    assert [st[1] for st in case.stages] == list(RITES[ARRANGEMENTS["legal_trial"]["rite"]]["issues"]) and all(is_clock_stage(st) for st in case.stages), case.stages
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


# ---------------------------------------------------------------------------------------------------------------------
# v16 R04.c3 B28.33 -- the citation
# ---------------------------------------------------------------------------------------------------------------------
from ..data.verbs import CITATION_LAPSED_KIND                              # noqa: E402
from ..queries.person_q import WRIT_ANSWERED_KINDS                         # noqa: E402
from ..loop.effects_information import CITATION_PREFIX                     # noqa: E402
from ..state.carriers import Tenure                                         # noqa: E402


def _cited(seed: int = 0):
    """The Duke opens the case on the party, who is then brought to stand with him (`give`'s `with` cell): `(world, driver, citation id)`."""
    w, d = _world()
    w.world_seed = seed
    out = _fold(w, d, _open("oc"))
    assert _kinds(out) == ["case.opened"], _kinds(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    for t in w.tenures:
        if t.kind == "contain" and t.subject == PARTY and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_b2833_at", PARTY, world_q.place_of(w, DUKE), "contain", since=w.tick))
    w.discard_caches()
    return w, d, f"{CITATION_PREFIX}oc"


def _serve(w, d, rid):
    out = _fold(w, d, Act(id="g_b2833", actor=DUKE, verb="give", via=None, payload={"subject": rid, "to": PARTY}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _lapsed(w) -> dict:
    return {pid: [(c.subject, c.doer) for c in w.persons[pid].ledger if c.predicate == CITATION_LAPSED_KIND] for pid in (DUKE, PARTY)}


def test_a_citation_is_never_minted_to_the_addressee():
    """The opening draws up a `dispensation` addressed to the party whose `terms` is the case file; the OPENER holds it and nobody else, so the party is offered no answer
    to it (`writs_addressed`) until it is served; a case on no person of the world cites nobody."""
    w, d, rid = _cited()
    rec = w.records[rid]
    assert rec.kind == "dispensation" and rec.subject_matter["terms"] == _file_of(w) and rec.subject_matter["to"] == [PARTY], rec.subject_matter
    assert world_q.is_citation(w, rec)
    assert [(t.subject, t.kind) for t in w.tenures if t.object == rid and t.live] == [(DUKE, "hold")]
    assert world_q.writs_addressed(w, w.persons[PARTY]) == () and world_q.served_at(w, rid, PARTY) is None


def test_a_citation_unanswered_emits_a_witnessed_lapse():
    """Served (a tender, taken or refused) and unanswered past `challenge_answer_ticks`, the citation's ripening deposits `citation.lapsed` naming the party to the opener and
    to the party (his own doing), once. CONTROLS: unserved, nothing lapses; served and answered (a claim of his own `comply` on it), nothing lapses."""
    checked = 0
    for arm in ("unanswered", "unserved", "answered"):
        w, d, rid = _cited()
        if arm != "unserved":
            _serve(w, d, rid)
            assert world_q.served_at(w, rid, PARTY) is not None, arm
        if arm == "answered":
            w.persons[PARTY].ledger.append(Claim("c_b2833_ans", PARTY, rid, sorted(WRIT_ANSWERED_KINDS)[0], True, w.tick, "firsthand", 100, "own", doer=PARTY))
        ripened = 0
        for _ in range(len(w.records[rid].stages) + 1):
            w.tick += 1
            out = d.matter(mint_token(w, WriteClass.MATTER), [])
            d.witness(mint_token(w, WriteClass.INTERIOR), out)
            ripened += any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in out)
        assert ripened >= 2, (arm, ripened)
        expected = {DUKE: [(PARTY, None)], PARTY: [(PARTY, PARTY)]} if arm == "unanswered" else {DUKE: [], PARTY: []}
        assert _lapsed(w) == expected, (arm, _lapsed(w))
        checked += 1
    assert checked == 3


# v19 COURT NAMED (`ED-SC-0100`): a case opened by the act alone names its court, on the realm as the game builds it.
from ..boot.realm import build_realm                                          # noqa: E402
from ..loop.driver import SeasonDriver                                        # noqa: E402

KING, CONFESSOR, BARALTA, VAYNARD = "p_npc_020", "p_npc_021", "p_npc_050", "p_npc_052"


def _rule(w, d, judge, seat, accused):
    """One sitting on `accused`."""
    return _kinds(_fold(w, d, Act(id=f"dt_{judge}", actor=judge, verb="determine", via=seat, payload={"subject": accused})))


@pytest.mark.parametrize("opener,seat,accused,row,judge,judge_seat", [
    (KING, "off_king", BARALTA, "legal_trial", "p_npc_008", "off_justice_crown"),      # ED-SC-0110: the justice he named, never himself
    (CONFESSOR, "off_confessor", VAYNARD, "excommunication_deliberation", "p_npc_004", None),
])
def test_a_case_opened_by_the_act_alone_names_its_court_and_is_ruled_on(opener, seat, accused, row, judge, judge_seat):
    w = build_realm(0)
    d = SeasonDriver(w)
    judge_seat = judge_seat or next(t.object for t in w.persons[judge].tenures if t.kind == "hold" and t.live and t.object in w.offices)
    assert _kinds(_fold(w, d, Act(id="oc", actor=opener, verb="open_case", via=seat, payload={"subject": accused}))) == ["case.opened"]
    assert (world_q.docketed(w, accused)[0]["arrangement"], world_q.court_of(w, accused)) == (row, w.offices[seat].rung)
    ruled = _rule(w, d, judge, judge_seat, accused)
    assert not ruled or set(ruled) <= {"matter.determined", "matter.dismissed", "matter.undetermined", "pursuit.moved"}, ruled


def test_a_court_with_too_few_judges_is_not_named_and_the_case_says_so():
    w = build_realm(0)
    d = SeasonDriver(w)
    for p in world_q.judging_set(w, w.offices["off_confessor"].rung, VAYNARD):
        if p != CONFESSOR:
            w.persons[p].tenures[:] = [t for t in w.persons[p].tenures if not (t.kind == "hold" and t.object in w.offices)]
    _fold(w, d, Act(id="oc", actor=CONFESSOR, verb="open_case", via="off_confessor", payload={"subject": VAYNARD}))
    assert not world_q.docketed(w, VAYNARD)
    assert _kinds(_fold(w, d, Act(id="oc2", actor=CONFESSOR, verb="open_case", via="off_confessor", payload={"subject": VAYNARD}))) == ["case.refused"]      # told once
    assert [r.subject_matter["unheard"] for r in w.records.values() if r.kind == "case"] == ["The church court has too few judges to sit on this."]


def test_a_case_with_a_court_waits_for_that_court_and_no_other_seat_rules_it():
    """A Duke's case does not fill a sitting at a town inside his duchy, and fills one at his own court; a seat that does not sit over the Duke's court is refused it."""
    from .test_sc01_fired_slot import VENUE, _convene, _next_season_calendar
    w, d = _world()
    town, court = _convene(w, d, key="cv_town", venue=VENUE), _convene(w, d, key="cv_court", venue="D")
    _next_season_calendar(w, d)
    assert _kinds(_fold(w, d, _open("oc", arrangement=None))) == ["case.opened"]
    assert (world_q.docketed(w, PARTY)[0]["date"], world_q.court_of(w, PARTY)) == (court, "D")
    assert [i["matter"] for i in w.docket if i["date"] == town] == [None]
    # A seat at the town may determine the party, lives inside the court, and does not sit over it.
    w.offices["off_reeve"] = Office("off_reeve", "Reeve", VENUE, ["determine"], faction=w.offices["off_duke"].faction, scope_rung=VENUE)
    w.add_tenure(Tenure("t_reeve", "p_other", "off_reeve", "hold", since=0))
    assert may_determine(w, "p_other", "off_reeve", PARTY, "legal_trial", at=world_q.ground_of(w, PARTY)) and world_q.in_court(w, "p_other", "D")
    assert _rule(w, d, "p_other", "off_reeve", PARTY) == ["determine.refused"]
