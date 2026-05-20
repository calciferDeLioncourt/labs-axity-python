from uuid import uuid4

from arquitectura_limpia.domain.orders.entities.order import Order
from arquitectura_limpia.domain.orders.events.order_created import OrderCreated
from arquitectura_limpia.domain.orders.repositories.order_repository import OrderRepository

from arquitectura_limpia.application.common.unit_of_work import UnitOfWork
from arquitectura_limpia.application.orders.presenters.create_order_presenter import (
    CreateOrderPresenter,
)


class CreateOrderUseCase:

    def __init__(
        self,
        repository: OrderRepository,
        presenter: CreateOrderPresenter,
        unit_of_work: UnitOfWork,
        event_bus,
    ):
        self.repository = repository
        self.presenter = presenter
        self.unit_of_work = unit_of_work
        self.event_bus = event_bus

    async def execute(self, customer_name: str, total: float):

        order = Order(
            id=uuid4(),
            customer_name=customer_name,
            total=total,
        )

        try:
            await self.repository.save(order)

            await self.unit_of_work.commit()

            event = OrderCreated(order_id=order.id)

            await self.event_bus.publish(event)

            return self.presenter.present(str(order.id))

        except Exception:
            await self.unit_of_work.rollback()
            raise