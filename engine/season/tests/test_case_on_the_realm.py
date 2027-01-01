"""B39.12 (`ARCS_case`) -- a case is a DELTA on the realm, with prehistory and three controls.

What each test observes, and the failure it can see:

  * a prehistory act goes through the real RESOLVE and WITNESS on the realm (its Event is logged, caused by the act, and the engine deposits claims in
    the people who saw it); an act the fold refuses fails the build, naming the refusal;
  * the NULL control: the matcher over `shuffled_causes` finds no `caused_by` beat that the matcher over the real log finds;
  * the CAST-SHUFFLE control, over `SHUFFLES`-or-more permutations of creeds: a beat that holds because of the actor's creed fails in the majority of
    them, and a beat keyed to the same actor that holds under every permutation is reported `BEATS-UNCONTROLLED`;
  * the loader refuses a `setup`, `beats`, prehistory-act or record key outside its closed set, and a prehistory act whose verb writes the cell a
    TERMINAL beat reads (a case may not pre-write its own ending), each with a control that LOADS;
  * authoring one case moves that case's world and no other.
"""
import pytest
import yaml

from engine.season.boot.realm import build_realm
from engine.season.data import files
from engine.season.gaps import Forbidden
from engine.season.harness import arc
from engine.season.harness import corpus_run as C
from engine.season.harness import run_cases as RC
from engine.season.state.attribution import actor_of

CASE = "NPC-088"                       # a case the realm holds as `p_npc_088`, and the template builds in a second


def _case(cid: str = CASE) -> dict:
    return next(c for c in RC.load_cases("NPC") + RC.load_cases("ARC") if c["id"] == cid)


def _overlay(tmp_path, monkeypatch, doc: dict, cid: str = CASE) -> dict:
    monkeypatch.setattr(files, "EXERCISES_DIR", tmp_path)
    (tmp_path / f"{cid}.yaml").write_text(yaml.safe_dump({"case": cid, **doc}), encoding="utf-8")
    return C.authored_overlay()


def _template(**extra) -> dict:
    return {"base": "template", "span_seasons": 2, **extra}


def _realm(**extra) -> dict:
    return {"base": "realm", "span_seasons": 1, **extra}


ARGUE = {"actor": "p_npc_088", "verb": "argue", "subject": "fac_restoration_movement", "payload": {"to": "p_npc_087"}}


def test_the_null_matches_no_caused_by_beat(tmp_path, monkeypatch):
    doc = {"setup": _template(cast=[{"who": "p_a", "capability": {"copying": 3}}], dates=[{"id": "d_x", "venue": "r_hearth", "due_at": 1, "holder": "p_a"}]),
           "beats": [{"id": "b1", "kind": "date.fired", "subject": "r_hearth"}, {"id": "b2", "kind": "docket.formed", "caused_by": "b1"}]}
    a = _overlay(tmp_path, monkeypatch, doc)[CASE]
    case = _case()
    w = C.build_case(case, 0, a)
    d = C.play(w, C.case_chooser(w, a.setup), 2)
    real = arc.match_beats(w, d, a.beats)
    assert [r.held for r in real] == [True, True]                     # the control can fail: the real log holds the caused_by beat
    broken = [not arc.match_beats(w, d, a.beats, log=arc.shuffled_causes(w.log, k))[1].held for k in range(12)]
    assert len(broken) == 12 and sum(broken) >= 8                      # a shuffle of the `causes` breaks the link in most draws (a draw may keep it by chance: 9 of 12 here), and never more than it can
    monkeypatch.setitem(C.AUTHORED, CASE, a)
    reading = C._read_beats(case, 0, 2, a, w, d, permutations=0)
    assert reading["null"] == [] and reading["caused"] == 1 and reading["uncontrolled"] == []


def _kinds_by(w, who: str) -> set:
    out = set()
    for e in w.log:
        try:
            if actor_of(w, e) == who:
                out.add(e.kind)
        except Exception:                                   # an Event with no resolvable doer is nobody's
            continue
    return out


SEED = 0        # a seed at which his creed shows both examples; FIELDWORK, neighbours knowing one another: was 1, the one seed of 0 to 7 that now holds no act of his own creed alone. FORMS (v19): was 3; with ways drawn, seeds 0, 3 and 7 of 0 to 7 hold no act he does on his own creed alone (his creed still changes what he does at all eight)


def test_a_cast_shuffle_fails_an_actor_keyed_beat_in_most_permutations(tmp_path, monkeypatch):
    # The two beat kinds are READ OFF the template world as the game plays it now (the template's `p_a`, seed `SEED`, two seasons), not named, so a change to the game that
    # moves what he does cannot turn this red for want of an example: b1 is a kind he does on the arm and in NONE of the six creed shuffles (the creed's own), b2 one he
    # does under every creed (the control that CAN fail: a beat that holds under every creed was never about him).
    probe = _overlay(tmp_path, monkeypatch, {"setup": _template()})[CASE]
    case = _case()
    w0 = C.build_case(case, SEED, probe)
    C.play(w0, C.case_chooser(w0, probe.setup), 2)
    on_kinds = _kinds_by(w0, "p_a")
    shuffled = []
    for k in range(6):
        wk = C.build_case(case, SEED, probe, shuffle=(k, ("p_a",)))
        C.play(wk, C.case_chooser(wk, probe.setup), 2)
        shuffled.append(_kinds_by(wk, "p_a"))
    own = sorted(kd for kd in on_kinds if not any(kd in ks for ks in shuffled))
    every = sorted(kd for kd in on_kinds if all(kd in ks for ks in shuffled))
    assert own and every, (sorted(on_kinds), [sorted(ks) for ks in shuffled])        # the world still offers both examples
    doc = {"setup": _template(), "beats": [{"id": "b1", "kind": own[0], "actor": "p_a"}, {"id": "b2", "kind": every[0], "actor": "p_a"}]}
    a = _overlay(tmp_path, monkeypatch, doc)[CASE]
    monkeypatch.setitem(C.AUTHORED, CASE, a)
    w = C.build_case(case, SEED, a)
    d = C.play(w, C.case_chooser(w, a.setup), 2)
    reading = C._read_beats(case, SEED, 2, a, w, d, permutations=6)
    checked = reading["permutations"]
    assert checked >= 6 and [r.held for r in reading["on"]] == [True, True]
    assert 2 * reading["shuffled"]["b1"] < checked                    # the creed-keyed beat fails in the majority of permutations
    assert 2 * reading["shuffled"]["b2"] >= checked                   # the control CAN fail: a beat that holds under every creed was never about him
    assert reading["uncontrolled"] == ["b2"]
    assert C.run_case(case, SEED, "NPC", permutations=6)["status"] == "BEATS-UNCONTROLLED"


def test_unauthored_cases_hash_as_before(tmp_path, monkeypatch):
    a = _overlay(tmp_path, monkeypatch, {"setup": _realm(cast=[{"who": "p_npc_088", "capability": {"copying": 3}}])})[CASE]
    monkeypatch.setitem(C.AUTHORED, CASE, a)
    # B39.14: a case whose `setup:` states a delta (the seven realm cases) is no sample of the unauthored; a span-only `setup:` (base, span, ongoing) still is
    others = [c for c in RC.load_cases("NPC") + RC.load_cases("ARC") if c["id"] != CASE and str(c.get("scale")) in set(C.RUNG_KINDS)
              and (c["id"] not in C.AUTHORED or set(C.AUTHORED[c["id"]].setup) <= {"base", "span_seasons", "ongoing"})][::13][:6]
    checked = 0
    for c in others:
        assert C.build_case(c, 0).content_hash() == C.build_at(c, 0).content_hash(), c["id"]
        checked += 1
    assert checked >= 6
    w = C.build_case(_case(), 0)                                      # the authored case is the realm's, not the template's
    assert "p_npc_088" in w.persons and w.persons["p_npc_088"].capability["copying"] == 3 and len(w.persons) > 40


GOOD = {"setup": _template(cast=[{"who": "p_a", "capability": {"copying": 3}}], prehistory=[{"actor": "p_a", "verb": "argue", "subject": "p_b", "payload": {"to": "p_b"}}],
                           records=[{"id": "rec_x", "kind": "text", "rung": "p_a"}]),
        "beats": [{"id": "b1", "kind": "argument.won", "actor": "p_a", "window": {"from": 0, "to": 1}}, {"id": "b2", "kind": "record.forged", "absent": True},
                  {"id": "b3", "any_of": [{"kind": "news.told", "actor": "p_a"}, {"kind": "news.untold"}], "caused_by": "b1"}]}


def test_a_setup_key_outside_the_closed_set_is_refused(tmp_path, monkeypatch):
    def mutated(path, value):
        doc = yaml.safe_load(yaml.safe_dump(GOOD))
        node = doc
        for step in path[:-1]:
            node = node[step]
        node[path[-1]] = value
        return doc

    assert CASE in _overlay(tmp_path, monkeypatch, GOOD)                                      # the positive control: the same file with nothing extra loads
    refusals = {
        "a setup key": (mutated(("setup", "colour"), "red"), "keys nothing reads"),
        "a base outside the roster": (mutated(("setup", "base"), "world"), "one of ['realm', 'template']"),
        "a missing span": (mutated(("setup", "span_seasons"), "six"), "not a whole number of seasons"),
        "a beat key": (mutated(("beats", 0, "colour"), "red"), "keys nothing reads"),
        "a beat kind the engine never emits": (mutated(("beats", 0, "kind"), "dragon.landed"), "not an Event kind"),
        "an any_of mixed with a kind": (mutated(("beats", 2, "kind"), "news.told"), "carries `any_of:`"),
        "a window the wrong way round": (mutated(("beats", 0, "window"), {"from": 3, "to": 1}), "`window:`"),
        "an absent beat that is followed": (mutated(("beats", 2, "caused_by"), "b2"), "names no EARLIER beat that happens"),
        "a prehistory act key": (mutated(("setup", "prehistory", 0, "knows"), []), "nothing else"),
        "a prehistory verb off the table": (mutated(("setup", "prehistory", 0, "verb"), "smite"), "no row of the verb table"),
        "a record key": (mutated(("setup", "records", 0, "colour"), "red"), "nothing else"),
        "an off-arm path that names nothing": ({**GOOD, "off_arm": {"withhold": "cast[3]"}}, "names nothing"),
        "an off-arm that withholds the frame": ({**GOOD, "off_arm": {"withhold": "span_seasons"}}, "does not start at"),
    }
    checked = 0
    for label, (doc, needle) in refusals.items():
        with pytest.raises(SystemExit) as red:
            _overlay(tmp_path, monkeypatch, doc)
        assert needle in str(red.value), (label, str(red.value))
        checked += 1
    assert checked >= 12


def test_a_prehistory_act_that_writes_a_terminal_beat_is_refused(tmp_path, monkeypatch):
    forge = {"actor": "p_a", "verb": "create_record", "subject": "p_a"}
    doc = {"setup": _template(prehistory=[forge]), "beats": [{"id": "b1", "kind": "record.created", "actor": "p_a", "terminal": True}]}
    with pytest.raises(SystemExit) as red:
        _overlay(tmp_path, monkeypatch, doc)
    assert "pre-write its own ending" in str(red.value) and "Record.exists" in str(red.value)
    # the controls that LOAD: the same act under a beat that is not terminal, and a terminal beat under an act whose verb writes another cell
    assert CASE in _overlay(tmp_path, monkeypatch, {**doc, "beats": [{**doc["beats"][0], "terminal": False}]})
    assert CASE in _overlay(tmp_path, monkeypatch, {**doc, "setup": _template(prehistory=[{"actor": "p_a", "verb": "argue", "subject": "p_b"}])})


def test_prehistory_goes_through_the_fold_and_a_refusal_fails_the_build(tmp_path, monkeypatch):
    held = lambda w: sum(len(p.ledger) for p in w.persons.values())
    a = _overlay(tmp_path, monkeypatch, {"setup": _realm(prehistory=[ARGUE])})[CASE]
    bare = _overlay(tmp_path, monkeypatch, {"setup": _realm(cast=[{"who": "p_npc_088", "capability": {"copying": 3}}])})[CASE]
    w, control = C.build_case(_case(), 0, a), C.build_case(_case(), 0, bare)
    made = [e for e in w.log if e.kind in {"argument.won", "argument.lost"}]
    assert len(made) == 1 and actor_of(w, made[0]) == "p_npc_088"        # the Event the real RESOLVE made, caused by the act
    # the realm's own build folds events too (`armies_at_build: mustered`, B22.33): the control holds those and nothing more
    assert [e.kind for e in control.log] == [e.kind for e in build_realm(0).log] and held(w) > held(control)                         # WITNESS ran: the engine put claims in the people who saw it
    refused = _overlay(tmp_path, monkeypatch, {"setup": _realm(prehistory=[{"actor": "p_npc_087", "verb": "arrest", "subject": "p_npc_088"}])})[CASE]
    with pytest.raises(Forbidden) as red:
        C.build_case(_case(), 0, refused)
    assert "refused prehistory act 0" in str(red.value) and "arrest.unauthorized" in str(red.value)


def test_run_case_files_a_case_whose_build_is_refused_and_does_not_raise(tmp_path, monkeypatch):
    refused = _overlay(tmp_path, monkeypatch, {"setup": _realm(prehistory=[{"actor": "p_npc_087", "verb": "arrest", "subject": "p_npc_088"}])})[CASE]
    monkeypatch.setitem(C.AUTHORED, CASE, refused)
    r = C.run_case(_case(), 0, "NPC", 1)
    assert r["status"] == "DESIGN-GAP" and r["checks"] == {"R1": False}                  # filed as this case's gap, never as passing
    assert "refused prehistory act 0" in r["why"] and "arrest.unauthorized" in r["why"]
