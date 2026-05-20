"""
File repository implementation.
"""

import json
from pathlib import Path

from principios_solid.domain.models import Order


class FileOrderRepository:
    """
    Repositorio basado en archivo.
    """

    def __init__(
        self,
        file_path: str = "orders.json",
    ) -> None:
        """
        Inicializa repositorio.
        """

        self._file_path = Path(
            file_path,
        )

    def save(
        self,
        order: Order,
    ) -> None:
        """
        Guarda orden archivo.
        """

        orders = self.get_all()

        orders.append(order)

        serialized_orders = [
            {
                "id": item.id,
                "description": item.description,
            }
            for item in orders
        ]

        with open(
            self._file_path,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                serialized_orders,
                file,
                indent=4,
            )

    def get_all(
        self,
    ) -> list[Order]:
        """
        Obtiene órdenes archivo.
        """

        if not self._file_path.exists():

            return []

        with open(
            self._file_path,
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        return [
            Order(
                id=item["id"],
                description=item["description"],
            )
            for item in data
        ]
