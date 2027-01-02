"""`decision/` -- the `questions` member of `04_CODE_ARCHITECTURE.md` §A.2 (the `decision/` row).

`assemble` builds the season's `Question[]` for one person, `aggregate_questions` folds several
into the one the `QUESTION_AGGREGATION` rule selects, and `view_ids` bounds what a `View` may
carry. See `__init__.py` for why the package exists.

AX-2 binds every file under `decision/`: no `World`, as an import, a name, an attribute or a
string. Enforced BY PATH over this directory -- `04 §E.1` -- by
`tests/valoria`'s sibling in `engine/season/tests/test_season_shape.py`.
"""

from __future__ import annotations

from typing import Any
from ..data.rosters import QUESTION_AGGREGATION, VIEW_BUILDER_RULES, require_member
from ..gaps import InstrumentDefect
from ..state.carriers import Person, Question, View, fade_of
from ..state.ledgers import present_confidence


def assemble(p: Person, question: Any, k: int, rule: str = "recent",
             questions: tuple = (), odds: Any = None, strands: tuple = (), calendar: tuple = (),
             head_seats: tuple = (), strand_facts: tuple = ()) -> View:
    # ⚠ `question is None` MEANS THIS PERSON HAS NO QUESTION THIS SEASON, an ordinary state (a
    # quiet season, nothing due, no standing commit) and not a hole: `questions_for()` produces
    # `q` from four sources. Such a person forms no candidates and does nothing, which is correct.
    # A WRONG TYPE STILL RAISES, below: silently accepting one would let a caller's leftover
    # string sit where a Question belongs and read as "no question", which is how a discharged
    # hole comes back as a silent no-op.
    if question is not None and not isinstance(question, Question):
        # `InstrumentDefect`, not `Forbidden`: a caller passing the wrong TYPE is a bug in the
        # caller, not a hole in #353, and filing it as a GAP would put it in the column that
        # measures the design. Same lesson as `_TenureView`.
        raise InstrumentDefect(
            f"assemble() was given a {type(question).__name__}, not a Question. Pass a "
            "Question from questions_for(), or None for a person with no question this "
            "season. §F1's `q` has a producer now (`H-04`); accepting any object here would "
            "make a stale injected fixture indistinguishable from an absent question.")
    # CP-T02-07: `questions` is the person's SEPARATE list, in `attention_key` order, carried beside the
    # one `question` (which the aggregation rule picked or merged). Nothing in `decision/` reads it, so
    # what `auto` proposes is unchanged; it is for the seated person's callback to build a View on any one.
    for q in questions:
        if not isinstance(q, Question):
            raise InstrumentDefect(
                f"assemble() was given a {type(q).__name__} in `questions`, not a Question")
    # CR-17: `odds` is the believed-odds query the loop hands the person (`View.odds`); `None` is none.
    # B38.74: `strands`, `calendar` and `head_seats` are what the loop hands down for the surfaces (`View`'s own comment); `()` is none. B38.75: and `strand_facts`.
    return View(p.id, view_ids(p, question, k, rule), k, question, questions, odds, strands, calendar, head_seats, strand_facts=strand_facts)


def aggregate_questions(qs: list, rule: str):
    """`H-54`: how many of a person's questions reach `assemble` in one season.

    #353 says NOTHING about this. `first` answers `qs[0]`, as a declared, swept default; `all` and
    `one_per_source` are the alternatives the sweep compares it against. Returns ONE question,
    because `assemble(person, question)` takes one -- the rules differ in WHICH, and in how many
    are folded into it, which is exactly what is open."""
    require_member(
        rule,
        QUESTION_AGGREGATION,
        f"question-aggregation rule {rule!r} is not in the roster",
        "H-54",
        law="H-54 -- nothing in #353 says how many questions a person forms per season, so a "
            "rule outside the roster is a fourth answer nobody declared")
    if not qs:
        return None
    if rule == "first":
        return qs[0]
    if rule == "one_per_source":
        seen, keep = set(), []
        for q in qs:
            if q.source not in seen:
                seen.add(q.source); keep.append(q)
        qs = keep
    # `all` and `one_per_source` widen the REFERENTS rather than the question count, because
    # `assemble` takes one question. The person brings everything they are being asked about.
    refs = tuple(sorted({r for q in qs for r in q.referents}))
    # IN-53: the classed referents (`Question.classes`, a partition beside `referents`) are UNIONED
    # like the referents -- a seat offered as an Office is still one. `first` returns `qs[0]` as is.
    classes = tuple(sorted({rc for q in qs for rc in q.classes}))
    # B12c.18: the upkeep owed rides the head question (`questions_for`), so the merge keeps the head's; B12c.19: and the plans of the works he holds; B51.02: and the verbs the constitution in force makes unlawful (every question carries them).
    # B48.01: the producers' names ride the merge as the classes do (`Question.occasions`); `first` returns `qs[0]`, its own included.
    occasions = tuple(sorted({o for q in qs for o in q.occasions}))
    # v19 ROLLS: what each Proposition says is merged as the classes are, so a lean still weighs in a choice made on the merged question (`Question.sworn`).
    sworn = tuple(dict(pair for q in qs for pair in q.sworn).items())
    return Question(f"q:agg:{rule}:{qs[0].id}", qs[0].source, refs, qs[0].about, classes, owed=qs[0].owed, works=qs[0].works, plans=qs[0].plans, occasions=occasions,
                    issuers=qs[0].issuers, over=qs[0].over, closing=qs[0].closing, hearings=qs[0].hearings, card=qs[0].card, told_to=qs[0].told_to, card_done=qs[0].card_done, pressed=qs[0].pressed, backers=qs[0].backers, words=qs[0].words, straws=qs[0].straws, sworn=sworn, peaces=qs[0].peaces, settles=qs[0].settles, demand_adds=qs[0].demand_adds)


def view_ids(p: Person, q: Any, k: int, rule: str) -> list:
    """§18's "at most K claim ids from the holder's OWN ledger -- BUILT, not filtered". `H-53`.

    ⚠ #353 SUPPLIES K AND NEVER SUPPLIES WHICH K, and "built, not filtered" says what a View is
    NOT. `H-09` gives `K = 12`; nothing in the chain says which twelve of a 200-claim ledger a
    person brings to a question, and taking the last k silently is an invention. The rules are `rosters.yaml: view_builder_rules`, `recent` is the
    default because it is the incumbent and a sweep needs an honest control, NOT because it is
    argued for.

    PERSON-SIDE: it reads `p.ledger` and the question's own referents. No World."""
    require_member(
        rule,
        VIEW_BUILDER_RULES,
        f"view-builder rule {rule!r} is not in the view_builder_rules roster",
        "H-53",
        law="§18 -- 'at most K ids ... BUILT, not filtered'. WHICH K is `H-53` and is open; "
            "a rule not on the roster is a fourth answer nobody declared")
    if rule == "highest_confidence":
        tick, decay = fade_of(p)       # B09.01: the confidence he holds each claim at now, not the one it was deposited at
        ranked = sorted(p.ledger, key=lambda c: (-present_confidence(c.confidence, c.when, tick, decay), c.id))
        return [c.id for c in ranked[:k]]
    if rule == "question_relevant":
        refs = set(q.asked_about()) if q is not None else set()      # v12 B25.03: what it is about, a `Matter` included
        near = [c for c in p.ledger if c.subject in refs]
        rest = [c for c in p.ledger if c.subject not in refs]
        # Relevant first, then the incumbent order for the remainder -- a person brings what the
        # question is about AND whatever else is freshest, rather than only the former.
        return [c.id for c in near[-k:]] + [c.id for c in rest[-(k - min(len(near), k)):]] \
            if k > len(near) else [c.id for c in near[-k:]]
    return [c.id for c in p.ledger][-k:]
