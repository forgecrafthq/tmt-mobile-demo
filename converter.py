"""Zero-dependency USD currency converter demo for Antigravity Mobile tests."""

from collections.abc import Iterable

RATES_FROM_USD = {
    "TWD": 32.5,
    "HKD": 7.78,
    "MYR": 4.45,
    "CNY": 7.25,
}


def convert_amount(amount: float, rate: float) -> float:
    """Convert a single amount using the given exchange rate, rounded to 2 decimals."""
    return round(amount * rate, 2)


def convert_batch(amounts: Iterable[float], rate: float) -> list[float]:
    """Convert a batch of amounts using the given exchange rate, each rounded to 2 decimals."""
    return [convert_amount(amount, rate) for amount in amounts]
