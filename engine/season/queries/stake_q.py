"""WHAT BRINGS A GRAVE ACT TO MIND (ED-IN-0656, ED-IN-0640 to 0643, ED-IN-0648; `proposals/2027-01-02-why-people-act/`).

An act that would gravely hurt somebody, or betray them, is thought of only by one who has as much at stake. Both are steps of feeling on the one ladder `harm_grades` by `own_worth` makes: a death 15, a post 10,
a wound 5. Dislike and temper are never a stake: they tilt which answer somebody gives, once there is a question. NOTHING HERE IS STORED. Person-side (AX-2): `p`'s own ledger, tenures and nature, no World.
"""
from __future__ import annotations

from typing import NamedTuple, Optional

from . import want_q
from ..data import goals as _goals
from ..data.rosters import faction_prop_id, GRAVE_ACTS, GRAVE_WEIGHS, HARM_GRADES, HEAD_SEAT, OWN_WORTH, SEAT_ROW_BY_ID, SOVEREIGN_FACTION, THEIRS_WORTH, seat_rank
from .person_q import ASKED_IN_VAIN, ENDING_KINDS, KIN_OF, _harms, harm_deeds, house_named, how_dear, own_by, content_said, office_factions, named_station, orders_refused, own_station, projected_axes, regard, regard_parts, thought_to_hold

#: What a full step of harm is worth: the grade by what one is to oneself, as `person_q._harms` reckons it.
FULL = OWN_WORTH["self"]
CROWN = HEAD_SEAT.get(SOVEREIGN_FACTION)
#: Under this an act is an everyday one, and any reason will do for it: a lie about an equal, a small taking.
EVERYDAY = HARM_GRADES["site.damaged"] * FULL      # [GROUNDED: the lightest grade of harm there is, in steps]


class Stake(NamedTuple):
    """What somebody has in a matter: how much, which kind of reason it is, and the id it points at."""
    worth: float
    kind: str
    of: Optional[str]


NOTHING = Stake(0.0, "", None)


def _turned(at: float) -> float:
    """From half as much to half as much again, by where somebody stands on a scale of their nature (twice the axis, at most 1, as `ED-FA-0172` reads one)."""
    return 1.0 + GRAVE_WEIGHS["nature"] * max(-1.0, min(1.0, 2.0 * at))


def nature(p, fx) -> dict:
    """HOW HARD EACH KIND OF STAKE PULLS ON SOMEBODY LIKE `p`: a wrong on one who does not bend, an aim on one who thinks greatly of themself, a duty on one who goes by principle and not by results, and what befalls
    their kin on one who lives for family, against an even share of the fifteen pursuits. An axis is below 0 toward its first name. [ASSUMPTION; Jordan to correct: which scale turns which]"""
    axes, family = projected_axes(p), (p.pursuits or {}).get("family", 0.0) * len(p.pursuits or ())
    return {"wrong": _turned(-axes["rigid_flexible"]), "aim": _turned(-axes["grandiose_humble"]), "duty": _turned(-axes["deontological_instrumental"]), "kin": _turned((family - 1.0) / 2.0)}


def turned_parts(p, x: str, fx, turn: dict) -> tuple:
    """`(what `x` did to them and theirs, what `x` is to them)`: those two parts of `person_q.regard` as somebody of `p`'s nature feels them, each turned by who they are (`turn`, `nature`'s)."""
    felt, kin = regard_parts(p, x, fx), {t.object for t in p.tenures if t.kind == "kin"}
    return (sum(_harms(p, x, lambda y: turn["kin"] if y in kin else 1.0)) * turn["wrong"] if felt.harmed else 0.0), felt.own * (turn["kin"] if x in kin else 1.0)


def turned_regard(p, x: str, fx, turn: dict) -> float:
    """`person_q.regard` AS SOMEBODY OF `p`'S NATURE FEELS IT IN A CHOICE (`turned_parts`)."""
    felt, (harmed, own) = regard_parts(p, x, fx), turned_parts(p, x, fx, turn)
    return regard(p, x, fx) + (harmed - felt.harmed) + (own - felt.own)


def faith_owed(p, x: str) -> bool:
    """DOES `p` OWE `x` FAITH: is `x`, as `p` knows, the holder of a seat they are sworn to, the head of a house of theirs, or their king?"""
    seats = {t.object for t in p.tenures if t.kind == "oblige" and t.live and t.object in SEAT_ROW_BY_ID}
    seats |= {HEAD_SEAT[f] for f in office_factions(p) if f in HEAD_SEAT}
    return any(thought_to_hold(p, s) == x for s in seats | ({CROWN} if CROWN else set()))


def fault(p, x: str, base: float) -> float:
    """HOW GRAVE IT IS TO WRONG `x` BEHIND THEIR BACK, as `p` sees it: `base` for an equal, half as much again for each rank `x` stands above them, twice that where they owe `x` faith; never above 10.
    [STAND-IN for the lies session's `fault_weight`, in its own form; goes when that lands]"""
    return min(HARM_GRADES["tenure.revoked"] * FULL, base * _by_rank(named_station(p.ledger, x) - own_station(p)) * (GRAVE_WEIGHS["faith"] if faith_owed(p, x) else 1.0))


def _by_rank(above: int) -> float:
    """What a wrong done upward is multiplied by: half as much again for each rank the one wronged stands above whoever does it."""
    return 1.0 + GRAVE_WEIGHS["rank"] * max(0, above)


def gravity(p, verb: str, victim: Optional[str]) -> float:
    """HOW GRAVE `verb` DONE TO `victim` IS TO `p`, in steps: what it would do to them, or the fault of it, whichever is more; 0 for an act on nobody, and for one no row of `grave_acts` names."""
    row = GRAVE_ACTS.get(verb)
    if row is None or victim in (None, p.id):
        return 0.0
    return max(HARM_GRADES[row["does"]] * FULL if "does" in row else 0.0, fault(p, victim, row["fault"]) if "fault" in row else 0.0)


def _aim(p, victim: str, fx) -> Stake:
    """THE BEST OF `p`'S OWN WANTS THAT `victim` STANDS IN THE WAY OF (`want_q.Way.between`), by what it is worth and their share in it."""
    return max((Stake(want_q.worth(w) * share, "aim", w.prop) for w, share, _gives, between in want_q.live(p, fx) if victim in between), key=lambda s: s.worth, default=NOTHING)


def _neglect(p, x: str, verb: str) -> float:
    """What `x`'s refusing of `p`'s own orders gives `p` to answer by `verb`, as `p` knows of it: an oath's worth for each, by how far `p` stands above them; nothing before as many as the act waits for (`refusals`)."""
    times, waits = orders_refused(p, x), GRAVE_ACTS.get(verb, {}).get("refusals")
    return 0.0 if waits is None or times < waits else times * THEIRS_WORTH["sworn_lord"] * _by_rank(own_station(p) - named_station(p.ledger, x))


def stake(p, victim: str, fx, *, serves: float = 0.0, charged: bool = False, verb: str = "", hides: bool = False) -> Stake:
    """WHAT `p` HAS AT STAKE AGAINST `victim`, the greatest of: the wrongs `victim` did them and theirs, all together; a want of their own `victim` stands in the way of; what their house wants (`serves`: does the act
    help a house of theirs, `person_q.ambition_pull`), whole for its head, whose own aim it is, and half for anybody else, whose duty it is; the business of their post (`charged`: it is theirs to answer now; or the orders the one under them refused, where the act `verb` answers such a thing, `_neglect`);
    and their own freedom, where the act `hides` what they did."""
    turn = nature(p, fx)
    kin = {t.object for t in p.tenures if t.kind == "kin"}
    wrong = -sum(_harms(p, victim, lambda x: turn["kin"] if x in kin else 1.0)) * turn["wrong"]
    heads = any(t.kind == "hold" and t.live and t.object in HEAD_SEAT.values() for t in p.tenures)
    aim = _aim(p, victim, fx)
    found = [Stake(wrong, "wrong", victim), aim._replace(worth=aim.worth * turn["aim"]),
             Stake((THEIRS_WORTH["post"] * (turn["aim"] if heads else GRAVE_WEIGHS["follower"] * turn["duty"])) if serves > 0 else 0.0, "house", None),
             Stake(THEIRS_WORTH["post"] * max(1.0, turn["duty"]) if charged else _neglect(p, victim, verb) * turn["duty"], "duty", None),      # the business of one's post comes to anybody's mind; who they are turns how hard it pulls
             Stake(HARM_GRADES["arrest.made"] * FULL if hides else 0.0, "threat", p.id)]
    return max(found, key=lambda s: s.worth)


def may_head(p, victim: str, held: Stake) -> bool:
    """MAY `p` BE THE ONE TO BEGIN A PLOT AGAINST `victim`? Against the head of a house only somebody of high standing with something to gain by it does (Jordan, ED-IN-0642): a lord of a town or above, for an aim of their
    own or their house's. Anybody with a stake may join one that is begun."""
    ruler = any(thought_to_hold(p, s) == victim for s in HEAD_SEAT.values())
    return not ruler or own_station(p) >= seat_rank(GRAVE_WEIGHS["plotter"]) and held.kind in ("aim", "house")


def _came_to_nothing(p, papers) -> bool:
    """Was any of these petitions of `p`'s own refused or left unanswered, as `p` has heard?"""
    rids = {c.subject for c in papers}
    return any(c.subject in rids and (c.predicate == "petition.ignored" or c.predicate == "plea" and c.value == "refused") for c in p.ledger)


def _moved_in_vain(p, victim: str) -> bool:
    """Did a motion of `p`'s, or one they stood with, against `victim` come to nothing, as `p` has heard? One vote is heard as one telling about each of those it touched."""
    lost: dict = {}
    for c in p.ledger:
        if c.predicate == "motion.failed":
            lost.setdefault((c.when, c.lap), set()).add(c.subject)
    return any({p.id, victim} <= who for who in lost.values())


def trusts_with(p, to: str, victim: str, fx) -> bool:
    """WOULD `p` OPEN A PLOT AGAINST `victim` TO `to`: one of their own, or of their own house, whom they do not dislike; or somebody they like by a step at least; or one they know `victim` to have wronged? Nobody tells it to a stranger,
    nor to `victim`. [ASSUMPTION; Jordan to correct: a step]"""
    if to == victim or not to.startswith("p_"):      # a guard or a crowd keeps no secret
        return False
    felt = regard(p, to, fx)
    ours = own_by(p, to)[1] > 0 or house_named(p.ledger, to) in {faction_prop_id(f) for f in office_factions(p)}
    return felt >= GRAVE_WEIGHS["trusted"] or ours and felt >= 0 or any(x in (to, KIN_OF + to) for _kind, x, _c, _left in harm_deeds(p, victim))


def worst_wrong(p, victim: str) -> tuple:
    """`(what was done, to whom, its worth in steps)`: the gravest single wrong `p` holds that `victim` did to them or theirs, neither added to another nor turned by who `p` is; `("", None, 0.0)` for none."""
    found = [(HARM_GRADES[kind] * how_dear(p, x, own_by(p, x, c.when, kind in ENDING_KINDS)[1] if x != p.id else None) * left, kind, str(x)) for kind, x, c, left in harm_deeds(p, victim)]
    worth, kind, x = max(found, default=(0.0, "", None))
    return (kind, x, worth) if worth > 0 else ("", None, 0.0)


def no_honest_road(p, victim: str, fx, held: Optional[Stake] = None) -> bool:
    """THE HONEST WAY FIRST (ED-IN-0656, rule 3): IS THERE NO OPEN WAY LEFT TO WHAT `p` HAS AT STAKE AGAINST `victim`? For a thing wanted: nobody could grant it, or only `victim`, or whoever could was asked and refused or did not answer.
    For a wrong: `victim` is who it would be taken to, the king or the head of a house of `p`'s, or it was brought by petition and came to nothing. A house's ends, a duty and a danger to oneself wait for nobody."""
    held = stake(p, victim, fx) if held is None else held
    if held.kind in ("aim", "wrong") and _moved_in_vain(p, victim):
        return True
    if held.kind == "aim":
        want = _goals.want(held.of, fx)
        return set(want_q.givers(p, want)) <= {victim, *want_q.refused_by(p, want)}
    if held.kind == "wrong":
        above = {HEAD_SEAT[f] for f in office_factions(p) if f in HEAD_SEAT} | ({CROWN} if CROWN else set())
        return any(thought_to_hold(p, s) == victim for s in above) or any(c.predicate == ASKED_IN_VAIN and c.subject == victim for c in p.ledger) or _came_to_nothing(p, [c for c in p.ledger if c.predicate == "content:petition" and (content_said(c) or {}).get("terms") == victim])
    return True


def refused_throughout(p, victim: str, fx, held: Stake) -> bool:
    """HAS EVERYBODY WHO COULD GRANT IT REFUSED `p`, and not merely nobody been there to ask? What a forgery waits for (the coordinator, 2027-01-02: forgeries were too many): a thing wanted that all who could give it have refused or let lie,
    or a wrong brought to somebody and come to nothing."""
    if held.kind == "aim":
        want = _goals.want(held.of, fx)
        return bool(could := set(want_q.givers(p, want))) and could <= {victim, *want_q.refused_by(p, want)}
    return held.kind == "wrong" and no_honest_road(p, victim, fx, held)


def comes_to_mind(p, verb: str, victim: Optional[str], fx, held: Stake, joining: bool = False) -> bool:
    """DOES DOING `verb` TO `victim` COME TO `p`'S MIND: is there as much at stake (`held`) as the act is grave, and a wound's worth more where they hold such a thing to be wrong? To join what another began (`joining`) is half as grave as to
    begin it, but not to somebody who holds it wrong."""
    grave = gravity(p, verb, victim) * (GRAVE_WEIGHS["joining"] if joining and verb not in p.lines else 1.0)
    need = grave + (fx.get("principle_steps") if verb in p.lines and grave else 0.0)
    return grave <= EVERYDAY and verb not in p.lines or held.worth >= need - 1e-9      # [JUSTIFIED: float noise, not a quantity of the game]
