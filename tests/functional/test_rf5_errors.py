"""RF5: formato de erro; 400 para JSON malformado, 422 para entrada inválida."""

import pytest

from dice_client import DiceClient
from support.checks import assert_error

pytestmark = [pytest.mark.functional, pytest.mark.rf5]

ENDPOINTS = ["/roll", "/stats"]


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("body", ["{", "{'a':1}", '{"expression":"d6",}'])
def test_json_malformado(client: DiceClient, path: str, body: str) -> None:
    """F-501, F-502"""
    assert_error(client.post_raw(path, body), 400, "INVALID_JSON")


@pytest.mark.parametrize("path", ENDPOINTS)
def test_corpo_vazio(client: DiceClient, path: str) -> None:
    """F-503"""
    assert_error(client.post_raw(path, ""), 400, "INVALID_JSON")


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("payload", [[], "d6", 1, None])
def test_corpo_que_nao_e_objeto(client: DiceClient, path: str, payload: object) -> None:
    """F-504"""
    assert_error(client.post_json(path, payload), 422, "INVALID_REQUEST")


@pytest.mark.parametrize("payload", [{}, {"seed": 1}])
def test_expressao_ausente(client: DiceClient, payload: object) -> None:
    """F-505"""
    assert_error(client.roll(payload), 422, "INVALID_REQUEST")


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("expression", [123, None, ["d6"]])
def test_tipo_de_expressao(client: DiceClient, path: str, expression: object) -> None:
    """F-506"""
    response = client.post_json(path, {"expression": expression})

    assert_error(response, 422, "INVALID_REQUEST")


@pytest.mark.parametrize("seed", ["abc", 42.5, "42", 42.0, True])
def test_tipo_de_seed(client: DiceClient, seed: object) -> None:
    """F-507"""
    assert_error(client.roll({"expression": "d6", "seed": seed}), 422, "INVALID_REQUEST")


@pytest.mark.parametrize("seed", [-1, 2**53])
def test_seed_fora_da_faixa(client: DiceClient, seed: int) -> None:
    """F-508"""
    assert_error(client.roll({"expression": "d6", "seed": seed}), 422, "INVALID_REQUEST")


@pytest.mark.parametrize("path", ENDPOINTS)
def test_campo_desconhecido(client: DiceClient, path: str) -> None:
    """F-509"""
    response = client.post_json(path, {"expression": "d6", "x": 1})

    assert_error(response, 422, "INVALID_REQUEST")


@pytest.mark.parametrize("path", ENDPOINTS)
def test_position_aponta_o_caractere_invalido(client: DiceClient, path: str) -> None:
    """F-510"""
    error = assert_error(client.post_json(path, {"expression": "2d6+x"}), 422, "SYNTAX_ERROR")

    assert error["position"] == 4


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("content_type", ["text/plain", None])
def test_content_type_nao_json(client: DiceClient, path: str, content_type: str | None) -> None:
    """F-511"""
    response = client.post_raw(path, '{"expression":"d6"}', content_type)

    assert_error(response, 422, "INVALID_REQUEST")


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize(
    ("expression", "code"),
    [("0d6", "INVALID_DICE_COUNT"), ("1d0", "INVALID_FACES")],
)
def test_contagem_e_faces_zero(client: DiceClient, path: str, expression: str, code: str) -> None:
    """F-512"""
    assert_error(client.post_json(path, {"expression": expression}), 422, code)
