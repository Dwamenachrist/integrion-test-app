"""Utility functions for the Integrion test app."""


def calculate_discount(price: float, percent: float) -> float:
    """Return price after applying a percentage discount."""
    if percent < 0 or percent > 100:
        raise ValueError("Discount percent must be between 0 and 100")
    return price * (1 - percent / 100)


def slugify(text: str) -> str:
    """Convert a string to a URL-safe slug."""
    return text.lower().strip().replace(" ", "-")
