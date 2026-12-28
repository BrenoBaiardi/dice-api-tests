"""RF6: /stats devolve min, max, mean e distribution; kh/kl não são suportados."""

import pytest

from dice_client import DiceClient
from support.checks import assert_error, assert_stats_match, roll, stats

pytestmark = [pytest.mark.functional, pytest.mark.rf6]


@pytest.mark.parametrize(
    ("expression", "minimum", "maximum", "mean"),
    [
        pytest.param("2d6+3", 5, 15, 10.0, id="F-601"),
        pytest.param("d20", 1, 20, 10.5, id="F-602"),
        pytest.param("1d6-1d6", -5, 5, 0.0, id="F-603"),
        pytest.param("3d6+2d4-3", 2, 23, 12.5, id="F-604"),
        pytest.param("7", 7, 7, 7.0, id="F-605"),
    ],
)
def test_valores_exatos(
    client: DiceClient, expression: str, minimum: int, maximum: int, mean: float
) -> None:
    """F-601, F-602, F-603, F-604, F-605"""
    body = stats(client, expression)

    assert (body["min"], body["max"]) == (minimum, maximum)
    assert body["mean"] == pytest.approx(mean, abs=1e-9)
    assert_stats_match(body, expression)


@pytest.mark.parametrize("expression", ["4d6", "2d8+1d4-2", "1d1+1d1", "10-1d4", "5d4"])
def test_invariantes_da_distribuicao(client: DiceClient, expression: str) -> None:
    """F-606"""
    body = stats(client, expression)
    totals = [item["total"] for item in body["distribution"]]
    probabilities = [item["probability"] for item in body["distribution"]]

    assert len(set(totals)) == len(totals)
    assert all(0 < probability <= 1 for probability in probabilities)
    assert sum(probabilities) == pytest.approx(1.0, abs=1e-9)
    assert (body["min"], body["max"]) == (min(totals), max(totals))
    expected_mean = sum(t * p for t, p in zip(totals, probabilities, strict=True))
    assert body["mean"] == pytest.approx(expected_mean, abs=1e-9)


@pytest.mark.rf5
@pytest.mark.parametrize("expression", ["4d6kh3", "4d6kh", "4d6kl1", "4d6kl"])
def test_keep_nao_suportado(client: DiceClient, expression: str) -> None:
    """F-607"""
    assert_error(client.stats({"expression": expression}), 422, "UNSUPPORTED_IN_STATS")


@pytest.mark.rnf1
def test_keep_tem_precedencia_sobre_limite(client: DiceClient) -> None:
    """F-608"""
    assert_error(client.stats({"expression": "21d6kh1"}), 422, "UNSUPPORTED_IN_STATS")


def test_totais_rolados_estao_na_distribuicao(client: DiceClient) -> None:
    """F-609"""
    totals = {item["total"] for item in stats(client, "3d6+2")["distribution"]}

    for seed in range(1, 101):
        assert roll(client, "3d6+2", seed)["total"] in totals
