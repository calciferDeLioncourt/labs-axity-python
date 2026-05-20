from arquitectura_limpia.domain.orders.events.order_created import OrderCreated


class OrderCreatedHandler:

    async def __call__(self, event: OrderCreated):

        print(f"Order created: {event.order_id}")