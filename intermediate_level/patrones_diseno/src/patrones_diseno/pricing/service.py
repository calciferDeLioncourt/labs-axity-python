"""
Pricing service.
"""

from decimal import Decimal

from patrones_diseno.cache.decorators import simple_cache
from patrones_diseno.pricing.strategies import PricingStrategyProtocol


class PricingService:
    """
    Servicio pricing.
    """

    def __init__(
        self,
        strategy: PricingStrategyProtocol,
    ) -> None:
        """
        Inyección strategy.
        """

        self._strategy = strategy

    @simple_cache
    def calculate_price(
        self,
        amount: Decimal,
    ) -> Decimal:
        """
        Calcula precio final.
        """

        res = self._strategy.calculate(
            amount,
        )

        return res
