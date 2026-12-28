import pytest

from dice_client import DiceClient

pytestmark = [pytest.mark.smoke, pytest.mark.rnf4]


def test_health_responde_ok(client: DiceClient) -> None:
    """SMK-01"""
    response = client.health()

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert isinstance(body["version"], str)
    assert body["version"]
