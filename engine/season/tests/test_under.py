"""M.B3 / X21 (v17 DAYS-DATA/2): who is under you, so that one verb sent to them is an order and sent to anyone else is not.

`world_q.under` is asked of the built realm: the sworn, the holders of the seats the giver's seat may dismiss, and the army the giver commands are
under them; a peer, the unseated who merely live on the seat's ground, the giver, and a seat the giver does not hold are not.
"""
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q


def test_the_sworn_and_those_below_are_under_the_giver_and_a_peer_is_not():
    w = build_realm(0)
    duke, seat, peer = "p_npc_020", "off_duke_valorsmark", "p_npc_052"
    sworn_or_below = [p for p in ("p_npc_008", "p_npc_009", "p_npc_033") if world_q.under(w, duke, seat, p)]
    assert sworn_or_below == ["p_npc_008", "p_npc_009", "p_npc_033"]      # ED-SC-0110: the clerk is the King's justice too, a post the duchy's holder fills
    for t in w.persons["p_npc_008"].tenures:
        if t.object == "off_justice_crown":
            t.until = w.tick
    w.discard_caches()
    assert not world_q.under(w, duke, seat, "p_npc_008")
    assert world_q.under(w, duke, "off_king", "p_npc_008")          # v19 PARLIAMENT: the clerk's is a post of the realm, beneath no duchy; he is sworn to the throne
    assert not world_q.under(w, duke, seat, peer)
    resident = "cohort_set_s_001"
    assert world_q.commands(w, duke, seat, resident) and not world_q.under(w, duke, seat, resident)
    assert not world_q.under(w, duke, seat, duke)
    assert not world_q.under(w, peer, seat, "p_npc_008")
    army = "army_fac_valorsmark_0"
    assert world_q.under(w, duke, seat, army) and not world_q.under(w, peer, "off_duke_varfell", army)
    assert world_q.under(w, duke, "off_king", peer)                  # sworn to the seat the giver sits in
    assert not world_q.under(w, peer, "off_king", "p_npc_050")       # sworn to that seat too, but the giver does not sit in it
