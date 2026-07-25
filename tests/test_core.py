import unittest
import math
from calculator.core import Calculator

class TestCalculatorCore(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_basic_arithmetic(self):
        self.assertEqual(self.calc.evaluate("2 + 2"), 4)
        self.assertEqual(self.calc.evaluate("10 - 4"), 6)
        self.assertEqual(self.calc.evaluate("3 * 5"), 15)
        self.assertEqual(self.calc.evaluate("20 / 4"), 5)

    def test_memory(self):
        self.calc.memory_add(5)
        self.assertEqual(self.calc.memory_recall(), 5)
        self.calc.memory_subtract(2)
        self.assertEqual(self.calc.memory_recall(), 3)
        self.calc.memory_add(2.5)
        self.assertEqual(self.calc.memory_recall(), 5.5)

    def test_history(self):
        self.calc.evaluate("2 + 2")
        self.calc.evaluate("3 * 3")
        history = self.calc.get_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0], "2 + 2 = 4")
        self.assertEqual(history[1], "3 * 3 = 9")

    def test_scientific_functions(self):
        self.assertAlmostEqual(self.calc.evaluate("sin(0)"), 0)
        self.assertAlmostEqual(self.calc.evaluate("cos(0)"), 1)
        self.assertAlmostEqual(self.calc.evaluate("log(100)"), 2)
        self.assertAlmostEqual(self.calc.evaluate("sqrt(16)"), 4)

    def test_mixed_operations(self):
        self.assertAlmostEqual(self.calc.evaluate("2 + sin(0)"), 2)
        self.assertAlmostEqual(self.calc.evaluate("log(100) * 5"), 10)
        self.assertAlmostEqual(self.calc.evaluate("sqrt(16) / 2"), 2)

    def test_zero_division(self):
        self.assertEqual(self.calc.evaluate("5 / 0"), "Error: Division by zero")

    def test_invalid_syntax(self):
        self.assertEqual(self.calc.evaluate("5 + * 2"), "Error: Invalid syntax")
        self.assertEqual(self.calc.evaluate("abc"), "Error: Invalid syntax")

if __name__ == '__main__':
    unittest.main()
