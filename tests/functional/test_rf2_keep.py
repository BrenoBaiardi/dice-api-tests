"""RF2: kh e kl; sem número equivalem a kh1 e kl1; exigir 1 <= K <= N."""

import pytest

from dice_client import DiceClient
from support.checks import assert_coherent, assert_error, roll

pytestmark = [pytest.mark.functional, pytest.mark.rf2]

SEEDS = range(1, 31)


@pytest.mark.parametrize(
    "expression",
    [
        pytest.param("4d6kh3", id="F-201"),
        pytest.param("4d6kl1", id="F-202"),
        pytest.param("3d6kh3", id="F-205-kh"),
        pytest.param("3d6kl3", id="F-205-kl"),
        pytest.param("1d20kl1", id="F-206"),
        pytest.param("2d20kh1+5", id="F-209-vantagem"),
        pytest.param("10-4d6kh3", id="F-209-subtracao"),
        pytest.param("10d2kh5", id="F-210"),
    ],
)
def test_mantem_as_faces_certas(client: DiceClient, expression: str) -> None:
    """F-201, F-202, F-205, F-206, F-209, F-210"""
    for seed in SEEDS:
        assert_coherent(roll(client, expression, seed), expression)


@pytest.mark.parametrize(
    ("short", "full"),
    [
        pytest.param("4d6kh", "4d6kh1", id="F-203"),
        pytest.param("4d6kl", "4d6kl1", id="F-204"),
    ],
)
def test_sem_numero_equivale_a_um(client: DiceClient, short: str, full: str) -> None:
    """F-203, F-204"""
    for seed in SEEDS:
        short_body = roll(client, short, seed)
        full_body = roll(client, full, seed)
        assert_coherent(short_body, short)
        for field in ("rolls", "kept", "dropped"):
            assert short_body["terms"][0][field] == full_body["terms"][0][field]
        assert short_body["total"] == full_body["total"]


@pytest.mark.rf5
@pytest.mark.parametrize(
    "expression",
    [
        pytest.param("4d6kh0", id="F-207-kh"),
        pytest.param("4d6kl0", id="F-207-kl"),
        pytest.param("4d6kh5", id="F-208-kh"),
        pytest.param("4d6kl5", id="F-208-kl"),
    ],
)
def test_k_fora_do_intervalo(client: DiceClient, expression: str) -> None:
    """F-207, F-208"""
    assert_error(client.roll({"expression": expression}), 422, "INVALID_KEEP")
