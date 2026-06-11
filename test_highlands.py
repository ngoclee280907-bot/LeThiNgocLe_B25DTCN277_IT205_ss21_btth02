import pytest

from highlands import (
    add_to_order,
    calculate_total,
    current_order,
    InvalidQuantityError
)


def setup_function():
    current_order.clear()


def test_calculate_total():
    add_to_order("P1", 2)
    add_to_order("F1", 1)

    assert calculate_total() == 125000


def test_invalid_quantity():
    with pytest.raises(InvalidQuantityError):
        add_to_order("P1", -1)