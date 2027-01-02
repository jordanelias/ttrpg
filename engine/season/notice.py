"""THE NOTICE DRAW: whether a bystander a channel admits to a deed saw it (moved out of `epistemic.py`).

Its own module because it sums the watcher's effort by `seam/wrappers/sigma.py::advantage_sigma`, and `sigma` imports `epistemic`. `loop/witness.py` calls it. Channel and covert
rosters are read off `epistemic` at the call (`EP.`), the one binding a planted test replaces."""
from __future__ import annotations

from typing import Optional

from engine.dice_engine.dice_engine import DEGREE_LABEL, degree_from_net
from engine.substrate import composition

from . import epistemic as EP
from .data.requires import Observation
from .data.rosters import DIFFICULTY_LEVELS, ENDING_VERDICT, deed_band_operands, require_member, roster
from .data.verbs import DEED_KINDS, VERB_TABLE, counterparty_of
from .epistemic import NOTICE_ROLL
from .queries import cache
from .queries.person_q import JOURNEY_KINDS, LIE_CALLED
from .queries.inputs import SocialContestInput
from .loop.sides import seat_named_by
from .state.attribution import causing_act, live_cover
from .state.carriers import EFFORT, Event, effort_of
from .state.ids import draw_factory
from .state.world import World


# ---------------------------------------------------------------------------
# B11.66 (`18_DETERMINISM_notice_is_a_draw`, A-24, A-30; closes C-02) -- WHETHER A BYSTANDER NOTICES A DEED IS A DRAW.
#
# `observers_for` says who a channel ADMITS to an Event; at `notice_arm: on` an admitted bystander of a DEED then draws once whether he saw it, and what he saw. THE ARM SHIPS `on` (R07.fi, B98.18);
# at `off` (the control) nothing below is read, the fan is the channels' alone. The odds are state: his pool is the `notice` site's `dice` row (his `inquiry` skill through the one pool rule,
# `queries/cache.py::notice_pools`), his Perception is its `edge` row (`notice_edges`), and the obstacle is the one composer's (`social_contest.roll`'s own `obstacle`). The draw is the
# one sampler on a stream keyed to the pair, so it moves no other draw and does not depend on deposit order.
# ---------------------------------------------------------------------------
NOTICE_ARMS = roster("notice_arms")


SET_OUT = {VERB_TABLE["move"].emits[0]} | JOURNEY_KINDS & set(VERB_TABLE["comply"].emits)      # the kinds a journey begins by, of one's own accord or as ordered

def notice_on(w: "World") -> bool:
    """IS `Fixtures.notice_arm` `on` (B11.66, `H-496`), held to `rosters.yaml: notice_arms`: an unknown arm raises, as `told_pairing_on` does, so a misspelt arm cannot read as the control."""
    arm = w.fixtures.get("notice_arm")
    require_member(arm, NOTICE_ARMS, f"notice_arm {arm!r} is not in the roster", "H-496",
                   law="`told_pairing_on`'s precedent: an unrecognised arm silently reading `off` would make a sweep of the arm report the control twice")
    return arm == "on"


def gave_verdict(e: "Event", pid: str) -> bool:
    """DID `pid` GIVE A VERDICT OF HIS OWN IN THE SITTING `e` REPORTS (its `ending` lines): a hearer of a rally, a judge on a bench. He took part, so he is no bystander."""
    return any(line[0] == ENDING_VERDICT and line[1] == pid for line in e.ending)


def notice(w: "World", pid: str, e: "Event", ch: str, trail: Optional[dict] = None, absent: bool = False) -> Optional[str]:
    """THE BAND OF `pid`'s NOTICE OF `e`, admitted by channel `ch` -- a label of the one ladder -- or `None` where the pair is out of scope and deposits as the channel gives it.

    SCOPE. A pair draws iff `e` is a deed (`DEED_KINDS`, the kinds a deed Event deposits) and `pid` is neither the doer of the act that caused `e` (read from the act store through
    `e.causes`; an Event carries no actor), nor the person that act is aimed at (the operand its verb row names as `counterparty`, or asks to be with the doer: the man fought, tended or taught), nor a subject of its changes, nor an end of an edge its changes name (`epistemic._public_edge_ends`: the dismissed, the freed, the robbed), nor one who held, this season, the seat it was a contest for (`opposed_by: holder`), nor one who gave a verdict in it (`gave_verdict`). A `public` verb row's deed deposits to the co-present, those the PRECEDENCE HEAD channel (`WITNESS_CHANNELS[0]`,
    presence) or his own watch (`WATCH_CHANNEL`, v17 NOTICE/3) admitted, without a draw: the act's publicity is the channel's eligibility. [ASSUMPTION; medium; Jordan to correct: a public deed
    still draws for a person any other later channel admitted -- basis: the source says "to the co-present", and a seat or a document is not presence.]

    ODDS. His pool is `queries/cache.py::notice_pools`' and his net sigma `notice_edges`' (both barrier maps, built beside the presence index: WITNESS computes neither). The obstacle is
    composed by the one composer (`social_contest.roll`, which composes `modules/social_contest/roll.py::obstacle` and rolls `roll_net_continuous` on it): the difficulty of the
    level `Fixtures.notice_ob` names, raised ONE LEVEL (to the next member of `difficulty_levels`, the heaviest holding at the heaviest) where `ch` is neither the precedence head nor his own watch (`WATCH_CHANNEL`) and one
    more where the kind is in `rosters.yaml: covert_kinds`, the doer's live cover's `forgery_quality` (`conceal`'s band, as an examination of the cover reads it) where he holds one, and
    (B12c.09, `IS-B3-SE-05`) the `deed_band` member where the deed Event's own `degree` is a band of the ladder: `rosters.yaml: deed_band_step`'s step for it, Overwhelming most and Failure
    not at all (a deed done well is noticed less often; a deed with no band, or a combat degree, lists no term).
    [ASSUMPTION; medium; Jordan to correct: "one level" is the next member of the ladder -- basis: `difficulty_levels` is the one ordered ladder, sized by `difficulty_ob`.]
    THE DRAW is keyed `H(world_seed, tick, pid, "notice:" + e.id)` (A-30): his own stream for this Event, so it moves no other draw. Nothing is written.

    `absent` (ED-FA-0158): they were not there and only may get wind of it, so that it was done against them tells them nothing by itself.

    `trail`, where given, is filled `{(pid, e.id): (Observation, ...)}` with the reason trail (D-U1-06): the band, the level `notice_ob` names, the two level steps, the cover's quality,
    and every term the composer made the obstacle of -- WITNESS records it on the deposit's `observed`."""
    if e.kind not in DEED_KINDS or EP.arrived_paper(e):      # SITES: nobody draws to notice what is put in their own hands
        return None
    if e.kind == LIE_CALLED:
        return None                 # LIES: said out loud to everybody there
    if ch == "reach" and EP.realm_news(e.kind):
        return None                 # NEWS (v19): news of the realm is told in every town, and nobody draws to hear it
    act = causing_act(w, e)
    row = VERB_TABLE.get(act.verb) if act is not None else None
    # THE PERSON THE ACT IS AIMED AT is a party, not a bystander: the operand the verb row names as its `counterparty` (`data/verbs.py::counterparty_of`; `give`'s `to`, `challenge`'s `subject`) holds the deed as the doer does.
    # So is one the row's cell asks to be WITH the doer (`VerbRow.with_operands`), whichever band the act came out at: `fight`, `tend` and `train` name no counterparty and are done to a man's face.
    if act is None and e.kind == "body.changed":
        return None                 # KNOW-017: a body that changes with no act behind it (healing, hunger, sickness) is nobody's covert deed: who stands there sees it
    pay = act.payload if act is not None and isinstance(act.payload, dict) else {}
    if e.kind == "seize.resisted" and any(t.kind == "hold" and t.live and t.object == pay.get("subject") for t in w.persons[pid].tenures):
        return None                 # KNOW-063: who held on to it knows it was tried
    aimed = act is not None and (pid == counterparty_of(act.verb, pay) or (row is not None and any(pay.get(o) == pid for o in row.with_operands())))
    if (act is not None and act.actor == pid) or (aimed and not absent) or gave_verdict(e, pid) or EP._location_closed(w, e, pid):
        return None
    head = ch in (EP.WITNESS_CHANNELS[0], EP.WATCH_CHANNEL)      # v17 NOTICE/3: a watch is no harder than standing there
    if head and row is not None and row.public:
        return None
    # WHERE THEY WENT: whoever is in the room with somebody who sets out for another town, or comes in from the road, sees them go or come, unless they travel under a cover. Inside one town nobody sets out, and who
    # comes has come the same day.
    if head and act is not None and e.kind in JOURNEY_KINDS and (e.kind in SET_OUT or e.day != act.day) and live_cover(w, act.actor) is None:
        return None
    if any(c.subject and pid in EP._public_edge_ends(w, c.subject) for c in e.changes):
        return None
    from .seam.wrappers.pool import pool_pair, skill_score, untrained       # at the call: `seam/` imports this module
    # The officer who withstood a dismissal, whose Event changes no edge; one who lost the seat later in the lap withstood it too, and WITNESS reads the world after both.
    seat = seat_named_by(w, act, row.contests) if row is not None and row.contests else None
    if seat is not None and any(t.kind == "hold" and t.object == seat and (t.live or t.until == e.emitted_at) for t in w.persons[pid].tenures):
        return None
    fx = w.fixtures
    levels = DIFFICULTY_LEVELS
    base = fx.get("notice_ob")
    steps = (not head) + (e.kind in EP.COVERT_KINDS)
    raised = levels[min(levels.index(base) + steps, len(levels) - 1)]
    cover = live_cover(w, act.actor) if act is not None else None
    quality = float(w.records[cover].forgery_quality) if cover is not None else 0.0
    pool = cache.notice_pools(w)[pid]
    # B12c.10 (`IS-B3-SE-06` (5); design (8)): A DEEPER ACT IS LIKELIER TO BE SEEN -- the act's `effort` (CP-T01-05, `Fixtures effort_level` per slot) brings the watcher the levels the roller's own effort
    # brings the roller (`sigma.advantage_sigma`, the one summing of named levels), added to his own edge. An act at effort 0 (the shipped chooser forms none) adds nothing and the draw is the old one exactly.
    effort = effort_of(act) if act is not None else 0
    edge = cache.notice_edges(w)[pid]
    if effort:
        from .seam.wrappers.sigma import advantage_sigma
        edge = edge + advantage_sigma(fx, {EFFORT: effort})
    # ED-FA-0158: A DEED DONE IN SECRET IS HIDDEN BY ITS DOER'S `deceit`: their score stands against the watcher, where anyone untrained (and any other deed) opposes with the untrained score.
    hides = float(skill_score(w, w.persons[act.actor], "deceit")) if act is not None and e.kind in EP.COVERT_KINDS and act.actor in w.persons else None
    operands = deed_band_operands(e.degree)       # a deed whose own band the fold knows (B12c.09): the ladder's four labels; a combat degree or none is no band; the one owner is `data/rosters.py`
    inp = SocialContestInput(
        pool=pool, opposition=hides, obstacle_operands=operands, obstacle_ceiling=fx.get("obstacle_ceiling"), obstacle_refusal_multiple=fx.get("obstacle_refusal_multiple"),
        leverage=edge, difficulty=fx.get("difficulty_ob")[raised], pool_default=untrained(fx), pool_add=pool_pair(fx, cache.NOTICE_SITE)[0],
        opposition_rate=fx.get("opposition_rate"), forgery_quality=quality, ceiling_per_pool=fx.get("ceiling_per_pool"), ceiling_form=fx.get("ceiling_form"))
    margin = composition.require(NOTICE_ROLL)(inp, draw_factory(w.world_seed, lambda: w.tick)(pid, f"notice:{e.id}"))
    band = DEGREE_LABEL[degree_from_net(margin.net, margin.ob)]
    if trail is not None:
        trail[(pid, e.id)] = tuple(Observation(e.id, f"notice:{name}", value) for name, value in
                                   (("band", band), ("level", base), ("channel_step", int(not head)), ("covert_step", int(e.kind in EP.COVERT_KINDS)),
                                    ("cover_quality", quality), *((("effort", effort),) if effort else ()), *margin.terms))
    return band
