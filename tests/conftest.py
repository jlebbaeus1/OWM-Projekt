import pytest
from src.owm import hole_wetter


@pytest.fixture
def wetterdaten_berlin():
    return hole_wetter("Berlin").json()
