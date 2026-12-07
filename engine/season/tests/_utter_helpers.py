"""B25.06 (S2B §1): HELPERS FOR A HAND-BUILT `utter`. Not a test file.

`utter` is TYPED (`holds`: the speaker holds a claim on what he speaks of; refused `utterance.empty` otherwise) and DRAWN (`contests: "a standing"`). A test
that plants an `utter` to mint a Proposition (a creed, a WAR or CLAIM utterance, an admission, a covenant's terms) therefore plants the claim the speaker
holds on its subject (`hold`) and folds the act at a PLANTED band (`fold_at`, B25.04's shape for its five tests): Partial is the band whose kinds are the old
undrawn act's (`proposition.uttered` alone), so an assertion on the kinds reads what it read before.
"""
from __future__ import annotations

from ..data.matrix import Step, WriteClass
from ..loop.driver import mint_token
from ..seam.contest import Resolution
from ..state.carriers import Claim

#: the band a planted `utter` folds at: the kinds of the act before it was drawn (`proposition.uttered`, no `proposition.believed`).
UNDRAWN_BAND = "Partial"


def hold(w, actor: str, subject, tag: str) -> None:
    """`actor` holds a claim on `subject` (a firsthand sighting), unless his ledger already holds one: the `holds` conjunct's precondition, planted."""
    p = w.persons[actor]
    if subject is not None and not any(c.subject == subject for c in p.ledger):
        p.ledger.append(Claim(f"c_held_{tag}", actor, subject, "seen", True, w.tick, "firsthand", 100, "own"))


def fold_at(w, d, act, band: str = UNDRAWN_BAND) -> list:
    """`act` folded at a planted `band` through the real fold and gate (`SeasonDriver._fold`), the driver's `act_of` filled as `resolve` fills it; the Events."""
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(band, {}))
    d.act_of.update({e.id: act for e in out})
    return out


def utter(w, d, act, band: str = UNDRAWN_BAND) -> list:
    """A hand-built `utter`: the held claim on its subject planted, then folded at `band`; the Events."""
    hold(w, act.actor, (act.payload or {}).get("subject") if isinstance(act.payload, dict) else None, act.id)
    return fold_at(w, d, act, band)


def utter_logged(w, d, act, band: str = UNDRAWN_BAND) -> list:
    """`utter`, its Events then logged as a season logs them (the shape of the `_fold`/`_resolve` helpers that call `resolve` and extend `w.log`)."""
    out = utter(w, d, act, band)
    w.log.extend(out)
    return out
