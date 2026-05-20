from typing import Protocol

from test_intermediate_lvl.domain.entities.order import Order


class NotificationPort(
    Protocol,
):

    def send_order_created(
        self,
        order: Order,
    ) -> None: ...
