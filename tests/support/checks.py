"""Oráculo dos testes, derivado dos requisitos. Não consulta o serviço para saber o esperado."""

import itertools
import re
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

import httpx

from dice_client import DiceClient

TERM = re.compile(r"([+-]?)(?:(\d*)d(\d+)(?:(kh|kl)(\d*))?|(\d+))")


@dataclass(frozen=True)
class Term:
    sign: int
    count: int = 0
    faces: int = 0
    keep: str | None = None
    keep_count: int = 0
    constant: int | None = None


def parse(expression: str) -> list[Term]:
    """Lê uma expressão VÁLIDA e sem espaços (RF1 e RF2)."""
    terms: list[Term] = []
    consumed = 0
    for match in TERM.finditer(expression):
        assert match.start() == consumed, f"expressão de teste inválida: {expression!r}"
        consumed = match.end()
        operator, count, faces, keep, keep_count, constant = match.groups()
        sign = -1 if operator == "-" else 1
        if constant is not None:
            terms.append(Term(sign, constant=int(constant)))
            continue
        number = int(count or 1)
        kept = int(keep_count or 1) if keep else number
        terms.append(Term(sign, number, int(faces), keep, kept))
    assert consumed == len(expression), f"expressão de teste inválida: {expression!r}"
    return terms


def assert_error(response: httpx.Response, status: int, code: str | None = None) -> dict[str, Any]:
    """RF5: status e formato {"error": {"code", "message", "position"}}."""
    assert response.status_code == status, response.text
    body = response.json()
    assert set(body) == {"error"}, body
    error: dict[str, Any] = body["error"]
    assert set(error) == {"code", "message", "position"}, body
    assert isinstance(error["code"], str), body
    assert error["code"], body
    assert isinstance(error["message"], str), body
    assert error["message"], body
    position = error["position"]
    assert position is None or (type(position) is int and position >= 0), body
    if code is not None:
        assert error["code"] == code, body
    return error


def ok(response: httpx.Response) -> dict[str, Any]:
    assert response.status_code == 200, response.text
    body: dict[str, Any] = response.json()
    return body


def roll(client: DiceClient, expression: str, seed: int | None = None) -> dict[str, Any]:
    payload: dict[str, object] = {"expression": expression}
    if seed is not None:
        payload["seed"] = seed
    return ok(client.roll(payload))


def stats(client: DiceClient, expression: str) -> dict[str, Any]:
    return ok(client.stats({"expression": expression}))


def assert_coherent(body: dict[str, Any], expression: str) -> None:
    """RF1 a RF3: a resposta de /roll é coerente com a expressão e consigo mesma."""
    terms = parse(expression)
    assert len(body["terms"]) == len(terms), body
    total = 0
    for expected, actual in zip(terms, body["terms"], strict=True):
        assert actual["sign"] == expected.sign, body
        if expected.constant is not None:
            assert actual["type"] == "constant", body
            assert actual["subtotal"] == expected.constant, body
        else:
            assert actual["type"] == "dice", body
            rolls, kept, dropped = actual["rolls"], actual["kept"], actual["dropped"]
            assert len(rolls) == expected.count, body
            assert all(type(face) is int and 1 <= face <= expected.faces for face in rolls), body
            assert Counter(kept) + Counter(dropped) == Counter(rolls), body
            best_first = sorted(rolls, reverse=expected.keep == "kh")
            assert Counter(kept) == Counter(best_first[: expected.keep_count]), body
            assert actual["subtotal"] == sum(kept), body
        total += expected.sign * actual["subtotal"]
    assert body["total"] == total, body


def exact_distribution(expression: str) -> dict[int, Fraction]:
    """Enumera todos os resultados possíveis. Só para expressões pequenas, sem kh/kl."""
    offset = 0
    dice: list[range] = []
    for term in parse(expression):
        assert term.keep is None
        if term.constant is not None:
            offset += term.sign * term.constant
        else:
            faces = range(term.sign, term.sign * (term.faces + 1), term.sign)
            dice.extend([faces] * term.count)
    counts = Counter(offset + sum(outcome) for outcome in itertools.product(*dice))
    outcomes = sum(counts.values())
    return {total: Fraction(count, outcomes) for total, count in counts.items()}


def assert_stats_match(body: dict[str, Any], expression: str) -> None:
    """RF6: min, max, mean e distribution iguais aos calculados por enumeração."""
    expected = exact_distribution(expression)
    actual = {item["total"]: item["probability"] for item in body["distribution"]}
    assert len(actual) == len(body["distribution"]), "totais repetidos na distribuição"
    assert set(actual) == set(expected), body
    for total, probability in expected.items():
        assert abs(actual[total] - float(probability)) <= 1e-9, (total, body)
    assert body["min"] == min(expected), body
    assert body["max"] == max(expected), body
    mean = float(sum(total * probability for total, probability in expected.items()))
    assert abs(body["mean"] - mean) <= 1e-9, body
