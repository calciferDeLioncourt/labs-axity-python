from test_intermediate_lvl.domain.entities.order import Order
from test_intermediate_lvl.infrastructure.logging.logger import logger


class HttpNotificationAdapter:
    """
    Simulate external HTTP provider.
    """

    def send_order_created(
        self,
        order: Order,
    ) -> None:

        logger.info(
            f"""
            Sending notification
            for order {order.id}
            """
        )
