"""
Create order use case.
"""

from arquitectura_hexagonal.application.dtos.create_order_dto import (
    CreateOrderDTO,
)
from arquitectura_hexagonal.domain.entities.order import Order
from arquitectura_hexagonal.domain.ports.notification_port import (
    NotificationPort,
)
from arquitectura_hexagonal.domain.ports.order_repository_port import (
    OrderRepositoryPort,
)


class CreateOrderUseCase:
    """
    Caso uso crear orden.
    """

    def __init__(
        self,
        repository: OrderRepositoryPort,
        notification_service: NotificationPort,
    ) -> None:
        """
        Inyección dependencias.
        """

        self._repository = repository

        self._notification_service = notification_service

    def execute(
        self,
        dto: CreateOrderDTO,
    ) -> Order:
        """
        Ejecuta caso uso.
        """

        order = Order(
            id=1,
            customer_name=(dto.customer_name),
            total=dto.total,
        )

        self._repository.save(
            order,
        )

        self._notification_service.send(
            (f"Orden creada para " f"{order.customer_name}"),
        )

        return order
