from decimal import Decimal
from typing import Protocol

from test_intermediate_lvl.domain.entities.order import Order


class PricingStrategy(
    Protocol,
):
    """
    Contrato PricingStrategy
    """

    def calculate_total(
        self,
        order: Order,
    ) -> Decimal: ...
