"""RF1: interpretar NdX e constantes com + e -."""

import pytest

from dice_client import DiceClient
from support.checks import assert_coherent, assert_error, roll

pytestmark = [pytest.mark.functional, pytest.mark.rf1]

SEEDS = range(1, 21)


@pytest.mark.parametrize(
    "expression",
    [
        pytest.param("3d6", id="F-101"),
        pytest.param("2d6+3", id="F-103"),
        pytest.param("1d20-4", id="F-104"),
        pytest.param("3d8+2d4-5+1d6", id="F-105"),
    ],
)
def test_expressao_valida(client: DiceClient, expression: str) -> None:
    """F-101, F-103, F-104, F-105"""
    for seed in SEEDS:
        assert_coherent(roll(client, expression, seed), expression)


def test_d20_equivale_a_1d20(client: DiceClient) -> None:
    """F-102"""
    for seed in SEEDS:
        short = roll(client, "d20", seed)
        full = roll(client, "1d20", seed)
        assert_coherent(short, "d20")
        assert short["terms"][0]["rolls"] == full["terms"][0]["rolls"]
        assert short["total"] == full["total"]


@pytest.mark.parametrize(
    ("expression", "total"),
    [
        pytest.param("2d1+3-1", 4, id="F-106"),
        pytest.param("5", 5, id="F-108-constante"),
        pytest.param("10-3", 7, id="F-108-subtracao"),
    ],
)
def test_valor_exato(client: DiceClient, expression: str, total: int) -> None:
    """F-106, F-108"""
    body = roll(client, expression, seed=1)

    assert body["total"] == total
    assert_coherent(body, expression)


def test_total_negativo(client: DiceClient) -> None:
    """F-107"""
    for seed in SEEDS:
        body = roll(client, "1d4-10", seed)
        assert -9 <= body["total"] <= -6
        assert_coherent(body, "1d4-10")


@pytest.mark.rf5
@pytest.mark.parametrize("expression", ["2d", "d", "2x6", "2d6+", "2d6++3", "abc", "2d6*2"])
def test_sintaxe_invalida(client: DiceClient, expression: str) -> None:
    """F-109"""
    assert_error(client.roll({"expression": expression}), 422, "SYNTAX_ERROR")


@pytest.mark.rf5
def test_expressao_vazia(client: DiceClient) -> None:
    """F-110"""
    assert_error(client.roll({"expression": ""}), 422, "EMPTY_EXPRESSION")
