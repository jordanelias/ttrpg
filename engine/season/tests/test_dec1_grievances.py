"""v17 DEC-1 (K11), v19 FIRST QUARRELS: the old grievances. Each card is observed as the deck's loader resolves it: a claim the wronged person holds (and, in a quarrel of two
accounts, the accused's own differing one), one aim of the wronged person's seat against the same person the claims are about, and no other effect."""
from engine.season.boot.realm import build_realm
from engine.season.data import tensions
from engine.season.data.rosters import SEAT_ROW_BY_ID
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.queries import world_q

HOLDERS = {"card_unpaid_garrison": "NPC-035", "card_old_forgery": "NPC-071", "card_family_taken": "NPC-073", "card_whose_walls": "NPC-036"}
TWO_ACCOUNTS = {"card_family_taken", "card_whose_walls"}


def test_each_grievance_is_one_claim_on_one_person_and_one_aim_of_their_seat():
    cards = {c.id: c for c in tensions.deck() if c.family == "grievance"}
    assert set(cards) == set(HOLDERS)
    checked = 0
    for cid, card in cards.items():
        claim, *others = card.seeds
        (goal,) = card.goals
        assert claim.holders == (HOLDERS[cid],), cid
        assert len(others) == (cid in TWO_ACCOUNTS), cid
        assert not card.scales and not card.spells and not card.lists, cid
        seat = goal["org"]["seat"]
        assert SEAT_ROW_BY_ID[seat]["holder"] == HOLDERS[cid], f"{cid}: the aim is not the holder's own"
        case = goal["object"]["case"]
        assert goal["stance"] == -1 and goal["object"]["kind"] == "person" and case != HOLDERS[cid], cid
        assert claim.subject == "p_" + case.lower().replace("-", "_"), f"{cid}: the claim and the aim name different people"
        for other in others:                               # the accused's own account of the same fact, and it differs
            assert (other.holders, other.subject, other.predicate) == ((case,), claim.subject, claim.predicate) and other.value != claim.value, cid
        checked += 1
    assert checked == 4


def test_a_world_dealt_a_grievance_puts_the_claim_and_the_aim_in_its_holder():
    checked = 0
    for card in (c for c in tensions.deck() if c.family == "grievance"):
        with tensions.deck_replaced((card,)):
            world = build_realm(0)
        holder = world.persons[f"p_{HOLDERS[card.id].lower().replace('-', '_')}"]
        claim, (goal,) = card.seeds[0], card.goals
        assert any(c.subject == claim.subject and c.predicate == claim.predicate for c in holder.ledger), card.id
        assert any(t.kind == "commit" and t.live and t.subject == holder.id and t.object == goal["id"] for t in world.tenures), card.id
        accused = claim.subject
        formed = [c for q in world_q.questions_for(world, holder) if q.about == goal["id"]
                  for c in opening_set(holder, assemble(holder, q, 12), q, world.fixtures) if c.subject == accused]
        assert formed, f"{card.id}: the aim opens nothing about the accused"
        checked += 1
    assert checked == 4
