import math
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import semestr_task as calc


OPERATIONS = (calc.summa, calc.raznost, calc.multi, calc.divide)


def run_console(lines):
    output = StringIO()
    with patch("builtins.input", side_effect=lines), redirect_stdout(output):
        calc.main()
    return output.getvalue()


class CalculatorTests(unittest.TestCase):
    def assert_numbers_close(self, actual, expected):
        self.assertIsInstance(actual, list)
        self.assertEqual(len(actual), 2)
        for value, reference in zip(actual, expected):
            self.assertTrue(math.isclose(value, reference, rel_tol=1e-9, abs_tol=1e-9))

    def test_add(self):
        self.assertEqual(calc.summa([5, 3, 6, 9]), [11, 12])

    def test_subtract(self):
        self.assertEqual(calc.raznost([1, 2, 3, 4]), [-2, -2])

    def test_multiply(self):
        self.assertEqual(calc.multi([1, 2, 3, 4]), [-5, 10])

    def test_multiply_imaginary_units(self):
        self.assertEqual(calc.multi([0, 1, 0, 1]), [-1, 0])

    def test_divide(self):
        self.assert_numbers_close(calc.divide([1, 2, 3, 4]), [0.44, 0.08])

    def test_divide_without_rounding(self):
        self.assert_numbers_close(calc.divide([1, 0, 3, 0]), [1 / 3, 0])

    def test_zero_divisor(self):
        self.assertEqual(calc.divide([1, 2, 0, 0]), "error")

    def test_divisor_below_limit(self):
        self.assertEqual(calc.divide([1, 2, 1e-7, 0]), "error")

    def test_divisor_at_limit(self):
        self.assert_numbers_close(calc.divide([1, 0, 1e-6, 0]), [1e6, 0])

    def test_wrong_container_or_length(self):
        for value in (None, (1, 2, 3, 4), [], [1, 2, 3], [1, 2, 3, 4, 5]):
            for operation in OPERATIONS:
                with self.subTest(value=value, operation=operation.__name__):
                    self.assertEqual(operation(value), "error")

    def test_wrong_component_type(self):
        for value in (True, "1", None):
            for operation in OPERATIONS:
                with self.subTest(value=value, operation=operation.__name__):
                    self.assertEqual(operation([value, 0, 0, 0]), "error")

    def test_non_finite_components(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            for operation in OPERATIONS:
                with self.subTest(value=value, operation=operation.__name__):
                    self.assertEqual(operation([value, 0, 0, 0]), "error")

    def test_component_limits(self):
        self.assertEqual(calc.summa([10 ** 6, -(10 ** 6), 0, 0]), [10 ** 6, -(10 ** 6)])
        for value in (1000001, -1000001, 10 ** 1000):
            self.assertEqual(calc.summa([value, 0, 0, 0]), "error")

    def test_input_unchanged_and_result_is_new(self):
        values = [1, 2, 3, 4]
        for operation in OPERATIONS:
            result = operation(values)
            self.assertEqual(values, [1, 2, 3, 4])
            self.assertIsNot(result, values)
            self.assertIsNot(result, operation(values))

    def test_console_add_and_quit(self):
        output = run_console(["add", "5 3 6 9", "quit"])
        self.assertIn("Результат: 11.00 +12.00i", output)

    def test_console_unknown_command(self):
        output = run_console(["xyz", "quit"])
        self.assertIn("Неизвестная команда.", output)

    def test_console_invalid_input_can_be_corrected(self):
        output = run_console(["mul", "a b c d", "1 2", "1 2 3 4", "quit"])
        self.assertIn("Введите четыре числа", output)
        self.assertIn("Нужны четыре конечных числа", output)
        self.assertIn("Результат: -5.00 +10.00i", output)

    def test_failed_operation_does_not_enter_history(self):
        output = run_console(["div", "1 2 0 0", "1 2 3 4", "history", "quit"])
        self.assertIn("Делитель слишком близок к нулю.", output)
        entries = [line for line in output.splitlines() if line.startswith("div (")]
        self.assertEqual(len(entries), 1)
        self.assertIn("0.44 +0.08i", entries[0])

    def test_history_evicts_oldest_entry(self):
        lines = []
        for number in range(11):
            lines.extend(["add", f"{number} 0 1 0"])
        output = run_console(lines + ["history", "quit"])
        entries = [line for line in output.splitlines() if line.startswith("add (")]
        self.assertEqual(len(entries), 10)
        self.assertTrue(entries[0].startswith("add (1.00"))
        self.assertTrue(entries[-1].startswith("add (10.00"))

    def test_clear_history(self):
        output = run_console(["add", "1 0 1 0", "clear", "history", "quit"])
        self.assertIn("История очищена.", output)
        self.assertIn("История пуста.", output)
        self.assertFalse(any(line.startswith("add (") for line in output.splitlines()))


if __name__ == "__main__":
    unittest.main()
