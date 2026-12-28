import pytest
from hypothesis import given

from dice_client import DiceClient
from support.checks import assert_stats_match, stats
from support.strategies import expressions

pytestmark = [pytest.mark.property, pytest.mark.rf6]

# Pequenas o bastante para enumerar: no máximo 6 dados de 6 faces.
ENUMERABLE = expressions(max_terms=3, max_count=2, max_faces=6, max_constant=20, allow_keep=False)


@given(expression=ENUMERABLE)
def test_stats_igual_a_enumeracao(client: DiceClient, expression: str) -> None:
    """P-601"""
    assert_stats_match(stats(client, expression), expression)
