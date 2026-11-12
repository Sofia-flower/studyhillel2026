from utils import is_even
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