"""
Tests order service.
"""

from principios_solid.domain.models import Order
from principios_solid.protocols.order_repository import OrderRepositoryProtocol
from principios_solid.repositories.memory_repository import (
    MemoryOrderRepository,
)
from principios_solid.services.order_service import OrderService


def test_create_order() -> None:
    """
    Debe crear orden correctamente.
    """

    repository = MemoryOrderRepository()

    assert isinstance(
        repository,
        OrderRepositoryProtocol,
    )

    service = OrderService(
        repository=repository,
    )

    order = Order(
        id=1,
        description="Keyboard",
    )

    service.create_order(order)

    orders = service.list_orders()

    assert len(orders) == 1

    assert orders[0].description == ("Keyboard")
