"""Ввод из командной строки или JSON и журнал выполнения."""

import argparse
import logging
from decimal import Decimal, DecimalException

import requests

from lab8.calculator import OPERATIONS, calculate
from lab8.http_input import load_expression

logger = logging.getLogger(__name__)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Калькулятор для лабораторной №8")
    parser.add_argument(
        "--verbose", action="store_true", help="Показывать INFO в stderr"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    calc = commands.add_parser("calc", help="Вычислить выражение из аргументов")
    calc.add_argument("operation", choices=OPERATIONS)
    calc.add_argument("left", help="Левый операнд")
    calc.add_argument("right", help="Правый операнд")

    fetch = commands.add_parser("fetch", help="Загрузить выражение в JSON по HTTP")
    fetch.add_argument("url", help="Адрес JSON с полями operation, left, right")
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )

    try:
        if args.command == "fetch":
            logger.info("Загрузка выражения по HTTP")
            operation, left, right = load_expression(args.url)
        else:
            operation, left, right = args.operation, args.left, args.right
        result = calculate(operation, Decimal(left), Decimal(right))
    except requests.exceptions.JSONDecodeError:
        logger.error("Ответ сервера не является корректным JSON.")
        return 1
    except requests.RequestException:
        logger.error("Не удалось загрузить выражение по HTTP.")
        return 1
    except DecimalException:
        logger.error("Некорректное число или результат вне диапазона Decimal.")
        return 1
    except (ValueError, ZeroDivisionError) as error:
        logger.error("%s", error)
        return 1

    logger.info("Операция %s выполнена", operation)
    print(result)
    return 0
