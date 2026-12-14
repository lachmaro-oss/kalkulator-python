import re
from decimal import Decimal, InvalidOperation


_EXPRESSION = re.compile(
    r"^\s*([+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+))\s*([+\-*/])\s*"
    r"([+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+))\s*$"
)


def parse_expression(expression: str) -> tuple[Decimal, str, Decimal]:
    match = _EXPRESSION.fullmatch(expression)
    if match is None:
        raise ValueError("Wpisz działanie w formacie: liczba operator liczba.")

    left, operator, right = match.groups()
    try:
        return Decimal(left.replace(",", ".")), operator, Decimal(
            right.replace(",", ".")
        )
    except InvalidOperation as error:
        raise ValueError("Podano nieprawidłową liczbę.") from error


def calculate(left: Decimal, operator: str, right: Decimal) -> Decimal:
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        if right == 0:
            raise ZeroDivisionError("Nie można dzielić przez zero.")
        return left / right
    raise ValueError("Nieobsługiwany operator.")


def main() -> None:
    print("Kalkulator (+, -, *, /). Wpisz q, aby zakończyć.")
    while True:
        try:
            expression = input("> ").strip()
        except EOFError:
            print()
            return

        if expression.lower() in {"q", "quit", "exit"}:
            return

        try:
            left, operator, right = parse_expression(expression)
            result = calculate(left, operator, right)
        except (ValueError, ZeroDivisionError) as error:
            print(f"Błąd: {error}")
        else:
            print(f"= {format(result.normalize(), 'f')}")


if __name__ == "__main__":
    main()
