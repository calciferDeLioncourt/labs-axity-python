"""
Tests strategy pattern.
"""

from decimal import Decimal

from patrones_diseno.pricing.service import PricingService
from patrones_diseno.pricing.strategies import (
    EmployeePricingStrategy,
    VipPricingStrategy,
)


def test_vip_strategy() -> None:
    """
    Debe aplicar descuento VIP.
    """

    service = PricingService(
        strategy=VipPricingStrategy(),
    )

    result = service.calculate_price(
        Decimal("100"),
    )

    assert result == Decimal("80.00")


def test_employee_strategy() -> None:
    """
    Debe aplicar descuento empleado.
    """

    service = PricingService(
        strategy=(EmployeePricingStrategy()),
    )

    result = service.calculate_price(
        Decimal("100"),
    )

    assert result == Decimal("50.00")
