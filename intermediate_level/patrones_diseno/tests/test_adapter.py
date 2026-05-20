"""
Tests adapter pattern.
"""

from decimal import Decimal

from patrones_diseno.adapters.external_provider import ExternalPaymentSystem
from patrones_diseno.adapters.payment_adapter import PaymentAdapter
from patrones_diseno.payments.payment_service import PaymentService


def test_payment_adapter() -> None:
    """
    Debe adaptar proveedor externo.
    """

    external_provider = ExternalPaymentSystem()

    adapter = PaymentAdapter(
        external_provider,
    )

    service = PaymentService(
        payment_provider=adapter,
    )

    result = service.checkout(
        Decimal("200"),
    )

    assert result == "Pago procesado: 200.0"
