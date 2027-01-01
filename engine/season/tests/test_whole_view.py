"""`harness/whole_view.py`, the whole record of a played world (`proposals/2027-01-01-chronicle.md` sections 1 and 6)."""
from __future__ import annotations

import base64
import gzip
import json
from types import SimpleNamespace

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.requires import Observation
from ..data.states import state_line
from ..harness import populated
from ..harness import whole_view as V
from ..loop.driver import mint_token
from ..loop.matter import _write_body
from ..queries import world_q as Q


def test_the_record_holds_every_act_and_every_trouble_that_stood_and_changes_nothing():
    w = build_realm(0, 15)

    def hurt(w):
        """ONE TROUBLE BROUGHT ABOUT, NOT WAITED FOR (ED-IN-0635; one stood by chance in 3 of 8 such worlds): a lord is badly hurt as the second season opens."""
        if w.tick == 1:
            step, w.step = w.step, Step.MATTER
            who = next(h.subject for o in sorted(w.offices) if o.startswith("off_lord_terr_") and (h := Q.hold_force(w, o)) is not None)
            body = w.persons[who].body_ceiling // 10
            _write_body(w, mint_token(w, WriteClass.MATTER), who, w.persons[who], body, observed=(Observation(who, "body", body),))
            w.step = step
    populated.run(2, 0, w=w, on_season=hurt)
    before = w.content_hash(), len(w.log)
    d = V.record(w)
    assert (w.content_hash(), len(w.log)) == before

    packed = V.page(d, V.PAGE).partition('type="text/plain">')[2].partition("</script>")[0]
    assert json.loads(gzip.decompress(base64.b64decode(packed))) == json.loads(json.dumps(d, default=str))      # the page holds all of it

    told = {a["who"] for a in d["acts"].values()}
    assert {a.id for a in V.CH._act_of(w).values()} <= set(d["acts"]) and len(told) > 5
    assert all(u in d["acts"] for a in d["acts"].values() for u in a["led"])                # every step back leads somewhere
    assert all(0 <= t["opened"] < w.tick for t in d["troubles"])
    who = next(p for _i, p in sorted(w.persons.items()) if not p.is_cohort and Q.ambitions(w, p))
    aim = Q.ambitions(w, who)[0]
    stood = lambda: {r[5] for r in V._aims(w, V.Words(w, V.CH.telling(), {})) if r[:2] == [who.id, aim]}
    assert stood() == {"held"}
    edge = next(t for t in who.tenures if t.kind == "commit" and t.object == aim and t.live)
    edge.until = w.tick - 1                          # given up in the last season played
    w.discard_caches()
    assert stood() == {"past"}
    edge.until = None
    w.discard_caches()
    shown = {(t["kind"], t["place"], tuple(t["sides"])) for t in d["troubles"]}
    assert shown >= {t[:3] for r in w.readings for t in r["troubles"]}
    assert all(d["troubles"][t["root"]]["root"] == t["root"] for t in d["troubles"]) and shown
    assert all(t["opener"] in d["acts"] for t in d["troubles"] if t["opener"])


def test_a_line_reached_and_left_is_seen_and_a_death_is_no_recovery():
    """Two people past a line at one close: at the next, one has healed and one is gone."""
    at = state_line("scars", "crisis")
    w = build_realm(0, 15)
    figures = {f: {} for f in V.FIGURES}
    w.readings = [{"season": s, "troubles": [], "figures": {**figures, "age": age, "scars": scars}} for s, age, scars in (
        (-1, {"a": 30, "b": 30}, {}), (0, {"a": 30, "b": 30}, {"a": at, "b": at}), (1, {"a": 30}, {}))]
    seen = [(whose, i, past) for f, whose, line, i, past, _by in V.crossings(w) if (f, line) == ("scars", "crisis")]
    assert seen == [("a", 1, True), ("b", 1, True), ("a", 2, False)]

    # a duel writes the loser's health with its ceiling after it, and what both learned to the same field: the first is a wound, the second a skill and no health
    wound, skill = (SimpleNamespace(subject="a", field="body", delta=((True, x), (True, y)) if isinstance(x, dict) else ((True, x, 1000), (True, y, 1000)))
                    for x, y in ((1000, 100), ({"arms": 5}, {"arms": 6})))
    assert (V._from_to(wound), V._field(wound, 0, {})) == ([1000, 100], "body") and (V._from_to(skill), V._field(skill, 0, {})) == ([], "capability")
