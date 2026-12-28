"""RNF1: valor-limite de tamanho, dados, faces e constantes."""

import pytest

from dice_client import DiceClient
from support.checks import assert_coherent, assert_error, roll, stats

pytestmark = [pytest.mark.functional, pytest.mark.rnf1]

ENDPOINTS = ["/roll", "/stats"]
LENGTH_200 = "10" + "+1" * 99
LENGTH_201 = "100" + "+1" * 99


def test_200_caracteres_em_roll(client: DiceClient) -> None:
    """F-701"""
    assert len(LENGTH_200) == 200
    assert roll(client, LENGTH_200)["total"] == 109


def test_200_caracteres_em_stats(client: DiceClient) -> None:
    """F-702"""
    body = stats(client, LENGTH_200)

    assert (body["min"], body["max"]) == (109, 109)


@pytest.mark.parametrize("path", ENDPOINTS)
def test_201_caracteres(client: DiceClient, path: str) -> None:
    """F-701, F-702"""
    assert len(LENGTH_201) == 201
    response = client.post_json(path, {"expression": LENGTH_201})

    assert_error(response, 422, "EXPRESSION_TOO_LONG")


@pytest.mark.parametrize(
    "expression",
    [
        pytest.param("100d6", id="F-703"),
        pytest.param("50d6+50d6", id="F-704"),
        pytest.param("1d1000", id="F-705"),
        pytest.param("100d1000", id="F-708"),
    ],
)
def test_no_limite_em_roll(client: DiceClient, expression: str) -> None:
    """F-703, F-704, F-705, F-708"""
    assert_coherent(roll(client, expression, seed=1), expression)


@pytest.mark.parametrize(
    ("expression", "code"),
    [
        pytest.param("101d6", "TOO_MANY_DICE", id="F-703"),
        pytest.param("50d6+51d6", "TOO_MANY_DICE", id="F-704"),
        pytest.param("1d1001", "TOO_MANY_FACES", id="F-705"),
    ],
)
def test_acima_do_limite_em_roll(client: DiceClient, expression: str, code: str) -> None:
    """F-703, F-704, F-705"""
    assert_error(client.roll({"expression": expression}), 422, code)


@pytest.mark.parametrize(
    ("expression", "minimum", "maximum", "mean"),
    [
        pytest.param("20d6", 20, 120, 70.0, id="F-706"),
        pytest.param("1d100", 1, 100, 50.5, id="F-707"),
        pytest.param("20d100", 20, 2000, 1010.0, id="F-708"),
    ],
)
def test_no_limite_em_stats(
    client: DiceClient, expression: str, minimum: int, maximum: int, mean: float
) -> None:
    """F-706, F-707, F-708"""
    body = stats(client, expression)

    assert (body["min"], body["max"]) == (minimum, maximum)
    assert body["mean"] == pytest.approx(mean, abs=1e-6)
    assert len(body["distribution"]) == maximum - minimum + 1
    total_probability = sum(item["probability"] for item in body["distribution"])
    assert total_probability == pytest.approx(1.0, abs=1e-9)


@pytest.mark.parametrize(
    ("expression", "code"),
    [
        pytest.param("21d6", "TOO_MANY_DICE", id="F-706"),
        pytest.param("10d6+11d6", "TOO_MANY_DICE", id="F-706-soma"),
        pytest.param("1d101", "TOO_MANY_FACES", id="F-707"),
    ],
)
def test_acima_do_limite_em_stats(client: DiceClient, expression: str, code: str) -> None:
    """F-706, F-707"""
    assert_error(client.stats({"expression": expression}), 422, code)


def test_constante_no_limite(client: DiceClient) -> None:
    """F-709"""
    assert roll(client, "1000000")["total"] == 1_000_000
    assert_coherent(roll(client, "1d6-1000000", seed=1), "1d6-1000000")

    constant = stats(client, "1000000")
    assert (constant["min"], constant["max"]) == (1_000_000, 1_000_000)
    negative = stats(client, "1d6-1000000")
    assert (negative["min"], negative["max"]) == (-999_999, -999_994)


@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("expression", ["1000001", "1d6-1000001"])
def test_constante_acima_do_limite(client: DiceClient, path: str, expression: str) -> None:
    """F-709"""
    response = client.post_json(path, {"expression": expression})

    assert_error(response, 422, "CONSTANT_TOO_LARGE")


@pytest.mark.rf5
@pytest.mark.parametrize("path", ENDPOINTS)
@pytest.mark.parametrize("expression", ["999999999999999999999d6", "1d999999999999999999999"])
def test_numero_enorme(client: DiceClient, path: str, expression: str) -> None:
    """F-710"""
    assert_error(client.post_json(path, {"expression": expression}), 422)
