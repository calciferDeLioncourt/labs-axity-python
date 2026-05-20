"""
Pricing strategies.
"""

from decimal import Decimal
from typing import Protocol


class PricingStrategyProtocol(
    Protocol,
):
    """
    Contrato pricing strategy.
    """

    def calculate(
        self,
        amount: Decimal,
    ) -> Decimal:
        """
        Calcula total.
        """


class RegularPricingStrategy:
    """
    Precio normal.
    """

    def calculate(
        self,
        amount: Decimal,
    ) -> Decimal:

        return amount


class VipPricingStrategy:
    """
    Descuento VIP.
    """

    def calculate(
        self,
        amount: Decimal,
    ) -> Decimal:

        discount = amount * Decimal("0.20")
        res = amount - discount

        return res


class EmployeePricingStrategy:
    """
    Descuento empleado.
    """

    def calculate(
        self,
        amount: Decimal,
    ) -> Decimal:

        discount = amount * Decimal("0.50")

        res = amount - discount

        return res
