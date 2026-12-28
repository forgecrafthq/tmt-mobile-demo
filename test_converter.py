import unittest

from converter import RATES_FROM_USD, convert_amount


class TestConverter(unittest.TestCase):
    def test_usd_to_twd(self) -> None:
        self.assertEqual(convert_amount(10, RATES_FROM_USD["TWD"]), 325.0)

    def test_zero_amount(self) -> None:
        self.assertEqual(convert_amount(0, RATES_FROM_USD["HKD"]), 0.0)


if __name__ == "__main__":
    unittest.main()
