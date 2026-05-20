"""
Repository contract tests.
"""

from decimal import Decimal

import pytest

from arquitectura_hexagonal.domain.entities.order import Order
from arquitectura_hexagonal.infrastructure.repositories.memory_order_repository import (
    MemoryOrderRepository,
)
from arquitectura_hexagonal.infrastructure.repositories.sqlalchemy_order_repository import (
    SQLAlchemyOrderRepository,
)


@pytest.mark.parametrize(
    "repository",
    [
        MemoryOrderRepository(),
        SQLAlchemyOrderRepository(),
    ],
)
def test_repository_save_contract(
    repository,
) -> None:
    """
    Debe guardar orden.
    """

    order = Order(
        id=1,
        customer_name="Test",
        total=Decimal("100"),
    )

    result = repository.save(order)

    assert result is None
