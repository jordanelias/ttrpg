"""The one place a test folds a seat turnover at a writing band instead of drawing it.

B21.14 (BIND_C commit C3): `confer`, `revoke` and `succeed` contest the prize `a seat` (as `establish` has since B21.09), so the
seam's draw decides their band and a Failure writes nothing. A test whose question is the turnover's FOLD -- its admission, the
write gate, the effect, what it emits and who hears it -- and not the draw asks for `seat_at_success`: every act contesting `a seat`
is folded at Success through the real `_fold` (its own `_admits`, the gate, the effect), the shape B21.09 gave the founding's
helpers (`test_cr25_computed_establish._act`). Every other contest is drawn as shipped. A test whose question is the draw
(`test_vb_c_turnover.py::test_c3_confer_revoke_succeed_band_on_a_hand_built_world`, the realm pins) must NOT use this. Name the
fixture at the site; the reason is here.

B21.56 (BIND_D commit D3): `issue` contests `a standing` against its executor, and the band is written into the writ (`force`) and
picks its kind (`dispensation.ignored` at Failure). A test whose question is the writ's fold -- its clauses, the mint, the content,
who comes to hold or read it -- and not the draw asks for `writ_at_success`: every `issue` is folded at Success through the real
`_fold`. Keyed on the VERB, not the prize: `a standing` is also `tell`'s and `arrest`'s, which stay drawn. The draw's own test is
`test_vb_d_orders.py::test_d3_a_writ_is_minted_at_every_band_with_its_force`, which must NOT use it.
"""
import pytest

from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.season.data.verbs import VERB_TABLE
from engine.season.loop.driver import SeasonDriver
from engine.season.seam import Resolution

SEAT = VERB_TABLE["confer"].contests          # the prize, read off the row (`a seat`), never spelt here
assert SEAT and VERB_TABLE["revoke"].contests == SEAT == VERB_TABLE["succeed"].contests, SEAT


@pytest.fixture
def seat_at_success(monkeypatch):
    drawn = SeasonDriver._contest

    def at_success(self, w, token, a, contests, contest_max_depth, host=None):
        if contests and contests[0] == SEAT:
            return self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.SUCCESS], {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    monkeypatch.setattr(SeasonDriver, "_contest", at_success)


WRIT = "issue"
assert VERB_TABLE[WRIT].contests, WRIT


@pytest.fixture
def writ_at_success(monkeypatch):
    drawn = SeasonDriver._contest

    def at_success(self, w, token, a, contests, contest_max_depth, host=None):
        if a.verb == WRIT:
            return self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.SUCCESS], {}))
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    monkeypatch.setattr(SeasonDriver, "_contest", at_success)


# B28.02 (S1-B §1): `give` contests `a standing` against its receiver, so the seam's draw decides whether the hand-over takes (a Failure writes nothing and
# emits the declined tender). A test whose question is the hand-over's FOLD -- its clauses, the gate's `handover`, the effect, what it emits and who comes to
# hold or read the paper -- and not the draw asks for `give_at_success`: every `give` is folded at Success through the real `_fold`, whether it reaches the fold
# through the seam (`_contest`) or a test folds it by hand with no band (`_fold(w, token, act)`, which a band-keyed row refuses). Keyed on the VERB, as
# `writ_at_success` is. The draw's own tests are `test_vm_s1_b_documents.py`, which must NOT use it.
GIVE = "give"
assert VERB_TABLE[GIVE].contests, GIVE


@pytest.fixture
def give_at_success(monkeypatch):
    drawn, folded = SeasonDriver._contest, SeasonDriver._fold
    success = Resolution(DEGREE_LABEL[Degree.SUCCESS], {})

    def at_success(self, w, token, a, contests, contest_max_depth, host=None):
        if a.verb == GIVE:
            return folded(self, w, token, a, success)
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    def fold(self, w, token, a, resolution=None, *, formed=None):
        return folded(self, w, token, a, success if resolution is None and a.verb == GIVE else resolution, formed=formed)

    monkeypatch.setattr(SeasonDriver, "_contest", at_success)
    monkeypatch.setattr(SeasonDriver, "_fold", fold)


# B28.06 (S1-D §3): `challenge` contests `a standing` against the challenged, so the seam's draw decides how the call-out lands (a Failure, laughed off,
# still mints and emits `challenge.failed`). A test whose question is what follows the issue -- the Record, its stakes, `accept` on it, the duel -- and not the
# draw asks for `challenge_at_success`: every `challenge` is folded at Success through the real `_fold`, by either road (`give_at_success`'s shape). Keyed on the
# VERB. The draw's own tests are `test_vm_s1_d_grievance.py`, which must NOT use it.
CHALLENGE = "challenge"
assert VERB_TABLE[CHALLENGE].contests, CHALLENGE


@pytest.fixture
def challenge_at_success(monkeypatch):
    drawn, folded = SeasonDriver._contest, SeasonDriver._fold
    success = Resolution(DEGREE_LABEL[Degree.SUCCESS], {})

    def at_success(self, w, token, a, contests, contest_max_depth, host=None):
        if a.verb == CHALLENGE:
            return folded(self, w, token, a, success)
        return drawn(self, w, token, a, contests, contest_max_depth, host)

    def fold(self, w, token, a, resolution=None, *, formed=None):
        return folded(self, w, token, a, success if resolution is None and a.verb == CHALLENGE else resolution, formed=formed)

    monkeypatch.setattr(SeasonDriver, "_contest", at_success)
    monkeypatch.setattr(SeasonDriver, "_fold", fold)


# B28.09 (S1-B §3): `covenant` is a drawn task, so the seam's draw decides whether the instrument is drawn up (a lost draw mints nothing and emits `covenant.failed`). A test whose question is the covenant's
# FOLD or what comes after it -- the mint, the content, who holds or reads it, the two parties' commits, a march under it -- and not the draw asks for `covenant_at_success`: every `covenant` is
# folded at Success through the real `_fold` (the band an undrawn instrument reads as). Every other verb is drawn as shipped. The draw's own tests are `test_vm_s1_b_documents.py`'s, which must NOT use it.
@pytest.fixture
def covenant_at_success():
    from ._commit_helpers import covenants_at
    with covenants_at():
        yield


# v19 WAR AND PEACE: a head declares only for a reason, on a demand that has stood a season, and after the King was asked (`world_q.war_stage`). A test whose question is the war itself -- its
# Proposition, who wages it, its fields, its peace -- and not how it is come to asks for `war_at_will`: every declaration `may_declare` admits opens a war, for nothing named. The road to war has
# its own tests, `test_v19_war_last_resort.py`, which must NOT use it.
@pytest.fixture
def war_at_will(monkeypatch):
    from engine.season.queries import world_q
    monkeypatch.setattr(world_q, "war_stage", lambda w, p, own, target: None if own == target or world_q.at_war(w, own, target) else world_q.WAR_OPEN)
    monkeypatch.setattr(world_q, "war_aim", lambda w, p, own, target: None)
