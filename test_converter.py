import unittest

from converter import RATES_FROM_USD, convert_amount, convert_batch


class TestConverter(unittest.TestCase):
    def test_usd_to_twd(self) -> None:
        self.assertEqual(convert_amount(10, RATES_FROM_USD["TWD"]), 325.0)

    def test_zero_amount(self) -> None:
        self.assertEqual(convert_amount(0, RATES_FROM_USD["HKD"]), 0.0)

    def test_convert_batch_multiple(self) -> None:
        self.assertEqual(
            convert_batch([1, 1.23, 10], RATES_FROM_USD["CNY"]),
            [7.25, 8.92, 72.5],
        )

    def test_convert_batch_empty(self) -> None:
        self.assertEqual(convert_batch([], RATES_FROM_USD["MYR"]), [])


if __name__ == "__main__":
    unittest.main()
