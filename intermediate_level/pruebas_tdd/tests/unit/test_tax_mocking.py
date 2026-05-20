"""
Tests mocking tax service.
"""
import pytest

from unittest.mock import patch

from pruebas_tdd.app.models import (
    OrderItem,
)
from pruebas_tdd.app.pricing import (
    calculate_total,
)

@pytest.mark.mock
@patch(
    "pruebas_tdd.app.pricing.get_tax_rate",
)
def test_calculate_total_with_mocked_tax(
    mocked_tax_rate,
) -> None:
    """
    Debe usar impuesto mockeado.
    """

    mocked_tax_rate.return_value = 0.50

    items = [
        OrderItem(
            price=100,
            quantity=1,
        )
    ]

    result = calculate_total(items)

    assert result["subtotal"] == 100

    assert result["tax"] == 50

    assert result["total"] == 150