"""Lab 6 milestone 1: tests intended to cover every executable line.

Run: python -m coverage run --source=shopping_cart -m pytest -q CodeCoverageTest_shopping_cart_application.py
"""
import pytest
from shopping_cart import item_total, cart_discount, shipping_fee


@pytest.mark.parametrize("category,price,qty,expected", [
    ("food", 100, 2, 210),
    ("electronics", 100, 1, 118),
    ("clothing", 100, 1, 112),
    ("food", 100, 10, 945),  # bulk reduction, then 5% GST
])
def test_item_total_valid_categories_and_bulk(category, price, qty, expected):
    assert item_total(category, price, qty) == expected


def test_item_total_rejects_unknown_category():
    with pytest.raises(ValueError, match="unknown category"):
        item_total("books", 100, 1)


@pytest.mark.parametrize("price,qty", [(-1, 1), (100, 0)])
def test_item_total_rejects_invalid_price_or_quantity(price, qty):
    with pytest.raises(ValueError, match="invalid price or quantity"):
        item_total("food", price, qty)


@pytest.mark.parametrize("cart_value,is_prime,coupon,expected", [
    (999, False, None, 0),
    (2000, False, None, 200),
    (5000, True, "FLAT10", 1100),
])
def test_cart_discount_standard_tiers(cart_value, is_prime, coupon, expected):
    assert cart_discount(cart_value, is_prime, coupon) == expected


@pytest.mark.parametrize("cart_value,is_prime,is_express,expected", [
    (499, False, True, 140),
    (500, False, True, 100),
    (100, True, True, 50),
])
def test_shipping_fee_express_paths(cart_value, is_prime, is_express, expected):
    assert shipping_fee(cart_value, is_prime, is_express) == expected
