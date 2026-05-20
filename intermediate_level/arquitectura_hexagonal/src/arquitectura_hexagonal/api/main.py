"""
FastAPI application.
"""

from decimal import Decimal

from fastapi import FastAPI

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

app = FastAPI()


def build_create_order_use_case() -> CreateOrderUseCase:
    """
    Wiring dependencias.
    """

    repository = MemoryOrderRepository()

    notification_adapter = HTTPNotificationAdapter()

    return CreateOrderUseCase(
        repository=repository,
        notification_service=(notification_adapter),
    )


@app.post("/orders")
def create_order() -> dict:
    """
    Endpoint creación orden.
    """

    dto = CreateOrderDTO(
        customer_name="Alberto",
        total=Decimal("999.99"),
    )

    use_case = build_create_order_use_case()

    order = use_case.execute(dto)

    return {
        "id": order.id,
        "customer_name": (order.customer_name),
        "total": str(order.total),
    }
