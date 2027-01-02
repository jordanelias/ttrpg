"""`loop/census.py` -- CENSUS -- shares WITNESS's join. `04 §A.2`: owns `(Person, exists)` on individuation, `weight`; emits `person.individuated`; token MATTER.

⚠ **THE BODY IS THE DRIVER'S OWN, BOUND BACK ONTO THE CLASS -- NOT A DELEGATING STUB.**
`loop/driver.py` ends with `SeasonDriver.census = census`, so `SeasonDriver.census` IS this
function and `inspect.getsource(SeasonDriver.census)` returns THIS SOURCE, which the tests that
read a step's body rely on (ED-IN-0203 step 9).

⚠ **THE TOKEN IS HANDED IN BY THE DRIVER (G2), AND THIS BODY SPENDS IT** (v9 SE-01). `04 §C.1`
gives CENSUS a MATTER token -- `mat2 = Token(MATTER,t); census(w,mat2); drop` -- and the write
matrix licenses `(Person, exists)` at CENSUS (S29: demand-driven). `H-51` -- *what DEMANDS an individuation* -- is answered
here as P3 (`proposals/2026-09-10-settlements-factions-populations/02_PROPOSALS_SUBSTRATE.md`, *"P3 ·
INDIVIDUATION IS A REFUSAL"*): a `dispatch` naming an id the world does not hold refuses with
`person.demanded` (`loop/resolve.py::_demand_earned`), and this step individuates that id.
"""

from __future__ import annotations

from typing import Optional

from engine.substrate.descriptors import capability

from ..data import cast
from ..data.matrix import Step
from ..state.gate import waits_on_claim
from ..data.rosters import LIFEPATH_TEMPLATES, NEWCOMER_PREFIX, HEAD_SEAT, REGENT_FOR, STAND_IN_PREFIX, church_creed, is_stand_in, post_skills
from ..data.geography import place_names
from ..data.requires import KNOWN_PERSON_CLAIM
from ..state.gate import CLAIM, CONFERRAL, filled_by, is_parish, seat_faction
from ..state.ids import H, ROOT
from ..queries import world_q
from ..queries.person_q import CAPABILITY_CLAIM, skill_as_known
from ..state.attribution import causing_act
from ..state.carriers import Claim, Person, Rung, Tenure, generated_attributes, seed_pursuits
from ..state.containment import RESIDE_KIND, ancestry, descendants
from ..state.gate import Token
from ..state.ids import draw_factory
from ..state.world import rung_kind_ascends
from ..trace_log import TRACE
# The refusal kind a demand rides on: declared on `dispatch`'s row (`verb_table.yaml`), earned at
# the fold, and spelled once there.
from .resolve import PERSON_DEMANDED


# -- NAM-1 (v17 W02): WHO A NEW PERSON IS CALLED ------------------------
def _crowd_at(w, at: str, faith: Optional[str] = None):
    """THE CROWD LIVING WHERE A PERSON IS MINTED, whose heritage and creed are theirs, or `None`. A crowd is a `Person` at weight > 1 whose
    residence is in the rung or under it. The heaviest wins, then the first by id; a crowd with no heritage (a guard)
    says nothing. Where the rung has none under it, its parents are asked in turn, no higher than the territory, so a
    newcomer at a hearth is their town's. `faith` (somebody raised to be the Church's priest): of a town's crowds, the one that holds that creed most. [ASSUMPTION; Jordan to correct]

    ⚠ `04` §A.2's `loop/census` row gives CENSUS *"post-eviction ledgers once; the log for demand kinds"* to read; this
    reads persons, residence and the containment walk as well. Card NAM-1 asks for the crowd and the row has no other
    carrier for it (the same kind of gap `census` below names for the act store)."""
    homes = world_q.residence_of(w)
    for rung in ancestry(w, at):
        here = {rung, *descendants(w, rung)}
        crowds = [p for pid, home in homes.items()
                  if home in here and (p := w.persons[pid]).is_cohort and p.heritage is not None]
        if crowds:
            return min(crowds, key=lambda p: (-p.conviction.get(faith, 0), -p.weight, p.id))
        if rung == world_q.enclosing_province(w, at):
            break
    return None


def _name_of(world_seed: int, pid: str, heritage: str) -> str:
    """A function of (seed, person id, heritage) alone: one keyed draw per list, so a longer list moves only its own."""
    draw = draw_factory(world_seed, lambda: 0)
    lists = cast.names_of(heritage)
    return " ".join(draw(pid, f"name.{part}").pick(lists[part]) for part in cast.NAME_PARTS)


# -- CENSUS -- shares WITNESS's join (S29) ------------------------------
def census(self, token: Token) -> None:
    w = self.w
    w.step = Step.CENSUS
    TRACE.step("CENSUS", "enter")
    # S29: DEMAND-DRIVEN ONLY. Nothing generates without a demand and NO CLOCK GENERATES
    # ANYTHING. Every write below individuates a person a demand named, or is not made.
    #
    # ⚠ THIS SEASON'S DEMANDS ONLY (`emitted_at == w.tick`), READ ONCE, IN LOG ORDER. A demand
    # already answered is not re-read next season, and a second demand for the same id in one
    # season finds it held (`demanded_person` returns `None`) and individuates nobody twice.
    demands = [e for e in w.log if e.kind == PERSON_DEMANDED and e.emitted_at == w.tick]
    # ⚠ A SEASON WITH NO DEMAND TRACES "demand-driven only; generated nobody", which the run
    # artifacts (`runs/DECISIONS.md`, `runs/TRACE.txt`, written by `report.py`; `runs/results.json`
    # is reproduced byte for byte by `test_w15_report_py_...`) carry every season; a season that
    # has demands says so instead.
    TRACE.decision("individuation", "S29",
                   chose=("demand-driven only; generated nobody" if not demands else
                          f"demand-driven only; {len(demands)} `person.demanded` Event(s) this "
                          "season, each individuating the id it names if the world still lacks it"),
                   alternatives=["a clock that generates (forbidden)",
                                 "a world-gen roster (S54 item 18 -- not a clock, not folded in)"])
    for e in demands:
        a = causing_act(w, e)
        pid = world_q.demanded_person(w, a) if a is not None else None
        if pid is None:
            continue
        # WHERE THE DEMAND WAS MADE -- `world_q.event_place`, the one owner of *where an Event
        # happened* (`epistemic._ch_co_located`). Census reads only act-caused Events, for which
        # `event_place` is `place_of` of the causing act's actor (a covered act's anchor is its cover,
        # not its actor), so the person is individuated where the order was given, on the
        # day it was given (v17 M.C); a place razed since is none, and the demand individuates nobody (below).
        at = world_q.event_place(w, e)
        raiser = None
        if pid.startswith(NEWCOMER_PREFIX):     # v19 JOINING: someone of the seat's own place (`demanded_person` holds the cast's room for them)
            raiser = a.actor
            at = _seat_home(w, pid[len(NEWCOMER_PREFIX):].partition("#")[0], at)
        if at not in w.rungs:
            TRACE.note(f"{e.id} demanded {pid!r} at no place; individuated nobody "
                       "(F.30: a Person with no `contain` edge is nowhere)")
            continue
        # F.30: *"an individuated Person needs a new person-rung and `contain` edge in the same
        # CENSUS write, or the new Person is nowhere"* -- the person, its rung and its first `contain`
        # edge, at weight 1. ⚠ NOT WHAT EVERY BUILDER MINTS: they add a `reside` edge beside the first
        # `contain` (`boot/realm.py::seat_cohorts`), and so does somebody
        # who comes forward for a post (ED-FA-0141). Anyone else demanded is ABSENT FROM THE MAP and counts in no rung's `population` (`world_q`'s
        # residence reader; recorded on `H-51`).
        # ⚠ TWO ROWS OF 04 THAT DO NOT AGREE, NAMED RATHER THAN HIDDEN (B-F close, `layer-conformance`
        # B4): F.30 requires the edge at CENSUS, but the write matrix has no Tenure cell at CEN and
        # `04` §A.2's CENSUS may-read column is *"post-eviction ledgers once; the log for demand
        # kinds"*, while the demanded id is not on the refusal Event (PART D row 9: an Event has no
        # target field), so this also reads the act store, the tenures and `world_q.ever_named`.
        # A SECOND ONE: the person `Rung` minted here is a `(Rung, exists)` write, licensed at `[RES]`
        # only, under the declared `(Person, exists)` pair, which is all the gate checks; F.30 requires it.
        # Picked: F.30 governs; the edge is admitted by the gate's `founding` basis (its subject is
        # born in this same write).
        # THE LADDER RULE, ASKED BEFORE THE WRITE (`effects_founding` does the same): `add_tenure` raises
        # inside the closure, and a raise there leaves a Person with no `contain` edge, which is F.30's
        # "nowhere". A `person` rung is the lowest rank, so this only fails under another person's rung.
        if not rung_kind_ascends("person", w.rungs[at].kind):
            TRACE.note(f"{e.id} demanded {pid!r} at {at!r}, a {w.rungs[at].kind} that cannot contain a "
                       "person; individuated nobody")
            continue
        w.write("exists", token,
                lambda pid=pid, at=at, raiser=raiser: _individuate(w, pid, at, raiser),
                record_kind="Person", fieldname="exists", driver="Event",
                emits="person.individuated", subject=pid, causes=[e.id])
    _keep_posts(w, token)
    TRACE.step("CENSUS", "leave")


def kept_by_a_stand_in(off) -> bool:
    """ED-FA-0126: IS `off` A POST A STAND-IN KEEPS WHEN NOBODY OF NAME HAS IT: one with work to it, on ground, filled by being given. Not the great seats (a throne or duchy is claimed; a house's
    head is the house's own to choose), not a regency, and not a title with no work. [ASSUMPTION; medium; Jordan to correct]"""
    return (bool(off.remit_acts) and off.rung is not None and off.id not in HEAD_SEAT.values() and off.id not in REGENT_FOR
            and CONFERRAL in filled_by(off) and CLAIM not in filled_by(off))


def stand_in_for(w, off, at: str) -> tuple:
    """`(person id, what they are called)` of a stand-in for `off` from `at`: named by the post and nothing else."""
    place = place_names().get(off.rung, "")
    return f"{STAND_IN_PREFIX}{off.id}#{w.tick}", f"the acting {off.post}" + (f" of {place}" if place else "")


def _keep_posts(w, token: Token) -> None:
    """ED-FA-0126: A POST THAT HAS STOOD EMPTY A SEASON IS KEPT BY SOMEBODY OF ITS PLACE, and one who has given way (their post given to another) leaves play. A stand-in's hold
    opens in the write that brings them in and reports no `tenure.opened`, so whoever may fill the post goes on believing it empty and looking for somebody."""
    holding = {t.subject for t in w.tenures if t.kind == "hold" and t.live}
    for pid in [p for p in w.persons if is_stand_in(p) and p not in holding]:
        w.write("exists", token, lambda pid=pid: w.remove_person(pid), record_kind="Person", fieldname="exists",
                driver="Event", emits="tenure.closed", subject=pid, causes=[ROOT])
    taken = {t.object for t in w.tenures if t.kind == "hold" and (t.live or t.until == w.tick)}
    taken |= {o for e in w.estates.values() if e["tick"] == w.tick for o in e["objects"]}      # one who died this season: their holds have left `w.tenures`
    for oid, off in sorted(w.offices.items()):
        if oid in taken or not kept_by_a_stand_in(off) or waits_on_claim(w, off):      # a dead duke's own town waits on the claim
            continue
        at = _seat_home(w, oid, None)
        if at not in w.rungs or not rung_kind_ascends("person", w.rungs[at].kind):
            continue
        pid, name = stand_in_for(w, off, at)

        def come(pid=pid, name=name, at=at, oid=oid):
            _individuate(w, pid, at)
            w.persons[pid].name = name
            seed_acquaintances(w, [(pid, x) for x in world_q.neighbours(w, pid)])      # they are of the town; it knows them as the next stretch ends (`witness.settled_in`)
            w.add_tenure(Tenure(H(w.world_seed, w.tick, pid, f"hold:{oid}"), pid, oid, "hold", w.tick))
        w.write("exists", token, come, record_kind="Person", fieldname="exists", driver="Event",
                emits="person.individuated", subject=pid, causes=[ROOT])


def _seat_home(w, seat: str, asked_at: Optional[str]) -> Optional[str]:
    """v19 JOINING: WHERE SOMEONE OF A POST'S PLACE STANDS: where they were asked for, if that lies in the post's ground, else the first settlement of it."""
    ground = w.offices[seat].rung if seat in w.offices else None
    if ground is None or (asked_at is not None and ground in ancestry(w, asked_at)):
        return asked_at
    towns = sorted(r for r in descendants(w, ground) if r in w.rungs and w.rungs[r].kind == "settlement")
    return towns[0] if towns else ground


def seed_acquaintances(w, pairs) -> list:
    """WRITE EACH ACQUAINTANCE AS THE HOLDER'S OWN CLAIM (CR-81). For each `(holder, known)` pair the holder's
    ledger takes a truthy `exists:Person` reading of the known person -- the first of `person_q.known_persons`'
    three sources, the carrier CR-03's arm used (observed by `test_cr81_realm_acquaintances.py`):
    no new carrier, no new Claim field, no roster of acquaintances (AX-2). The season it is written in (0 at build), source `firsthand`, at
    `confidence_default`. Returns the claim ids written, in pair order.
    Also what a stand-in for a post knows of its town (`_keep_posts`).
    ⚠ A CLAIM AT `when` 0 RANKS LOWEST UNDER `state/ledgers.py::eviction_key` (`confidence * (when + 1)`), so
    when a ledger reaches `ledger_cap` these are the first claims evicted, and `claim_decay_per_season` wears
    them like any other. Written at build into empty ledgers, they evict nothing then.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the build step] the added claims evict no claim
    the base keeps. ⚠ FALSE ONCE A LEDGER REACHES `ledger_cap`: a base claim ranking below an acquaintance
    claim (a lower `confidence * (when + 1)`) is evicted while the acquaintance claim stays. At the shipped
    `ledger_cap` (CR-82, `ED-IN-0319`) no realm ledger reaches the cap early (`tests/test_cr82_ledger_retention.py`).
    The acquaintance claims fade like any build-time claim: this is the ledger's forgetting rule
    (`state/ledgers.py`, S20/S34) and is not special-cased; a DURABLE acquaintance would need a carrier
    eviction does not reach, which is not ruled and is not built here."""
    written = []
    for who, other in pairs:
        w.persons[who].ledger.append(c := acquaintance(w, who, other))
        written.append(c.id)
    return written


def acquaintance(w, who: str, other: str) -> Claim:
    """THE CLAIM THAT `who` KNOWS `other` by name and face, made this season."""
    return Claim(f"c_acq_{who}_{other}" + (f"_{w.tick}" if w.tick else ""), who, other, KNOWN_PERSON_CLAIM["predicate"], 1, w.tick, "firsthand", w.fixtures.get("confidence_default"), "own")


def _skills_for(w, pid: str, seat) -> dict:
    """WHAT SOMEBODY WHO COMES FORWARD FOR `seat` IS GOOD AT (ED-FA-0158): one or two of the skills the post asks for (`data/rosters.py::post_skills`), more often than not the one its work mostly turns on among them, each at a rank of 1 to
    `Fixtures newcomer_skill`'s first figure, or one above it by its second. For a post that asks for nothing in particular, and at `None` (the control), what the life they have led taught them, one of those the written people have."""
    draw, asked, arm = draw_factory(w.world_seed, lambda: 0), () if seat is None else post_skills(seat.id), w.fixtures.get("newcomer_skill")
    if not asked or arm is None:
        return cast.capability_of({"id": pid, "lifepath": draw(pid, "lifepath").pick(sorted(LIFEPATH_TEMPLATES))}, w.fixtures.get("pool_default"))
    (main, also), (top, chance), d = asked, arm, draw(pid, "newcomer_skill")
    first = main if not also or d.random() < 0.5 else d.pick(also)      # [JUSTIFIED: a coin: as often as not]
    both = d.random() < 0.5 and [s for s in (main, *also) if s != first]      # [JUSTIFIED: a coin: as often as not]
    return {skill: top + 1 if d.random() < chance else d.die(1, top) for skill in (first, *((d.pick(both),) if both else ()))}


def _known_to(w, who, p) -> None:
    """`who` HOLDS WHAT THEY TAKE `p` TO BE GOOD AT, as a housemate does as the world is made (`boot/realm.py::seed_skill_knowledge`, `Fixtures skill_known`): one claim a skill, which may be one off. A secret skill is not among them."""
    known = w.fixtures.get("skill_known")
    for skill, rank in sorted(p.capability.items()) if known is not None else ():
        if not capability(skill).secret:
            said = skill_as_known(draw_factory(w.world_seed, lambda: w.tick)(who.id, f"skill_known:{p.id}:{skill}").random(), rank, known[1])
            who.ledger.append(Claim(H(w.world_seed, w.tick, who.id, f"skill_known:{p.id}:{skill}"), who.id, p.id, CAPABILITY_CLAIM + skill, said, w.tick, "firsthand", w.fixtures.get("confidence_default"), "own"))


def _individuate(w, pid: str, at: str, raiser: Optional[str] = None) -> None:
    # `born`: a person minted now is `age_at_build` old NOW (v9 IN-34); the bare default would be
    # `-age_at_build`, i.e. that old at tick 0, and so older by every season the realm has run.
    # `attributes`: the sheet is drawn by the build's own owner (B01a.02), passed to the constructor and not
    # assigned after it; it is a function of (seed, id, key) and never of the tick of the mint.
    # NAM-1: the id is kept; only the shown name and the descent are the crowd's. No crowd there, the id is the name.
    # `heritage` is so set here as well as at build (`04` §B writes "at world build only"): a constructor argument, as `attributes` is.
    seat = w.offices.get(pid[len(NEWCOMER_PREFIX):].partition("#")[0]) if pid.startswith(NEWCOMER_PREFIX) else None
    crowd = _crowd_at(w, at, church_creed() if seat is not None and is_parish(seat) else None)
    heritage = None if crowd is None else crowd.heritage
    name = pid if heritage is None else _name_of(w.world_seed, pid, heritage)
    taken, n = {p.name for p in w.persons.values()}, 0
    while name in taken and heritage is not None and n < 8:      # [JUSTIFIED: a bound on tries, not a quantity of the game] no two of one full name, while the lists can tell them apart
        n += 1
        name = _name_of(w.world_seed, f"{pid}#{n}", heritage)
    # a patron: they think well of whoever raised them [ASSUMPTION; Jordan to correct: one stance row at the grudge's weight]
    stance = [] if raiser is None else [(raiser, 1.0, w.fixtures.get("field_grudge_weight"))]
    w.persons[pid] = p = Person(pid, name, stance=stance, heritage=heritage, born=w.tick - w.fixtures.get("age_at_build"),
                                attributes=generated_attributes(w.world_seed, pid,
                                                                w.fixtures.get("generated_attribute_range")))
    w.rungs[pid] = Rung(pid, "person")
    w.add_tenure(Tenure(f"t_{pid}_in", pid, at, "contain", w.tick))
    # ED-FA-0141: SOMEBODY WHO COMES FORWARD IS A WHOLE PERSON (a player may one day take them up, ED-WR-0137): they live there, hold the creed of the people they come from, lean as anyone nobody
    # has written does, are good at something (`_skills_for`), and know who rules them. No want is dealt them: a want of a person's own is written, never derived (`data/goals.py::wants_of_rows`).
    if pid.startswith(NEWCOMER_PREFIX):
        w.add_tenure(Tenure(f"t_{pid}_home", pid, at, RESIDE_KIND, w.tick))
        if seat is not None and (house := seat_faction(w, seat.id)) is not None:      # ED-IN-0652: whoever is raised for a house's post is its own
            w.add_tenure(Tenure(f"t_{pid}_member", pid, house, "commit", w.tick))
        p.pursuits = seed_pursuits(w.world_seed, pid, pid)
        p.capability = _skills_for(w, pid, seat)
        if raiser in w.persons:      # ED-FA-0158: whoever sent for them knows what they can do about as well as a housemate would
            _known_to(w, w.persons[raiser], p)
        p.conviction = {} if crowd is None else dict(crowd.conviction)
        p.ledger.extend(world_q.rulers_known(w, pid, at))
