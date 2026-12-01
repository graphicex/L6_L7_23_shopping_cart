"""Lab 6 milestone 2: true/false branch decisions and boundary tests.

Run: python -m coverage run --branch --source=shopping_cart -m pytest -q BranchCoverageTest_shopping_cart_application.py
"""
import pytest
from shopping_cart import item_total, cart_discount, shipping_fee


@pytest.mark.parametrize("category,price,qty,expected", [
    ("food", 100, 2, 210),
    ("electronics", 100, 1, 118),
    ("clothing", 100, 1, 112),
    ("food", 0, 1, 0),
    ("food", 100, 9, 945),  # below bulk-discount threshold
    ("food", 100, 10, 945), # at bulk-discount threshold
    ("food", 100, 11, 1039),# above threshold; floor division
])
def test_item_total_values_and_bulk_boundaries(category, price, qty, expected):
    assert item_total(category, price, qty) == expected


def test_item_total_unknown_category():
    with pytest.raises(ValueError, match="unknown category"):
        item_total("other", 100, 1)


@pytest.mark.parametrize("price,qty", [
    (-1, 1),   # invalid price
    (100, 0),  # invalid zero quantity
    (100, -2), # invalid negative quantity
])
def test_item_total_invalid_price_or_quantity(price, qty):
    with pytest.raises(ValueError, match="invalid price or quantity"):
        item_total("food", price, qty)


@pytest.mark.parametrize("cart_value,is_prime,coupon,expected", [
    (0, False, None, 0),
    (999, False, "FLAT10", 0),     # coupon threshold false
    (1000, False, "FLAT10", 100),  # coupon threshold true
    (1999, False, "FLAT10", 199),  # immediately below 2000 tier
    (2000, False, None, 200),      # at 2000 tier
    (2000, False, "FLAT10", 400), # coupon on middle tier
    (4999, False, None, 200),      # below 5000 tier
    (5000, False, None, 500),      # at 5000 tier
    (4999, True, None, 300),      # prime benefit in middle tier
    (5000, True, "FLAT10", 1100), # tier + prime + coupon
    (2000, False, "WRONG", 200),  # invalid coupon text
    (0, True, None, 100),         # prime independent of cart tier
    (1000, False, None, 0),       # no coupon despite eligibility
])
def test_cart_discount_thresholds_prime_and_coupons(cart_value, is_prime, coupon, expected):
    assert cart_discount(cart_value, is_prime, coupon) == expected


@pytest.mark.parametrize("cart_value,is_prime,is_express,expected", [
    (499, False, False, 40), # below free-shipping threshold
    (500, False, False, 0),  # exactly free-shipping threshold
    (1000, False, False, 0),
    (499, False, True, 140), # shipping + express surcharge
    (500, False, True, 100),
    (100, True, False, 0),   # prime free standard shipping
    (1000, True, False, 0),
    (100, True, True, 50),   # prime express discount
])
def test_shipping_fee_standard_express_and_prime(cart_value, is_prime, is_express, expected):
    assert shipping_fee(cart_value, is_prime, is_express) == expected
