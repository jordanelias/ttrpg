"""v17 CLM-1 (K07a): charters and decrees people hold. What is observed is the built realm: each document is a Record its one holder holds, it is
offered to them to copy, it orders nobody, and a realm built without the rows has none of them."""
from engine.season.boot.realm import build_realm
from engine.season.data import claims_seed
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.queries import world_q
from engine.season.tests._forgery_use import give_a_use


def _documents():
    return [c for c in claims_seed.claims() if c.record is not None and c.holders]


def _offered(world, person, verb):
    return {c.subject for q in world_q.questions_for(world, person)
            for c in opening_set(person, assemble(person, q, 12), q, world.fixtures) if c.verb == verb}


def test_each_document_is_held_by_its_holder_who_may_copy_it_and_is_absent_from_the_control(monkeypatch):
    rows = _documents()
    assert len(rows) >= 6
    world = build_realm(0)
    checked = 0
    for row in rows:
        rid, pid = f"rec:seed:{row.id}", f"p_{row.holders[0].lower().replace('-', '_')}"
        assert [t.subject for t in world.tenures if t.kind == "hold" and t.live and t.object == rid] == [pid], row.id
        assert world.class_of(row.record["content"]["terms"]), f"{row.id}: its subject is nothing in the world"
        person = world.persons[pid]
        others = sorted(p for p, x in world.persons.items() if p != pid and not x.is_cohort)
        give_a_use(world, pid, others[0], others[1])        # FORGERY: a holder forges only for a use
        assert rid in _offered(world, person, "forge"), f"{row.id}: its holder is not offered to copy it"
        assert rid not in world_q.writs_addressed(world, person), f"{row.id}: its holder is ordered by it"
        checked += 1
    assert checked == len(rows)
    monkeypatch.setattr(claims_seed, "_CACHE", tuple(c for c in claims_seed.claims() if c.record is None))
    control = build_realm(0)
    assert not [r for r in control.records if r.startswith("rec:seed:")]
