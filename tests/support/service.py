"""Ciclo de vida do serviço: espera por /health e reinício do container."""

import subprocess
import time
from pathlib import Path
from urllib.parse import urlsplit

import httpx

from dice_client import DiceClient

ROOT = Path(__file__).resolve().parents[2]
SERVICE = "dice-api"
POLL_INTERVAL = 0.5


def wait_for_health(base_url: str, timeout: float) -> str:
    """Aguarda GET /health responder 200 e devolve a versão informada pelo serviço."""
    deadline = time.monotonic() + timeout
    last_failure = "nenhuma tentativa"
    with DiceClient(base_url, timeout=2.0) as client:
        while time.monotonic() < deadline:
            try:
                response = client.health()
            except httpx.TransportError as error:
                last_failure = repr(error)
            else:
                if response.status_code == 200:
                    return str(response.json().get("version", "desconhecida"))
                last_failure = f"HTTP {response.status_code}: {response.text[:200]}"
            time.sleep(POLL_INTERVAL)
    raise TimeoutError(
        f"Serviço indisponível em {base_url} após {timeout:g}s. Última falha: {last_failure}"
    )


def _docker(*args: str) -> str:
    result = subprocess.run(
        ["docker", *args], cwd=ROOT, capture_output=True, text=True, timeout=120, check=False
    )
    assert result.returncode == 0, f"docker {' '.join(args)} falhou: {result.stderr}"
    return result.stdout.strip()


def restart_container(base_url: str) -> None:
    """Reinicia o serviço do Compose que atende `base_url` e confirma que ele reiniciou."""
    published = _docker("compose", "port", SERVICE, "8000")
    url = urlsplit(base_url)
    assert url.hostname in {"localhost", "127.0.0.1"}, "este caso exige o serviço local do Compose"
    assert published.endswith(f":{url.port}"), f"{base_url} não é o container do Compose"
    container = _docker("compose", "ps", "-q", SERVICE)
    started_before = _docker("inspect", "-f", "{{.State.StartedAt}}", container)
    _docker("compose", "restart", SERVICE)
    assert _docker("inspect", "-f", "{{.State.StartedAt}}", container) != started_before
    wait_for_health(base_url, timeout=30)
