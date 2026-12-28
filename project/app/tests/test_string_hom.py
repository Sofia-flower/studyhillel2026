from utils.utils import calculate_discount, is_even, get_full_name


def test_calculate_discount_20_percent():
    price = 100.0
    discount = 20.0
    expected = 80.0
    actual = calculate_discount(price, discount)
    assert actual == expected


def test_calculate_discount_50_percent():
    price = 200.0
    discount = 50.0
    expected = 100.0
    actual = calculate_discount(price, discount)
    assert actual == expected


def test_calculate_discount_0_percent():
    price = 150.0
    discount = 0.0
    expected = 150.0
    actual = calculate_discount(price, discount)
    assert actual == expected


def test_calculate_discount_zero_price():
    price = 0.0
    discount = 30.0
    expected = 0.0
    actual = calculate_discount(price, discount)
    assert actual == expected


def test_calculate_discount_10_percent():
    price = 500.0
    discount = 10.0
    expected = 450.0
    actual = calculate_discount(price, discount)
    assert actual == expected


def test_is_even_positive_even():
    number = 10
    expected = True
    actual = is_even(number)
    assert actual == expected


def test_is_even_positive_odd():
    number = 7
    expected = False
    actual = is_even(number)
    assert actual == expected


def test_is_even_negative_even():
    number = -8
    expected = True
    actual = is_even(number)
    assert actual == expected


def test_is_even_negative_odd():
    number = -5
    expected = False
    actual = is_even(number)
    assert actual == expected


def test_is_even_zero():
    number = 0
    expected = True
    actual = is_even(number)
    assert actual == expected


def test_get_full_name_regular():
    first_name = "Anna"
    last_name = "Smith"
    expected = "Anna Smith"
    actual = get_full_name(first_name, last_name)
    assert actual == expected


def test_get_full_name_short():
    first_name = "Li"
    last_name = "Kim"
    expected = "Li Kim"
    actual = get_full_name(first_name, last_name)
    assert actual == expected


def test_get_full_name_long():
    first_name = "Alexandria"
    last_name = "Montgomery"
    expected = "Alexandria Montgomery"
    actual = get_full_name(first_name, last_name)
    assert actual == expected


def test_get_full_name_one_character():
    first_name = "A"
    last_name = "B"
    expected = "A B"
    actual = get_full_name(first_name, last_name)
    assert actual == expected


def test_get_full_name_another():
    first_name = "Olena"
    last_name = "Shevchenko"
    expected = "Olena Shevchenko"
    actual = get_full_name(first_name, last_name)
    assert actual == expected