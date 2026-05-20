import asyncio

from test_intermediate_lvl.domain.entities.order import Order
from test_intermediate_lvl.infrastructure.logging.logger import logger


class AsyncHttpNotificationAdapter:
    """
    Async notification adapter.
    """

    async def send_order_created(
        self,
        order: Order,
    ) -> None:

        await asyncio.sleep(1)

        logger.info(
            f"""
            Async notification
            sent for order {order.id}
            """
        )
