"""B12c.19 -- `found` AND `build` FORM ONLY ON THEIR OWN WORKS (`14_VERBS_MATERIAL_C` §3 (a)(i), (b), the class; §4 step 2).

A `found` or `build` Candidate is formed only on a works its actor holds that is not yet made, and whose `plan` is a member of the roster the verb maps to
(`rosters.yaml: works_verbs`: `found` -> `rung_kinds`, `build` -> `site_kinds`). The first function is the reading itself (U3 §6.2's rule: the probe is not kept;
its reading is a test). This is the batch's gate file for `14_VERBS_MATERIAL_C`: later items of B12c (the standing question, the draw, `work`) add their tests here.
"""

from __future__ import annotations

from collections import Counter

import pytest

from ..boot.realm import build_realm
from ..data.rosters import RUNG_KINDS, SITE_KINDS
from ..decision import choose as _choose
from ..harness.populated import run as _run
from ..queries import world_q
from ..queries.world_q import works_target

_VERBS = ("found", "build")
_FAMILY = {"found": RUNG_KINDS, "build": SITE_KINDS}
_MADE = frozenset(("rung.founded", "site.built", "found.refused", "build.refused", "found.failed", "build.failed"))


def _reading(seed: int, seasons: int, monkeypatch) -> tuple:
    """`(subject-class counts of `found`/`build` Candidates, `(verb, plan)` counts of those on a works, executed kinds)` over `seasons` seasons of the realm at `seed`. A
    Candidate's subject class is the World's collection of its subject, a Record's with its kind (`Record:works`, `Record:text`): read at the moment `opening_set` forms it."""
    w = build_realm(seed)
    classes: Counter = Counter()
    plans: Counter = Counter()
    real = _choose.opening_set

    def spy(p, v, q, fx):
        out = real(p, v, q, fx)
        for c in out:
            if c.verb in _VERBS:
                rec = w.records.get(c.subject)
                classes[(c.verb, f"{w.class_of(c.subject)}:{rec.kind}" if rec is not None else w.class_of(c.subject))] += 1
                if rec is not None and works_target(rec.kind, rec.subject_matter)[0] is not None:
                    plans[(c.verb, works_target(rec.kind, rec.subject_matter)[0])] += 1
        return out
    monkeypatch.setattr(_choose, "opening_set", spy)
    _run(seasons, seed, w=w)
    monkeypatch.setattr(_choose, "opening_set", real)
    return classes, plans, Counter(e.kind for e in w.log if e.kind in _MADE)


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_found_and_build_form_only_on_their_own_works(seed, monkeypatch):
    """THE READING (two seasons, A-114): per seed, the subject-class counts of `found`/`build` Candidates read `Record:works` alone, and each row's Candidates are on a
    works that plans its own family (`found`: a `rung_kinds` member; `build`: a `site_kinds` member). Before the edit: formations on texts as well, and on works of the other
    verb's family (seeds 0-2: 14-21 text Candidates a verb, 20 on works). FALSIFIER: a `found` formed on a works that plans a Site kind (and a `build` on a Rung kind)."""
    classes, plans, _executed = _reading(seed, 2, monkeypatch)
    assert {k for (_v, k) in classes} == {"Record:works"}, dict(classes)      # `==`: the works ARE formed on (the reading is not vacuous)
    assert {v for (v, _k) in classes} == set(_VERBS), dict(classes)
    assert not [(v, pl) for (v, pl) in plans if pl not in _FAMILY[v]], dict(plans)


@pytest.mark.flat_fold          # the hand-built fold asks the verbs' fold, not the task draw (`test_works_founding.py`'s mark): the draw is B12c.21's
def test_a_found_never_forms_on_a_site_plan():
    """THE FALSIFIER, HAND-BUILT (the maker's real `create_record`, WITNESS's content deposit, `questions_for`, `opening_set`, `pack_scenes`, the fold): a hearth works and a dwelling works are
    held by one maker. His question carries both as `Record` with the plan on `Question.works`; `found` forms on the hearth works alone and `build` on the dwelling works alone -- never a `found` on
    the Site plan, never a `build` on the Rung plan, and neither on a `text` he holds. THE CONTROL, `not yet made`: once the hearth is founded its works is no longer carried and `found`
    forms on nothing."""
    from .test_works_founding import ABSENT, _fold, _formed_on, _kinds, _maker_declares_two_works
    w, d = _maker_declares_two_works(world_q.WORKS_KIND)
    p = w.persons[ABSENT]
    head = world_q.questions_for(w, p)[0]
    assert dict(head.works) == {"wh": "hearth", "wd": "dwelling"}, head.works
    assert {("wh", "Record"), ("wd", "Record")} <= set(head.classes)
    acts = _formed_on(w, ABSENT, "wh", ("found", "build"), q=head)
    assert sorted((a.payload["subject"], a.verb) for a in acts) == [("wd", "build"), ("wh", "found")], acts
    assert [_kinds(_fold(w, d, a)) for a in sorted(acts, key=lambda a: a.verb)] == [["site.built"], ["rung.founded"]]
    again = world_q.questions_for(w, p)[0]
    assert dict(again.works) == {} and not _formed_on(w, ABSENT, "wh", ("found", "build"), q=again), again.works
    w, d = _maker_declares_two_works("text")
    text_head = world_q.questions_for(w, w.persons[ABSENT])[0]
    assert text_head.works == () and not _formed_on(w, ABSENT, "wh", ("found", "build"), q=text_head)


def test_control_planned_works_empty_forms_no_found_or_build(monkeypatch):
    """THE CONTROL (`venues.yaml: planned_works: []`, `test_in45_planned_works._build`'s arm): with no works in the realm no person holds one, so no `found` or `build` Candidate forms on
    any Record -- the formations of the shipped realm are the works', and nothing else's."""
    from ..boot import realm as boot_realm
    real = boot_realm._load
    monkeypatch.setattr(boot_realm, "_load", lambda rel: {**real(rel), "planned_works": []} if rel == boot_realm.VENUES else real(rel))
    classes, plans, executed = _reading(0, 2, monkeypatch)
    assert not classes and not plans and not executed, (dict(classes), dict(executed))


def test_a_master_of_an_unmade_works_holds_a_standing_question():
    """B12c.20 (`14_VERBS_MATERIAL_C` §3 (a)(ii)), HAND-BUILT (the maker's real `create_record`, WITNESS's content deposit, `questions_for`): a maker who holds a hearth works and a dwelling works holds one
    `claim_landed` question per works, `q:works:{rid}`, the works its one plain referent and `about` his OWN content claim on it. THE CONTROL: the same two Records declared `text` raise no such question
    (a text is no works), and a works whose made thing now stands raises none (`works_unmade` no longer names it)."""
    from .test_works_founding import ABSENT, _maker_declares_two_works
    w, _d = _maker_declares_two_works(world_q.WORKS_KIND)
    p = w.persons[ABSENT]
    by_id = {q.id: q for q in world_q.questions_for(w, p)}
    for rid in ("wh", "wd"):
        q = by_id[f"q:works:{rid}"]
        own = [c for c in p.ledger if c.subject == rid and c.predicate == f"content:{world_q.WORKS_KIND}"]
        assert (q.source, q.referents, len(own)) == ("claim_landed", (rid,), 1) and q.about == own[0].id, (q, own)
    assert not [i for i in by_id if i.startswith("q:need:w")], sorted(by_id)           # a claim-holding master has no `need` form
    w.rungs["hearth:wh"] = next(iter(w.rungs.values()))                                  # the hearth stands: the works is made
    assert "q:works:wh" not in {q.id for q in world_q.questions_for(w, p)} and "q:works:wd" in {q.id for q in world_q.questions_for(w, p)}
    w, _d = _maker_declares_two_works("text")
    assert not [q.id for q in world_q.questions_for(w, w.persons[ABSENT]) if q.id.startswith("q:works:")]


def test_an_authored_works_with_no_claim_gets_the_need_form():
    """B12c.20: THE REALM'S AUTHORED MASTERS (`p_npc_020`'s hearth, `p_npc_009`'s dwelling: minted with no Event, so no content claim in any ledger) are asked `q:need:{rid}`, `need`-sourced, the works the
    one plain referent and `about` itself, and no `q:works:` question. FALSIFIER: a `q:works:` question for a works whose master holds no content claim of it (its `about` would name no claim)."""
    w = build_realm(0)
    got = {}
    for pid in ("p_npc_020", "p_npc_009"):
        p = w.persons[pid]
        works = world_q.works_unmade(w, p)
        assert len(works) == 1, (pid, works)
        rid = works[0][0]
        assert not [c for c in p.ledger if c.subject == rid and c.predicate.startswith("content:")]      # the premise: no claim of it
        qs = {q.id: q for q in world_q.questions_for(w, p)}
        assert not [i for i in qs if i.startswith("q:works:")], sorted(qs)
        q = qs[f"q:need:{rid}"]
        got[pid] = (q.source, q.referents, q.about)
        assert got[pid] == ("need", (rid,), rid), got
    assert len(got) == 2
