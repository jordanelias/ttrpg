"""WHICH OF THEIR PAPERS SOMEBODY LAYS BEFORE A SITTING (`seam/wrappers/sigma.py::_lays_out`): what bears on the matter, and nothing that would harm them, unless they choose to."""
from __future__ import annotations

from ..data.arrangements import ARRANGEMENTS
from ..data.verbs import CITES_KEY
from ..state.carriers import Act, Claim, Proposition, Record, Tenure
from .test_sc_proceeding_host import _build, _world

HOLDER, ACCUSED = "p_low", "p_mid"


def _word(subject, predicate, value, touched=None):
    return {"subject": subject, "predicate": predicate, "value": value, "confidence": 100, "chain": ["p_other"], "touched": touched}


def _laid_out(papers, topic, *, cites=None, subject=ACCUSED, knows=()):
    """The ids of `{id: (kind, content)}`, all in the holder's hand, that the holder brings to a hearing of `topic` before whoever both parties chose."""
    w = _world()
    w.persons[HOLDER].ledger.extend(knows)
    w.propositions["bond"] = Proposition("bond", "OUGHT", ACCUSED, "sworn", True, 0)
    for rid, (kind, content) in papers.items():
        w.records[rid] = Record(rid, "Hh", kind, subject_matter=content)
        w.add_tenure(Tenure(f"h_{rid}", HOLDER, rid, "hold", since=0))
    act = Act(id="s", actor=HOLDER, verb="speak", payload={"subject": topic, CITES_KEY: cites}) if cites else None
    inp, _ = _build(w, row=ARRANGEMENTS["arbitration"], subject=subject, topic=topic, effort=1, form="full", act=act)
    brought = {it.id for p in inp.room for it in p.items if p.id == HOLDER}
    return {rid for rid in papers if rid in brought}


def test_a_hidden_book_stays_hidden_and_the_charter_that_answers_the_case_is_shown():
    """A stolen book about a town, a charter to the one on trial and a letter about somebody else: at the trial the charter is shown, with an order the accused gave and the bond they swore. CONTROL: argued over the town, the book is what bears on it."""
    papers = {"book": ("account", {"terms": "S", "said": _word("S", "farms_held_by", "those_who_work_them"), "tongue": "old_einhir"}),
              "charter": ("dispensation", {"terms": "D", "to": [ACCUSED], "at": None, "force": None}),
              "letter": ("account", {"terms": "p_high", "said": _word("p_high", "capability:law", 3)}),
              "order": ("dispensation", {"terms": "p_high", "to": ["p_high"], "at": "S", "force": None, "by": ACCUSED}),
              "homage": ("dispensation", {"terms": "bond", "to": [HOLDER], "at": None, "force": None}),
              "blank": ("text", None)}
    assert _laid_out(papers, ACCUSED) == {"charter", "order", "homage"}
    assert _laid_out(papers, "S") == {"book"}


def test_nobody_lays_out_a_paper_against_themself_unless_they_choose_to():
    """At their own trial: a letter that tells of a wrong they did, a warrant out for them, the file against them and the paper of their false name stay in their pocket, and a letter that speaks for them is shown. Cited by name, the harmful letter is shown too."""
    papers = {"confession": ("account", {"terms": HOLDER, "said": _word(HOLDER, "record.destroyed", True, touched="x")}),
              "warrant": ("dispensation", {"terms": HOLDER, "to": ["p_high"], "at": None, "force": None, "warrant": "arrest"}),
              "file": ("case", {"terms": HOLDER, "charge": None, "arrangement": None, "accuser": "p_high"}),
              "false name": ("cover", {"terms": HOLDER, "as": "p_nobody"}),
              "praise": ("account", {"terms": HOLDER, "said": _word(HOLDER, "capability:law", 3)})}
    assert _laid_out(papers, HOLDER, subject=HOLDER) == {"praise"}
    assert _laid_out(papers, HOLDER, subject=HOLDER, cites=("confession",)) == {"praise", "confession"}


def test_what_was_told_in_confidence_stays_so_when_written_down():
    """A wrong somebody told the holder of, which the holder put on paper: kept back from a judge who stands outside the confidence it was told in, and kept back where it is a friend's. CONTROL: a stranger's, told openly, is shown."""
    def shown(about, visibility):
        told = Claim("c", HOLDER, about, "record.destroyed", True, 0, "told_by", 100, visibility, chain=("p_teller",), touched="x")
        said = {**_word(about, "record.destroyed", True, touched="x"), "chain": ["p_teller", HOLDER]}
        return bool(_laid_out({"letter": ("account", {"terms": about, "said": said})}, about, subject=about, knows=(told,)))
    friend, stranger = ACCUSED, "p_other"
    assert [shown(stranger, "own"), shown(stranger, (HOLDER, "p_teller")), shown(friend, "own")] == [True, False, False]
