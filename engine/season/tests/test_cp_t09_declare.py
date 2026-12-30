"""B21b.11 (CP-T09-02 (a), AM-F-10, AM-F-11): `declare` -- THE ROW, AND THE WAR ONLY A DECLARATION OPENS.

`declare` is the act of a faction's head, exercised through a seat (WAR/1, v18: `gate.may_declare`): through the one mint `_eff_utter` makes it writes the WAR
Proposition (subject the seat's faction, value the target) and the declarer's own `commit` to it in one write. `world_q.at_war` asks, beside B21's `may_wage`,
that the Proposition's creating Event's causing act is a `declare`. All three drive the built realm, seed 0, forming through `opening_set` and folding through
the shipped `SeasonDriver.resolve`.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.rosters import FACTION_BY_PROP, HEAD_SEAT, SEEN_PREDICATE
from engine.season.epistemic import Seen
from engine.season.data.matrix import WriteClass
from engine.season.decision.choose import _payload_of
from engine.season.decision.options import seat_of
from engine.season.loop.driver import SeasonDriver, mint_token
from ._commit_helpers import commits_at                   # B28.08: a planted `commit` folds at Success (it is drawn)
from engine.season.queries import world_q as Q
from engine.season.state import gate
from engine.season.state.carriers import Act, Claim, Event, Tenure
from engine.season.state.ids import ROOT
from engine.season.harness import probes as P

from .test_in53_vacancy_need import _formed
import pytest
from ._seat_at_success import covenant_at_success, give_at_success, seat_at_success  # noqa: F401  (the fixtures; their reasons are in their module)

pytestmark = pytest.mark.usefixtures("give_at_success")   # B28.02: the hand-over's fold is the question here, not its draw (`_seat_at_success.py`)

OWN, TARGET = "fac_valorsmark", "fac_guilds"


def _fold(w, d, *acts):
    with commits_at():                                   # B28.08: `commit` is drawn; a planted commit is plumbing here, so it folds at Success
        out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _declarer(w, told=True):
    """A Valorsmark member holding a seat whose grant carries `dispatch`, read off `Tenure.granted_acts` and not by `gate.may_wage`. The build has already told every seated person each rostered creed (`seed_creed_news`, B43.08), so
    `told=True` (the default) leaves him as built and adds one more `told` claim naming the target; `told=False` REMOVES the build's creed claims from his ledger,
    so no creed is in his own ledger (`propositions_heard` names none) and `declare` does not form on one."""
    pid = next(p for p in sorted(w.persons)
               if p in Q.members(w, OWN)
               and any(t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts
                       and gate.seat_faction(w, t.object) == OWN for t in w.persons[p].tenures))
    if not told:                                   # B43.08: unhear the creeds the build told every seated person (`seed_creed_news`)
        news = set(w._creed_news)
        w.persons[pid].ledger[:] = [c for c in w.persons[pid].ledger if c.id not in news]
    if told:
        w.persons[pid].ledger.append(Claim(f"c_told_{pid}", pid, TARGET, "proposition.uttered", True, 0, "told", 100, "own", 0, doer="p_npc_052"))
    return pid


def _declare_candidates(w, pid, target):
    q = Q.questions_for(w, w.persons[pid])[0]
    return [c for c in _formed(w, pid, q) if c.verb == "declare" and c.subject == target]


def test_a_seated_muster_holder_declares_and_the_war_is_live():
    """A computed `declare` forms on the target's creed, folds (`war.declared`, no `proposition.uttered`), mints a WAR Proposition between the two factions
    with the declarer's own live `commit`, and `at_war` reads True both ways; the control reads False first. Witnessed, `war.declared` reaches a person who is
    not where the act was done (the realm reach of a `binding_decision` kind)."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w)
    assert Q.at_war(w, OWN, TARGET) is False, "control failed -- a war before any declaration"
    cand = _declare_candidates(w, pid, TARGET)[0]
    out = _fold(w, d, Act("a_decl", pid, "declare", payload=_payload_of(cand), via=seat_of(w.persons[pid], cand)))
    assert [e.kind for e in out] == ["war.declared"], [e.kind for e in out]
    war = [p for p in w.propositions.values() if p.mood == Q.WAR_MOOD]
    assert len(war) == 1 and (war[0].subject, war[0].value) == (OWN, TARGET)
    assert any(t.kind == "commit" and t.object == war[0].id and t.live for t in w.persons[pid].tenures), "the declarer's own commit"
    assert Q.at_war(w, OWN, TARGET) is True and Q.at_war(w, TARGET, OWN) is True
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    here = Q.place_of(w, pid)
    far = [p for p in sorted(w.persons) if p != pid and Q.place_of(w, p) != here
           and any(c.predicate == "war.declared" for c in w.persons[p].ledger)]
    assert far, "no one away from the declarer holds the declaration"


def test_an_utter_of_mood_war_plus_a_commit_is_no_war():
    """THE S2 CONTROL: the same WAR Proposition minted by a plain `utter` and committed to by a seated muster-holder through the real fold is no war --
    `at_war` asks that the creating Event's causing act is a `declare`. The control: the identical chain minted by `declare` is."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w)
    from ._utter_helpers import utter                   # B25.06: `utter` is typed and drawn -- the held claim planted, folded at the undrawn band
    out = utter(w, d, Act("a_utt", pid, "utter", payload={"mood": "WAR", "subject": OWN, "value": TARGET}))
    w.log.extend(out)
    kinds = [e.kind for e in out]
    assert kinds == ["proposition.uttered"], kinds
    kinds = [e.kind for e in _fold(w, d, Act("a_utt_commit", pid, "commit", payload={"subject": "prop:a_utt"}))]
    assert kinds == ["commitment.made"], kinds
    assert Q.at_war(w, OWN, TARGET) is False and Q.at_war(w, TARGET, OWN) is False
    cand = _declare_candidates(w, pid, TARGET)[0]
    _fold(w, d, Act("a_decl", pid, "declare", payload=_payload_of(cand), via=seat_of(w.persons[pid], cand)))
    assert Q.at_war(w, OWN, TARGET) is True


def test_declare_on_his_own_faction_is_refused():
    """`declare.refused`, nothing minted and no commit opened, for the declarer's own faction and for a target that is no rostered faction's Proposition."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w)
    seat = next(t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN)
    before = (len(w.propositions), sum(1 for t in w.tenures if t.kind == "commit"))
    refused = 0
    for n, target in enumerate((OWN, "prop:no_faction")):
        if target not in w.propositions:
            w.propositions[target] = type(w.propositions[OWN])(target, "OUGHT", pid, "a cause", True, 0)
            before = (before[0] + 1, before[1])
        kinds = [e.kind for e in _fold(w, d, Act(f"a_decl_{n}", pid, "declare", payload={"subject": target}, via=seat))]
        assert kinds == ["declare.refused"], (target, kinds)
        refused += 1
    assert refused == 2
    assert (len(w.propositions), sum(1 for t in w.tenures if t.kind == "commit")) == before
    assert Q.at_war(w, OWN, OWN) is False


# --- B21b.12 (CP-T09-02 (b), (c), (d)): THE WAR'S OCCASION, ITS TARGET SET, AND RALLYING --------------------

def _declare(w, d, pid, target=TARGET):
    cand = _declare_candidates(w, pid, target)[0]
    return _fold(w, d, Act(f"a_decl_{pid}", pid, "declare", payload=_payload_of(cand), via=seat_of(w.persons[pid], cand)))


def _wound(w, pid, doer_faction, n):
    """`pid` holds the firsthand claim of one of his own faction's men wounded (`body.changed`) with the `seen.who` pairing naming a member of `doer_faction`: the
    deed `opinion_referents` reads. Returns the doer."""
    victim = [m for m in Q.members(w, OWN) if m != pid][n]       # one victim a wound: two sightings of one man pair no doer (IN-58)
    doer = Q.members(w, doer_faction)[0]
    w.persons[pid].ledger += [
        Claim(f"c_wound_{n}", pid, victim, Q.WOUND_KIND, True, 0, "firsthand", 100, "own", 0, doer=doer),
        Claim(f"c_wound_seen_{n}", pid, victim, SEEN_PREDICATE, Seen(stratum="contested_physical", marks=(), who=doer), 0, "firsthand", 100, "own", 0)]
    return doer


def test_a_wound_by_a_disliked_faction_forms_declare():
    """(b): a seated muster-holder (the declarer, told of no creed) holding the firsthand claim of his man WOUNDED by a member of a faction he reads below
    indifference forms `declare` on that faction's creed, which nothing told him of; the control reads the same man wounded by a faction he favours and forms
    none. Folded, the war is live both ways and a person away from the declarer holds the `war.declared` claim at WITNESS."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w, told=False)
    me = w.persons[pid]
    assert Q.opinion_of(w, me, TARGET) < 0 <= Q.opinion_of(w, me, "fac_varfell"), "the pair is not the one the falsifier needs"
    assert _declare_candidates(w, pid, TARGET) == [], "control failed -- declare forms on an untold creed with no wound"
    _wound(w, pid, "fac_varfell", 0)
    assert _declare_candidates(w, pid, "fac_varfell") == [] and _declare_candidates(w, pid, TARGET) == [], "a wound by a favoured faction raised a creed"
    doer = _wound(w, pid, TARGET, 1)
    assert Q.opinion_referents(w, me, next(c for c in me.ledger if c.id == "c_wound_1"))[0] == doer, "the wound is not one he judges"
    assert _declare_candidates(w, pid, TARGET), "the wound raised no declare"
    out = _declare(w, d, pid)
    assert [e.kind for e in out] == ["war.declared"], [e.kind for e in out]
    assert Q.at_war(w, OWN, TARGET) and Q.at_war(w, TARGET, OWN)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    here = Q.place_of(w, pid)
    assert [p for p in sorted(w.persons) if p != pid and Q.place_of(w, p) != here
            and any(c.predicate == "war.declared" for c in w.persons[p].ledger)], "no one away from the declarer holds the declaration"


def _walk(w, pid):
    """`pid`'s questions' `march` candidates, subject -> the Candidate."""
    return {c.subject: c for q in Q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "march"}


def test_a_live_war_offers_an_enemy_town_the_ledger_never_named():
    """(c): the declarer's seat reaches settlements Hafenmark holds that his ledger never named. With no war none is a `march` target; with the war live `march` forms
    on every one; with every committer released (`at_war` False) the term withdraws."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w, told=True)
    foe = "fac_hafenmark"
    towns = sorted(r.id for r in w.rungs.values() if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == foe
                   and any(gate.purview_reaches(w, w.offices[t.object], r.id) for t in w.persons[pid].tenures
                           if t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts))
    named = Q.ledger_names(w.persons[pid].ledger)
    assert towns and not (set(towns) & named), "the fixture needs enemy towns his ledger never named"
    assert not (set(towns) & set(_walk(w, pid))), "control failed -- a march forms on an enemy town in peacetime"
    seat = next(t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN)
    out = _fold(w, d, Act("a_decl_foe", pid, "declare", payload={"subject": foe}, via=seat))       # he reads Hafenmark above 0: no occasion forms it, the war is the fixture
    assert [e.kind for e in out] == ["war.declared"] and Q.at_war(w, OWN, foe)
    assert set(towns) <= set(Q.war_fields(w, w.persons[pid])), "the war offered not every town the seat reaches"
    assert set(towns) <= set(_walk(w, pid)), "no march forms on an enemy town"
    war = next(x.id for x in w.propositions.values() if x.mood == Q.WAR_MOOD)
    _fold(w, d, Act("a_peace", pid, "release", payload={"subject": war}))
    assert not Q.at_war(w, OWN, foe)
    assert Q.war_fields(w, w.persons[pid]) == () and not (set(towns) & set(_walk(w, pid))), "the town is still offered with every committer released"


def test_a_member_of_either_side_rallies_and_his_commit_does_not_keep_the_war():
    """(d): once a war is declared and witnessed, a person of either party who holds the `war.declared` claim forms `commit` to the war (through
    `propositions_heard`: the claim's subject is the WAR Proposition, so no stamp of its own is needed). Folded, the defender's commit is no war kept alive: the declarer releases and `at_war` reads False with the defender's commit still live
    (he sits in no muster seat, `may_wage`). [ASSUMPTION: names]"""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _declarer(w)
    out = _declare(w, d, pid)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    war = next(x.id for x in w.propositions.values() if x.mood == Q.WAR_MOOD)

    def commit_on_war(p):
        return [c for q in Q.questions_for(w, w.persons[p]) for c in _formed(w, p, q) if c.verb == "commit" and c.subject == war]
    seatless = lambda p: not any(t.kind == "hold" and t.live and gate.MUSTER_ACT in t.granted_acts for t in w.persons[p].tenures)
    holders = [p for p in sorted(w.persons) if p != pid and any(c.predicate == "war.declared" for c in w.persons[p].ledger)]
    defender = next(p for p in holders if Q.faction_holding(w, p) == TARGET and seatless(p))
    ally = next(p for p in holders if Q.faction_holding(w, p) == OWN and seatless(p))
    assert commit_on_war(defender) and commit_on_war(ally), "a member of a party is not rallied"
    c = commit_on_war(defender)[0]
    kinds = [e.kind for e in _fold(w, d, Act("a_rally", defender, "commit", payload=_payload_of(c)))]
    assert kinds == ["commitment.made"], kinds
    assert Q.at_war(w, OWN, TARGET)
    _fold(w, d, Act("a_peace", pid, "release", payload={"subject": war}))
    assert any(t.kind == "commit" and t.object == war and t.live and t.subject == defender for t in w.tenures), "the rally was released with the declarer"
    assert not Q.at_war(w, OWN, TARGET), "a rallying commit kept the war alive"


# --- B21b.14 (CP-T09-03, AM-F-12): ALLIANCE AND PEACE ARE ACTS ON THE WAR -------------------------------------
# The Crown (Valorsmark) declares on Hafenmark; its King mints a `covenant` on the WAR Proposition, `give`s it and the addressee's own `commit` (alliance) or
# `release` (peace) answers it, through `terms_sourced`. Real formation, real fold, WITNESS's content deposit; hand-built only in who holds the seat.

FOE = "fac_hafenmark"


def _war(w, d, faction, foe):
    """A seated muster-holder of `faction` (the first, who is also the maker of the covenants below) declares on `foe`; returns (declarer, war id)."""
    pid = _seated(w, faction)
    seat = next(t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == faction)
    assert [e.kind for e in _fold(w, d, Act("a_decl_war", pid, "declare", payload={"subject": foe}, via=seat))] == ["war.declared"]
    return pid, next(x.id for x in w.propositions.values() if x.mood == Q.WAR_MOOD)


def _crown_war(w, d):
    """The Crown (Valorsmark) declares on Hafenmark."""
    return _war(w, d, OWN, FOE)


def _hand_over(w, d, maker, war, to):
    """`maker` mints a `covenant` on the war through the seat he holds that grants `issue`, stands `to` where he stands and `give`s the instrument; WITNESS deposits
    its content. Returns the dispensation's id."""
    seat = next(t.object for t in w.persons[maker].tenures if t.kind == "hold" and t.live and t.object in w.offices and "issue" in t.granted_acts)
    here = [t.object for t in w.persons[maker].tenures if t.live and t.kind in ("contain", "reside")]
    for t in w.persons[to].tenures:
        if t.live and t.kind in ("contain", "reside"):
            t.object = here[0]
    rec = f"rec:cv_{to}"
    assert [e.kind for e in _fold(w, d, Act(f"cv_{to}", maker, "covenant", via=seat, payload={"subject": war, "to": to}))] == ["covenant.offered"]
    gave = _fold(w, d, Act(f"cvg_{to}", maker, "give", payload={"subject": rec, "to": to}))
    assert [e.kind for e in gave] == ["record.given"], [e.kind for e in gave]
    d.witness(mint_token(w, WriteClass.INTERIOR), gave)
    return rec


def _verbs_on(w, pid, war):
    """Every verb `pid`'s own deliberation forms on the war Proposition."""
    return {c.verb for q in Q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.subject == war}


def _seated(w, faction, exclude=()):
    return next(p for p in sorted(w.persons) if p not in exclude and p in Q.members(w, faction)
                and any(t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts
                        and gate.seat_faction(w, t.object) == faction for t in w.persons[p].tenures))


@pytest.mark.usefixtures("covenant_at_success")      # B28.09: the instrument's drafting is drawn; this test is about what its holder is offered
def test_an_ally_holding_the_crowns_covenant_on_w_commits_and_is_offered_enemy_towns():
    """(1): a seat-holder of a third faction holding a covenant on W minted by a party's seat forms `commit` to W, folds it, and is then at war on the maker's
    side: `side_in` reads the issuing seat's faction and CP-T09-02 (c) offers him the enemy's towns his purview reaches. The fixture is the one the realm's seats
    allow (only the King's seat reaches another faction's towns): Hafenmark declares on Varfell, its Duchess's covenant goes to the King. CONTROL: before the
    instrument, and holding it without accepting, neither; and his own `commit` to W without the instrument reads no side."""
    third, enemy = OWN, "fac_varfell"
    w = build_realm(0)
    d = SeasonDriver(w)
    duchess, war = _war(w, d, FOE, enemy)
    ally = _seated(w, third)
    assert Q.side_in(w, w.persons[ally], war) is None and Q.war_fields(w, w.persons[ally]) == (), "control failed -- a side before any instrument"
    assert Q.side_in(w, w.persons[duchess], war) == FOE, "the declarer is the war's subject"
    _hand_over(w, d, duchess, war, ally)
    assert Q.side_in(w, w.persons[ally], war) == FOE, "the instrument names the maker's seat's faction"
    assert Q.war_fields(w, w.persons[ally]) == (), "holding the instrument without accepting it is no alliance"
    cands = [c for q in Q.questions_for(w, w.persons[ally]) for c in _formed(w, ally, q) if c.verb == "commit" and c.subject == war]
    assert cands, "the addressee formed no commit on W from the held dispensation"
    assert [e.kind for e in _fold(w, d, Act("a_ally", ally, "commit", payload=_payload_of(cands[0])))] == ["commitment.made"]
    towns = Q.war_fields(w, w.persons[ally])
    assert towns and all(Q.holder_faction_of(w, r) == enemy for r in towns), towns
    # CONTROL: the same commit without the instrument -- a third party who rallied by hearsay has no side, and no town.
    w2 = build_realm(0)
    d2 = SeasonDriver(w2)
    _, war2 = _war(w2, d2, FOE, enemy)
    ally2 = _seated(w2, third)
    _fold(w2, d2, Act("a_ally2", ally2, "commit", payload={"subject": war2}))
    assert Q.side_in(w2, w2.persons[ally2], war2) is None and Q.war_fields(w2, w2.persons[ally2]) == ()


def test_a_peace_covenant_held_by_an_enemy_committer_forms_release():
    """(2): a seated Hafenmark committer to W holding the Crown's covenant on W forms `release` on W; folded, his edge closes (`commitment.ended`), and with the
    declarer's own release as well no committer is left and `at_war` reads False. His side is his own faction's (`side_in`), the covenant notwithstanding."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, war = _crown_war(w, d)
    foe = _seated(w, FOE)
    _fold(w, d, Act("a_foe_commit", foe, "commit", payload={"subject": war}))
    assert Q.at_war(w, OWN, FOE) and Q.side_in(w, w.persons[foe], war) == FOE
    _hand_over(w, d, king, war, foe)
    assert Q.side_in(w, w.persons[foe], war) == FOE, "an enemy committer's side is his own"
    cands = [c for q in Q.questions_for(w, w.persons[foe]) for c in _formed(w, foe, q) if c.verb == "release" and c.subject == war]
    assert cands, "the enemy committer formed no release on W"
    kinds = [e.kind for e in _fold(w, d, Act("a_foe_release", foe, "release", payload=_payload_of(cands[0])))]
    assert "commitment.ended" in kinds, kinds
    assert not any(t.kind == "commit" and t.object == war and t.live for t in w.persons[foe].tenures)
    assert Q.at_war(w, OWN, FOE), "the declarer's own commit still keeps the war"
    _fold(w, d, Act("a_king_release", king, "release", payload={"subject": war}))
    assert not Q.at_war(w, OWN, FOE) and not Q.at_war(w, FOE, OWN), "every committer released, the war stands"


def _heads(w, pid):
    """Does `pid` sit in a head seat of a faction he belongs to, or in a muster seat of a headless one? Read off the roster and his Tenures, not by `gate.may_declare`."""
    held = {t.object for t in w.persons[pid].tenures if t.kind == "hold" and t.live}
    return any(HEAD_SEAT[name] in held if (name := FACTION_BY_PROP.get(f)) in HEAD_SEAT else gate.may_wage(w, pid, f)
               for f in Q.own_factions(w, w.persons[pid]))


def test_every_muster_holder_knows_each_rival_creed_at_build():
    """B43.08 (c_war BS-1): `build_realm(0)` at tick 0, untouched -- every holder of a seat whose grant carries `dispatch` (read off
    `Tenure.granted_acts`, not `gate.may_wage`) has heard (`propositions_heard`) the Proposition of each rostered faction the world minted that he
    is not a member of, and `war_targets` names exactly the heard rivals he reads below indifference for the ones who may declare for their faction
    (WAR/1), and nothing for the rest. Before `boot/realm.py::seed_creed_news` no muster-seat holder had heard one. [ASSUMPTION: test name]"""
    w = build_realm(0)
    assert w.tick == 0
    holders = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices
                      and t.subject in w.persons and gate.MUSTER_ACT in t.granted_acts})
    creeds = [f for f in sorted(FACTION_BY_PROP) if f in w.propositions]
    pairs = silent = 0
    for pid in holders:
        p = w.persons[pid]
        heard, mine = Q.propositions_heard(w, p), Q.own_factions(w, p)
        rivals = [f for f in creeds if f not in mine]
        assert rivals and set(rivals) <= set(heard), (pid, sorted(set(rivals) - set(heard)))
        below = [f for f in rivals if Q.opinion_of(w, p, f) < Q.INDIFFERENCE]
        if _heads(w, pid):
            assert list(Q.war_targets(w, p, heard)) == below, (pid, Q.war_targets(w, p, heard), below)
            pairs += len(below)
        else:
            assert Q.war_targets(w, p, heard) == (), (pid, Q.war_targets(w, p, heard))
            silent += len(below)
    assert len(holders) >= 13 and pairs >= 4 and silent >= 4 and pairs + silent >= 13, (len(holders), pairs, silent)


def test_a_grudge_against_a_faction_lowers_the_opinion_of_it():
    """B43.09 (WAR-054, c_war BS-2): a stance row of -2.0 on a FACTION id (what a lost field writes; the build's creed-loyalty row and a loser's morale row are the same
    shape) counts in `opinion_of`'s regard beside the persons he regards. This observes a faction with NO regarded person (`faction_regarded` empty): the head of a faction
    (WAR/1) who reads it at or just above indifference reads it below with the row; with its creed heard, `war_targets` then names it. Control: his reading of every other faction,
    and of this one before the row, is untouched. NOT observed: a faction with a regarded person, where the row joins the mean and, if his existing regard is below
    the row's value, RAISES it. (Before: the pair read equal.)"""
    w = build_realm(0)
    creeds = [f for f in sorted(FACTION_BY_PROP) if f in w.propositions]
    holders = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices
                      and t.subject in w.persons and gate.MUSTER_ACT in t.granted_acts})
    pairs = [(pid, f) for pid in holders for f in creeds
             if f not in Q.own_factions(w, w.persons[pid]) and _heads(w, pid)
             and Q.faction_regarded(w, w.persons[pid], f) == () and Q.members(w, f)
             and Q.INDIFFERENCE <= Q.opinion_of(w, w.persons[pid], f) < 0.08]
    assert pairs, "no head of a faction reads a rival at or just above indifference: the fixture is gone"
    pid, f = pairs[0]
    p = w.persons[pid]
    news = set(w._creed_news)                     # plant the creed explicitly: unhear what the build told him, then tell him this one
    p.ledger[:] = [c for c in p.ledger if c.id not in news]
    p.ledger.append(Claim(f"c_told_{pid}", pid, f, "proposition.uttered", True, 0, "told", 100, "own", 0, doer="p_npc_052"))
    heard = Q.propositions_heard(w, p)
    assert f in heard
    others = {o: Q.opinion_of(w, p, o) for o in creeds if o != f}
    before = Q.opinion_of(w, p, f)
    assert f not in Q.war_targets(w, p, heard), "control failed -- he is already against it"
    p.stance.append((f, -2.0, 1))
    after = Q.opinion_of(w, p, f)
    assert after < before and after < Q.INDIFFERENCE <= before, (before, after)
    assert f in Q.war_targets(w, p, heard), "the grudge is not a motive"
    assert {o: Q.opinion_of(w, p, o) for o in others} == others, "a grudge on one faction moved another's reading"


def test_the_declarer_has_fields_in_his_own_war():
    """B43.10 (GOVERN-048, c_war L7): Varfell's seated muster-holder declares on Valorsmark (a hand-built war); after the declaration `war_fields(declarer)` names
    EVERY settlement Valorsmark holds -- his own faction is a party, so his seat's purview does not thin them (before: ()). A seat of a third faction (Hafenmark's)
    with no covenant on the war still reads (). CONTROL: with a Varfell claim to one Valorsmark town uttered first, the claim branch's target set is that town
    alone where his seat's purview reaches it (it keeps its own conjunct; here it does not, so ()), not all."""
    var, crown = "fac_varfell", OWN
    w = build_realm(0)
    duke = _seated(w, var)
    bystander = _seated(w, FOE)
    towns = sorted(r.id for r in w.rungs.values() if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == crown)
    assert len(towns) > 1 and Q.war_fields(w, w.persons[duke]) == ()
    w2 = build_realm(0)
    claim = type(next(iter(w2.propositions.values())))(Q.claim_id(var, towns[0]), Q.CLAIM_MOOD, var, "claims", towns[0], 0)
    w2.propositions[claim.id] = claim
    for world in (w, w2):
        _war(world, SeasonDriver(world), var, crown)
        assert Q.at_war(world, var, crown)
        assert Q.war_fields(world, world.persons[bystander]) == (), "a third faction's seat read fields in a war it has no covenant on"
    assert Q.war_fields(w, w.persons[duke]) == tuple(towns), "the declarer's own war has not every enemy town for a field"
    foe = w.persons[_seated(w, crown)]                                     # ED-WR-0124: the side declared on, whom nobody has told yet
    assert Q.war_fields(w, foe) == (), "a war they have heard nothing of offered them a march"
    war = next(x.id for x in w.propositions.values() if x.mood == Q.WAR_MOOD and {x.subject, x.value} == {var, crown})
    foe.ledger.append(Claim("c_news", foe.id, war, "war.declared", True, w.tick, "told", 80, "own"))
    assert Q.war_fields(w, foe), "told of the war, they are offered no march in it"
    heir = next(p for p in sorted(Q.members(w, var)) if p != duke and not any(t.kind == "hold" and t.live for t in w.persons[p].tenures))
    for t in [t for t in w.persons[duke].tenures if t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts]:
        t.until = w.tick                                                    # the declaring seat passes to someone nobody has told of the war
        w.add_tenure(Tenure(f"t_heir_{t.object}", heir, t.object, "hold", w.tick, payload=t.payload))
    w.discard_caches()
    assert Q.war_fields(w, w.persons[heir]) == tuple(towns), "the heir of the seat the war was declared through is offered no march in it"
    reached = tuple(towns[0] for t in w2.persons[duke].tenures if t.kind == "hold" and t.live and t.object in w2.offices
                    and gate.MUSTER_ACT in t.granted_acts and gate.purview_reaches(w2, w2.offices[t.object], towns[0]))
    assert Q.war_fields(w2, w2.persons[duke]) == tuple(dict.fromkeys(reached)), "the claim branch's targets moved off the claimed rung its purview reaches"


# --- WAR/1 (v18; `10_decisions.md` V6, approved for now): ONLY THE HEAD OF A FACTION DECLARES WAR --------------------------------------------

CHURCH, CONFESSOR_SEAT = "fac_church_of_solmund", HEAD_SEAT["Church of Solmund"]


def _sitting(w, seat):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat)


def _muster_seats(w, faction):
    """`[(holder, seat)]`: the live, granted muster seats of `faction`, off the Tenures."""
    return sorted((t.subject, t.object) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices
                  and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == faction)


def test_no_holder_of_a_lesser_seat_declares_and_no_occasion_turns_him_to_a_rival():
    """Every man who sits in a muster seat that is not his faction's head seat, and does not head it by another, is refused (`declare.refused`, no war
    Proposition, no `at_war`) on a rival his faction's head is admitted against in the same world; and none of the three occasions names him a creed: the
    creeds he has heard, a wound, a claim he holds. CONTROL: the head, through his own seat, declares, and the occasions name him one."""
    refused = led = called = 0
    for faction, seat in sorted((f, HEAD_SEAT[n]) for f, n in FACTION_BY_PROP.items() if n in HEAD_SEAT):
        w = build_realm(0)
        d = SeasonDriver(w)
        head = _sitting(w, seat)
        lesser = [(p, s) for p, s in _muster_seats(w, faction) if p != head]
        if not lesser:
            continue
        rival = FOE if faction != FOE else OWN
        town = next(r.id for r in w.rungs.values() if r.kind == "settlement" and Q.holder_faction_of(w, r.id) == rival)
        claim = type(w.propositions[OWN])(Q.claim_id(faction, town), Q.CLAIM_MOOD, faction, "claims", town, 0)
        w.propositions[claim.id] = claim
        doer = Q.members(w, rival)[0]
        for who in [head] + [p for p, _ in lesser]:
            edge = next(t for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object == faction)
            w.add_tenure(type(edge)(f"t_claim_{who}", who, claim.id, "commit", w.tick))
            w.persons[who].stance.append((rival, -8.0, 1))
        for n, (pid, s) in enumerate(lesser):
            p = w.persons[pid]
            assert _fold(w, d, Act(f"a_low_{n}", pid, "declare", payload={"subject": rival}, via=s)) and w.log[-1].kind == "declare.refused", (pid, s)
            assert (Q.war_targets(w, p, Q.propositions_heard(w, p)), Q.grievance_creeds(w, p, (doer,)), Q.claim_creeds(w, p)) == ((), (), ()), (pid, s)
            refused += 1
        assert not Q.at_war(w, faction, rival)
        me = w.persons[head]
        assert Q.grievance_creeds(w, me, (doer,)) == (rival,) and Q.claim_creeds(w, me) == (rival,), head
        assert _fold(w, d, Act("a_head", head, "declare", payload={"subject": rival}, via=seat))[0].kind == "war.declared"
        stands = gate.may_wage(w, head, faction)          # A-20: a head who musters nobody only calls
        assert (Q.at_war(w, faction, rival), Q.at_war(w, rival, faction)) == (stands, stands), head
        led += stands
        called += not stands
    assert refused >= 8 and led and called, (refused, led, called)


def test_the_confessor_calls_for_war_and_it_begins_when_a_seat_that_musters_answers():
    """A-20. The Church's head seat grants no `dispatch`, and other seats of the Church do. The Confessor forms `declare` on a rival creed and folds it through
    his own seat: his call is made, no war stands and no trouble opens, and he does not make the same call twice. A holder of a muster seat of the Church hears
    it, forms `commit` on it and folds it: the war stands, and ends when that seat releases it. CONTROL: with every muster seat of the Church empty he is
    refused; released, his call may be made again."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid = _sitting(w, CONFESSOR_SEAT)
    me = w.persons[pid]
    assert not gate.may_wage(w, pid, CHURCH) and _muster_seats(w, CHURCH), "the fixture needs a head who musters nobody and a seat that does"
    assert TARGET in Q.war_targets(w, me, Q.propositions_heard(w, me))
    cand = next(c for q in Q.questions_for(w, me) for c in _formed(w, pid, q) if c.verb == "declare" and c.subject == TARGET)
    assert seat_of(me, cand) == CONFESSOR_SEAT
    out = _fold(w, d, Act("a_decl", pid, "declare", payload=_payload_of(cand), via=seat_of(me, cand)))
    assert [e.kind for e in out] == ["war.declared"]
    civil = lambda: len([t for t in Q.troubles(w) if t.kind == "civil_war" and t.closed is None])
    assert not Q.at_war(w, CHURCH, TARGET) and not Q.at_war(w, TARGET, CHURCH), "a head who musters nobody made a war by himself"
    assert civil() == 0, "the trouble reader and `at_war` disagree"
    assert _fold(w, d, Act("a_twice", pid, "declare", payload={"subject": TARGET}, via=CONFESSOR_SEAT))[0].kind == "declare.refused"
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    judge = next(p for p, _ in _muster_seats(w, CHURCH) if any(c.predicate == "war.declared" for c in w.persons[p].ledger))
    answer = next(c for q in Q.questions_for(w, w.persons[judge]) for c in _formed(w, judge, q) if c.verb == "commit" and c.subject == "prop:a_decl")
    assert _fold(w, d, Act("a_answer", judge, "commit", payload=_payload_of(answer)))[0].kind == "commitment.made"
    assert Q.at_war(w, CHURCH, TARGET) and Q.at_war(w, TARGET, CHURCH) and civil() == 1
    _fold(w, d, Act("a_peace", judge, "release", payload={"subject": "prop:a_decl"}))
    assert not Q.at_war(w, CHURCH, TARGET) and civil() == 0
    _fold(w, d, Act("a_withdraw", pid, "release", payload={"subject": "prop:a_decl"}))
    wagers = [t for t in w.tenures if t.kind == "hold" and t.live and (t.subject, t.object) in _muster_seats(w, CHURCH)]
    for t in wagers:
        t.until = w.tick
    assert _fold(w, d, Act("a_none", pid, "declare", payload={"subject": TARGET}, via=CONFESSOR_SEAT))[0].kind == "declare.refused"
    for t in wagers:
        t.until = None
    assert _fold(w, d, Act("a_anew", pid, "declare", payload={"subject": TARGET}, via=CONFESSOR_SEAT))[0].kind == "war.declared"


def test_a_head_in_custody_declares_nothing():
    """A detained head sits in his seat still and exercises nothing through it (`carriers.in_custody`). CONTROL: the same head, free, may."""
    w = build_realm(0)
    pid = _sitting(w, CONFESSOR_SEAT)
    assert gate.may_declare(w, pid, CHURCH)
    w.add_tenure(Tenure("t_held", pid, CONFESSOR_SEAT, gate.DETAIN_KIND, w.tick))
    assert not gate.may_declare(w, pid, CHURCH)
    assert _fold(w, SeasonDriver(w), Act("a_held", pid, "declare", payload={"subject": OWN}, via=CONFESSOR_SEAT))[0].kind == "declare.refused"


def test_a_duchess_who_inherits_the_throne_declares_for_the_crown():
    """Succession opens a `hold` and no membership. The Duchess of Hafenmark on the throne heads the Crown: she is turned to the rivals she dislikes, declares
    through `off_king`, and the war is the Crown's; the marshal under her still may not. CONTROL: before the throne passes she may not declare for the Crown."""
    w = build_realm(0)
    d = SeasonDriver(w)
    throne, duchess = HEAD_SEAT["Valorsmark"], _sitting(w, HEAD_SEAT["Hafenmark"])
    assert not gate.may_declare(w, duchess, OWN)
    for t in w.persons[_sitting(w, throne)].tenures:
        if t.kind == "hold" and t.object == throne:
            t.until = w.tick
            w.add_tenure(Tenure("t_heir", duchess, throne, "hold", w.tick, payload=t.payload))
    assert duchess not in Q.members(w, OWN) and set(Q.declares_for(w, w.persons[duchess])) == {OWN, FOE}
    assert not {OWN, FOE} & set(Q.war_targets(w, w.persons[duchess], Q.propositions_heard(w, w.persons[duchess])))
    marshal, seat = next((p, s) for p, s in _muster_seats(w, OWN) if p != duchess)
    assert _fold(w, d, Act("a_low", marshal, "declare", payload={"subject": TARGET}, via=seat))[0].kind == "declare.refused"
    assert _fold(w, d, Act("a_heir", duchess, "declare", payload={"subject": TARGET}, via=throne))[0].kind == "war.declared"
    assert Q.at_war(w, OWN, TARGET) and not Q.at_war(w, FOE, TARGET)


def test_a_faction_with_no_head_seat_goes_to_war_by_any_member_who_wages():
    """Altonia has no head seat authored: its one muster-holder declares, and the war stands. A member of it who sits in no such seat does not."""
    w = build_realm(0)
    d = SeasonDriver(w)
    faction = "fac_altonia"
    assert FACTION_BY_PROP[faction] not in HEAD_SEAT
    pid, seat = _muster_seats(w, faction)[0]
    unseated = next(p for p in sorted(Q.members(w, faction)) if p != pid)
    assert gate.may_declare(w, pid, faction) and not gate.may_declare(w, unseated, faction)
    assert _fold(w, d, Act("a_decl", pid, "declare", payload={"subject": OWN}, via=seat))[0].kind == "war.declared"
    assert Q.at_war(w, faction, OWN)


# --- v19 WAR'S HEIRS (WAR-009): a war passes to whoever takes the declaring seat, or closes with nobody left to wage it -------------

def _troubled(w):
    """The wars the trouble list holds open."""
    return [t for t in Q.troubles(w) if t.kind in ("civil_war", "foreign_war") and t.closed is None]


def _vacate(w, pid, seat):
    """Close `pid`'s `hold` on `seat` by hand; returns the edge (its `payload` is the seat's grant)."""
    edge = next(t for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object == seat)
    edge.until = w.tick
    return edge


def _depose(w, pid, seat):
    """`pid` loses `seat` and every other muster seat of the Crown they hold (one kept would keep them waging); returns the edge on `seat`."""
    for t in w.persons[pid].tenures:
        if t.kind == "hold" and t.live and t.object in w.offices and t.object != seat and gate.MUSTER_ACT in t.granted_acts and gate.seat_faction(w, t.object) == OWN:
            t.until = w.tick
    return _vacate(w, pid, seat)


def _seat_an_heir(w, seat, edge, exclude):
    seated = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    heir = next(p for p in sorted(w.persons) if p not in seated | set(exclude) and not w.persons[p].is_cohort)
    w.add_tenure(Tenure(f"t_heir_{seat}", heir, seat, "hold", w.tick, payload=edge.payload))
    return heir


def _both(w, value):
    """`at_war` and the trouble list, which must agree."""
    assert Q.at_war(w, OWN, FOE) is value and len(_troubled(w)) == int(value), (Q.at_war(w, OWN, FOE), _troubled(w))


def _case_the_heir_of_a_deposed_declarer():
    """The declarer loses the seat: with nobody in it the war is closed in both readings; an heir seated on it is at war, one trouble and the same one. CONTROL:
    closing a seat that is not the declaring seat changes nothing."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid, war = _crown_war(w, d)
    seat = Q._creating_act(w, war).via
    _both(w, True)
    other = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.subject != pid and t.object != seat)
    other.until = w.tick
    _both(w, True)
    other.until = None
    opened = _troubled(w)[0].opened
    edge = _depose(w, pid, seat)
    _both(w, False)
    _seat_an_heir(w, seat, edge, (pid,))
    _both(w, True)
    assert _troubled(w)[0].opened == opened and len([t for t in Q.troubles(w) if t.kind == "civil_war"]) == 1


def _case_the_heir_of_a_dead_declarer():
    """The declarer dies: closed in both until the seat is taken, then the heir is at war."""
    from .test_cp_t02_06_continuations import _kill
    w = build_realm(0)
    d = SeasonDriver(w)
    pid, war = _crown_war(w, d)
    seat = Q._creating_act(w, war).via
    edge = next(t for t in w.persons[pid].tenures if t.kind == "hold" and t.live and t.object == seat)
    _kill(w, pid)
    _both(w, False)
    _seat_an_heir(w, seat, edge, ())
    _both(w, True)


def _case_a_peace_before_the_seat_passed():
    """The declarer releases his word while seated, then loses the seat: the heir inherits no war."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid, war = _crown_war(w, d)
    seat = Q._creating_act(w, war).via
    _fold(w, d, Act("a_peace", pid, "release", payload={"subject": war}))
    _both(w, False)
    edge = _depose(w, pid, seat)
    _seat_an_heir(w, seat, edge, (pid,))
    _both(w, False)


def _case_the_heir_gives_it_up():
    """The heir joins the war he inherited and releases his word: it ends for the seat, so it does not stand again while they sit."""
    w = build_realm(0)
    d = SeasonDriver(w)
    pid, war = _crown_war(w, d)
    seat = Q._creating_act(w, war).via
    heir = _seat_an_heir(w, seat, _depose(w, pid, seat), (pid,))
    _both(w, True)
    assert _fold(w, d, Act("a_join", heir, "commit", payload={"subject": war}))[0].kind == "commitment.made"
    assert "commitment.ended" in [e.kind for e in _fold(w, d, Act("a_quit", heir, "release", payload={"subject": war}))]
    _both(w, False)


def _case_a_newer_declaration_after_the_seats_emptied():
    """The head declared through a second seat and lost both; their successor declares again and makes peace. The heir of the second seat brings back no war."""
    w = build_realm(0)
    d = SeasonDriver(w)
    throne, other = HEAD_SEAT["Valorsmark"], "off_duke_valorsmark"
    king = _sitting(w, throne)
    assert _fold(w, d, Act("a_first", king, "declare", payload={"subject": FOE}, via=other))[0].kind == "war.declared"
    edge, crown = _vacate(w, king, other), _vacate(w, king, throne)
    successor = _seat_an_heir(w, throne, crown, (king,))
    assert _fold(w, d, Act("a_second", successor, "declare", payload={"subject": FOE}, via=throne))[0].kind == "war.declared"
    _fold(w, d, Act("a_done", successor, "release", payload={"subject": "prop:a_second"}))
    _seat_an_heir(w, other, edge, (king, successor))
    _both(w, False)


def _claim(w, d, throne, n):
    """A living holder of a title that claims `throne` takes it by a real `succeed`; returns them."""
    heir = next(p for p in sorted(w.persons) if throne in gate.claimable_seats(w, p, {t.object for t in w.seat_holds(p)}))
    kinds = [e.kind for e in _fold(w, d, Act(f"a_claim{n}", heir, "succeed", payload={"subject": throne}))]
    assert "succession.claimed" in kinds, kinds
    return heir


def _case_dated_by_the_last_holder():
    """The king dies in season 0; the heir claims by `succeed` in season 2, gives their word and it is one war; they die in season 7: it closes in season 7, not 0.
    Then, in a second world, the heir makes peace before dying and the next heir inherits no war."""
    from .test_cp_t02_06_continuations import _kill
    throne = HEAD_SEAT["Valorsmark"]
    for peace in (False, True):
        w = build_realm(0)
        d = SeasonDriver(w)
        king = _sitting(w, throne)
        assert _fold(w, d, Act("a_decl", king, "declare", payload={"subject": FOE}, via=throne))[0].kind == "war.declared"
        _kill(w, king)
        _both(w, False)
        w.tick = 2
        heir = _claim(w, d, throne, 1)
        _both(w, True)
        w.tick = 3
        assert "commitment.made" in [e.kind for e in _fold(w, d, Act("a_join", heir, "commit", payload={"subject": "prop:a_decl"}))]
        assert len([t for t in Q.troubles(w) if t.kind == "civil_war"]) == 1, "a heir's word split one war in two"
        if peace:
            w.tick = 4
            _fold(w, d, Act("a_quit", heir, "release", payload={"subject": "prop:a_decl"}))
            _both(w, False)
        w.tick = 7
        _kill(w, heir)
        _both(w, False)
        (row,) = [t for t in Q.troubles(w) if t.kind == "civil_war"]
        assert row.closed_season == (4 if peace else 7), row
        _claim(w, d, throne, 2)
        _both(w, not peace)


def _case_a_newer_declaration_during_custody():
    """A detained declarer's war is off, the enemy declares, the declarer is freed: one war stands for the pair, not two."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, duchess = _sitting(w, HEAD_SEAT["Valorsmark"]), _sitting(w, HEAD_SEAT["Hafenmark"])
    assert _fold(w, d, Act("a_first", king, "declare", payload={"subject": FOE}, via=HEAD_SEAT["Valorsmark"]))[0].kind == "war.declared"
    held = Tenure("t_held", king, HEAD_SEAT["Valorsmark"], gate.DETAIN_KIND, w.tick)
    w.add_tenure(held)
    assert not Q.at_war(w, OWN, FOE)
    assert _fold(w, d, Act("a_back", duchess, "declare", payload={"subject": OWN}, via=HEAD_SEAT["Hafenmark"]))[0].kind == "war.declared"
    held.until = w.tick
    assert Q.war_between(w, OWN, FOE).id == "prop:a_back" and len(_troubled(w)) == 1, _troubled(w)


def _case_a_declarer_arrested():
    """The declarer is taken and an `arrest.made` Event records it (a restraint of its own, no part of the war): both readings say no war while they are held."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, duchess = _sitting(w, HEAD_SEAT["Valorsmark"]), _sitting(w, HEAD_SEAT["Hafenmark"])
    assert _fold(w, d, Act("a_first", king, "declare", payload={"subject": FOE}, via=HEAD_SEAT["Valorsmark"]))[0].kind == "war.declared"
    w.tick = 1
    w.add_tenure(Tenure("t_taken", king, HEAD_SEAT["Valorsmark"], gate.DETAIN_KIND, w.tick))
    w.log.append(Event("e_taken", "arrest.made", [P.apparatus_receipt(w, "t_taken", "set", "Tenure", "since")], [ROOT], w.tick))
    _both(w, False)


def _case_left_once():
    """The Duchess declares, resigns her only muster seat in season 2 and dies in season 6: the war closed in season 2 and stays dated there."""
    from .test_cp_t02_06_continuations import _kill
    w = build_realm(0)
    d = SeasonDriver(w)
    seat = HEAD_SEAT["Hafenmark"]
    duchess = _sitting(w, seat)
    assert _fold(w, d, Act("a_decl", duchess, "declare", payload={"subject": OWN}, via=seat))[0].kind == "war.declared"
    w.tick = 2
    assert "tenure.closed" in [e.kind for e in _fold(w, d, Act("a_resign", duchess, "release", payload={"subject": seat}))]
    _both(w, False)
    w.tick = 6
    _kill(w, duchess)
    (row,) = [t for t in Q.troubles(w) if t.kind == "civil_war"]
    assert row.closed_season == 2, row


# The WAR'S HEIRS cases above, one test per rule.

def test_a_war_passes_with_the_declaring_seat_and_is_off_while_nobody_can_wage_it():
    for case in (_case_the_heir_of_a_deposed_declarer, _case_the_heir_of_a_dead_declarer, _case_a_declarer_arrested):
        case()


@pytest.mark.usefixtures("seat_at_success")
def test_a_war_given_up_or_ended_stays_ended_and_keeps_its_season():
    for case in (_case_a_peace_before_the_seat_passed, _case_the_heir_gives_it_up, _case_dated_by_the_last_holder, _case_left_once):
        case()


def test_one_war_stands_for_a_pair():
    for case in (_case_a_newer_declaration_after_the_seats_emptied, _case_a_newer_declaration_during_custody):
        case()
