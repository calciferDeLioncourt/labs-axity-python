"""
Application entrypoint.
"""

from principios_solid.domain.models import Order
from principios_solid.providers.repository_provider import get_repository
from principios_solid.repositories.file_repository import (  # noqa: F401
    FileOrderRepository,
)
from principios_solid.repositories.memory_repository import (  # noqa: F401
    MemoryOrderRepository,
)
from principios_solid.repositories.sql_repository import (  # noqa: F401
    SQLOrderRepository,
)
from principios_solid.services.order_service import OrderService


def main() -> None:
    """
    Ejecuta aplicación.
    """

    # repository = (
    #     MemoryOrderRepository()
    # )

    # repository = (
    #     SQLOrderRepository()
    # )

    # repository = (
    #    FileOrderRepository()
    # )

    repository = get_repository(
        "sql",
    )
    service = OrderService(
        repository=repository,
    )

    order_1 = Order(
        id=1,
        description="Laptop",
    )

    order_2 = Order(
        id=2,
        description="Monitor",
    )

    service.create_order(
        order_1,
    )

    service.create_order(
        order_2,
    )

    orders = service.list_orders()

    for order in orders:

        print(order)


if __name__ == "__main__":

    main()
