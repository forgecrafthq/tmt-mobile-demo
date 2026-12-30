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

    def test_negative_amount_raises_value_error(self) -> None:
        for amount in (-0.01, -10):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    convert_amount(amount, RATES_FROM_USD["TWD"])

    def test_zero_rate_raises_value_error(self) -> None:
        for amount in (0, 10):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    convert_amount(amount, 0)

    def test_negative_rate_raises_value_error(self) -> None:
        for rate in (-0.0001, -7.25):
            with self.subTest(rate=rate):
                with self.assertRaises(ValueError):
                    convert_amount(10, rate)

    def test_small_positive_rate_boundary(self) -> None:
        self.assertEqual(convert_amount(100, 0.001), 0.1)
        self.assertEqual(convert_batch([0, 1], 0.01), [0.0, 0.01])

    def test_convert_batch_negative_amount_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            convert_batch([10, -0.01, 5], RATES_FROM_USD["CNY"])

    def test_convert_batch_invalid_rate_raises_value_error(self) -> None:
        for amounts in ([10], []):
            for rate in (0, -1.5):
                with self.subTest(amounts=amounts, rate=rate):
                    with self.assertRaises(ValueError):
                        convert_batch(amounts, rate)


if __name__ == "__main__":
    unittest.main()
