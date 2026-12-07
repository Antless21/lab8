"""Загрузка одного выражения в формате JSON через requests."""

from decimal import Decimal

import requests


def load_expression(url: str) -> tuple[str, str | Decimal, str | Decimal]:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json(parse_float=Decimal, parse_int=Decimal)
    if not isinstance(data, dict):
        raise ValueError("Ожидается JSON-объект с полями operation, left, right.")
    operation = data.get("operation")
    left = data.get("left")
    right = data.get("right")
    if not isinstance(operation, str) or not all(
        isinstance(operand, (str, Decimal)) for operand in (left, right)
    ):
        raise ValueError("Укажите operation и два числа в полях left и right.")
    return operation, left, right
