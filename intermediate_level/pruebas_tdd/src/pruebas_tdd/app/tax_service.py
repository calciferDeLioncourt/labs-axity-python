"""
Tax service.
"""

from decimal import Decimal


def get_tax_rate() -> Decimal:
    """
    Obtiene tasa impuesto.
    """

    return Decimal("0.16")
