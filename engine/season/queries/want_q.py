"""WHAT SOMEBODY WANTS, AND THE WAY TO IT (ED-IN-0656; `proposals/2027-01-02-why-people-act/`, rule 5).

A want is for a thing (`data/goals.py::Want`, `npcs.yaml: wants`): a post, land, a paper, somebody's safety, something done. Here is read who can give it, who stands in the way, whether it is won or lost, and how far an act would
bring it nearer: whole for the act that gets it, half for asking or for clearing the way, a quarter for winning over whoever can grant it. NOTHING HERE IS STORED. Person-side (AX-2): `p`'s own ledger and tenures, no World.
"""
from __future__ import annotations

from typing import NamedTuple, Optional

from ..data import goals as _goals
from ..data.instruments import INSTRUMENTS
from ..data.rosters import FORM_KEY, GRAVE_WEIGHS, HARM_GRADES, HEAD_SEAT, OWN_WORTH, SEASONS_OF_YEAR, SEAT_ROW_BY_ID, SOVEREIGN_FACTION, THEIRS_WORTH
from ..data.verbs import VERB_TABLE
from .person_q import content_said, holders_named, once_as_they_stand, present_persons, thought_to_hold

CROWN = HEAD_SEAT.get(SOVEREIGN_FACTION)
STEP = GRAVE_WEIGHS["way"]


#: The asks by which somebody seeks what they want (`asks.yaml`): to be named to a post, and to be given a paper.
NAME_ASK, PAPER_ASK = "name_to_post", "grant_paper"


def worth(want) -> float:
    """What the thing is worth, in steps of feeling: what its row says, else the crown a death's worth, a post a post's, a paper an oath's, a town a town's, and something done, or somebody's good, what one's own is worth."""
    if want.worth is not None:
        return float(want.worth)
    if want.thing == CROWN:
        return HARM_GRADES["person.died"] * OWN_WORTH["self"]
    if want.thing in INSTRUMENTS:
        return float(THEIRS_WORTH["sworn_lord"])
    return float(THEIRS_WORTH["post" if want.thing in SEAT_ROW_BY_ID else "town" if want.how in ("get", "keep") else "kin"])


def sitting(p, x: Optional[str]) -> Optional[str]:
    """`x` as a person: whoever `p` takes to hold it, where it is a seat."""
    return thought_to_hold(p, x) if x in SEAT_ROW_BY_ID else x


def _has(p, who: str, want) -> bool:
    """DOES `who` HAVE THE THING, AS `p` KNOWS IT: the seat or land by who is said to hold it, a paper by what it says and whom it says it to, or whose hand it is in."""
    if want.thing in INSTRUMENTS:
        papers = [(c.subject, content_said(c)) for c in p.ledger if c.predicate == "content:dispensation"]
        mine = {t.object for t in p.tenures if t.kind == "hold" and t.live} if who == p.id else ()
        return any(isinstance(said, dict) and said.get("terms") == want.place and said.get(FORM_KEY, want.thing) in (None, want.thing) and (who in said["to"] if said.get("to") else rid in mine) for rid, said in papers)
    if who == p.id:
        return any(t.kind == "hold" and t.live and want.thing in (t.object, *t.places) for t in p.tenures)
    return who in holders_named(p.ledger, want.thing)


def _happened(p, done: tuple, place: Optional[str] = None, leaves: bool = False) -> bool:
    """Has `p` heard, since the game began, of a deed of that kind, by and to whom the want names?"""
    kind, by, to = done
    told = any(c.predicate == kind and c.when >= 0 and (by is None or by in (c.doer, c.subject)) and (to is None or to in (c.touched, c.subject)) and (place is None or kind in (*MOVES, BUILT) or place in (c.touched, c.value, c.subject)) for c in p.ledger)
    if not told or place is None or kind not in (*MOVES, BUILT):
        return told
    at = lambda tie: place in {x for t in p.tenures if t.live and t.kind == tie for x in (t.object, *t.places)}
    if kind == BUILT:      # nor does word of a building say where it stands; it is the talk of the town that has it
        return by == p.id or at("reside")
    # word of a move does not say where to: of themself they know where they are and where they live, and of anybody else only what they see, in the same place
    return at(MOVES[kind]) is not leaves if by == p.id else not leaves and at("contain") and by in present_persons(p.ledger, p.id)


BUILT = "site.built"


#: The deeds that are a change of place, and the tie that says where it has left somebody.
MOVES = {"residence.changed": "reside", "travel.moved": "contain"}


def state(p, want) -> str:
    """`"open"`, `"met"` or `"lost"`, as `p` believes: a thing to get is met once had; one to keep is lost once gone; something to have done is met, and something to avoid is lost, once `p` hears of it."""
    if want.how == "get":
        return "met" if _has(p, want.whose, want) else "open"
    if want.how == "keep":
        return "open" if _has(p, want.whose, want) else "lost"
    if want.done is None and want.thing is None:
        return "open"          # nothing in the game could bring it about yet
    came = _happened(p, want.done, want.place or want.thing, want.leaves) if want.done is not None else _has(p, want.whose, want)
    return "open" if not came else "met" if want.how == "done" else "lost"


def in_the_way(p, want) -> tuple:
    """WHO STANDS BETWEEN `p` AND IT, as `p` knows: whoever holds what they would have (but where they would only have it after them), and whoever the row names; but nobody who could grant it, since they have to be won."""
    holder = thought_to_hold(p, want.thing) if want.how == "get" and want.thing in SEAT_ROW_BY_ID and not want.once_empty else None
    return tuple(dict.fromkeys(x for x in (holder, *(x for x in want.against if x not in givers(p, want))) if x not in (None, p.id, want.whose)))


def givers(p, want) -> tuple:
    """Who could grant it, as persons `p` knows of, the nearest first."""
    return tuple(dict.fromkeys(x for x in (sitting(p, g) for g in want.gives) if x not in (None, p.id)))


def refused_by(p, want) -> frozenset:
    """Whoever was asked for it by `p` and refused, or let it lie, as `p` has heard."""
    papers = {c.subject: content_said(c) for c in asked(p, want)}
    return frozenset(x for c in p.ledger if c.subject in papers and (c.predicate == "petition.ignored" or c.predicate == "plea" and c.value == "refused") for x in papers[c.subject].get("to") or ())


def whom_to_ask(p, want) -> Optional[str]:
    """THE NEAREST WHO COULD GRANT IT AND HAS NOT REFUSED: one refused goes on to whoever stands above; refused by all, they are back to winning over the first, or to bearing it."""
    could, no = givers(p, want), refused_by(p, want)
    return next((x for x in could if x not in no), next(iter(could), None))


class Way(NamedTuple):
    """A want somebody is pursuing, its share of their mind, and the way to it as they know it: who can grant it and who stands between."""
    want: object
    share: float
    gives: Optional[str]
    between: tuple


def live(p, fx) -> tuple:
    """THE WANTS FOR A THING `p` IS PURSUING NOW, as `Way`s: the first two of theirs still open and not given up, the first whole, the second at half. Worked out once while `p` stands as they did."""
    def work_out():
        mine = [w for t in p.tenures if t.kind == "commit" and t.live and (w := _goals.want(t.object, fx)) is not None and w.holder == p.id and (w.thing or w.done)]      # what nothing in the game could bring about waits, and the next takes its place
        mine = [w for w in sorted(mine, key=lambda w: (len(w.prop), w.prop)) if state(p, w) == "open"][:2]
        return tuple(Way(w, 1.0 if n == 0 else STEP, whom_to_ask(p, w), in_the_way(p, w)) for n, w in enumerate(mine))
    return once_as_they_stand(p, ("wants", fx), work_out)


def concerned(p, want) -> tuple:
    """WHOM OR WHAT ITS QUESTION IS ABOUT: who can grant it, who stands in the way, and the place."""
    return tuple(dict.fromkeys(x for x in (whom_to_ask(p, want), *in_the_way(p, want), want.about if want.about not in SEAT_ROW_BY_ID else None) if x not in (None, p.id)))


#: What somebody complained of may have done to them by whoever judges or dismisses: the deeds a petition against a person can bring about.
COMPLAINED_OF = ("case.opened", "matter.determined", "deed.condemned", "tenure.revoked", "arrest.made")


def matter(want) -> tuple:
    """`(what a petition for it is about, the form of paper it asks)`: the post; the place and the paper; or the person complained of. `(None, None)` for a want no petition could carry."""
    if want.how == "get" and want.thing in INSTRUMENTS:
        return want.place, want.thing
    if want.how == "get" and want.thing in SEAT_ROW_BY_ID:
        return want.thing, None
    return (want.done[2], None) if want.how == "done" and want.done is not None and want.done[0] in COMPLAINED_OF else (None, None)


def asked(p, want) -> tuple:
    """The papers by which `p` has asked for it, newest last: the claims of their own petitions about it."""
    about, paper = matter(want)
    return () if about is None else tuple(c for c in p.ledger if c.predicate == "content:petition" and isinstance(said := content_said(c), dict) and said.get("terms") == about
                                          and said.get("paper") == paper and (want.how != "get" or (said.get("whose") or p.id) == want.whose))


def to_ask(p, fx) -> tuple:
    """`((want, whom to ask), ...)`: the things `p` wants and may ask for in writing, each of whoever could give it once a year."""
    now = max((c.when for c in p.ledger), default=0)
    return tuple((way.want, way.gives) for way in live(p, fx) if way.gives is not None and matter(way.want)[0] is not None
                 and not any(now - c.when < len(SEASONS_OF_YEAR) for c in asked(p, way.want) if way.gives in (content_said(c).get("to") or ())))


def nearer(p, way: Way, verb: str, subject: Optional[str], to: Optional[str], toward: Optional[str]) -> float:
    """HOW FAR AN ACT BRINGS IT NEARER, from -1 to 1. `subject` and `to` are whom or what it names, `toward` whom it is weighed toward."""
    want, _share, gives, between = way
    row = VERB_TABLE[verb]
    if want.done is not None and want.done[0] in row.deeds and want.done[1] in (None, p.id) and want.done[2] in (None, subject, to, toward) and (want.place is None or want.done[0] == BUILT or (subject == want.place) is not want.leaves):
        return 1.0 if want.how == "done" else -1.0
    if want.how == "get" and want.thing is not None and want.thing == subject and "tenure.opened" in row.deeds and not row.regard_sign < 0 and to in (None, want.whose):
        return 1.0
    if gives is not None and gives == to and (verb == "petition" and subject == matter(want)[0] is not None or verb == "argue" and subject == want.prop):      # asked for, on paper or in talk
        return STEP
    if verb == "argue":      # to win somebody to anything else is no favour done them
        return 0.0
    if toward in between:
        return -STEP * row.regard_sign
    if gives is not None and gives in (toward, to):
        return STEP * STEP * (row.regard_sign if gives == toward else 1)
    return 0.0
