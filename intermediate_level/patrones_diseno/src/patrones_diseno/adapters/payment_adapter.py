"""
Payment adapter.
"""

from decimal import Decimal

from patrones_diseno.adapters.external_provider import ExternalPaymentSystem


class PaymentAdapter:
    """
    Adapter proveedor externo.
    """

    def __init__(
        self,
        external_system: ExternalPaymentSystem,
    ) -> None:
        """
        Inicializa adapter.
        """

        self._external_system = external_system

    def pay(
        self,
        amount: Decimal,
    ) -> str:
        """
        Interfaz compatible interna.
        """

        return self._external_system.make_payment(
            float(amount),
        )
