"""v17 DEC-1 (K11): the two old grievances. Nothing draws a grievance until DRW-2, so what is observed is each card as the deck's loader
resolves it: one claim on one person, one aim of that person's own seat against the same person the claim is about, and no other effect."""
from engine.season.data import content, tensions
from engine.season.data.rosters import SEAT_ROW_BY_ID

HOLDERS = {"card_unpaid_garrison": "NPC-035", "card_old_forgery": "NPC-071"}


def test_each_grievance_is_one_claim_on_one_person_and_one_aim_of_their_seat():
    cards = {c.id: c for c in tensions.deck() if c.family == "grievance"}
    assert set(cards) == set(HOLDERS) == set(content.content_ids()["cards"]) & set(cards)
    checked = 0
    for cid, card in cards.items():
        (claim,), (goal,) = card.seeds, card.goals
        assert claim.holders == (HOLDERS[cid],), cid
        assert not card.scales and not card.spells and not card.lists, cid
        seat = goal["org"]["seat"]
        assert SEAT_ROW_BY_ID[seat]["holder"] == HOLDERS[cid], f"{cid}: the aim is not the holder's own"
        case = goal["object"]["case"]
        assert goal["stance"] == -1 and goal["object"]["kind"] == "person" and case != HOLDERS[cid], cid
        assert claim.subject == "p_" + case.lower().replace("-", "_"), f"{cid}: the claim and the aim name different people"
        checked += 1
    assert checked == 2
