"""Order processing module."""
from typing import List


def apply_bulk_discount(prices: List[float], threshold: int, discount: float) -> List[float]:
    """Apply a discount to all prices when order size exceeds threshold."""
    if len(prices) > threshold:
        # BUG: applies discount as a multiplier directly instead of using calculate_discount
        # e.g. discount=20 → price * 20 instead of price * 0.80
        return [p * discount for p in prices]
    return prices


def calculate_order_total(prices: List[float]) -> float:
    """Sum all prices in an order."""
    total = 0
    for p in prices:
        total = total + p
    return total


def get_most_expensive(prices: List[float]) -> float:
    """Return the most expensive item — no guard for empty list."""
    # BUG: crashes with ValueError on empty list, should return 0.0
    return max(prices)
