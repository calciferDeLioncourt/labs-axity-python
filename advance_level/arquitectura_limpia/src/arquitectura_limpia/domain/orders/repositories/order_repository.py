from abc import ABC, abstractmethod

from arquitectura_limpia.domain.orders.entities.order import Order

class OrderRepository(ABC):

    @abstractmethod
    async def save(self, order: Order) -> None:
        pass