"""The worlds of tests that lay down the wrongs they ask about, or list everybody who holds one: dealt none of the old quarrels (`deck/quarrels.yaml`, ED-FA-0171). Import the fixture and ask for it."""
import pytest

from ..data import tensions


@pytest.fixture
def no_old_quarrels():
    with tensions.deck_replaced(tuple(c for c in tensions.deck() if c.family != "quarrel")):
        yield
