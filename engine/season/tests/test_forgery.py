"""FORGERY (workplan v19): a forgery is made for a use, costs a written piece, and is handed over in passing."""
from __future__ import annotations

import dataclasses

from .. import decision
from ..data.days import DRAFT, SMALL
from ..decision import options
from ..decision.choose import pack_scenes
from ..decision.budget import Allowance
from ..harness import probes as P
from ..queries import world_q
from ..data.matrix import WriteClass
from .. import epistemic
from ..loop import witness
from ..seam.wrappers import sigma
from ..loop.driver import mint_token
from ..queries.person_q import content_value, doubted, regard
from ..state.carriers import Act, Candidate, Claim, Event, Said, View
from ._forgery_use import give_a_use
from .test_vm_mat_d_paper import _plant_paper


def _written_by(monkeypatch, paper, writer):
    """A planted paper has no act behind it: `writer` is whose hand it is in."""
    real = world_q.issuer_of
    monkeypatch.setattr(world_q, "issuer_of", lambda w, rid: writer if rid == paper else real(w, rid))


def _packed(wrote):
    w = P.tiny_world()
    p = w.persons["p_low"]
    forge = Candidate("forge", "rec:x", {"subject": "rec:x", "to": "p_mid", "show": "p_high"})
    reach = world_q.reach_query(w, p, {})
    allow = Allowance(5, wrote=wrote, day=1, last=18, end=90, reach=reach, done=lambda *a: False)
    scenes = pack_scenes(p, [forge], allow, w.fixtures, lambda pid, verb, key: f"a_{verb}")
    return [a for s in scenes for a in s.acts], scenes


def test_a_forgery_spends_a_written_piece_and_is_slipped_to_the_person_it_is_for_without_a_meeting():
    acts, scenes = _packed(1)
    assert [(a.verb, a.form) for a in acts] == [("forge", DRAFT), ("give", SMALL)], acts
    assert acts[1].payload["subject"] == f"rec:{acts[0].id}" and acts[1].payload["to"] == "p_high"
    assert [s.days for s in scenes] == [0]
    assert sum(s.wrote for s in scenes) == 1 and not any(a.form == "met" for a in acts)


def test_with_no_written_piece_left_nobody_forges():
    assert _packed(0)[0] == []


def test_a_forger_who_hands_the_copy_over_is_not_offered_the_same_lie_again(monkeypatch):
    """Through a played season: the copy goes to another the day it is made, the maker still knows what they wrote, and the next offer on the same paper does not name the same person."""
    w = P.tiny_world()
    rid, content = _plant_paper(w, "dispensation", named="p_mid")
    _written_by(monkeypatch, rid, "p_other")
    give_a_use(w, "p_low", "p_high", "p_mid")
    p = w.persons["p_low"]
    p.ledger.append(Claim("c_paper", "p_low", rid, "content:dispensation", content_value(content), 0, "firsthand", 90, "own"))

    def offered():
        qs = world_q.questions_for(w, p)
        return {c.operands["said"].predicate for q in qs
                for c in decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "forge"}
    first = offered()
    assert first == {"plot.laid"}, "control: the lie is on offer before it is made"
    d = P.SeasonDriver(w)
    d.season(P.chooser(w, verbs=("forge",)), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    copies = [r for r in w.records if r != rid]
    assert copies and world_q.hold_force(w, copies[0]).subject != "p_low", "control: the copy was handed on"
    w.discard_caches()
    assert not first & offered()
    # and a copy that names its own maker is nothing they act on: neither its warrant nor its petition moves them once they know it for forged
    for kind, said, read in (("dispensation", (("terms", "p_mid"), ("to", ("p_low",)), ("warrant", True)), lambda: options.addressed_terms(p, "dispensation", w.tick)),
                             ("petition", (("terms", "p_mid"), ("to", ("p_low",))), lambda: world_q.petitions_held(w, p))):
        w.records[f"rec:{kind}"] = w.records[rid]
        p.ledger.append(Claim(f"c_{kind}", "p_low", f"rec:{kind}", f"content:{kind}", said, w.tick, "firsthand", 90, "own"))
        assert read() == ("p_mid",), (kind, "control: taken for genuine")
        p.ledger.append(Claim(f"f_{kind}", "p_low", f"rec:{kind}", "record.forged", True, w.tick, "firsthand", 90, "own", doer="p_low"))
        w.discard_caches()
        assert read() == (), kind
    w.records["rec:petition"] = dataclasses.replace(w.records[rid], id="rec:petition", kind="petition", subject_matter={"terms": "p_mid", "to": ("p_low",), "from": "p_mid"})
    assert world_q.petition_ignored_by(w, "rec:petition") is None, "they ignore no petition they know they wrote"


# ---- FORGERIES: a letter that misleads ----------------------------------------------------------

FORGER, READER, NAMED, WRITER = "p_low", "p_mid", "p_high", "p_other"


def _read_a_forgery(monkeypatch, sees):
    w = P.tiny_world()
    rid, content = _plant_paper(w, "dispensation", named="p_mid")
    _written_by(monkeypatch, rid, WRITER)
    give_a_use(w, FORGER, NAMED, READER)
    w.persons[FORGER].ledger.append(Claim("c_paper", FORGER, rid, "content:dispensation", content_value(content), 0, "firsthand", 90, "own"))
    monkeypatch.setattr(witness, "sees_the_forgery", lambda *a: sees)
    monkeypatch.setattr("engine.season.loop.effects_information.forge_quality_at", lambda d: 1)
    P.SeasonDriver(w).season(P.chooser(w, verbs=("forge",)), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    (paper,) = [r for r in w.records if r != rid]
    return w, paper


def test_a_forged_letter_is_believed_in_the_hand_it_copies_and_turns_its_reader(monkeypatch):
    w, paper = _read_a_forgery(monkeypatch, sees=False)
    reader, fx = w.persons[READER], w.fixtures
    told = [c for c in reader.ledger if (c.subject, c.predicate) == (NAMED, "plot.laid")]
    assert [(c.touched, c.chain) for c in told] == [(READER, (WRITER,))], "a bargain against him, on the word of whoever's hand it is in"
    assert regard(reader, NAMED, fx) < 0, "and he is turned from the one it names"
    assert not [c for c in w.persons[FORGER].ledger if c.predicate == "plot.laid"], "its maker learns nothing by it"


def test_a_letter_is_copied_in_its_writers_hand_and_never_for_its_writer(monkeypatch):
    """Whoever gave them the letter did not write it: the forger goes by the name it is signed with. So a copy may be shown to the one who gave it, and never to the one who signed it."""
    offered = {}
    for signed in (WRITER, READER):
        w = P.tiny_world()
        rid, _ = _plant_paper(w, "account", named=NAMED)
        give_a_use(w, FORGER, NAMED, READER, hand=READER if signed == WRITER else WRITER)
        p = w.persons[FORGER]
        word = Said("Hh", "stores:grain", 8, 90, chain=(signed,))
        p.ledger.append(Claim("c_paper", FORGER, rid, "content:account", content_value({"terms": NAMED, "said": word._asdict()}), 0, "firsthand", 90, "own"))
        offered[signed] = {c.operands["show"] for q in world_q.questions_for(w, p) for c in decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "forge"}
    assert offered == {WRITER: {READER}, READER: set()}


def test_a_reader_who_sees_through_it_believes_nothing_and_blames_whoever_brought_it(monkeypatch):
    w, paper = _read_a_forgery(monkeypatch, sees=True)
    reader, fx = w.persons[READER], w.fixtures
    assert not [c for c in reader.ledger if (c.subject, c.predicate) == (NAMED, "plot.laid")]
    assert paper in doubted(reader.ledger) and regard(reader, FORGER, fx) < 0


def _told_it_is_forged(w, paper, word, tag):
    """`WRITER` tells the reader `word`, through the real WITNESS."""
    act = Act(f"a_{tag}", WRITER, "tell", payload={"subject": word.subject, "to": READER, "said": word})
    w.acts.append(act)
    d = P.SeasonDriver(w)
    e = Event(f"ev_{tag}", "news.told", [], [act.id], w.tick, "Success", ())
    d.act_of[e.id] = act
    w.log.append(e)
    d.witness(mint_token(w, WriteClass.INTERIOR), [e])


def test_who_learns_a_paper_is_forged_gives_up_what_it_told_them_and_blames_who_gave_it(monkeypatch):
    """The belief lands one day and the forging is learnt another; it does not come back by word of mouth, nor by reading the paper again."""
    w, paper = _read_a_forgery(monkeypatch, sees=False)
    reader, fx = w.persons[READER], w.fixtures

    def believed():
        return [c for c in reader.ledger if (c.subject, c.predicate) == (NAMED, "plot.laid")]
    (belief,) = believed()
    before = regard(reader, FORGER, fx)
    _told_it_is_forged(w, paper, Said(paper, "record.forged", True, 90), "out")
    assert paper in doubted(reader.ledger) and not believed()
    assert regard(reader, FORGER, fx) < before, "whoever put it in his hands is blamed"
    _told_it_is_forged(w, paper, Said(NAMED, "plot.laid", True, 90, (WRITER, READER), None, READER, belief.as_of), "back")
    assert not believed(), "what came of the paper does not come back from somebody he told"
    _told_it_is_forged(w, paper, Said(NAMED, "plot.laid", True, 90, ("p_low",), None, READER, belief.as_of), "else")
    assert believed(), "control: the same word of another's is heard"


def test_better_work_is_harder_to_see_through_and_nobody_is_certain(monkeypatch):
    w, paper = _read_a_forgery(monkeypatch, sees=False)
    word = Said(NAMED, "plot.laid", True, 90, (WRITER,), None, READER)

    def seen(q):
        w.records[paper].forgery_quality = q
        out = 0
        for n in range(300):
            w.tick = 100 + n          # the roll is keyed by the season
            out += sigma.sees_the_forgery(w, READER, paper, word)
        return out
    plain, fine = seen(0), seen(2)
    assert 0 < plain < 300 and fine < plain



def test_no_word_goes_to_the_head_of_a_house_of_a_secret_done_to_one_of_theirs(monkeypatch):
    """A house's head hears of a wound done to one of theirs by another house, and not of a forged paper or a secret bargain, which must be found out."""
    w = P.tiny_world()
    monkeypatch.setattr(world_q, "house_then", lambda w, x, at: {FORGER: "fac_a", READER: "fac_b"}.get(x))
    monkeypatch.setattr(world_q, "head", lambda w, f: {"fac_b": "p_high"}.get(f))
    monkeypatch.setattr(epistemic, "causing_act", lambda w, e: Act("a", FORGER, "forge", payload={"subject": READER, "show": READER, "to": NAMED}))

    def told(kind):
        return epistemic._heads_hurt(w, Event("e", kind, [], ["a"], 0, "Success", ()), set())
    assert told("body.changed") == {"p_high"}, "control"
    assert told("plot.laid") == told("record.forged") == set()
