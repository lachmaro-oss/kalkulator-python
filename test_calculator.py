import unittest
from decimal import Decimal

from calculator import calculate, parse_expression


class CalculatorTests(unittest.TestCase):
    def test_calculates_supported_operations(self):
        cases = [
            ("+", Decimal("5")),
            ("-", Decimal("1")),
            ("*", Decimal("6")),
            ("/", Decimal("1.5")),
        ]
        for operator, expected in cases:
            with self.subTest(operator=operator):
                self.assertEqual(calculate(Decimal("3"), operator, Decimal("2")), expected)

    def test_division_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(Decimal("1"), "/", Decimal("0"))

    def test_rejects_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate(Decimal("1"), "%", Decimal("2"))

    def test_parses_signed_values_and_decimal_commas(self):
        self.assertEqual(
            parse_expression("-1,5 + +2"),
            (Decimal("-1.5"), "+", Decimal("2")),
        )

    def test_rejects_invalid_expression(self):
        with self.assertRaises(ValueError):
            parse_expression("__import__('os').system('whoami')")


if __name__ == "__main__":
    unittest.main()
