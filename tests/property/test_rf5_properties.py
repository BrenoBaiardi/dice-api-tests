import pytest
from hypothesis import given
from hypothesis import strategies as st

from dice_client import DiceClient
from support.checks import assert_error

pytestmark = [pytest.mark.property, pytest.mark.rf5]

# Mistura texto arbitrário com texto feito dos símbolos da notação, que chega mais longe no parser.
TEXTS = st.one_of(st.text(max_size=250), st.text(alphabet="0123456789dkhlDKHL+- x.", max_size=30))


@pytest.mark.parametrize("path", ["/roll", "/stats"])
@given(expression=TEXTS)
def test_texto_arbitrario_nunca_quebra(client: DiceClient, path: str, expression: str) -> None:
    """P-501"""
    response = client.post_json(path, {"expression": expression})

    if response.status_code != 200:
        assert_error(response, 422)
