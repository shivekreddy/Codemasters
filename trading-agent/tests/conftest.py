import pytest

from tests.fake_bybit import FakeBybit


@pytest.fixture
def bybit():
    fake = FakeBybit()
    yield fake
    fake.close()
