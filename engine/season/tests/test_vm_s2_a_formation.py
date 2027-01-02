"""v12 B25.02 (`14_VERBS_SOCIAL2_A_formation_on_what_is_known` edit 5; A-63, an `interview` is a visit): `interview` IS OF A PERSON WHO IS PRESENT.

Lane: the season loop's formation (`decision/options.py::opening_set`) and its fold (`loop/resolve.py::_admits`), suite `fi` (game-state: it
observes which Candidates a person forms and whom the season's admitted interviews were of).

  * `test_interview_forms_only_on_a_present_person`: a person who knows a present person, an absent person, a rung and a Record is offered
    `interview` on the present one alone, and never on himself; once seen, it forms on the
    absent one too (formation drops nobody there; the fold's world-only `with` refuses him);
  * `test_speak_and_open_case_partition_the_docket` (B25.03, edits 1 and 3): of two persons a seat-holder knows, the docketed party P is a `Matter` of the docket
    question and `speak` forms on P and not on the undocketed Q, while `open_case` forms on Q and not on P (S2A's Falsifier: red on the parent, where
    `speak` formed on every plain referent and `open_case` on the docketed party the fold then refused). Each question is read as the one delivered
    first, which is where `questions_for` stamps a question's own referents;
  * `test_a_summoned_bench_answers_the_sitting_first` (B25.26): a person a fired sitting names on its bench (`sittings_before`) answers its question first,
    ahead of the tier-1 claims that sorted before it at B25.03 (red there); the control, a witness of the docketing and of the firing who sits on no
    bench, is not pulled to the docket question;
  * `test_s2a_refusals_and_executions`: the gate's reading (S2A "Gate", as amended at B25.02: the source's base counted the interviews of absent
    persons and of oneself that this item removes) at seeds 0-2, one season, read at the fold: no `interview` is attempted on a non-person or on
    the actor himself, every admitted one is of a present other person, and the base's own count of those was 0, 0, 0 at the item's parent, so no floor is asserted. B25.03
    extends it (no `speak` on an undocketed subject, read at the fold), and B25.15 (S2A edit 2) extends it again (below).
  * B25.15 (S2A edit 2, C-19, C-28): `Record.<kind>`, a Record sub-kind class. `test_construe_forms_on_the_writ_alone` (S2A's falsifier: a writ and a
    faction sheet held by one person, `construe` forms on the writ alone); `test_research_and_seize_still_form_on_a_bare_record` (C-28: `_stamped`
    carries both pairs, the bare and the qualified, so the rows that keep the bare class still form); `test_a_qualifier_unequal_to_the_existence_cell_is_refused`
    (the loader's check). `test_s2a_refusals_and_executions` gains the wrong-kind count of the qualified rows and the admitted counts of the bare ones.
The realm hash is a commit-body reading, never an assertion here.
"""
from __future__ import annotations

import pytest

from dataclasses import replace

import copy
import dataclasses
from collections import Counter
from unittest import mock

import yaml

from engine.season.boot.realm import build_realm
from engine.season.data import verbs as VERBS
from engine.season.data.matrix import WriteClass
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.harness.populated import run
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.queries import world_q
from engine.season.queries.person_q import believed_gone
from engine.season.state.carriers import Claim, Question

from .test_in09_dispensation_answer import HOLDER, THREE, WRIT, _read_terms, _with_writ
from .test_in10_record_operands import _hold_document
from .test_in12_seize import DUKE as SEIZER, _world as _seize_world
from .test_in53_vacancy_need import _formed, _know
from .test_cp_t05_02_self_plea import _docketed_party
from .test_sc01_fired_slot import _sitting
from .test_u7_remit import _judge_no_ruler, DUKE, OUTSIDER, _fold, _open, _world as _remit_world
from .test_works_founding import ABSENT, PRESENT, _world

# The seeds of the gate's reading. The base's admitted `interview`s of a present person other than the actor, read at the fold at B25.02's
# parent (e8a47dc, after B25.04), were 0, 0, 0 (81c73c2, before B25.04: 1, 0, 0), so a "not below the base" assert would read 0 >= 0 and
# observe nothing (CLAUDE.md §0.1 pt 2): the gate is held by the two asserts below, each red on the base.
SEEDS = (0, 1, 2)
RESEARCH_FLOOR = 1                                  # `research` acts the fold admitted over seeds 0-2 together, one season: 2, 2, 3 at the parent (0062dc8), 2, 1, 3 after B25.15, 1, 1, 3 after the merge with B49, and 0, 0, 1 after the merge with main's `choice_temperature` 0.1 (the per-seed counts are noise now, so the floor is the total, above 0: it still observes a `research` that stopped forming)
OTHER = "p_other"                                   # a third person at the harbour (`tiny_world`: `p_low`, `p_mid`, `p_other` in `Hh`)


def _interviews(w, pid):
    return [c for q in world_q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "interview"]


def _sighting(w, pid, who, cid="c_saw"):
    w.persons[pid].ledger.append(Claim(cid, pid, who, SEEN_PREDICATE, Seen(stratum="speech", who=who), 0, "firsthand", 100, "own", 0))


def _subjects(who, seen=(), dear=()):
    """The subjects PRESENT is offered `interview` on, when he knows `who` and has seen `seen`. `dear`: whoever is dear to him, so news of them comes before news of his own ground (ED-IN-0654)."""
    w, _ = _world()
    w.persons[PRESENT].stance = [(x, 1, 5) for x in dear]
    _know(w, PRESENT, *who)
    for i, x in enumerate(seen):
        _sighting(w, PRESENT, x, f"c_saw{i}")
    return w, {c.subject for c in _interviews(w, PRESENT)}


def test_interview_forms_only_on_a_present_person():
    assert _subjects((ABSENT,), seen=(ABSENT,))[1] == {ABSENT}, "seen, he is offered no interview: the refusal below cannot see a removal"
    assert _subjects((ABSENT,))[1] == set()                 # known, placed nowhere with him: no interview
    assert _subjects((OTHER,), seen=(OTHER,))[1] == {OTHER}   # his own sighting places OTHER with him: the one he is offered
    w, every = _subjects((OTHER, ABSENT, "S", "Hh"), seen=(OTHER,), dear=(OTHER,))   # a rung or a Record he knows of is never an interviewee
    assert every == {OTHER} and PRESENT not in every and every <= set(w.persons)
    assert any(r not in w.persons for q in world_q.questions_for(w, w.persons[PRESENT]) for r in q.referents), "no non-person question: nothing was excluded"


def test_speak_and_open_case_partition_the_docket():
    w, _ = _docketed_party()                                   # the Duke (`p_high`, holds `off_duke`) opened a case on P; P holds the docketing claim
    duke, P, Q = "p_high", "p_mid", OTHER
    _know(w, duke, P, Q)
    w.persons[duke].ledger.append(Claim("c_proof_p", duke, P, "record.forged", True, 0, "firsthand", 100, "own"))     # v17 OFFER/5: something to cite about P

    def formed(q):
        """What the Duke forms when `q` is the question delivered first: its own referents of a declared class stamped as that class (`questions_for`'s term)."""
        q = dataclasses.replace(q, classes=tuple(dict.fromkeys(q.classes + tuple((r, w.class_of(r)) for r in world_q.own_referents_of_class(w, q)))))
        out: dict = {}
        for c in _formed(w, duke, q):
            out.setdefault(c.verb, set()).add(c.subject)
        return out

    qs = world_q.questions_for(w, w.persons[duke])
    from .test_u7_remit import _wronged
    _wronged(w, duke, Q)                                                                        # v17 OFFER/2: he holds a wrong of Q, so only the CLASS withholds `open_case` below (after `qs`, so no stamp)
    docket = next(q for q in qs if q.id.startswith("q:docket:"))
    assert (P, "Matter") in docket.classes and not {(P, "Person"), (P, "Accusable")} & set(docket.classes) and docket.referents == (), docket      # the matter is P's and is no plain person in it, whatever else rides on a question answered first
    on_docket = formed(docket)
    q_known = next(q for q in qs if q.referents == (Q,))
    on_q = formed(q_known)
    assert on_docket.get("speak") == {P} and Q not in on_docket.get("open_case", set()) and P not in on_docket.get("open_case", set()), on_docket
    # B27.30 (c_justice BS-1) moved `open_case` from `Person` to `Accusable`, a man the asker holds a dispute with (stamped by `world_q.accusables_held`): a man merely known and undocketed is
    # offered no `open_case` any more, and no `speak` (the half B25.03 owns), and stamped as an accusable he is offered `open_case` and still no `speak`
    assert "open_case" not in on_q and "speak" not in on_q, on_q
    on_accusable = formed(dataclasses.replace(q_known, classes=q_known.classes + ((Q, "Accusable"),)))
    assert on_accusable.get("open_case") == {Q} and "speak" not in on_accusable, on_accusable


def _summoned_world():
    """`test_sc01_fired_slot`'s sitting (`tiny_world`: the Duke convenes at `S`, it fires, he hears it) with the Duke's `open_case` on P filling its slot,
    witnessed, so the Duke holds the firing's claim, sits on the bench (`judging_set`) and saw the docketing; and the King, outside the duchy and on
    no bench, handed the Duke's claims of the docketing and of the firing (a witness of both, off the bench)."""
    w, d = _remit_world()
    _judge_no_ruler(w)
    did = _sitting(w, d)
    out = _fold(w, d, _open("oc"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    duke, king = w.persons[DUKE], w.persons[OUTSIDER]
    king.ledger.extend(dataclasses.replace(c, holder=OUTSIDER) for c in duke.ledger
                       if c.predicate in world_q.DOCKETING_KINDS or c.predicate == "date.fired")
    return w, did, duke, king


def test_a_summoned_bench_answers_the_sitting_first():
    """B25.26: a person a fired sitting names on its bench answers its question first -- here over tier-1 claims about his own duchy that sort
    ahead of it at B25.03 (red there: the Duke's first question was a `q:claim`); the docket question he also holds keeps its tier, below it. The
    CONTROL: the King holds the same docketing and firing claims and sits on no bench; his first question is not the docket question, and none of
    his heads tier 0 (a summons keyed on the question's `Matter` class instead of the bench would put his docket question first: the falsifier)."""
    w, did, duke, king = _summoned_world()
    party = world_q.sittings_before(w, duke)[0][2]
    qs = world_q.questions_for(w, duke)
    assert qs[0].id == f"q:sitting:{did}:{'|'.join(party)}", [q.id for q in qs[:3]]
    assert any(q.id.startswith("q:docket:") for q in qs[1:]), "the bench member holds no docket question: the order below the summons is unobserved"
    assert world_q.sittings_before(w, king) == [] and world_q._docketed_in_ledger(w, king), "the control saw no docketing, or sits on the bench"
    kq = world_q.questions_for(w, king)
    docket = [q for q in kq if q.id.startswith("q:docket:")]
    assert docket and kq[0] is not docket[0] and len(kq) > 1, [q.id for q in kq]
    assert world_q.attention_key(w, king)(kq[0])[0] != 0, kq[0]


# B25.15: THE ROWS THE GATE READS ON THE RECORD CLASS. `QUALIFIED`: every row whose cell asks a sub-kind (`RECORD_SUBKINDS_BY_VERB`, read off the class the row declares),
# whose `record_subkind` refusals must be 0 (`construe`, `comply`, `evade / defy` the S2A gate's three); `BARE_AND_HELD`: the rows whose executions must not fall (`found`, `build`
# re-classed `Record.works`; `research` keeps the bare pair; `seize` declares none).
QUALIFIED = tuple(sorted(VERBS.RECORD_SUBKINDS_BY_VERB))
BARE_AND_HELD = ("found", "build", "research", "seize")


def _interviews_at_fold(monkeypatch, seed):
    """`({(kind, admitted): n}, {(verb, docketed): n}, {(verb, wrong kind, admitted): n})` over one realm season at `seed`, read as the fold reads each act. The first: the
    `interview` acts, `kind` `self`, `non-person`, `present` (an other person where the actor is, `place_of`, the `with` stem's own owner, or where they went in the same town to call on them, `Act.at`, ED-IN-0630) or `absent`. The second
    (B25.03): the `speak` and `open_case` acts, `docketed` whether the subject is on the docket when the fold reads it (`world_q.docketed`, the one
    owner): an undocketed `speak` is the `exists:DocketItem=0` refusal, a docketed `open_case` the `write` clause's (`_eff_open_case`'s `docketed`
    decline). The third (B25.15): the acts of a `QUALIFIED` or `BARE_AND_HELD` verb, `wrong` whether the subject is a Record of a kind the row's class does not name
    (the `record_subkind` refusal's own condition, read off the World's own record: `exists:<kind>` = 0 of a Record) and `admitted` whether the fold admitted it. One count per act."""
    seen: dict = {}
    docket: dict = {}
    docs: dict = {}
    admits = SeasonDriver._admits

    def town(place):
        return None if place is None else world_q.settlement_at(w, place)

    def reading(self, w, a, row):
        out = admits(self, w, a, row)
        s = a.payload.get("subject") if isinstance(a.payload, dict) else None
        if a.verb == "interview" and a.id not in seen:
            kind = ("self" if s == a.actor else "non-person" if s not in people or (s not in w.persons and s in believed_gone(w.persons[a.actor], w.fixtures))
                    else "present" if world_q.place_of(w, s) in {world_q.place_of(w, a.actor), a.at} - {None} or a.at is None and town(world_q.place_of(w, a.actor)) == town(world_q.place_of(w, s)) is not None else "absent")        # `Act.at` is written only once the fold has admitted the call, so a call across the town is read here by the town; one who has died since he was sought (v17 M.C: days pass) is a person, and absent, unless the asker already held him dead
            seen[a.id] = (kind, bool(out[0]))
        if a.verb in ("speak", "open_case") and a.id not in docket:
            docket[a.id] = (a.verb, bool(s) and bool(world_q.docketed(w, s)))
        if (a.verb in QUALIFIED or a.verb in BARE_AND_HELD) and a.id not in docs:
            kinds = VERBS.RECORD_SUBKINDS_BY_VERB.get(a.verb)
            if kinds:       # v19 PLEA: a cell of `a|b` forms on the first and the fold admits either (`evade / defy`: a lord's written no to a petition)
                cell = row.requires_typed.requirement
                kinds = {k for c in getattr(cell, "clauses", (cell,)) if isinstance(c, VERBS.Existence) and c.of == "subject" for k in c.kind.split("|")}
            docs[a.id] = (a.verb, bool(kinds) and s in w.records and w.records[s].kind not in kinds, bool(out[0]))
        return out

    monkeypatch.setattr(SeasonDriver, "_admits", reading)
    w = build_realm(seed)
    people = set(w.persons)
    run(1, seed, w=w)
    return Counter(seen.values()), Counter(docket.values()), Counter(docs.values())


@pytest.mark.stretches(2)
def test_s2a_refusals_and_executions(monkeypatch):
    # B25.03: the base (6ef9d90) attempted `speak` on an undocketed subject 10, 5, 5 times at seeds 0-2 (`aperture 1 s`: `exists:DocketItem=0`), so the
    # first docket assert is red there; `open_case` on a docketed subject read 0, 0, 0 at the base (the audit's 3 of 11 no longer occurs at one season).
    # Executions of `speak` and `open_case` were 0, 0, 0 at the base, so no floor is asserted (a `0 >= 0` observes nothing, CLAUDE.md §0.1 pt 2).
    # B25.15 (S2A "Gate"; the parent, 0062dc8, read by `aperture 1 s`): the wrong-Record-kind attempts of the rows asking a sub-kind read 0, 1, 0 at seeds 0-2 (`carry` at seed 1,
    # on a `text` it holds: the holding row forms on a held document he holds no reading of), so the assert is red there and 0 after, for every qualified row (`construe`, `comply`,
    # `evade / defy`, the gate's three, read 0 at the parent already). Executions of `found`, `build`, `seize` read 0, 0, 0 at the parent and after (`found`, `build` formed 1 each, none
    # attempted): no floor is asserted for them (`0 >= 0` observes nothing). `research` read 2, 2, 3 at the parent and 2, 1, 3 after: its formation is unmoved (it forms on a Record of any
    # kind, the bare pair, hand-built in `test_research_and_seize_still_form_on_a_bare_record`), and the seed-1 act that fell is p_npc_089's research of a `text`, in a deliberation where
    # the parent also formed `carry` on that same `text` (a wrong-kind formation this item removes) and the draw went to `research`; with `carry` gone it went to another act. The floor is
    # the after reading, which is above 0 and so observes a research that stopped forming.
    checked = research_total = 0
    for seed in SEEDS:
        tally, docket, docs = _interviews_at_fold(monkeypatch, seed)
        assert not [k for k in tally if k[0] in ("self", "non-person")], (seed, tally)   # no non-person and no self-interview is attempted
        assert not [k for k in tally if k[1] and k[0] != "present"], (seed, tally)       # every admitted interview is of a present other person
        assert not docket[("speak", False)], (seed, docket)                              # no `speak` on a matter not on the docket
        # No assert on `open_case` attempts at a docketed subject: formation reads what a man believes and the fold reads the docket (as `with`: "a man who is
        # wrong is still refused there"), so a man who never saw the docketing may attempt it and is refused at the `write` clause, by design. At B25.03's parent that
        # read 0, 0, 0 only because no realm docket existed at one season; with B24a's docket in the realm it reads 0, 1, 0 (seed 1). The half of S2A's partition that
        # is observable is the one above (`speak`) and the hand-built `test_speak_and_open_case_partition_the_docket` (a seat-holder who knows both).
        assert not [k for k in docs if k[1]], (seed, docs)                               # B25.15: no qualified row is attempted on a Record of another kind
        admitted = Counter()
        for (verb, _wrong, ok), n in docs.items():
            admitted[verb] += n if ok else 0
        research_total += admitted["research"]
        checked += 1
    assert checked == len(SEEDS)
    assert research_total >= RESEARCH_FLOOR, research_total


# ======================================================================================
# B25.15 -- THE RECORD SUB-KIND CLASS (S2A edit 2)
# ======================================================================================

SHEET = "rec_sheet"
_SHEET_SM = {"proposition": None, "members": None, "holdings": None, "seats": None, "head": None}


def _writ_and_sheet():
    """`test_in09`'s world (`tiny_world`, HOLDER holding a dispensation naming him: the writ) in which HOLDER also holds a faction sheet, and reads the writ's terms. Returns
    `(w, q)`: the head question `questions_for` delivers (it carries the writ, `writs_addressed`'s stamp) with the sheet added as a plain referent and stamped as every
    plain referent of a declared class is, through `_stamped`, the one stamp site (the `own_referents_of_class` term)."""
    w, _ = _with_writ()
    _hold_document(w, w.persons[HOLDER], "faction_sheet", _SHEET_SM, rec_id=SHEET)
    _read_terms(w, HOLDER)
    (head, *_) = world_q.questions_for(w, w.persons[HOLDER])
    q = dataclasses.replace(head, referents=head.referents + (SHEET,))
    return w, world_q._stamped(q, world_q.own_referents_of_class(w, q), w)


def test_construe_forms_on_the_writ_alone():
    """S2A's falsifier: a writ and a faction sheet held by one person, `construe` forms on the writ alone. Each Record is carried as the bare class AND its own kind's
    (`_stamped` carries both pairs, C-19, C-28); the rows that answer a dispensation (`comply`, `evade / defy`, `construe`) form on the writ and on no other
    Record. RED ON THE PARENT: `construe` declared the bare class, so its referents were every Record the question carried, the sheet included (his reading of the
    sheet, which he holds none of, is what kept the Candidate off it at the parent: the partition is the class's, the reading was the person's)."""
    w, q = _writ_and_sheet()
    assert {(WRIT, "Record.dispensation"), (SHEET, "Record.faction_sheet"), (WRIT, "Record"), (SHEET, "Record")} <= set(q.classes), q.classes
    for verb in THREE:
        assert VERBS.VERB_TABLE[verb].referents_of(q) == (WRIT,), (verb, VERBS.VERB_TABLE[verb].referents_of(q))
    formed = {(c.verb, c.subject) for c in _formed(w, HOLDER, q) if c.verb in THREE}
    assert formed == {(v, WRIT) for v in THREE}, sorted(formed)


def test_research_and_seize_still_form_on_a_bare_record():
    """C-28: `research` keeps the bare `Record` (it asks `existence` of the collection, any document), so it forms on a Record of every kind the question carries --
    the writ and the sheet both. `seize` (B26.11) declares `Warranted` and forms only on that stamp (`world_q.papers_warranted`: a paper a held warrant reaches), a
    petition here, so the bare stamp alone forms no `seize`: the qualified stamp moves neither. CONTROL, in the same world: a qualified row (`construe`) forms on the writ alone, so the bare pair is what `research` reads."""
    w, q = _writ_and_sheet()
    assert VERBS.VERB_TABLE["research"].referent_class == "Record" and VERBS.VERB_TABLE["construe"].referent_class == "Record.dispensation"
    assert set(VERBS.VERB_TABLE["research"].referents_of(q)) == {WRIT, SHEET}, VERBS.VERB_TABLE["research"].referents_of(q)
    assert {c.subject for c in _formed(w, HOLDER, q) if c.verb == "research"} == {WRIT, SHEET}      # a Record of any kind: the bare pair
    sw, _ = _seize_world()                                      # the Duke holds a warrant naming `rec_pet`, a petition `p_low` holds
    sq = Question("q:seize", "claim_landed", ("rec_pet",), None)
    sq = world_q._stamped(sq, world_q.own_referents_of_class(sw, sq), sw)
    assert ("rec_pet", "Record") in sq.classes and ("rec_pet", "Record.petition") in sq.classes, sq.classes
    got = {c.verb: c.subject for c in _formed(sw, SEIZER, sq) if c.verb in ("research", "seize")}
    assert got == {"research": "rec_pet"}, got                  # B26.11: `seize` forms on `Warranted` alone, which the bare stamp does not carry
    sq = replace(sq, classes=sq.classes + tuple((r, "Warranted") for r in world_q.papers_warranted(sw, sw.persons[SEIZER])))
    got = {c.verb: c.subject for c in _formed(sw, SEIZER, sq) if c.verb in ("research", "seize")}
    assert got == {"research": "rec_pet", "seize": "rec_pet"}, got


def _loads(monkeypatch, verb, **cells):
    """`_load_verb_table` over the shipped table with `cells` set on `verb`'s row; the SystemExit text, or the table."""
    doc = copy.deepcopy(yaml.safe_load(VERBS.VERB_TABLE_YAML.read_text()))
    next(r for r in doc["verbs"] if r["verb"] == verb).update(cells)
    with mock.patch.object(VERBS, "VERB_TABLE_YAML") as fake:
        fake.exists.return_value = True
        fake.read_text.return_value = yaml.safe_dump(doc, allow_unicode=True)
        try:
            return VERBS._load_verb_table()
        except SystemExit as e:
            return str(e)


def test_a_qualifier_unequal_to_the_existence_cell_is_refused(monkeypatch):
    failures = []
    for verb, qualifier, match in (
            ("construe", "Record.petition", "qualifier must equal"),          # its cell asks a dispensation
            ("research", "Record.dispensation", "qualifier must equal"),      # its cell asks the collection: no sub-kind
            ("seize", "Record.petition", "may not qualify")):                 # a cell with no `existence` of a Record kind on `subject`
        with monkeypatch.context() as m:
            msg = _loads(m, verb, referent_class=qualifier)
        if not (isinstance(msg, str) and match in msg):
            failures.append((verb, qualifier, msg))
    table = _loads(monkeypatch, "construe")                           # CONTROL: the shipped row (and so the same loader) loads
    assert isinstance(table, dict) and table["construe"].referent_class == "Record.dispensation"
    assert not failures, failures
