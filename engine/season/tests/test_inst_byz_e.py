"""B32.14 (BYZ_E edits 1 and 3, HAP_B edit 4): A CLAIM AND A RECALL READ THEIR OWN ROOM (`seam/wrappers/sigma.py::_turnover_room`).

A `succeed` is received by the claimed seat's three audiences (the live holders of the seats on its rung and the rungs beneath, the men sworn to it, the
residents where its last holder lived), each reading the claimant's `legitimacy`; its `office` level is the FIRST listed `successions` title's, held. A
`revoke` is resisted by the men sworn to the stripped seat, by their regard for its holder. Both read through the one signed `reception` operand, so a
room moves the ODDS and never what a band writes. The world is `test_vb_c_turnover._c3_world` (`off_king` vacant at `R`, its title `off_heir` held by
`p_mid`; `p_high` on `off_duke` at `D`, revoked by `p_king` through `off_crown`), every act through the shipped `SeasonDriver.resolve`.
"""
from __future__ import annotations

from engine.season.data.rosters import SUCCESSIONS
from engine.season.state.carriers import Act, Office, Tenure

from .test_g3_not_yours import _hold
from .test_vb_c_turnover import HEIR, KING, THRONE, TITLE, VIA, _c3_world, _fold, _resolved

SEEDS = 400
WON = ("Overwhelming", "Success")
MIN_REGARD = (-5, 5)                       # a stance row's floor: valence -5 at weight 5 (`person_q.stance_toward`)
MAX_REGARD = (5, 5)
LATER = SUCCESSIONS[THRONE][1]             # a title the throne lists after its first


def _claim(seed: int, room=None, title_modifier=None, later_only=False):
    """One `succeed` of the throne by `p_mid` at world seed `seed`; `(band, world)`. `room` is a stance row `(valence, weight)` every person but
    the claimant holds toward him; `title_modifier` the level his title's row declares; `later_only` seats him on the throne's SECOND listed title
    instead of its first, at the same level."""
    w, d = _c3_world(seed)
    if later_only:
        w.offices[LATER] = Office(LATER, "Regent", "R", [], faction="Crown", conferral="appointed", modifier=title_modifier)
        t = _hold(w, TITLE)
        t.until = w.tick                   # the first title laid down before the run: he holds only the later one
        w.add_tenure(Tenure("t_byz_later", HEIR, LATER, "hold", 0))
    w.offices[TITLE].modifier = title_modifier
    if room is not None:
        for pid, p in w.persons.items():
            if pid != HEIR and not p.is_cohort:
                p.stance = [*(p.stance or []), (HEIR, *room)]
    band, _kinds, _ = _resolved(w, d, Act(id=f"byz_claim_{seed}", actor=HEIR, verb="succeed", payload={"subject": THRONE}))
    return band, w


def _won_rate(bands: list) -> float:
    return sum(b in WON for b in bands) / len(bands)


def test_accession_title_and_room_are_odds():
    """GATE 1. A neutral room: all four bands occur. A room where every person present regards the claimant at the minimum: he is NOT seated in every
    seed, and is seated in fewer than in the neutral room (the falsifier's reading: were `reception` unread, the two arms would be identical seed for
    seed). A title declaring a level raises the Success-or-better rate. PINNED: a Success in the hostile room opens the hold all the same (the room
    moves the odds, never the band's writes)."""
    neutral, hostile, titled = [], [], []
    for seed in range(SEEDS):
        neutral.append(_claim(seed)[0])
        hostile.append(_claim(seed, room=MIN_REGARD)[0])
        titled.append(_claim(seed, title_modifier="major")[0])
    assert len(neutral) == len(hostile) == len(titled) == SEEDS
    assert set(neutral) == {"Overwhelming", "Success", "Partial", "Failure"}, set(neutral)
    seated = lambda bands: sum(b != "Failure" for b in bands)
    assert 0 < seated(hostile) < seated(neutral), (seated(hostile), seated(neutral))
    assert _won_rate(titled) > _won_rate(neutral), (_won_rate(titled), _won_rate(neutral))

    w, d = _c3_world(0)
    for pid, p in w.persons.items():
        if pid != HEIR:
            p.stance = [*(p.stance or []), (HEIR, *MIN_REGARD)]
    _fold(w, d, Act(id="byz_claim_pinned", actor=HEIR, verb="succeed", payload={"subject": THRONE}))
    h = _hold(w, THRONE)
    assert h is not None and h.subject == HEIR, "a pinned Success in a hostile room did not seat the claimant"


def test_heir_holds_first_listed_title_term():
    """HAP_B edit 4: the FIRST listed title is the designated one. The same level declared on the throne's second listed title earns no step: a
    claimant holding only it wins at the rate of an untitled claim, and below the claimant holding the first."""
    first, later, bare = [], [], []
    for seed in range(SEEDS):
        first.append(_claim(seed, title_modifier="major")[0])
        later.append(_claim(seed, title_modifier="major", later_only=True)[0])
        bare.append(_claim(seed, later_only=True)[0])
    assert len(first) == len(later) == SEEDS
    assert later == bare, "the later listed title's level reached the claim"
    assert _won_rate(first) > _won_rate(later), (_won_rate(first), _won_rate(later))


def _recall(seed: int, regard):
    """One `revoke` of `p_high`'s duchy by the King at world seed `seed`, three men sworn to the duchy each holding `regard` toward `p_high`;
    `(band, world)`."""
    w, d = _c3_world(seed)
    for i, man in enumerate(("p_low", "p_mid", "p_other")):
        w.add_tenure(Tenure(f"t_byz_sworn_{i}", man, "off_duke", "oblige", 0))
        w.persons[man].stance = [*(w.persons[man].stance or []), ("p_high", *regard)]
    band, _kinds, _ = _resolved(w, d, Act(id=f"byz_recall_{seed}", actor=KING, verb="revoke", via=VIA, payload={"subject": "off_duke"}))
    return band, w


def test_recall_resisted_by_his_men():
    """GATE 2. Three men sworn to the duchy, in two arms: their regard for the duke high, and low. `revocation.resisted` (a Failure) occurs in both
    and more often in the first; no Partial seed opens a `ban`. PINNED: a Success with the high-regard men sworn still strips him."""
    resisted = {"high": 0, "low": 0}
    partials = 0
    for seed in range(SEEDS):
        for arm, regard in (("high", MAX_REGARD), ("low", MIN_REGARD)):
            band, w = _recall(seed, regard)
            resisted[arm] += band == "Failure"
            if band == "Partial":
                partials += 1
                assert not [t for t in w.tenures if t.kind == "ban" and t.subject == "p_high"], "a Partial recall opened a ban"
    assert partials > 0, partials
    assert 0 < resisted["low"] < resisted["high"], resisted

    w, d = _c3_world(0)
    for i, man in enumerate(("p_low", "p_mid", "p_other")):
        w.add_tenure(Tenure(f"t_byz_sworn_{i}", man, "off_duke", "oblige", 0))
        w.persons[man].stance = [*(w.persons[man].stance or []), ("p_high", *MAX_REGARD)]
    assert _fold(w, d, Act(id="byz_recall_pinned", actor=KING, verb="revoke", via=VIA, payload={"subject": "off_duke"})) == ["tenure.closed", "tenure.revoked"]
    assert _hold(w, "off_duke") is None
