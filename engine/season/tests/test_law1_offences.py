"""v17 LAW-1 (K03, K06 tags): the eleven offence rows. No step of the loop reads one yet (CRT-1 is the first reader), so what is observed
is the loaded rows against the rosters the game runs on: an event kind the game never writes, a sentence or a tag it cannot use, is a failure."""
import pytest

from engine.season.data import content
from engine.season.data.rosters import roster
from engine.season.data.verbs import EVENT_KINDS
from engine.season.gaps import Unspecified

# `13_content.md` D1: only `custody` and `ban`; an oath sentence is left off, so the court's default applies. v19 SENTENCE: CN's "none" is written `none`, so that court gives no sentence.
SENTENCES = {"forgery": ("custody", "ban"), "destroying_record": ("custody", "ban"), "damaging_building": (None, None),
             "laying_waste": ("custody", "ban"), "killing": ("custody", "ban"), "wounding": (None, "none"),
             "unlawful_holding": ("custody", "ban"), "defying_order": (None, "ban"), "resisting_arrest": ("custody", "none"),
             "conspiracy": ("custody", "ban"), "false_identity": ("custody", "none")}


def test_every_agreed_offence_has_a_row_the_game_can_act_on():
    rows = {o.id: o for o in content.offences()}
    assert set(rows) == set(SENTENCES)
    tags = roster("pursuits")
    checked = 0
    for oid, o in rows.items():
        assert set(o.events) <= EVENT_KINDS, f"{oid}: {sorted(set(o.events) - EVENT_KINDS)} is written by nothing"
        assert (o.civil, o.church) == SENTENCES[oid], oid
        assert o.tag in tags, f"{oid}: tag {o.tag!r} is no pursuit, so nothing a person holds can bear on it"
        checked += 1
    assert checked == len(SENTENCES)
    with pytest.raises(Unspecified, match="written by nothing"):
        content.parse_offences({"ids": ["x"], "offences": [{"id": "x", "events": ["person.dead"]}]})
