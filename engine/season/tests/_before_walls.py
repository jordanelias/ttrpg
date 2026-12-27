"""The fixture for march tests written before v19 TOWN WALLS: their towns have no townspeople on the walls. Everything else the card rules (nobody without men marches, the peacetime entry is judged first) holds in them."""
import pytest

from engine.season.queries import world_q


@pytest.fixture
def before_the_walls(monkeypatch):
    monkeypatch.setattr(world_q, "townsfolk", lambda w, rid: [])
