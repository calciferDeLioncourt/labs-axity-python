"""
Memory repository implementation.
"""

from principios_solid.domain.models import Order


class MemoryOrderRepository:
    """
    Repositorio en memoria.
    """

    def __init__(self) -> None:
        """
        Inicializa almacenamiento.
        """

        self._orders: list[Order] = []

    def save(
        self,
        order: Order,
    ) -> None:
        """
        Guarda orden.
        """

        self._orders.append(order)

    def get_all(
        self,
    ) -> list[Order]:
        """
        Obtiene órdenes.
        """

        return self._orders
