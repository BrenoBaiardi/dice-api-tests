"""RNF4: rotas e métodos fora do contrato respondem no formato de erro."""

import pytest

from dice_client import DiceClient
from support.checks import assert_error

pytestmark = [pytest.mark.contract, pytest.mark.rnf4, pytest.mark.rf5]


@pytest.mark.parametrize(
    ("path", "status", "code"),
    [("/nao-existe", 404, "NOT_FOUND"), ("/roll", 405, "METHOD_NOT_ALLOWED")],
)
def test_rota_ou_metodo_invalido(client: DiceClient, path: str, status: int, code: str) -> None:
    """C-04"""
    assert_error(client.get(path), status, code)
