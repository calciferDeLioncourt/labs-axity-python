"""
Order repository protocol.
"""

from typing import Protocol, runtime_checkable

from principios_solid.domain.models import Order


@runtime_checkable
class OrderRepositoryProtocol(
    Protocol,
):
    """
    Contrato repositorio órdenes.
    """

    def save(
        self,
        order: Order,
    ) -> None:
        """
        Guarda orden.
        """

    def get_all(
        self,
    ) -> list[Order]:
        """
        Obtiene órdenes.
        """
