"""ROY-1 (workplan v17 part 4): what `boot/realm.py` reads from the new data. Each row is planted here, so no test waits for a content card.

(a) a person's commitment is their own registry aim (`goals`, else `beliefs`), never a case's requirement text; no aim, no commitment.
(b) a seeded claim reaches its holders and nobody else.
(c) a seat row with no holder is built vacant, and whoever may fill it has heard it is empty.
"""
import pytest

from engine.season.boot import realm
from engine.season.data import cast, claims_seed
from engine.season.queries import world_q
from engine.season.queries.person_q import vacant_named

GOALS = "keep the river roads open"
BELIEF = "the old charters still bind"
CLAIM = "seeded.remembers"
VACANT = "off_roy1_vacant"


def _commitments(w) -> dict:
    """`{person: [their seeded ambitions' propositions]}`: the `prop_<case>` commitment the build writes for a case's person."""
    out: dict = {}
    for t in w.tenures:
        if t.kind == "commit" and t.live and t.object.startswith("prop_npc"):
            out.setdefault(t.subject, []).append(w.propositions[t.object])
    return out


@pytest.mark.parametrize("seed", (0, 1, 2))
def test_no_commitment_carries_a_requirements_text(seed):
    needs = {str(r["need"]) for c in realm.load_cases("NPC") for r in c.get("season_requires") or [] if r.get("need")}
    w = realm.build_realm(seed)
    held = [p.predicate for ps in _commitments(w).values() for p in ps]
    assert len(held) >= 10 and not needs & set(held), sorted(needs & set(held))[:3]


def _plant_aims(monkeypatch, aims: dict):
    """Each case id in `aims` reads as if its registry row carried exactly those `goals:` and `beliefs:`; every other row is left as authored."""
    real = cast.row

    def row(cid):
        r = real(cid)
        if r is None or cid not in aims:
            return r
        return {**{k: v for k, v in r.items() if k not in ("goals", "beliefs")}, **aims[cid]}
    monkeypatch.setattr(realm.cast, "row", row)


def test_a_persons_commitment_is_their_registry_aim_and_none_without_one(monkeypatch):
    base = _commitments(realm.build_realm(0))
    a, b, c = sorted(base)[:3]
    cid = {p: p[len("p_"):].upper().replace("_", "-") for p in (a, b, c)}
    _plant_aims(monkeypatch, {cid[a]: {"goals": [GOALS]}, cid[b]: {"beliefs": [BELIEF]}, cid[c]: {}})
    after = _commitments(realm.build_realm(0))
    assert [p.predicate for p in after[a]] == [GOALS]
    assert [p.predicate for p in after[b]] == [BELIEF]
    assert c not in after
    assert after[a][0].mood == "OUGHT" and after[a][0].subject == base[a][0].subject, "the aim concerns the person the tie names"


def _plant_claims(monkeypatch, *rows):
    monkeypatch.setattr(claims_seed, "_CACHE", tuple(claims_seed.claim_of(r) for r in rows))


def test_a_seeded_claim_reaches_its_holders_and_nobody_else(monkeypatch):
    holders = sorted(str(c["id"]) for c in realm.load_cases("NPC"))[:2]
    _plant_claims(monkeypatch, {"id": "roy1_claim", "holders": holders, "subject": "terr_T15", "predicate": CLAIM, "source": "test"})
    w = realm.build_realm(0)
    got = {pid: [c for c in p.ledger if c.predicate == CLAIM] for pid, p in w.persons.items()}
    assert {pid for pid, cs in got.items() if cs} == {f"p_{realm._slug(h)}" for h in holders}
    for cs in got.values():
        for c in cs:
            assert c.subject == "terr_T15" and c.value is True, "a predicate that is no deed kind keeps the value its readers ask for"


def test_a_seeded_claim_under_a_deed_kind_is_no_deed_of_its_subject(monkeypatch):
    holder = sorted(str(c["id"]) for c in realm.load_cases("NPC"))[0]
    _plant_claims(monkeypatch, {"id": "roy1_deed", "holders": [holder], "subject": "terr_T15", "predicate": "tenure.opened", "source": "test"})
    w = realm.build_realm(0)
    (got,) = [c for c in w.persons[f"p_{realm._slug(holder)}"].ledger if c.id.startswith("c_seed_")]
    assert got.value is not True


def test_a_seat_with_no_holder_is_built_vacant_and_heard_by_the_seats_above_it(monkeypatch):
    from engine.season.state.gate import purview_reaches
    row = {**next(r for r in realm.OFFICES_SEATS if r["id"] == "off_lord_steward"), "id": VACANT, "holder": None, "obligees": []}
    monkeypatch.setattr(realm, "OFFICES_SEATS", realm.OFFICES_SEATS + (row,))
    w = realm.build_realm(0)
    assert VACANT in w.offices
    assert not [t for t in w.tenures if t.kind == "hold" and t.live and t.object == VACANT]
    seat = w.offices[VACANT]
    above = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons
             and purview_reaches(w, w.offices[t.object], seat.rung)}
    heard = {pid for pid, p in w.persons.items() if vacant_named(p.ledger, VACANT)}
    assert above and heard == above, (sorted(above), sorted(heard))
    assert any(VACANT in world_q.vacancies(w, w.persons[pid]) for pid in heard), "nobody is offered the empty seat"


DOC = {"kind": "account", "content": {"terms": "off_king", "said": "the charter was sworn", "to": "p_npc_001"}}
PLACE = {"settlement": "S-014"}


def test_a_seeded_document_is_held_by_its_holder_and_a_clue_by_nobody_at_its_place(monkeypatch):
    holder = sorted(str(c["id"]) for c in realm.load_cases("NPC"))[0]
    _plant_claims(monkeypatch, {"id": "roy1_doc", "holders": [holder], "record": DOC, "source": "test"},
                  {"id": "roy1_clue", "record": DOC, "place": PLACE, "source": "test"})
    w = realm.build_realm(0)
    pid = f"p_{realm._slug(holder)}"
    doc, clue = w.records["rec:seed:roy1_doc"], w.records["rec:seed:roy1_clue"]
    holds = {r: [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == r] for r in (doc.id, clue.id)}
    assert holds == {doc.id: [pid], clue.id: []}
    assert doc.rung == pid and w.rungs[clue.rung].kind == "settlement" and clue.rung == w._anchors[("settlement", "S-014")]
    assert doc.subject_matter == clue.subject_matter == {**DOC["content"], "to": ["p_npc_001"]} and doc.kind == "account"
    assert DOC["content"]["to"] == "p_npc_001", "the loader's row is not rewritten by a build"


CASES_THE_LOADER_REFUSES_A_ROW_THAT_IS_NEITHER_A_CLAIM_A_DOCUMENT_NOR_A_CLUE = [
    {"record": DOC, "holders": ["A", "B"]},                                              # one document, one holder
    {"record": DOC},                                                                     # a clue with no place
    {"record": DOC, "holders": ["A"], "place": PLACE},                                   # a held document is where its holder is
    {"record": DOC, "place": PLACE, "subject": "x"},                                     # nothing reads a record row's claim keys
    {"record": {**DOC, "extra": 1}, "place": PLACE},
    {"holders": ["A"], "subject": "x", "predicate": "y", "place": PLACE},                # a claim has no place
    {"holders": ["A", "A"], "subject": "x", "predicate": "y"},                           # one holder, once
    {"holders": ["A"], "record": {"kind": "army", "content": None}},                      # armies are the army module's
    {"record": {"kind": "petition", "content": None}, "place": PLACE},                    # MATTER dockets an unheld petition
]


def _case_the_loader_refuses_a_row_that_is_neither_a_claim_a_document_nor_a_clue(monkeypatch, row):
    monkeypatch.setattr(claims_seed.cast, "row", lambda cid: {})
    with pytest.raises((claims_seed.Forbidden, claims_seed.Unspecified)):
        claims_seed.claim_of({"id": "roy1_bad", "source": "test", **row})


def test_the_loader_refuses_every_row_that_is_neither_a_claim_a_document_nor_a_clue(monkeypatch):
    """The claims-seed loader refuses every row that is neither a claim, a document nor a clue."""
    failures = []
    assert len(CASES_THE_LOADER_REFUSES_A_ROW_THAT_IS_NEITHER_A_CLAIM_A_DOCUMENT_NOR_A_CLUE) >= 9
    for i, row in enumerate(CASES_THE_LOADER_REFUSES_A_ROW_THAT_IS_NEITHER_A_CLAIM_A_DOCUMENT_NOR_A_CLUE):
        try:
            with monkeypatch.context() as m:
                _case_the_loader_refuses_a_row_that_is_neither_a_claim_a_document_nor_a_clue(monkeypatch=m, row=row)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append((f"the_loader_refuses_a_row_that_is_neither_a_claim_a_document_nor_a_clue[{i}]", str(e)))
    assert not failures, failures
