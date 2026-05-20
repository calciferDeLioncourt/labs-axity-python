"""
Property-based tests pricing.
"""
import pytest

from hypothesis import given
from hypothesis import strategies as st

from pruebas_tdd.app.models import OrderItem
from pruebas_tdd.app.pricing import calculate_total

@pytest.mark.property
@given(
    price=st.floats(
        min_value=0,
        max_value=10000,
        allow_nan=False,
        allow_infinity=False,
    ),
    quantity=st.integers(
        min_value=1,
        max_value=1000,
    ),
)
def test_total_should_be_greater_or_equal_than_subtotal(
    price: float,
    quantity: int,
) -> None:
    """
    Total siempre debe ser >= subtotal.
    """

    items = [
        OrderItem(
            price=price,
            quantity=quantity,
        )
    ]

    result = calculate_total(items)

    assert (
        result["total"]
        >= result["subtotal"]
    )