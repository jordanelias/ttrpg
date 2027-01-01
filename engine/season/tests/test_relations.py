"""B10.62 -- an authored relation seeds a stance row and the holder's own `bond:` claim."""
from __future__ import annotations


from ..decision import choose as CH
from ..harness import probes as P
from ..state.carriers import Candidate

# ----------------------------------------------------------------------------------------------------------------------------------------------
# B10.62 -- an authored relation seeds a stance row and the holder's own `bond:` claim (`02_CHAR_relations_have_a_ground`; `boot/realm.py::seed_relations`).
#
# FALSIFIER: with rows authored a rival ranks a hostile act on his rival no differently from on a stranger (the stance term does not reach the candidate),
# or a holder's ledger holds no `bond:` claim after the build, or a person nobody authored a relation for holds one.
# ----------------------------------------------------------------------------------------------------------------------------------------------

# The source's six rows (`02_CHAR_relations_have_a_ground` edit 6), AUTHORED at BA1.08 on the shipped registry with the draft's weights.
# [ASSUMPTION; low; Jordan to correct; basis: `IS-A-11` draft table (d), weight 4 where the source's words are absolute, else 3; the three among the rulers 1 since ED-FA-0144]
SIX = (("NPC-020", "NPC-032", "kin", 1, 4),         # Almud -> Lenneth
       ("NPC-032", "NPC-020", "kin", 1, 4),         # Lenneth -> Almud
       ("NPC-050", "NPC-020", "rivalry", -1, 1),    # Baralta -> Almud (ED-FA-0144: mild, each way among the three)
       ("NPC-020", "NPC-050", "rivalry", -1, 1),    # Almud -> Baralta
       ("NPC-070", "NPC-020", "service", 1, 3),     # Ehrenwall -> Almud
       ("NPC-052", "NPC-050", "rivalry", -1, 1))    # Vaynard -> Baralta


def _pid(cid):
    return "p_" + cid.lower().replace("-", "_")


def test_an_authored_relation_gives_its_holder_a_stance_row_and_his_own_bond_claim():
    from ..boot.realm import seed_relations
    w = P.tiny_world()
    seed_relations(w, [("p_mid", "p_low", "rivalry", -1, 2), ("p_mid", "p_high", "kin", 1, 3), ("p_other", "p_mid", "service", 1, 2)])
    mid, other, low = w.persons["p_mid"], w.persons["p_other"], w.persons["p_low"]
    assert mid.stance == [("p_low", -1, 2), ("p_high", 1, 3)] and other.stance == [("p_mid", 1, 2)]
    held = {(c.subject, c.predicate, c.value, c.source, c.confidence, c.visibility, c.chain) for c in mid.ledger}
    conf = w.fixtures.get("confidence_default")
    assert held == {("p_low", "bond:rivalry", True, "firsthand", conf, "own", ()), ("p_high", "bond:kin", True, "firsthand", conf, "own", ())}
    # a bond is the HOLDER's own knowledge: the one it names holds nothing of it, and a person nobody authored a relation for holds no stance row or claim
    assert low.ledger == [] and low.stance == [] and w.persons["p_king"].ledger == []


def test_a_rival_ranks_hostile_acts_higher_than_a_stranger():
    """On `build_realm(0)`: the shipped registry authors the six rows (BA1.08), so none is planted."""
    from ..boot.realm import build_realm
    w = build_realm(0)
    fx = w.fixtures
    checked = 0
    for holder, to, ground, valence, weight in SIX:
        p, other = w.persons[_pid(holder)], _pid(to)
        # each of the six rows reached the holder's stance and his ledger through `build_realm`
        assert (other, valence, weight) in p.stance, (holder, to)
        assert any(c.subject == other and c.predicate == f"bond:{ground}" and c.value is True and c.source == "firsthand" for c in p.ledger), (holder, to)
        checked += 1
    assert checked == len(SIX)
    for holder, rival in (("NPC-020", "NPC-050"), ("NPC-050", "NPC-020")):
        p, rival = w.persons[_pid(holder)], _pid(rival)
        named = {_pid(t) for h, t, *_ in SIX if h == holder}
        stranger = next(pid for pid in sorted(w.persons) if pid != p.id and pid not in named and pid.startswith("p_npc_")
                        and CH.stance_term(p, Candidate("challenge", pid), fx) == 0.0)
        # the act done against him (`challenge`, regard_sign -1) is a pull toward a rival and no pull on a stranger; `retain` (regard_sign +1, no Office class) falls the other way
        assert CH.stance_term(p, Candidate("challenge", rival), fx) > CH.stance_term(p, Candidate("challenge", stranger), fx) == 0.0, holder
        assert CH.stance_term(p, Candidate("retain", rival), fx) < CH.stance_term(p, Candidate("retain", stranger), fx) == 0.0, holder
