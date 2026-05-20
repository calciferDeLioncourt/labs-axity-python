"""
SQLAlchemy repository adapter.
"""

from arquitectura_hexagonal.domain.entities.order import Order


class SQLAlchemyOrderRepository:
    """
    Simula repositorio SQLAlchemy.
    """

    def save(
        self,
        order: Order,
    ) -> None:
        """
        Simula persistencia SQL.
        """

        print(
            (f"INSERT INTO orders " f"VALUES ({order.id})"),
        )
