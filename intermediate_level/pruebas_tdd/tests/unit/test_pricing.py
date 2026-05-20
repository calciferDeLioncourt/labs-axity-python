"""
Tests pricing service.
"""

from decimal import Decimal

import pytest

from pruebas_tdd.app.models import OrderItem
from pruebas_tdd.app.pricing import calculate_total


@pytest.mark.unit
def test_calculate_total(sample_items) -> None:
    """
    Debe calcular subtotal, impuesto y total.
    """

    # items = [
    #     OrderItem(
    #         price=100,
    #         quantity=2,
    #     ),
    #     OrderItem(
    #         price=50,
    #         quantity=1,
    #     ),
    # ]

    result = calculate_total(sample_items)

    print(result)

    assert result["subtotal"] == 250.00

    assert result["tax"] == 40

    assert result["total"] == 290.00


@pytest.mark.unit
def test_negative_price_should_fail() -> None:
    """
    Debe lanzar error si el precio es negativo.
    """

    items = [
        OrderItem(
            price=Decimal("-100.00"),
            quantity=1,
        )
    ]

    with pytest.raises(
        ValueError,
        match="Price cannot be negative",
    ):

        calculate_total(items)


@pytest.mark.unit
def test_quantity_zero_should_fail() -> None:
    """
    Debe lanzar error si quantity es cero.
    """

    items = [
        OrderItem(
            price=Decimal("100.00"),
            quantity=0,
        )
    ]

    with pytest.raises(
        ValueError,
        match="Quantity must be greater than zero",
    ):

        calculate_total(items)


# pytest.mark.parametrize es una forma de ejecutar el mismo test con diferentes datos.
# valida casos de prueba para items inválidos.
# en este caso, se valida que el precio no sea negativo y que la cantidad sea mayor a cero.
# se pueden agregar más casos de prueba para validar otros escenarios, como por ejemplo, que el precio sea cero o que la cantidad sea negativa.
# sustituye a los test anteriores, ya que valida ambos casos en un solo test.


@pytest.mark.unit
@pytest.mark.parametrize(
    (
        "price",
        "quantity",
        "expected_message",
    ),
    [
        (
            -100,
            1,
            "Price cannot be negative",
        ),
        (
            100,
            0,
            "Quantity must be greater than zero",
        ),
        (
            100,
            -1,
            "Quantity must be greater than zero",
        ),
    ],
)
def test_invalid_items_should_fail(
    price: Decimal,
    quantity: int,
    expected_message: str,
) -> None:
    """
    Debe fallar para items inválidos.
    """

    items = [
        OrderItem(
            price=price,
            quantity=quantity,
        )
    ]

    with pytest.raises(
        ValueError,
        match=expected_message,
    ):

        calculate_total(items)
