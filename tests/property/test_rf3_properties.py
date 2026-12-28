import pytest
from hypothesis import given

from dice_client import DiceClient
from support.checks import assert_coherent, roll
from support.strategies import SEEDS, expressions

pytestmark = [
    pytest.mark.property,
    pytest.mark.rf1,
    pytest.mark.rf2,
    pytest.mark.rf3,
]


@given(expression=expressions(), seed=SEEDS)
def test_invariantes_em_expressoes_validas(client: DiceClient, expression: str, seed: int) -> None:
    """P-301"""
    assert_coherent(roll(client, expression, seed), expression)
