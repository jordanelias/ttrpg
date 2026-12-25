"""v17 NEWS/2: what is worth saying. `said_of` passes on that something exists, one's own failures, refusals or "a conclusion was reached" only when there is nothing else; a conclusion naming a person comes first;
a wish is passed on as a wish; `tell`'s row names the skill its roll reads."""

from __future__ import annotations

from types import SimpleNamespace

from ..data.fixtures import DEFAULT_FIXTURES as FX
from ..data.rosters import FACTION_CREED
from ..data.verbs import VERB_TABLE
from ..loop.witness import _told_items
from ..queries.person_q import believes, lie_said_of, said_of, said_set
from ..seam.wrappers.sigma import _rank_key
from ..state.carriers import Claim, Said


def _claim(n, predicate, value=True, *, doer=None, holder="p_low", subject="Hh", when=0):
    return Claim(f"c{n}", holder, subject, predicate, value, when, "firsthand", 1, "own", doer=doer)


def test_what_is_never_news_gives_way_to_any_news_however_new():
    news = _claim(0, "condition:granary", 900)
    noise = [_claim(1, "exists:Rung", 1, when=5), _claim(2, "conclusion.reached", when=6), _claim(3, "tell.refused", when=7),
             _claim(4, "finding.none", doer="p_low", when=8)]
    got = said_of([news, *noise], "Hh", FX)
    assert got is not None and got.predicate == "condition:granary", got
    assert said_of([news, _claim(5, "exists:Rung", 0, when=9)], "Hh", FX).predicate == "exists:Rung", "that it is no more is news"
    assert said_of(noise, "Hh", FX) is not None, "with nothing else to say he still says it, or `issue` and `create_record` are never offered"
    assert FX.get("said_choices") > 1 and [s.predicate for s in said_set([news, *noise], "Hh", FX)] == ["condition:granary"], "a second choice of what to say was no news"


def test_another_mans_failure_is_still_news():
    failed = _claim(1, "finding.none", doer=None, when=5)
    got = said_of([failed, _claim(0, "condition:granary", 900)], "Hh", FX)
    assert got.predicate == "finding.none", got


def test_a_conclusion_that_names_a_person_is_said_first():
    concluded = _claim(0, "concluded:store.taken", "p_high")
    newer = _claim(1, "condition:granary", 900, when=9)
    got = said_of([concluded, newer], "Hh", FX)
    assert got.predicate == "concluded:store.taken" and got.value == "p_high", got
    charge = Claim("c_charge", "p_high", "Hh", "concluded:store.taken", "p_high", 0, "told_by", 1, "own", chain=("p_low",))
    assert said_of([charge, _claim(1, "condition:granary", 900, when=9, holder="p_high")], "Hh", FX).predicate == "condition:granary", "the accused led with the charge against himself"


def test_a_lie_is_still_picked_from_the_whole_pool():
    assert lie_said_of([_claim(0, "exists:Rung", 1)], "Hh", FX), "NEWS/2 changes no lie: existence leaves the lie pool only at NEWS/6"


def test_a_wish_is_passed_on_as_a_wish_and_a_statement_of_fact_as_fact():
    said = Said("Hh", "condition:granary", 8, 1, ())
    event = SimpleNamespace(kind="proposition.believed", degree="Success", id="e1")

    def hear(what, mood, **stated):
        return _told_items(None, event, SimpleNamespace(verb="utter", payload={"said": what, "mood": mood, **stated}), 1)[0]
    heard = {mood: hear(said, mood).predicate for mood in ("OUGHT", "HOLDS")}
    assert heard == {"OUGHT": "ought:condition:granary", "HOLDS": "condition:granary"}, heard
    assert hear(hear(said, "OUGHT"), "OUGHT") == hear(said, "OUGHT"), "a wish passed on a second time is another wish"
    heard_of = said._replace(chain=("p_high",))
    assert (hear(heard_of, "OUGHT").chain, hear(heard_of, "HOLDS").chain) == ((), ("p_high",)), "a wish is the wisher's own, whoever told him the figure"
    creed = hear(Said("p_low", "tenure.opened", True, 1, ()), "OUGHT", predicate=FACTION_CREED["predicate"], value="p_low")
    assert (creed.predicate, creed.value) == (f"ought:{FACTION_CREED['predicate']}", "p_low"), "the room heard what stood beside the creed, not the creed"
    done = [hear(Said("p_mid", p, v, 1, ()), "OUGHT").predicate for p, v in (("concluded:body.changed", "p_high"), ("person.died", True))]
    assert done == ["concluded:body.changed", "person.died"], "what was done, and who did it, is told as fact even at a need"
    wished, known = _claim(0, "ought:exists:Person", True, subject="p_mid"), _claim(1, "exists:Person", True, subject="p_mid")
    assert [believes(SimpleNamespace(ledger=[c]), "p_mid", FX, 0) > 0 for c in (wished, known)] == [False, True], "a wish about a man is no belief about him"


def test_the_tell_row_names_the_skill_its_roll_reads():
    assert VERB_TABLE["tell"].capability == _rank_key(None) == "argue"
