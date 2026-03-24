"""Basic tests for utils — passing on main."""
from app.utils import calculate_discount, slugify


def test_discount_basic():
    assert calculate_discount(100, 20) == 80.0


def test_discount_zero():
    assert calculate_discount(50, 0) == 50.0


def test_slugify():
    assert slugify("Hello World") == "hello-world"
