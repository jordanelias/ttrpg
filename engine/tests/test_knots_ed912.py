"""The knots oracle draws only from a seeded generator (08_FI_04 §5)."""
from engine.dice_engine.draw import seeded
from types import SimpleNamespace

import pytest

from systems.fieldwork.sim import knots


def _actor():
    return SimpleNamespace(attributes={"attr.social.attunement": 5}, disposition=5, ts=40)


def test_form_knot_with_no_rng_raises():
    with pytest.raises(TypeError):
        knots.form_knot("a", "b", None, actor_a_obj=_actor(), actor_b_obj=_actor())


def test_a_knot_with_oneself_is_none():
    assert knots.form_knot("a", "a", None, actor_a_obj=_actor(), actor_b_obj=_actor(),
                           rng=seeded("0123456789abcdef")) is None


def _world_with_knot(tier, strain):
    w = SimpleNamespace(knots={}, convictions={}, knot_id_counter=0)
    w.knots["K1"] = knots.Knot(knot_id="K1", actor_a="a", actor_b="b", tier=tier, strain=strain)
    return w


def _honour_scars(w):
    """The Scar on `honour`, read from conviction.py's own record, not knots.py's consequences dict."""
    from systems.characters.sim import conviction
    st = conviction.get_state("a", w)
    return 0 if st is None else st.scars.get("honour", 0)


def test_a_close_knot_broken_from_positive_strain_lands_the_scar():
    w = _world_with_knot(knots.TIER_CLOSE, 3)
    knots.apply_knot_loss("a", "K1", mode="break", world=w)
    assert _honour_scars(w) == 1
    # control: the same break at strain 0 or below lands none
    for strain in (0, -2):
        w0 = _world_with_knot(knots.TIER_CLOSE, strain)
        knots.apply_knot_loss("a", "K1", mode="break", world=w0)
        assert _honour_scars(w0) == 0
