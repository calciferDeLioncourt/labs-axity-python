from decimal import Decimal

from test_intermediate_lvl.domain.entities.order import Order
from test_intermediate_lvl.domain.entities.order_item import OrderItem
from test_intermediate_lvl.domain.pricing.black_friday_strategy import (
    BlackFridayPricingStrategy,
)


def test_should_apply_vip_discount():

    strategy = BlackFridayPricingStrategy()

    order = Order(
        customer_name="Alberto",
        items=[
            OrderItem(
                product_name="Keyboard",
                quantity=1,
                price=Decimal("1000.00"),
            )
        ],
    )

    total = strategy.calculate_total(
        order,
    )

    assert total == Decimal("1044.00")
