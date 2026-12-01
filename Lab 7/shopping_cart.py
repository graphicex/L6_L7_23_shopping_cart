import re

ZONES = {"1": "North", "2": "North", "3": "West", "4": "West",
         "5": "South", "6": "South", "7": "East", "8": "East"}


def cart_total(cart):
    """Return the cart total, or 0 if any item is malformed."""
    if not isinstance(cart, str) or not cart:
        return 0
    total = 0
    for item in cart.split(','):
        match = re.fullmatch(r'([^,:]+):([0-9]+)x([0-9]+)', item)
        if match is None or not match.group(1).strip():
            return 0
        try:
            price, qty = int(match.group(2)), int(match.group(3))
        except ValueError:
            return 0
        if qty <= 0:
            return 0
        total += price * qty
    return total


def promo_percent(code):
    """Return an OFF discount in the range 0–100, or 0 for invalid input."""
    if not isinstance(code, str):
        return 0
    match = re.fullmatch(r'OFF([0-9]+)', code, re.IGNORECASE | re.ASCII)
    if match is None:
        return 0
    try:
        percent = int(match.group(1))
    except ValueError:
        return 0
    return percent if 0 <= percent <= 100 else 0


def delivery_zone(pincode):
    """Return the zone of a six-digit PIN, or Unknown."""
    if not isinstance(pincode, str) or not re.fullmatch(r'[0-9]{6}', pincode):
        return 'Unknown'
    return ZONES.get(pincode[0], 'Unknown')


def main():
    print("==== Running cart_total ====")
    user_input = input("Enter cart as name:pricexqty CSV (e.g. pen:10x2,book:250x1): ")
    print("Cart Total:", cart_total(user_input))

    print("\n==== Running promo_percent ====")
    user_input = input("Enter a promo code (e.g. OFF20): ")
    print("Discount Percent:", promo_percent(user_input))

    print("\n==== Running delivery_zone ====")
    user_input = input("Enter a 6 digit pincode (e.g. 560085): ")
    print("Delivery Zone:", delivery_zone(user_input))


if __name__ == '__main__':
    main()
