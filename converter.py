"""Zero-dependency USD currency converter demo for Antigravity Mobile tests."""

from collections.abc import Iterable

RATES_FROM_USD = {
    "TWD": 32.5,
    "HKD": 7.78,
    "MYR": 4.45,
    "CNY": 7.25,
}


def _validate_rate(rate: float) -> None:
    if rate <= 0:
        raise ValueError(f"Exchange rate must be greater than 0, got {rate}")


def convert_amount(amount: float, rate: float) -> float:
    """Convert a single amount using the given exchange rate, rounded to 2 decimals."""
    if amount < 0:
        raise ValueError(f"Amount must be non-negative, got {amount}")
    _validate_rate(rate)
    return round(amount * rate, 2)


def convert_batch(amounts: Iterable[float], rate: float) -> list[float]:
    """Convert a batch of amounts using the given exchange rate, each rounded to 2 decimals."""
    _validate_rate(rate)
    return [convert_amount(amount, rate) for amount in amounts]
