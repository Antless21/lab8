"""Арифметика калькулятора, независимая от ввода и вывода."""

from decimal import Decimal


def calculate(operation: str, left: Decimal, right: Decimal) -> Decimal:
    raise NotImplementedError
