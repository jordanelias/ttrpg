"""v17 DEC-3 -- THE TWO SICKNESS CARDS AS SHIPPED (`deck/sickness.yaml`), read on the real realm over MATTER alone. FALSIFIERS: a card never
falls; it lowers nobody, or someone of another house or post. (An empty house is `test_drw2_effects.py`'s: over MATTER alone nobody leaves his.)"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data import tensions
from ..loop import matter
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.world import WriteClass

SEASONS = 8
ROWS = {"card_hearth_fever": "household", "card_camp_flux": "garrison"}


def _sickness() -> tuple:
    return tuple(c for c in tensions.deck() if c.family == "sickness")


def test_each_card_falls_on_someone_and_lowers_them():
    fell = set()
    for seed in range(3):
        w = build_realm(seed, tensions=False)
        for r in w.rungs.values():                 # PLANTED HUNGER: a realm on a quarter of its stock, so some towns are short inside the window (`test_drw1_draw`'s fixture)
            r.stores = {k: n // 4 for k, n in (r.stores or {}).items()}
        d = SeasonDriver(w)
        with tensions.deck_replaced(_sickness()):
            for _ in range(SEASONS):
                mark = len(w.log)
                d.matter(mint_token(w, WriteClass.MATTER))
                new = w.log[mark:]
                for e in [x for x in new if x.kind in tensions.CARD_KINDS]:
                    card = e.observed[0].predicate.partition(":")[2]
                    place = e.observed[0].subject
                    fell.add(card)
                    hurt = [x for x in new if x.kind == "body.changed" and e.id in x.causes]
                    assert hurt, (seed, w.tick, card, place)
                    if card == "card_hearth_fever":
                        homes = world_q.residence_of(w)
                        assert all(homes.get(x.changes[0].subject) == place for x in hurt)
                    else:
                        assert set(x.changes[0].subject for x in hurt) <= set(matter._guard_cohorts(w, place))
                w.tick += 1
    assert fell == set(ROWS), "both fall at some seed"
