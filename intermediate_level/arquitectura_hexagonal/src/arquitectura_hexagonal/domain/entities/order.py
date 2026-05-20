"""
Domain order entity.
"""

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Order:
    """
    Entidad orden.
    """

    id: int

    customer_name: str

    total: Decimal
