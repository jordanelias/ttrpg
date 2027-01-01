"""FIELDWORK, A PART OF THE TRUTH: asked of a deed, somebody may say that it was done and keep back whose doing it was, for what a refusal is for. On the town of `test_fieldwork_secrets.py`."""
from __future__ import annotations

import pytest

from ..decision.choose import what_they_answer
from ..epistemic import Seen
from ..queries.person_q import cited_said, gives_away, misfits, telling_costs, unease, whose_hand
from ..state.carriers import Claim
from ..state.ids import draw_factory
from .test_fieldwork_secrets import ASKER, FRIEND, STRANGER, TOLD_BY, _knowing

HURT = "p_mid"


def _saw(by, pid=TOLD_BY):
    """`pid` saw `by` wound HURT. `(world, them)`."""
    w, _d, _p = _knowing(STRANGER)
    p = w.persons[pid]
    p.ledger[:] = [Claim(f"c_is_{x}", pid, x, "exists:Person", 1, 0, "firsthand", 90, "own") for x in (FRIEND, STRANGER, HURT) if x != pid]
    p.ledger += [Claim("c_hurt", pid, HURT, "body.changed", True, 0, "firsthand", 90, "own", 3),
                 Claim("c_saw", pid, HURT, "seen", Seen(stratum="contested_physical", who=by), 0, "firsthand", 90, "own", 3)]
    return w, p


def _told(w, p, on=HURT, n=60):
    """What is said of it in `n` askings: of each that tells of the wound `("who", whose doing they say it was, or None)`."""
    out = [what_they_answer(p, ASKER, on, w.fixtures, draw_factory(k, lambda: 0)) for k in range(n)]
    return [("who", getattr(x.operands["said"].pairing, "who", None)) for x in out if not isinstance(x, str) and x.operands["said"].predicate == "body.changed"]


def test_a_witness_says_it_was_done_and_not_by_whom():
    """FRIEND did it: told of without the name, and never with it unpressed. CONTROL: a stranger did it, and whoever tells of it says who."""
    w, p = _saw(FRIEND)
    got = set(_told(w, p))
    assert ("who", None) in got and ("who", FRIEND) not in got
    w, p = _saw(STRANGER)
    got = set(_told(w, p))
    assert ("who", STRANGER) in got and ("who", None) not in got


def test_what_is_left_out_may_be_noticed():
    """They are as uneasy as if they had kept it all, and it does not fit for one who knows whose doing it was. CONTROL: the whole truth fits, and one who knows nothing of it finds nothing amiss."""
    w, p = _saw(FRIEND)
    full = whose_hand(p, next(x for x in _sayings(w, p)))[1]
    part = full._replace(pairing=None)
    assert unease(p, ASKER, HURT, part, False, w.fixtures) == telling_costs(p, ASKER, full) / 5 > 0
    _w, asker = _saw(FRIEND, pid=ASKER)
    assert misfits(asker, HURT, TOLD_BY, part) and not misfits(asker, HURT, TOLD_BY, full)
    asker.ledger[:] = []
    assert not misfits(asker, HURT, TOLD_BY, part)


def _sayings(w, p):
    got = []
    what_they_answer(p, ASKER, HURT, w.fixtures, draw_factory(0, lambda: 0), pick=lambda options: got.extend(options))
    return [x.operands["said"] for x in got if not isinstance(x, str) and x.operands["said"].predicate == "body.changed"]


def test_whoever_forged_a_paper_is_named_with_it():
    """Asked about the paper, one who saw a stranger forge it says who did. CONTROL: one who did it themselves tells of the paper alone, or of nothing."""
    for by, named in ((STRANGER, True), (TOLD_BY, False)):
        w, _d, p = _knowing(STRANGER)
        mine = by if by == TOLD_BY else None
        p.ledger[:] = [Claim(f"c_is_{x}", TOLD_BY, x, "exists:Person", 1, 0, "firsthand", 90, "own") for x in (FRIEND, STRANGER)]
        p.ledger += [Claim("c_paper", TOLD_BY, "rec_x", "record.forged", True, 0, "firsthand", 90, "own", 3, doer=mine),
                     Claim("c_by", TOLD_BY, by, "record.forged", True, 0, "firsthand", 90, "own", 3, doer=mine),
                     Claim("c_at_it", TOLD_BY, "rec_x", "seen", Seen(stratum="uncontested_material", who=by), 0, "firsthand", 90, "own", 3)]
        said = [what_they_answer(p, ASKER, "rec_x", w.fixtures, draw_factory(k, lambda: 0)) for k in range(40)]
        names = {x.operands["said"].subject for x in said if not isinstance(x, str) and x.operands["said"].predicate == "record.forged"}
        assert names == ({by} if named else {"rec_x"}), by


def test_to_have_seen_them_at_it_gives_them_away_as_well():
    w, p = _saw(FRIEND)
    sight = cited_said(p.ledger[-1])
    assert gives_away(p, ASKER, sight) == {"wrong": FRIEND}
    p.ledger[-1] = Claim("c_by", TOLD_BY, HURT, "seen", Seen(stratum="contested_physical", who=FRIEND), 0, "firsthand", 90, "own", 9)
    assert gives_away(p, ASKER, cited_said(p.ledger[-1])) == {}, "seen with them on another day is no matter"
