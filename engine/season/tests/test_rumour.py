"""B11.09 (`08_FI_02` edits 2-4, `U5c_FI_residue.md` §6) -- THE TELLING'S SLANTS: `unshared` AND `unshared_first`.

`rosters.yaml: said_slants` carries two arms beside `newest` and `valence`. `unshared` never passes on the transport's own kinds (the predicates a
`tell` or a `lie` row emits); `unshared_first` is `unshared` that then picks within the first non-empty tier of `told, inferred, deed, quantity,
other` (`queries/person_q.py::said_of`). The realm tests read the shipped fixtures plus the two arms the item names (`said_slant: unshared_first`,
`telling_hearers: seen_since_move`) against the control (`newest`, `known`), two seeds, one short season (`STRETCHES`), each (seed, arm) built and played once.

⚠ `test_two_hop_chains_at_two_of_three_seeds` READS RED AT THE B11 CLOSE ({0: 0, 1: 0, 2: 0}), and is the item's FALSIFIER reported, not tuned. The edits it
waited on (`16_PESSIMIST_FI_A` edits 1-3) landed as B11.51 to B11.53 and it still reads 0: B11.85 (the position that was to move it) was not made, its gate not
reading; B98 takes it with `notice_arm`. H-950 carries it (B25.19 was built past the stop this reading is; the test named above is not in this file, `reading` is).
"""
from __future__ import annotations

import functools
from collections import Counter

from ..boot.realm import build_realm
from ..data.days import FIRST_DAY, stretch_days
from ..data.fixtures import DEFAULT_FIXTURES
from ..epistemic import SEEN_PREDICATE
from ..harness import populated
from ..queries.person_q import said_of
from ..state.carriers import Claim

SEEDS = (0, 1)
STRETCHES = 2       # of the shipped 5 (`season_laps`), one season: what is told in the first is there to be told on in the second. READ at seed 0: 23 tellings of 56 landed and 1 refused on the arm, 41 of 117 and 64 on the control
_SHORT = DEFAULT_FIXTURES.sweep("season_laps", STRETCHES)
ARM = _SHORT.sweep("said_slant", "unshared_first").sweep("telling_hearers", "seen_since_move")
CONTROL = _SHORT.sweep("telling_hearers", "known")     # B49.04 ships `seen_since_move`: the control is the arm it replaced


@functools.lru_cache(maxsize=None)
def reading(seed: int, arm: bool) -> dict:
    """`{"told": claims held with a chain, "unheard": tellings that deposited nothing because
    everyone they were told to died in the stretch they were told in, "news_told", "news_untold", "refused": event counts}`
    for the realm at `seed` after one season, under the two new arms (`arm`) or the control."""
    w = build_realm(seed, fixtures=ARM if arm else CONTROL)
    populated.run(1, seed, w=w)
    held = [c for p in w.persons.values() for c in p.ledger]
    kinds = [e.kind for e in w.log]
    # the told claims each `news.told` EVENT deposited (a `claim.deposited` Event caused by it), not the ones a ledger still holds at the end: the cap evicts a told claim
    # and the end-state count then reads a telling that landed as one that did not (B11 merge with main: 18 held of 19 told, every one of the 19 deposited)
    caused = Counter(c for e in w.log if e.kind == "claim.deposited" for c in e.causes)
    told_events = [e for e in w.log if e.kind == "news.told"]
    # WITNESS deposits at a stretch's end, so who dies in the stretch he was told something in (told and killed on one day) holds nothing of it. The one told is `with:<teller>` on the Event
    stretches = [stretch_days(w.fixtures, n) for n in range(int(w.fixtures.get("season_laps")))]

    def stretch(e):
        return e.emitted_at, next(n for n, (first, last) in enumerate(stretches) if first <= (e.day or FIRST_DAY) <= last)
    died = {(c.subject, stretch(e)) for e in w.log if e.kind == "person.died" for c in e.changes}

    def unheard(e) -> bool:
        listeners = {o.subject for o in e.observed if str(o.predicate).startswith("with:")}
        return not caused[e.id] and bool(listeners) and all((pid, stretch(e)) in died for pid in listeners)
    return {"told": sum(1 for c in held if c.chain),
            "told_landed": sum(1 for e in told_events if caused[e.id] >= 1), "unheard": sum(1 for e in told_events if unheard(e)),
            "news_told": kinds.count("news.told"), "news_untold": kinds.count("news.untold"), "refused": kinds.count("tell.refused")}




def test_told_claims_per_news_told_at_least_one():
    checked = 0
    for s in SEEDS:
        r = reading(s, True)
        heard = r["news_told"] - r["unheard"]       # all but what was told to somebody who died before it could be his
        if heard:
            checked += 1
            assert r["told_landed"] == heard, (s, r)       # every such telling deposited at least one told claim
    assert checked >= 1


def test_fewer_tellings_are_refused():
    """In each world. It was refused PER ADMITTED telling, over worlds 0 and 1 together: over worlds 0 to 5 that ratio rises (0.22 to 0.34), since far fewer are told at all, so it was those two worlds' luck."""
    read = {s: (reading(s, False), reading(s, True)) for s in SEEDS}
    assert all(arms["news_told"] + arms["news_untold"] > 0 for _, arms in read.values()), "nobody told anybody anything: the claim observes nothing"
    refused = {s: (control["refused"], arms["refused"]) for s, (control, arms) in read.items()}
    assert all(control > arms for control, arms in refused.values()), refused


def test_unshared_never_passes_on_a_transport_kind():
    """A hand-built ledger: the teller's newest claim about HH is the `news.told` the transport deposits, and an older deed. `newest` would retell
    the transport kind; both new arms drop it and pass on the deed. The kinds dropped are every kind a `tell` or `lie` row emits (derived)."""
    from ..data.verbs import DEED_KINDS, VERB_TABLE
    transport = {k for v in ("tell", "lie") for k in (*VERB_TABLE[v].emits, *VERB_TABLE[v].emits_on_refusal)}
    assert "news.told" in transport

    def claim(n, predicate, when, **kw):
        return Claim(f"c{n}", "T", "HH", predicate, kw.pop("value", True), when, kw.pop("source", "firsthand"), 100, "own", 0, **kw)
    deed = sorted(DEED_KINDS - transport)[0]
    ledger = [claim(1, deed, 1), claim(2, "news.told", 5)]
    assert said_of(ledger, "HH", DEFAULT_FIXTURES).predicate == "news.told"          # the control retells the transport
    checked = 0
    for arm in ("unshared", "unshared_first"):
        said = said_of(ledger, "HH", DEFAULT_FIXTURES.sweep("said_slant", arm))
        assert said is not None and said.predicate == deed and said.predicate not in transport, (arm, said)
        checked += 1
    # only transport and sighting: the transport is dropped, the `seen` is the last resort
    seen = claim(3, SEEN_PREDICATE, 6, value=("HH", "somewhere"))
    only = said_of([claim(2, "news.told", 5), seen], "HH", DEFAULT_FIXTURES.sweep("said_slant", "unshared"))
    assert only is not None and only.predicate == SEEN_PREDICATE
    assert said_of([claim(2, "news.told", 5)], "HH", DEFAULT_FIXTURES.sweep("said_slant", "unshared_first")) is None
    assert checked == 2
    # the tiers: what he was told (a chain) outranks a newer deed at `unshared_first` only; `unshared` takes the newest
    told_old = claim(4, "some.reading", 2, chain=("W",))
    newer = claim(5, deed, 4)
    assert said_of([told_old, newer], "HH", DEFAULT_FIXTURES.sweep("said_slant", "unshared_first")).predicate == "some.reading"
    assert said_of([told_old, newer], "HH", DEFAULT_FIXTURES.sweep("said_slant", "unshared")).predicate == deed


# ---- B11.10 (`08_FI_02` edits 7-8): WHAT IS TOLD AND WHETHER IT IS CONFIDED ARE THE TELLER'S CHOICES -----------------------------------------
CHOICES = _SHORT.sweep("said_choices", 3)


def _best_said(w, p, subject):
    """`(what `p` would pass on about `subject`, whether that is not the claim his slant ranks first)` to the first person he could tell it to: the best-scored
    `tell` Candidate (not in confidence), by the chooser's own score; `None` where he has nothing to say."""
    from ..decision.choose import deliberation_memo, score_terms, score_total
    from ..decision.options import opening_set
    from ..state.carriers import Question, View
    q = Question("q_b11_10", "claim_landed", (subject,), "")
    cands = [c for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures)
             if c.verb == "tell" and c.subject == subject and not c.operands.get("in_confidence")]
    if not cands:
        return None
    to = cands[0].operands["to"]
    memo = deliberation_memo(p, w.fixtures)
    best = max((c for c in cands if c.operands["to"] == to), key=lambda c: score_total(score_terms(p, c, w.fixtures, memo, None, q)))
    return best.operands["said"], "said_rank" in best.operands and best.operands["said_rank"] > 0


def test_two_persons_with_the_same_claims_tell_different_claims():
    """At `said_choices` 3, one season, the seeds in turn until one shows it: persons who hold the same claims about one subject, and differ in what they pursue, do not all tell the
    same claim -- the claim is ranked by `deed_valence` under each teller's own pursuits (`decision/choose.py::choice_lean`)."""
    checked = differing = 0
    for seed in SEEDS:
        w = build_realm(seed, fixtures=CHOICES)
        populated.run(1, seed, w=w)
        held: dict = {}
        for p in w.persons.values():
            about: dict = {}
            for c in p.ledger:
                about.setdefault(c.subject, set()).add((c.predicate, c.value, c.chain))
            for subject, claims in about.items():
                if subject != p.id and len({k[0] for k in claims}) >= 2:
                    held.setdefault((subject, frozenset(claims)), []).append(p)
        for (subject, _), group in held.items():
            if len(group) < 2:
                continue
            got = [_best_said(w, p, subject) for p in group]
            got = [g for g in got if g is not None]
            if len(got) >= 2:
                checked += 1
                # different claims, and at least one is a pick the teller's pursuits made over his slant's first (a claim of lower rank): ranking by valence, not by order
                differing += len({(s.predicate, s.value, s.chain) for s, _ in got}) > 1 and any(moved for _, moved in got)
        if differing:
            break
    print("SAME CLAIMS", checked, differing)
    assert checked >= 1
    assert differing >= 1, (checked, differing)


def test_in_confidence_on_the_act_decides_the_circle():
    """`loop/witness.py::_circle_of` reads the telling's own `in_confidence` where it drew on `telling_privacy` (`08_FI_02` edit 8): True makes the circle at the
    control share 0, False makes none at share 1.0 and takes no draw, and a telling that carries none is the share's as before. The break path itself
    (`confidence.broken` on a retelling outside the circle, the privacy arm) is `test_told_by_channel.py`'s `test_g6_*`."""
    from ..harness import probes as P
    from ..loop.witness import _circle_of
    from ..state.carriers import Act
    w = P.tiny_world()

    def circle(rate, **own):
        act = Act("a_b11_10", "p_low", "tell", payload={"subject": "Hh", "to": "p_mid", **own})
        return _circle_of(w, act, rate)
    checked = 0
    for rate, own, want in ((0.0, {"in_confidence": True}, ("p_low", "p_mid")), (1.0, {"in_confidence": False}, None),
                            (1.0, {}, ("p_low", "p_mid")), (0.0, {}, None)):
        assert circle(rate, **own) == want, (rate, own)
        checked += 1
    assert checked == 4
