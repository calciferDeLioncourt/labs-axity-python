"""
Global pytest fixtures.
"""

from decimal import Decimal

import pytest

from pruebas_tdd.app.models import OrderItem


@pytest.fixture
def sample_items() -> list[OrderItem]:
    """
    Items reutilizables testing.
    """

    return [
        OrderItem(
            price=Decimal("100.00"),
            quantity=2,
        ),
        OrderItem(
            price=Decimal("50.00"),
            quantity=1,
        ),
    ]
