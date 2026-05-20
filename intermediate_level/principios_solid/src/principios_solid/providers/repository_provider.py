"""
Repository provider.
"""

from principios_solid.protocols.order_repository import OrderRepositoryProtocol
from principios_solid.repositories.file_repository import FileOrderRepository
from principios_solid.repositories.memory_repository import (
    MemoryOrderRepository,
)
from principios_solid.repositories.sql_repository import SQLOrderRepository


def get_repository(
    repository_type: str,
) -> OrderRepositoryProtocol:
    """
    Retorna implementación repositorio.
    """

    repositories = {
        "memory": (MemoryOrderRepository),
        "sql": (SQLOrderRepository),
        "file": (FileOrderRepository),
    }

    repository_class = repositories[repository_type]

    repository = repository_class()

    if not isinstance(
        repository,
        OrderRepositoryProtocol,
    ):

        raise TypeError(
            "Repositorio inválido",
        )

    return repository
