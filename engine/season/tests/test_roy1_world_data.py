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
            assert c.subject == "terr_T15" and c.value is not True, "a seeded claim is what is held, not a deed of its subject"


def test_a_seat_with_no_holder_is_built_vacant_and_heard_by_those_who_may_fill_it(monkeypatch):
    from engine.season.state.gate import may_fill
    row = {**next(r for r in realm.OFFICES_SEATS if r["id"] == "off_lord_steward"), "id": VACANT, "holder": None, "obligees": []}
    monkeypatch.setattr(realm, "OFFICES_SEATS", realm.OFFICES_SEATS + (row,))
    w = realm.build_realm(0)
    assert VACANT in w.offices
    assert not [t for t in w.tenures if t.kind == "hold" and t.live and t.object == VACANT]
    seat = w.offices[VACANT]
    fillers = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons
               and may_fill(w, t.subject, t.object, seat)}
    heard = {pid for pid, p in w.persons.items() if vacant_named(p.ledger, VACANT)}
    assert fillers and heard == fillers, (sorted(fillers), sorted(heard))
    assert any(VACANT in world_q.vacancies(w, w.persons[pid]) for pid in heard), "nobody is offered the empty seat"
