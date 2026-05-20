"""
External payment provider.
"""


class ExternalPaymentSystem:
    """
    Sistema externo incompatible.
    """

    def make_payment(
        self,
        value: float,
    ) -> str:
        """
        Procesa pago.
        """

        return f"Pago procesado: " f"{value}"
