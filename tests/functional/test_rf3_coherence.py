"""RF3: total, rolls, kept, dropped e subtotal coerentes entre si."""

import pytest

from dice_client import DiceClient
from support.checks import assert_coherent, roll

pytestmark = [pytest.mark.functional, pytest.mark.rf3]


@pytest.mark.parametrize(
    "expression",
    [
        pytest.param("2d6+1d8-3", id="F-301"),
        pytest.param("6d10kh4-3d4kl+7", id="F-302"),
        pytest.param("1d6-2", id="F-303"),
    ],
)
def test_resposta_coerente(client: DiceClient, expression: str) -> None:
    """F-301, F-302, F-303"""
    for seed in range(1, 21):
        assert_coherent(roll(client, expression, seed), expression)
