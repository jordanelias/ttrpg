"""v12 B26.14 (`14_VERBS_PHYSICAL_C` C1): `examine` FORMS WHERE THE PERSON STANDS.

`queries/world_q.py::sites_here` stamps the Sites at his own rung as `Site` on a question he already has, so `examine` (a Site inquiry) forms on the place he stands in; the
trail the executed look uncovers (`site.damaged`, `covert_kinds`) is `test_deed_trail_at_place.py`'s."""
from __future__ import annotations

from ..decision.options import opening_set
from ..queries import world_q
from ..state.carriers import View
from .test_fi03_trail import INVESTIGATOR, sabotaged_site

import pytest

pytestmark = [pytest.mark.flat_fold,
              pytest.mark.notice_off]      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits


def _examines(w):
    p = w.persons[INVESTIGATOR]
    view = View(p.id, [], w.fixtures.get("view_k"))
    return [c.subject for q in world_q.questions_for(w, p) for c in opening_set(p, view, q, w.fixtures) if c.verb == "examine"]


def test_examine_forms_on_the_site_where_he_stands(monkeypatch):
    """After a sabotage at `D` the investigator stands at `D`, where `site_x` lies: through the real formation `examine` forms on it, and the Site sits among `sites_here`. CONTROLS: with
    `sites_here` emptied he forms no `examine`; a man standing elsewhere (the saboteur's rung after he moves away) is stamped no Site."""
    w, _ = sabotaged_site()
    assert world_q.sites_here(w, w.persons[INVESTIGATOR]) == ("site_x",)
    assert "site_x" in _examines(w)
    monkeypatch.setattr(world_q, "sites_here", lambda w, p, homes=None: ())
    assert _examines(w) == [], "control: the term is what forms it"
    monkeypatch.undo()
    other = next(pid for pid, q in w.persons.items() if world_q.place_of(w, pid) != "D")
    assert world_q.sites_here(w, w.persons[other]) == (), "control: another rung, no Site"


# ---------------------------------------------------------------------------------------------------------------------------------------------------
# v12 B26.15 (`14_VERBS_PHYSICAL_C` C2): `surveil` FORMS ON THE PLACE HE STANDS IN, AND A WATCH THAT FINDS ADMITS THE WATCHER, BY A DRAW, TO WHAT HAPPENS THERE.
# THE WORLD: `tiny_world`; the watcher (`p_high`) stands in the settlement `S`, a bystander is placed beside him, and the giver (`p_low`) and the receiver (`p_mid`)
# stand in the hearth `Hh` under `S` -- so presence (`co_located`) never admits the watcher to the gift. Each act is folded at a named band through the real `_fold`
# and witnessed through `SeasonDriver.witness` (`scenarios.hand_over`'s shape, with the band a parameter and the act recorded as `resolve` records it).
# ---------------------------------------------------------------------------------------------------------------------------------------------------
from ..boot.realm import place_person
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import Step, WriteClass
from ..decision import options as O
from ..harness import probes as P
from ..harness.flat_fold import flat_fold
from ..harness.scenarios import hear
from ..loop.driver import SeasonDriver, mint_token
from ..seam import Resolution
from ..state.carriers import Act, Record, Tenure, Underway

WATCHER, GIVER, TAKER, BY = "p_high", "p_low", "p_mid", "p_by"
EVERY_BAND_ONE = {"Overwhelming": 1.0, "Success": 1.0, "Partial": 1.0}     # the control: the band alone admits


def _fold(w, d, act, band):
    w.step = Step.RESOLVE
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(band, {}))
    w.log.extend(out)
    d.act_of.update({e.id: act for e in out})
    if act.verb == "surveil":            # as `resolve` holds him to it (v17 M.D8); the fold alone is called here
        w.persons[act.actor].under_way = Underway(act, "S", "S", (w.tick, 0), (w.tick, 90))
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _watched_gift(band, rates=EVERY_BAND_ONE, seed=1):
    """Lap 1: the watcher's `surveil` of `S` folded at `band` (`None`: no watch). Lap 2, the same season: the giver hands a paper to the receiver in `Hh`."""
    w = flat_fold(P.tiny_world(DEFAULT_FIXTURES.sweep("surveil_watch_rate", rates)))
    w.world_seed = seed
    place_person(w, BY, "a bystander", "S")
    d = SeasonDriver(w)
    watch = _fold(w, d, Act(id="watch", actor=WATCHER, verb="surveil", payload={"subject": "S"}), band) if band else []
    w.records["rec_g"] = Record("rec_g", "Hh", "text")
    w.add_tenure(Tenure("t_hold_g", GIVER, "rec_g", "hold", since=0))
    (gift,) = _fold(w, d, Act(id="gift", actor=GIVER, verb="give", payload={"subject": "rec_g", "to": TAKER}), "Success")
    return w, watch, gift


def _of(w, pid, eid_kind):
    return [c for c in w.persons[pid].ledger if c.predicate == eid_kind]


def test_surveil_forms_only_on_the_rung_he_stands_in(monkeypatch):
    """A man in `S` who has heard of `Hh` and `D` is offered `surveil` on `S` alone, through the real formation (`place_here`'s `Vantage` stamp), and no `move` or `convene` forms on the rung he stands in (close finding: the stamp was `Rung`, which both declare).
    CONTROL: with the stamp emptied, not `S`."""
    w = flat_fold(P.tiny_world())
    hear(w, WATCHER, "Hh")
    hear(w, WATCHER, "D")
    p = w.persons[WATCHER]
    view = View(p.id, [], w.fixtures.get("view_k"))

    def surveils():
        return sorted({c.subject for q in world_q.questions_for(w, p) for c in opening_set(p, view, q, w.fixtures) if c.verb == "surveil"})
    assert surveils() == ["S"]
    own = world_q.place_of(w, WATCHER)
    assert own == "S", own
    formed = {(c.verb, c.subject) for q in world_q.questions_for(w, p) for c in opening_set(p, view, q, w.fixtures)}
    assert not {("move", own), ("convene", own)} & formed, formed
    monkeypatch.setattr(world_q, "place_here", lambda w, p, homes=None: ())
    assert surveils() == [], "control: the stamp is what forms it"


def test_a_watch_admits_the_watcher_to_the_deed_under_the_place():
    """At Success the watcher, whom presence does not admit, holds the gift anchored on the giver, firsthand, and sees the giver's hand; at Partial he holds the gift
    and not the hand (no claim on the giver; his `seen` names no one). CONTROL: with no watch he holds nothing of the gift, so the deposit is the watch's."""
    w, (made,), gift = _watched_gift("Success")
    assert made.kind == "finding.made" and made.degree == "Success"
    assert [(c.subject, c.source) for c in _of(w, WATCHER, gift.kind) if c.subject == GIVER] == [(GIVER, "firsthand")]
    assert any(c.value.who == GIVER for c in _of(w, WATCHER, "seen") if c.subject == TAKER)
    w, _, gift = _watched_gift("Partial")
    held = _of(w, WATCHER, gift.kind)
    assert held and GIVER not in {c.subject for c in held}, "Partial: the deed and not the hand"
    assert all(c.value.who is None for c in _of(w, WATCHER, "seen") if c.subject == TAKER)
    w, _, gift = _watched_gift(None)
    assert _of(w, WATCHER, gift.kind) == [], "control: without the watch he holds nothing of the gift"


def test_a_failed_watch_is_seen_by_those_present():
    """At Failure the watcher learns nothing of the gift, and the bystander beside him holds `watcher.seen`, whose `seen` names the watcher (`watcher.seen`,
    the Exposure half). CONTROL: a watch at Success makes no such deposit."""
    w, watch, gift = _watched_gift("Failure")
    assert {e.kind for e in watch} == {"finding.none", "watcher.seen"}
    assert _of(w, WATCHER, gift.kind) == []
    seen_ev = next(e for e in watch if e.kind == "watcher.seen")
    assert {c.subject for c in _of(w, BY, "watcher.seen")} == {WATCHER}, "it is the watcher's deed, and not that of whoever he watched"
    assert any(c.value.who == WATCHER for c in _of(w, BY, "seen") if c.when == seen_ev.emitted_at)
    w, _, _ = _watched_gift("Success")
    assert _of(w, BY, "watcher.seen") == [], "control: a watch that finds is not seen"


def test_the_draw_not_the_band_admits():
    """At the shipped rates a Success watch admits the watcher to the gift at some world seeds and not at others (a share, not a lock), the admitting seeds pinned
    (the key is `(event id, "surveil.watch:<watcher>")` at the seed and tick; `04` PART D 35: a new draw moves no other). CONTROL: at 1.0 every seed admits him."""
    def admitted(rates):
        out = []
        for s in range(12):
            w, _, gift = _watched_gift("Success", rates, s)
            if any(c.subject == GIVER for c in _of(w, WATCHER, gift.kind)):
                out.append(s)
        return out
    shipped = admitted(DEFAULT_FIXTURES.get("surveil_watch_rate"))
    assert 0 < len(shipped) < 12, shipped
    assert shipped == PINNED_ADMITTED, shipped
    assert admitted(EVERY_BAND_ONE) == list(range(12)), "control: at rate 1.0 the band alone admits"


#: The world seeds (of 0..11) at which the shipped Success rate (0.5) admits the watcher to the gift, read at B26.15. A change to the key or the stream moves it.
PINNED_ADMITTED = [2, 3, 5, 6, 9]


def test_a_partial_watch_loses_no_hand_another_channel_shows():
    """R04.c7: the hand is withheld only where NO admitting channel shows it (`epistemic.shown_terms`). The watcher, holding a Partial watch over the gift's place (the
    credited channel: `surveil` ranks above `witness_key`), is also the giver's knot partner, which shows the hand: his `seen` names the giver and the claim anchored on the
    giver is kept. CONTROL: the same Partial watch with no knot withholds both (`test_a_watch_admits_the_watcher_to_the_deed_under_the_place`)."""
    w = flat_fold(P.tiny_world(DEFAULT_FIXTURES.sweep("surveil_watch_rate", EVERY_BAND_ONE)))
    w.world_seed = 1
    place_person(w, BY, "a bystander", "S")
    w.add_tenure(Tenure("t_knot_wg", WATCHER, GIVER, "knot", since=0))
    d = SeasonDriver(w)
    _fold(w, d, Act(id="watch", actor=WATCHER, verb="surveil", payload={"subject": "S"}), "Partial")
    w.records["rec_g"] = Record("rec_g", "Hh", "text")
    w.add_tenure(Tenure("t_hold_g", GIVER, "rec_g", "hold", since=0))
    (gift,) = _fold(w, d, Act(id="gift", actor=GIVER, verb="give", payload={"subject": "rec_g", "to": TAKER}), "Success")
    assert world_q.place_of(w, WATCHER) != world_q.place_of(w, GIVER), "presence must not be what shows the hand"
    assert GIVER in {c.subject for c in _of(w, WATCHER, gift.kind)}, "the knot shows the hand: the anchor claim is kept"
    assert any(c.value.who == GIVER for c in _of(w, WATCHER, "seen")), "his `seen` of the gift names the giver"
