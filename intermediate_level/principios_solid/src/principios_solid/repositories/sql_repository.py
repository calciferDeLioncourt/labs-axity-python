"""
SQL repository simulation.
"""

from principios_solid.domain.models import Order


class SQLOrderRepository:
    """
    Simula repositorio SQL.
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
        Simula INSERT SQL.
        """

        print(
            f"INSERT INTO orders " f"VALUES ({order.id})",
        )

        self._orders.append(order)

    def get_all(
        self,
    ) -> list[Order]:
        """
        Simula SELECT SQL.
        """

        print(
            "SELECT * FROM orders",
        )

        return self._orders
