"""
Main example.
"""

from decimal import Decimal

from patrones_diseno.adapters.external_provider import ExternalPaymentSystem
from patrones_diseno.adapters.payment_adapter import PaymentAdapter
from patrones_diseno.payments.payment_service import PaymentService
from patrones_diseno.pricing.service import PricingService
from patrones_diseno.pricing.strategies import (
    EmployeePricingStrategy,
    VipPricingStrategy,
)


def main() -> None:
    """
    Ejecuta ejemplo.
    """

    vip_service = PricingService(
        strategy=(VipPricingStrategy()),
    )
    employee_service = PricingService(
        strategy=(EmployeePricingStrategy()),
    )

    vip_price = (
        vip_service.calculate_price(
            Decimal("100"),
        ),
        vip_service.calculate_price(
            Decimal("100"),
        ),
    )

    employee_price = (
        employee_service.calculate_price(
            Decimal("100"),
        ),
        employee_service.calculate_price(
            Decimal("100"),
        ),
    )

    print(
        f"VIP: {vip_price}",
    )

    print(
        f"Employee: " f"{employee_price}",
    )

    external_system = ExternalPaymentSystem()

    payment_adapter = PaymentAdapter(
        external_system,
    )

    result = payment_adapter.pay(
        Decimal("150"),
    )

    print(result)

    external_provider = ExternalPaymentSystem()

    payment_adapter = PaymentAdapter(
        external_provider,
    )

    payment_service = PaymentService(
        payment_provider=(payment_adapter),
    )

    payment_result = payment_service.checkout(
        Decimal("200"),
    )

    print(payment_result)


if __name__ == "__main__":

    main()
