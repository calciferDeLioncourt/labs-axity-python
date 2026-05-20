"""
Tests create order use case.
"""

from decimal import Decimal

from arquitectura_hexagonal.application.dtos.create_order_dto import (
    CreateOrderDTO,
)
from arquitectura_hexagonal.application.use_cases.create_order_use_case import (
    CreateOrderUseCase,
)
from arquitectura_hexagonal.infrastructure.notifications.http_notification_adapter import (
    HTTPNotificationAdapter,
)
from arquitectura_hexagonal.infrastructure.repositories.memory_order_repository import (
    MemoryOrderRepository,
)


def test_create_order() -> None:
    """
    Debe crear orden correctamente.
    """

    repository = MemoryOrderRepository()

    notification_adapter = HTTPNotificationAdapter()

    use_case = CreateOrderUseCase(
        repository=repository,
        notification_service=(notification_adapter),
    )

    dto = CreateOrderDTO(
        customer_name="Alberto",
        total=Decimal("500"),
    )

    order = use_case.execute(dto)

    assert order.customer_name == ("Alberto")

    assert order.total == Decimal(
        "500",
    )
