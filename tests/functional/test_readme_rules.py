"""Regras do README que não estão nos requisitos (casos F-8xx, aprovados em D3)."""

import pytest

from dice_client import DiceClient
from support.checks import assert_coherent, assert_error, roll

pytestmark = pytest.mark.functional


@pytest.mark.parametrize(
    ("expression", "notation"),
    [("D20", "1d20"), ("4D6KH3", "4d6kh3")],
)
def test_maiusculas_e_notacao_canonica(client: DiceClient, expression: str, notation: str) -> None:
    """F-801"""
    body = roll(client, expression, seed=1)

    assert body["terms"][0]["notation"] == notation
    assert_coherent(body, expression.lower())


def test_espacos_ao_redor_do_operador(client: DiceClient) -> None:
    """F-802"""
    assert_coherent(roll(client, "2d6 + 3", seed=1), "2d6+3")


@pytest.mark.parametrize("expression", ["2 d6", "2d6\t+3", "2d6\n+3"])
def test_outros_espacos_sao_rejeitados(client: DiceClient, expression: str) -> None:
    """F-802"""
    assert_error(client.roll({"expression": expression}), 422, "SYNTAX_ERROR")


@pytest.mark.parametrize("expression", ["+d6", "-1d6"])
def test_sinal_inicial(client: DiceClient, expression: str) -> None:
    """F-803"""
    assert_error(client.roll({"expression": expression}), 422, "SYNTAX_ERROR")


@pytest.mark.parametrize(("expression", "keep"), [("4d6kh2", 2), ("6d3kl3", 3)])
def test_ordem_e_empate(client: DiceClient, expression: str, keep: int) -> None:
    """F-804"""
    highest = "kh" in expression
    ties_observed = 0
    for seed in range(1, 51):
        term = roll(client, expression, seed)["terms"][0]
        rolls = term["rolls"]
        ranked = sorted(range(len(rolls)), key=lambda i: (-rolls[i] if highest else rolls[i], i))
        chosen = set(ranked[:keep])

        assert term["kept"] == [face for i, face in enumerate(rolls) if i in chosen], rolls
        assert term["dropped"] == [face for i, face in enumerate(rolls) if i not in chosen], rolls
        ties_observed += rolls[ranked[keep - 1]] == rolls[ranked[keep]]

    assert ties_observed, "nenhuma seed produziu empate no corte; o caso não exercitou a regra"
