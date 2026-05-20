"""
Domain models.
"""

from dataclasses import dataclass


@dataclass
class Order:
    """
    Representa una orden.
    """

    id: int

    description: str
