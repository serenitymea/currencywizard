import unittest
from converter import CurrencyConverter

class MockAPI:
    def get_rates(self, base_currency):
        return {"EUR": 0.9, "USD": 1.0}

class TestCurrencyConverter(unittest.TestCase):
    def tttconversion(self):
        converter = CurrencyConverter(MockAPI())
        result = converter.convert(100, "USD", "EUR")
        self.assertAlmostEqual(result, 90.0)

    def tttunsuppcurrency(self):
        converter = CurrencyConverter(MockAPI())
        with self.assertRaises(ValueError):
            converter.convert(100, "USD", "ABC")

if __name__ == "__main__":
    unittest.main()