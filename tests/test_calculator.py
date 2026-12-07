from decimal import Decimal

import pytest

from lab8.calculator import calculate


@pytest.mark.parametrize(
    ("operation", "left", "right", "expected"),
    [
        ("add", "0.1", "0.2", "0.3"),
        ("subtract", "2", "5", "-3"),
        ("multiply", "-3", "-4", "12"),
        ("divide", "7", "2", "3.5"),
        ("divide", "0", "-2", "0"),
    ],
)
def test_arithmetic(operation, left, right, expected):
    result = calculate(operation, Decimal(left), Decimal(right))
    assert result == Decimal(expected)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate("divide", Decimal(7), Decimal("-0"))


def test_unknown_operation():
    with pytest.raises(ValueError):
        calculate("power", Decimal(2), Decimal(3))


@pytest.mark.parametrize("operand", ["NaN", "Infinity", "-Infinity"])
def test_non_finite_operands(operand):
    with pytest.raises(ValueError):
        calculate("add", Decimal(operand), Decimal(1))
