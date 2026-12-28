"""RF4: mesma expressão, seed e versão geram o mesmo resultado; sem seed, a API a devolve."""

import pytest

from dice_client import DiceClient
from support.checks import ok, roll
from support.service import restart_container

pytestmark = [pytest.mark.functional, pytest.mark.rf4]


def test_mesma_seed_mesmo_resultado(client: DiceClient) -> None:
    """F-401"""
    assert roll(client, "4d6kh3+2", 42) == roll(client, "4d6kh3+2", 42)


def test_seed_devolvida_reproduz(client: DiceClient) -> None:
    """F-402"""
    first = roll(client, "10d20")

    assert type(first["seed"]) is int
    assert roll(client, "10d20", first["seed"]) == first


@pytest.mark.parametrize("seed", [0, 2**53 - 1])
def test_seeds_nos_limites(client: DiceClient, seed: int) -> None:
    """F-403"""
    first = roll(client, "10d20", seed)

    assert first["seed"] == seed
    assert roll(client, "10d20", seed) == first


def test_seed_nula_equivale_a_omitida(client: DiceClient) -> None:
    """F-404"""
    first = ok(client.roll({"expression": "10d20", "seed": None}))

    assert type(first["seed"]) is int
    assert roll(client, "10d20", first["seed"]) == first


def test_seeds_diferentes_variam(client: DiceClient) -> None:
    """F-405"""
    results = {tuple(roll(client, "10d1000", seed)["terms"][0]["rolls"]) for seed in range(1, 21)}

    assert len(results) > 1


def test_resultado_sobrevive_a_reinicio(client: DiceClient, base_url: str) -> None:
    """F-406"""
    before = roll(client, "20d100kh5+3", 42)

    restart_container(base_url)

    assert roll(client, "20d100kh5+3", 42) == before
