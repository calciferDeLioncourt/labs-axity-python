from decimal import Decimal

from test_intermediate_lvl.domain.entities.order import Order
from test_intermediate_lvl.domain.entities.order_item import OrderItem
from test_intermediate_lvl.domain.pricing.employee_pricing_strategy import (
    EmployeePricingStrategy,
)


def test_should_apply_vip_discount():

    strategy = EmployeePricingStrategy()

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

    assert total == Decimal("870.00")
