"""v17 CLM-2 (W03, S02a): what people remember. ROY-1 puts a row in its holders' ledgers, so what is observed is the rows as that seeder reads
them, against the realm as built: who holds which account of one event, that accounts of one event differ, and that a settlement's past is held
by people who live there."""
from collections import defaultdict

from engine.season.boot.realm import build_realm
from engine.season.data import claims_seed
from engine.season.queries.world_q import reach, residence_of

HISTORIES = ("calamity_blamed_on", "conquest_was", "secession_was")


def test_accounts_of_one_event_differ_and_a_settlements_past_is_held_by_its_residents():
    world = build_realm(0)
    world = world[0] if isinstance(world, tuple) else world
    homes = residence_of(world)
    remembered = [c for c in claims_seed.claims() if c.record is None]      # a document or a clue is no memory
    held = defaultdict(dict)          # (subject, predicate) -> {holder: value}
    for claim in remembered:
        for who in claim.holders:
            assert who not in held[(claim.subject, claim.predicate)], f"{claim.id}: {who} holds two accounts"
            held[(claim.subject, claim.predicate)][who] = claim.value
    accounts = {p: v for (s, p), v in held.items() if p in HISTORIES}
    assert set(accounts) == set(HISTORIES)
    for predicate, by_holder in accounts.items():
        # the northern-Einhir king, the southern-Einhir duke, a churchman and an Altonian do not tell it alike
        assert len({by_holder[h] for h in ("NPC-020", "NPC-052", "NPC-021", "NPC-089")}) == 4, predicate
    for predicate, by_holder in accounts.items():
        for who in by_holder:
            if who not in ("NPC-011", "NPC-089", "NPC-090"):      # the Altonians live abroad
                assert "r_valoria" in reach(world, world.persons[f"p_{who.lower().replace('-', '_')}"]), f"{predicate}: {who} cannot reach the realm"
    past = defaultdict(set)
    for claim in remembered:
        if claim.subject.startswith("set_"):
            assert claim.subject in world.rungs, claim.id
            past[claim.subject].add(claim.predicate)
            for who in claim.holders:
                home = homes[f"p_{who.lower().replace('-', '_')}"]
                assert home.startswith("b_" + claim.subject.removeprefix("set_") + "_"), f"{claim.id}: {who} lives at {home}"
    assert len(past) >= 16 and all(len(p) == 2 for p in past.values())
    assert all(s in world.rungs for s, p in held if p in HISTORIES)
