"""Арифметика калькулятора, независимая от ввода и вывода."""

import operator
from decimal import Context, Decimal, localcontext

OPERATIONS = {
    "add": operator.add,
    "subtract": operator.sub,
    "multiply": operator.mul,
    "divide": operator.truediv,
}


def calculate(operation: str, left: Decimal, right: Decimal) -> Decimal:
    """Выполнить операцию над двумя конечными десятичными числами."""
    if operation not in OPERATIONS:
        raise ValueError(f"Неизвестная операция: {operation}")
    if not left.is_finite() or not right.is_finite():
        raise ValueError("Операнды должны быть конечными числами.")
    if operation == "divide" and right.is_zero():
        raise ZeroDivisionError("Деление на ноль невозможно.")

    with localcontext(Context(prec=28)):
        return OPERATIONS[operation](left, right)
