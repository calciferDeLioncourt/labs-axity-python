"""
Memory repository adapter.
"""

from arquitectura_hexagonal.domain.entities.order import Order


class MemoryOrderRepository:
    """
    Repositorio memoria.
    """

    def __init__(self) -> None:
        """
        Inicializa storage.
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

    def list_all(
        self,
    ) -> list[Order]:
        """
        Lista órdenes.
        """

        return self._orders
