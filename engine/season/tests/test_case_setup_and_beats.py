"""B39.11 (`CORE_case` edits 1-4) -- a case builds its own world (`setup:`) and states its beats (`beats:`, `off_arm:`).

What each test observes, and the failure it can see:

  * an UNAUTHORED case is built, played and hashed exactly as `build_at` did (the setup path is not entered), and authoring ONE case moves
    that case's world and no other (so the equality is not a dispatch that never differs);
  * a beat the setup makes happen is held by the on-arm and not by the off-arm (the withheld element), and a beat that does NOT depend on the
    withheld element is reported `BEATS-UNCONTROLLED`, not passed;
  * the `echo` player policy leaves the run's hash equal to the automated run's, and it is CONSULTED (a policy that names a different pick moves
    the hash, so the equality is not a policy that was never called);
  * `knows:` is refused by name at load, in a top-level `cast:` and in a `setup: cast:`;
  * a `who:` resolves to a person id the world holds and to nothing else (a person's NAME is refused, naming whom it names).
"""
import pytest
import yaml

from engine.season.data import files
from engine.season.gaps import Forbidden
from engine.season.harness import corpus_run as C
from engine.season.harness import probes as P
from engine.season.harness import run_cases as RC
from engine.season.loop.driver import SeasonDriver

CASE = "NPC-088"                       # authored on the realm (B39.13); a test overlay of `base: template` builds it in a second, with p_a, p_b, p_c


def _case(cid: str = CASE) -> dict:
    return next(c for c in RC.load_cases("NPC") + RC.load_cases("ARC") if c["id"] == cid)


def _overlay(tmp_path, monkeypatch, doc: dict, cid: str = CASE) -> dict:
    """The overlay `authored_overlay` makes of one case file `doc` in a scratch exercises directory, and the case as the corpus holds it."""
    monkeypatch.setattr(files, "EXERCISES_DIR", tmp_path)
    (tmp_path / f"{cid}.yaml").write_text(yaml.safe_dump({"case": cid, **doc}), encoding="utf-8")
    return C.authored_overlay()


def _setup(**extra) -> dict:
    return {"base": "template", "span_seasons": 2,
            "cast": [{"who": "p_a", "capability": {"copying": 3}, "holds": ["rec_x"]}],
            "records": [{"id": "rec_x", "kind": "text"}],
            "dates": [{"id": "d_x", "venue": "r_hearth", "due_at": 1, "holder": "p_a"}], **extra}


def _hash_after(case: dict, seasons: int, setup=None, authored=None) -> str:
    w = C.build_case(case, 0, authored)
    C.play(w, C.case_chooser(w, setup), seasons)
    return w.content_hash()


def test_an_unauthored_case_hashes_as_before(tmp_path, monkeypatch):
    sample = [c for c in RC.load_cases("NPC") + RC.load_cases("ARC")
              if str(c.get("scale")) in set(C.RUNG_KINDS) and c["id"] not in C.AUTHORED][::5][:6]   # B39.13: an authored case is no sample of the unauthored; B39.14: fewer remain, so the stride is 5
    checked = 0
    for c in sample:
        assert c["id"] not in C.AUTHORED
        old = C.build_at(c, 0)
        d = SeasonDriver(old)
        d.season(P.chooser(old, verbs=C.resolvable_verbs()), question=None, contest_max_depth=old.fixtures.get("contest_max_depth"))
        assert _hash_after(c, 1) == old.content_hash(), c["id"]
        assert C.build_case(c, 0).content_hash() == C.build_at(c, 0).content_hash(), c["id"]
        checked += 1
    assert checked >= 6
    # the falsifier: authoring one case moves that case's tick-0 world, and no sampled other
    ov = _overlay(tmp_path, monkeypatch, {"setup": {"base": "template", "span_seasons": 2, "cast": [{"who": "p_a", "pursuits": {"honour": 0.77}}]}}, sample[0]["id"])
    monkeypatch.setitem(C.AUTHORED, sample[0]["id"], ov[sample[0]["id"]])
    assert C.build_case(sample[0], 0).content_hash() != C.build_at(sample[0], 0).content_hash()
    assert all(C.build_case(c, 0).content_hash() == C.build_at(c, 0).content_hash() for c in sample[1:])


def test_a_beat_matches_on_the_arm_and_not_the_off_arm_and_an_uncontrolled_beat_is_named(tmp_path, monkeypatch):
    doc = {"setup": _setup(ongoing=True),
           "beats": [{"id": "b1", "kind": "date.fired", "subject": "r_hearth"}],
           "off_arm": {"withhold": "dates[0]"}}
    ov = _overlay(tmp_path, monkeypatch, doc)
    monkeypatch.setitem(C.AUTHORED, CASE, ov[CASE])
    case = _case()
    assert C.seasons_for(case) == 2 and C._span_status(case) == "ONGOING"
    on = C.run_case(case, 0, "NPC")
    assert on["status"] == "BEATS 1/1" and on["checks"]["R2"] is True
    assert [r.held for r in on["beats"]["on"]] == [True] and [r.held for r in on["beats"]["off"]] == [False]
    # the withheld element is the whole difference: the same case with no date withheld holds the beat in both arms
    doc["off_arm"] = {"withhold": "cast[0].capability"}      # withholds the skill; the Date, which makes the beat, stays
    monkeypatch.setitem(C.AUTHORED, CASE, _overlay(tmp_path, monkeypatch, doc)[CASE])
    flat = C.run_case(case, 0, "NPC")
    assert flat["status"] == "BEATS-UNCONTROLLED" and flat["checks"]["R2"] is False
    assert [r.held for r in flat["beats"]["off"]] == [True] and flat["beats"]["uncontrolled"] == ["b1"]


def test_echo_policy_leaves_the_hash_equal(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setitem(C.PLAYER_POLICIES, "echo", lambda sheet: seen.append(sheet.person_id) or C.take_ranked(sheet))
    base = {"base": "template", "span_seasons": 2, "cast": [{"who": "p_a", "capability": {"copying": 3}}]}
    case = _case()
    plain = _overlay(tmp_path, monkeypatch, {"setup": base})[CASE]
    played = {name: _overlay(tmp_path, monkeypatch, {"setup": {**base, "player": {"who": "p_a", "policy": name}}})[CASE]
              for name in ("echo", "reversed")}
    ref = _hash_after(case, 2, plain.setup, plain)
    echo = _hash_after(case, 2, played["echo"].setup, played["echo"])
    assert echo == ref
    assert seen and set(seen) == {"p_a"}              # the policy was consulted, and only for the person it names
    assert _hash_after(case, 2, played["reversed"].setup, played["reversed"]) != ref


def test_a_knows_key_is_refused_at_load(tmp_path, monkeypatch):
    knows = [{"subject": "x", "predicate": "y", "value": 1}]
    refused = 0
    monkeypatch.setattr(files, "EXERCISES_DIR", tmp_path)
    for name, doc, load in (("a top-level cast:", {"cast": [{"who": "A", "knows": knows}]}, C.cast_overlay),
                            ("a setup cast:", {"setup": _setup(cast=[{"who": "p_a", "knows": knows}])}, C.authored_overlay)):
        (tmp_path / f"{CASE}.yaml").write_text(yaml.safe_dump({"case": CASE, **doc}), encoding="utf-8")
        with pytest.raises(SystemExit) as red:
            load()
        assert "knows" in str(red.value) and "prehistory" in str(red.value), name
        refused += 1
    assert refused == 2


def test_who_resolves_by_registry_id_only(tmp_path, monkeypatch):
    case = _case()
    monkeypatch.setitem(C.CAST, CASE, [{"who": "Carin Vedel", "role": "protagonist"}])      # the template seats her as p_a, NAMED for her `who`
    by_id = _overlay(tmp_path, monkeypatch, {"setup": {"base": "template", "span_seasons": 2, "cast": [{"who": "p_a", "capability": {"copying": 3}}]}})[CASE]
    w = C.build_case(case, 0, by_id)
    assert w.persons["p_a"].name == "Carin Vedel" and w.persons["p_a"].capability["copying"] == 3
    by_name = _overlay(tmp_path, monkeypatch, {"setup": {"base": "template", "span_seasons": 2, "cast": [{"who": "Carin Vedel", "capability": {"copying": 3}}]}})[CASE]
    with pytest.raises(Forbidden) as red:
        C.build_case(case, 0, by_name)
    assert "p_a" in str(red.value) and "NAME" in str(red.value)
    # on the realm the id is the registry case id's (`p_<slug>`, `boot/realm.py::_slug`), and the realm's person is NAMED for the same man
    from engine.season.boot.realm import _slug
    realm = lambda who: _overlay(tmp_path, monkeypatch, {"setup": {"base": "realm", "span_seasons": 1, "cast": [{"who": who, "capability": {"copying": 3}}]}})[CASE]
    assert f"p_{_slug(CASE)}" == "p_npc_088"
    assert C.build_case(case, 0, realm("p_npc_088")).persons["p_npc_088"].capability["copying"] == 3
    for bad in ("Carin Vedel", CASE):
        with pytest.raises(Forbidden) as red:
            C.build_case(case, 0, realm(bad))
        assert "no person id of this world" in str(red.value) and ("p_npc_088" in str(red.value)) == (bad == "Carin Vedel")
