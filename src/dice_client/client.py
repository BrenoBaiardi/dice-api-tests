"""Cliente HTTP fino para a dice-api.

Não valida payload, não repete requisições e não transforma status de erro em exceção:
o teste recebe a resposta exatamente como o serviço a enviou. Falhas de transporte
(conexão recusada, timeout) sobem como exceções do httpx.
"""

import json
from types import TracebackType
from typing import Self

import httpx

JSON_CONTENT_TYPE = "application/json"


class DiceClient:
    def __init__(self, base_url: str, timeout: float = 10.0) -> None:
        self._http = httpx.Client(base_url=base_url, timeout=timeout)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        self._http.close()

    def get(self, path: str) -> httpx.Response:
        return self._http.get(path)

    def post_raw(
        self,
        path: str,
        body: str | bytes,
        content_type: str | None = JSON_CONTENT_TYPE,
    ) -> httpx.Response:
        """Envia o corpo sem alteração. `content_type=None` omite o cabeçalho."""
        headers = {} if content_type is None else {"Content-Type": content_type}
        return self._http.post(path, content=body, headers=headers)

    def post_json(self, path: str, payload: object) -> httpx.Response:
        """Serializa qualquer valor JSON, inclusive `null`, listas e tipos errados."""
        return self.post_raw(path, json.dumps(payload))

    def health(self) -> httpx.Response:
        return self.get("/health")

    def roll(self, payload: object) -> httpx.Response:
        return self.post_json("/roll", payload)

    def stats(self, payload: object) -> httpx.Response:
        return self.post_json("/stats", payload)
