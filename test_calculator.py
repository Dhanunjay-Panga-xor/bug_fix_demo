import pytest

from calculator import calculate_total, divide


def test_divide_returns_fractional_result():
    assert divide(5, 2) == 2.5


def test_divide_rejects_zero_divisor():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_calculate_total_multiply_price_by_quantity():
    assert calculate_total(19.99, 3) == pytest.approx(59.97)
