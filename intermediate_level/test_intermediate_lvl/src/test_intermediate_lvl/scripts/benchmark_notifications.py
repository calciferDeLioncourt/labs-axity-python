import asyncio
import time

from test_intermediate_lvl.domain.entities.order import Order
from test_intermediate_lvl.infrastructure.logging.logger import logger
from test_intermediate_lvl.infrastructure.notifications.notification_dispatcher import (
    NotificationDispatcher,
)


async def main():

    dispatcher = NotificationDispatcher()

    orders = [
        Order(
            id=i,
            customer_name="Alberto",
            items=[],
        )
        for i in range(10)
    ]

    start = time.perf_counter()

    await dispatcher.send_notifications(orders)

    end = time.perf_counter()

    logger.info(
        f"""
        Total time:
        {end - start:.2f}
        seconds
        """
    )


asyncio.run(main())
