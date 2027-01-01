"""B28.35 -- what the hearer weighs and who opposes a self-plea (ED-SC-0067; B28.34's rows; H-267, H-268).

A hand-built world (`probes.tiny_world`), no driver: `seam/wrappers/sigma.py::proceeding_input` builds the room and the one module call is the
proceeding entry reached by its composition row (`_resolve_proceeding`), as the fold reaches it. Every draw is keyed, so two arms on the same keys
are paired: what differs between them is the fact the arm changes and nothing else."""
from __future__ import annotations

import collections

from engine.dice_engine import draw, fmath

from ..data import arrangements as A
from ..data.fixtures import DEFAULT_FIXTURES
from ..harness import probes as PR
from ..loop.effects_information import _docket_item
from ..queries import person_q
from ..seam.ladder import degree_of
from ..seam.wrappers import sigma as S
from ..state.carriers import Claim, Record, Tenure

ROWS = A.ARRANGEMENTS
CARRIED = ("Success", "Overwhelming")


def _argue(w, i, label="persuasion"):
    """One full `argue` of `p_low` to `p_mid` on the matter `m1`, on the keyed stream `(label, i)`."""
    return S._resolve_proceeding(w, ["p_low", "p_mid"], draw.seeded(draw.H2(label, i)), verb="argue", subject="p_mid", effort=1,
                                 proceeds=(ROWS["conversation"], "full", None, None), topic="m1")


WEIGHTY = DEFAULT_FIXTURES.sweep("sentence_gain", 25.0)      # one sentence worth the whole scale: a kind counts once however many are held (ED-SC-0109)


def _sentenced_world(sentences: int, fx=WEIGHTY):
    """`p_mid` holds `sentences` told sentences of `p_low` (`matter.determined` deed claims, no sighting, so no judge is paired) and no stance
    toward him: his stored regard for `p_low` is 0 and his computed regard is `-sentence_gain` for any number of them (`person_q.sentenced_deeds`)."""
    w = PR.tiny_world(fx)
    for i in range(sentences):
        w.persons["p_mid"].ledger.append(Claim(f"c_sent{i}", "p_mid", "p_low", "matter.determined", True, 0, "told_by", 3, "own"))
    return w


def _hearer(w):
    inp, _ = S.proceeding_input(w, ["p_low", "p_mid"], verb="argue", subject="p_mid", topic="m1", effort=1, row=ROWS["conversation"])
    return next(p for p in inp.room if p.id == "p_mid")


def test_a_hearers_regard_beyond_his_stance_moves_his_tie_his_start_and_the_argument():
    """Jordan's *opinion of the teller* (B28.34): the hearer's tie to the arguer reads his REGARD (`person_q.regard`), not his stance alone. Two
    hearers with the same stance (none), one holding a sentence of the arguer, worth 25 steps: his `bonds` and his stake's
    `bond` read -1 against the other's 0 and -0.6 (the party's floor), his start is lower, and over 40 paired keyed draws the argument is carried
    less often and its margins sum lower. CONTROL: at `sentence_gain` 0 the same ledger gives the plain hearer's stake, bonds, start and bands."""
    plain, sentenced = _hearer(_sentenced_world(0)), _hearer(_sentenced_world(1))
    assert person_q.stance_toward(_sentenced_world(1).persons["p_mid"], "p_low") == 0.0
    assert dict(sentenced.bonds)["p_low"] == -1.0 and "p_low" not in dict(plain.bonds)
    assert (plain.stake[2], sentenced.stake[2]) == (-3 * person_q.PARTY_STAKE, -1.0)
    assert plain.stake[:2] == sentenced.stake[:2] and sentenced.start < plain.start
    off = DEFAULT_FIXTURES.sweep("sentence_gain", 0.0)
    control = _hearer(_sentenced_world(1, off))
    assert (control.stake, control.bonds, control.start) == (plain.stake, plain.bonds, plain.start)

    def read(sentences, fx=WEIGHTY):
        outs = [_argue(_sentenced_world(sentences, fx), i) for i in range(40)]
        return collections.Counter(str(degree_of(o)) for o in outs), sum(o["settled_margin"] for o in outs)
    (bands0, m0), (bands1, m1), (bands_off, m_off) = read(0), read(1), read(1, off)
    assert sum(bands1[b] for b in CARRIED) < sum(bands0[b] for b in CARRIED), (bands0, bands1)
    assert m1 < m0
    assert (bands_off, m_off) == (bands0, m0)


def _docketed(pleader="p_low", *, file_kind=None, holder=None, accuser=None):
    """A world in which `pleader` is on the docket: with a `case` file naming `accuser` (held by `holder`), a carried `petition` held by `holder`,
    or no file at all (`file_kind=None`, a computed item)."""
    w = PR.tiny_world(DEFAULT_FIXTURES)
    rid = None
    if file_kind == "case":
        rid = "rec_case"
        w.records[rid] = Record(rid, "S", "case", subject_matter={"terms": pleader, "charge": None, "arrangement": None, "accuser": accuser, "offence": None})
    elif file_kind == "petition":
        rid = "rec_pet"
        w.records[rid] = Record(rid, "S", "petition", subject_matter={"terms": pleader, "to": "p_high", "from": holder})
    if rid is not None and holder is not None:
        w.add_tenure(Tenure(f"h_{rid}", holder, rid, "hold", since=0))
    w.docket.append(_docket_item(pleader, None, rid if file_kind == "petition" else None, case=rid if file_kind == "case" else None))
    return w


def _plea(w, pleader="p_low"):
    inp, card = S.proceeding_input(w, [pleader], verb="speak", subject=pleader, topic=pleader, effort=0, row=A.abridged(ROWS["audience"]))
    return {p.id: p for p in inp.room}, card


def _party_start(w, who, pleader="p_low"):
    """The start of `who` seated as the party against `pleader`: `start_step x mean(stake)`, his stake `bearing`'s with the party's floor."""
    p = w.persons[who]
    stake = person_q.bearing(p, {}, for_party=pleader, against_party=who, edges=p.tenures, fx=w.fixtures)
    return w.fixtures.get("start_step") * (fmath.ltr_sum(stake) / person_q.BEARING_PARTS)


def test_a_self_plea_is_opposed_by_its_accuser():
    """B28.34's row (5): a docketed party's `speak {subject: himself}` is opposed. With a case file, the accuser it names is seated and decides,
    on a party's stake against the pleader (`bearing`'s floor: his start is `-start_step x PARTY_STAKE`), and the presiding seat is not the one
    addressed; with a carried petition, the man who holds it; with no file, the presiding seat, now a PARTY who also decides (his start the
    floor's, not his ties' alone, where a speech on a matter that is no person still starts him on his ties); an accuser who is the pleader
    himself is passed over for the seat. Never nobody: every plea has a decider other than the pleader. The case file's accuser is preferred
    to its holder (`p_mid` holds the file `p_other` opened)."""
    w = _docketed(file_kind="case", holder="p_mid", accuser="p_other")
    room, card = _plea(w)
    assert set(room) == {"p_low", "p_other"} and card.decided_by == ("p_other",)
    assert (room["p_other"].side, room["p_other"].decides) == (None, True) and room["p_other"].start == _party_start(w, "p_other") < 0
    w = _docketed(file_kind="petition", holder="p_mid")
    room, card = _plea(w)
    assert card.decided_by == ("p_mid",) and room["p_mid"].start == _party_start(w, "p_mid") < 0
    w = _docketed()
    room, card = _plea(w)
    assert card.decided_by == ("p_high",) and room["p_high"].start == _party_start(w, "p_high") < 0
    # CONTROL: the presiding seat put to a speech on a matter that is no person stays the one addressed, no party, starting on his ties alone
    w = _docketed()
    w.persons["p_high"].stance = [("p_low", 5, 5)]
    inp, _ = S.proceeding_input(w, ["p_low"], verb="speak", subject=None, topic="m1", effort=0, row=A.abridged(ROWS["audience"]))
    assert next(p for p in inp.room if p.id == "p_high").start > 0
    room, card = _plea(_docketed(file_kind="case", holder="p_low", accuser="p_low"))
    assert card.decided_by == ("p_high",) and "p_low" not in card.decided_by


def test_an_arguers_skill_moves_his_bands_and_not_the_close_pool():
    """B28.34 owns `argue`'s pool: an argument is a full conversation, so the act's recorded `pool` is the close's, the ordinary bench's draw
    (`proceeding.close_record`: no speaker enters it), the same for every arguer; his `argue` rank enters his speeches (`case_pool`) and so each
    hearer's track. Two arguers differing only in that rank, on 40 paired keyed draws: one pool, and the skilled one carries more often."""
    def read(rank):
        outs = []
        for i in range(40):
            w = PR.tiny_world(DEFAULT_FIXTURES)
            w.persons["p_low"].capability = {"argue": rank}
            outs.append(_argue(w, i, "skill"))
        return {o["pool"] for o in outs if o["read"]}, sum(str(degree_of(o)) in CARRIED for o in outs)      # a yield decided the rest: no draw, no pool
    (pools0, carried0), (pools8, carried8) = read(0), read(8)
    assert len(pools0) == 1 and pools0 == pools8
    assert carried8 > carried0, (carried0, carried8)
