"""
Order service.
"""

from principios_solid.domain.models import Order
from principios_solid.protocols.order_repository import OrderRepositoryProtocol


class OrderService:
    """
    Servicio órdenes.
    """

    def __init__(
        self,
        repository: OrderRepositoryProtocol,
    ) -> None:
        """
        Inyección dependencia.
        """

        self._repository = repository

    def create_order(
        self,
        order: Order,
    ) -> None:
        """
        Crea orden.
        """

        self._repository.save(order)

    def list_orders(
        self,
    ) -> list[Order]:
        """
        Lista órdenes.
        """

        return self._repository.get_all()
