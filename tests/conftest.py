import os
from collections.abc import Callable, Iterator

import pytest
from hypothesis import settings

from dice_client import DiceClient
from support.service import wait_for_health

DEFAULT_BASE_URL = "http://localhost:8000"
DEFAULT_HEALTH_TIMEOUT = 30.0

# Casos reproduzíveis entre execuções; a latência de rede não deve reprovar uma propriedade.
settings.register_profile("api", max_examples=200, deadline=None, derandomize=True)
settings.load_profile("api")


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.environ.get("BASE_URL", DEFAULT_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def service_version(base_url: str, record_testsuite_property: Callable[[str, object], None]) -> str:
    timeout = float(os.environ.get("HEALTH_TIMEOUT", DEFAULT_HEALTH_TIMEOUT))
    try:
        version = wait_for_health(base_url, timeout)
    except TimeoutError as error:
        pytest.fail(str(error), pytrace=False)
    record_testsuite_property("base_url", base_url)
    record_testsuite_property("service_version", version)
    return version


@pytest.fixture(scope="session")
def client(base_url: str, service_version: str) -> Iterator[DiceClient]:
    with DiceClient(base_url) as dice_client:
        yield dice_client
