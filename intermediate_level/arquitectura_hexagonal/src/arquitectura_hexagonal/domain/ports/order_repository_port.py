"""
Order repository port.
"""

from typing import Protocol

from arquitectura_hexagonal.domain.entities.order import Order


class OrderRepositoryPort(
    Protocol,
):
    """
    Puerto repositorio órdenes.
    """

    def save(
        self,
        order: Order,
    ) -> None:
        """
        Guarda orden.
        """
