"""RNF2: qui-quadrado de aderência à distribuição uniforme.

Cobertura limitada a d6 e d20 por ser um projeto de demonstração. Os valores críticos usam
p = 0,005 por caso (0,01 para os dois, com correção de Bonferroni). As seeds são fixas, então
o resultado não oscila entre execuções de uma mesma versão do serviço.
"""

from collections import Counter

import pytest

from dice_client import DiceClient
from support.checks import roll

pytestmark = [pytest.mark.statistical, pytest.mark.rnf2]

DICE_PER_REQUEST = 100


@pytest.mark.parametrize(
    ("faces", "seeds", "critical_value"),
    [
        pytest.param(6, range(101, 401), 16.750, id="S-02"),  # 5 graus de liberdade
        pytest.param(20, range(1001, 1301), 38.582, id="S-03"),  # 19 graus de liberdade
    ],
)
def test_faces_uniformes(
    client: DiceClient, faces: int, seeds: range, critical_value: float
) -> None:
    counts: Counter[int] = Counter()
    for seed in seeds:
        body = roll(client, f"{DICE_PER_REQUEST}d{faces}", seed)
        counts.update(body["terms"][0]["rolls"])

    assert set(counts) == set(range(1, faces + 1)), counts
    assert counts.total() == len(seeds) * DICE_PER_REQUEST, counts
    expected = counts.total() / faces
    statistic = sum((observed - expected) ** 2 / expected for observed in counts.values())
    assert statistic <= critical_value, (statistic, counts)
