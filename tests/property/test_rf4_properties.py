import pytest
from hypothesis import given

from dice_client import DiceClient
from support.checks import roll
from support.strategies import SEEDS, expressions

pytestmark = [pytest.mark.property, pytest.mark.rf4]


@given(expression=expressions(), seed=SEEDS)
def test_duas_chamadas_iguais(client: DiceClient, expression: str, seed: int) -> None:
    """P-401"""
    assert roll(client, expression, seed) == roll(client, expression, seed)
