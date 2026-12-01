from hypothesis import example, given, strategies as st
from shopping_cart import cart_total, promo_percent, delivery_zone

UNEXPECTED = st.text() | st.none() | st.integers() | st.booleans() | st.binary()


@given(UNEXPECTED)
@example('')
@example(None)
@example('invalid')
@example('pen:-10x2')
@example('pen:10x0')
def test_cart_total_no_crash(s):
    result = cart_total(s)
    assert isinstance(result, int)
    assert result >= 0


@given(st.lists(st.tuples(
    st.text(alphabet='abcdefghijklmnopqrstuvwxyz', min_size=1, max_size=12),
    st.integers(min_value=0, max_value=10000),
    st.integers(min_value=1, max_value=100)), min_size=1, max_size=10))
@example([('pen', 10, 2), ('book', 250, 1)])
def test_cart_total_valid(items):
    cart = ','.join(f'{name}:{price}x{qty}' for name, price, qty in items)
    assert cart_total(cart) == sum(price * qty for _, price, qty in items)


@given(UNEXPECTED)
@example('')
@example(None)
@example('ABC')
@example('OFF101')
@example('OFF-1')
def test_promo_percent_no_crash(s):
    result = promo_percent(s)
    assert isinstance(result, int)
    assert 0 <= result <= 100


@given(st.integers(min_value=0, max_value=100), st.sampled_from(['OFF', 'off', 'Off']))
@example(20, 'OFF')
@example(100, 'OFF')
@example(0, 'OFF')
def test_promo_percent_valid(percent, prefix):
    assert promo_percent(f'{prefix}{percent}') == percent


@given(UNEXPECTED)
@example('')
@example(None)
@example('999999')
@example('5')
def test_delivery_zone_no_crash(s):
    result = delivery_zone(s)
    assert result in {'North', 'West', 'South', 'East', 'Unknown'}


@given(st.sampled_from([('1', 'North'), ('2', 'North'), ('3', 'West'),
                        ('4', 'West'), ('5', 'South'), ('6', 'South'),
                        ('7', 'East'), ('8', 'East')]),
       st.integers(min_value=0, max_value=99999))
@example(('5', 'South'), 60085)
def test_delivery_zone_valid(zone, suffix):
    first, expected = zone
    assert delivery_zone(f'{first}{suffix:05d}') == expected
