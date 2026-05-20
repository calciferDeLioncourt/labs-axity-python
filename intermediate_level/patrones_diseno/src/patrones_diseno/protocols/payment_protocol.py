"""
Payment protocol.
"""

from decimal import Decimal
from typing import Protocol


class PaymentProtocol(
    Protocol,
):
    """
    Contrato pagos.
    """

    def pay(
        self,
        amount: Decimal,
    ) -> str:
        """
        Procesa pago.
        """
