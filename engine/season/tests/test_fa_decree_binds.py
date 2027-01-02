"""`06_FA_decree_binds` (V12 B21.17, B21.18, then B21.22, B21.23) -- A DECREE IS PROCLAIMED: whoever learns that a writ was
made by `issue` holds its terms (ruling A-21), while a covenant's counterparty learns them only from the paper.

B21.18 (edit 2): `loop/witness.py::addressee_reads` reads `rosters.yaml: proclaimed` (`data/rosters.py::PROCLAIMED`) beside
`read_to_addressee`, both qualified by the verb of the Record's creating act (`queries/world_q.py::minting_verb`), so WITNESS's
fourth deposit gives `content:dispensation` to every witness of an `issue` (the chronicle channel's `told_by` witnesses
included: they learn the terms with the news) and to nobody new for a `covenant`. The told branch (a `tell` of a proclaimed
Record) deposits the terms as a second told claim on the same telling. Every test drives a hand-built world (`tiny_world` via
`test_in12_covenant._world`) through the real fold (`SeasonDriver.resolve`) and the real WITNESS.

MUTATIONS, run once at B21.18's build (receipt; not kept): the `PROCLAIMED` branch dropped from `addressee_reads` -> the
bystander test RED; the verb qualifier dropped (`rec.kind in PROCLAIMED`) -> the covenant test RED; the told branch's second
claim dropped -> the hearer test RED.
"""

from __future__ import annotations

import pytest

from ._commit_helpers import answers_at                  # B28.03: an answer to a writ, folded at a planted band
from ..data.matrix import WriteClass
from ..data.rosters import RECORD_CONTENT, check_record_verb_rosters
from ..data.verbs import VERB_TABLE
from ..loop import witness as WIT
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import addressed_to, said_of
from ..state.carriers import Act, Claim, Event, Office, Tenure
from ..gaps import Unspecified
from ..seam import Resolution
from ..state.ids import H
from .test_in10_record_operands import _resolve
from ._seat_at_success import give_at_success  # noqa: F401  (the fixtures; their reasons are in their module)
from .test_in12_covenant import DUKE, OTHER, SEAT, _covenant, _utter, _world
from .test_in53_vacancy_need import _formed
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture; its reason is in its module)

pytestmark = [pytest.mark.usefixtures("writ_at_success"), pytest.mark.notice_off]   # B21.56: the decree's reach and answers are the fold's; the draw is D3's test

_CONTENT = RECORD_CONTENT["predicate"]
BYSTANDERS = ("p_low", "p_mid", "p_other")      # neither the issuer, nor the writ's addressee (`OTHER`)




def _issue(w, d, key="fa_is", witness=True):
    """`DUKE`, through his seat, issues a writ on `S` (whose grain he holds a claim of: the `terms` conjunct) to `OTHER`."""
    w.persons[DUKE].ledger.append(Claim(f"c_{key}", DUKE, "S", "stores:grain", 8, 0, "firsthand", 100, "own"))
    out = _resolve(w, d, Act(id=key, actor=DUKE, verb="issue", via=SEAT, payload={"subject": "S", "to": OTHER}))
    assert [e.kind for e in out] == ["dispensation.issued"], [e.kind for e in out]
    if witness:
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w.records[f"rec:{key}"]


def _content(w, pid, rec):
    return [c for c in w.persons[pid].ledger if c.subject == rec.id and c.predicate == f"{_CONTENT}:{rec.kind}"]


def _witnessed(w, pid, rec, kind):
    return any(c.subject == rec.id and c.predicate == kind for c in w.persons[pid].ledger)


def test_a_bystander_who_witnessed_the_issue_holds_its_terms():
    """A-21: a person who learns a decree was issued holds its terms, though it names him nowhere and he holds no paper."""
    w, d = _world()
    rec = _issue(w, d)
    said = WIT.content_value(rec.subject_matter)
    checked = 0
    for pid in BYSTANDERS:
        assert not addressed_to(rec.subject_matter, pid) and world_q.hold_force(w, rec.id).subject != pid
        assert _witnessed(w, pid, rec, "dispensation.issued"), f"{pid} did not witness the issue: the fixture moved"
        got = _content(w, pid, rec)
        assert [c.value for c in got] == [said], (pid, got)
        assert got[0].source == "told_by", "the chronicle's witness learns the terms with the news, at its source"
        checked += 1
    assert checked >= 3


@pytest.mark.usefixtures("give_at_success")      # B28.09, B28.02: the drafting and the following hand-over are drawn; this test is about who learns its terms
def test_a_covenant_is_read_by_its_two_parties_alone():
    """D-U1-05's falsifier: `covenant` mints a `dispensation` through `issue`'s body and proclaims nothing: its terms reach the counterparty because the paper passes into his hand where he
    stands (v19 AGREEMENTS) and its maker, who wrote them, and no bystander (A-21 keeps covenants in person)."""
    w, d = _world()
    prop = _utter(w, d)
    out = _resolve(w, d, _covenant(prop))
    out += _resolve(w, d, Act(id="cv_g", actor=DUKE, verb="give", payload={"subject": "rec:cv_c", "to": OTHER}))      # the maker's hand-over, the next act of the meeting
    assert [e.kind for e in out] == ["covenant.offered", "record.given"]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    rec = w.records["rec:cv_c"]
    assert rec.kind == "dispensation" and addressed_to(rec.subject_matter, OTHER)
    checked = 0
    for pid in (OTHER, *BYSTANDERS):
        if pid == OTHER:
            assert _witnessed(w, pid, rec, "covenant.offered"), "the counterparty did not witness: the fixture moved"
        assert bool(_content(w, pid, rec)) == (pid == OTHER), pid
        checked += 1
    assert checked >= 4
    assert _content(w, DUKE, rec), "the maker knows what he wrote"


def _tell_the_issue(w, d, rec, hearer="p_low"):
    """`DUKE` tells what he holds of `rec` (that it was issued, and nothing of its terms) to `hearer`, knotted to him; the
    issue itself was not witnessed, so the telling is the only way `hearer` learns of it."""
    w.add_tenure(Tenure("t_knot_fa18", DUKE, hearer, "knot", since=0))
    teller = w.persons[DUKE]
    teller.ledger.append(Claim("c_fa18_iss", DUKE, rec.id, "dispensation.issued", True, w.tick, "firsthand", 100, "own"))
    said = said_of(teller.ledger, rec.id, w.fixtures)
    assert said is not None and said.predicate == "dispensation.issued", said
    act = Act(id="a_tell_fa18", actor=DUKE, verb="tell", payload={"subject": rec.id, "said": said})
    w.acts.append(act)
    ev = Event(H(w.world_seed, w.tick, DUKE, f"ev:news.told:{act.id}"), "news.told", [], [act.id], w.tick, "Success", ())
    w.log.append(ev)
    d.act_of[ev.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), [ev])


def test_a_hearer_told_of_the_issue_holds_its_terms():
    """The told branch: a person TOLD that a decree was issued holds its terms, as a told claim on the same telling."""
    w, d = _world()
    rec = _issue(w, d, witness=False)
    _tell_the_issue(w, d, rec)
    told = [c for c in w.persons["p_low"].ledger if c.subject == rec.id and c.source == "told_by"]
    assert {c.predicate for c in told} >= {"dispensation.issued"}, "the telling reached no one: the fixture moved"
    got = _content(w, "p_low", rec)
    assert [(c.value, c.source, c.chain) for c in got] == [(WIT.content_value(rec.subject_matter), "told_by", (DUKE,))], got






# B21.22 (edit 3): WHO IS OFFERED THE ANSWER -- `world_q.writs_addressed`, the writs a person holds addressed to him OR
# whose terms his own ledger holds naming him, where the issuing seat commands him (A-22), less those he answered.

THREE = ("comply", "evade / defy", "construe")
EMITS = {"comply": "compliance.given", "evade / defy": "compliance.withheld", "construe": "terms.construed"}


def _offered(w, pid, rid):
    """The answers formed on `rid` over every question `pid` is asked (`opening_set`, the real formation)."""
    return {c.verb for q in world_q.questions_for(w, w.persons[pid])
            for c in _formed(w, pid, q) if c.verb in THREE and c.subject == rid}


def test_an_addressee_takes_one_answer_to_a_writ():
    """B43.11 (ED-FA-0059): `opening_set` forms `comply`, `evade / defy` and `construe` on one writ (the test after it), the ranker's list (the player's sheet) holds all three, and the
    scenes `release` packs from it carry ONE answer, the first in his sampled order, and `construe` (a reading) beside it (ORDERS/3: a reading that may be impossible never displaces the answer): so no man complies and defies the one writ in one deliberation, whether
    the automated chooser or a player who named both packs it. CONTROL: the ranker's own list holds both answers. Drawn per candidate, so the order is the sampler's and not the score's."""
    from random import Random
    from engine.season.decision import assemble
    from ..decision.choose import make_ranker, release
    w, d = _issue_scene()
    rec = w.persons[OTHER]
    rid = w.records["rec:fa_is"].id
    answers, checked = {"comply", "evade / defy"}, 0
    for q in world_q.questions_for(w, rec):
        ranked = make_ranker(w.fixtures, draw=lambda pid, purpose: Random(f"{pid}{purpose}"))(rec, assemble(rec, q, 12))
        whole = [c.verb for c in ranked if c.subject == rid and c.verb in THREE]
        if not whole:
            continue
        own = [a.verb for sc in release(rec, ranked, 99, w.fixtures, lambda *a: "_".join(a), q) for a in sc.acts if a.payload and a.payload.get("subject") == rid and a.verb in answers]
        assert len(own) <= 1, own   # the computed person's own packing, which may leave both out where he leans to neither
        ranked.leans = None         # v17 M.C: packed as a player's own pick is, so that what he does not lean to is not left out before the rule under test is asked
        scenes = release(rec, ranked, 99, w.fixtures, lambda *a: "_".join(a), q)
        packed = [a.verb for sc in scenes for a in sc.acts if a.payload and a.payload.get("subject") == rid and a.verb in THREE]
        assert set(whole) == set(THREE), whole
        assert [v for v in packed if v in answers] == [next(v for v in whole if v in answers)] and "construe" in packed, (whole, packed)
        checked += 1
    assert checked >= 1


def test_a_reading_and_an_answer_to_one_order_never_share_a_scene():
    """ORDERS/3: `construe` answers an order when it wins, and one scene folds before anything in it is witnessed, so a reading packed beside an obeying or a defying of the same order let both stand
    (60 of 400 draws before the packer split them). Over 100 drawn orders the two are never in one scene. CONTROL: in some of them both are packed, so the split is what is observed;
    and once the reading has won, the obeying is refused, the next day of the same stretch and after it is witnessed."""
    from random import Random
    from engine.season.decision import assemble
    from ..decision.choose import make_ranker, release
    w, d = _construe_scene()
    p, rid, both = w.persons[OTHER], "rec:fa_is", 0
    q = world_q.questions_for(w, p)[0]
    for seed in range(100):
        ranked = make_ranker(w.fixtures, draw=lambda pid, purpose: Random(f"{seed}{pid}{purpose}"))(p, assemble(p, q, 12))
        scenes = [[a.verb for a in sc.acts if (a.payload or {}).get("subject") == rid and a.verb in THREE] for sc in release(p, ranked, 5, w.fixtures, lambda *a: "_".join(a), q)]
        assert all(len(verbs) <= 1 for verbs in scenes), (seed, scenes)
        both += sum(len(verbs) for verbs in scenes) == 2
    assert both >= 10, both
    out = _resolve(w, d, Act(id="a2", actor=OTHER, verb="construe", payload={"subject": rid}))    
    assert out[0].kind == "terms.construed", [e.kind for e in out]
    w.log.extend(e for e in out if e not in w.log)          # v17 M.C: the day's Events are logged at its end, and witnessed only when the stretch ends
    with answers_at():
        assert [e.kind for e in _resolve(w, d, Act(id="fa_next_day", actor=OTHER, verb="comply", payload={"subject": rid}))] == ["compliance.impossible"]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    with answers_at():
        assert [(e.kind, e.degree) for e in _resolve(w, d, Act(id="fa_then", actor=OTHER, verb="comply", payload={"subject": rid}))] == [("compliance.impossible", None)]


def test_an_addressee_is_offered_comply_defy_construe():
    """A-21 with A-22: the addressee witnessed the issue, holds its terms and no paper, and the issuing seat commands
    him (an unseated man in its land): he is offered all three answers. CONTROL: the issuer, who holds the paper and the
    terms and is not its addressee, is offered none."""
    w, d = _issue_scene()
    rec = w.records["rec:fa_is"]
    assert world_q.hold_force(w, rec.id).subject == DUKE and _content(w, OTHER, rec), "fixture: terms without paper"
    assert world_q.commands(w, DUKE, SEAT, OTHER), "fixture: the seat commands the addressee"
    assert world_q.writs_addressed(w, w.persons[OTHER]) == (rec.id,)
    assert _offered(w, OTHER, rec.id) == set(THREE)
    assert world_q.writs_addressed(w, w.persons[DUKE]) == () and not _offered(w, DUKE, rec.id)


def _issue_scene():
    w, d = _world()
    _issue(w, d)
    return w, d


GRAIN_TERMS = "prop:fa_terms"      # B25.16: the OUGHT a construable writ carries (`_eff_issue`'s `terms`: the Proposition the act names)


def _construe_scene():
    """B25.16 (S2B §2): `construe` forms only where its reader reads the writ's terms otherwise (`reads_otherwise`), so its arm is `_issue_scene` with the writ
    issued on a Proposition of the grain (the Duke holding a claim of it: `issue`'s `terms` conjunct) and the addressee holding another value of that cell."""
    from ..state.carriers import Proposition
    w, d = _world()
    w.propositions[GRAIN_TERMS] = Proposition(GRAIN_TERMS, "OUGHT", "S", "stores:grain", 8, 0)
    w.persons[DUKE].ledger.append(Claim("c_fa_terms", DUKE, GRAIN_TERMS, "seen", True, 0, "firsthand", 100, "own"))
    out = _resolve(w, d, Act(id="fa_is", actor=DUKE, verb="issue", via=SEAT, payload={"subject": GRAIN_TERMS, "to": OTHER}))
    assert [e.kind for e in out] == ["dispensation.issued"], [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    w.persons[OTHER].ledger.append(Claim("c_fa_other", OTHER, "S", "stores:grain", 2, w.tick, "seen", 80, "own"))
    return w, d


def test_writs_addressed_nets_an_answered_writ():
    """Edit 3's third clause: an addressee who has complied or withheld compliance (a claim of his own doing on the writ,
    in his own ledger), or read it his own way and won (ORDERS/3), is not offered the writ again. CONTROL:
    a witnessed answer on the same writ (the claim, no `doer`) leaves the writ offered."""
    cases = [("comply", True), ("evade / defy", True), ("construe", True)]

    def check(verb, netted):
        w, d = _issue_scene() if verb != "construe" else _construe_scene()
        rec, other = w.records["rec:fa_is"], w.persons[OTHER]
        other.ledger.append(Claim("c_seen_answer", OTHER, rec.id, EMITS["comply"], True, w.tick, "firsthand", 100, "own"))
        assert world_q.writs_addressed(w, other) == (rec.id,), "a witnessed answer is not his own"
        with answers_at():                     # B28.03: the answer is drawn; the netting is read here, so it folds at Success (`construe` is not drawn)
            out = _resolve(w, d, Act(id="a2" if verb == "construe" else "fa_ans", actor=OTHER, verb=verb, payload={"subject": rec.id}))
        assert verb != "construe" or out[0].kind == "terms.construed", [e.kind for e in out]
        answered = EMITS[verb]
        assert answered in [e.kind for e in out] and answered in VERB_TABLE[verb].emits, [e.kind for e in out]
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        # B25.16: a construal's Event names the reading he minted where it took (the deposit is about it and about him), never only the writ
        about = (rec.id,) if verb != "construe" else (rec.id, "prop:a2", OTHER)
        assert any(c.subject in about and c.predicate == answered and c.doer == OTHER for c in other.ledger), \
            "WITNESS deposited no claim of his own answer: the fixture moved"
        assert world_q.writs_addressed(w, other) == (() if netted else (rec.id,))
        assert bool(_offered(w, OTHER, rec.id)) is not netted

    failures = []
    for case in cases:
        try:
            check(*case)
        except (AssertionError, pytest.fail.Exception) as exc:
            failures.append(f"{case!r}: {exc}")
    assert not failures, failures


def test_a_bystander_is_offered_nothing():
    """The B10-05 close's defect must not return under A-21: each bystander witnessed the issue, holds the
    `content:dispensation` claim and is a man the issuing seat commands, yet is not the writ's addressee -- so
    `writs_addressed` is empty for him and no answer forms."""
    w, d = _issue_scene()
    rec = w.records["rec:fa_is"]
    checked = 0
    for pid in BYSTANDERS:
        assert _content(w, pid, rec) and world_q.commands(w, DUKE, SEAT, pid), f"{pid}: the fixture moved"
        assert world_q.writs_addressed(w, w.persons[pid]) == (), pid
        assert not _offered(w, pid, rec.id), pid
        checked += 1
    assert checked >= 3


def test_a_writ_to_the_issuers_superior_forms_no_comply():
    """A-22: a writ whose addressee the issuing seat does not command is a petition to him, not an order. The addressee,
    commanded while unseated, takes the Crown (a seat the Duke's may not revoke): the writ he knows of now forms no
    answer. CONTROL: the same writ before he is seated is offered."""
    w, d = _issue_scene()
    rec, other = w.records["rec:fa_is"], w.persons[OTHER]
    assert world_q.writs_addressed(w, other) == (rec.id,), "control: commanded, the writ is his to answer"
    w.offices["off_crown"] = Office("off_crown", "King", "R", ["confer", "revoke"], faction="Valorsmark")
    w.add_tenure(Tenure("t_fa_crown", OTHER, "off_crown", "hold", since=w.tick))
    assert not world_q.commands(w, DUKE, SEAT, OTHER), "fixture: the Duke's seat commands the King"
    assert world_q.writs_addressed(w, other) == ()
    assert not _offered(w, OTHER, rec.id)


# B21.23 (edit 4): SUSPICION IS A FOLD, AND DEFIANCE OPENS THE ISSUER'S RECALL -- `person_q.suspicions` counts the seasons in
# which the writ-maker's own ledger holds a withheld answer, less those he holds only a given one (E11), floored at zero, and
# `world_q.recalls` names the defier and his seats `may_revoke` admits once it reaches `Fixtures recall_suspicion`.

STEWARD = "off_steward"
DEFY, COMPLY = "evade / defy", "comply"


def _recall_scene():
    """The Duke's seat on the rung above a Steward's, in his faction (`rung_above_same_faction`), and `OTHER` the Steward."""
    w, d = _world()
    w.offices[STEWARD] = Office(STEWARD, "Steward", "S", ["issue"], faction="Valorsmark", revocation="rung_above_same_faction")
    w.add_tenure(Tenure("t_fa_stw", OTHER, STEWARD, "hold", since=w.tick))
    assert world_q.may_revoke(w, DUKE, SEAT, w.offices[STEWARD]), "fixture: the Duke's seat may strip the Steward's"
    return w, d


def _season(w, d, season, *answers):
    """One season: the Duke issues a writ to `OTHER` for each answer, and `OTHER` answers it (`comply` or `evade / defy`)."""
    w.tick = season
    for n, verb in enumerate(answers):
        key = f"fa_s{season}_{n}"
        rec = _issue(w, d, key=key)
        with answers_at():                 # B28.03: the answer is drawn; the suspicion it feeds is read here, so it folds at Success
            out = _resolve(w, d, Act(id=f"{key}_ans", actor=OTHER, verb=verb, payload={"subject": rec.id}))
        assert EMITS[verb] in [e.kind for e in out], [e.kind for e in out]
        d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _recall_named(w):
    """Does the question the Duke is next delivered carry the Steward as a `Person` and his seat as an `Office` referent?"""
    qs = world_q.questions_for(w, w.persons[DUKE])
    return any(OTHER in q.referents_for("Person") and STEWARD in q.referents_for("Office") for q in qs)


def test_suspicion_floors_at_zero_and_a_complied_season_delays_the_recall():
    """Edit 4, D6 and E11: at the shipped 3 the Duke's question names the Steward and his seat after three defied seasons, and
    not before; a complied season between them delays it by one; the cap is one a season; the fold floors at zero; and the
    recall names only a seat `may_revoke` admits. At the sweep arm 1, one withheld answer is enough; at `None` (the revert) the
    occasion is off."""
    from ..queries import person_q

    def sus(w):
        return person_q.suspicions(w.persons[DUKE]).get(OTHER, 0)
    w, d = _recall_scene()
    assert w.fixtures.get("recall_suspicion") == 3, "the shipped value"
    checked = 0
    for season in (0, 1):
        _season(w, d, season, DEFY)
        assert sus(w) == season + 1 and not _recall_named(w), season
        checked += 1
    _season(w, d, 2, DEFY)
    assert sus(w) == 3 and _recall_named(w) and world_q.recalls(w, w.persons[DUKE]) == (OTHER, STEWARD)
    # a seat the Duke's may not strip is not named (the gate's own predicate): the Steward also sits on the Crown
    w.offices["off_crown"] = Office("off_crown", "King", "R", ["confer", "revoke"], faction="Valorsmark")
    w.add_tenure(Tenure("t_fa_crown", OTHER, "off_crown", "hold", since=w.tick))
    assert not world_q.may_revoke(w, DUKE, SEAT, w.offices["off_crown"])
    assert world_q.recalls(w, w.persons[DUKE]) == (OTHER, STEWARD)
    # E11: a complied season in between delays the recall by one season
    w, d = _recall_scene()
    for season, verb in enumerate((DEFY, COMPLY, DEFY, DEFY)):
        _season(w, d, season, verb)
        checked += 1
    assert sus(w) == 2 and not _recall_named(w), "defy, comply, defy, defy: three less one"
    _season(w, d, 4, DEFY)
    assert sus(w) == 3 and _recall_named(w)
    # the cap: two withheld answers in one season count once
    w, d = _recall_scene()
    _season(w, d, 0, DEFY, DEFY)
    assert sus(w) == 1
    # the floor is on the WHOLE SUM (`person_q.suspicions`: max(0, withheld seasons - complied seasons)): the reading never goes below
    # zero, and obedience DOES bank -- seasons complied earlier offset seasons defied later
    w, d = _recall_scene()
    _season(w, d, 0, DEFY)
    for season in (1, 2, 3):
        _season(w, d, season, COMPLY)
    assert sus(w) == 0
    _season(w, d, 4, COMPLY)
    assert sus(w) == 0 and not _recall_named(w)
    # B21 close: the arm that tells the two floors apart -- four complied seasons then three defied read 0 (3 under a running floor)
    w, d = _recall_scene()
    for season, verb in enumerate((COMPLY,) * 4 + (DEFY,) * 3):
        _season(w, d, season, verb)
        checked += 1
    assert sus(w) == 0 and not _recall_named(w), "comply x4 then defy x3: the whole-sum floor reads 0"
    # the sweep arm and the revert, on one season's defiance
    w, d = _recall_scene()
    _season(w, d, 0, DEFY)
    assert not _recall_named(w)
    w.fixtures = w.fixtures.sweep("recall_suspicion", 1)
    assert _recall_named(w)
    w.fixtures = w.fixtures.sweep("recall_suspicion", None)
    assert not _recall_named(w) and world_q.recalls(w, w.persons[DUKE]) == ()
    assert checked >= 6


# --- ED-FA-0059 change 3: A WARRANT OR A CHARGE REACHES THE PERSON IT NAMES -------------------------------------------------------------------------------------------------------

FAR = "p_mid"            # lives at `Hh`, not where the Duke stands (`S`): no channel of presence reaches him
ACCUSED = "p_low"


def _fold_and_witness(w, d, act, kind):
    out = _resolve(w, d, act)
    assert [e.kind for e in out] == [kind], [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)


def test_an_officer_across_the_realm_holds_the_warrants_text(monkeypatch):
    """A warrant is put to its executor (`rosters.yaml: read_to_addressee`): he holds what it says without holding the paper, and the accused does not."""
    drawn = SeasonDriver._contest
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, w, token, a, contests, depth, host=None:
                        self._fold(w, token, a, Resolution("Success", {})) if a.verb == "warrant" else drawn(self, w, token, a, contests, depth, host))
    w, d = _world()
    w.persons[FAR].tenures.append(Tenure("t_oath_far", FAR, SEAT, "oblige", since=0))
    w.persons[DUKE].ledger.append(Claim("c_fa59_acc", DUKE, ACCUSED, "exists:Person", 1, 0, "firsthand", 100, "own"))
    _fold_and_witness(w, d, Act(id="fa_wr", actor=DUKE, verb="warrant", via=SEAT, payload={"subject": ACCUSED, "to": FAR}), "warrant.issued")
    rec = w.records["rec:fa_wr"]
    assert world_q.hold_force(w, rec.id).subject == DUKE, "the paper stays with its maker"
    assert [c.value for c in _content(w, FAR, rec)] == [WIT.content_value(rec.subject_matter)]
    assert _content(w, ACCUSED, rec) == [], "the accused is not the warrant's addressee"
    heard = {p.id for p in w.persons.values() if any(c.predicate == "warrant.issued" for c in p.ledger)}      # ED-IN-0637: nor does he, or anybody not in the room, hear of it
    there = {p for p in w.persons if world_q.place_of(w, p) == world_q.place_of(w, DUKE)}
    assert {DUKE, FAR} <= heard <= there | {FAR} and ACCUSED not in heard, heard


def test_the_accused_of_a_case_holds_its_citation():
    """A charge reaches the man it names: `open_case`'s citation is put to him where he is, far from the bench."""
    w, d = _world()
    w.persons[DUKE].ledger.append(Claim("c_fa59_case", DUKE, ACCUSED, "exists:Person", 1, 0, "firsthand", 100, "own"))
    _fold_and_witness(w, d, Act(id="fa_oc", actor=DUKE, verb="open_case", via=SEAT, payload={"subject": ACCUSED}), "case.opened")
    cite = w.records["cite:fa_oc"]
    assert addressed_to(cite.subject_matter, ACCUSED)
    assert [c.value for c in _content(w, ACCUSED, cite)] == [WIT.content_value(cite.subject_matter)]
    assert _content(w, FAR, cite) == [], "a man it does not name holds no text"


def test_one_kind_may_be_carried_by_both_rosters_under_different_verbs():
    """The loader compares (kind, verb) pairs: `dispensation` is proclaimed for `issue` and put to its addressee for `warrant`; the same pair in both is refused."""
    named = {"read_to_addressee": {"dispensation": ["warrant"]}, "proclaimed": {"dispensation": ["issue"]}}
    out = check_record_verb_rosters(named)
    assert out["read_to_addressee"]["dispensation"] == frozenset({"warrant"})
    with pytest.raises(Unspecified):
        check_record_verb_rosters({"read_to_addressee": {"dispensation": ["issue"]}, "proclaimed": {"dispensation": ["issue"]}})


# --- ED-FA-0059 changes 13 and 14: WHO ANSWERS, HOW HE FEELS ABOUT THE SEAT THAT SENT IT, AND WHAT SILENCE COSTS --------------------------------------------------------------

def test_an_answer_is_the_addressees_and_is_given_once():
    """Change 14 (a): the typed cells ask that the writ be addressed to the actor and unanswered by him, so the author who
    heard it, and a bystander, are refused, and a second answer is refused."""
    w, d = _issue_scene()
    rid = w.records["rec:fa_is"].id
    for n, (actor, verb) in enumerate(((DUKE, DEFY), ("p_low", COMPLY))):
        with answers_at():
            out = _resolve(w, d, Act(id=f"fa_x{n}", actor=actor, verb=verb, payload={"subject": rid}))
        assert [e.kind for e in out] == ["compliance.impossible"], (actor, [e.kind for e in out])
    with answers_at():
        first = _resolve(w, d, Act(id="fa_a1", actor=OTHER, verb=DEFY, payload={"subject": rid}))
    assert "compliance.withheld" in [e.kind for e in first]
    d.witness(mint_token(w, WriteClass.INTERIOR), first)
    with answers_at():
        again = _resolve(w, d, Act(id="fa_a2", actor=OTHER, verb=COMPLY, payload={"subject": rid}))
    assert [e.kind for e in again] == ["compliance.impossible"], [e.kind for e in again]


def test_regard_for_the_lord_ranks_the_two_answers_in_opposite_order():
    """Change 14 (b), (c): the same order from a seat whose holder the addressee likes, and from one he hates, ranks
    `comply` and `evade / defy` in opposite order by the stance term: the question carries the issuing seat, which is
    regarded through the holder his own ledger names."""
    from ..decision.choose import stance_term
    seen = []
    for valence in (1, -1):
        w, d = _issue_scene()
        rid = w.records["rec:fa_is"].id
        p = w.persons[OTHER]
        p.ledger.append(Claim("c_fa59_named", OTHER, SEAT, "tenure.opened", True, 0, "firsthand", 100, "own"))
        p.ledger.append(Claim("c_fa59_named_h", OTHER, DUKE, "tenure.opened", True, 0, "firsthand", 100, "own"))
        p.ledger.append(Claim("c_fa59_named_a", OTHER, "p_appointer", "tenure.opened", True, 0, "firsthand", 100, "own"))      # the news of an appointment names who made it, too: his id sorts first, and
        p.ledger.append(Claim("c_fa59_held", OTHER, SEAT, "held_by", DUKE, 0, "firsthand", 100, "own"))                         # the `held_by` claim that lands with it says who holds the seat
        p.stance = [(DUKE, valence, 1), ("p_appointer", -valence, 1)]
        cands = [c for q in world_q.questions_for(w, p) for c in _formed(w, OTHER, q) if c.subject == rid and c.verb in (COMPLY, DEFY)]
        by_verb = {c.verb: stance_term(p, c, w.fixtures) for c in cands}
        assert set(by_verb) == {COMPLY, DEFY}, by_verb
        seen.append(by_verb[COMPLY] - by_verb[DEFY])
    assert seen[0] > 0 > seen[1], seen


def test_an_order_is_weighed_by_who_he_believes_holds_the_seat_now():
    """Change 14 (c): the newest thing he has heard about the seat decides whom he regards; a lord he has heard is dead, or a seat he has heard is empty, leaves the seat itself
    (never whoever appointed him). A lost try for the seat, or a lord seen killing (a killing is claimed about the killer too), leaves the lord regarded."""
    from ..epistemic import Seen
    from ..data.requires import ISSUER_SEAT_KEY
    from ..decision.choose import stance_referent
    from ..state.carriers import Candidate
    w, _ = _world()
    p, checked = w.persons[OTHER], 0
    news = lambda i, s, k, v, at: Claim(f"c_now{i}", OTHER, s, k, v, at, "firsthand", 100, "own")
    held, opened, closed, died = "held_by", "tenure.opened", "tenure.closed", "person.died"
    appointed = [(SEAT, opened, True, 0), ("p_a", opened, True, 0), ("p_b", opened, True, 0), (SEAT, held, "p_b", 0)]
    killing = [("p_b", died, True, 1), ("p_c", died, True, 1), ("p_c", "exists:Person", 0, 1), ("p_c", "seen", Seen(stratum="contested_physical", who="p_b"), 1)]
    for said, regarded in (([(SEAT, held, "p_a", 0)], "p_a"),                                                              # told at the start of the world, and no appointment since
                           ([(SEAT, opened, True, 0), ("p_a", opened, True, 0), ("p_b", opened, True, 0), (SEAT, held, "p_b", 0)], "p_b"),      # an appointment names who made it, first by id
                           ([(SEAT, opened, True, 0), ("p_b", opened, True, 0), (SEAT, held, "p_b", 0), (SEAT, held, "p_c", 1)], "p_c"),
                           ([(SEAT, held, "p_a", 0), (SEAT, closed, True, 1), ("p_a", closed, True, 1)], SEAT),
                           ([(SEAT, held, "p_a", 0), ("p_a", died, True, 1)], SEAT),
                           ([(SEAT, held, OTHER, 0)], SEAT),
                           ([*appointed, ("p_b", died, True, 1)], SEAT),
                           ([*appointed, (SEAT, "appointment.resisted", True, 1)], "p_b"),
                           ([*appointed, *killing], "p_b"),
                           ([*appointed, *killing[:3]], "p_b"),      # heard from afar, no hand shown: somebody else is the one who is no more
                           ([*appointed, *killing, ("p_b", "exists:Person", 0, 1)], SEAT)):
        p.ledger[:] = [news(i, *c) for i, c in enumerate(said)]
        assert stance_referent(p, Candidate("comply", "rec:x", {ISSUER_SEAT_KEY: SEAT}), w.fixtures) == regarded, said
        checked += 1
    assert checked == 11
    # whoever he saw give this order gave it, though he has been told that they are dead
    given = Seen(stratum="binding_decision", who="p_a")
    handed = Seen(stratum="social", who="p_c")      # whoever only handed the paper on is not its giver
    p.ledger[:] = [news(i, *c) for i, c in enumerate([(SEAT, held, "p_a", 0), ("p_a", "exists:Person", 0, 1), ("rec:x", "record.given", True, 1), ("rec:x", "seen", handed, 1),
                                                      ("rec:x", "dispensation.issued", True, 2), ("rec:x", "seen", given, 2)])]
    regarded = lambda: stance_referent(p, Candidate("comply", "rec:x", {ISSUER_SEAT_KEY: SEAT}), w.fixtures)
    assert regarded() == "p_a"
    # whom the paper names, where he saw nobody give it: before whoever he believes holds the seat, after whoever he saw, and never himself
    paper = lambda by: news(9, "rec:x", "content:dispensation", tuple(sorted({"to": (OTHER,), "by": by}.items())), 2)
    p.ledger.append(paper("p_b"))
    assert regarded() == "p_a", "the one seen wins"
    for by, who in (("p_b", "p_b"), (OTHER, "p_c")):
        p.ledger[:] = [news(0, SEAT, held, "p_c", 0), paper(by)]
        assert regarded() == who, by


def _mature_all(w, d, rec):
    """Ripen every declared stage of `rec` through MATTER, witnessing each batch."""
    due = max(st[0] for st in rec.stages)
    while w.tick <= due:
        w.tick += 1
        out = d.matter(mint_token(w, WriteClass.MATTER), [])
        d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _withheld_claims(w, rid):
    return [c for c in w.persons[DUKE].ledger if c.subject == rid and c.predicate == "compliance.withheld"]


def test_an_order_heard_and_ignored_counts_once_as_withheld():
    """Change 13: when an order's last stage falls due unanswered, and its text had reached the addressee, the man who gave
    it holds one claim that it was withheld, which `suspicions` counts."""
    from ..queries import person_q
    w, d = _world()
    rec = _issue(w, d)
    assert _content(w, OTHER, rec), "fixture: the text reached him"
    assert not _withheld_claims(w, rec.id), "not before it falls due"
    _mature_all(w, d, rec)
    assert len(_withheld_claims(w, rec.id)) == 1, _withheld_claims(w, rec.id)
    assert person_q.suspicions(w.persons[DUKE]).get(OTHER) == 1
    assert not [c for pid in BYSTANDERS for c in w.persons[pid].ledger if c.subject == rec.id and c.predicate == "compliance.withheld"], "it stays private"


def test_three_seasons_of_defied_orders_leave_the_giver_suspecting_three_times():
    """ED-IN-0614: a defiance is chosen and never lost. Each order defied, one a season, is held against the one who defied it. CONTROL: `test_an_order_never_delivered_..._counts_no_silence`."""
    from ..queries import person_q
    w, d = _world()
    for i in range(3):
        rec = _issue(w, d, key=f"fa_is{i}")
        out = _resolve(w, d, Act(id=f"fa_defy{i}", actor=OTHER, verb=DEFY, payload={"subject": rec.id}))
        assert [e.kind for e in out] == ["compliance.withheld"], [e.kind for e in out]
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        _mature_all(w, d, rec)
    assert person_q.suspicions(w.persons[DUKE]).get(OTHER) == 3


def test_a_writ_answer_formed_on_no_writ_is_refused_at_load():
    """ED-IN-0614: an answer to a writ need be neither drawn nor contested; it must still be formed on a writ."""
    from ..data import verbs as V
    from ..gaps import Forbidden
    assert V._load_writ_answers(["comply", "construe"])
    with pytest.raises(Forbidden, match="not formed on a writ"):
        V._load_writ_answers(["tell"])


def test_an_order_never_delivered_leaves_nothing_and_an_answered_one_counts_no_silence():
    """Change 13's controls."""
    w, d = _world()
    rec = _issue(w, d, witness=False)
    assert not _content(w, OTHER, rec), "fixture: he never had the text"
    _mature_all(w, d, rec)
    assert not _withheld_claims(w, rec.id)
    w, d = _world()
    rec = _issue(w, d)
    with answers_at():
        out = _resolve(w, d, Act(id="fa_ans", actor=OTHER, verb=COMPLY, payload={"subject": rec.id}))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    _mature_all(w, d, rec)
    assert not _withheld_claims(w, rec.id)


def test_a_lapsed_order_cannot_be_defied_or_read_otherwise():
    """`evade / defy` and `construe` ask `stage_open` as `comply` does: every answer to an order (`rosters.yaml: writ_answers`) is refused once its last stage has ripened."""
    w, d = _construe_scene()
    rec = w.records["rec:fa_is"]
    _mature_all(w, d, rec)
    for verb, refused in ((DEFY, "compliance.impossible"), ("construe", "construal.impossible")):
        with answers_at():
            out = _resolve(w, d, Act(id=f"fa_late_{verb}", actor=OTHER, verb=verb, payload={"subject": rec.id}))
        assert [e.kind for e in out] == [refused], [e.kind for e in out]


def test_a_lapsed_order_is_no_longer_offered():
    w, d = _world()
    rec = _issue(w, d)
    assert rec.id in world_q.writs_addressed(w, w.persons[OTHER])
    _mature_all(w, d, rec)
    assert world_q.writs_addressed(w, w.persons[OTHER]) == ()


def test_handing_on_a_warrant_tells_its_addressee_nothing(monkeypatch):
    """Delivery is of a newly MADE paper: a later hand-over reaches the addressee only if he stands there."""
    w, d = _world()
    w.persons[DUKE].ledger.append(Claim("c_fa59_case2", DUKE, ACCUSED, "exists:Person", 1, 0, "firsthand", 100, "own"))
    _fold_and_witness(w, d, Act(id="fa_oc2", actor=DUKE, verb="open_case", via=SEAT, payload={"subject": ACCUSED}), "case.opened")
    cite = w.records["cite:fa_oc2"]
    w.tick += 1
    drawn = SeasonDriver._contest
    monkeypatch.setattr(SeasonDriver, "_contest", lambda self, w, token, a, contests, depth, host=None:
                        self._fold(w, token, a, Resolution("Success", {})) if a.verb == "give" else drawn(self, w, token, a, contests, depth, host))
    out = _resolve(w, d, Act(id="fa_gv", actor=DUKE, verb="give", payload={"subject": cite.id, "from": DUKE, "to": OTHER}))
    assert "record.given" in [e.kind for e in out], [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert not _witnessed(w, ACCUSED, cite, "record.given")


def test_each_of_two_addressees_answers_once():
    w, d = _world()
    rec = _issue(w, d)
    rec.subject_matter = {**rec.subject_matter, "to": [OTHER, "p_low"]}
    for n, pid in enumerate((OTHER, "p_low")):
        w.persons[pid].ledger.append(Claim(f"c_two{n}", pid, rec.id, f"{_CONTENT}:{rec.kind}", WIT.content_value(rec.subject_matter), 0, "told_by", 100, "own"))
    for pid, key in ((OTHER, "two_a"), ("p_low", "two_b")):
        with answers_at():
            out = _resolve(w, d, Act(id=key, actor=pid, verb=DEFY, payload={"subject": rec.id}))
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
    with answers_at():
        again = _resolve(w, d, Act(id="two_c", actor="p_low", verb=DEFY, payload={"subject": rec.id}))
    assert [e.kind for e in again] == ["compliance.impossible"], [e.kind for e in again]


def test_a_war_on_a_power_is_weighed_by_who_he_believes_leads_it():
    """game-state (v19 WAR AND PEACE, first part; ED-FA-0121): a `declare` on a power is regarded toward the person his own ledger names in its head seat; with no such news, toward the power itself."""
    from ..data.rosters import HEAD_SEAT, faction_prop_id
    from ..decision.choose import stance_referent
    from ..state.carriers import Candidate
    w, _ = _world()
    p, power = w.persons[OTHER], faction_prop_id("Hafenmark")
    declare = Candidate("declare", power, {})
    assert stance_referent(p, declare, w.fixtures) == power
    p.ledger.append(Claim("c_head", OTHER, HEAD_SEAT["Hafenmark"], "held_by", "p_their_head", 0, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_head_o", OTHER, HEAD_SEAT["Hafenmark"], "tenure.opened", True, 0, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_head_h", OTHER, "p_their_head", "tenure.opened", True, 0, "firsthand", 100, "own"))
    assert stance_referent(p, declare, w.fixtures) == "p_their_head"
