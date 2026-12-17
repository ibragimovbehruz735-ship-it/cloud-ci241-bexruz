
from app import calculate_sum, calculate_average


def test_calculate_sum():
    assert calculate_sum(10, 20) == 30


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


def test_empty_average():
    assert calculate_average([]) == 0
