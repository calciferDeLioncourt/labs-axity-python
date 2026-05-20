from arquitectura_limpia.domain.orders.entities.order import Order
from arquitectura_limpia.domain.orders.repositories.order_repository import OrderRepository

from arquitectura_limpia.infrastructure.database.models.order_model import OrderModel


class SqlAlchemyOrderRepository(OrderRepository):

    def __init__(self, session):
        self.session = session

    async def save(self, order: Order) -> None:

        model = OrderModel(
            id=order.id,
            customer_name=order.customer_name,
            total=order.total,
        )

        self.session.add(model)