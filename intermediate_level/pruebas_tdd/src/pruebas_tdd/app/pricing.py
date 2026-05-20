"""
Pricing service.
"""
from pruebas_tdd.app.models import OrderItem
from pruebas_tdd.app.tax_service import (
    get_tax_rate,
)

def calculate_total(
    items: list[OrderItem],
) -> dict:
    """
    Calcula subtotal, impuesto y total.
    """
    for item in items:

        if item.price < 0:

            raise ValueError(
                "Price cannot be negative",
            )
        
        if item.quantity <= 0:

            raise ValueError(
                "Quantity must be greater than zero",
            )

    subtotal = sum(
        item.price * item.quantity
        for item in items
    )

    tax = subtotal * get_tax_rate()

    total = subtotal + tax

    return {
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
    }