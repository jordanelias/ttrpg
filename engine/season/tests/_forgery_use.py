"""FORGERY: the use a forger needs, planted on a hand-built or seeded world -- someone who wronged them, whom they have asked in vain to put it right, to name, and an office holder they see here to show it to."""
from __future__ import annotations

from ..epistemic import Seen
from ..queries.person_q import ASKED_IN_VAIN
from ..state.carriers import Claim
from ._gov_fixtures import see


def give_a_use(w, forger: str, against: str, shown: str, seat: str = "off_shown", hand: str = "p_other") -> None:
    """`forger` lost a post to `against`, asked in vain for it, and thinks ill of them; knows `shown` holds an office and has seen them here; and knows the papers they hold for `hand`'s, who handed them over."""
    p = w.persons[forger]
    p.stance = [*p.stance, (against, -1.0, 3.0)]      # past what a friend is worth (`rosters.yaml: own_worth`)
    for i, who in enumerate((against, shown)):
        p.ledger.append(Claim(f"c_use_{forger}_{i}", forger, who, "exists:Person", 1, w.tick, "firsthand", 90, "own"))
    p.ledger.append(Claim(f"c_use_{forger}_seat", forger, seat, "held_by", shown, w.tick, "firsthand", 90, "own"))
    for t in [t for t in p.tenures if t.kind == "hold" and t.object in w.records]:
        p.ledger.append(Claim(f"c_use_{forger}_{t.object}", forger, t.object, "seen", Seen(who=hand), w.tick, "firsthand", 90, "own"))
    p.ledger.append(Claim(f"c_use_{forger}_lost", forger, against, "tenure.revoked", True, w.tick, "firsthand", 90, "own", doer=against, touched=forger))
    p.ledger.append(Claim(f"c_use_{forger}_asked", forger, against, ASKED_IN_VAIN, "the post back", w.tick, "firsthand", 90, "own"))
    see(w, forger, shown, w.tick)
    w.discard_caches()
