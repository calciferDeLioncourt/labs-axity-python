"""
Payment service.
"""

from decimal import Decimal

from patrones_diseno.protocols.payment_protocol import PaymentProtocol


class PaymentService:
    """
    Servicio pagos.
    """

    def __init__(
        self,
        payment_provider: PaymentProtocol,
    ) -> None:
        """
        Inyección dependencia.
        """

        self._payment_provider = payment_provider

    def checkout(
        self,
        amount: Decimal,
    ) -> str:
        """
        Ejecuta pago.
        """

        return self._payment_provider.pay(
            amount,
        )
