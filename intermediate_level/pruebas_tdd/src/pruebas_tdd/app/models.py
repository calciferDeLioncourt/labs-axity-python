"""
Domain models.
"""

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class OrderItem:
    """
    Representa item de orden.
    """

    price: Decimal

    quantity: int